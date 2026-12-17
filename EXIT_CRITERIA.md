# Phase 1 exit criteria and status

Updated after applying the professor's feedback (Nov 30), the manual-audit corrections, the hard-case review and the fresh-sample audit.

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Dataset selected and downloaded (World Cup 2022, Euro 2020) | Met | `data/`, `available_competitions.csv`, `check_data.py` |
| 2 | 115 match files identified, 1,032 corners (1,030 corner passes and 2 direct corner shots), each linked to its raw event | Met | `outputs/validation_report.md` |
| 3 | Start rule: Pass with `pass.type = Corner`. Direct shots from corners kept as a separate category | Met | `corner_kind`, `eligible` in `outputs/corner_sequences.csv` |
| 4 | Exactly one delivery record per corner, with height, technique, angle, length, start and destination | Met | `outputs/corners.csv`, `outputs/delivery_feature_validation_report.txt` |
| 5 | End rule: first possession change, stoppage or new set piece, end of period, or 15 s. Shots do not end the sequence. No action cap. `play_pattern` not used | Met | `extract_corners.py`, METHODOLOGY.md; all integrity checks PASS |
| 6 | Outcome recorded: shot, goal (incl. own goals) and first contact (first on-ball action) | Met | `shot`, `goal`, `own_goal`, `first_contact` |
| 7 | One primary rule, with the others reported as a sensitivity check (10 / 20 / 60 s and the old 10-action cap) | Met | `outputs/validation_report.md` |
| 8 | Manual audit of about 100 sequences against raw events, with errors counted and fixed | Met | 75/100 original extractions wrong; after the fixes, 100/100 agree with the reviewer on terminal event, event count, shot, windows, goal and first contact (`outputs/audit_report.md`) |
| 9 | Hard cases from the feedback audited: short corners, second-phase shots after a clearance, corners that win another corner, fouls and penalties | Met | 37 extra corners checked against the raw events: 37/37 correct, 0 errors (`outputs/audit_addendum.csv`, `outputs/audit_sheet.md`) |
| 10 | Leakage check: post-kick fields excluded (`pass.outcome`, `pass.recipient`, `shot_assist`, `goal_assist`, `assisted_shot_id`) | Met | `outputs/validation_report.md`, `outputs/leakage_check.md`, `outputs/model_features.csv` |
| 11 | Missing technique encoded as short or unknown, not dropped | Met | 192 corners coded `Short (no technique)`; 0 unknown in 1.1.0 data |
| 12 | Corners mirrored so all are taken from the same side | Met | `mirrored`, `corner_y_m`, `end_y_m`, `pass_angle_m` |
| 13 | Context features: score state, minute, competition, home/away | Met | `outputs/corners.csv` |
| 14 | Dataset counts documented and outputs regenerate from commands | Met | README.md, METHODOLOGY.md |
| 15 | Fresh-sample audit: 50 random corners not used in any fix, with a second reviewer on 25 | Met | Reviewer 1 vs extractor: 50/50 on every check (95% CI 92.9% to 100%). Reviewer 2 vs extractor: 25/25 on last event, shot and goal, 24/25 on first contact. Inter-reviewer agreement 96% to 100%, kappa 0.93 to 1.00 (`outputs/audit_fresh_report.md`) |
| 16 | Premier League 2015/16 extracted with the same rules: 380 matches, 4,108 corners (4,107 eligible, 1 direct corner shot), all integrity checks PASS | Met | `outputs/premier_league_2015_2016/validation_report.md` |
| 17 | Blind audit on a second competition: 25 random Premier League corners (seed 2027), one reviewer (an AI assistant) blind to the extractor's labels | Met | 25/25 on last event, shot, goal, first contact and all checks (95% CI 86.7% to 100%), 0 disagreements ('outputs/premier_league_2015_2016/audit_pl_report.md') | 
| 18 | 	Limits of the audits stated: they show the extractor follows the written rule, not that the rule matches the pitch (no video watched). The time cap is covered by the 10 / 20 / 60 s sensitivity analysis | Met | METHODOLOGY.md, "What the audits can and cannot show" |

## Short-corner definition used in Phase 1

A corner is short when its pass has no technique label and is a ground pass (`is_short`, technique coded `Short (no technique)`). In StatsBomb data version 1.1.0, every corner without a technique label is a ground pass. This gives 192 of the 1,030 eligible corners, and it is the definition used for `delivery_type = short` and for all Phase 1 outputs.

A second, length-based rule is stored as a separate column for sensitivity only: `pass.length <= 20` m (`is_short_len20`, 143 corners). The two rules disagree on some corners. In the hard-case review, one corner (addendum row 13) is a ground pass, so it is short under the primary rule, but its pass is 28.9 m to the edge of the box, so it is not short under the 20 m rule.

## Final counts

- Eligible corners: 1,030. Shots: 336 (32.6%, 95% CI 29.8% to 35.5%). Goals: 30, of which 2 are own goals.
- The professor's quick check on 37 other matches found 37% at 15 s. Our rate is lower but in the same range, and it rises to 35.1% at 60 s.
