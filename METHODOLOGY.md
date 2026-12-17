# Methodology (P6-a)

All rules are implemented in `extract_corners.py`. `audit_corners.py` checks the output against the team's manual audit (`manual_audit_sample_completed.csv`) ) and builds the hard-case sample. `audit_fresh.py` runs the independent blind audit. Numbers come from `outputs/validation_report.md`, `outputs/audit_report.md`,`outputs/audit_fresh_report.md`, `outputs/baseline_report.md`, `outputs/descriptive_tables.md` and `outputs/three_sixty_report.md`.

## Data

StatsBomb Open Data, data version 1.1.0:

- FIFA World Cup 2022: 64 matches.
- UEFA Euro 2020: 51 matches.

That gives 115 event files and 115 360 files. Coverage is whatever StatsBomb publishes. All coordinates use the 120 x 80 StatsBomb pitch, with the attacking team moving toward x = 120.

Tournament teams play 3 to 7 matches: across both tournaments the median is 20 corners per team, and 13 teams have at least 30 (`outputs/descriptive_tables.md`). Team-level comparisons from these data are therefore unreliable. They need a full league season.

A full league season, Premier League 2015/16 (380 matches, 4,108 corners), is extracted with the same rules by extract_premier_league_corners.py. Its outputs are kept in outputs/premier_league_2015_2016/ and are never mixed with the tournament files. Its audit is described in the Audit sectio

## Sequence extraction

### Start

A sequence starts at an event with `type.name = "Pass"` and `pass.type.name = "Corner"`.

A shot taken directly from a corner (`type.name = "Shot"`, `shot.type.name = "Corner"`) is kept as a separate category, `corner_kind = direct_shot`. These corners get `eligible = 0` and are excluded from the model and from the rates. There are 2 of them.

### Order

Events are read in raw `index` order, starting with the event right after the corner.

### End

Following the professor's feedback (Nov 30), the sequence ends at the **first** of: a possession change, a stoppage or new set piece, the end of the period, or the time cap. Each event after the corner is checked in this order:

1. **End of period.** A different `period` or a `Half End` event. Reason `period_end`. The event is not included.
2. **Time cap.** The event is more than **15 s** after the corner timestamp. Reason `time_cutoff`. The event is not included.
3. Otherwise the event is added to the sequence. Then, if it is one of the following, the sequence ends and the event stays in it:
   - **New set piece:** a pass of type Corner, Free Kick, Throw-in, Goal Kick or Kick Off. Reason `restart_<type>`, for example `restart_corner` when the corner wins another corner.
   - **Foul:** `Foul Committed`. Reason `foul`, with `foul_by` = `attack` or `defence`. A penalty is flagged in `penalty_awarded`.
   - **Offside:** an `Offside` event or a pass with outcome `Pass Offside`. Reason `offside`.
   - **Stoppage:** `Injury Stoppage` or `Referee Ball-Drop`. Reason `stoppage`.
   - **Possession change:** the StatsBomb `possession` number or `possession_team` differs from the corner's. Reason `possession_change`. A clearance that does not win control keeps the attacking possession, so a header away does not end the sequence on its own.

**restart_corner** means the corner won another corner. The sequence ends at the new corner pass, which stays in the sequence. The new corner starts its own sequence, and shots or goals after it belong to that second corner. The corner that won it has won_corner = 1.

**Shots do not end the sequence.** Rebounds, goalkeeper actions, clearances and second-phase shots after a first shot stay in it, so a goal scored from a rebound is counted.

**There is no action cap.** The old 10 on-ball-action cap cut 23 of the 100 audited sequences short, so it is reported only as a sensitivity check (`shot_15s_10actions`).

`play_pattern = "From Corner"` is **not** used as a boundary, because it stays on for the whole possession.

Every included event ID is stored in `sequence_event_ids`, with the terminal event ID, type and reason, so later audits can compare event streams and not only labels.

### Outcome

- **`shot`**: 1 if the attacking team records at least one shot within the sequence, otherwise 0. This is the prediction target. A goal counts as a shot.
- **`goal`**: 1 if a goal is scored within the sequence, including an own goal in the attacking team's favour (`own_goal = 1`).
- **`outcome`**: `goal`, `own_goal`, `shot_no_goal` or `no_shot`. These do not overlap. How the sequence ended is kept separately in `terminal_reason`.
- **`shot_count`**, **`first_shot_xg`**, **`total_xg`**, **`second_phase_shot`** (a clearance before the last shot).
- **`first_contact`**: the team of the first on-ball action after the kick, by either team. Pressure, Foul Won, other off-ball records (substitutions, camera events, stoppages) and any Ball Receipt* with an Incomplete outcome are skipped. The value is attack or defence, or none if a foul or offside comes before any on-ball action or the sequence is empty. The event type is stored in first_contact_type. It happens after the kick, so it is descriptive only and never a model input..

| Outcome | n | `shot` |
|---|---:|---:|
| no_shot | 694 | 0 |
| shot_no_goal (incl. 2 direct shots) | 308 | 1 |
| goal | 28 | 1 |
| own_goal | 2 | 0 |

There are **1,030 eligible corners**, with 336 shots (**32.6%**, 95% CI 29.8% to 35.5%) and 30 goals, 2 of them own goals.

| Terminal reason | n |
|---|---:|
| time_cutoff | 694 |
| possession_change | 167 |
| foul | 77 |
| restart_throw_in | 30 |
| period_end | 18 |
| offside | 15 |
| restart_goal_kick | 14 |
| stoppage | 9 |
| restart_corner | 6 |
| direct_corner_shot | 2 |

First contact (eligible corners):

| First on-ball action by | n | Shots | Shot rate | 95% CI |
|---|---:|---:|---:|---|
| attack | 597 | 275 | 46.1% | 42.1% - 50.1% |
| defence | 397 | 61 | 15.4% | 12.2% - 19.2% |
| unknown | 671 | 0 | 0.0% | 0.0% - 9.6% |

The most common first actions are Ball Receipt* (463), Clearance (303), Duel (133) and Goal Keeper (76). none is 3.5% of eligible corners, and extract_corners.py fails its check if it exceeds 5%.

Hard cases in the full data: 192 short corners, 86 second-phase shots after a clearance, 38 sequences with more than one shot, 6 corners that win another corner, 57 fouls by the attack, 20 by the defence, and 4 penalties. A penalty is a new set piece, so the sequence ends at the foul and the penalty kick is not counted as a shot from the corner.

### Sensitivity of the shot rate to the rule

Every alternative uses the same boundaries and changes only the cap (columns `shot_10s`, `shot_20s`, `shot_60s`, `shot_15s_10actions`):

| Rule | Shot rate | 95% CI |
|---|---:|---|
| 10 s | 30.5% | 27.8% - 33.4% |
| **15 s (primary)** | **32.6%** | 29.8% - 35.5% |
| 20 s | 33.1% | 30.3% - 36.0% |
| 60 s | 35.1% | 32.3% - 38.1% |
| Old rule: 15 s + 10 on-ball actions | 32.1% | 29.4% - 35.0% |

## Features

### Delivery features (`outputs/corners.csv`)

| Field | Definition |
|---|---|
| `corner_side` | `left` if taken from y < 40, else `right` |
| `technique` | `pass.technique`. Missing technique is coded explicitly, never dropped (see below) |
| `delivery_type` | `short`, `inswinging`, `outswinging`, `straight`, or `unknown` |
| `is_short` | technique coded `Short (no technique)` (primary rule, 192 corners) |
| `is_short_len20` | `pass.length <= 20` m, the alternative rule from the manual audit (143 corners). The threshold is to be confirmed with the professor |
| `pass_height`, `body_part`, `pass_length` | from the pass object |
| `corner_y_m`, `end_y_m`, `pass_angle_m` | **mirrored** so every corner is taken from the y = 0 side (`mirrored = 1` if flipped) |
| `end_x`, `end_y`, `target_zone` | from `pass.end_location`: near_post, central_six_yard, far_post, penalty_spot_area, near_box_wide, far_box_wide, edge_of_box, outside_box |

### Own goals

An own goal is a goal scored by a defending player into their own net during the corner sequence, so that it counts for the attacking team. StatsBomb logs it as `Own Goal Against` (the scorer's team) and `Own Goal For` (the team credited with the goal). We detect an own goal when an `Own Goal For` event for the attacking team falls inside the sequence.

Treatment in the outcome table:
- `own_goal = 1`, `goal = 1`, and the outcome label is `own_goal` (unless a shot in the same sequence is itself a goal, in which case the label is `goal`).
- `shot` is defined as "the attacking team has at least one `Shot` event in the sequence". An own goal does not create a `Shot` event, so `shot = 1` only if the attacking team also took a shot in the sequence. In the tournament data both own goals had one. In the Premier League data [N] of the 8 own goals had no `Shot` event and so have `shot = 0`.
- `goal = 1` therefore does not always imply `shot = 1`. The validation check is "every goal sequence has `shot = 1` or `own_goal = 1`".
- `shot_count`, `first_shot_xg` and `total_xg` come from `Shot` events only, as do the 10, 20 and 60 s shot labels.
- An own goal by the attacking team puts the ball in its own net and credits the opponent, so it is not a goal for the corner.


### Technique coding

In data version 1.1.0, every one of the 192 corners without a technique label is a ground pass, which means a short corner. These are coded `Short (no technique)` and give `delivery_type = short`. Older 1.0.x data (World Cup 2018, NWSL 2018, part of FA WSL 2018/19) never records technique; those corners would be coded `Unknown`. None occur in the current data. The raw value is kept in `technique_raw`.

### Context features

- `minute`, `period`
- `competition`, `competition_stage`
- `home_away`: 502 home, 528 away
- `score_diff` and `score_state` (`leading`, `level`, `trailing`) from the attacking team's view. These are counted from goals before the corner, including own goals and excluding shootouts.

### Leakage: fields never used as model inputs

These fields record what happened after the kick:

- `pass.outcome` (`delivery_outcome`, `delivery_completed`)
- `pass.recipient`
- `shot_assist`, `goal_assist`, `assisted_shot_id` (`led_to_shot_assist`)
- `first_contact`and `first_contact_type`
- everything in `corner_sequences.csv`

How strongly they leak:

- 18.5% of corner passes carry a shot or goal-assist flag, and every one of them has `shot = 1`. The flag is the label.
- Completed deliveries lead to a shot 55.1% of the time versus 13.4% for incomplete ones. `pass.outcome` would dominate the model while saying nothing useful before the kick.

### End-location features

`pass_length`, `pass_angle`, `end_x`, `end_y` and `target_zone` all come from `end_location`, where the pass ended. For a cleared or intercepted corner, that is usually where the defender reached the ball.

The model is therefore run in two versions:

- **Without end-location features:** "Given what the taker chose before the kick (side, technique, height, context), how likely is a shot?"
- **With end-location features:** "Given where the ball arrived, how likely is a shot?" This version describes target zones. It is not a pre-kick prediction.

## Audit

### What the audits can and cannot show

The audits show that the extractor implements the rule as written, and that the rule is applied consistently to the raw event stream. They cannot show that the rule matches what happened on the pitch, because nobody watched match video. For the time cap, which is a modelling choice, see the 10 / 20 / 60 s sensitivity analysis above.

### Manual audit of 100 sequences

The team audited 100 corners by hand against the raw StatsBomb JSON (`manual_audit_sample_completed.csv`, summary in `manual_audit_summary.md`). The sample covers 70 matches and was stratified toward difficult cases: old cutoff (25), shot outcome (15), clearance then shot (15), ground pass (15), foul or restart (10), missing technique (10) and outcome-stratified fill (10). Each extraction was marked correct only if the event-ID set matched exactly, not just the label.

**75 of 100 original extractions were wrong:**

| Error | Cases |
|---|---:|
| Stopped too early after the first shot | 31 |
| Stopped too early at the 10-event cutoff | 23 |
| Missed a shot | 10 |
| Continued past the 15 s cap | 10 |
| Missed a goal | 1 |
| Correct | 25 |

### Corrections applied

1. Removed the 10-action cap from the primary rule. It is kept only as a sensitivity check.
2. Shots no longer end the sequence. Play continues to the next real boundary or 15 s.
3. Possession is compared by number and by possession team.
4. Restarts, fouls, offside, stoppages and period end are explicit boundaries, and the time cap is checked before them.
5. The 10 / 20 / 60 s windows use the same boundaries and change only the cap.
6. Direct corner shots (`shot.type = Corner`) are a separate category (2 corners, `eligible = 0`).
7. First contact is taken only from the first recorded aerial duel, otherwise `unknown`.
8. Every sequence event ID and the terminal event are stored.

### Result after the corrections

`audit_corners.py` compares the corrected output with the reviewer's answers for the same 100 corners. Because the reviewer's answers are the reference, this is not the extractor checking itself.

| Check | Agreement |
|---|---:|
| Terminal event | 100/100 |
| Number of events in the sequence | 100/100 |
| Shot within 15 s | 100/100 |
| Shot within 10 / 20 / 60 s | 100/100 |
| Goal | 100/100 |
| First aerial-contest winner | 100/100 |

The 95% Wilson interval for 100/100 is 96% to 100%.

### Hard cases not in the manual sample

The professor asked for the audit to deliberately include short corners, second-phase shots after a clearance, corners that win another corner, and fouls or penalties. The manual sample has no corner that wins another corner and no penalty, so audit_corners.py draws 37 more corners (seed 42) into outputs/audit_addendum.csv and outputs/audit_sheet.md:

| Hard case                           | Corners |
| ----------------------------------- | ------- |
| Wins another corner (all)           | 6       |
| Penalty awarded (all)               | 4       |
| Own goal (all)                      | 2       |
| Short corner                        | 5       |
| Second-phase shot after a clearance | 5       |
| Foul by the defence                 | 5       |
| Foul by the attack                  | 5       |
| More than one shot                  | 5       |

How each corner was checked. For each row, a reviewer ran python show_corner.py <row>. It reads the raw match JSON and prints every event from the corner to 25 s after it, with time, type, team, possession ID and detail (shot outcome, foul, penalty, aerial duel). Events the extractor included are marked yes, excluded events are blank, so the reviewer sees where the sequence stopped and what came next. The reviewer then checked:

The last included event is the first valid boundary (possession change, foul, offside, stoppage, new set piece, period end), or the sequence runs to 15 s if none occurs.

No event before that boundary is missing, and nothing after it is included.

shot, goal, shot_count, foul_by and penalty_awarded match the included events.

The case-specific rule holds: a won corner ends at the new corner, a penalty ends at the foul with the penalty kick not counted, an own goal sets goal = 1, and a short corner is a ground pass with no technique label.

The reviewer recorded reviewer_ok, reviewer and a one-line reason in audit_addendum_reviewed.csv. This copy is kept in the repo root because rerunning audit_corners.py overwrites outputs/audit_addendum.csv.

Result: 0 of 37 were wrong, so no further fixes were needed (95% Wilson interval for 37/37: 91% to 100%). Together with the 100-corner audit, 137 sequences have been checked by hand against the raw event stream.

Notes from the review:

Possession follows StatsBomb's possession ID. In two cases (rows 24 and 32) the defence cleared, recovered and carried the ball for 2 to 3 s without StatsBomb starting a new possession, so the sequence correctly continued.

After a goal or own goal, the kick-off comes more than 15 s later, so the terminal reason is time_cutoff. The goal label is still correct.

Goals and shots after a second corner belong to that second corner and are correctly excluded from the first (rows 5 and 6).

A penalty ends the sequence at the foul. If a shot came before the foul (rows 8 and 10), shot = 1.

One audited short corner (row 13) is short under the technique rule but not under the 20 m rule (28.9 m). Both flags are kept; the technique rule is primary.

Independent blind audit of 50 fresh corners
audit_fresh.py draws 50 eligible corners that were not used in the manual audit, the addendum or any fix (seed 2026). Reviewers see only the raw events and the written rule. No extractor labels are shown. Reviewer 1 labelled all 50 corners, and reviewer 2 independently labelled 25 of them. Each reviewer records the last event in the sequence, shot within 15 s, goal and first contact. A corner counts as correct only if all four match. The results are in outputs/audit_fresh_report.md.

Check	| Reviewer 1 vs extractor (n = 50)	| Reviewer 2 vs extractor (n = 25)
|---|---:|---|

Last event | 50/50 |	25/25 (95% CI 86.7% - 100%)
Shot | 50/50 | 25/25
Goal	| 50/50	| 25/25
First contact	| 50/50 (95% CI 92.9% - 100%) |	24/25 (95% CI 80.5% - 99.3%)

Inter-reviewer agreement on the 25 shared corners: last event, shot and goal 100% (kappa 1.00), first contact 96.0% (kappa 0.93). The one disagreement, World Cup 2022 corner 3857267_f1bb6155, is on first contact, and reviewer 1 agrees with the extractor on it. No extractor change was needed.

## Premier League 2015/16 blind audit

To check the extractor on a second competition, we audited 25 corners drawn at random (seed 2027) from the 4,107 eligible Premier League 2015/16 corners. The extractor produced 4,108 corners in total.

One reviewer, an AI assistant, labelled each sampled corner from a sheet of raw event rows. The sheet did not show the extractor's output, and the reviewer did not see it before labelling. The reviewer applied the written sequence rules and recorded `last_event_id`, whether a shot occurred within 15 s, whether a goal occurred, and who made first contact.

| Check | Agree | Accuracy | 95% CI (Wilson) |
|---|---:|---:|---|
| last_event_id | 25/25 | 100.0% | 86.7% - 100.0% |
| shot | 25/25 | 100.0% | 86.7% - 100.0% |
| goal | 25/25 | 100.0% | 86.7% - 100.0% |
| first_contact | 25/25 | 100.0% | 86.7% - 100.0% |
| all | 25/25 | 100.0% | 86.7% - 100.0% |

The reviewer and the extractor disagreed on none of the 25 corners. With a sample this small, the interval is wide: a perfect score is consistent with a true accuracy as low as about 87%. The audit shows no evidence of systematic error, but it cannot rule out rare failures. Sheet, labels and report are in `outputs/premier_league_2015_2016/` (`audit_pl_sheet.md`, `audit_pl_reviewer1.csv`, `audit_pl_report.md`, `audit_pl_results.csv`).

## Split and baselines

There are two split schemes.

**1. Random by match.** Matches are shuffled within each competition (seed 42) and split 70 / 15 / 15:

| Split | Matches | Corners |
|---|---:|---:|
| train | 81 | 747 |
| validation | 18 | 138 |
| test | 16 | 145 |

All corners from one match stay in one split.

**2. Held-out competition, also later in time.** Train on Euro 2020 (461 corners, shot rate 35.4%) and test on World Cup 2022 (569 corners, shot rate 29.5%). This is the `split_competition` column.

The baselines are fit on training data only:

- `majority_class`: always "no shot"
- `training_shot_rate`: a constant probability

Accuracy is not informative here, because the majority class already scores 65 to 70%. The model is judged on log loss and Brier score against the constant base rate, plus ROC-AUC and a calibration plot.

| Test set | Log loss to beat | Brier to beat |
|---|---:|---:|
| Random-split test | 0.650 | 0.229 |
| World Cup 2022 holdout | 0.619 | 0.213 |

## Interpretation

Every rate is reported with n and a 95% Wilson interval (`outputs/descriptive_tables.md`). Rates by delivery type, zone or team are **associations**. Delivery choice is confounded with team quality and with the setup in the box, so the findings are worded as "associated with", not "causes".

## 360 visible-area filter

Freeze frames are joined to corners by event UUID: 560 corners (54.3%) have one. A frame is used only if its `visible_area` polygon covers at least **80%** of the attacking penalty area (x >= 102, 18 <= y <= 62). That keeps 536 corners.

Player counts include visible players only. Unseen players are unknown, not absent. At a 90% threshold, 390 corners would remain.


C213 on the World Cup 2022 holdout.
