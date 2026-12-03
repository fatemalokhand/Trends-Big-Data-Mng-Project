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
| 9 | Hard cases from the feedback audited: short corners, second-phase shots after a clearance, corners that win another corner, fouls and penalties | **Pending human review** | 37 extra corners in `outputs/audit_addendum.csv` and `outputs/audit_sheet.md` |
| 10 | Leakage check: post-kick fields excluded (`pass.outcome`, `pass.recipient`, `shot_assist`, `goal_assist`, `assisted_shot_id`) | Met | `outputs/validation_report.md`, `outputs/leakage_check.md`, `outputs/model_features.csv` |
| 11 | Missing technique encoded as short or unknown, not dropped | Met | 192 corners coded `Short (no technique)`; 0 unknown in 1.1.0 data |
| 12 | Corners mirrored so all are taken from the same side | Met | `mirrored`, `corner_y_m`, `end_y_m`, `pass_angle_m` |
| 13 | Context features: score state, minute, competition, home/away | Met | `outputs/corners.csv` |
| 14 | Dataset counts documented and outputs regenerate from commands | Met | README.md, METHODOLOGY.md |

## Remaining team action

- Two teammates split the 37 corners in `outputs/audit_sheet.md`, check each against the raw JSON, and fill `reviewer_ok`, `reviewer` and `notes` in `outputs/audit_addendum.csv`. Add the error count to METHODOLOGY.md. Phase 1 is closed when this is done.
- Confirm the short-corner definition with the professor. The primary rule is technique-based (192 corners). The alternative is `pass.length <= 20` m (143 corners, `is_short_len20`).

## Final counts

- Eligible corners: 1,030. Shots: 336 (32.6%, 95% CI 29.8% to 35.5%). Goals: 30, of which 2 are own goals.
- The professor's quick check on 37 other matches found 37% at 15 s. Our rate is lower but in the same range, and it rises to 35.1% at 60 s.
