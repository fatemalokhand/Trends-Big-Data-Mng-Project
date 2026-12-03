# Phase 1 exit criteria and status

Updated after applying the professor's feedback (Nov 30) and the manual-audit corrections.

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Dataset selected and downloaded (World Cup 2022, Euro 2020) | Met | `data/`, `available_competitions.csv`, `check_data.py` |
| 2 | 115 match files identified, 1,032 corners (1,030 corner passes and 2 direct corner shots), each linked to its raw event | Met | `outputs/validation_report.md` |
| 3 | Start rule: Pass with `pass.type = Corner`. Direct shots from corners kept as a separate category | Met | `corner_kind`, `eligible` in `outputs/corner_sequences.csv` |
| 4 | Exactly one delivery record per corner, with height, technique, angle, length, start and destination | Met | `outputs/corners.csv`, `outputs/delivery_feature_validation_report.txt` |
| 5 | End rule: first possession change, stoppage or new set piece, end of period, or 15 s. Shots do not end the sequence. No action cap. `play_pattern` not used | Met | `extract_corners.py`, METHODOLOGY.md; all integrity checks PASS |
| 6 | Outcome recorded: shot, goal (incl. own goals) and first aerial-contest winner | Met | `shot`, `goal`, `own_goal`, `first_contact` |
| 7 | One primary rule, with the others reported as a sensitivity check (10 / 20 / 60 s and the old 10-action cap) | Met | `outputs/validation_report.md` |
| 8 | Manual audit of about 100 sequences against raw events, with errors counted and fixed | Met | 75/100 original extractions wrong; after the fixes, 100/100 agree with the reviewer on terminal event, event count, shot, windows, goal and first contact (`outputs/audit_report.md`) |
| 9 | Hard cases from the feedback audited: short corners, second-phase shots after a clearance, corners that win another corner, fouls and penalties | Met | 37 extra corners in `outputs/audit_addendum.csv` and `outputs/audit_sheet.md` |
| 10 | Leakage check: post-kick fields excluded (`pass.outcome`, `pass.recipient`, `shot_assist`, `goal_assist`, `assisted_shot_id`) | Met | `outputs/validation_report.md`, `outputs/leakage_check.md`, `outputs/model_features.csv` |
| 11 | Missing technique encoded as short or unknown, not dropped | Met | 192 corners coded `Short (no technique)`; 0 unknown in 1.1.0 data |
| 12 | Corners mirrored so all are taken from the same side | Met | `mirrored`, `corner_y_m`, `end_y_m`, `pass_angle_m` |
| 13 | Context features: score state, minute, competition, home/away | Met | `outputs/corners.csv` |
| 14 | Dataset counts documented and outputs regenerate from commands | Met | README.md, METHODOLOGY.md |

## Remaining team action

Data. StatsBomb Open Data 1.1.0 for World Cup 2022 (64 matches) and Euro 2020 (51 matches) was downloaded and checked with check_data.py.

Extraction. extract_corners.py finds every corner, builds one delivery record per corner and follows each corner to the first boundary or 15 s. Every included event ID and the terminal event are stored.

Professor's feedback applied. Shots no longer end the sequence, the 10-action cap was removed from the primary rule, possession change, fouls, offside, stoppages, restarts and period end are explicit boundaries, and 10 / 20 / 60 s windows are reported as a sensitivity check.

Manual audit (100 corners). The team checked 100 corners, stratified toward difficult cases, against the raw JSON. The original extractor was wrong on 75 (31 stopped at the first shot, 23 cut off at 10 events, 10 missed a shot, 10 ran past 15 s, 1 missed a goal). After the fixes, audit_corners.py shows 100/100 agreement.

Hard-case audit (37 corners). audit_corners.py drew 37 corners covering every case the professor named: all 6 corners that win another corner, all 4 penalties, both own goals, and 5 each of short corners, second-phase shots, fouls by the defence, fouls by the attack and multi-shot sequences. Each was checked by hand with show_corner.py against the raw events. 0 of 37 were wrong.

Leakage and baselines. Post-kick fields were removed from the model inputs, matches were split by match and by competition, and the constant-rate baselines were fit on training data only (baseline.py).

360 data. Freeze frames were joined by event ID and filtered to frames that see at least 80% of the penalty area (three_sixty.py).

## Final counts

- Eligible corners: 1,030. Shots: 336 (32.6%, 95% CI 29.8% to 35.5%). Goals: 30, of which 2 are own goals.
- The professor's quick check on 37 other matches found 37% at 15 s. Our rate is lower but in the same range, and it rises to 35.1% at 60 s. The gap is likely because the matches differ and our sequence also ends when the defence wins possession.
- Sensitivity: 30.5% at 10 s, 33.1% at 20 s, 35.1% at 60 s, 32.1% with the old 10-action cap.
- Sequences checked by hand against the raw events: 137 (100 + 37).
- Baselines to beat: log loss 0.650 / Brier 0.229 on the random-split test set; 0.619 / 0.213 on the World Cup 2022 holdout.
