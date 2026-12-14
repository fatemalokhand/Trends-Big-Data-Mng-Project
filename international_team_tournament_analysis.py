
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency, random_table


# ---------------------------------------------------------
# 1. File locations and settings
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "outputs" / "corners.csv"

RESULTS_DIR = BASE_DIR / "outputs" / "international_team_analysis"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

MIN_CORNERS = 20

MONTE_CARLO_SIMULATIONS = 100_000
MONTE_CARLO_BATCH_SIZE = 2_000
RANDOM_SEED = 20261214

SIGNIFICANCE_LEVEL = 0.05

COMPETITIONS = [
    "World Cup 2022",
    "Euro 2020",
]


# ---------------------------------------------------------
# 2. Load and validate the data
# ---------------------------------------------------------

corners = pd.read_csv(INPUT_FILE)

required_columns = [
    "corner_id",
    "competition",
    "attacking_team",
    "corner_kind",
    "delivery_type",
    "target_zone",
]

for column in required_columns:
    if column not in corners.columns:
        raise ValueError(f"Missing required column: {column}")

if corners["corner_id"].duplicated().any():
    raise ValueError("Duplicate corner IDs found.")

print("Loaded extracted corners:", len(corners))


# ---------------------------------------------------------
# 3. Keep eligible corner passes
# ---------------------------------------------------------

analysis = corners[
    (corners["corner_kind"] == "pass")
    & (corners["competition"].isin(COMPETITIONS))
].copy()

analysis["delivery_type"] = (
    analysis["delivery_type"].fillna("unknown")
)

analysis["target_zone"] = (
    analysis["target_zone"].fillna("unknown")
)

print("Eligible corner passes:", len(analysis))

print("\nEligible corners by competition:")
print(analysis["competition"].value_counts().to_string())


# ---------------------------------------------------------
# 4. Count corners for each team-tournament combination
# ---------------------------------------------------------

team_counts = (
    analysis.groupby(["competition", "attacking_team"])
    .agg(corners=("corner_id", "count"))
    .reset_index()
    .sort_values(
        ["competition", "corners"],
        ascending=[True, False],
    )
)

team_counts["meets_threshold"] = (
    team_counts["corners"] >= MIN_CORNERS
)

team_counts.to_csv(
    RESULTS_DIR / "team_tournament_corner_counts.csv",
    index=False,
)

qualifying_teams = team_counts[
    team_counts["meets_threshold"]
].copy()

print(f"\nMinimum corner threshold: {MIN_CORNERS}")

print("\nQualifying team-tournament combinations:")
print(qualifying_teams.to_string(index=False))


# ---------------------------------------------------------
# 5. Keep only qualifying team-tournament combinations
# ---------------------------------------------------------

analysis = analysis.merge(
    qualifying_teams[
        ["competition", "attacking_team"]
    ],
    on=["competition", "attacking_team"],
    how="inner",
    validate="many_to_one",
)

print("\nCorners retained for preference analysis:", len(analysis))


# ---------------------------------------------------------
# 6. Create team preference tables
# ---------------------------------------------------------

def create_preference_tables(data, category_column):
    """
    Save counts and percentages for each team
    separately within each competition.
    """

    counts = pd.crosstab(
        [
            data["competition"],
            data["attacking_team"],
        ],
        data[category_column],
    )

    percentages = counts.div(
        counts.sum(axis=1),
        axis=0,
    ) * 100

    counts.to_csv(
        RESULTS_DIR / f"{category_column}_counts.csv"
    )

    percentages.to_csv(
        RESULTS_DIR / f"{category_column}_percentages.csv"
    )

    return counts, percentages


delivery_counts, delivery_percentages = create_preference_tables(
    analysis,
    "delivery_type",
)

target_counts, target_percentages = create_preference_tables(
    analysis,
    "target_zone",
)


# ---------------------------------------------------------
# 7. Chi-square tests, Monte Carlo p-values and Cramer's V
# ---------------------------------------------------------

def run_preference_test(data, competition, category_column):
    """
    Compare qualifying teams within one competition.

    Rows: teams
    Columns: delivery types or target zones

    Uses a Monte Carlo test with fixed row and column totals
    to obtain a p-value that is more suitable for sparse tables.
    """

    subset = data[
        data["competition"] == competition
    ].copy()

    contingency_table = pd.crosstab(
        subset["attacking_team"],
        subset[category_column],
    )

    if contingency_table.shape[0] < 2:
        raise ValueError(
            f"Not enough qualifying teams for {competition} "
            f"and {category_column}."
        )

    if contingency_table.shape[1] < 2:
        raise ValueError(
            f"Not enough categories for {competition} "
            f"and {category_column}."
        )

    observed = contingency_table.to_numpy(dtype=float)

    # Calculate expected counts from row and column totals.
    row_totals = observed.sum(axis=1)
    column_totals = observed.sum(axis=0)

    n = observed.sum()

    expected = np.outer(
        row_totals,
        column_totals,
    ) / n

    # Calculate the observed Pearson chi-square statistic.
    chi2, asymptotic_p_value, degrees_freedom, _ = (
        chi2_contingency(
            observed,
            correction=False,
        )
    )

    # Calculate Cramer's V.
    rows, columns = observed.shape

    denominator = n * min(rows - 1, columns - 1)

    cramers_v = (
        (chi2 / denominator) ** 0.5
        if denominator > 0
        else float("nan")
    )

    # Expected-count diagnostics.
    expected_values = expected.flatten()

    below_5 = (expected_values < 5).sum()
    below_1 = (expected_values < 1).sum()

    # -----------------------------------------------------
    # Monte Carlo chi-square test
    # -----------------------------------------------------

    rng = np.random.default_rng(RANDOM_SEED)

    extreme_count = 0
    simulations_completed = 0

    while simulations_completed < MONTE_CARLO_SIMULATIONS:

        batch_size = min(
            MONTE_CARLO_BATCH_SIZE,
            MONTE_CARLO_SIMULATIONS - simulations_completed,
        )

        # Generate random contingency tables with the same
        # row and column totals as the observed table.
        simulated_tables = random_table.rvs(
            row_totals.astype(int),
            column_totals.astype(int),
            size=batch_size,
            random_state=rng,
        )

        # Calculate Pearson chi-square statistics.
        simulated_statistics = np.sum(
            (simulated_tables - expected) ** 2 / expected,
            axis=(1, 2),
        )

        # Count simulated statistics at least as large
        # as the observed statistic.
        extreme_count += np.count_nonzero(
            simulated_statistics >= chi2
        )

        simulations_completed += batch_size

    # Add-one correction avoids reporting a p-value of zero.
    monte_carlo_p_value = (
        (extreme_count + 1)
        / (MONTE_CARLO_SIMULATIONS + 1)
    )

    monte_carlo_standard_error = (
        (
            monte_carlo_p_value
            * (1 - monte_carlo_p_value)
            / MONTE_CARLO_SIMULATIONS
        ) ** 0.5
    )

    return {
        "competition": competition,
        "variable": category_column,
        "teams": rows,
        "categories": columns,
        "observations": int(n),
        "chi_square": chi2,
        "degrees_of_freedom": degrees_freedom,
        "p_value_asymptotic": asymptotic_p_value,
        "p_value_monte_carlo": monte_carlo_p_value,
        "monte_carlo_standard_error": monte_carlo_standard_error,
        "monte_carlo_simulations": MONTE_CARLO_SIMULATIONS,
        "cramers_v": cramers_v,
        "minimum_expected_count": expected_values.min(),
        "cells_below_5": below_5,
        "percent_cells_below_5": (
            below_5 / len(expected_values) * 100
        ),
        "cells_below_1": below_1,
    }


# ---------------------------------------------------------
# 8. Run four separate tests
# ---------------------------------------------------------

test_results = []

for competition in COMPETITIONS:

    for category_column in [
        "delivery_type",
        "target_zone",
    ]:

        print(
            f"\nRunning Monte Carlo test: "
            f"{competition} - {category_column}"
        )

        result = run_preference_test(
            analysis,
            competition,
            category_column,
        )

        test_results.append(result)


test_results = pd.DataFrame(test_results)


# ---------------------------------------------------------
# 8.1 Apply Holm correction for multiple comparisons
# ---------------------------------------------------------

def apply_holm_correction(results, p_column):
    """
    Apply the Holm-Bonferroni correction to a collection
    of p-values.

    Returns adjusted p-values in the original row order.
    """

    p_values = results[p_column].to_numpy()

    number_of_tests = len(p_values)

    sorted_indices = np.argsort(p_values)

    sorted_p_values = p_values[sorted_indices]

    multipliers = (
        number_of_tests - np.arange(number_of_tests)
    )

    adjusted_sorted = sorted_p_values * multipliers

    # Adjusted p-values must be non-decreasing.
    adjusted_sorted = np.maximum.accumulate(
        adjusted_sorted
    )

    adjusted_sorted = np.minimum(
        adjusted_sorted,
        1.0,
    )

    adjusted_p_values = np.empty(number_of_tests)

    adjusted_p_values[sorted_indices] = adjusted_sorted

    return adjusted_p_values


test_results["p_value_holm"] = apply_holm_correction(
    test_results,
    "p_value_monte_carlo",
)

test_results["significant_after_holm"] = (
    test_results["p_value_holm"] < SIGNIFICANCE_LEVEL
)


# Save updated results.
test_results.to_csv(
    RESULTS_DIR / "chi_square_tests.csv",
    index=False,
)


# ---------------------------------------------------------
# 9. Generate a readable report
# ---------------------------------------------------------

report_lines = [
    "# International Team-Tournament Corner Analysis",
    "",
    "## Method",
    "",
    "- Competitions are analyzed separately.",
    "- Only eligible corner passes are included.",
    f"- Teams must have at least {MIN_CORNERS} eligible corners.",
    "- Direct corner shots are excluded.",
    "- Delivery type and target zone are analyzed separately.",
    "- Pearson chi-square statistics compare qualifying teams.",
    "- Monte Carlo p-values use fixed row and column totals.",
    f"- Each test uses {MONTE_CARLO_SIMULATIONS:,} simulations.",
    "- Asymptotic p-values are retained for comparison.",
    "- Holm correction is applied across the four statistical tests.",
    "- Cramer's V measures the strength of association.",
    "",
    "## Eligible corner counts by team",
    "",
    team_counts.to_string(index=False),
    "",
    "## Qualifying teams",
    "",
    qualifying_teams.to_string(index=False),
    "",
    "## Chi-square tests and Cramer's V",
    "",
]

for _, result in test_results.iterrows():

    report_lines.extend([
        f"### {result['competition']} - {result['variable']}",
        "",
        f"- Qualifying teams: {int(result['teams'])}",
        f"- Categories: {int(result['categories'])}",
        f"- Observations: {int(result['observations'])}",
        f"- Chi-square statistic: {result['chi_square']:.4f}",
        f"- Degrees of freedom: {int(result['degrees_of_freedom'])}",
        f"- Asymptotic p-value: "
        f"{result['p_value_asymptotic']:.6g}",
        f"- Monte Carlo p-value: "
        f"{result['p_value_monte_carlo']:.6g}",
        f"- Holm-adjusted Monte Carlo p-value: "
        f"{result['p_value_holm']:.6g}",
        f"- Monte Carlo standard error: "
        f"{result['monte_carlo_standard_error']:.6g}",
        f"- Monte Carlo simulations: "
        f"{int(result['monte_carlo_simulations']):,}",
        f"- Cramer's V: {result['cramers_v']:.4f}",
        f"- Minimum expected count: "
        f"{result['minimum_expected_count']:.4f}",
        f"- Expected cells below 5: "
        f"{int(result['cells_below_5'])} "
        f"({result['percent_cells_below_5']:.2f}%)",
        f"- Expected cells below 1: "
        f"{int(result['cells_below_1'])}",
        f"- Significant after Holm correction: "
        f"{bool(result['significant_after_holm'])}",
        "",
    ])


report_lines.extend([
    "## Interpretation notes",
    "",
    "- The Holm-adjusted Monte Carlo p-value is the primary "
    "significance result.",
    "- The asymptotic p-value is provided for comparison.",
    "- The Monte Carlo test preserves the observed row and column totals.",
    "- Holm correction is applied across the four statistical tests.",
    "- Cramer's V describes the strength of the association.",
    "- Sparse expected counts are documented as a limitation.",
    "- A small adjusted p-value provides evidence that category "
    "distributions differ between qualifying teams within that competition.",
    "- Corners from the same match may be related; the test does not "
    "account for match-level dependence.",
    "- These comparisons do not establish causation.",
    "",
    "## Output files",
    "",
    "- team_tournament_corner_counts.csv",
    "- delivery_type_counts.csv",
    "- delivery_type_percentages.csv",
    "- target_zone_counts.csv",
    "- target_zone_percentages.csv",
    "- chi_square_tests.csv",
])


report_path = RESULTS_DIR / "international_team_analysis_report.md"

report_path.write_text(
    "\n".join(report_lines),
    encoding="utf-8",
)


# ---------------------------------------------------------
# 10. Print results
# ---------------------------------------------------------

print("\nCHI-SQUARE AND MONTE CARLO TEST RESULTS")

print(
    test_results[
        [
            "competition",
            "variable",
            "teams",
            "categories",
            "observations",
            "chi_square",
            "p_value_asymptotic",
            "p_value_monte_carlo",
            "p_value_holm",
            "monte_carlo_standard_error",
            "cramers_v",
            "percent_cells_below_5",
            "cells_below_1",
            "significant_after_holm",
        ]
    ].round(6).to_string(index=False)
)

print("\nAnalysis completed.")
print("Results saved to:", RESULTS_DIR)
