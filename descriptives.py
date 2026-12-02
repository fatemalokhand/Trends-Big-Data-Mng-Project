"""Descriptive shot rates with sample sizes and 95% Wilson intervals.

Every rate is reported as n, shots, rate, 95% CI. Rates are associations, not causal
effects: delivery choice is confounded with team quality and the setup in the box.

Output: outputs/descriptive_tables.md, outputs/team_corner_counts.csv
Run:    python descriptives.py   (after extract_corners.py and baseline.py)
"""

import csv
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUT = BASE_DIR / "outputs"
MIN_N = 30  # groups smaller than this are flagged as unreliable


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 0.0
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return max(0.0, c - h), min(1.0, c + h)


def table(rows, key, title):
    groups = defaultdict(list)
    for r in rows:
        groups[r[key]].append(int(r["shot"]))
    out = [f"## {title}", "", "| Group | n | Shots | Shot rate | 95% CI |", "|---|---:|---:|---:|---|"]
    for g, ys in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        k, n = sum(ys), len(ys)
        lo, hi = wilson(k, n)
        flag = " *" if n < MIN_N else ""
        out.append(f"| {g or '(missing)'}{flag} | {n} | {k} | {k / n:.1%} | {lo:.1%} - {hi:.1%} |")
    return out + [""]


def main():
    rows = list(csv.DictReader(open(OUT / "model_dataset.csv", encoding="utf-8")))
    k = sum(int(r["shot"]) for r in rows)
    lo, hi = wilson(k, len(rows))
    lines = ["# Descriptive tables", "",
             f"All eligible corners: n = {len(rows)}, shots = {k}, rate = {k / len(rows):.1%} "
             f"(95% CI {lo:.1%} - {hi:.1%}). Groups marked * have n < {MIN_N}.", "",
             "These are associations. Delivery choice is confounded with team quality and with the setup in "
             "the box, so differences between groups are not causal effects.", ""]
    for key, title in [("competition", "Competition"), ("delivery_type", "Delivery type"),
                       ("pass_height", "Pass height"), ("corner_side", "Corner side"),
                       ("target_zone", "Target zone (from end_location; describes where the ball ended)"),
                       ("score_state", "Score state at the corner"), ("home_away", "Home / away"),
                       ("period", "Period"), ("first_contact", "First contact (outcome descriptor, not a feature)")]:
        lines += table(rows, key, title)

    teams = defaultdict(list)
    for r in rows:
        teams[(r["attacking_team"], r["competition"])].append(int(r["shot"]))
    per_team = defaultdict(int)
    for (t, _), ys in teams.items():
        per_team[t] += len(ys)
    counts = sorted(per_team.values())
    med = counts[len(counts) // 2]
    lines += ["## Corners per team", "",
              f"{len(per_team)} teams; median {med} corners (min {counts[0]}, max {counts[-1]}); "
              f"{sum(c >= 30 for c in counts)} teams have at least 30. Tournament teams play 3 to 7 matches, "
              "so team-level comparisons from these data are not reliable; they need a full league season.", "",
              "| Team | Competition | n | Shots | Shot rate | 95% CI |", "|---|---|---:|---:|---:|---|"]
    with open(OUT / "team_corner_counts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["team", "competition", "corners", "shots", "shot_rate", "ci_low", "ci_high"])
        for (t, c), ys in sorted(teams.items(), key=lambda kv: -len(kv[1])):
            k, n = sum(ys), len(ys)
            lo, hi = wilson(k, n)
            w.writerow([t, c, n, k, round(k / n, 4), round(lo, 4), round(hi, 4)])
            if n >= 20:
                lines.append(f"| {t} | {c} | {n} | {k} | {k / n:.1%} | {lo:.1%} - {hi:.1%} |")
    lines += ["", "Teams with fewer than 20 corners in a competition are in `team_corner_counts.csv` only."]
    (OUT / "descriptive_tables.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:60]))


if __name__ == "__main__":
    main()
