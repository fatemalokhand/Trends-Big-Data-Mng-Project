
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


# ============================================================
# 1. CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "outputs" / "model_dataset.csv"

OUTPUT_DIR = BASE_DIR / "outputs" / "phase4"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

RESULTS_FILE = OUTPUT_DIR / "outswing_vs_inswing_results.csv"
SUMMARY_FILE = OUTPUT_DIR / "outswing_vs_inswing_model_summary.txt"


# ============================================================
# 2. LOAD DATA
# ============================================================

print("=" * 65)
print("OUTSWINGING VS INS WINGING CORNER REGRESSION")
print("=" * 65)

dataset = pd.read_csv(DATA_FILE)

print(f"\nTotal records loaded: {len(dataset)}")


# ============================================================
# 3. SELECT THE REQUIRED VARIABLES
# ============================================================

required_columns = [
    "shot",
    "delivery_type",
    "competition",
    "score_state",
    "match_id"
]

missing_columns = [
    column for column in required_columns
    if column not in dataset.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )


# Keep only inswinging and outswinging corners.
# Short and straight corners are excluded.

model_data = dataset[
    dataset["delivery_type"].isin(
        ["inswinging", "outswinging"]
    )
].copy()

print("\nDelivery categories before regression:")
print(dataset["delivery_type"].value_counts())

print("\nDelivery categories retained:")
print(model_data["delivery_type"].value_counts())


# ============================================================
# 4. CHECK DATA QUALITY
# ============================================================

# Check for missing values in the variables used by the model.

missing_counts = model_data[required_columns].isna().sum()

print("\nMissing values in model variables:")
print(missing_counts)

if missing_counts.any():
    raise ValueError(
        "Missing values were found in the regression variables. "
        "Inspect the dataset before proceeding."
    )


# Ensure the outcome is binary.

model_data["shot"] = pd.to_numeric(
    model_data["shot"],
    errors="raise"
)

if not set(model_data["shot"].unique()).issubset({0, 1}):
    raise ValueError(
        "The shot column must contain only 0 and 1."
    )


# Check that both delivery categories are present.

expected_delivery_types = {
    "inswinging",
    "outswinging"
}

if set(model_data["delivery_type"].unique()) != expected_delivery_types:
    raise ValueError(
        "The regression dataset must contain both "
        "inswinging and outswinging corners."
    )


# Display the final sample information.

number_of_corners = len(model_data)
number_of_matches = model_data["match_id"].nunique()

print("\nFINAL REGRESSION DATASET")
print("-" * 40)

print(f"Total corners: {number_of_corners}")
print(f"Unique matches: {number_of_matches}")

print("\nCompetition distribution:")
print(model_data["competition"].value_counts())

print("\nScore state distribution:")
print(model_data["score_state"].value_counts())

print("\nShot outcome distribution:")
print(model_data["shot"].value_counts())

print(
    "\nOverall shot rate:",
    f"{model_data['shot'].mean() * 100:.2f}%"
)


# ============================================================
# 5. FIT LOGISTIC REGRESSION
# ============================================================

# Dependent variable:
#   shot (1 = attacking shot, 0 = no attacking shot)
#
# Main independent variable:
#   delivery_type
#
# Reference delivery category:
#   inswinging
#
# Control variables:
#   competition
#   score_state
#
# Clustered standard errors:
#   match_id
#
# No post-kick variables are included.

formula = (
    'shot ~ '
    'C(delivery_type, Treatment(reference="inswinging")) '
    '+ C(competition) '
    '+ C(score_state)'
)

print("\nMODEL FORMULA")
print("-" * 40)
print(formula)

print("\nFitting logistic regression...")

model = smf.logit(
    formula=formula,
    data=model_data
)

result = model.fit(
    disp=False,
    cov_type="cluster",
    cov_kwds={
        "groups": model_data["match_id"]
    }
)

if not result.mle_retvals["converged"]:
    raise RuntimeError(
        "The logistic regression did not converge. "
        "Inspect the model before interpreting its results."
    )

print("Model converged successfully.")


# ============================================================
# 6. EXTRACT THE OUTSWINGING EFFECT
# ============================================================

# Find the coefficient comparing outswinging against
# the reference category, inswinging.

target_term = (
    'C(delivery_type, '
    'Treatment(reference="inswinging"))[T.outswinging]'
)

if target_term not in result.params.index:
    raise KeyError(
        "Could not find the outswinging coefficient. "
        "Inspect the fitted model's parameter names."
    )

coefficient = result.params[target_term]

standard_error = result.bse[target_term]

p_value = result.pvalues[target_term]

confidence_interval = result.conf_int().loc[target_term]

lower_coefficient = confidence_interval.iloc[0]
upper_coefficient = confidence_interval.iloc[1]


# Convert the logistic regression coefficient and its
# confidence interval into odds ratios.

odds_ratio = np.exp(coefficient)

lower_odds_ratio = np.exp(lower_coefficient)

upper_odds_ratio = np.exp(upper_coefficient)


# ============================================================
# 7. DISPLAY THE MAIN RESULT
# ============================================================

print("\n")
print("=" * 65)
print("MAIN REGRESSION RESULT")
print("=" * 65)

print("\nComparison: Outswinging vs Inswinging")

print(f"Odds ratio:       {odds_ratio:.4f}")

print(
    "95% confidence interval: "
    f"[{lower_odds_ratio:.4f}, {upper_odds_ratio:.4f}]"
)

print(f"P-value:          {p_value:.6f}")

print(f"Coefficient:      {coefficient:.4f}")

print(f"Clustered SE:     {standard_error:.4f}")

print(f"Sample size:      {number_of_corners}")

print(f"Unique matches:   {number_of_matches}")


# ============================================================
# 8. INTERPRET THE ODDS RATIO
# ============================================================

print("\nINTERPRETATION")
print("-" * 40)

if odds_ratio > 1:
    print(
        "Outswinging corners have higher estimated odds "
        "of producing a shot than inswinging corners."
    )

elif odds_ratio < 1:
    print(
        "Outswinging corners have lower estimated odds "
        "of producing a shot than inswinging corners."
    )

else:
    print(
        "The estimated odds of producing a shot are "
        "the same for both delivery types."
    )


if p_value < 0.05:
    print(
        "The association is statistically significant "
        "at the 0.05 significance level."
    )
else:
    print(
        "The association is not statistically significant "
        "at the 0.05 significance level."
    )


print(
    "\nImportant: This is an observational association, "
    "not evidence that delivery type causes a shot."
)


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
        "competition_control": True,
        "score_state_control": True,
        "standard_errors": "Clustered by match_id"
    }
])

results_table.to_csv(
    RESULTS_FILE,
    index=False
)

with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
    file.write(str(result.summary()))

print("\nOUTPUT FILES")
print("-" * 40)

print(f"Results CSV: {RESULTS_FILE}")
print(f"Model summary: {SUMMARY_FILE}")

print("\nSaved regression results:")
print(results_table.to_string(index=False))

print("\nRegression analysis completed successfully.")
