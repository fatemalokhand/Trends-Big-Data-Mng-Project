# Phase 1 change log

This file records what changed in Phase 1 after each round of feedback. The rules as they stand now are in [METHODOLOGY.md](METHODOLOGY.md), and the status is in [EXIT_CRITERIA.md](EXIT_CRITERIA.md).

## Round 2: audit feedback (December 2026)

### Code

- `extract_corners.py`
  - `first_contact` is now the team of the first on-ball action after the kick, by either team. It replaces the first-aerial-duel rule from round 1.
  - These records are skipped: Pressure, Foul Won, substitutions and other bookkeeping events, and a Ball Receipt* whose outcome is Incomplete (the incomplete-receipt rule came in commit `782b8d2`).
  - The value is `none` when a foul or offside comes before any on-ball action, or when the sequence is empty. The event type is stored in the new column `first_contact_type`.
  - Result on the 1,030 eligible corners: attack 597 (46.1% shot rate), defence 397 (15.4%), none 36 (0.0%).
- `audit_fresh.py` (new). It draws 50 random corners that were not used in any fix (seed 2026), writes blind sheets, and scores two reviewers against the extractor. `score` also reports reviewer 2 against the extractor and the inter-reviewer agreement. The first check is named `last_event_id`.

### Audit results

- Hard cases (`outputs/audit_addendum.csv`): all 37 reviewed, 0 errors. The nine `time_cutoff` cases were checked against the raw JSON timestamps.
- Fresh sample (`outputs/audit_fresh_report.md`): reviewer 1 agrees with the extractor on 50/50. Reviewer 2 labelled 25 of the 50 and agrees on 25/25 for last event, shot and goal, and 24/25 for first contact (corner `f1bb6155`).

### Rules documented

- A brief opponent touch does not end a sequence unless StatsBomb changes the possession number or the possession team (addendum rows 24 and 32).
- `time_cutoff` can be the terminal reason of a sequence that contains a goal, when the next event comes more than 15 s after the corner (addendum cases 11, 12, 22 and 33). The labels are correct, and the reason name is kept.
- Short corner = no technique label on a ground pass (`is_short`, 192 corners). The `pass.length <= 20` m rule (`is_short_len20`, 143 corners) is a sensitivity column only.

### Docs and repository

- `METHODOLOGY.md`, `EXIT_CRITERIA.md` and `README.md` updated to match the points above. Corrected figures: Euro 2020 / World Cup 2022 shot rates 35.8% / 30.1%, outswinging / inswinging 39.3% / 29.8%, 360 filter at 90% keeps 390 corners.
- Added `.gitignore`. Removed the committed `__pycache__` file, the duplicate README (`README.md (Phase 1 + Phase 2 handoff).md`) and the stale text that was appended to the end of `README.md`.

## Round 1: professor's feedback (Nov 30)

### Code

- `extract_corners.py`
  - Sequence end follows the feedback: first possession change, stoppage or new set piece, end of period, or 15 s.
  - Shots no longer end the sequence, so rebounds and second-phase goals are kept (24 -> 30 goals).
  - The 10-action cap is removed from the primary rule and kept as a sensitivity column (`shot_15s_10actions`).
  - Possession is compared by number and by possession team. Injury stoppage and drop ball are stoppages.
  - The 10 / 20 / 60 s windows use the same boundaries and change only the cap (`shot_10s`, `shot_20s`, `shot_60s`).
  - `outcome` is now `goal`, `own_goal`, `shot_no_goal` or `no_shot`, with no overlap. How the sequence ended stays in `terminal_reason`.
  - New columns: `own_goal`, `shot_count`, `second_phase_shot`, `first_shot_event_id`, `total_xg`, `won_corner`, `foul_by`, `sequence_event_ids`.
  - Short corner = no technique on a ground pass (192). `is_short_len20` keeps the audit's `<= 20 m` rule (143).
  - The validation report adds sensitivity, hard-case counts and the end-location caution.
- `audit_corners.py` (replaced). It no longer re-derives sequences with the same rules. Instead, it compares the output with the reviewer answers in `manual_audit_sample_completed.csv` and builds the 37-corner hard-case addendum for human review.

### Docs

- `METHODOLOGY.md`: End, Outcome, Sensitivity and Audit sections rewritten. Numbers refreshed.
- `EXIT_CRITERIA.md`: rewritten against the feedback.
- `README.md`: numbers and rules refreshed.

### Not changed in round 1

`baseline.py`, `three_sixty.py`, `extract_delivery_features.py`, `validate_delivery_features.py`, `descriptives.py`. They run on the new output, and their outputs in `outputs/` were regenerated. The match split itself did not change.

## Rerunning

From the repo root:

    python extract_corners.py
    python audit_corners.py
    python extract_delivery_features.py
    python validate_delivery_features.py
    python baseline.py
    python three_sixty.py
    python descriptives.py

`python audit_fresh.py make` redraws the sample and writes blank reviewer files, so running it again would overwrite the completed reviewer CSVs. Use `python audit_fresh.py score` only to regenerate `outputs/audit_fresh_report.md` from the completed reviewer files.
