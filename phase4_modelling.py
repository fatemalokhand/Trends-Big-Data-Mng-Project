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

print(f"All corners: {len(data)}, 360 subset: {len(subset)}")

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

MODELS = {
    "Delivery": (CATEGORIES, ["minute"]),
    "Delivery + spatial": (CATEGORIES, ["minute"] + ZONES),
}

REGULARIZATION_VALUES = [0.001, 0.01, 0.1, 1, 10, 100]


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
def repeated_cv(frame, model_names):
    frame = frame.reset_index(drop=True)

    model_names = ["Base rate"] + model_names

    predictions = {
        name: np.zeros(len(frame))
        for name in model_names
    }

    aucs = {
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

                probabilities = model.predict_proba(test)[:, 1]

                predictions[name][test.index] += (
                    probabilities / REPEATS
                )

                aucs[name].append(
                    roc_auc_score(test[TARGET], probabilities)
                )

    print(
        "ROC-AUC, mean over folds and repeats:",
        {
            name: round(float(np.mean(values)), 3)
            for name, values in aucs.items()
        },
    )

    return frame, predictions


# Paired match-bootstrap comparisons
def compare_models(frame, predictions, comparisons):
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

        observed = (
            calculate_scores(predictions[left], indices)
            - calculate_scores(predictions[right], indices)
        )

        bootstrap_differences = []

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

        lower, upper = np.percentile(
            bootstrap_differences,
            [2.5, 97.5],
            axis=0,
        )

        results.append({
            "comparison": f"{left} - {right}",
            "log_loss_diff": observed[0],
            "log_loss_low": lower[0],
            "log_loss_high": upper[0],
            "brier_diff": observed[1],
            "brier_low": lower[1],
            "brier_high": upper[1],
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
frame_all, predictions_all = repeated_cv(data, ["Delivery"])

frame_360, predictions_360 = repeated_cv(
    subset,
    ["Delivery", "Delivery + spatial"],
)

summary = pd.concat([
    compare_models(
        frame_all,
        predictions_all,
        [("Delivery", "Base rate")],
    ).assign(data="All corners"),

    compare_models(
        frame_360,
        predictions_360,
        [
            ("Delivery", "Base rate"),
            ("Delivery + spatial", "Base rate"),
            ("Delivery + spatial", "Delivery"),
        ],
    ).assign(data="360 subset"),
])


# Held-out match and competition evaluations
NO_COMPETITION = (
    [column for column in CATEGORIES if column != "competition"],
    ["minute"],
)

HOLDOUTS = [
    (
        "Group stage -> knockouts",
        data["competition_stage"] == "Group Stage",
        data["competition_stage"] != "Group Stage",
        MODELS["Delivery"],
    ),
    (
        "Euro 2020 -> World Cup 2022",
        data["competition"] == "Euro 2020",
        data["competition"] == "World Cup 2022",
        NO_COMPETITION,
    ),
]

for label, train_mask, test_mask, features in HOLDOUTS:
    train = data[train_mask]
    test = data[test_mask].reset_index(drop=True)

    model = build_model(*features).fit(
        train,
        train[TARGET],
        groups=train["match_id"],
    )

    predictions = {
        "Base rate": np.full(
            len(test),
            train[TARGET].mean(),
        ),
        "Delivery": model.predict_proba(test)[:, 1],
    }

    print(
        f"{label}: ROC-AUC "
        f"{roc_auc_score(test[TARGET], predictions['Delivery']):.3f}"
    )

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

print("Saved to", OUTPUT_DIR)