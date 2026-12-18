"""Optional robustness checks for the Premier League corner regression.

This script does not modify the main regression script or its output files.
It reuses the existing Premier League corners and corner_sequences CSV files,
then fits models with corner-side and/or attacking-team controls.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "outputs" / "premier_league_2015_2016"
OUTPUT_DIR = DATA_DIR / "regression"

CORNERS_FILE = DATA_DIR / "corners.csv"
SEQUENCES_FILE = DATA_DIR / "corner_sequences.csv"

DELIVERY_TERM = 'C(delivery_type, Treatment(reference="inswinging"))[T.outswinging]'


def main():
    print("=" * 70)
    print("PREMIER LEAGUE REGRESSION: OPTIONAL ROBUSTNESS CHECKS")
    print("=" * 70)

    if not CORNERS_FILE.exists() or not SEQUENCES_FILE.exists():
        raise FileNotFoundError(
            "Could not find corners.csv and/or corner_sequences.csv in "
            f"{DATA_DIR}. Run this script from the project root, alongside main.py."
        )

    corners = pd.read_csv(CORNERS_FILE)
    sequences = pd.read_csv(SEQUENCES_FILE)
    print(f"Corner delivery records loaded: {len(corners):,}")
    print(f"Corner sequence records loaded: {len(sequences):,}")

    required_corner_columns = {
        "corner_id", "match_id", "delivery_type", "score_state",
        "corner_side", "attacking_team"
    }
    required_sequence_columns = {"corner_id", "shot", "eligible"}
    missing_corners = required_corner_columns - set(corners.columns)
    missing_sequences = required_sequence_columns - set(sequences.columns)
    if missing_corners or missing_sequences:
        raise ValueError(
            f"Missing corners columns: {sorted(missing_corners)}; "
            f"missing sequence columns: {sorted(missing_sequences)}"
        )

    if corners["corner_id"].duplicated().any() or sequences["corner_id"].duplicated().any():
        raise ValueError("Duplicate corner_id values found; refusing to perform a non-unique join.")

    data = corners.merge(
        sequences[["corner_id", "shot", "eligible"]],
        on="corner_id", how="outer", indicator=True, validate="one_to_one"
    )
    unmatched = data["_merge"] != "both"
    if unmatched.any():
        raise ValueError(f"Join failed: {int(unmatched.sum())} records did not match.")
    data = data.drop(columns="_merge")
    print(f"Matched one-to-one records: {len(data):,}")

    data = data[
        (data["eligible"] == 1)
        & data["delivery_type"].isin(["inswinging", "outswinging"])
    ].copy()

    required_model_columns = [
        "shot", "delivery_type", "score_state", "match_id",
        "corner_side", "attacking_team"
    ]
    missing_values = data[required_model_columns].isna().sum()
    if missing_values.any():
        raise ValueError(f"Missing values in model columns:\n{missing_values[missing_values > 0]}")

    if not set(data["shot"].unique()).issubset({0, 1}):
        raise ValueError("The shot outcome must contain only 0 and 1 values.")

    print(f"Regression sample: {len(data):,}")
    print(f"Unique matches: {data['match_id'].nunique():,}")

    models = [
        (
            "Corner-side control",
            "shot ~ C(delivery_type, Treatment(reference=\"inswinging\")) + "
            "C(score_state) + C(corner_side)",
        ),
        (
            "Attacking-team fixed effects",
            "shot ~ C(delivery_type, Treatment(reference=\"inswinging\")) + "
            "C(score_state) + C(attacking_team)",
        ),
        (
            "Corner-side and team controls",
            "shot ~ C(delivery_type, Treatment(reference=\"inswinging\")) + "
            "C(score_state) + C(corner_side) + C(attacking_team)",
        ),
    ]

    results = []
    for name, formula in models:
        print("\n" + "-" * 70)
        print(name)
        print(f"Formula: {formula}")
        fitted = smf.logit(formula, data=data).fit(
            disp=False,
            cov_type="cluster",
            cov_kwds={"groups": data["match_id"]},
            maxiter=200,
        )
        if not fitted.mle_retvals.get("converged", False):
            raise RuntimeError(f"Model did not converge: {name}")
        if DELIVERY_TERM not in fitted.params.index:
            raise RuntimeError(f"Could not locate outswinging coefficient in: {name}")

        coefficient = fitted.params[DELIVERY_TERM]
        ci_low, ci_high = fitted.conf_int().loc[DELIVERY_TERM]
        odds_ratio = float(np.exp(coefficient))
        lower = float(np.exp(ci_low))
        upper = float(np.exp(ci_high))
        p_value = float(fitted.pvalues[DELIVERY_TERM])

        print(f"Odds ratio: {odds_ratio:.4f}")
        print(f"95% confidence interval: [{lower:.4f}, {upper:.4f}]")
        print(f"P-value: {p_value:.6g}")
        print(f"Sample size: {int(fitted.nobs):,}")
        print(f"Clustered standard errors: match_id ({data['match_id'].nunique():,} matches)")

        results.append({
            "model": name,
            "odds_ratio_outswinging_vs_inswinging": odds_ratio,
            "ci_95_lower": lower,
            "ci_95_upper": upper,
            "p_value": p_value,
            "coefficient": float(coefficient),
            "clustered_standard_error": float(fitted.bse[DELIVERY_TERM]),
            "sample_size": int(fitted.nobs),
            "number_of_matches": int(data["match_id"].nunique()),
            "controls": formula,
            "standard_errors": "Clustered by match_id",
        })

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results_df = pd.DataFrame(results)
    csv_path = OUTPUT_DIR / "outswing_inswing_robustness_checks.csv"
    txt_path = OUTPUT_DIR / "outswing_inswing_robustness_checks.txt"
    results_df.to_csv(csv_path, index=False)

    with txt_path.open("w", encoding="utf-8") as f:
        f.write("PREMIER LEAGUE OUTSWINGING VS INSWINGING: ROBUSTNESS CHECKS\n")
        f.write("=" * 70 + "\n")
        f.write(f"Sample size: {len(data):,}\n")
        f.write(f"Unique matches: {data['match_id'].nunique():,}\n\n")
        f.write(results_df.to_string(index=False))
        f.write("\n")

    print("\n" + "=" * 70)
    print("ROBUSTNESS CHECKS COMPLETED")
    print("=" * 70)
    print(f"Results CSV: {csv_path}")
    print(f"Text summary: {txt_path}")
    print("\nThese files are separate from the main regression outputs.")


if __name__ == "__main__":
    main()
