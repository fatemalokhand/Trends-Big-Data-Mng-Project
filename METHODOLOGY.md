# Methodology (P6-a)

All rules are implemented in `extract_corners.py`. `audit_corners.py` checks the output against the team's manual audit (`manual_audit_sample_completed.csv`). Numbers come from `outputs/validation_report.md`, `outputs/audit_report.md`, `outputs/baseline_report.md`, `outputs/descriptive_tables.md` and `outputs/three_sixty_report.md`.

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

**Shots do not end the sequence.** Rebounds, goalkeeper actions, clearances and second-phase shots after a first shot stay in it, so a goal scored from a rebound is counted.

**There is no action cap.** The old 10 on-ball-action cap cut 23 of the 100 audited sequences short, so it is reported only as a sensitivity check (`shot_15s_10actions`).

`play_pattern = "From Corner"` is **not** used as a boundary, because it stays on for the whole possession.

Every included event ID is stored in `sequence_event_ids`, with the terminal event ID, type and reason, so later audits can compare event streams and not only labels.

### Outcome

- **`shot`**: 1 if the attacking team records at least one shot within the sequence, otherwise 0. This is the prediction target. A goal counts as a shot.
- **`goal`**: 1 if a goal is scored within the sequence, including an own goal in the attacking team's favour (`own_goal = 1`).
- **`outcome`**: `goal`, `own_goal`, `shot_no_goal` or `no_shot`. These do not overlap. How the sequence ended is kept separately in `terminal_reason`.
- **`shot_count`**, **`first_shot_xg`**, **`total_xg`**, **`second_phase_shot`** (a clearance before the last shot).
- **`first_contact`**: the winner of the first recorded aerial contest. StatsBomb does not record the literal first touch. If the first `Duel` in the sequence is `Aerial Lost`, the other team won it. Otherwise, or with no duel, the value is `unknown`. This happens after the kick, so it is descriptive only.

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

| Aerial-contest winner | n | Shot rate | 95% CI |
|---|---:|---:|---|
| attack | 188 | 74.5% | 67.8% - 80.2% |
| defence | 171 | 15.8% | 11.1% - 22.0% |
| unknown | 671 | 25.2% | 22.0% - 28.6% |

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

The manual sample has no corner that wins another corner and no penalty. `audit_corners.py` therefore writes `outputs/audit_addendum.csv` and `outputs/audit_sheet.md` with 37 more corners: all 6 that win another corner, all 4 penalties, both own goals, and 5 each of short corners, second-phase shots after a clearance, fouls by the defence, fouls by the attack and multi-shot sequences. Reviewers fill `reviewer_ok`, `reviewer` and `notes`, and the count of errors is added here.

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


Computer

Final Phase 1 Code With Professor Feedback
Continued from
Given the project description and the proposal, please answer the following question from the feedback we received: 1. What does 'done' look like on December 18, stated as P6-a exit criteria? 2. What does 'predict the outcomes' mean: which model, which baseline, which holdout? 3. Where does a corner's outcome chain end? 4. Will you audit at least 100 extracted sequences against the raw events? 5. Which clustering features, k-selection method and 360 visible-area filter will you use?

With your 37/37 review, all 14 Phase 1 criteria are now met. The last step is to record the result and freeze the code. I've attached phase1_freeze.patch, which changes only these lines:

METHODOLOGY.md: the hard-case paragraph now gives the result: 0 of 37 wrong, 95% interval 91% to 100%. It also covers how you checked them with show_corner.py. I added four short review notes:

Possession follows StatsBomb's possession ID (rows 24 and 32).

After a goal the end reason is time_cutoff, but the goal label is still correct.

Goals after a second corner belong to that second corner.

Row 13 is short under one short-corner rule but not the other.

EXIT_CRITERIA.md: criterion 9 changes from "Pending human review" to "Met". The leftover task is replaced with "frozen (tag phase1-freeze)".

baseline.py and outputs/leakage_check.md: fixes the outdated comment saying is_short uses pass length. Only the wording changes; I reran baseline.py and the model numbers are identical.

Apply, commit and freeze
Put the patch file in the repo root, then run:

powershell
git checkout main
git pull
git apply --ignore-whitespace phase1_freeze.patch
git add METHODOLOGY.md EXIT_CRITERIA.md baseline.py outputs/leakage_check.md show_corner.py audit_addendum_reviewed.csv
git commit -m "Phase 1 freeze: hard-case audit 37/37, docs updated"
git push
git tag phase1-freeze
git push origin phase1-freeze
Leave the patch file itself out of the commit. If git apply gives an error, tell me and I'll send the exact lines to paste instead.

Two loose ends
The short-corner rule: the professor hasn't confirmed it yet. Send a one-line email asking whether the rule (no recorded technique and a ground pass, 192 corners) is fine, with the 20 m rule (143 corners) as the alternative. Phase 1 can be frozen without the answer, since both versions are already computed.

The 100-corner audit: METHODOLOGY.md says the team checked it "by hand". If that's accurate, nothing else is needed. If an AI did the first pass, change that sentence before the paper.

After the freeze, Phase 2 starts with the descriptive stats due December 9.


phase1_freeze.patch
Generated File
give me the final METHODOLOGY.md and EXIT_CRITERIA.md to put in git stating how everything is done


I've attached the final METHODOLOGY.md and EXIT_CRITERIA.md. They replace the earlier patch's changes to those two files. I reran all six scripts on the repo copy: everything runs, and the outputs are identical apart from line endings.

What they now say
METHODOLOGY.md: everything from before, plus:

Phase 1 marked as complete and frozen.

The possession rule spelled out as StatsBomb's possession ID.

A full section on the 37-corner hard-case audit:

which cases were drawn, and how many of each;

how each was checked with show_corner.py;

the four checks applied;

the result (0/37 wrong);

the review notes.

A new "Reproducing the outputs" section listing all the commands.

EXIT_CRITERIA.md:

All 14 criteria marked as met.

A new "How Phase 1 was completed" section, eight steps from data to freeze.

One open item: the short-corner rule.

Final counts, including 137 sequences checked by hand.

Commit and freeze
Put both files in the repo root, replacing the old ones. If you haven't applied phase1_freeze.patch yet, apply it first: it still carries the baseline.py comment fix.

powershell
git checkout main
git pull
git apply --ignore-whitespace phase1_freeze.patch
# now copy the two attached files over METHODOLOGY.md and EXIT_CRITERIA.md
python descriptives.py
git add METHODOLOGY.md EXIT_CRITERIA.md baseline.py outputs/leakage_check.md show_corner.py audit_addendum_reviewed.csv outputs/descriptive_tables.md outputs/team_corner_counts.csv
git commit -m "Phase 1 freeze: hard-case audit 37/37, final methodology and exit criteria"
git push
git tag phase1-freeze
git push origin phase1-freeze
Two things I noticed in the repo
outputs/descriptive_tables.md was never committed, even though the methodology cites it. Running python descriptives.py and adding it, as in the commands above, fixes that.

There's a duplicate phase1_final/ folder on main. It's the unzipped package from earlier. If your group agrees, remove it so there's only one copy of each script:

powershell
git rm -r phase1_final
Do this before the commit.


EXIT_CRITERIA.md
EXIT_CRITERIA.md
Document

METHODOLOGY.md
METHODOLOGY.md
Document
Get a weekly Phase 1 repo change report
Automation
Run python descriptives.py and add the output tables to the commit
Remove the duplicate phase1_final folder from main

⠴


## Phase 1 exit criteria and status
Status: Phase 1 complete and frozen (git tag phase1-freeze). Updated after applying the professor's feedback (Nov 30), the manual-audit corrections and the hard-case review.

## 	Criterion	Status	Evidence
1	Dataset selected and downloaded (World Cup 2022, Euro 2020)	Met	data/, available_competitions.csv, check_data.py
2	115 match files identified, 1,032 corners (1,030 corner passes and 2 direct corner shots), each linked to its raw event	Met	outputs/validation_report.md
3	Start rule: Pass with pass.type = Corner. Direct shots from corners kept as a separate category	Met	corner_kind, eligible in outputs/corner_sequences.csv
4	Exactly one delivery record per corner, with height, technique, angle, length, start and destination	Met	outputs/corners.csv, outputs/delivery_feature_validation_report.txt
5	End rule: first possession change (StatsBomb possession ID), foul, offside, stoppage or new set piece, end of period, or 15 s. Shots do not end the sequence. No action cap. play_pattern not used	Met	extract_corners.py, METHODOLOGY.md; all integrity checks PASS
6	Outcome recorded: shot, goal (incl. own goals) and first aerial-contest winner	Met	shot, goal, own_goal, first_contact
7	One primary rule (15 s), with the others reported as a sensitivity check (10 / 20 / 60 s and the old 10-action cap)	Met	outputs/validation_report.md, METHODOLOGY.md
8	Manual audit of about 100 sequences against raw events, with errors counted and fixed	Met	75/100 original extractions wrong; after the fixes, 100/100 agree with the reviewer on terminal event, event count, shot, windows, goal and first contact (manual_audit_sample_completed.csv, outputs/audit_report.md)
9	Hard cases from the feedback audited: short corners, second-phase shots after a clearance, corners that win another corner, fouls and penalties	Met	37 extra corners reviewed by hand against the raw events with show_corner.py; 0/37 wrong (audit_addendum_reviewed.csv)
10	Leakage check: post-kick fields excluded (pass.outcome, pass.recipient, shot_assist, goal_assist, assisted_shot_id)	Met	outputs/validation_report.md, outputs/leakage_check.md, outputs/model_features.csv
11	Missing technique encoded as short or unknown, not dropped	Met	192 corners coded Short (no technique); 0 unknown in 1.1.0 data
12	Corners mirrored so all are taken from the same side	Met	mirrored, corner_y_m, end_y_m, pass_angle_m
13	Context features: score state, minute, competition, home/away	Met	outputs/corners.csv
14	Dataset counts documented and outputs regenerate from commands	Met	README.md, METHODOLOGY.md ("Reproducing the outputs")
How Phase 1 was completed
Data. StatsBomb Open Data 1.1.0 for World Cup 2022 (64 matches) and Euro 2020 (51 matches) was downloaded and checked with check_data.py.

Extraction. extract_corners.py finds every corner, builds one delivery record per corner and follows each corner to the first boundary or 15 s. Every included event ID and the terminal event are stored.

Professor's feedback applied. Shots no longer end the sequence, the 10-action cap was removed from the primary rule, possession change, fouls, offside, stoppages, restarts and period end are explicit boundaries, and 10 / 20 / 60 s windows are reported as a sensitivity check.

Manual audit (100 corners). The team checked 100 corners, stratified toward difficult cases, against the raw JSON. The original extractor was wrong on 75 (31 stopped at the first shot, 23 cut off at 10 events, 10 missed a shot, 10 ran past 15 s, 1 missed a goal). After the fixes, audit_corners.py shows 100/100 agreement.

Hard-case audit (37 corners). audit_corners.py drew 37 corners covering every case the professor named: all 6 corners that win another corner, all 4 penalties, both own goals, and 5 each of short corners, second-phase shots, fouls by the defence, fouls by the attack and multi-shot sequences. Each was checked by hand with show_corner.py against the raw events. 0 of 37 were wrong.

Leakage and baselines. Post-kick fields were removed from the model inputs, matches were split by match and by competition, and the constant-rate baselines were fit on training data only (baseline.py).

360 data. Freeze frames were joined by event ID and filtered to frames that see at least 80% of the penalty area (three_sixty.py).

Freeze. Docs updated, outputs regenerated and the version tagged phase1-freeze.

Open item
Confirm the short-corner definition with the professor. The primary rule is technique-based (192 corners). The alternative is pass.length <= 20 m (143 corners, is_short_len20). Both are already computed, so either answer needs no change to the extraction.

Final counts
Eligible corners: 1,030. Shots: 336 (32.6%, 95% CI 29.8% to 35.5%). Goals: 30, of which 2 are own goals.

Sensitivity: 30.5% at 10 s, 33.1% at 20 s, 35.1% at 60 s, 32.1% with the old 10-action cap.

The professor's quick check on 37 other matches found 37% at 15 s. This time the rate is lower but in the same range, and it rises to 35.1% at 60 s. The gap is likely because the matches differ and our sequence also ends when the defence wins possession.

Sequences checked by hand against the raw events: 137 (100 + 37).

Baselines to beat: log loss 0.650 / Brier 0.229 on the random-split test set; 0.619 / 0.213 on the World Cup 2022 holdout.
