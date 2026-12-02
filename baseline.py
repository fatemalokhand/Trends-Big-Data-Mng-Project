"""Match-level split and baselines for the binary target `shot`.

Target: shot = 1 if the attacking team records at least one shot within the
corner sequence (see METHODOLOGY.md), else 0.

Split: matches (not corners) are assigned 70 / 15 / 15 to train / validation /
test, separately within each competition, with a fixed seed. All corners from
one match stay in one split.

Baselines (fit on TRAIN only, evaluated on validation and test):
  - majority_class: always predicts the most frequent training label;
    as a probability it predicts 1.0 for that class (log loss is then
    clipped, which shows why a constant label is a poor probabilistic model)
  - training_shot_rate: predicts P(shot) = training-set shot rate for every corner

Outputs:
  outputs/match_split.csv
  outputs/model_dataset.csv     corners + labels + split (ALL columns, incl. post-kick; for descriptives)
  outputs/model_features.csv    leakage-safe modelling table: IDs, pre-kick features, end-location
                                features (separate group), label, splits. Post-kick fields removed.
  outputs/leakage_check.md      what was removed, why, and automated checks
  outputs/baseline_metrics.csv
  outputs/baseline_report.md
Run:  python baseline.py
"""

import csv
import math
import random
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUT = BASE_DIR / "outputs"
SEED = 42
FRACTIONS = (0.70, 0.15, 0.15)
EPS = 1e-15


def read(name):
    return list(csv.DictReader(open(OUT / name, encoding="utf-8")))


def split_matches(seqs):
    by_comp = defaultdict(set)
    for s in seqs:
        by_comp[s["competition"]].add(s["match_id"])
    rng = random.Random(SEED)
    assign = {}
    for comp in sorted(by_comp):
        ids = sorted(by_comp[comp])
        rng.shuffle(ids)
        n_tr = round(len(ids) * FRACTIONS[0])
        n_va = round(len(ids) * FRACTIONS[1])
        for i, m in enumerate(ids):
            assign[(comp, m)] = "train" if i < n_tr else "validation" if i < n_tr + n_va else "test"
    return assign


def metrics(y, p):
    n = len(y)
    pc = [min(max(q, EPS), 1 - EPS) for q in p]
    pred = [int(q >= 0.5) for q in p]
    tp = sum(a == b == 1 for a, b in zip(y, pred))
    tn = sum(a == b == 0 for a, b in zip(y, pred))
    pos = sum(y)
    return {
        "n": n,
        "shot_rate": round(pos / n, 4),
        "accuracy": round((tp + tn) / n, 4),
        "balanced_accuracy": round(0.5 * (tp / pos if pos else 0) + 0.5 * (tn / (n - pos) if n - pos else 0), 4),
        "log_loss": round(-sum(a * math.log(q) + (1 - a) * math.log(1 - q) for a, q in zip(y, pc)) / n, 4),
        "brier": round(sum((q - a) ** 2 for a, q in zip(y, p)) / n, 4),
        "roc_auc": 0.5,  # constant predictors cannot rank corners
    }


# Leakage-safe modelling table -------------------------------------------------------------
ID_COLS = ["corner_id", "competition", "match_id", "attacking_team", "split", "split_competition"]
PRE_KICK = ["period", "minute", "home_away", "competition_stage", "score_diff", "score_state",
            "corner_side", "mirrored", "corner_y_m", "technique", "delivery_type_prekick", "pass_height",
            "body_part"]
END_LOCATION = ["pass_length", "pass_angle_m", "end_x", "end_y_m", "target_zone"]
LABEL = ["shot"]
# Fields that record what happened after the kick. Never model inputs.
POST_KICK = {"delivery_outcome": "pass.outcome", "delivery_completed": "pass.outcome",
             "led_to_shot_assist": "pass.shot_assist / goal_assist / assisted_shot_id",
             "first_contact": "events after the kick", "outcome": "sequence result",
             "terminal_reason": "sequence result", "goal": "sequence result",
             "sequence_action_count": "sequence length", "elapsed_seconds": "sequence length",
             "is_short": "may use end_location (length < 25 and landing outside the box)",
             "delivery_type": "built from is_short, so may use end_location",
             "end_y": "unmirrored end_location (use end_y_m in the end-location group)",
             "pass_angle": "unmirrored (use pass_angle_m)"}
BANNED_RAW = ["recipient", "outcome", "assist", "assisted_shot", "first_contact", "terminal", "goal",
              "elapsed", "action_count"]


def write_features(rows):
    out = []
    for r in rows:
        r2 = dict(r)
        # Pre-kick delivery type from the taker's technique only (no end_location).
        tech = r["technique"]
        r2["delivery_type_prekick"] = ("short" if tech.startswith("Short") else tech.lower().replace(" ", "_"))
        out.append({c: r2[c] for c in ID_COLS + PRE_KICK + END_LOCATION + LABEL})
    cols = list(out[0].keys())
    feats = PRE_KICK + END_LOCATION
    problems = [c for c in feats if c in POST_KICK or any(b in c for b in BANNED_RAW)]
    assert not problems, f"post-kick columns in feature table: {problems}"

    # Purity scan: any single feature value (n >= 20) with a 0% or 100% shot rate looks like a label leak.
    flags = []
    for c in feats:
        groups = defaultdict(list)
        for r in out:
            groups[r[c]].append(int(r["shot"]))
        if len(groups) > 50:
            continue  # continuous column
        for v, ys in groups.items():
            if len(ys) >= 20 and sum(ys) in (0, len(ys)):
                flags.append((c, v, len(ys), sum(ys) / len(ys)))
    # Same scan on the removed columns, to show they do leak.
    removed = []
    for c in ["led_to_shot_assist", "delivery_completed", "first_contact"]:
        groups = defaultdict(list)
        for r in rows:
            groups[r[c]].append(int(r["shot"]))
        removed.append((c, {v: (len(ys), sum(ys) / len(ys)) for v, ys in sorted(groups.items())}))
    same = sum(r["delivery_type"] == f["delivery_type_prekick"] for r, f in
               zip(rows, [{**x, "delivery_type_prekick": ("short" if x["technique"].startswith("Short")
                                                         else x["technique"].lower().replace(" ", "_"))}
                          for x in rows]))

    with open(OUT / "model_features.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(out)

    lines = ["# Leakage check", "",
             "`outputs/model_features.csv` is the only table Phase 2 models should read. It keeps IDs, splits, the "
             "label `shot`, and two feature groups. `outputs/model_dataset.csv` still has every column, for "
             "descriptive tables only.", "",
             "## Feature groups", "",
             f"- **Pre-kick** (known when the taker strikes the ball): {', '.join(f'`{c}`' for c in PRE_KICK)}.",
             f"- **End-location** (where the pass ended; for a cleared corner often where a defender met it): "
             f"{', '.join(f'`{c}`' for c in END_LOCATION)}. Fit every model with and without this group.", "",
             "`delivery_type_prekick` is built from the technique label only. The original `delivery_type` / "
             "`is_short` can also use pass length and landing zone, so they were removed. In this data the two "
             f"agree on {same}/{len(rows)} corners.", "",
             "## Removed (post-kick)", "", "| Column | Comes from |", "|---|---|"]
    lines += [f"| `{c}` | {why} |" for c, why in POST_KICK.items()]
    lines += ["", "`pass.recipient` was never extracted.", "",
              "## Automated checks", "",
              f"1. No feature column is a known post-kick field or contains a banned name "
              f"({', '.join(BANNED_RAW)}): **pass**.",
              f"2. Purity scan: no single feature value with n >= 20 has a 0% or 100% shot rate: "
              f"**{'pass' if not flags else 'FLAGGED ' + str(flags)}**.", "",
              "The same scan on removed columns shows why they had to go (value: n, shot rate):", ""]
    for c, g in removed:
        lines.append(f"- `{c}`: " + "; ".join(f"{v}: n={n}, {p:.1%}" for v, (n, p) in g.items()))
    (OUT / "leakage_check.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


def main():
    seqs = read("corner_sequences.csv")
    corners = {c["corner_id"]: c for c in read("corners.csv")}
    assign = split_matches(seqs)

    with open(OUT / "match_split.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["competition", "match_id", "split"])
        for (c, m), s in sorted(assign.items()):
            w.writerow([c, m, s])

    rows = []
    holdout = {"World Cup 2022": "test_holdout", "Euro 2020": "train_holdout"}
    for s in seqs:
        if s["eligible"] != "1":
            continue
        rows.append({**corners[s["corner_id"]],
                     **{k: s[k] for k in ["outcome", "terminal_reason", "shot", "goal",
                                          "sequence_action_count", "elapsed_seconds"]},
                     "first_contact": s["first_contact"],
                     "split": assign[(s["competition"], s["match_id"])],
                     # Second scheme: train on Euro 2020 (2021), test on World Cup 2022 (later, other competition)
                     "split_competition": holdout[s["competition"]]})
    with open(OUT / "model_dataset.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    write_features(rows)

    data = defaultdict(list)
    for r in rows:
        data[r["split"]].append(int(r["shot"]))
    train_rate = sum(data["train"]) / len(data["train"])
    majority = int(train_rate >= 0.5)

    results = []
    euro = [int(r["shot"]) for r in rows if r["split_competition"] == "train_holdout"]
    wc = [int(r["shot"]) for r in rows if r["split_competition"] == "test_holdout"]
    euro_rate = sum(euro) / len(euro)
    for split, y in [("holdout_train_euro2020", euro), ("holdout_test_worldcup2022", wc)]:
        for name, p in [("majority_class", [float(euro_rate >= 0.5)] * len(y)),
                        ("training_shot_rate", [euro_rate] * len(y))]:
            results.append({"split": split, "baseline": name, **metrics(y, p)})
    for split in ["train", "validation", "test"]:
        y = data[split]
        for name, p in [("majority_class", [float(majority)] * len(y)),
                        ("training_shot_rate", [train_rate] * len(y))]:
            results.append({"split": split, "baseline": name, **metrics(y, p)})

    with open(OUT / "baseline_metrics.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=results[0].keys())
        w.writeheader()
        w.writerows(results)

    n_matches = defaultdict(int)
    for v in assign.values():
        n_matches[v] += 1
    lines = ["# Baseline report", "",
             f"Target: `shot` (1 = attacking-team shot within the corner sequence). Seed {SEED}.", "",
             "## Split (by match, stratified by competition)", "",
             "| Split | Matches | Corners | Shot rate |", "|---|---:|---:|---:|"]
    for s in ["train", "validation", "test"]:
        lines.append(f"| {s} | {n_matches[s]} | {len(data[s])} | {sum(data[s]) / len(data[s]):.1%} |")
    lines += ["", "Direct corner shots (`eligible = 0`) are excluded.", "",
              "Second scheme (held-out competition, also later in time): train on Euro 2020 "
              f"({len(euro)} corners, shot rate {euro_rate:.1%}), test on World Cup 2022 ({len(wc)} corners, "
              f"shot rate {sum(wc) / len(wc):.1%})."]
    lines += ["", f"Training shot rate: **{train_rate:.4f}**. Majority class: "
              f"**{'shot' if majority else 'no shot'}**.", "",
              "## Metrics", "",
              "| Split | Baseline | Accuracy | Balanced acc. | Log loss | Brier | ROC AUC |",
              "|---|---|---:|---:|---:|---:|---:|"]
    for r in sorted(results, key=lambda r: ["holdout_train_euro2020", "holdout_test_worldcup2022", "train",
                                             "validation", "test"].index(r["split"])):
        lines.append(f"| {r['split']} | {r['baseline']} | {r['accuracy']:.3f} | {r['balanced_accuracy']:.3f} | "
                     f"{r['log_loss']:.3f} | {r['brier']:.3f} | {r['roc_auc']:.2f} |")
    lines += ["", "## Bar for Phase 2", "",
              "A Phase 2 model is useful only if, on the **test** split and on the **World Cup 2022 holdout**, it "
              "beats `training_shot_rate` on log loss and Brier score (and has ROC AUC above 0.5). Also report a "
              "calibration plot. Accuracy is not informative: always predicting no shot already scores 65-69%. The majority-class baseline sets the "
              "accuracy floor; its log loss is very large because it assigns probability 0 to every shot.",
              "", "The test split must not be used for model selection; use validation for that."]
    (OUT / "baseline_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
