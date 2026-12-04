"""
Generates:
1. Delivery frequency distributions.
2. Shot outcome rates with sample sizes and 95% Wilson confidence intervals.
3. Team-level corner counts and descriptive shot rates.

Input: outputs/model_dataset.csv
Outputs: outputs/descriptive_tables.md and outputs/team_corner_counts.csv

Direct corner shots are excluded from model_dataset.csv
"""

import csv
import statistics
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUT = BASE_DIR / "outputs"
MIN_N = 30
TEAM_DISPLAY_MIN_N = 20

# Calculating a 95% Wilson confidence interval for a binomial rate
def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 0.0
    p = k / n
    denominator = 1 + (z * z / n)
    centre = (p + (z * z / (2 * n))) / denominator
    margin = (
        z
        * (
            (p * (1 - p) / n)
            + (z * z / (4 * n * n))
        ) ** 0.5
        / denominator
    )
    return max(0.0, centre - margin), min(1.0, centre + margin)

def category_value(row, key):
    value = row.get(key, "")
    return value.strip() if value and value.strip() else "unknown"

# Shows how frequently each delivery category occurs
def frequency_table(rows, key, title):
    groups = defaultdict(int)
    for row in rows:
        groups[category_value(row, key)] += 1
    total = len(rows)
    output = [
        f"## {title}",
        "",
        "| Category | Corners (n) | Frequency | 95% CI |",
        "|---|---:|---:|---|",
    ]

    for category, count in sorted(groups.items(), key=lambda item: (-item[1], item[0])):
        lower, upper = wilson(count, total)
        output.append(
            f"| {category} | {count} | "
            f"{count / total:.1%} | "
            f"{lower:.1%} - {upper:.1%} |"
        )
    output.append("")
    return output

# Calculates the shot rate for each category
def outcome_table(rows, key, title):
    groups = defaultdict(list)
    for row in rows:
        category = category_value(row, key)
        groups[category].append(int(row["shot"]))
    output = [
        f"## {title}",
        "",
        "| Category | n | Shots | Shot rate | 95% CI |",
        "|---|---:|---:|---:|---|",
    ]

    for category, values in sorted(groups.items(), key=lambda item: (-len(item[1]), item[0])):
        n = len(values)
        shots = sum(values)
        lower, upper = wilson(shots, n)
        warning = " *" if n < MIN_N else ""
        output.append(
            f"| {category}{warning} | {n} | {shots} | "
            f"{shots / n:.1%} | "
            f"{lower:.1%} - {upper:.1%} |"
        )

    output.extend([
        "",
        f"* Groups marked with * have fewer than {MIN_N} observations.",
        "",
    ])
    return output

# Calculates corner counts and shot rates for each team and competition
def calculate_team_statistics(rows):
    teams = defaultdict(list)
    for row in rows:
        key = (
            category_value(row, "attacking_team"),
            category_value(row, "competition"),
        )
        teams[key].append(int(row["shot"]))
    team_counts = defaultdict(int)
    for (team, competition), values in teams.items():
        team_counts[team] += len(values)
    counts = list(team_counts.values())
    output = [
        "## Corners per team",
        "",
        f"- Number of teams: {len(team_counts)}",
        f"- Median corners per team: {statistics.median(counts):.1f}",
        f"- Minimum corners: {min(counts)}",
        f"- Maximum corners: {max(counts)}",
        f"- Teams with at least {MIN_N} corners: "
        f"{sum(count >= MIN_N for count in counts)}",
        "",
        "| Team | Competition | Corners (n) | Shots | Shot rate | 95% CI |",
        "|---|---|---:|---:|---:|---|",
    ]
    csv_path = OUT / "team_corner_counts.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "team",
            "competition",
            "corners",
            "shots",
            "shot_rate",
            "ci_low",
            "ci_high",
            "sample_flag",
        ])

        for (team, competition), values in sorted(
            teams.items(),
            key=lambda item: (-len(item[1]), item[0][0])
        ):
            n = len(values)
            shots = sum(values)
            rate = shots / n
            lower, upper = wilson(shots, n)
            sample_flag = "adequate_n_for_screening" if n >= MIN_N else "small_sample"
            writer.writerow([
                team,
                competition,
                n,
                shots,
                round(rate, 4),
                round(lower, 4),
                round(upper, 4),
                sample_flag,
            ])

            if n >= TEAM_DISPLAY_MIN_N:
                output.append(
                    f"| {team} | {competition} | {n} | {shots} | "
                    f"{rate:.1%} | {lower:.1%} - {upper:.1%} |"
                )

    output.extend([
        "",
        f"Teams with fewer than {TEAM_DISPLAY_MIN_N} corners in a "
        "competition are retained in team_corner_counts.csv but omitted "
        "from the Markdown summary table.",
        "",
        "**Important limitation:** The current dataset contains World Cup "
        "2022 and Euro 2020 tournament matches, not complete domestic league "
        "seasons. These team statistics are descriptive only and should not "
        "be presented as reliable full-season team comparisons.",
        "",
    ])

    return output

def main():
    input_path = OUT / "model_dataset.csv"
    if not input_path.exists():
        raise FileNotFoundError(
            f"Could not find {input_path}. "
            "Run the Phase 1 extraction and baseline scripts first."
        )

    with open(input_path, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        raise ValueError("model_dataset.csv contains no records.")
    required_columns = {
        "corner_id",
        "competition",
        "attacking_team",
        "shot",
        "delivery_type",
        "technique",
        "pass_height",
        "corner_side",
        "body_part",
    }

    missing = required_columns - set(rows[0].keys())

    if missing:
        raise ValueError(
            f"Missing required columns in model_dataset.csv: {sorted(missing)}"
        )

    corner_ids = [row["corner_id"] for row in rows]

    if len(corner_ids) != len(set(corner_ids)):
        raise ValueError("Duplicate corner_id values found in model_dataset.csv.")
    if any(int(row["shot"]) not in (0, 1) for row in rows):
        raise ValueError("The shot column must contain only 0 or 1.")

    total = len(rows)
    shots = sum(int(row["shot"]) for row in rows)
    lower, upper = wilson(shots, total)
    lines = [
        "# Descriptive Analysis",
        "",
        "## Overall corner outcomes",
        "",
        f"- Eligible corners: **n = {total}**",
        f"- Corners resulting in an attacking shot: **{shots}**",
        f"- Shot rate: **{shots / total:.1%}**",
        f"- 95% Wilson confidence interval: **{lower:.1%} - {upper:.1%}**",
        "",
        "The denominator contains eligible corner passes. Direct shots from "
        "corners are maintained separately and are not included in these rates.",
        "",
        "## Delivery frequencies",
        "",
        "Frequencies describe the distribution of delivery characteristics "
        "among eligible corner passes. Each percentage includes a 95% "
        "Wilson confidence interval.",
        "",
    ]

    frequency_groups = [
        ("delivery_type", "Delivery type frequency"),
        ("technique", "Delivery technique frequency"),
        ("pass_height", "Pass height frequency"),
        ("corner_side", "Corner side frequency"),
        ("body_part", "Taker body-part frequency"),
    ]

    for key, title in frequency_groups:
        lines += frequency_table(rows, key, title)
    lines += [
        "## Corner outcome analysis",
        "",
        "Shot rates describe associations and do not establish causal effects. "
        "Delivery choices may be influenced by team quality, opposition, and "
        "the setup of players in the penalty area.",
        "",
    ]

    outcome_groups = [
        ("competition", "Shot rate by competition"),
        ("delivery_type", "Shot rate by delivery type"),
        ("technique", "Shot rate by delivery technique"),
        ("pass_height", "Shot rate by pass height"),
        ("corner_side", "Shot rate by corner side"),
        ("target_zone", "Shot rate by target zone"),
        ("score_state", "Shot rate by score state"),
        ("home_away", "Shot rate by home or away status"),
        ("period", "Shot rate by match period"),
        ("first_contact", "Shot rate by first aerial-contest winner"),
    ]

    for key, title in outcome_groups:
        if key in rows[0]:
            lines += outcome_table(rows, key, title)

    lines += calculate_team_statistics(rows)
    lines += [
        "## Interpretation and limitations",
        "",
        "The observed differences are descriptive associations, not causal "
        "effects. Team quality, opposition quality, match context, and player "
        "positioning may influence both delivery choices and outcomes.",
        "",
        "The current dataset consists of two international tournaments. "
        "Tournament teams contribute only a limited number of matches. "
        "Meaningful team comparisons require a suitable complete league "
        "season, as recommended by the professor.",
        "",
        "All confidence intervals in this report use the 95% Wilson score "
        "interval for binomial proportions.",
        "",
    ]

    report_path = OUT / "descriptive_tables.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Processed {total} eligible corners.")
    print(f"Attacking shots: {shots} ({shots / total:.1%})")
    print(f"95% Wilson CI: {lower:.1%} - {upper:.1%}")
    print(f"\nCreated: {report_path}")
    print(f"Created: {OUT / 'team_corner_counts.csv'}")

if __name__ == "__main__":
    main()
