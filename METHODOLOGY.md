# Methodology (P6-a)

All rules are implemented in `extract_corners.py` and re-implemented independently in `audit_corners.py`. Numbers come from `outputs/validation_report.md`, `outputs/audit_report.md`, `outputs/baseline_report.md`, `outputs/descriptive_tables.md` and `outputs/three_sixty_report.md`.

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

The sequence ends at the **first** of the following conditions, checked event by event in this order:

1. **End of period.** A different `period` or a `Half End` event (`no_shot`, reason `period_end`).
2. **Stoppage or new set piece.** A pass of type Goal Kick, Throw-in, Free Kick, Corner or Kick Off, or a `Referee Ball-Drop` (`restart`). This is checked before the time cap, so a clearance out of play followed by a throw-in 20 s later counts as a restart, not a cutoff. The restart itself is not part of the sequence.
3. **Time cap.** The event is more than **15 s** after the corner timestamp (`no_shot`, reason `time_cutoff`). That event is excluded.
4. **Terminal events.** These are included in the sequence:
   - A `Shot` by the attacking team: `goal` if `shot.outcome = Goal`, otherwise `shot_no_goal`.
   - A `Shot` by the defending team: `possession_loss`.
   - An own goal in the attacking team's favour: `own_goal`.
   - `Foul Committed`: `foul_by_attack` or `foul_by_defence`. A penalty is recorded in `penalty_awarded` (2 cases).
   - `Offside`, or a pass with outcome `Pass Offside`: `offside`.
5. **Possession change.** The StatsBomb `possession` number differs from the corner's (`possession_loss`). A defensive clearance that does not win control keeps the attacking possession number, so a header away does not end the sequence on its own.
6. **Action cap.** The sequence reaches **10 on-ball actions** (`no_shot`, reason `action_cutoff`). The corner itself is not counted. Bookkeeping events do not count: `Ball Receipt*`, `Pressure`, `Substitution`, `Tactical Shift`, `Injury Stoppage`, `Player On/Off`, `Bad Behaviour`, `Starting XI`, `Half Start`.

`play_pattern = "From Corner"` is **not** used as a boundary, because it stays on for the whole possession.

### Outcome

- **`shot`**: 1 if the attacking team records a shot within the sequence, otherwise 0. This is the prediction target. A goal counts as a shot.
- **`goal`**: 1 for a goal, including own goals in the attacking team's favour.
- **`first_contact`**: which side first touches the delivery.
  - The first event after the corner that is not a `Pressure`, `Duel`, `Foul Won` or failed `Ball Receipt*` (receipt outcome `Incomplete`) decides it: `attack` or `defence`.
  - `foul` if a foul comes first. `none` if the ball goes straight to a restart.

| Outcome | n | `shot` |
|---|---:|---:|
| shot_no_goal (incl. 2 direct shots) | 309 | 1 |
| goal | 24 | 1 |
| no_shot (time, action or period cap) | 290 | 0 |
| restart | 212 | 0 |
| possession_loss | 119 | 0 |
| foul_by_attack | 51 | 0 |
| foul_by_defence | 17 | 0 |
| offside | 10 | 0 |

There are **1,030 eligible corners** and 331 shots (**32.1%**, 95% CI 29.4% to 35.0%).

First contact (eligible corners):

| First contact | n | Shot rate |
|---|---:|---:|
| attack | 464 | 55.0% |
| defence | 529 | 14.4% |
| foul | 22 | 0% |
| none | 15 | 0% |

### Sensitivity of the shot rate to the rule

The primary rule is the one above. As a sensitivity check, the alternatives follow the StatsBomb possession and stop only at a time cap (columns `shot_poss_{10,15,20,60}s` in `corner_sequences.csv`):

| Rule | Shot rate | 95% CI |
|---|---:|---|
| **Primary (15 s / 10 actions / first terminal event)** | **32.1%** | 29.4% - 35.0% |
| Same possession, 10 s | 30.5% | 27.8% - 33.4% |
| Same possession, 15 s | 32.6% | 29.8% - 35.5% |
| Same possession, 20 s | 33.2% | 30.4% - 36.1% |
| Same possession, 60 s | 35.3% | 32.5% - 38.3% |

## Features

### Delivery features (`outputs/corners.csv`)

| Field | Definition |
|---|---|
| `corner_side` | `left` if taken from y < 40, else `right` |
| `technique` | `pass.technique`. Missing technique is coded explicitly, never dropped (see below) |
| `delivery_type` | `short`, `inswinging`, `outswinging`, `straight`, or `unknown` |
| `is_short` | technique coded short, or length < 25 with an end location outside the penalty area |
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
- Completed deliveries lead to a shot 55.1% of the time versus 13.4% for incomplete ones. `pass.outcome` would dominate the model while saying nothing useful before the kick.

### End-location features

`pass_length`, `pass_angle`, `end_x`, `end_y` and `target_zone` all come from `end_location`, where the pass ended. For a cleared or intercepted corner, that is usually where the defender reached the ball.

The model is therefore run in two versions:

- **Without end-location features:** "Given what the taker chose before the kick (side, technique, height, context), how likely is a shot?"
- **With end-location features:** "Given where the ball arrived, how likely is a shot?" This version describes target zones. It is not a pre-kick prediction.

## Audit

### Sampling

`audit_corners.py` samples 100 corners with seed 42. Hard cases are picked on purpose first:

| Case | n |
|---|---:|
| direct corner shot | 2 (all) |
| short corner | 15 |
| second-phase shot after a clearance, block, interception or keeper action | 15 |
| corner that wins another corner | 12 |
| penalty awarded | 2 (all) |
| foul | 10 |
| random fill | 44 |

### Checks

**Automated cross-check.** A second, independently written implementation re-derives each sequence from the raw JSON. It checks:

- corner found
- event membership and contiguous order
- terminal event
- outcome and `shot` label
- time and action caps

The result is 100/100 on every check (`outputs/audit_report.md`).

**Manual review.** `outputs/audit_sheet.md` lists every sampled sequence with the next three excluded raw events. Reviewers mark the following fields in `outputs/manual_audit.csv`, which reruns never overwrite:

- `events_ok`, `terminal_ok`, `outcome_ok`, `first_contact_ok`
- `error_type` and `fix_applied` for any error

`audit_report.md` then reports the counts and 95% intervals.

### Errors found and fixed during development

| # | Error | Effect | Fix |
|---|---|---|---|
| 1 | The 10-event cap counted bookkeeping events (`Ball Receipt*`, `Pressure`) | 344 corners (33%) labelled "no clear terminal outcome" | Count only on-ball actions. A cap means a defined `no_shot` |
| 2 | Restarts taken more than 15 s after the ball went out were labelled time cutoffs | Restart outcome under-counted (36 instead of 212) | Check restarts before the time cap |
| 3 | Shots by the defending team ended the sequence as a corner shot | False positives | Only attacking-team shots count. An opponent shot ends the sequence as `possession_loss` |
| 4 | Fouls were not split by team | The attack's fouls and the defence's fouls were merged | `foul_by_attack` / `foul_by_defence`, plus `penalty_awarded` |
| 5 | Possession change was read from `possession_team` | Fragile when a team name repeats across possessions | Use the StatsBomb `possession` number |
| 6 | Direct corner shots were missed (the extractor only looked at passes) | 2 corners dropped | Separate `direct_shot` category |
| 7 | Missing technique was labelled `Not recorded` | 37 short corners mixed into an unknown group | Coded `short` for 1.1.0 ground passes |

### First-pass review (AI-assisted)

An AI-assisted first pass read all 100 sampled corners against the raw JSON and marked the four manual checks in `outputs/manual_audit.csv`. It is not a human audit. The result was 100/100 on every check, with 0 errors. The 29 corners marked `verify_by_hand = 1` are for team members to check:

- 7 borderline cases
- the 2 direct shots
- 20 random corners

Borderline patterns found:

- **Possession number held through opponent control (6 corners: #17, #57, #64, #81, #85, #94).** The defending team recovers and passes or carries, but StatsBomb keeps the attacking `possession` number. The sequence runs on to the 15 s or 10-action cap. All 6 labels are still correct (`shot = 0`).
  - Across all 331 shot corners, only 2 (0.6%) have a shot after the defending team completed a pass inside the sequence. Both are genuine second-phase shots: a clearance, a loose recovery pass, then an attacking recovery and a shot within 10 s.
- **Shot just after the time cap (1 corner: #66).** Portugal shoots 1.7 s after the 15 s cap, in the same possession. It is correct under the 15 s rule and counted in the 20 s sensitivity window.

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
| Random-split test | 0.651 | 0.229 |
| World Cup 2022 holdout | 0.614 | 0.211 |

## Interpretation

Every rate is reported with n and a 95% Wilson interval (`outputs/descriptive_tables.md`). Rates by delivery type, zone or team are **associations**. Delivery choice is confounded with team quality and with the setup in the box, so the findings are worded as "associated with", not "causes".

## 360 visible-area filter

Freeze frames are joined to corners by event UUID: 558 corners (54.2%) have one. A frame is used only if its `visible_area` polygon covers at least **80%** of the attacking penalty area (x >= 102, 18 <= y <= 62). That keeps 534 corners.

Player counts include visible players only. Unseen players are unknown, not absent. At a 90% threshold, 388 corners would remain.
