"""
Premier League 2015/16: outswinging vs inswinging corner regression.

This script:
1. Loads the saved corner-delivery and corner-sequence CSV files.
2. Verifies the one-to-one join using corner_id.
3. Keeps eligible inswinging and outswinging corner passes.
4. Reports shot counts and shot rates.
5. Fits logistic regression with score_state as a control and
   standard errors clustered by match_id.

Run from the project root:
    python premier_league_outswing_regression.py
"""

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


# ============================================================
# 1. CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = (
    BASE_DIR
    / "outputs"
    / "premier_league_2015_2016"
    / "regression"
)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CORNERS_FILE = (
    BASE_DIR
    / "outputs"
    / "premier_league_2015_2016"
    / "corners.csv"
)

SEQUENCES_FILE = (
    BASE_DIR
    / "outputs"
    / "premier_league_2015_2016"
    / "corner_sequences.csv"
)

SHOT_RATES_FILE = OUTPUT_DIR / "outswing_inswing_shot_rates.csv"
RESULTS_FILE = OUTPUT_DIR / "outswing_inswing_regression.csv"
SUMMARY_FILE = OUTPUT_DIR / "outswing_inswing_model_summary.txt"


# ============================================================
# 2. LOAD THE TWO SOURCE CSV FILES
# ============================================================

print("=" * 70)
print("PREMIER LEAGUE OUTSWINGING VS INSWINGING REGRESSION")
print("=" * 70)

if not CORNERS_FILE.exists():
    raise FileNotFoundError(f"Could not find: {CORNERS_FILE}")

if not SEQUENCES_FILE.exists():
    raise FileNotFoundError(f"Could not find: {SEQUENCES_FILE}")

corners = pd.read_csv(CORNERS_FILE)
sequences = pd.read_csv(SEQUENCES_FILE)

print(f"\nCorner delivery records loaded: {len(corners):,}")
print(f"Corner sequence records loaded: {len(sequences):,}")


# ============================================================
# 3. VERIFY THE JOIN
# ============================================================

required_corner_columns = [
    "corner_id",
    "match_id",
    "delivery_type",
    "score_state",
    "corner_side",
    "attacking_team",
]

required_sequence_columns = [
    "corner_id",
    "shot",
    "eligible",
]

for column in required_corner_columns:
    if column not in corners.columns:
        raise ValueError(
            f"Missing column in corners.csv: {column}"
        )

for column in required_sequence_columns:
    if column not in sequences.columns:
        raise ValueError(
            f"Missing column in corner_sequences.csv: {column}"
        )

if corners["corner_id"].isna().any():
    raise ValueError("corners.csv contains missing corner_id values.")

if sequences["corner_id"].isna().any():
    raise ValueError("corner_sequences.csv contains missing corner_id values.")

duplicate_corner_ids = corners["corner_id"].duplicated().sum()
duplicate_sequence_ids = sequences["corner_id"].duplicated().sum()

print("\nJOIN VALIDATION")
print("-" * 45)
print(f"Duplicate corner IDs in corners.csv: {duplicate_corner_ids}")
print(f"Duplicate corner IDs in corner_sequences.csv: {duplicate_sequence_ids}")

if duplicate_corner_ids > 0 or duplicate_sequence_ids > 0:
    raise ValueError(
        "The join cannot be treated as one-to-one because duplicate "
        "corner_id values were found."
    )

joined = corners.merge(
    sequences[["corner_id", "shot", "eligible"]],
    on="corner_id",
    how="outer",
    indicator=True,
    validate="one_to_one",
)

merge_counts = joined["_merge"].value_counts()

both_count = int(merge_counts.get("both", 0))
corners_only_count = int(merge_counts.get("left_only", 0))
sequences_only_count = int(merge_counts.get("right_only", 0))

print(f"Matched records: {both_count:,}")
print(f"Corner records without a sequence: {corners_only_count:,}")
print(f"Sequence records without a corner: {sequences_only_count:,}")

if corners_only_count > 0 or sequences_only_count > 0:
    raise ValueError(
        "The two files do not contain exactly matching corner_id values. "
        "Inspect the unmatched records before running the regression."
    )

if both_count != len(corners) or both_count != len(sequences):
    raise ValueError(
        "The joined record count does not match both source file counts."
    )

print("Join check passed: corner_id is a one-to-one match.")


# ============================================================
# 4. SELECT ELIGIBLE INSWINGING AND OUTSWINGING CORNERS
# ============================================================

# The direct corner shot and other non-eligible sequences are excluded.
# Short and straight deliveries are excluded from this comparison.

joined["eligible"] = pd.to_numeric(
    joined["eligible"],
    errors="raise",
)

joined["shot"] = pd.to_numeric(
    joined["shot"],
    errors="raise",
)

model_data = joined[
    (joined["_merge"] == "both")
    & (joined["eligible"] == 1)
    & joined["delivery_type"].isin(
        ["inswinging", "outswinging"]
    )
].copy()

if model_data.empty:
    raise ValueError(
        "No eligible inswinging or outswinging corners were found."
    )

required_model_columns = [
    "shot",
    "delivery_type",
    "score_state",
    "match_id",
]

missing_counts = model_data[required_model_columns].isna().sum()

print("\nMissing values in regression variables:")
print(missing_counts)

if missing_counts.any():
    raise ValueError(
        "Missing values were found in the regression variables. "
        "Inspect the data before proceeding."
    )

if not set(model_data["shot"].unique()).issubset({0, 1}):
    raise ValueError("The shot column must contain only 0 and 1.")

expected_delivery_types = {"inswinging", "outswinging"}

if set(model_data["delivery_type"].unique()) != expected_delivery_types:
    raise ValueError(
        "Both inswinging and outswinging deliveries must be present."
    )


# ============================================================
# 5. REPORT SAMPLE COUNTS AND SHOT RATES
# ============================================================

shot_rates = (
    model_data
    .groupby("delivery_type")
    .agg(
        corners=("shot", "size"),
        shots=("shot", "sum"),
        shot_rate=("shot", "mean"),
    )
    .reset_index()
)

shot_rates["no_shot"] = (
    shot_rates["corners"] - shot_rates["shots"]
)

shot_rates["shot_rate_percent"] = (
    shot_rates["shot_rate"] * 100
)

shot_rates.to_csv(SHOT_RATES_FILE, index=False)

number_of_corners = len(model_data)
number_of_matches = model_data["match_id"].nunique()

print("\nSHOT RATES BY DELIVERY TYPE")
print("-" * 70)

for _, row in shot_rates.iterrows():
    print(
        f"{row['delivery_type']:>12}: "
        f"{int(row['shots']):,}/{int(row['corners']):,} shots "
        f"({row['shot_rate_percent']:.2f}%)"
    )

print("\nFINAL REGRESSION SAMPLE")
print("-" * 45)
print(f"Eligible inswinging/outswinging corners: {number_of_corners:,}")
print(f"Unique matches: {number_of_matches:,}")
print(f"Teams: {model_data['attacking_team'].nunique():,}")

print("\nScore-state counts:")
print(model_data["score_state"].value_counts().to_string())


# ============================================================
# 6. FIT LOGISTIC REGRESSION
# ============================================================

# Dependent variable:
#   shot (1 = at least one attacking shot, 0 = no shot)
#
# Main independent variable:
#   delivery_type
#
# Reference delivery category:
#   inswinging
#
# Control variable:
#   score_state
#
# Clustered standard errors:
#   match_id
#
# No post-delivery destination or outcome variables are included.

formula = (
    'shot ~ '
    'C(delivery_type, Treatment(reference="inswinging")) '
    '+ C(score_state)'
)

print("\nMODEL FORMULA")
print("-" * 45)
print(formula)

print("\nFitting logistic regression...")

model = smf.logit(
    formula=formula,
    data=model_data,
)

result = model.fit(
    disp=False,
    cov_type="cluster",
    cov_kwds={
        "groups": model_data["match_id"],
    },
)

if not result.mle_retvals["converged"]:
    raise RuntimeError(
        "The logistic regression did not converge."
    )

print("Model converged successfully.")


# ============================================================
# 7. EXTRACT THE OUTSWINGING EFFECT
# ============================================================

target_term = (
    'C(delivery_type, '
    'Treatment(reference="inswinging"))[T.outswinging]'
)

if target_term not in result.params.index:
    raise KeyError(
        "Could not find the outswinging coefficient. "
        "Inspect the fitted model parameter names."
    )

coefficient = result.params[target_term]
standard_error = result.bse[target_term]
p_value = result.pvalues[target_term]

confidence_interval = result.conf_int().loc[target_term]

lower_coefficient = confidence_interval.iloc[0]
upper_coefficient = confidence_interval.iloc[1]

odds_ratio = np.exp(coefficient)
lower_odds_ratio = np.exp(lower_coefficient)
upper_odds_ratio = np.exp(upper_coefficient)


# ============================================================
# 8. DISPLAY THE MAIN RESULT
# ============================================================

print("\n")
print("=" * 70)
print("MAIN REGRESSION RESULT")
print("=" * 70)

print("\nComparison: Outswinging vs Inswinging")
print(f"Odds ratio:                 {odds_ratio:.4f}")
print(
    "95% confidence interval:   "
    f"[{lower_odds_ratio:.4f}, {upper_odds_ratio:.4f}]"
)
print(f"P-value:                    {p_value:.8g}")
print(f"Coefficient:                {coefficient:.4f}")
print(f"Clustered standard error:   {standard_error:.4f}")
print(f"Sample size:                {number_of_corners:,}")
print(f"Unique matches:             {number_of_matches:,}")


# ============================================================
# 9. SAVE RESULTS
# ============================================================

results_table = pd.DataFrame([
    {
        "comparison": "Outswinging vs Inswinging",
        "reference_category": "inswinging",
        "odds_ratio": odds_ratio,
        "ci_95_lower": lower_odds_ratio,
        "ci_95_upper": upper_odds_ratio,
        "p_value": p_value,
        "coefficient": coefficient,
        "clustered_standard_error": standard_error,
        "sample_size": number_of_corners,
        "number_of_matches": number_of_matches,
        "score_state_control": True,
        "standard_errors": "Clustered by match_id",
        "formula": formula,
    }
])

results_table.to_csv(RESULTS_FILE, index=False)

with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
    file.write(str(result.summary()))

print("\nOUTPUT FILES")
print("-" * 45)
print(f"Shot rates:    {SHOT_RATES_FILE}")
print(f"Results CSV:   {RESULTS_FILE}")
print(f"Model summary: {SUMMARY_FILE}")

print("\nSaved regression result:")
print(results_table.to_string(index=False))

print("\nRegression analysis completed successfully.")
