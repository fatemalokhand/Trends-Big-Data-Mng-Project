"""Audit a reproducible sample of corner sequences against the raw StatsBomb events.

For each sampled corner this script re-reads the original match JSON and checks,
using logic written independently of extract_corners.py:

  1. corner_found        the event ID exists in the raw file and is a corner pass
  2. membership_ok       the extracted event IDs equal the raw events between the
                         corner and the stopping point
  3. order_ok            extracted events are in raw `index` order, no gaps
  4. terminal_ok         the recorded terminal event / reason is what the raw data show
  5. outcome_ok          the outcome label and the binary `shot` label are correct
  6. cutoff_ok           elapsed time <= 15 s and on-ball actions <= 10, and when a
                         cutoff fired, the next raw event really is past the limit
  7. no_missed_shot      no attacking-team shot occurs in the same possession within
                         15 s after the stopping point (flags labels the cutoff hides)

Outputs:
  outputs/audit_sample.csv   the sampled corner IDs (fixed seed)
  outputs/audit_results.csv  one row per audited corner with every check
  outputs/audit_sheet.md     human-readable event listing for manual sign-off
  outputs/audit_report.md    summary with 95% confidence intervals

Run:  python audit_corners.py [--sample-size 100]
"""

import argparse
import csv
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUT = BASE_DIR / "outputs"
FOLDERS = {"World Cup 2022": BASE_DIR / "data" / "world_cup_2022" / "events",
           "Euro 2020": BASE_DIR / "data" / "euro_2020" / "events"}
SEED = 42
LIMIT_S, LIMIT_A = 15.0, 10
BOOKKEEPING = {"Ball Receipt*", "Pressure", "Substitution", "Tactical Shift", "Injury Stoppage",
               "Player Off", "Player On", "Bad Behaviour", "Starting XI", "Half Start"}
RESTARTS = {"Goal Kick", "Throw-in", "Free Kick", "Corner", "Kick Off"}


def nm(d, *path):
    for k in path:
        d = d.get(k, {}) if isinstance(d, dict) else {}
    return d.get("name", "") if isinstance(d, dict) else ""


def secs(ts):
    h, m, s = ts.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0, c - h), min(1, c + h))


def expected(raw, ci):
    """Independent re-derivation of the stopping point. Returns dict."""
    c = raw[ci]
    team, poss, per, t0 = nm(c, "team"), c["possession"], c["period"], secs(c["timestamp"])
    ids, actions, j = [], 0, ci + 1
    while j < len(raw):
        e = raw[j]
        k, et = nm(e, "type"), nm(e, "team")
        ptype = nm(e, "pass", "type")
        if e["period"] != per or k == "Half End":
            return dict(ids=ids, reason="period_end", term=None, label="no_shot", stop=j)
        if k == "Pass" and ptype in RESTARTS:
            return dict(ids=ids, reason="restart", term=e, label="restart", stop=j)
        if secs(e["timestamp"]) - t0 > LIMIT_S:
            return dict(ids=ids, reason="time_cutoff", term=None, label="no_shot", stop=j)
        ids.append(e["id"])
        if k not in BOOKKEEPING:
            actions += 1
        label = None
        if k == "Shot":
            label = ("goal" if nm(e, "shot", "outcome") == "Goal" else "shot_no_goal") if et == team \
                else "possession_loss"
        elif k == "Own Goal For":
            label = "own_goal" if et == team else "possession_loss"
        elif k == "Own Goal Against":
            label = "own_goal" if et != team else "possession_loss"
        elif k == "Foul Committed":
            label = "foul_by_attack" if et == team else "foul_by_defence"
        elif k == "Offside" or nm(e, "pass", "outcome") == "Pass Offside":
            label = "offside"
        elif k == "Referee Ball-Drop":
            label = "restart"
        elif e["possession"] != poss:
            label = "possession_loss"
        if label:
            return dict(ids=ids, reason=k, term=e, label=label, stop=j + 1)
        if actions >= LIMIT_A:
            return dict(ids=ids, reason="action_cutoff", term=None, label="no_shot", stop=j + 1)
        j += 1
    return dict(ids=ids, reason="end_of_file", term=None, label="no_shot", stop=j)


def missed_shot(raw, ci, stop):
    """Attacking shot in the same possession within 15 s *after* the stopping point."""
    c = raw[ci]
    t_stop = secs(raw[stop - 1]["timestamp"]) if stop - 1 > ci else secs(c["timestamp"])
    for e in raw[stop:]:
        if e["period"] != c["period"] or e["possession"] != c["possession"]:
            return ""
        if secs(e["timestamp"]) - t_stop > LIMIT_S:
            return ""
        if nm(e, "type") == "Shot" and nm(e, "team") == nm(c, "team"):
            return e["id"]
    return ""


TARGETED_QUOTAS = [  # case type, how many to sample (all if fewer exist)
    ("direct_corner_shot", 2),
    ("short_corner", 15),
    ("second_phase_shot", 15),
    ("wins_another_corner", 12),
    ("penalty_awarded", 5),
    ("foul_or_penalty", 10),
]


def case_types(seq, corner, events):
    """All hard-case labels that apply to one corner."""
    types = []
    if seq["eligible"] == "0":
        types.append("direct_corner_shot")
    if corner.get("delivery_type") == "short":
        types.append("short_corner")
    if seq["shot"] == "1" and seq["eligible"] == "1":
        team = seq["attacking_team"]
        before_shot = [e for e in events[1:] if e["event_type"] != "Shot"]
        if any(e["team"] != team and e["event_type"] in {"Clearance", "Block", "Interception", "Goal Keeper"}
               for e in before_shot):
            types.append("second_phase_shot")
    if seq["terminal_reason"] == "restart_corner":
        types.append("wins_another_corner")
    if seq.get("penalty_awarded") == "1":
        types.append("penalty_awarded")
    if seq["outcome"] in {"foul_by_attack", "foul_by_defence"}:
        types.append("foul_or_penalty")
    return types


def sample(seqs, corners, events, n):
    """Targeted hard cases first, then a random fill to n (fixed seed, no duplicates)."""
    rng = random.Random(SEED)
    tagged = {s["corner_id"]: case_types(s, corners[s["corner_id"]], events[s["corner_id"]]) for s in seqs}
    picked, used = [], set()
    for case, quota in TARGETED_QUOTAS:
        pool = sorted(s["corner_id"] for s in seqs if case in tagged[s["corner_id"]] and s["corner_id"] not in used)
        for cid in rng.sample(pool, min(quota, len(pool))):
            picked.append((cid, case))
            used.add(cid)
    rest = sorted(s["corner_id"] for s in seqs if s["corner_id"] not in used and s["eligible"] == "1")
    for cid in rng.sample(rest, n - len(picked)):
        picked.append((cid, "random"))
    by_id = {s["corner_id"]: s for s in seqs}
    return [(by_id[cid], case, tagged[cid]) for cid, case in picked]


MANUAL_FIELDS = ["corner_id", "case_type", "reviewer", "events_ok", "terminal_ok", "outcome_ok",
                 "first_contact_ok", "error_type", "fix_applied", "notes"]


def check_one(s, rows, raw, pos):
    """Automated re-derivation for one corner. Returns a result dict."""
    res = {"corner_id": s["corner_id"], "competition": s["competition"], "match_id": s["match_id"],
           "extracted_outcome": s["outcome"], "extracted_reason": s["terminal_reason"]}
    ci = pos.get(s["corner_id"].rsplit("_", 1)[1])
    if ci is not None and s["eligible"] == "0":  # direct corner shot
        e = raw[ci]
        ok = nm(e, "type") == "Shot" and nm(e, "shot", "type") == "Corner"
        lab = "goal" if nm(e, "shot", "outcome") == "Goal" else "shot_no_goal"
        res.update(corner_found=int(ok), membership_ok=1, order_ok=1, expected_outcome=lab,
                   outcome_ok=int(lab == s["outcome"]), shot_label_ok=int(s["shot"] == "1"),
                   terminal_ok=int(s["terminal_event_id"] == e["id"]), cutoff_ok=1, missed_shot_event_id="")
    elif ci is None or nm(raw[ci], "pass", "type") != "Corner":
        res.update(corner_found=0, audit_status="FAIL", notes="corner not found")
        return res, None
    else:
        res["corner_found"] = 1
        exp = expected(raw, ci)
        got = [r["event_id"] for r in rows[1:]]
        idx = [pos.get(g, -1) for g in got]
        res["membership_ok"] = int(got == exp["ids"])
        res["order_ok"] = int(idx == list(range(ci + 1, ci + 1 + len(idx))))
        res["expected_outcome"] = exp["label"]
        res["outcome_ok"] = int(exp["label"] == s["outcome"])
        res["shot_label_ok"] = int(int(exp["label"] in {"shot_no_goal", "goal"}) == int(s["shot"]))
        res["terminal_ok"] = int((exp["term"]["id"] if exp["term"] else "") == s["terminal_event_id"])
        el, n_act = float(s["elapsed_seconds"]), int(s["sequence_action_count"])
        cut_ok = el <= LIMIT_S and n_act <= LIMIT_A
        if s["terminal_reason"] == "time_cutoff":
            nxt = raw[ci + 1 + len(got)] if ci + 1 + len(got) < len(raw) else None
            cut_ok &= nxt is not None and secs(nxt["timestamp"]) - secs(raw[ci]["timestamp"]) > LIMIT_S
        if s["terminal_reason"] == "action_cutoff":
            cut_ok &= n_act == LIMIT_A
        res["cutoff_ok"] = int(cut_ok)
        res["missed_shot_event_id"] = missed_shot(raw, ci, exp["stop"]) if s["shot"] == "0" else ""
    checks = ["corner_found", "membership_ok", "order_ok", "outcome_ok", "shot_label_ok", "terminal_ok", "cutoff_ok"]
    res["audit_status"] = "PASS" if all(res[c] for c in checks) else "FAIL"
    res["notes"] = "cutoff hides a later shot in same possession" if res.get("missed_shot_event_id") else ""
    return res, ci


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample-size", type=int, default=100)
    n = ap.parse_args().sample_size

    seqs = list(csv.DictReader(open(OUT / "corner_sequences.csv", encoding="utf-8")))
    corners = {c["corner_id"]: c for c in csv.DictReader(open(OUT / "corners.csv", encoding="utf-8"))}
    events = defaultdict(list)
    for r in csv.DictReader(open(OUT / "sequence_events_audit.csv", encoding="utf-8")):
        events[r["corner_id"]].append(r)
    for k in events:
        events[k].sort(key=lambda r: int(r["event_number"]))
    picked = sample(seqs, corners, events, n)

    raw_cache, results = {}, []
    sheet = ["# Corner audit sheet (manual review)", "",
             "For each block, open the raw match JSON (or read the rows below, which come from it) and check: "
             "(1) the listed events are exactly the raw events after the corner, in order; "
             "(2) the sequence stops at the right event; (3) the outcome and `shot` label are right; "
             "(4) first contact is right. Record your marks in `outputs/manual_audit.csv`.", ""]
    for s, case, tags in picked:
        key = (s["competition"], s["match_id"])
        if key not in raw_cache:
            raw = json.load(open(FOLDERS[s["competition"]] / f"{s['match_id']}.json", encoding="utf-8"))
            raw.sort(key=lambda e: e["index"])
            raw_cache[key] = (raw, {e["id"]: i for i, e in enumerate(raw)})
        raw, pos = raw_cache[key]
        rows = events[s["corner_id"]]
        res, ci = check_one(s, rows, raw, pos)
        res["case_type"] = case
        res["all_case_tags"] = ";".join(tags)
        results.append(res)

        c = corners[s["corner_id"]]
        sheet += [f"## {len(results)}. {s['corner_id']}", "",
                  f"Case: **{case}** | team: {s['attacking_team']} | delivery: {c['delivery_type']} -> "
                  f"{c['target_zone']} | outcome: `{s['outcome']}` | reason: `{s['terminal_reason']}` | "
                  f"shot: {s['shot']} | first contact: {s['first_contact']} | "
                  f"{float(s['elapsed_seconds']):.1f} s, {s['sequence_action_count']} actions", "",
                  "| # | raw index | type | team | time | possession | detail |", "|---|---|---|---|---|---|---|"]
        for r in rows:
            sheet.append(f"| {r['event_number']} | {r['event_index']} | {r['event_type']} | {r['team']} | "
                         f"{r['timestamp']} | {r['possession']} | {r['detail']} |")
        if ci is not None:
            start = ci + len(rows)
            for k, e in enumerate(raw[start:start + 3], 1):
                sheet.append(f"| next {k} (excluded) | {e['index']} | {nm(e, 'type')} | {nm(e, 'team')} | "
                             f"{e['timestamp']} | {e['possession']} | "
                             f"{nm(e, 'pass', 'type') or nm(e, 'shot', 'outcome')} |")
        sheet.append("")

    with open(OUT / "audit_sample.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["corner_id", "case_type"])
        w.writerows([[s["corner_id"], case] for s, case, _ in picked])
    fields = list(dict.fromkeys(k for r in results for k in r))
    with open(OUT / "audit_results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(results)
    (OUT / "audit_sheet.md").write_text("\n".join(sheet) + "\n", encoding="utf-8")

    # Manual review file: created once, never overwritten, so reviewers' marks survive reruns.
    manual = OUT / "manual_audit.csv"
    if not manual.exists():
        with open(manual, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=MANUAL_FIELDS)
            w.writeheader()
            for s, case, _ in picked:
                w.writerow({"corner_id": s["corner_id"], "case_type": case})

    total = len(results)
    lines = ["# Audit report", "",
             f"Sample: {total} corners (seed {SEED}). Hard cases were sampled on purpose, then the rest at random.",
             "", "## Sample composition", "", "| Case type | n |", "|---|---:|"]
    lines += [f"| {k} | {v} |" for k, v in Counter(r["case_type"] for r in results).items()]
    lines += ["", "## Automated cross-check", "",
              "A second, independently written implementation re-derives each sequence from the raw JSON.", "",
              "| Check | Passed | Rate | 95% CI (Wilson) |", "|---|---:|---:|---|"]
    for c in ["corner_found", "membership_ok", "order_ok", "terminal_ok", "outcome_ok", "shot_label_ok",
              "cutoff_ok"]:
        k = sum(int(r.get(c, 0)) for r in results)
        lo, hi = wilson(k, total)
        lines.append(f"| {c} | {k}/{total} | {k / total:.1%} | {lo:.1%} - {hi:.1%} |")
    k = sum(r["audit_status"] == "PASS" for r in results)
    lo, hi = wilson(k, total)
    lines.append(f"| **all checks** | {k}/{total} | {k / total:.1%} | {lo:.1%} - {hi:.1%} |")
    fails = [r for r in results if r["audit_status"] != "PASS"]
    lines += ["", "Failures: " + (", ".join(r["corner_id"] for r in fails) if fails else "none.")]
    missed = [r for r in results if r.get("missed_shot_event_id")]
    lines += ["", f"Cutoff sensitivity: {len(missed)} sampled `shot = 0` corners have an attacking shot in the same "
              "possession shortly after the stopping point (correct under the rule)."]
    lines += manual_summary(manual)
    (OUT / "audit_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


def manual_summary(path):
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8")) if r.get("reviewer")]
    out = ["", "## Manual review", ""]
    if not rows:
        return out + ["Not yet filled in. Reviewers mark `events_ok`, `terminal_ok`, `outcome_ok`, "
                      "`first_contact_ok` as 1/0 in `outputs/manual_audit.csv`, plus `error_type` and "
                      "`fix_applied` for any 0."]
    n = len(rows)
    out += [f"Reviewed: {n} corners by {len({r['reviewer'] for r in rows})} reviewer(s).", "",
            "| Check | Correct | Rate | 95% CI |", "|---|---:|---:|---|"]
    for c in ["events_ok", "terminal_ok", "outcome_ok", "first_contact_ok"]:
        k = sum(r[c].strip() == "1" for r in rows)
        lo, hi = wilson(k, n)
        out.append(f"| {c} | {k}/{n} | {k / n:.1%} | {lo:.1%} - {hi:.1%} |")
    wrong = [r for r in rows if "0" in (r["events_ok"], r["terminal_ok"], r["outcome_ok"], r["first_contact_ok"])]
    out += ["", f"Corners with at least one error: {len(wrong)}.", "", "| Error type | n | Fix |", "|---|---:|---|"]
    for et, k in Counter(r["error_type"] or "(unspecified)" for r in wrong).items():
        fix = next((r["fix_applied"] for r in wrong if (r["error_type"] or "(unspecified)") == et), "")
        out.append(f"| {et} | {k} | {fix} |")
    return out


if __name__ == "__main__":
    main()
