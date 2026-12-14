
from pathlib import Path

import pandas as pd
from scipy.stats import chi2_contingency


# ---------------------------------------------------------
# 1. File locations
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = BASE_DIR / "outputs" / "premier_league_2015_2016"

CORNERS_FILE = OUTPUT_DIR / "corners.csv"
SEQUENCES_FILE = OUTPUT_DIR / "corner_sequences.csv"

RESULTS_DIR = OUTPUT_DIR / "team_analysis"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------
# 2. Load the two datasets
# ---------------------------------------------------------

corners = pd.read_csv(CORNERS_FILE)
sequences = pd.read_csv(SEQUENCES_FILE)

print("Loaded corner deliveries:", len(corners))
print("Loaded corner sequences:", len(sequences))


# ---------------------------------------------------------
# 3. Check required columns
# ---------------------------------------------------------

corner_columns = [
    "corner_id",
    "attacking_team",
    "corner_kind",
    "delivery_type",
    "target_zone",
]

sequence_columns = [
    "corner_id",
    "attacking_team",
    "match_id",
    "shot",
    "goal",
    "eligible",
]

for column in corner_columns:
    if column not in corners.columns:
        raise ValueError(f"Missing column in corners.csv: {column}")

for column in sequence_columns:
    if column not in sequences.columns:
        raise ValueError(f"Missing column in corner_sequences.csv: {column}")


# ---------------------------------------------------------
# 4. Check IDs and join the datasets
# ---------------------------------------------------------

if corners["corner_id"].duplicated().any():
    raise ValueError("Duplicate corner_id values found in corners.csv")

if sequences["corner_id"].duplicated().any():
    raise ValueError("Duplicate corner_id values found in corner_sequences.csv")

merged = corners.merge(
    sequences[
        [
            "corner_id",
            "shot",
            "goal",
            "eligible",
        ]
    ],
    on="corner_id",
    how="inner",
    validate="one_to_one",
)

if len(merged) != len(corners):
    raise ValueError(
        "Not every corner delivery matched a sequence. "
        f"Corners: {len(corners)}, matched: {len(merged)}"
    )

print("Successfully matched records:", len(merged))


# ---------------------------------------------------------
# 5. Keep eligible corner passes only
# ---------------------------------------------------------

analysis = merged[
    (merged["corner_kind"] == "pass")
    & (merged["eligible"] == 1)
].copy()

analysis["shot"] = analysis["shot"].astype(int)
analysis["goal"] = analysis["goal"].astype(int)

# Treat missing categories as an explicit category.
analysis["delivery_type"] = (
    analysis["delivery_type"].fillna("unknown")
)

analysis["target_zone"] = (
    analysis["target_zone"].fillna("unknown")
)

print("\nEligible corner passes:", len(analysis))
print("Teams:", analysis["attacking_team"].nunique())
print("Matches:", analysis["match_id"].nunique())


# ---------------------------------------------------------
# 6. Create overall team statistics
# ---------------------------------------------------------

team_summary = (
    analysis.groupby("attacking_team")
    .agg(
        corners=("corner_id", "count"),
        shots=("shot", "sum"),
        goals=("goal", "sum"),
        matches=("match_id", "nunique"),
    )
    .reset_index()
)

team_summary["shot_rate_percent"] = (
    team_summary["shots"] / team_summary["corners"] * 100
)

team_summary["goal_rate_percent"] = (
    team_summary["goals"] / team_summary["corners"] * 100
)

team_summary = team_summary.sort_values(
    "corners", ascending=False
)

team_summary.to_csv(
    RESULTS_DIR / "team_summary.csv",
    index=False,
)


# ---------------------------------------------------------
# 7. Calculate team delivery preferences
# ---------------------------------------------------------

def create_preference_table(data, category_column):
    """
    Calculate each team's category counts and percentages.
    """

    counts = pd.crosstab(
        data["attacking_team"],
        data[category_column],
    )

    percentages = counts.div(
        counts.sum(axis=1), axis=0
    ) * 100

    counts.to_csv(
        RESULTS_DIR / f"{category_column}_counts.csv"
    )

    percentages.to_csv(
        RESULTS_DIR / f"{category_column}_percentages.csv"
    )

    return counts, percentages


delivery_counts, delivery_percentages = create_preference_table(
    analysis,
    "delivery_type",
)

target_counts, target_percentages = create_preference_table(
    analysis,
    "target_zone",
)


# ---------------------------------------------------------
# 8. Chi-square test and Cramer's V
# ---------------------------------------------------------

def run_team_preference_test(data, category_column):
    """
    Test whether category preferences differ across teams.

    The contingency table contains teams as rows and
    delivery types or target zones as columns.
    """

    contingency_table = pd.crosstab(
        data["attacking_team"],
        data[category_column],
    )

    chi2, p_value, degrees_freedom, expected = chi2_contingency(
        contingency_table
    )

    n = contingency_table.to_numpy().sum()

    rows, columns = contingency_table.shape

    # Cramer's V measures the strength of association.
    denominator = n * min(rows - 1, columns - 1)

    cramers_v = (
        (chi2 / denominator) ** 0.5
        if denominator > 0
        else float("nan")
    )

    # Check expected cell counts for chi-square assumptions.
    expected_values = expected.flatten()

    expected_below_5 = (
        expected_values < 5
    ).sum()

    expected_below_1 = (
        expected_values < 1
    ).sum()

    expected_below_5_percent = (
        expected_below_5 / len(expected_values) * 100
    )

    return {
        "variable": category_column,
        "teams": rows,
        "categories": columns,
        "observations": n,
        "chi_square": chi2,
        "degrees_of_freedom": degrees_freedom,
        "p_value": p_value,
        "cramers_v": cramers_v,
        "minimum_expected_count": expected_values.min(),
        "cells_below_5": expected_below_5,
        "percent_cells_below_5": expected_below_5_percent,
        "cells_below_1": expected_below_1,
    }


delivery_test = run_team_preference_test(
    analysis,
    "delivery_type",
)

target_test = run_team_preference_test(
    analysis,
    "target_zone",
)

test_results = pd.DataFrame(
    [delivery_test, target_test]
)

test_results.to_csv(
    RESULTS_DIR / "chi_square_tests.csv",
    index=False,
)


# ---------------------------------------------------------
# 9. Save a readable analysis report
# ---------------------------------------------------------

report_lines = [
    "# Premier League 2015/2016 Team Corner Analysis",
    "",
    "## Dataset",
    "",
    f"- Eligible corner passes: {len(analysis)}",
    f"- Teams: {analysis['attacking_team'].nunique()}",
    f"- Matches represented: {analysis['match_id'].nunique()}",
    "- Season: Premier League 2015/2016",
    "- Direct corner shots are excluded.",
    "",
    "## Team summary",
    "",
    team_summary.round(2).to_string(index=False),
    "",
    "## Chi-square tests of team preferences",
    "",
]

for result in [delivery_test, target_test]:
    report_lines.extend([
        f"### {result['variable']}",
        "",
        f"- Teams: {result['teams']}",
        f"- Categories: {result['categories']}",
        f"- Observations: {result['observations']}",
        f"- Chi-square statistic: {result['chi_square']:.4f}",
        f"- Degrees of freedom: {result['degrees_of_freedom']}",
        f"- p-value: {result['p_value']:.6g}",
        f"- Cramer's V: {result['cramers_v']:.4f}",
        f"- Minimum expected count: {result['minimum_expected_count']:.4f}",
        f"- Expected cells below 5: {result['cells_below_5']} "
        f"({result['percent_cells_below_5']:.2f}%)",
        f"- Expected cells below 1: {result['cells_below_1']}",
        "",
    ])

report_lines.extend([
    "## Interpretation notes",
    "",
    "- The chi-square tests assess whether corner-category "
    "distributions differ across teams.",
    "- Cramer's V describes the strength of the association.",
    "- A small p-value indicates evidence that preferences "
    "are not distributed identically across teams.",
    "- Expected cell counts must be inspected before relying "
    "on the chi-square approximation.",
    "- These are descriptive team comparisons, not causal results.",
    "- Shot rates describe observed outcomes and do not establish "
    "that a team's delivery preference caused those outcomes.",
    "",
    "## Output files",
    "",
    "- team_summary.csv",
    "- delivery_type_counts.csv",
    "- delivery_type_percentages.csv",
    "- target_zone_counts.csv",
    "- target_zone_percentages.csv",
    "- chi_square_tests.csv",
])

report_path = RESULTS_DIR / "team_analysis_report.md"

report_path.write_text(
    "\n".join(report_lines),
    encoding="utf-8",
)


# ---------------------------------------------------------
# 10. Print results
# ---------------------------------------------------------

print("\nTEAM SUMMARY")
print(team_summary.round(2).to_string(index=False))

print("\nCHI-SQUARE TEST RESULTS")
print(test_results.round(4).to_string(index=False))

print("\nAnalysis completed.")
print("Results saved to:", RESULTS_DIR)
