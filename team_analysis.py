"""Team-level corner delivery and outcome analysis

Input: outputs/model_dataset.csv

Outputs: outputs/team_analysis.csv and outputs/team_analysis.md

The analysis uses shrinkage estimates to reduce the influence of
small team samples. Current tournament based team results are
exploratory and should not be treated as full-season comparisons.
"""

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
INPUT_FILE = OUTPUT_DIR / "model_dataset.csv"
CSV_OUTPUT = OUTPUT_DIR / "team_analysis.csv"
REPORT_OUTPUT = OUTPUT_DIR / "team_analysis.md"

# this is the number of prior pseudo-observations used for shrinkage
PRIOR_STRENGTH = 20
# teams with at least this many corners are dossier candidates
DOSSIER_MIN_CORNERS = 30

# this loads the eligible corner dataset
def read_data():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )
    with INPUT_FILE.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        rows = list(csv.DictReader(file))
    if not rows:
        raise ValueError("model_dataset.csv is empty.")
    required = {
        "corner_id",
        "attacking_team",
        "match_id",
        "competition",
        "delivery_type",
        "shot",
    }

    missing = required - set(rows[0].keys())
    if missing:
        raise ValueError(
            "Missing required columns: "
            + ", ".join(sorted(missing))
        )

    corner_ids = [row["corner_id"] for row in rows]
    if len(corner_ids) != len(set(corner_ids)):
        raise ValueError("Duplicate corner_id values found.")
    for row in rows:
        if row["shot"] not in {"0", "1"}:
            raise ValueError(
                f"Invalid shot value for corner {row['corner_id']}: "
                f"{row['shot']}"
            )
    return rows

# to replace blank category values with unknown
def normalize(value):
    value = (value or "").strip()
    return value if value else "unknown"

# this calculates a 95% Wilson confidence interval
def wilson_interval(successes, total, z=1.96):
    if total == 0:
        return 0.0, 0.0
    p = successes / total
    denominator = 1 + z**2 / total
    centre = (
        p + z**2 / (2 * total)
    ) / denominator

    margin = (
        z
        * (
            (
                p * (1 - p)
                + z**2 / (4 * total)
            )
            / total
        ) ** 0.5
    ) / denominator

    return (
        max(0.0, centre - margin),
        min(1.0, centre + margin),
    )

# to create a safe column-name suffix
def column_slug(category):
    return re.sub(
        r"[^a-z0-9]+",
        "_",
        category.lower(),
    ).strip("_")

# this calculates team outcomes and delivery distributions
def analyze_teams(rows):
    overall_n = len(rows)
    overall_shots = sum(int(row["shot"]) for row in rows)
    overall_shot_rate = overall_shots / overall_n

    overall_delivery_counts = Counter(
        normalize(row["delivery_type"])
        for row in rows
    )
    delivery_categories = sorted(
        overall_delivery_counts,
        key=lambda category: (
            -overall_delivery_counts[category],
            category,
        ),
    )
    overall_delivery_shares = {
        category: overall_delivery_counts[category] / overall_n
        for category in delivery_categories
    }

    teams = defaultdict(list)
    for row in rows:
        team = normalize(row["attacking_team"])
        teams[team].append(row)

    results = []

    for team, team_rows in teams.items():
        n = len(team_rows)
        shots = sum(int(row["shot"]) for row in team_rows)
        raw_rate = shots / n
        ci_low, ci_high = wilson_interval(shots, n)
        smoothed_rate = (
            shots + PRIOR_STRENGTH * overall_shot_rate
        ) / (n + PRIOR_STRENGTH)
        matches = {
            row["match_id"]
            for row in team_rows
            if row["match_id"]
        }
        competitions = sorted({
            normalize(row["competition"])
            for row in team_rows
        })
        delivery_counts = Counter(
            normalize(row["delivery_type"])
            for row in team_rows
        )
        result = {
            "team": team,
            "corners_n": n,
            "matches_n": len(matches),
            "competitions": "; ".join(competitions),
            "shots_n": shots,
            "raw_shot_rate_pct": round(raw_rate * 100, 2),
            "shot_rate_ci_low_pct": round(ci_low * 100, 2),
            "shot_rate_ci_high_pct": round(ci_high * 100, 2),
            "smoothed_shot_rate_pct": round(smoothed_rate * 100, 2),
            "sample_group": (
                "30+ corners"
                if n >= DOSSIER_MIN_CORNERS
                else "Below 30 corners"
            ),
            "dossier_candidate": (
                "Yes"
                if n >= DOSSIER_MIN_CORNERS
                else "No"
            ),
        }

        for category in delivery_categories:
            count = delivery_counts[category]
            raw_share = count / n
            ci_low, ci_high = wilson_interval(count, n)
            smoothed_share = (
                count
                + PRIOR_STRENGTH
                * overall_delivery_shares[category]
            ) / (n + PRIOR_STRENGTH)

            slug = column_slug(category)

            result[f"delivery_{slug}_n"] = count
            result[f"delivery_{slug}_raw_pct"] = round(
                raw_share * 100, 2
            )
            result[f"delivery_{slug}_ci_low_pct"] = round(
                ci_low * 100, 2
            )
            result[f"delivery_{slug}_ci_high_pct"] = round(
                ci_high * 100, 2
            )
            result[f"delivery_{slug}_smoothed_pct"] = round(
                smoothed_share * 100, 2
            )

        results.append(result)

    # Sorting by sample size - largest comes first
    results.sort(
        key=lambda item: (
            -item["corners_n"],
            item["team"],
        )
    )

    return (
        results,
        delivery_categories,
        overall_n,
        overall_shots,
        overall_shot_rate,
    )

# Writing the results to CSV
def write_csv(results, delivery_categories):
    fieldnames = [
        "team",
        "corners_n",
        "matches_n",
        "competitions",
        "shots_n",
        "raw_shot_rate_pct",
        "shot_rate_ci_low_pct",
        "shot_rate_ci_high_pct",
        "smoothed_shot_rate_pct",
        "sample_group",
        "dossier_candidate",
    ]

    for category in delivery_categories:
        slug = column_slug(category)
        fieldnames.extend([
            f"delivery_{slug}_n",
            f"delivery_{slug}_raw_pct",
            f"delivery_{slug}_ci_low_pct",
            f"delivery_{slug}_ci_high_pct",
            f"delivery_{slug}_smoothed_pct",
        ])

    with CSV_OUTPUT.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames,)
        writer.writeheader()
        writer.writerows(results)

def write_report(
    results,
    delivery_categories,
    overall_n,
    overall_shots,
    overall_shot_rate,
):
    """Write a readable Markdown report"""
    lines = [
        "# Team-Level Corner Analysis",
        "",
        "## Dataset summary",
        "",
        f"- Eligible corner passes: **{overall_n}**",
        f"- Corners producing an attacking shot: **{overall_shots}**",
        f"- Overall shot rate: **{overall_shot_rate:.1%}**",
        f"- Teams analyzed: **{len(results)}**",
        f"- Shrinkage prior strength: **{PRIOR_STRENGTH} pseudo-corners**",
        f"- Dossier candidate threshold: **{DOSSIER_MIN_CORNERS} corners**",
        "",
        "The smoothed shot rate is a Beta-prior-style estimate "
        "shrunk toward the overall shot rate. Delivery shares use "
        "a Dirichlet-style shrinkage estimate centred on the overall "
        "delivery distribution.",
        "",
        "## Team outcome rates",
        "",
        "| Team | Corners (n) | Matches | Shots (n) | Raw shot rate | 95% Wilson CI | Smoothed shot rate | Dossier candidate |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]

    for result in results:
        lines.append(
            f"| {result['team']} "
            f"| {result['corners_n']} "
            f"| {result['matches_n']} "
            f"| {result['shots_n']} "
            f"| {result['raw_shot_rate_pct']:.1f}% "
            f"| {result['shot_rate_ci_low_pct']:.1f}%–"
            f"{result['shot_rate_ci_high_pct']:.1f}% "
            f"| {result['smoothed_shot_rate_pct']:.1f}% "
            f"| {result['dossier_candidate']} |"
        )

    lines += [
        "",
        "## Team delivery distributions",
        "",
        "The following percentages are shrinkage estimates. "
        "The detailed CSV also contains raw counts, raw percentages "
        "and 95% Wilson intervals for each delivery category.",
        "",
        "| Team | Corners (n) | "
        + " | ".join(
            f"{category} (%)"
            for category in delivery_categories
        )
        + " |",
        "|---|---:|"
        + "---:|" * len(delivery_categories),
    ]

    for result in results:
        values = []
        for category in delivery_categories:
            slug = column_slug(category)
            value = result[
                f"delivery_{slug}_smoothed_pct"
            ]
            values.append(f"{value:.1f}%")
        lines.append(
            f"| {result['team']} "
            f"| {result['corners_n']} "
            f"| " + " | ".join(values) + " |"
        )

    candidates = [
        result
        for result in results
        if result["corners_n"] >= DOSSIER_MIN_CORNERS
    ]
    lines += [
        "",
        "## Potential scouting-dossier teams",
        "",
        f"Teams with at least {DOSSIER_MIN_CORNERS} eligible corners:",
        "",
    ]

    if candidates:
        for result in candidates:
            lines.append(
                f"- {result['team']}: "
                f"{result['corners_n']} corners across "
                f"{result['matches_n']} matches"
            )
    else:
        lines.append(
            "No teams meet the current sample-size threshold."
        )

    lines += [
        "",
        "## Interpretation and limitations",
        "",
        "- Always interpret team rates alongside their raw corner counts.",
        "- The Wilson intervals describe uncertainty in the raw shot rates.",
        "- Smoothed rates reduce extreme estimates from small samples; "
        "they do not create additional observations.",
        "- These data cover selected World Cup 2022 and Euro 2020 matches, "
        "not full league seasons.",
        "- Team differences may reflect opponent strength, tournament "
        "context and team quality. They are associations, not causal effects.",
        "- Do not present this tournament-based analysis as a definitive "
        "ranking of team ability.",
        "",
        "For more defensible team comparisons, repeat the analysis using "
        "a league-season dataset, as recommended in the project README.",
    ]

    REPORT_OUTPUT.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = read_data()
    (
        results,
        delivery_categories,
        overall_n,
        overall_shots,
        overall_shot_rate,
    ) = analyze_teams(rows)

    write_csv(results, delivery_categories)
    write_report(
        results,
        delivery_categories,
        overall_n,
        overall_shots,
        overall_shot_rate,
    )

    print("Team-level analysis completed.")
    print(f"Eligible corners: {overall_n}")
    print(f"Teams analyzed: {len(results)}")
    print(
        "Teams with at least "
        f"{DOSSIER_MIN_CORNERS} corners: "
        f"{sum(r['corners_n'] >= DOSSIER_MIN_CORNERS for r in results)}"
    )
    print(f"\nCreated: {CSV_OUTPUT}")
    print(f"Created: {REPORT_OUTPUT}")

if __name__ == "__main__":
    main()
