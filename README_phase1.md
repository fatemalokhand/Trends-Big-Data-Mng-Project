# Trends-Big-Data-Mng-Project

COMP 4900H, P6-a: corner-kick analytics on StatsBomb Open Data.

Phase 1 builds a validated dataset of corner kicks and their outcome sequences and sets the baseline for the question:

> Does a corner kick lead to a shot by the attacking team?

Rules and definitions: [METHODOLOGY.md](METHODOLOGY.md). Phase 1 status: [EXIT_CRITERIA.md](EXIT_CRITERIA.md).  What changed after each round of feedback is in CHANGES.md 

## Results at a glance

- 115 matches (World Cup 2022: 64, Euro 2020: 51) and 1,032 corners. Of these, 1,030 are corner passes (eligible) and 2 are direct corner shots, kept as a separate category.
- 336 of 1,030 eligible corners (**32.6%**, 95% CI 29.8% to 35.5%) produce an attacking shot within the sequence, and 30 produce a goal (2 of them own goals).
- Sensitivity to the time cap, with the same boundaries:

  | Window | Shot rate |
  |---|---:|
  | 10 s | 30.5% |
  | 15 s (primary) | 32.6% |
  | 20 s | 33.1% |
  | 60 s | 35.1% |
  | old rule, 15 s + 10 actions | 32.1% |

- First contact (the team of the first on-ball action after the kick): when the attack makes it (n = 597), 46.1% of corners produce a shot. When the defence makes it (n = 397), 15.4% do. In 36 corners a foul, offside or boundary comes before any on-ball action (`none`, 0 shots). This is descriptive only and never a model input.

- Short corner definition: no technique label and a ground pass (192 corners). The pass.length <= 20 m rule (143 corners) is stored as is_short_len20 for sensitivity only.

### Premier League 2015/16 (second competition, kept separate)
380 matches and 4,108 corners. 4,107 are corner passes (eligible) and 1 is a direct corner shot. Outputs are in outputs/premier_league_2015_2016/ and are never mixed with the tournament files.

1,303 of 4,107 eligible corners (31.7%, 95% CI 30.3% to 33.2%) produce a shot, and 137 produce a goal (8 of them own goals).

Sensitivity: 29.4% at 10 s, 31.7% at 15 s (primary), 33.1% at 20 s, 35.3% at 60 s, 30.9% under the old 15 s + 10 actions rule.

First contact: attack 2,237 (46.9% shot rate), defence 1,708 (14.8%), none 162 (0.0%).

21 sequences end with restart_corner (the corner wins another corner). 670 corners are short.

All integrity checks PASS in outputs/premier_league_2015_2016/validation_report.md.

### Audits 

| Audit                                                                                                          | Corners | Result                                                                                                                                     | 95% CI (Wilson)                 |
| -------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------- |
| Manual audit of the original extraction (stratified toward hard cases)                                         | 100     | 75 wrong before the fixes. After the fixes, 100/100 agree on terminal event, event count, shot, 10/20/60 s windows, goal and first contact | 96% - 100%                      |
| Hard-case addendum (short corners, second-phase shots, corners that win a corner, fouls, penalties, own goals) | 37      | 37/37 correct, 0 errors                                                                                                                    | 91% - 100%                      |
| Fresh random sample, reviewer 1 vs extractor (seed 2026)                                                       | 50      | 50/50 on last event, shot, goal, first contact                                                                                             | 92.9% - 100%                    |
| Fresh sample, reviewer 2 vs extractor                                                                          | 25      | 25/25 on last event, shot, goal. 24/25 on first contact                                                                                    | 80.5% - 99.3% for first contact |
| Premier League 2015/16 blind audit, one reviewer (seed 2027)                                                   | 25      | 25/25 on last event, shot, goal, first contact and all                                                                                     | 86.7% - 100%                    |

Details that matter when quoting these numbers:

- Inter-reviewer agreement (fresh sample, 25 shared corners): 100% (kappa 1.00) for last event, shot and goal, and 96% (kappa 0.93) for first contact. The one disagreement is World Cup 2022 corner 3857267_f1bb6155; reviewer 1 agrees with the extractor there.

- Premier League audit reviewer: one reviewer, an AI assistant, blind to the extractor's labels. Say this plainly in the paper. The sheet is outputs/premier_league_2015_2016/audit_pl_sheet.md, the labels are audit_pl_reviewer1.csv, and the scored output is audit_pl_report.md and audit_pl_results.csv. There were 0 disagreements. A sample of 25 only puts the lower bound near 87%, so the audit shows no systematic error but cannot rule out rare failures.

- What the audits can and cannot show. They show that the extractor implements the written rule and applies it consistently to the raw event stream. They cannot show that the rule matches what happened on the pitch, because nobody watched match video. The 15 s cap is a modelling choice; the 10 / 20 / 60 s sensitivity analysis (section 4 of METHODOLOGY.md, and the table above) shows how much it matters.

#### What the 100-corner audit found and fixed
75 of 100 original extractions were wrong: 31 stopped too early after the first shot, 23 stopped at the 10-event cutoff, 10 missed a shot, 10 ran past the 15 s cap, and 1 missed a goal. The fixes (full list in extraction_corrections.md and CHANGES.md):

- Removed the 10-action cap from the primary rule (kept only as shot_15s_10actions).

- Shots no longer end the sequence.

- Possession is compared by number and by possession team.

- Restarts, fouls, offside, stoppages and period end are explicit boundaries, and the time cap is checked before them.

- The 10 / 20 / 60 s windows use the same boundaries and change only the cap.

- Direct corner shots (shot.type = Corner) are a separate category with eligible = 0.

- First contact is now the first on-ball action by either team (it replaced the first-aerial-duel rule).

- Every sequence event ID and the terminal event are stored.

### Rules in brief
The full rules are in METHODOLOGY.md. In short:

- Start: a Pass with pass.type = Corner. A Shot with shot.type = Corner is a direct corner shot: kept as a separate category and excluded from the model.

- End: the first of period change or Half End (period_end, event excluded), an event more than 15 s after the corner (time_cutoff, event excluded), a restart pass (restart_<type>), Foul Committed (foul), an offside (offside), an injury stoppage or referee ball-drop (stoppage), or a change of possession number or possession team (possession_change). Included events stay in the sequence.

- restart_corner: the corner won another corner. The sequence ends at the new corner pass, which stays in the sequence, and won_corner = 1. The new corner starts its own sequence.

- Shots do not end the sequence, so rebounds and second-phase goals are kept. There is no action cap, and play_pattern is not used.

- shot: 1 if the attacking team has at least one Shot event in the sequence. goal: a goal in the sequence, including an own goal in the attacking team's favour.

- Own goal: a goal scored by a defending player into their own net during the sequence, credited to the attacking team. StatsBomb logs Own Goal Against (scorer's team) and Own Goal For (credited team); we detect an own goal when an Own Goal For event for the attacking team falls inside the sequence. It counts as own_goal = 1 and goal = 1. It does not create a Shot event, so shot = 1 only if the attacking team also took a shot in the sequence (both tournament own goals did; 2 of the 8 Premier League own goals did not, so goal = 1 does not always imply shot = 1). shot_count, first_shot_xg, total_xg and the 10 / 20 / 60 s shot labels come from Shot events only. An own goal by the attacking team is not a goal for the corner.

- first_contact: the team of the first on-ball action after the kick, by either team. Skipped: Pressure, Foul Won, other off-ball records, and a Ball Receipt* whose outcome is Incomplete. none means a foul or offside came first. For a duel, the team is the one logged on the duel event.

- Short corner: no technique label on a ground pass (primary); pass.length <= 20 m is the sensitivity alternative.

- Penalties: a penalty is a new set piece, so the sequence ends at the foul and the penalty kick is not counted as a shot from the corner. Penalties are flagged in penalty_awarded.

### Baselines (constant training shot rate):

Produced by baseline.py; full output in outputs/baseline_report.md and outputs/baseline_metrics.csv. The baseline uses the tournament data.

Target. shot = 1 if the attacking team takes at least one shot within the corner sequence, else 0. A scored goal counts as a shot; an own goal with no Shot event does not. The 1,030 corner passes are eligible.

Split. By match, not by corner (seed 42, 70 / 15 / 15 inside each competition). The assignment is in outputs/match_split.csv.

| Split      | Matches | Corners | Shot rate |
| ---------- | ------- | ------- | --------- |
| train      | 81      | 747     | 32.3%     |
| validation | 18      | 138     | 31.9%     |
| test       | 16      | 145     | 35.2%     |

Baselines (fit on the training split): majority_class (always "no shot", an accuracy floor only) and training_shot_rate (constant P(shot) = 0.3226).

| Test set                             | Log loss to beat | Brier to beat |
| ------------------------------------ | ---------------- | ------------- |
| Random-split test                    | 0.650            | 0.229         |
| Train Euro 2020, test World Cup 2022 | 0.619            | 0.213         |

A model adds value only if it beats the constant base rate on both test sets, with ROC AUC above 0.50. Accuracy alone is not enough, because always guessing "no shot" already scores 65-69%.

## Phase 2 Handoff

Scope (from the P6-a spec)
- Cluster static corner setups (delivery + 360 snapshot).

- Estimate per-team delivery and outcome distributions.

- Train an outcome model and compare it with the baselines above.

- Build the scouting-dossier skeleton and the first descriptive write-up.

| File                              | Use                                                                                                    | Join key              |
| --------------------------------- | ------------------------------------------------------------------------------------------------------ | --------------------- |
| outputs/model_features.csv        | Modelling table: IDs, pre-kick features, end-location features, shot, splits. Post-kick fields removed | corner_id             |
| outputs/model_dataset.csv         | Every column including post-kick fields. Descriptive tables only, never model input                    | corner_id             |
| outputs/corner_360_features.csv   | 360 coverage, visible player counts, passes_filter                                                     | corner_id             |
| outputs/sequence_events_audit.csv | Every event in every sequence                                                                          | corner_id             |
| outputs/match_split.csv           | Match to split mapping                                                                                 | competition, match_id |

Do not hand-edit outputs; regenerate them (section 7).

Which columns are safe as model inputs
Only information known at the moment of delivery. baseline.py stops with an error if a post-kick column appears in model_features.csv.

| Allowed (known before the kick)                                                                                                                                                                                    | Never use as features (leak the outcome)                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| corner_side, mirrored, corner_y_m, technique, delivery_type, is_short, pass_height, body_part, period, minute, competition, competition_stage, home_away, score_diff, score_state, attacking_team (with shrinkage) | delivery_outcome, delivery_completed, pass.recipient, led_to_shot_assist, first_contact, outcome, terminal_reason, shot, goal, sequence_action_count, elapsed_seconds, everything in corner_sequences.csv |
| End-location features, only in the "with end location" model: pass_length, pass_angle_m, end_x, end_y_m, target_zone                                                                                               |                                                                                                                                                                                                           |
| 360 features (only where passes_filter = 1): box_coverage, six_yard_coverage, visible_attackers_box, visible_defenders_box, keeper_visible                                                                         |                                                                                                                                                                                                           |

How strongly the leaking fields leak (tournament data): 18.5% of corner passes carry a shot or goal-assist flag and every one has shot = 1; completed deliveries lead to a shot 55.1% of the time versus 13.4% for incomplete ones. End-location fields describe where the pass ended, which for a cleared corner is where a defender met it, so fit every model with and without them.

Recommended models and evaluation
L2-regularised logistic regression for shot (tune on validation), optionally a gradient-boosted tree.

Compare: the two baselines; a pre-kick logistic model; the same model plus end-location features; and a delivery + 360 model fitted on the 360-filtered subset, with the delivery-only model on that same subset.

Metrics: log loss and Brier against the base rate (primary), ROC AUC, a calibration plot, and bootstrap 95% intervals resampled by match, on both test sets.

Fit on train, select on validation, evaluate on test once.

Descriptive tables and team sample sizes
python descriptives.py writes outputs/descriptive_tables.md: shot rate with n and a 95% Wilson CI by competition, delivery type, height, side, target zone, score state, home/away, period, first contact and team. For example, outswinging 39.3% (n = 379), inswinging 29.8% (n = 426), short 25.0% (n = 192), straight 36.4% (n = 33). These are associations: delivery choice is confounded with team quality and setup.

There are 44 teams in the tournament data; the median is 20 corners per team (range 1-68), 22 teams have at least 20 corners, and 13 have at least 30. Shrink team rates toward the overall rate (for example a Beta prior centred on 0.326), show raw counts, and pick dossier opponents from teams with 30 or more corners. The Premier League season (380 matches) is the full-season dataset for team-level comparisons. It has no 360 data. Do not commit its raw JSON to GitHub.

Clustering plan
Features: one-hot corner_side, delivery_type, pass_height, target_zone, plus standardised pass_length, end_x, end_y. On the 360 subset, add visible-player counts per box zone. Never include outcome columns.

Data: delivery-only clustering can use all 1,030 corners; 360 clustering uses the 536 corners with passes_filter = 1.

Method: K-Means as the main method, with Gower distance and hierarchical clustering or PAM as a robustness check. Try k = 2-10, choose by silhouette (primary), Calinski-Harabasz, Davies-Bouldin and the elbow plot, add bootstrap stability (adjusted Rand index), and require readable clusters. Then attach shot rates per cluster with intervals.

360 visible-area filter
A corner is used for 360 features only if its freeze frame exists and the visible_area polygon covers at least 80% of the attacking penalty area (x >= 102, 18 <= y <= 62). 560 of 1,032 corners have a frame and 536 pass the filter (390 at a 90% threshold). Counts include visible players only; unseen players are unknown, not absent.

6. Known limitations
Event data only: no player positions or runs. About 52% of tournament corners have usable 360 data, so any 360 result applies to that subset.

A defence foul in the box ends the sequence with shot = 0. Penalties are flagged in penalty_awarded.

The 15 s cap is a modelling choice. The tournament shot rate moves from 30.5% at 10 s to 35.1% at 60 s.

StatsBomb sometimes keeps the possession number through a brief opponent touch, so such a sequence continues.

time_cutoff can be the terminal reason of a sequence that contains a goal, when the next event comes more than 15 s after the corner. The labels are correct.

No match video was watched, so the audits check rule-following, not agreement with the pitch.

Two tournaments and 115 matches give small team samples, and results are associations, not causes.

## Repository layout

| Path                                                                                                      | Purpose                                                                                             |
| --------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| download_data.py, choosedataset.py, check_data.py, available_competitions.csv                             | Download and check the StatsBomb data                                                               |
| extract_corners.py                                                                                        | Corners, delivery features, sequences, validation report                                            |
| extract_premier_league_corners.py, download_premier_league.py                                             | Same extractor on the Premier League 2015/16 data                                                   |
| audit_corners.py, manual_audit_sample_completed.csv, manual_audit_summary.md, audit_addendum_reviewed.csv | 100-corner manual audit and the 37 hard cases                                                       |
| audit_fresh.py                                                                                            | Fresh 50-corner audit with two reviewers                                                            |
| audit_pl.py                                                                                               | Premier League 25-corner blind audit                                                                |
| extraction_corrections.md                                                                                 | The corrections the audit led to                                                                    |
| baseline.py, three_sixty.py, descriptives.py                                                              | Baseline, 360 filter, descriptive tables                                                            |
| METHODOLOGY.md, EXIT_CRITERIA.md, CHANGES.md                                                              | Rules, status, change log                                                                           |
| outputs/                                                                                                  | Generated tables and reports (tournaments), outputs/premier_league_2015_2016/ for the league season |

## Outputs

| File                                                                     | Contents                                                                                                                                                |
| ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| corners.csv                                                              | One row per corner: IDs, team, taker, side, technique, short flag, height, length, end location, target zone, delivery outcome                          |
| corner_sequences.csv                                                     | One row per corner: counts, elapsed seconds, terminal event and reason, outcome, shot, goal, own_goal, first contact, first-shot xG, sensitivity labels |
| sequence_events_audit.csv                                                | Every event in every sequence                                                                                                                           |
| validation_report.md                                                     | Counts, integrity checks, label and delivery distributions                                                                                              |
| audit_report.md, audit_results.csv, audit_sheet.md, audit_addendum.csv   | 100-corner and hard-case audits                                                                                                                         |
| audit_fresh_*                                                            | Fresh-sample sheets, reviewer labels, results and report                                                                                                |
| premier_league_2015_2016/audit_pl_*                                      | Premier League audit sample, sheet, reviewer labels, results and report                                                                                 |
| match_split.csv, model_dataset.csv, model_features.csv, leakage_check.md | Split and leakage-safe modelling table                                                                                                                  |
| baseline_metrics.csv, baseline_report.md                                 | Baseline results                                                                                                                                        |
| corner_360_features.csv, three_sixty_report.md                           | 360 coverage and filter                                                                                                                                 |
| descriptive_tables.md, team_corner_counts.csv                            | Rates with n and 95% CI                                                                                                                                 |

## Data source

[StatsBomb Open Data](https://github.com/statsbomb/open-data). Open Data contains selected matches, so counts describe this dataset, not full competitions. 360 frames show only players visible on the broadcast, so counts from them are lower bounds.
