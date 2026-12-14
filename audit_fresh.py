"""Independent audit: 50 random corners never used in the fixes, plus a second reviewer.

Usage (repo root, after extract_corners.py and audit_corners.py):
    python audit_fresh.py make    # draw the sample, write blind sheets and blank reviewer files
    python audit_fresh.py score   # after reviewers fill in their CSVs

Reviewers must not look at outputs/corner_sequences.csv. Do not edit the extractor to fix a
disagreement in this sample; log it, and if a fix is needed draw a new sample with a new SEED.
"""
import csv
import json
import math
import random
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE / "outputs"
FOLDERS = {"World Cup 2022": BASE / "data" / "world_cup_2022" / "events",
           "Euro 2020": BASE / "data" / "euro_2020" / "events"}
SEED, N, N_SECOND = 2026, 50, 25
FIELDS = ["last_event_id", "shot_15s", "goal", "first_contact", "notes"]
KEYS = ("last_event_id", "shot", "goal", "first_contact", "all")
HEADER = [
    "# Blind audit sheet", "",
    "No extractor labels are shown. For each corner record `last_event_id` (last event inside the "
    "sequence, or `none`), `shot_15s` (yes/no), `goal` (yes/no) and `first_contact` (attack/defence/none).", "",
    "Sequence rule. Read events in order. The sequence stops at the FIRST of: an event more than 15.0 s "
    "after the kick (excluded); a Half End or a new period (excluded); or any of the following, where the "
    "event itself is INCLUDED: a restart pass (throw-in, goal kick, corner), a Foul Committed, "
    "an Offside (or a Pass with an offside outcome), an Injury Stoppage, a change of possession number or "
    "possession team, or a Shot taken directly from the corner kick. "
    "Foul Won is not included. Other shots do not stop the sequence.", "",
    "First contact. Take the first on-ball action. Skip Pressure, Foul Won and similar off-ball records, and "
    "skip a Ball Receipt* whose Detail says Incomplete. `attack` if that event's Team is the attacking "
    "team, `defence` otherwise, `none` if a foul or offside comes first.", ""]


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


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in set(a) | set(b))
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def sec(ts):
    h, m, s = ts.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def make():
    seqs = read(OUT / "corner_sequences.csv")
    used = {r["corner_id"] for r in read(BASE / "manual_audit_sample_completed.csv")}
    used |= {r["corner_id"] for r in read(OUT / "audit_addendum.csv")}
    pool = sorted(s["corner_id"] for s in seqs if s["eligible"] == "1" and s["corner_id"] not in used)
    rng = random.Random(SEED)
    pick = rng.sample(pool, N)
    second = set(rng.sample(pick, N_SECOND))
    write(OUT / "audit_fresh_sample.csv", [{"corner_id": c, "second_reviewer": int(c in second)} for c in pick])
    blank = lambda c: {"corner_id": c, **{f: "" for f in FIELDS}}
    write(OUT / "audit_fresh_reviewer1.csv", [blank(c) for c in pick])
    write(OUT / "audit_fresh_reviewer2.csv", [blank(c) for c in pick if c in second])
    blocks = []
    cache = {}
    for cid in pick:
        comp = next(c for c in FOLDERS if cid.startswith(c + "_"))
        match_id, eid = cid[len(comp) + 1:].split("_", 1)
        if (comp, match_id) not in cache:
            ev = json.load(open(FOLDERS[comp] / f"{match_id}.json", encoding="utf-8"))
            cache[(comp, match_id)] = sorted(ev, key=lambda e: e.get("index", 0))
        ev = cache[(comp, match_id)]
        i = next(k for k, e in enumerate(ev) if e["id"] == eid)
        t0 = sec(ev[i]["timestamp"])
        blk = [f"## {cid}", f"Attacking team: {ev[i]['team']['name']}, period {ev[i]['period']}", "",
               "| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |", "|---:|---:|---|---|---|---:|---|---|"]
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
    flat = lambda bs: [line for b in bs for line in b]
    (OUT / "audit_fresh_sheet.md").write_text("\n".join(HEADER + flat(blocks)) + "\n", encoding="utf-8")
    for k, part in enumerate((blocks[:25], blocks[25:]), 1):
        (OUT / f"audit_fresh_sheet_part{k}.md").write_text("\n".join(HEADER + flat(part)) + "\n", encoding="utf-8")


def check(s, r):
    """Compare one reviewer row with the extractor row for the same corner."""
    ids = [x for x in s["sequence_event_ids"].split(";") if x]
    ck = {"last_event_id": (ids[-1] if ids else "none") == (r["last_event_id"].strip() or "none"),
          "shot": int(s["shot"]) == (r["shot_15s"].strip().lower() == "yes"),
          "goal": int(s["goal"]) == (r["goal"].strip().lower() == "yes"),
          "first_contact": s["first_contact"] == r["first_contact"].strip().lower()}
    ck["all"] = all(ck.values())
    return ck


def score():
    seqs = {s["corner_id"]: s for s in read(OUT / "corner_sequences.csv")}
    r1 = {r["corner_id"]: r for r in read(OUT / "audit_fresh_reviewer1.csv")}
    r2 = {r["corner_id"]: r for r in read(OUT / "audit_fresh_reviewer2.csv") if r["last_event_id"].strip()}
    rows = [{"corner_id": cid, **{k: int(v) for k, v in check(seqs[cid], r).items()}} for cid, r in r1.items()]
    write(OUT / "audit_fresh_results.csv", rows)
    n = len(rows)
    L = ["# Independent audit (fresh random sample)", "",
         f"Corners: {n} (sampling seed {SEED}, drawn from eligible corners not used in the manual audit or the addendum). "
         "Reviewer 1 vs extractor.", "",
         "| Check | Agree | Accuracy | 95% CI (Wilson) |", "|---|---:|---:|---|"]
    for k in KEYS:
        p = sum(r[k] for r in rows)
        lo, hi = wilson(p, n)
        L.append(f"| {k} | {p}/{n} | {p / n:.1%} | {lo:.1%} - {hi:.1%} |")
    res2 = {cid: check(seqs[cid], r) for cid, r in r2.items()}
    if r2:
        m = len(res2)
        L += ["", f"## Reviewer 2 vs extractor (n = {m})", "",
              "| Check | Agree | Accuracy | 95% CI (Wilson) |", "|---|---:|---:|---|"]
        for k in KEYS:
            p = sum(v[k] for v in res2.values())
            lo, hi = wilson(p, m)
            L.append(f"| {k} | {p}/{m} | {p / m:.1%} | {lo:.1%} - {hi:.1%} |")
        L += ["", f"## Inter-reviewer agreement (n = {len(r2)})", "", "| Field | Agreement | Cohen's kappa |", "|---|---:|---:|"]
        for f in ("last_event_id", "shot_15s", "goal", "first_contact"):
            a = [r1[c][f].strip().lower() for c in r2]
            b = [r2[c][f].strip().lower() for c in r2]
            L.append(f"| {f} | {sum(x == y for x, y in zip(a, b)) / len(a):.1%} | {kappa(a, b):.2f} |")
    bad = [r["corner_id"] for r in rows if not r["all"]]
    L += ["", f"Reviewer 1 disagreements with the extractor: {len(bad)}"] + [f"- {b}" for b in bad]
    if r2:
        bad2 = [f"{c} ({', '.join(k for k, v in ck.items() if not v and k != 'all')})"
                for c, ck in res2.items() if not ck["all"]]
        L += ["", f"Reviewer 2 disagreements with the extractor: {len(bad2)}"] + [f"- {b}" for b in bad2]
    (OUT / "audit_fresh_report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    {"make": make, "score": score}[sys.argv[1]]()
