from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import statsmodels.api as sm
import statsmodels.formula.api as smf

from statsmodels.stats.proportion import proportion_confint
from scipy.stats import fisher_exact, chi2_contingency


#Configuration
BASE_DIR = Path(__file__).resolve().parent
OUT = BASE_DIR / "outputs"
PHASE3_OUT = OUT / "phase3"
CLUSTER_OUT = PHASE3_OUT / "clustering"
OUTCOME_OUT = PHASE3_OUT / "outcomes"
OUTCOME_OUT.mkdir(parents=True, exist_ok=True)


CLUSTER_NAMES = {
    0: "Deep central",
    1: "Goal-side central"
}

CLUSTER_COLORS = {
    0: "#2563eb",
    1: "#0d9488"
}

DELIVERY_COLUMNS = [
    "delivery_type",
    "pass_height",
    "target_zone",
    "corner_side",
    "score_state",
    "is_short"
]

OUTCOME_COLUMNS = [
    "shot",
    "goal",
    "own_goal",
    "shot_count",
    "first_shot_xg",
    "total_xg",
    "second_phase_shot",
    "eligible",
    "shot_10s",
    "shot_20s",
    "shot_60s"
]


#Load and merge data
def load_data():
    assignments = pd.read_csv(
        CLUSTER_OUT /
        "high_visibility_cluster_assignments.csv"
    )

    corners = pd.read_csv(
        OUT / "corners.csv"
    )

    sequences = pd.read_csv(
        OUT / "corner_sequences.csv"
    )

    print(f"Cluster assignments: {len(assignments)}")
    print(f"Original corners: {len(corners)}")
    print(f"Corner sequences: {len(sequences)}")

    assert assignments["corner_id"].is_unique
    assert corners["corner_id"].is_unique
    assert sequences["corner_id"].is_unique

    data = assignments[
        [
            "corner_id",
            "competition",
            "match_id",
            "attacking_team",
            "cluster"
        ]
    ].copy()

    data = data.merge(
        corners[
            ["corner_id"] + DELIVERY_COLUMNS
        ],
        on="corner_id",
        how="left",
        validate="one_to_one",
        indicator=True
    )

    assert data["_merge"].eq("both").all(), (
        "Some clustered corners have no delivery data"
    )

    data = data.drop(columns="_merge")
    data = data.merge(
        sequences[
            ["corner_id"] + OUTCOME_COLUMNS
        ],
        on="corner_id",
        how="left",
        validate="one_to_one",
        indicator=True
    )

    assert data["_merge"].eq("both").all(), (
        "Some clustered corners have no outcome data"
    )

    data = data.drop(columns="_merge")
    assert len(data) == len(assignments)

    #Only use eligible outcome sequences
    excluded = data["eligible"].ne(1).sum()
    print(f"Ineligible sequences excluded: {excluded}")

    data = data[
        data["eligible"] == 1
    ].copy()

    for column in [
        "shot",
        "goal",
        "own_goal",
        "second_phase_shot",
        "shot_10s",
        "shot_20s",
        "shot_60s"
    ]:

        assert data[column].isin([0, 1]).all(), (
            f"Invalid binary values in {column}"
        )

    assert data["shot_count"].notna().all()
    assert data["shot_count"].ge(0).all()
    assert (
        data["shot_count"].gt(0)
        == data["shot"].eq(1)
    ).all()

    #No-shot corners have zero shot-generated xG
    #Missing xG for actual shots remains missing
    data.loc[
        data["shot"] == 0,
        "total_xg"
    ] = 0.0

    missing_shot_xg = data.loc[
        data["shot"] == 1,
        "total_xg"
    ].isna().sum()

    print(
        f"Shot-producing corners missing xG: "
        f"{missing_shot_xg}"
    )

    #Include goals and own goals benefiting the attacking team in a separate outcome
    data["any_goal"] = (
        (data["goal"] == 1)
        | (data["own_goal"] == 1)
    ).astype(int)

    data["cluster_name"] = data[
        "cluster"
    ].map(CLUSTER_NAMES)

    data["match_key"] = (
        data["competition"].astype(str)
        + "_"
        + data["match_id"].astype(str)
    )

    assert set(data["cluster"]) == {0, 1}
    assert data["corner_id"].is_unique

    data.to_csv(
        OUTCOME_OUT /
        "cluster_outcome_dataset.csv",
        index=False
    )

    print(f"\nFinal analysis dataset: {len(data)}")
    print(
        data["cluster"]
        .value_counts()
        .sort_index()
    )

    print("All outcome data validation checks passed")

    return data


#Outcome summary
def wilson_interval(successes, total):
    lower, upper = proportion_confint(
        count=successes,
        nobs=total,
        alpha=0.05,
        method="wilson"
    )

    return float(lower), float(upper)


def summarize_outcomes(data):
    rows = []

    for cluster, subset in data.groupby("cluster"):
        n = len(subset)
        shots = int(subset["shot"].sum())
        goals = int(subset["goal"].sum())
        own_goals = int(subset["own_goal"].sum())
        any_goals = int(subset["any_goal"].sum())

        shot_lower, shot_upper = wilson_interval(
            shots, n
        )

        goal_lower, goal_upper = wilson_interval(
            any_goals, n
        )

        shot_subset = subset[
            subset["shot"] == 1
        ]

        rows.append({
            "cluster": cluster,
            "cluster_name": CLUSTER_NAMES[cluster],
            "total_corners": n,
            "shot_corners": shots,
            "shot_rate": shots / n,
            "shot_ci_lower": shot_lower,
            "shot_ci_upper": shot_upper,
            "goal_corners": goals,
            "own_goal_corners": own_goals,
            "any_goal_corners": any_goals,
            "goal_rate": any_goals / n,
            "goal_ci_lower": goal_lower,
            "goal_ci_upper": goal_upper,
            "total_shots": subset["shot_count"].sum(),
            "mean_shots_per_corner":
                subset["shot_count"].mean(),

            "mean_xg_per_corner":
                subset["total_xg"].mean(),

            "xg_observations":
                subset["total_xg"].notna().sum(),

            "mean_xg_given_shot":
                shot_subset["total_xg"].mean(),

            "mean_first_shot_xg":
                shot_subset["first_shot_xg"].mean(),

            "second_phase_shot_rate":
                subset["second_phase_shot"].mean()

        })

    summary = pd.DataFrame(rows)

    summary.to_csv(
        OUTCOME_OUT /
        "cluster_outcome_summary.csv",
        index=False
    )

    print("\nCLUSTER OUTCOME SUMMARY")
    print("=" * 60)

    print(
        summary.T.round(4).to_string()
    )

    return summary


#Exploratory statistical tests
def compare_binary_outcomes(data):
    results = []

    for outcome in ["shot", "any_goal"]:
        table = pd.crosstab(
            data["cluster"],
            data[outcome]
        ).reindex(
            index=[0, 1],
            columns=[0, 1],
            fill_value=0
        )

        odds_ratio, p_value = fisher_exact(
            table.to_numpy()
        )

        rates = data.groupby(
            "cluster"
        )[outcome].mean()

        difference = rates.loc[1] - rates.loc[0]

        results.append({
            "outcome": outcome,
            "deep_central_rate": rates.loc[0],
            "goal_side_rate": rates.loc[1],
            "rate_difference": difference,
            "difference_percentage_points":
                difference * 100,

            "odds_ratio": odds_ratio,
            "fisher_p_value": p_value

        })

        print(f"\nOutcome: {outcome}")
        print(table.to_string())
        print(
            f"Rate difference: "
            f"{difference * 100:.2f} percentage points"
        )

        print(f"Odds ratio: {odds_ratio:.4f}")
        print(f"Fisher p-value: {p_value:.4f}")

    results = pd.DataFrame(results)

    results.to_csv(
        OUTCOME_OUT /
        "cluster_outcome_tests.csv",
        index=False
    )

    return results



#Match adjusted logistic regression
def run_logistic_regression(data):
    regression_data = data.copy()

    for column in [
        "competition",
        "delivery_type",
        "score_state"
    ]:

        regression_data[column] = (
            regression_data[column]
            .fillna("unknown")
            .astype(str)
        )

    formulas = {
        "unadjusted":
            "shot ~ cluster",

        "adjusted":
            "shot ~ cluster + C(competition) "
            "+ C(delivery_type) + C(score_state)"

    }

    results = []
    reports = []

    for name, formula in formulas.items():
        try:
            model = smf.glm(
                formula=formula,
                data=regression_data,
                family=sm.families.Binomial()
            ).fit(
                cov_type="cluster",
                cov_kwds={
                    "groups":
                        regression_data["match_key"]
                }
            )

            coefficient = model.params["cluster"]
            lower, upper = model.conf_int().loc[
                "cluster"
            ]

            results.append({
                "model": name,
                "formula": formula,
                "observations": int(model.nobs),
                "unique_matches":
                    regression_data["match_key"].nunique(),

                "coefficient": coefficient,
                "odds_ratio": np.exp(coefficient),
                "ci_lower": np.exp(lower),
                "ci_upper": np.exp(upper),
                "p_value": model.pvalues["cluster"],
                "converged": model.converged

            })

            reports.append(
                f"\nMODEL: {name}\n"
                + model.summary().as_text()
            )

        except Exception as error:

            print(
                f"Regression {name} failed: {error}"
            )

            reports.append(
                f"\nMODEL: {name}\n"
                f"FAILED: {error}"
            )

    results = pd.DataFrame(results)

    results.to_csv(
        OUTCOME_OUT /
        "cluster_logistic_regression.csv",
        index=False
    )

    (
        OUTCOME_OUT /
        "cluster_regression_report.txt"
    ).write_text(
        "\n".join(reports)
    )

    print("\nMATCH-ADJUSTED LOGISTIC REGRESSION")
    print("=" * 60)

    print(
        results.round(4).to_string(index=False)
    )

    return results


#Delivery pattern analysis
def analyze_delivery_patterns(data):
    all_results = []
    test_results = []

    features = [
        "delivery_type",
        "pass_height",
        "target_zone",
        "corner_side"
    ]

    for feature in features:
        values = (
            data[feature]
            .fillna("unknown")
            .astype(str)
        )

        counts = pd.crosstab(
            data["cluster"],
            values
        ).reindex(
            index=[0, 1],
            fill_value=0
        )

        percentages = counts.div(
            counts.sum(axis=1),
            axis=0
        ) * 100

        print(f"\nDELIVERY FEATURE: {feature}")
        print("\nCounts:")
        print(counts.to_string())
        print("\nPercentages:")

        print(
            percentages.round(2).to_string()
        )

        for cluster in counts.index:
            for category in counts.columns:
                all_results.append({
                    "feature": feature,
                    "category": category,
                    "cluster": cluster,
                    "cluster_name":
                        CLUSTER_NAMES[cluster],

                    "count":
                        counts.loc[cluster, category],

                    "percentage":
                        percentages.loc[cluster, category]

                })

        if counts.shape[1] >= 2:
            chi2, p_value, dof, expected = (
                chi2_contingency(counts)
            )

            n = counts.to_numpy().sum()

            dimensions = min(
                counts.shape[0] - 1,
                counts.shape[1] - 1
            )

            cramers_v = np.sqrt(
                chi2 / (n * dimensions)
            )

            test_results.append({
                "feature": feature,
                "chi_square": chi2,
                "p_value": p_value,
                "degrees_of_freedom": dof,
                "cramers_v": cramers_v,
                "minimum_expected_count":
                    expected.min(),

                "expected_below_5_pct":
                    (expected < 5).mean() * 100

            })

    delivery_summary = pd.DataFrame(
        all_results
    )

    delivery_tests = pd.DataFrame(
        test_results
    )

    delivery_summary.to_csv(
        OUTCOME_OUT /
        "cluster_delivery_patterns.csv",
        index = False
    )

    delivery_tests.to_csv(
        OUTCOME_OUT /
        "cluster_delivery_tests.csv",
        index = False
    )

    print("\nDELIVERY ASSOCIATION TESTS")

    print(
        delivery_tests.round(4)
        .to_string(index = False)
    )

    return delivery_summary


#Competition-level outcome analysis
def analyze_competition_outcomes(data):
    rows = []

    groups = data.groupby(
        ["competition", "cluster"]
    )

    for (competition, cluster), subset in groups:
        n = len(subset)
        shots = int(subset["shot"].sum())
        lower, upper = wilson_interval(
            shots, n
        )

        rows.append({
            "competition": competition,
            "cluster": cluster,
            "cluster_name":
                CLUSTER_NAMES[cluster],

            "corners": n,
            "shots": shots,
            "shot_rate": shots / n,
            "shot_ci_lower": lower,
            "shot_ci_upper": upper,

            "goals":
                subset["any_goal"].sum(),

            "goal_rate":
                subset["any_goal"].mean(),

            "mean_xg":
                subset["total_xg"].mean()

        })

    summary = pd.DataFrame(rows)

    summary.to_csv(
        OUTCOME_OUT /
        "competition_cluster_outcomes.csv",
        index=False
    )

    print("\nOUTCOMES BY COMPETITION")

    print(
        summary.round(4).to_string(index=False)
    )

    return summary


#Outcome-window sensitivity
def analyze_window_sensitivity(data):
    windows = {
        "10 seconds": "shot_10s",
        "Primary (15 seconds)": "shot",
        "20 seconds": "shot_20s",
        "60 seconds": "shot_60s"
    }

    rows = []

    for window, column in windows.items():
        for cluster, subset in data.groupby(
            "cluster"
        ):
            n = len(subset)
            shots = int(subset[column].sum())
            lower, upper = wilson_interval(
                shots, n
            )

            rows.append({
                "window": window,
                "cluster": cluster,
                "cluster_name":
                    CLUSTER_NAMES[cluster],

                "corners": n,
                "shot_corners": shots,
                "shot_rate": shots / n,
                "ci_lower": lower,
                "ci_upper": upper

            })

    summary = pd.DataFrame(rows)

    summary.to_csv(
        OUTCOME_OUT /
        "outcome_window_sensitivity.csv",
        index=False
    )

    print("\nOUTCOME WINDOW SENSITIVITY")

    print(
        summary.round(4).to_string(index=False)
    )

    return summary


#Plot outcome rates
def save_figure(fig, filename):
    fig.tight_layout()

    fig.savefig(
        OUTCOME_OUT / filename,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)
    print(f"Saved: {filename}")


def plot_outcome_rates(summary):
    fig, axes = plt.subplots(
        1, 2,
        figsize=(12, 5)
    )

    metrics = [
        ("shot", "Shot conversion rate"),
        ("goal", "Goal conversion rate")
    ]

    for ax, (metric, title) in zip(
        axes, metrics
    ):
        values = summary[
            f"{metric}_rate"
        ].to_numpy() * 100

        lower = summary[
            f"{metric}_ci_lower"
        ].to_numpy() * 100

        upper = summary[
            f"{metric}_ci_upper"
        ].to_numpy() * 100

        errors = np.maximum(
            np.vstack([
                values - lower,
                upper - values
            ]),
            0
        )

        ax.bar(
            [0, 1],
            values,
            yerr=errors,
            capsize=6,
            color=[
                CLUSTER_COLORS[0],
                CLUSTER_COLORS[1]
            ]
        )

        for i, value in enumerate(values):
            ax.text(
                i,
                upper[i] + 0.8,
                f"{value:.1f}%",
                ha="center"
            )

        ax.set_xticks([0, 1])

        ax.set_xticklabels([
            f"Deep central\n"
            f"n={summary.iloc[0]['total_corners']}",

            f"Goal-side central\n"
            f"n={summary.iloc[1]['total_corners']}"
        ])

        ax.set_ylabel("Percentage of corners")
        ax.set_title(title)
        ax.set_ylim(
            0,
            max(upper) * 1.25 + 2
        )

        ax.grid(axis="y", alpha=0.2)

    fig.suptitle(
        "Corner Outcomes by Spatial Setup\n"
        "95% Wilson confidence intervals"
    )

    save_figure(
        fig,
        "01_cluster_outcome_rates.png"
    )


#Plot expected goals
def plot_xg_comparison(summary):
    fig, axes = plt.subplots(
        1, 2,
        figsize=(11, 5)
    )

    metrics = [
        (
            "mean_xg_per_corner",
            "Mean xG per corner"
        ),

        (
            "mean_xg_given_shot",
            "Mean total xG given a shot"
        )

    ]

    for ax, (column, title) in zip(
        axes, metrics
    ):
        bars = ax.bar(
            summary["cluster_name"],
            summary[column],
            color=[
                CLUSTER_COLORS[0],
                CLUSTER_COLORS[1]
            ]
        )

        ax.bar_label(
            bars,
            fmt="%.3f",
            padding=3
        )

        ax.set_title(title)
        ax.set_ylabel("Expected goals")
        ax.grid(axis="y", alpha=0.2)
        ax.margins(y=0.15)

    save_figure(
        fig,
        "02_cluster_xg_comparison.png"
    )


#Plot delivery patterns
def plot_delivery_distribution(data):
    counts = pd.crosstab(
        data["cluster_name"],
        data["delivery_type"].fillna("unknown")
    )

    percentages = counts.div(
        counts.sum(axis=1),
        axis=0
    ) * 100

    fig, ax = plt.subplots(
        figsize=(10, 5)
    )

    percentages.plot(
        kind="barh",
        stacked=True,
        ax=ax
    )

    ax.set_xlim(0, 100)
    ax.set_xlabel("Percentage of corners")
    ax.set_ylabel("Spatial setup")
    ax.set_title(
        "Corner Delivery Types by Spatial Cluster"
    )

    ax.legend(
        title="Delivery type",
        bbox_to_anchor=(1.02, 1),
        loc="upper left"
    )

    save_figure(
        fig,
        "03_cluster_delivery_distribution.png"
    )


#Plot window sensitivity
def plot_window_sensitivity(summary):
    order = [
        "10 seconds",
        "Primary (15 seconds)",
        "20 seconds",
        "60 seconds"
    ]

    fig, ax = plt.subplots(
        figsize=(10, 5)
    )

    positions = np.arange(len(order))

    for cluster in [0, 1]:
        subset = summary[
            summary["cluster"] == cluster
        ].set_index("window").loc[order]

        values = (
            subset["shot_rate"].to_numpy() * 100
        )

        lower = (
            subset["ci_lower"].to_numpy() * 100
        )

        upper = (
            subset["ci_upper"].to_numpy() * 100
        )

        ax.plot(
            positions,
            values,
            marker="o",
            linewidth=2,
            color=CLUSTER_COLORS[cluster],
            label=CLUSTER_NAMES[cluster]
        )

        ax.fill_between(
            positions,
            lower,
            upper,
            color=CLUSTER_COLORS[cluster],
            alpha=0.15
        )

    ax.set_xticks(positions)
    ax.set_xticklabels(order)
    ax.set_ylabel("Shot rate (%)")

    ax.set_title(
        "Shot Rate Sensitivity to Outcome Window"
    )

    ax.legend()
    ax.grid(alpha=0.2)

    save_figure(
        fig,
        "04_outcome_window_sensitivity.png"
    )


#Main
def main():
    print(
        "PHASE 3: SPATIAL CLUSTER OUTCOME ANALYSIS"
    )

    print("=" * 60)
    data = load_data()
    summary = summarize_outcomes(data)
    compare_binary_outcomes(data)
    run_logistic_regression(data)
    analyze_delivery_patterns(data)
    analyze_competition_outcomes(data)

    window_summary = (
        analyze_window_sensitivity(data)
    )

    print("\nGENERATING OUTCOME VISUALIZATIONS")
    print("=" * 60)
    plot_outcome_rates(summary)
    plot_xg_comparison(summary)
    plot_delivery_distribution(data)
    plot_window_sensitivity(window_summary)
    print("\nOUTCOME ANALYSIS COMPLETE")
    print("=" * 60)
    print(f"Results saved to: {OUTCOME_OUT}")

if __name__ == "__main__":
    main()
