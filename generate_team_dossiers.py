from pathlib import Path
import pandas as pd
from statsmodels.stats.proportion import proportion_confint

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
PHASE5 = OUT / "phase5"

TEAMS = [
    ("Spain", "Euro 2020"),
    ("Argentina", "World Cup 2022"),
    ("France", "World Cup 2022"),
]

def load_data():
    corners = pd.read_csv(OUT / "corners.csv")

    sequences = pd.read_csv(
        OUT / "corner_sequences.csv"
    )

    spatial = pd.read_csv(
        OUT / "phase3" / "outcomes" / "cluster_outcome_dataset.csv"
    )

    corners = corners[
        corners["corner_kind"] == "pass"
    ].copy()

    outcome_columns = [
        "corner_id",
        "shot",
        "goal",
        "own_goal",
        "second_phase_shot",
        "total_xg",
    ]

    corners = corners.merge(
        sequences[outcome_columns],
        on = "corner_id",
        how = "left",
        validate = "one_to_one"
    )

    assert corners["corner_id"].is_unique
    assert spatial["corner_id"].is_unique

    assert spatial["corner_id"].isin(
        corners["corner_id"]
    ).all()

    for col in [
        "shot", "goal", "own_goal", "second_phase_shot"
    ]:
        assert corners[col].isin([0, 1]).all(), (
            f"Missing or invalid values in {col}"
        )

    corners["any_goal"] = (
        (corners["goal"] == 1) | 
        (corners["own_goal"] == 1)
    ).astype(int)

    return corners, spatial


def select_team(data, team, competition):
    return data[
        (data["attacking_team"] == team) &
        (data["competition"] == competition)
    ].copy()


def frequency_table(data, columns, team, competition):
    counts = (
        data[columns]
        .fillna("unknown")
        .value_counts()
        .rename_axis(columns)
        .reset_index(name = "count")
    )

    counts["percentage"] = (
        counts["count"] / len(data) * 100
    )

    counts.insert(0, "competition", competition)
    counts.insert(0, "team", team)
    counts["sample_size"] = len(data)

    return counts 


def outcome_statistics(data, team, competition, sample, group = "all"):
    rows = []
    n = len(data)

    for outcome in ["shot", "any_goal", "second_phase_shot"]:
        count = int(data[outcome].sum())

        if n > 0:
            rate = count / n

            lower, upper = proportion_confint(
                count,
                n,
                alpha = 0.05,
                method = "wilson"
            )
        else:
            rate = lower = upper = float("nan")

        rows.append({
            "team": team,
            "competition": competition,
            "sample": sample,
            "group": group,
            "outcome": outcome,
            "n": n,
            "count": count,
            "rate": rate,
            "ci_lower": lower,
            "ci_upper": upper,          
        })

    return rows


def main():
    PHASE5.mkdir(parents = True, exist_ok = True)

    corners, spatial = load_data()

    summary = []
    delivery_tables = []
    target_tables = []
    spatial_tables = []
    outcome_rows = []
    routine_rows = []

    for team, competition in TEAMS:
        total = select_team(
            corners, team, competition
        )

        eligible = select_team(
            spatial, team, competition
        )

        n_total = len(total)
        n_spatial = len(eligible)

        assert n_total > 0, (
            f"No corners found for {team}"
        )

        assert n_spatial >0, (
            f"No spatial corners found for {team}"
        )

        #use the latest sequence outcomes for spatially eligible corners as well
        eligible = eligible[
            ["corner_id", "cluster_name"]
        ].merge(
            total,
            on = "corner_id",
            how = "inner",
            validate = "one_to_one"
        )

        assert len(eligible) == n_spatial

        #Team summary
        summary.append({
            "team": team,
            "competition": competition,
            "matches_with_corners":
                total["match_id"].nunique(),
            "total_corners": n_total,
            "spatial_corners": n_spatial,
            "spatial_coverage_pct":
                100 * n_spatial / n_total,
            "shots": int(total["shot"].sum()),
            "shot_rate": total["shot"].mean(),
            "goals": int(total["any_goal"].sum()),
            "goal_rate": total["any_goal"].mean(),
            "mean_xg_per_corner":
                total["total_xg"].fillna(0).mean(),    
        })

        #Delivery preferences
        delivery_tables.append(
            frequency_table(
                total,
                "delivery_type",
                team,
                competition
            )
        )

        #Target-zone preferences
        target_tables.append(
            frequency_table(
                total,
                "target_zone",
                team,
                competition
            )
        )

        #Spatial setup preferences
        spatial_tables.append(
            frequency_table(
                eligible,
                "cluster_name",
                team,
                competition
            )
        )

        #Overall outcomes
        outcome_rows.extend(
            outcome_statistics(
                total,
                team,
                competition,
                "all_pass_corners"
            )
        )

        #Spatial sample outcomes
        outcome_rows.extend(
            outcome_statistics(
                eligible, 
                team,
                competition,
                "spatial_corners"
            )
        )

        #Outcomes by delivery type
        for delivery, group in total.groupby("delivery_type"):
            outcome_rows.extend(
                outcome_statistics(
                    group,
                    team,
                    competition,
                    "delivery_type",
                    delivery
                )
            )

        #Outcomes by spatial cluster
        for cluster, group in eligible.groupby("cluster_name"):
            outcome_rows.extend(
                outcome_statistics(
                    group,
                    team,
                    competition,
                    "spatial_cluster",
                    cluster
                )
            )

        #Combine corner routines
        for (cluster, delivery), group in eligible.groupby(
            ["cluster_name", "delivery_type"]
        ):
            n = len(group)
            shots = int(group["shot"].sum())

            lower, upper = proportion_confint(
                shots,
                n,
                alpha = 0.05,
                method = "wilson"
            )

            routine_rows.append({
                "team" : team,
                "competition" : competition,
                "cluster_name": cluster,
                "delivery_type": delivery,
                "n": n,
                "shots": shots,
                "shot_rate": shots / n,
                "ci_lower": lower,
                "ci_upper": upper,    
            })

    summary_df = pd.DataFrame(summary)

    summary_df.to_csv(
        PHASE5 / "team_summary.csv", index = False
    )

    summary_df[
        [
            "team",
            "competition",
            "total_corners",
            "spatial_corners",
            "spatial_coverage_pct",
        ]
    ].to_csv(
        PHASE5 / "team_eligibility.csv", index=False
    )

    pd.concat(delivery_tables).to_csv(
        PHASE5 / "team_delivery_preferences.csv",
        index=False
    )

    pd.concat(target_tables).to_csv(
        PHASE5 / "team_target_preferences.csv",
        index=False
    )

    pd.concat(spatial_tables).to_csv(
        PHASE5 / "team_spatial_preferences.csv",
        index=False
    )

    pd.DataFrame(outcome_rows).to_csv(
        PHASE5 / "team_outcomes.csv",
        index=False
    )

    pd.DataFrame(routine_rows).to_csv(
        PHASE5 / "team_combined_routines.csv",
        index=False
    )

    print("PHASE 5: TEAM TOURNAMENT PROFILES")
    print("=" * 60)

    print(summary_df.round(4).to_string(index=False))

    print("\nDELIVERY PREFERENCES")
    print(pd.concat(delivery_tables).round(2).to_string(
        index=False
    ))

    print("\nSPATIAL SETUP PREFERENCES")
    print(pd.concat(spatial_tables).round(2).to_string(
        index=False
    ))

    print("\nAll Phase 5 statistical tables generated.")
    print(f"Results saved to: {PHASE5}")


if __name__ == "__main__":
    main()
