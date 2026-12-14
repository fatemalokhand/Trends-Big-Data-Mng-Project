# Methodology (P6-a)

All rules are implemented in `extract_corners.py`. `audit_corners.py` checks the output against the team's manual audit (`manual_audit_sample_completed.csv`). Numbers come from `outputs/validation_report.md`, `outputs/audit_report.md`, `outputs/audit_addendum.csv`, `outputs/audit_fresh_report.md`, `outputs/baseline_report.md`, `outputs/descriptive_tables.md` and `outputs/three_sixty_report.md`.

## Data

StatsBomb Open Data, data version 1.1.0:

- FIFA World Cup 2022: 64 matches.
- UEFA Euro 2020: 51 matches.

That gives 115 event files and 115 360 files. Coverage is whatever StatsBomb publishes. All coordinates use the 120 x 80 StatsBomb pitch, with the attacking team moving toward x = 120.

Tournament teams play 3 to 7 matches: across both tournaments the median is 20 corners per team, and 13 teams have at least 30 (`outputs/descriptive_tables.md`). Team-level comparisons from these data are therefore unreliable. They need a full league season.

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

**Possession follows StatsBomb's possession number, not who touches the ball.** A brief touch by an opponent (a block, a deflection or a short challenge) does not end the sequence unless StatsBomb starts a new possession number or changes the possession team. The hard-case review found this in two corners (addendum rows 24 and 32), and in both the extractor and the reviewer agreed.

**Shots do not end the sequence.** Rebounds, goalkeeper actions, clearances and second-phase shots after a first shot stay in it, so a goal scored from a rebound is counted.

**There is no action cap.** The old 10 on-ball-action cap cut 23 of the 100 audited sequences short, so it is reported only as a sensitivity check (`shot_15s_10actions`).

`play_pattern = "From Corner"` is **not** used as a boundary, because it stays on for the whole possession.

Every included event ID is stored in `sequence_event_ids`, with the terminal event ID, type and reason, so later audits can compare event streams and not only labels.

**`time_cutoff` can follow a goal.** In four audited corners (addendum cases 11, 12, 22 and 33) a goal was scored and the next event was more than 15 s after the corner, so the terminal reason is `time_cutoff`. The shot and goal labels are correct, because the goal is inside the sequence. The reason name only says which rule stopped the event stream. It is not renamed, because the same rule applies to every corner and a rename would change the outputs and the audit files.

### Outcome

- **`shot`**: 1 if the attacking team records at least one shot within the sequence, otherwise 0. This is the prediction target. A goal counts as a shot.
- **`goal`**: 1 if a goal is scored within the sequence, including an own goal in the attacking team's favour (`own_goal = 1`).
- **`outcome`**: `goal`, `own_goal`, `shot_no_goal` or `no_shot`. These do not overlap. How the sequence ended is kept separately in `terminal_reason`.
- **`shot_count`**, **`first_shot_xg`**, **`total_xg`**, **`second_phase_shot`** (a clearance before the last shot).
- **`first_contact`**: the team of the first on-ball action after the kick, by either team (`attack` or `defence`), with the event type in `first_contact_type`. These records are skipped because they are not a touch of the ball: Pressure, Foul Won, substitutions and other bookkeeping events, and a Ball Receipt* with outcome Incomplete. If a foul or offside comes before any on-ball action, or the sequence is empty, the value is `none`. For a duel, the team is the one logged on the duel event. StatsBomb does not record the literal first touch, so this is the closest available label. The incomplete-receipt exclusion is a project choice (commit `782b8d2`). This happens after the kick, so it is descriptive only and never a model input.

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

| Side | n | Shot rate | 95% CI |
|---|---:|---:|---|
| attack | 597 | 46.1% | 42.1% - 50.1% |
| defence | 397 | 15.4% | 12.2% - 19.2% |
| none | 36 | 0.0% | 0.0% - 9.6% |

The first action is a Ball Receipt* in 463 corners, a Clearance in 303, a Duel in 133 and a Goalkeeper action in 76. A Foul Committed comes first in 22 corners, there is no event at all in 14, and the rest are Ball Recovery (10), Block (6), Interception (2) and Pass (1).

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
| `is_short` | technique coded `Short (no technique)`: no technique label and a ground pass. This is the short-corner definition used in Phase 1 (192 corners) |
| `is_short_len20` | `pass.length <= 20` m, the alternative rule from the manual audit (143 corners). It is stored for sensitivity only and is not the Phase 1 definition. The two rules disagree on some corners: addendum row 13 is a ground pass (short by technique) whose pass is 28.9 m to the edge of the box, so it is not short under the 20 m rule |
| `pass_height`, `body_part`, `pass_length` | from the pass object |
| `corner_y_m`, `end_y_m`, `pass_angle_m` | **mirrored** so every corner is taken from the y = 0 side (`mirrored = 1` if flipped) |
| `end_x`, `end_y`, `target_zone` | from `pass.end_location`: near_post, central_six_yard, far_post, penalty_spot_area, near_box_wide, far_box_wide, edge_of_box, outside_box |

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
- `first_contact`
- everything in `corner_sequences.csv`

How strongly they leak:

- 18.5% of corner passes carry a shot or goal-assist flag, and every one of them has `shot = 1`. The flag is the label.
- Completed deliveries lead to a shot 55.3% of the time versus 14.1% for incomplete ones. `pass.outcome` would dominate the model while saying nothing useful before the kick.

### End-location features

`pass_length`, `pass_angle`, `end_x`, `end_y` and `target_zone` all come from `end_location`, where the pass ended. For a cleared or intercepted corner, that is usually where the defender reached the ball.

The model is therefore run in two versions:

- **Without end-location features:** "Given what the taker chose before the kick (side, technique, height, context), how likely is a shot?"
- **With end-location features:** "Given where the ball arrived, how likely is a shot?" This version describes target zones. It is not a pre-kick prediction.

## Audit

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
7. First contact is the first on-ball action by either team (December 2026 feedback). It replaces the earlier rule that used only the first recorded aerial duel.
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
| First contact | 100/100 |

The 95% Wilson interval for 100/100 is 96% to 100%.

### Hard cases not in the manual sample

The manual sample has no corner that wins another corner and no penalty. `audit_corners.py` therefore writes `outputs/audit_addendum.csv` and `outputs/audit_sheet.md` with 37 more corners: all 6 that win another corner, all 4 penalties, both own goals, and 5 each of short corners, second-phase shots after a clearance, fouls by the defence, fouls by the attack and multi-shot sequences.

**Result: 0 errors in 37.** All 37 rows are marked `reviewer_ok = yes`, with notes. The reviewer also checked the raw JSON timestamps for all nine cases that end on `time_cutoff`, and each one was confirmed. The review found no extractor error, but it raised three points that are now documented: a brief opponent touch does not end a sequence (see End), `time_cutoff` can follow a goal (see End), and the two short-corner rules disagree on some corners (see Features). The 95% Wilson interval for 0 errors in 37 is 0% to 9.4%.

### Fresh-sample audit

Because the extractor was fixed using the first 100 corners, a second check used 50 random corners that were not used in any fix (sampling seed 2026). A second reviewer labelled 25 of them. The results are in `outputs/audit_fresh_report.md`, together with a description of how the labels were produced and the limits of this check:

- Reviewer 1 against the extractor: 50/50 on every check (95% CI 92.9% to 100%).
- Reviewer 2 against the extractor: 25/25 on last event, shot and goal, and 24/25 on first contact.
- Inter-reviewer agreement: 96% to 100%, kappa 0.93 to 1.00.
- The one disagreement is corner `f1bb6155`. Reviewer 2 labelled first contact `attack`, but the first on-ball event is an Ecuador Clearance, so the extractor's value `defence` is correct under the rule.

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
