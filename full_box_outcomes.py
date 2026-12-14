from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import cluster_outcomes as co



#Configuration
BASE_DIR = Path(__file__).resolve().parent
OUT = BASE_DIR / "outputs"
PHASE3_OUT = OUT / "phase3"
CLUSTER_OUT = PHASE3_OUT / "clustering"
PRIMARY_OUT = PHASE3_OUT / "outcomes"

SENSITIVITY_OUT = (
    PHASE3_OUT / "outcome_sensitivity"
)

SENSITIVITY_OUT.mkdir(
    parents=True,
    exist_ok=True
)

CLUSTER_NAMES = {
    0: "Deep central",
    1: "Goal-side central"
}

CLUSTER_COLORS = {
    0: "#2563eb",
    1: "#0d9488"
}

EXPERIMENT_NAMES = {
    "primary": "Primary (513)",
    "full_box": "Full-box (90)",
    "shared_primary": "Shared: primary labels",
    "shared_full_box": "Shared: full-box labels"
}


#Load datasets
def load_datasets():
    primary = pd.read_csv(
        PRIMARY_OUT /
        "cluster_outcome_dataset.csv"
    )

    full_assignments = pd.read_csv(
        CLUSTER_OUT /
        "full_box_cluster_assignments.csv"
    )

    corners = pd.read_csv(
        OUT / "corners.csv"
    )

    sequences = pd.read_csv(
        OUT / "corner_sequences.csv"
    )

    assert primary["corner_id"].is_unique
    assert full_assignments["corner_id"].is_unique
    assert corners["corner_id"].is_unique
    assert sequences["corner_id"].is_unique
    assert set(primary["cluster"]) == {0, 1}
    assert set(full_assignments["cluster"]) == {0, 1}

    print(f"Primary corners: {len(primary)}")
    print(
        f"Full-box assignments: "
        f"{len(full_assignments)}"
    )

    print(f"Original corners: {len(corners)}")
    print(f"Corner sequences: {len(sequences)}")

    return (
        primary,
        full_assignments,
        corners,
        sequences
    )


# Align full-box cluster labels
def align_cluster_labels(primary, full_assignments):
    shared = primary[
        ["corner_id", "cluster"]
    ].merge(
        full_assignments[
            ["corner_id", "cluster"]
        ],
        on="corner_id",
        suffixes=("_primary", "_full"),
        validate="one_to_one"
    )

    assert len(shared) > 0

    direct_agreement = (
        shared["cluster_primary"]
        == shared["cluster_full"]
    ).sum()

    reversed_agreement = (
        shared["cluster_primary"]
        == 1 - shared["cluster_full"]
    ).sum()

    aligned = full_assignments.copy()

    aligned["original_cluster"] = (
        aligned["cluster"]
    )

    if reversed_agreement > direct_agreement:

        aligned["cluster"] = (
            1 - aligned["cluster"]
        )

        print("Full-box cluster labels reversed")

    else:

        print("Cluster labels already aligned")

    shared = primary[
        ["corner_id", "cluster"]
    ].merge(
        aligned[
            ["corner_id", "cluster"]
        ],
        on="corner_id",
        suffixes=("_primary", "_full"),
        validate="one_to_one"
    )

    shared["agreement"] = (
        shared["cluster_primary"]
        == shared["cluster_full"]
    )

    print(f"\nShared corners: {len(shared)}")

    print(
        f"Matching cluster labels: "
        f"{shared['agreement'].sum()}"
    )

    print(
        f"Agreement: "
        f"{shared['agreement'].mean():.2%}"
    )

    print(
        pd.crosstab(
            shared["cluster_primary"],
            shared["cluster_full"]
        )
    )

    shared.to_csv(
        SENSITIVITY_OUT /
        "shared_cluster_label_agreement.csv",
        index=False
    )

    return aligned, shared


#Build full-box outcome dataset
def build_full_box_dataset(assignments, corners, sequences):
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
            ["corner_id"] + co.DELIVERY_COLUMNS
        ],
        on="corner_id",
        how="left",
        validate="one_to_one",
        indicator=True
    )

    assert data["_merge"].eq("both").all()
    data = data.drop(columns="_merge")

    data = data.merge(
        sequences[
            ["corner_id"] + co.OUTCOME_COLUMNS
        ],
        on="corner_id",
        how="left",
        validate="one_to_one",
        indicator=True
    )

    assert data["_merge"].eq("both").all()
    data = data.drop(columns="_merge")
    assert len(data) == len(assignments)
    excluded = data["eligible"].ne(1).sum()

    print(
        f"\nIneligible full-box sequences: "
        f"{excluded}"
    )

    data = data[
        data["eligible"] == 1
    ].copy()

    binary_columns = [
        "shot",
        "goal",
        "own_goal",
        "second_phase_shot",
        "shot_10s",
        "shot_20s",
        "shot_60s"
    ]

    for column in binary_columns:
        assert data[column].isin([0, 1]).all(), (
            f"Invalid values in {column}"
        )

    assert data["shot_count"].notna().all()
    assert data["shot_count"].ge(0).all()
    assert (
        data["shot_count"].gt(0)
        == data["shot"].eq(1)
    ).all()

    #No-shot corners have zero shot-generated xG.
    data.loc[
        data["shot"] == 0,
        "total_xg"
    ] = 0.0

    #Avoid double-counting own goals.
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

    assert data["corner_id"].is_unique
    assert set(data["cluster"]) == {0, 1}

    print(
        f"Eligible full-box corners: {len(data)}"
    )

    print(
        data["cluster"]
        .value_counts()
        .sort_index()
    )

    print("Full-box validation checks passed")

    return data


#Construct shared-corner datasets
def build_shared_datasets(primary, full_box):
    shared_ids = (
        set(primary["corner_id"])
        & set(full_box["corner_id"])
    )

    shared_primary = primary[
        primary["corner_id"].isin(shared_ids)
    ].copy()

    shared_full = full_box[
        full_box["corner_id"].isin(shared_ids)
    ].copy()

    shared_primary = shared_primary.sort_values(
        "corner_id"
    ).reset_index(drop=True)

    shared_full = shared_full.sort_values(
        "corner_id"
    ).reset_index(drop=True)

    assert shared_primary["corner_id"].equals(
        shared_full["corner_id"]
    )

    # Outcomes must be identical because these are the exact same corners.
    for column in [
        "shot",
        "goal",
        "any_goal",
        "shot_count"
    ]:
        assert np.array_equal(
            shared_primary[column].to_numpy(),
            shared_full[column].to_numpy()
        )

    assert np.allclose(
        shared_primary["total_xg"],
        shared_full["total_xg"],
        equal_nan=True
    )

    print(
        f"\nShared eligible corners: "
        f"{len(shared_primary)}"
    )

    print(
        "Shared-corner outcome checks passed"
    )

    return shared_primary, shared_full


#Run outcome analysis for an experiment
def run_experiment(data, experiment, detailed = False):
    experiment_out = (
        SENSITIVITY_OUT / experiment
    )

    experiment_out.mkdir(
        parents=True,
        exist_ok=True
    )

    print("\n" + "=" * 60)
    print(
        f"EXPERIMENT: {experiment.upper()}"
    )

    print("=" * 60)
    print(f"Corners: {len(data)}")
    print(
        f"Matches: {data['match_key'].nunique()}"
    )

    original_out = co.OUTCOME_OUT

    try:
        #Redirect existing functions to the current experiment's output folder.
        co.OUTCOME_OUT = experiment_out

        data.to_csv(
            experiment_out /
            "cluster_outcome_dataset.csv",
            index=False
        )

        summary = co.summarize_outcomes(data)
        tests = co.compare_binary_outcomes(data)
        delivery = co.analyze_delivery_patterns(
            data
        )

        if detailed:
            co.analyze_competition_outcomes(
                data
            )

            windows = (
                co.analyze_window_sensitivity(
                    data
                )
            )

            co.plot_outcome_rates(summary)
            co.plot_xg_comparison(summary)
            co.plot_delivery_distribution(data)
            co.plot_window_sensitivity(windows)

    finally:
        #Restore the original output directory.
        co.OUTCOME_OUT = original_out

    summary.insert(
        0,
        "experiment",
        experiment
    )

    tests.insert(
        0,
        "experiment",
        experiment
    )

    delivery.insert(
        0,
        "experiment",
        experiment
    )

    return summary, tests, delivery


#Build consolidated comparison
def build_comparison(summaries, tests):
    comparison = pd.concat(
        summaries,
        ignore_index=True
    )

    comparison.to_csv(
        SENSITIVITY_OUT /
        "outcome_sensitivity_comparison.csv",
        index=False
    )

    combined_tests = pd.concat(
        tests,
        ignore_index=True
    )

    combined_tests.to_csv(
        SENSITIVITY_OUT /
        "outcome_sensitivity_tests.csv",
        index=False
    )

    rows = []

    for experiment, subset in comparison.groupby(
        "experiment",
        sort=False
    ):
        deep = subset.loc[
            subset["cluster"] == 0
        ].iloc[0]

        goal_side = subset.loc[
            subset["cluster"] == 1
        ].iloc[0]

        rows.append({
            "experiment": experiment,

            "total_corners":
                int(subset["total_corners"].sum()),

            "deep_corners":
                int(deep["total_corners"]),

            "goal_side_corners":
                int(goal_side["total_corners"]),

            "deep_shot_rate":
                deep["shot_rate"],

            "goal_side_shot_rate":
                goal_side["shot_rate"],

            "shot_difference_pp":
                (
                    goal_side["shot_rate"]
                    - deep["shot_rate"]
                ) * 100,

            "deep_goal_rate":
                deep["goal_rate"],

            "goal_side_goal_rate":
                goal_side["goal_rate"],

            "goal_difference_pp":
                (
                    goal_side["goal_rate"]
                    - deep["goal_rate"]
                ) * 100,

            "deep_mean_xg":
                deep["mean_xg_per_corner"],

            "goal_side_mean_xg":
                goal_side["mean_xg_per_corner"],

            "xg_difference":
                (
                    goal_side["mean_xg_per_corner"]
                    - deep["mean_xg_per_corner"]
                )

        })

    differences = pd.DataFrame(rows)

    differences.to_csv(
        SENSITIVITY_OUT /
        "outcome_rate_differences.csv",
        index=False
    )

    print("\nOUTCOME SENSITIVITY COMPARISON")

    print("=" * 60)

    print(
        differences.round(4)
        .to_string(index=False)
    )

    print("\nEXPLORATORY STATISTICAL TESTS")

    print(
        combined_tests.round(4)
        .to_string(index=False)
    )

    return comparison, differences


#Compare delivery characteristics
def compare_delivery_patterns(deliveries):
    combined = pd.concat(
        deliveries,
        ignore_index=True
    )

    combined.to_csv(
        SENSITIVITY_OUT /
        "delivery_sensitivity_comparison.csv",
        index=False
    )

    selected = combined[
        (
            combined["feature"].eq(
                "delivery_type"
            )
            & combined["category"].isin(
                ["inswinging", "outswinging"]
            )
        )

        |

        (
            combined["feature"].eq(
                "target_zone"
            )
            & combined["category"].isin(
                [
                    "penalty_spot_area",
                    "near_post",
                    "central_six_yard"
                ]
            )
        )

    ]

    table = selected.pivot_table(
        index=["feature", "category"],
        columns=["experiment", "cluster"],
        values="percentage",
        aggfunc="first"
    )

    table.to_csv(
        SENSITIVITY_OUT /
        "key_delivery_comparison.csv"
    )

    print("\nKEY DELIVERY PATTERN COMPARISON")
    print("=" * 60)
    print(
        table.round(2).to_string()
    )

    return combined


#Plot outcome sensitivity
def save_figure(fig, filename):
    fig.tight_layout()

    fig.savefig(
        SENSITIVITY_OUT / filename,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)
    print(f"Saved: {filename}")


def plot_outcome_sensitivity(comparison):
    experiments = [
        "primary",
        "full_box",
        "shared_primary",
        "shared_full_box"
    ]

    positions = np.arange(len(experiments))
    width = 0.35
    fig, axes = plt.subplots(
        1, 2,
        figsize=(15, 6)
    )

    metrics = [
        ("shot", "Shot production rate"),
        ("goal", "Goal production rate")
    ]

    for ax, (metric, title) in zip(
        axes, metrics
    ):
        for cluster in [0, 1]:
            subset = comparison[
                comparison["cluster"] == cluster
            ].set_index(
                "experiment"
            ).loc[experiments]

            values = (
                subset[f"{metric}_rate"]
                .to_numpy() * 100
            )

            lower = (
                subset[f"{metric}_ci_lower"]
                .to_numpy() * 100
            )

            upper = (
                subset[f"{metric}_ci_upper"]
                .to_numpy() * 100
            )

            errors = np.maximum(
                np.vstack([
                    values - lower,
                    upper - values
                ]),
                0
            )

            offset = (
                -width / 2
                if cluster == 0
                else width / 2
            )

            ax.bar(
                positions + offset,
                values,
                width,
                yerr=errors,
                capsize=4,
                color=CLUSTER_COLORS[cluster],
                label=CLUSTER_NAMES[cluster]
            )

        ax.set_xticks(positions)
        ax.set_xticklabels(
            [
                EXPERIMENT_NAMES[e]
                for e in experiments
            ],
            rotation=25,
            ha="right"
        )

        ax.set_ylabel("Percentage of corners")
        ax.set_title(title)
        ax.grid(axis="y", alpha=0.2)
        ax.legend()

    fig.suptitle(
        "Corner Outcome Sensitivity Analysis\n"
        "95% Wilson confidence intervals"
    )

    save_figure(
        fig,
        "01_outcome_sensitivity_comparison.png"
    )


#Plot shot rate differences
def plot_rate_differences(differences):
    fig, ax = plt.subplots(
        figsize=(10, 6)
    )

    labels = [
        EXPERIMENT_NAMES[e]
        for e in differences["experiment"]
    ]

    values = differences[
        "shot_difference_pp"
    ].to_numpy()

    colors = [
        CLUSTER_COLORS[1]
        if value >= 0
        else CLUSTER_COLORS[0]
        for value in values
    ]

    bars = ax.barh(
        labels,
        values,
        color=colors
    )

    ax.bar_label(
        bars,
        fmt="%.2f pp",
        padding=5
    )

    ax.axvline(
        0,
        color="black",
        linewidth=1
    )

    ax.set_xlabel(
        "Goal-side minus deep central "
        "(percentage points)"
    )

    ax.set_title(
        "Sensitivity of Shot Rate Differences"
    )

    ax.grid(axis="x", alpha=0.2)

    ax.margins(x=0.25)

    save_figure(
        fig,
        "02_shot_rate_differences.png"
    )


#Plot delivery sensitivity
def plot_delivery_sensitivity(delivery):
    experiments = [
        "primary",
        "full_box",
        "shared_primary",
        "shared_full_box"
    ]

    categories = [
        "inswinging",
        "outswinging"
    ]

    fig, axes = plt.subplots(
        1, 2,
        figsize=(14, 6)
    )

    positions = np.arange(len(experiments))
    width = 0.35

    for ax, category in zip(
        axes, categories
    ):
        for cluster in [0, 1]:
            subset = delivery[
                delivery["feature"].eq(
                    "delivery_type"
                )
                & delivery["category"].eq(
                    category
                )
                & delivery["cluster"].eq(
                    cluster
                )
            ]

            values = (
                subset.set_index("experiment")
                ["percentage"]
                .reindex(experiments)
                .fillna(0)
                .to_numpy()
            )

            offset = (
                -width / 2
                if cluster == 0
                else width / 2
            )

            ax.bar(
                positions + offset,
                values,
                width,
                color=CLUSTER_COLORS[cluster],
                label=CLUSTER_NAMES[cluster]
            )

        ax.set_xticks(positions)
        ax.set_xticklabels(
            [
                EXPERIMENT_NAMES[e]
                for e in experiments
            ],
            rotation=25,
            ha="right"
        )

        ax.set_ylim(0, 100)
        ax.set_ylabel("Percentage of corners")
        ax.set_title(
            category.capitalize()
        )

        ax.legend()
        ax.grid(axis="y", alpha=0.2)

    fig.suptitle(
        "Delivery Technique Sensitivity"
    )

    save_figure(
        fig,
        "03_delivery_sensitivity.png"
    )


#Main
def main():
    print(
        "PHASE 3: FULL-BOX OUTCOME "
        "SENSITIVITY ANALYSIS"
    )

    print("=" * 60)
    (
        primary,
        full_assignments,
        corners,
        sequences
    ) = load_datasets()

    full_assignments, shared_labels = (
        align_cluster_labels(
            primary,
            full_assignments
        )
    )

    full_box = build_full_box_dataset(
        full_assignments,
        corners,
        sequences
    )

    shared_primary, shared_full = (
        build_shared_datasets(
            primary,
            full_box
        )
    )

    experiments = {
        "primary": primary,
        "full_box": full_box,
        "shared_primary": shared_primary,
        "shared_full_box": shared_full
    }

    summaries = []
    tests = []
    deliveries = []

    for experiment, data in experiments.items():
        summary, test, delivery = run_experiment(
            data,
            experiment,
            detailed=(experiment == "full_box")
        )

        summaries.append(summary)
        tests.append(test)
        deliveries.append(delivery)

    comparison, differences = build_comparison(
        summaries,
        tests
    )

    delivery_comparison = (
        compare_delivery_patterns(deliveries)
    )

    print("\nGENERATING SENSITIVITY PLOTS")
    plot_outcome_sensitivity(comparison)
    plot_rate_differences(differences)
    plot_delivery_sensitivity(
        delivery_comparison
    )

    print("\nSENSITIVITY ANALYSIS COMPLETE")
    print("=" * 60)
    print(
        f"Results saved to: {SENSITIVITY_OUT}"
    )

if __name__ == "__main__":
    main()
