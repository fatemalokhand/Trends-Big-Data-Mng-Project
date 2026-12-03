# Phase 1 final changes (professor's feedback, Nov 30)

## Code changed

- `extract_corners.py`
  - Sequence end follows the feedback: first possession change, stoppage or new set piece, end of period, or 15 s.
  - Shots no longer end the sequence, so rebounds and second-phase goals are kept (24 -> 30 goals).
  - The 10-action cap is removed from the primary rule and kept as a sensitivity column (`shot_15s_10actions`).
  - Possession is compared by number and by possession team. Injury stoppage and drop ball are stoppages.
  - The 10 / 20 / 60 s windows use the same boundaries and change only the cap (`shot_10s`, `shot_20s`, `shot_60s`).
  - `outcome` is now `goal`, `own_goal`, `shot_no_goal` or `no_shot`, with no overlap. How the sequence ended stays in `terminal_reason`.
  - New columns: `own_goal`, `shot_count`, `second_phase_shot`, `first_shot_event_id`, `total_xg`, `won_corner`, `foul_by`, `sequence_event_ids`.
  - `first_contact` is the winner of the first recorded aerial duel, `unknown` otherwise (manual-audit correction 7).
  - Short corner = no technique on a ground pass (192). `is_short_len20` keeps the audit's `<= 20 m` rule (143).
  - The validation report adds sensitivity, hard-case counts and the end-location caution.
- `audit_corners.py` (replaced). It no longer re-derives sequences with the same rules. Instead, it:
  - compares the output with the reviewer answers in `manual_audit_sample_completed.csv`, and
  - builds a 37-corner hard-case addendum for human review.

## Docs changed

- `METHODOLOGY.md`: End, Outcome, Sensitivity and Audit sections rewritten. Numbers refreshed.
- `EXIT_CRITERIA.md`: rewritten against the feedback.
- `README.md`: numbers and rules refreshed.

## Not changed

`baseline.py`, `three_sixty.py`, `extract_delivery_features.py`, `validate_delivery_features.py`, `descriptives.py`. They run on the new output. Their outputs in `outputs/` were regenerated. The match split itself did not change.

## Apply

1. Copy everything in this folder over the repo root (the `outputs/` folder too).
2. Delete the old circular-audit files: `outputs/audit_sample.csv` and `outputs/manual_audit.csv`.
3. Rerun to confirm:
       python extract_corners.py
       python audit_corners.py
       python extract_delivery_features.py
       python validate_delivery_features.py
       python baseline.py
       python three_sixty.py
4. Commit on a branch, for example `phase1-final`, and open a pull request.
