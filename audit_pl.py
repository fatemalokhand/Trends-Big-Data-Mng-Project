"""Blind audit of 25 random Premier League 2015/16 corners, one reviewer.

Usage (repo root, after extract_premier_league_corners.py; raw data in data/premier_league_2015_2016/events):
    python audit_pl.py make    # draw 25 corners, write the blind sheet and a blank reviewer file
    python audit_pl.py score   # after the reviewer fills in outputs/premier_league_2015_2016/audit_pl_reviewer1.csv

The reviewer must not open outputs/premier_league_2015_2016/corner_sequences.csv.
If errors are found, log them, fix extract_corners.py, and draw a new sample with a new SEED.
"""
import csv
import json
import math
import random
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE / "outputs" / "premier_league_2015_2016"
COMP = "Premier League 2015/2016"
EVENTS = BASE / "data" / "premier_league_2015_2016" / "events"
SEED, N = 2027, 25
FIELDS = ["last_event_id", "shot_15s", "goal", "first_contact", "notes"]
KEYS = ("last_event_id", "shot", "goal", "first_contact", "all")
HEADER = [
    "# Blind audit sheet: Premier League 2015/16", "",
    "No extractor labels are shown. For each corner record `last_event_id` (last event inside the "
    "sequence, or `none`), `shot_15s` (yes/no), `goal` (yes/no, an own goal for the attacking team counts) "
    "and `first_contact` (attack/defence/none).", "",
    "Sequence rule. Read events in order. The sequence stops at the FIRST of: an event more than 15.0 s "
    "after the kick (excluded); a Half End or a new period (excluded); or any of the following, where the "
    "event itself is INCLUDED: a restart pass (throw-in, goal kick, free kick, corner), a Foul Committed, "
    "an Offside (or a Pass with an offside outcome), an Injury Stoppage or Referee Ball-Drop, a change of "
    "possession number or possession team. Foul Won is not included. Shots do not stop the sequence.", "",
    "First contact. Take the first on-ball action after the kick, by either team. Skip Pressure, Foul Won "
    "and similar off-ball records, and skip a Ball Receipt* whose Detail says Incomplete. `attack` if that "
    "event's Team is the attacking team, `defence` otherwise, `none` if a foul or offside comes first.", ""]


def read(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def write(p, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, c - h), min(1, c + h)


def sec(ts):
    h, m, s = ts.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def make():
    seqs = read(OUT / "corner_sequences.csv")
    pool = sorted(s["corner_id"] for s in seqs if s["eligible"] == "1")
    pick = random.Random(SEED).sample(pool, N)
    write(OUT / "audit_pl_sample.csv", [{"corner_id": c} for c in pick])
    write(OUT / "audit_pl_reviewer1.csv", [{"corner_id": c, **{f: "" for f in FIELDS}} for c in pick])
    blocks, cache = [], {}
    for cid in pick:
        match_id, eid = cid[len(COMP) + 1:].split("_", 1)
        if match_id not in cache:
            ev = json.load(open(EVENTS / f"{match_id}.json", encoding="utf-8"))
            cache[match_id] = sorted(ev, key=lambda e: e.get("index", 0))
        ev = cache[match_id]
        i = next(k for k, e in enumerate(ev) if e["id"] == eid)
        t0 = sec(ev[i]["timestamp"])
        blk = [f"## {cid}", f"Attacking team: {ev[i]['team']['name']}, period {ev[i]['period']}", "",
               "| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |",
               "|---:|---:|---|---|---|---:|---|---|"]
        for n, e in enumerate(ev[i + 1:i + 60], 1):
            if e["period"] != ev[i]["period"] or sec(e["timestamp"]) - t0 > 20:
                break
            ty = e["type"]["name"]
            d = (e.get("shot", {}).get("outcome", {}).get("name", "") if ty == "Shot"
                 else e.get("pass", {}).get("type", {}).get("name", "") if ty == "Pass"
                 else e.get("duel", {}).get("type", {}).get("name", "") if ty == "Duel"
                 else e.get("ball_receipt", {}).get("outcome", {}).get("name", "") if ty == "Ball Receipt*"
                 else "")
            blk.append(f"| {n} | {sec(e['timestamp']) - t0:.1f} | {e['id']} | {ty} | {e['team']['name']} | "
                       f"{e.get('possession', '')} | {e.get('possession_team', {}).get('name', '')} | {d} |")
        blk.append("")
        blocks.append(blk)
    (OUT / "audit_pl_sheet.md").write_text(
        "\n".join(HEADER + [x for b in blocks for x in b]) + "\n", encoding="utf-8")


def check(s, r):
    ids = [x for x in s["sequence_event_ids"].split(";") if x]
    ck = {"last_event_id": (ids[-1] if ids else "none") == (r["last_event_id"].strip() or "none"),
          "shot": int(s["shot"]) == (r["shot_15s"].strip().lower() == "yes"),
          "goal": int(s["goal"]) == (r["goal"].strip().lower() == "yes"),
          "first_contact": s["first_contact"] == r["first_contact"].strip().lower()}
    ck["all"] = all(ck.values())
    return ck


def score():
    seqs = {s["corner_id"]: s for s in read(OUT / "corner_sequences.csv")}
    r1 = [r for r in read(OUT / "audit_pl_reviewer1.csv") if r["last_event_id"].strip()]
    assert len(r1) == N, f"reviewer file has {len(r1)} completed rows, expected {N}"
    rows = [{"corner_id": r["corner_id"], **{k: int(v) for k, v in check(seqs[r["corner_id"]], r).items()}} for r in r1]
    write(OUT / "audit_pl_results.csv", rows)
    n = len(rows)
    L = ["# Blind audit: Premier League 2015/16 (one reviewer)", "",
         f"Corners: {n} (seed {SEED}, drawn from eligible corners). Reviewer vs extractor.", "",
         "| Check | Agree | Accuracy | 95% CI (Wilson) |", "|---|---:|---:|---|"]
    for k in KEYS:
        p = sum(r[k] for r in rows)
        lo, hi = wilson(p, n)
        L.append(f"| {k} | {p}/{n} | {p / n:.1%} | {lo:.1%} - {hi:.1%} |")
    bad = [r["corner_id"] for r in rows if not r["all"]]
    L += ["", f"Disagreements with the extractor: {len(bad)}"] + [f"- {b}" for b in bad]
    (OUT / "audit_pl_report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    {"make": make, "score": score}[sys.argv[1]]()
