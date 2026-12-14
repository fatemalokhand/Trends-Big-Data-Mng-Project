"""Phase 1 sequence audit for P6-a.

Part A checks the extractor against the team's manual audit
(`manual_audit_sample_completed.csv`, 100 corners reviewed against the raw
StatsBomb JSON). The reviewer's answers are the reference, so this is not the
extractor checking itself. For every sampled corner it compares:

  terminal_ok    terminal event ID (or "time cap, no event") matches the reviewer
  count_ok       number of events after the corner matches the reviewer
  shot_ok        shot within the primary 15 s sequence matches
  window_ok      shot within the 10 / 20 / 60 s windows matches
  goal_ok        goal within the sequence matches

These 100 corners were used to find and fix the original errors, so agreement here is a
regression check, not an independent accuracy estimate. Independent accuracy and first
contact (first on-ball action after the kick) are audited in `audit_fresh.py`.

It also reports how many of the 100 ORIGINAL extractions were wrong, by error
category, as recorded by the reviewer.

Part B builds the hard-case addendum the professor asked for that the manual
sample does not cover: corners that win another corner, penalties and own
goals, plus short corners, second-phase shots after a clearance, fouls and
multi-shot sequences from outside the sample. These rows need a human review.

Outputs:
  outputs/audit_results.csv     Part A, one row per audited corner
  outputs/audit_addendum.csv    Part B, hard cases with blank reviewer columns
  outputs/audit_sheet.md        event listings for the Part B review
  outputs/audit_report.md       summary

Run after extract_corners.py:  python audit_corners.py
"""

import csv
import json
import math
import random
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUT = BASE_DIR / "outputs"
MANUAL = BASE_DIR / "manual_audit_sample_completed.csv"
REVIEWED = BASE_DIR / "audit_addendum_reviewed.csv"
FOLDERS = {"World Cup 2022": BASE_DIR / "data" / "world_cup_2022" / "events",
           "Euro 2020": BASE_DIR / "data" / "euro_2020" / "events"}
SEED = 42
PER_CATEGORY = 5   # extra corners per hard-case category drawn from outside the manual sample
NO_TERMINAL = "not_applicable_15s_time_cap"


def read(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 0.0
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def yes(v):
    return v.strip().lower() == "yes"


def part_a(seqs):
    manual = read(MANUAL)
    rows = []
    for m in manual:
        s = seqs.get(m["corner_id"])
        if s is None:
            rows.append({"corner_id": m["corner_id"], "found": 0})
            continue
        term = s["terminal_event_id"] or NO_TERMINAL
        checks = {
            "terminal_ok": term == m["manual_terminal_event_id"],
            "count_ok": int(s["sequence_event_count"]) == int(m["manual_sequence_event_count"]),
            "shot_ok": int(s["shot"]) == yes(m["shot_within_15s"]),
            "window_ok": all(int(s[f"shot_{w}s"]) == yes(m[f"shot_within_{w}s"]) for w in (10, 20, 60)),
            "goal_ok": int(s["goal"]) == yes(m["goal_within_sequence"]),
        }
        rows.append({"corner_id": m["corner_id"], "found": 1,
                     "sampling_category": m["audit_sampling_category"],
                     "original_error": m["error_category"],
                     "reviewer_terminal_event": m["manual_terminal_event_id"],
                     "extractor_terminal_event": term,
                     "reviewer_event_count": m["manual_sequence_event_count"],
                     "extractor_event_count": s["sequence_event_count"],
                     "reviewer_shot_15s": int(yes(m["shot_within_15s"])),
                     "extractor_shot": s["shot"],
                     **{k: int(v) for k, v in checks.items()},
                     "all_ok": int(all(checks.values()))})
    return manual, rows


def part_b(seqs, sampled):
    pool = [s for s in seqs.values() if s["eligible"] == "1" and s["corner_id"] not in sampled]
    corners = {c["corner_id"]: c for c in read(OUT / "corners.csv")}
    rng = random.Random(SEED)
    cats = [
        ("won_another_corner", lambda s: s["won_corner"] == "1", None),
        ("penalty_awarded", lambda s: s["penalty_awarded"] == "1", None),
        ("own_goal", lambda s: s["own_goal"] == "1", None),
        ("short_corner", lambda s: corners[s["corner_id"]]["is_short"] == "1", PER_CATEGORY),
        ("second_phase_shot_after_clearance", lambda s: s["second_phase_shot"] == "1", PER_CATEGORY),
        ("foul_by_defence", lambda s: s["foul_by"] == "defence" and s["penalty_awarded"] == "0", PER_CATEGORY),
        ("foul_by_attack", lambda s: s["foul_by"] == "attack", PER_CATEGORY),
        ("multiple_shots", lambda s: int(s["shot_count"]) > 1, PER_CATEGORY),
    ]
    chosen, seen = [], set()
    for cat, test, k in cats:
        group = sorted((s for s in pool if test(s) and s["corner_id"] not in seen), key=lambda s: s["corner_id"])
        if k is not None and len(group) > k:
            group = rng.sample(group, k)
        for s in group:
            seen.add(s["corner_id"])
            chosen.append({"corner_id": s["corner_id"], "hard_case": cat, "competition": s["competition"],
                           "match_id": s["match_id"], "attacking_team": s["attacking_team"],
                           "terminal_reason": s["terminal_reason"], "terminal_event_id": s["terminal_event_id"],
                           "outcome": s["outcome"], "shot": s["shot"], "goal": s["goal"],
                           "sequence_event_count": s["sequence_event_count"],
                           "reviewer_ok": "", "reviewer": "", "notes": ""})
    return chosen


def sheet(chosen, seqs):
    lines = ["# Hard-case audit sheet", "",
             "For each corner, open the raw JSON and check the listed events against the rule in "
             "METHODOLOGY.md. Then fill `reviewer_ok` (yes/no), `reviewer` and `notes` in "
             "`outputs/audit_addendum.csv`.", ""]
    cache = {}
    for c in chosen:
        path = FOLDERS[c["competition"]] / f"{c['match_id']}.json"
        if path not in cache:
            ev = json.load(open(path, encoding="utf-8"))
            cache[path] = {e["id"]: e for e in ev}
        by_id = cache[path]
        corner_id = c["corner_id"].rsplit("_", 1)[-1]
        ids = [corner_id] + [x for x in seqs[c["corner_id"]]["sequence_event_ids"].split(";") if x]
        lines += [f"## {c['corner_id']}", "",
                  f"- Hard case: {c['hard_case']}",
                  f"- Attacking team: {c['attacking_team']}",
                  f"- Extractor: ends on `{c['terminal_reason']}`, outcome `{c['outcome']}`, shot = {c['shot']}, "
                  f"goal = {c['goal']}", "",
                  "| # | Time | Type | Team | Possession | Detail |", "|---:|---|---|---|---:|---|"]
        for n, i in enumerate(ids):
            e = by_id[i]
            t = e.get("type", {}).get("name", "")
            detail = (e.get("shot", {}).get("outcome", {}).get("name", "") if t == "Shot"
                      else e.get("pass", {}).get("type", {}).get("name", "") if t == "Pass"
                      else e.get("duel", {}).get("type", {}).get("name", "") if t == "Duel"
                      else "penalty" if e.get("foul_committed", {}).get("penalty") else "")
            lines.append(f"| {n} | {e.get('timestamp', '')} | {t} | {e.get('team', {}).get('name', '')} | "
                         f"{e.get('possession', '')} | {detail} |")
        lines.append("")
    (OUT / "audit_sheet.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)


def main():
    seqs = {s["corner_id"]: s for s in read(OUT / "corner_sequences.csv")}
    manual, rows = part_a(seqs)
    write(OUT / "audit_results.csv", rows)
    chosen = part_b(seqs, {m["corner_id"] for m in manual})
    write(OUT / "audit_addendum.csv", chosen)
    sheet(chosen, seqs)

    n = len(rows)
    found = [r for r in rows if r["found"]]
    orig = Counter(m["error_category"] for m in manual)
    wrong = n - orig.get("correct", 0)
    lines = ["# Phase 1 audit report", "",
             "## Original extraction (before corrections)", "",
             f"The team reviewed {n} corners by hand against the raw StatsBomb JSON, comparing event-ID sets. "
             f"{wrong} of {n} original extractions were wrong.", "",
             "| Error category | Cases |", "|---|---:|"]
    lines += [f"| {k} | {v} |" for k, v in orig.most_common()]
    lines += ["", "Corrections applied in `extract_corners.py`: no 10-action cap, shots do not end the sequence, "
              "possession compared by number and team, explicit restart / foul / offside / stoppage / period "
              "boundaries, direct corner shots kept as a separate category, first contact as the first on-ball "
              "action after the kick, and every sequence event ID stored.", "",
              "## Corrected extraction against the manual audit (regression check, not independent)", "",
              "These 100 corners were used to find and fix the errors, so agreement here does not estimate "
              "accuracy. See `audit_fresh.py` for the independent audit.", "",
              f"Corners found in the new output: {len(found)} of {n}", "",
              "| Check | Agree | Rate | 95% CI |", "|---|---:|---:|---|"]
    for key, label in [("terminal_ok", "Terminal event"), ("count_ok", "Event count"),
                       ("shot_ok", "Shot within 15 s"), ("window_ok", "Shot within 10 / 20 / 60 s"),
                       ("goal_ok", "Goal"),
                       ("all_ok", "All checks")]:
        k = sum(r[key] for r in found)
        lo, hi = wilson(k, len(found))
        lines.append(f"| {label} | {k}/{len(found)} | {k / len(found):.0%} | {lo:.0%} - {hi:.0%} |")
    bad = [r for r in found if not r["all_ok"]]
    lines += ["", f"Disagreements: {len(bad)}. See `outputs/audit_results.csv`." if bad else
              "", "The manual sample was stratified toward difficult cases (old cutoff, shot outcome, "
              "clearance then shot, ground pass, foul or restart, missing technique), so its shot rate is "
              "higher than the full-data rate.", "",
              "## Hard cases (Part B)", "",
              "The manual sample contains no corner that wins another corner and no penalty. "
              f"`outputs/audit_addendum.csv` lists {len(chosen)} corners from outside the sample:", "",
              "| Hard case | Corners |", "|---|---:|"]
    lines += [f"| {k} | {v} |" for k, v in Counter(c["hard_case"] for c in chosen).items()]
    if REVIEWED.exists():
        rev = read(REVIEWED)
        done = [r for r in rev if r["reviewer_ok"].strip()]
        n_bad = sum(1 for r in done if not yes(r["reviewer_ok"]))
        lines += ["", f"Status: reviewed {len(done)} of {len(rev)} in `audit_addendum_reviewed.csv`; {n_bad} wrong."]
    else:
        lines += ["", "Status: **pending human review**. Fill `reviewer_ok`, `reviewer` and `notes` using "
                  "`outputs/audit_sheet.md`, save the result as `audit_addendum_reviewed.csv` in the repo root "
                  "(rerunning this script overwrites `outputs/audit_addendum.csv`), then rerun."]
    (OUT / "audit_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
