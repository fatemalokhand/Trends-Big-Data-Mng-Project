import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    brier_score_loss,
    log_loss,
    roc_auc_score,
)
from sklearn.model_selection import GridSearchCV, GroupKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


SEED = 42
FOLDS = 5
REPEATS = 10
BOOTSTRAPS = 2000

OUTPUT_DIR = os.path.join("outputs", "phase4")
os.makedirs(OUTPUT_DIR, exist_ok=True)

TARGET = "shot"

# Data and 360 subset
data = pd.read_csv(os.path.join("outputs", "model_dataset.csv"))
setup = pd.read_csv(
    os.path.join("outputs", "phase3", "corner_setup_features.csv")
)

# NEW: Premier League 2015/16 corners, used to train the Premier League -> tournaments test
PL_DIR = os.path.join("outputs", "premier_league_2015_2016")
premier_league = pd.read_csv(os.path.join(PL_DIR, "corners.csv")).merge(
    pd.read_csv(os.path.join(PL_DIR, "corner_sequences.csv"))[["corner_id", TARGET]],
    on="corner_id",
)
# same rule as the tournaments: direct corner shots are excluded
premier_league = premier_league[premier_league["corner_kind"] == "pass"]

ZONES = [
    "attackers_z1",
    "attackers_z2",
    "attackers_z4",
    "attackers_z5",
    "defenders_z1",
    "defenders_z2",
    "defenders_z4",
    "defenders_z5",
]

VISIBILITY = [
    "coverage_z1",
    "coverage_z2",
    "coverage_z4",
    "coverage_z5",
]

visible = setup[
    setup[VISIBILITY].ge(0.95 - 1e-9).all(axis=1)
]

subset = data.merge(
    visible[["corner_id"] + ZONES],
    on="corner_id",
)

print(
    f"All corners: {len(data)}, 360 subset: {len(subset)}, "
    f"Premier League: {len(premier_league)} "
    f"(shot rate {premier_league[TARGET].mean():.3f})"
)

for column in ["outcome", "terminal_reason"]:
    pd.crosstab(
        data[column],
        data["split"],
        margins=True,
    ).to_csv(
        os.path.join(OUTPUT_DIR, f"{column}_by_split.csv")
    )


# Delivery features
CATEGORIES = [
    "delivery_type",
    "pass_height",
    "corner_side",
    "body_part",
    "score_state",
    "competition",
]

# NEW: known only after the kick, so used in the sensitivity check only
DESTINATION = ["end_x", "end_y_m", "pass_length", "pass_angle_m"]

MODELS = {
    "Delivery": (CATEGORIES, ["minute"]),
    "Delivery + spatial": (CATEGORIES, ["minute"] + ZONES),
    "Delivery + destination": (CATEGORIES, ["minute"] + DESTINATION),   # NEW
}

REGULARIZATION_VALUES = [0.001, 0.01, 0.1, 1, 10, 100]

chosen_c = []   # NEW: the C picked by the inner tuning, one row per fitted model


def build_model(categories, numeric):
    preprocessor = ColumnTransformer([
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categories,
        ),
        (
            "num",
            StandardScaler(),
            numeric,
        ),
    ])

    pipeline = Pipeline([
        ("prep", preprocessor),
        ("model", LogisticRegression(max_iter=5000)),
    ])

    return GridSearchCV(
        pipeline,
        {"model__C": REGULARIZATION_VALUES},
        cv=GroupKFold(n_splits=4),
        scoring="neg_log_loss",
    )


def assign_match_folds(frame, seed):
    matches = frame["match_id"].unique()
    np.random.default_rng(seed).shuffle(matches)

    fold_map = {
        match: index % FOLDS
        for index, match in enumerate(matches)
    }

    return frame["match_id"].map(fold_map).to_numpy()


# Repeated match-grouped cross-validation
# label (to record the chosen C) and fold_predictions (to compute ROC-AUC within folds)
def repeated_cv(frame, model_names, label):
    frame = frame.reset_index(drop=True)

    model_names = ["Base rate"] + model_names

    predictions = {
        name: np.zeros(len(frame))
        for name in model_names
    }

    fold_predictions = {           # NEW: (test rows, probabilities) for every fold and repeat
        name: []
        for name in model_names[1:]
    }

    for repeat in range(REPEATS):
        fold_ids = assign_match_folds(frame, SEED + repeat)

        for fold in range(FOLDS):
            train = frame[fold_ids != fold]
            test = frame[fold_ids == fold]

            predictions["Base rate"][test.index] += (
                train[TARGET].mean() / REPEATS
            )

            for name in model_names[1:]:
                model = build_model(*MODELS[name]).fit(
                    train,
                    train[TARGET],
                    groups=train["match_id"],
                )

                chosen_c.append({   # NEW
                    "data": label,
                    "model": name,
                    "C": model.best_params_["model__C"],
                })

                probabilities = model.predict_proba(test)[:, 1]

                predictions[name][test.index] += (
                    probabilities / REPEATS
                )

                fold_predictions[name].append(   # NEW
                    (test.index.to_numpy(), probabilities)
                )

    return frame, predictions, fold_predictions



# With fold predictions (cross-validation) it is computed within each fold and averaged.
def weighted_auc(actual, probabilities, weights):
    # same result as roc_auc_score(..., sample_weight=weights), but fast enough for 2,000 bootstraps
    values, position = np.unique(probabilities, return_inverse=True)
    shots = np.bincount(position, weights * (actual == 1), len(values))
    no_shots = np.bincount(position, weights * (actual == 0), len(values))
    below = np.cumsum(no_shots) - no_shots   # no-shot weight with a lower probability
    return (shots * (below + no_shots / 2)).sum() / (shots.sum() * no_shots.sum())


def calculate_auc(actual, probabilities, folds=None, weights=None):
    if weights is None:
        weights = np.ones(len(actual))

    if folds is None:
        return weighted_auc(actual, probabilities, weights)

    return np.mean([
        weighted_auc(actual[rows], fold_probabilities, weights[rows])
        for rows, fold_probabilities in folds
    ])


# Paired match-bootstrap comparisons
# NEW: also gives each model's own log loss and Brier score, skill scores
# (1 - model score / reference score), and the first model's ROC-AUC with a 95% interval.
def compare_models(frame, predictions, comparisons, fold_predictions=None):
    actual = frame[TARGET].to_numpy()
    rng = np.random.default_rng(SEED)

    match_rows = [
        np.flatnonzero(frame["match_id"].to_numpy() == match)
        for match in frame["match_id"].unique()
    ]

    def calculate_scores(probabilities, indices):
        return np.array([
            log_loss(
                actual[indices],
                probabilities[indices],
                labels=[0, 1],
            ),
            brier_score_loss(
                actual[indices],
                probabilities[indices],
            ),
        ])

    results = []

    for left, right in comparisons:
        indices = np.arange(len(actual))
        folds = fold_predictions[left] if fold_predictions else None   # NEW

        left_scores = calculate_scores(predictions[left], indices)     # NEW
        right_scores = calculate_scores(predictions[right], indices)   # NEW
        observed = left_scores - right_scores
        auc = calculate_auc(actual, predictions[left], folds)          # NEW

        bootstrap_differences = []
        bootstrap_aucs = []   # NEW

        for _ in range(BOOTSTRAPS):
            sampled_indices = np.concatenate([
                match_rows[index]
                for index in rng.integers(
                    0,
                    len(match_rows),
                    len(match_rows),
                )
            ])

            difference = (
                calculate_scores(predictions[left], sampled_indices)
                - calculate_scores(predictions[right], sampled_indices)
            )

            bootstrap_differences.append(difference)

            weights = np.bincount(sampled_indices, minlength=len(actual))   # NEW
            bootstrap_aucs.append(
                calculate_auc(actual, predictions[left], folds, weights)
            )

        lower, upper = np.percentile(
            bootstrap_differences,
            [2.5, 97.5],
            axis=0,
        )
        auc_low, auc_high = np.percentile(bootstrap_aucs, [2.5, 97.5])   # NEW

        results.append({
            "comparison": f"{left} - {right}",
            "n": len(actual),                                                   # NEW
            "log_loss_model": left_scores[0],                                   # NEW
            "log_loss_reference": right_scores[0],                              # NEW
            "log_loss_diff": observed[0],
            "log_loss_low": lower[0],
            "log_loss_high": upper[0],
            "log_loss_skill_pct": 100 * (1 - left_scores[0] / right_scores[0]),   # NEW
            "brier_model": left_scores[1],                                      # NEW
            "brier_reference": right_scores[1],                                 # NEW
            "brier_diff": observed[1],
            "brier_low": lower[1],
            "brier_high": upper[1],
            "brier_skill_pct": 100 * (1 - left_scores[1] / right_scores[1]),      # NEW
            "auc": auc,                                                         # NEW
            "auc_low": auc_low,                                                 # NEW
            "auc_high": auc_high,                                               # NEW
            "clear": (
                "better"
                if upper.max() < 0
                else "worse"
                if lower.max() > 0
                else "not clear"
            ),
        })

    return pd.DataFrame(results).round(4)


def save_calibration_plot(frame, predictions, title, filename):
    fig, axis = plt.subplots(figsize=(6, 5.5))

    axis.plot(
        [0, 0.6],
        [0, 0.6],
        "--",
        color="#aaaaaa",
        label="Perfect calibration",
    )

    model_colors = {
        "Delivery": "#2a78d6",
        "Delivery + spatial": "#1baf7a",
    }

    for name, color in model_colors.items():
        if name not in predictions:
            continue

        probabilities = predictions[name]

        bins = pd.qcut(
            pd.Series(probabilities).rank(method="first"),
            5,
            labels=False,
        )

        grouped = pd.DataFrame({
            "p": probabilities,
            "y": frame[TARGET],
            "bin": bins,
        }).groupby("bin").mean()

        axis.plot(
            grouped["p"],
            grouped["y"],
            "o-",
            color=color,
            label=name,
        )

    axis.set(
        xlim=(0, 0.6),
        ylim=(0, 0.6),
        xlabel="Predicted probability of a shot",
        ylabel="Observed shot rate",
        title=title,
    )

    axis.legend(frameon=False)
    fig.tight_layout()

    fig.savefig(
        os.path.join(OUTPUT_DIR, filename),
        dpi=150,
    )

    plt.close(fig)


# Main cross-validation evaluations
frame_all, predictions_all, folds_all = repeated_cv(
    data,
    ["Delivery", "Delivery + destination"],   # NEW: destination sensitivity model
    "All corners",
)

frame_360, predictions_360, folds_360 = repeated_cv(
    subset,
    ["Delivery", "Delivery + spatial"],
    "360 subset",
)

summary = pd.concat([
    compare_models(
        frame_all,
        predictions_all,
        [("Delivery", "Base rate")],
        folds_all,
    ).assign(data="All corners"),

    compare_models(
        frame_360,
        predictions_360,
        [
            ("Delivery", "Base rate"),
            ("Delivery + spatial", "Base rate"),
            ("Delivery + spatial", "Delivery"),
        ],
        folds_360,
    ).assign(data="360 subset"),

    # NEW: sensitivity check only; destination features are known only after the kick
    compare_models(
        frame_all,
        predictions_all,
        [("Delivery + destination", "Delivery")],
        folds_all,
    ).assign(data="All corners (sensitivity)"),
])


# Held-out match and competition evaluations
NO_COMPETITION = (
    [column for column in CATEGORIES if column != "competition"],
    ["minute"],
)

HOLDOUTS = [
    (
        "Group stage -> knockouts",
        data[data["competition_stage"] == "Group Stage"],
        data[data["competition_stage"] != "Group Stage"],
        MODELS["Delivery"],
    ),
    (
        "Euro 2020 -> World Cup 2022",
        data[data["competition"] == "Euro 2020"],
        data[data["competition"] == "World Cup 2022"],
        NO_COMPETITION,
    ),
    (   # NEW: train on the full Premier League season, test on all tournament corners
        "Premier League -> tournaments",
        premier_league,
        data,
        NO_COMPETITION,
    ),
]

# NEW: train and test sets are given directly, so training data can come from another dataset
for label, train, test, features in HOLDOUTS:
    test = test.reset_index(drop=True)

    model = build_model(*features).fit(
        train,
        train[TARGET],
        groups=train["match_id"],
    )

    chosen_c.append({   # NEW
        "data": label,
        "model": "Delivery",
        "C": model.best_params_["model__C"],
    })

    predictions = {
        "Base rate": np.full(
            len(test),
            train[TARGET].mean(),
        ),
        "Delivery": model.predict_proba(test)[:, 1],
    }

    summary = pd.concat([
        summary,
        compare_models(
            test,
            predictions,
            [("Delivery", "Base rate")],
        ).assign(data=label),
    ])

    filename = (
        "calibration_"
        + label.split(" ->")[0].lower().replace(" ", "_")
        + ".png"
    )

    save_calibration_plot(
        test,
        predictions,
        label,
        filename,
    )


print(summary.to_string(index=False))

summary.to_csv(
    os.path.join(OUTPUT_DIR, "summary.csv"),
    index=False,
)

# NEW: how often each C value was chosen
chosen = (
    pd.DataFrame(chosen_c)
    .groupby(["data", "model", "C"], sort=False)
    .size()
    .unstack(fill_value=0)
    .reindex(columns=REGULARIZATION_VALUES, fill_value=0)
)
print("\nChosen C (number of fitted models):")
print(chosen.to_string())
chosen.to_csv(os.path.join(OUTPUT_DIR, "chosen_c.csv"))

save_calibration_plot(
    frame_all,
    predictions_all,
    "All corners (repeated grouped CV)",
    "calibration_all_corners.png",
)

save_calibration_plot(
    frame_360,
    predictions_360,
    "360 subset (repeated grouped CV)",
    "calibration_360_subset.png",
)



# Figure # - improvement in log loss over the base rate, with 95% intervals
FIGURE_ROWS = [
    ("Premier League -> tournaments", "Delivery - Base rate", "Premier League → tournaments"),
    ("All corners", "Delivery - Base rate", "All tournament corners (CV)"),
    ("Group stage -> knockouts", "Delivery - Base rate", "Group stage → knockouts"),
    ("Euro 2020 -> World Cup 2022", "Delivery - Base rate", "Euro 2020 → World Cup 2022"),
    ("360 subset", "Delivery - Base rate", "360 subset (CV): delivery"),
    ("360 subset", "Delivery + spatial - Base rate", "360 subset (CV): delivery + spatial"),
]

fig, axis = plt.subplots(figsize=(7.0, 3.2))

for position, (data_name, comparison, label) in enumerate(FIGURE_ROWS):
    row = summary[(summary["data"] == data_name) & (summary["comparison"] == comparison)].iloc[0]
    y = len(FIGURE_ROWS) - 1 - position
    # improvement = base rate - model, so the difference and its interval change sign
    axis.plot([-row["log_loss_high"], -row["log_loss_low"]], [y, y], color="#257de0", lw=2)
    axis.plot(
        -row["log_loss_diff"], y, "o", ms=8, mec="#257de0", mew=2,
        mfc="#257de0" if row["clear"] == "better" else "white", zorder=3,
    )

axis.axvline(0, color="#666666", lw=1, ls="--")
axis.set_yticks(range(len(FIGURE_ROWS)))
axis.set_yticklabels(
    [f"{label}  (n = {summary[(summary['data'] == d) & (summary['comparison'] == c)].iloc[0]['n']:,})"
     for d, c, label in FIGURE_ROWS][::-1]
)
axis.set_xlabel("Log-loss improvement over the base rate (95% CI)")
axis.set_title("Delivery models vs base rate", loc="left", fontsize=11, fontweight="bold", pad=24)
axis.xaxis.grid(True, color="#d9d9d9", lw=0.6)
axis.set_axisbelow(True)
for side in ["top", "right", "left"]:
    axis.spines[side].set_visible(False)
axis.tick_params(axis="y", length=0)
axis.plot([], [], "o", ms=7, mec="#257de0", mew=2, mfc="#257de0", label="Clear improvement")
axis.plot([], [], "o", ms=7, mec="#257de0", mew=2, mfc="white", label="Not clear (interval crosses zero)")
axis.legend(loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2, frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(OUTPUT_DIR, "improvement_over_base_rate.png"), dpi=300)
plt.close(fig)
print("Saved improvement_over_base_rate.png")

print("Saved to", OUTPUT_DIR)