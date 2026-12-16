# Trends-Big-Data-Mng-Project

COMP 4900H, P6-a: corner-kick analytics on StatsBomb Open Data.

Phase 1 builds a validated dataset of corner kicks and their outcome sequences and sets the baseline for the question:

> Does a corner kick lead to a shot by the attacking team?

Rules and definitions: [METHODOLOGY.md](METHODOLOGY.md). Phase 1 status: [EXIT_CRITERIA.md](EXIT_CRITERIA.md).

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
- Manual audit of 100 corners, stratified toward hard cases: 75 of 100 original extractions were wrong. After the corrections, the extractor agrees with the reviewer on 100/100 (terminal event, event count, shot, 10/20/60 s windows, goal, first contact; 95% CI 96% to 100%).
- 37 extra hard cases (corners that win another corner, penalties, own goals, short corners, second-phase shots, fouls) are in `outputs/audit_addendum.csv`. All 37 were reviewed against the raw events, with 0 errors.
- Fresh random sample of 50 corners that were not used in any fix (`outputs/audit_fresh_report.md`): the extractor agrees with reviewer 1 on 50/50 for last event, shot, goal and first contact (95% CI 92.9% to 100%). A second reviewer also labelled 25 of them, with inter-reviewer first-contact agreement of 96% (kappa 0.93).
- Short corner definition: no technique label and a ground pass (192 corners). The `pass.length <= 20` m rule (143 corners) is stored as `is_short_len20` for sensitivity only.
- Baselines (constant training shot rate):

  | Test set | Log loss | Brier |
  |---|---:|---:|
  | Random-split test matches | 0.650 | 0.229 |
  | Train Euro 2020, test World Cup 2022 | 0.619 | 0.213 |

- 360 freeze frames: 560 corners have one, and 536 pass the 80% penalty-area visibility filter.
- Every rate with n and a 95% CI: `outputs/descriptive_tables.md`. Corners per team: `outputs/team_corner_counts.csv`.

## Response to Dec 1 feedback

| Feedback point | Where it is handled |
|---|---|
| Precise start, end and outcome rules (not `play_pattern`) | METHODOLOGY.md, "Sequence extraction" |
| Direct corner shots as a separate category | `corner_kind = direct_shot`, `eligible = 0` |
| Goals and first contact recorded | `goal`, `own_goal`, `first_contact` (first on-ball action by either team) |
| Sensitivity check at 10 / 15 / 20 / 60 s and the old 10-action cap | `validation_report.md`, `shot_10s`, `shot_20s`, `shot_60s`, `shot_15s_10actions` |
| ~100-sequence audit with hard cases | `manual_audit_sample_completed.csv`, `audit_corners.py`, `audit_report.md`, `audit_addendum.csv`, `audit_sheet.md` |
| Errors found and how they were fixed | METHODOLOGY.md, "Audit" |
| Leakage list; post-kick fields removed | `model_features.csv` + `leakage_check.md` (automated checks), METHODOLOGY.md |
| Models with and without end-location features | Plan below; Phase 2 |
| Missing technique coded, not dropped | `technique` / `technique_raw` |
| Mirrored corners | `corner_y_m`, `end_y_m`, `pass_angle_m` |
| Context: score state, minute, competition, home/away | `score_state`, `score_diff`, `minute`, `competition`, `home_away` |
| Every rate with n and a 95% CI | `descriptives.py` -> `descriptive_tables.md` |
| Held-out competition / later matches | `split_competition` (train Euro 2020, test World Cup 2022) |
| Teams need full seasons | Corners per team reported; adding a league season is an open team decision |

## Baseline (Phase 1 result)

Produced by `baseline.py`; full output in `outputs/baseline_report.md` and `outputs/baseline_metrics.csv`.

**Target.** `shot = 1` if the attacking team takes at least one shot within the corner sequence (up to the first possession change, stoppage, new set piece, end of period or 15 s), else `0`. A goal counts as a shot. The 1,030 corner passes are eligible. The 2 direct corner shots are excluded.

**Split.** By match, not by corner, so corners from one game never appear in two splits. Matches are shuffled with seed 42 inside each competition and assigned 70 / 15 / 15. The assignment is saved in `outputs/match_split.csv` and the `split` column of `outputs/model_dataset.csv`.

| Split | Matches | Corners | Shot rate |
|---|---:|---:|---:|
| train | 81 | 747 | 32.3% |
| validation | 18 | 138 | 31.9% |
| test | 16 | 145 | 35.2% |

**Baselines.** Both are fit on the training split only.

- `majority_class`: always predict "no shot" (the training majority).
- `training_shot_rate`: predict P(shot) = **0.3226** for every corner.

| Split | Baseline | Accuracy | Balanced acc. | Log loss | Brier | ROC AUC |
|---|---|---:|---:|---:|---:|---:|
| validation | majority_class | 0.681 | 0.500 | 11.012 | 0.319 | 0.50 |
| validation | training_shot_rate | 0.681 | 0.500 | 0.626 | 0.217 | 0.50 |
| test | majority_class | 0.648 | 0.500 | 12.148 | 0.352 | 0.50 |
| test | training_shot_rate | 0.648 | 0.500 | **0.650** | **0.229** | 0.50 |

The majority-class log loss is huge because it gives probability 0 to every shot. It is only an accuracy floor. The number to beat is the `training_shot_rate` row.

**Held-out competition.** The second scheme (`split_competition`) trains on Euro 2020 (461 corners, shot rate 35.8%) and tests on World Cup 2022 (569 corners, shot rate 30.1%). That holdout is a different competition and also later in time. Its baseline is log loss **0.619** and Brier **0.213**.

**Success bar for Phase 2.** A model adds value only if it beats the constant base rate on **both** test sets:

- Random-split test: log loss below **0.650** and Brier below **0.229**.
- World Cup 2022 holdout: log loss below **0.619** and Brier below **0.213**.
- ROC AUC above 0.50 in both cases.

Report a calibration plot and bootstrap 95% intervals as well. Accuracy alone is not enough: always guessing "no shot" already scores 65-69%.

## Phase 2 handoff

### Phase 2 scope (from the P6-a spec)

1. Cluster static corner setups (delivery + 360 snapshot).
2. Estimate per-team delivery and outcome distributions.
3. Train an outcome model and compare it with the baselines above.
4. Build the scouting-dossier skeleton and the first descriptive write-up.

No tracking data is needed. Runs, marking schemes, and defensive optimization belong to P6-b / P6-c.

### Files to start from

| File | Use | Join key |
|---|---|---|
| `outputs/model_features.csv` | **modelling table**: IDs, pre-kick features, end-location features, `shot`, splits. Post-kick fields removed (see `outputs/leakage_check.md`) | `corner_id` |
| `outputs/model_dataset.csv` | every column incl. post-kick fields; for descriptive tables only, never as model input | `corner_id` |
| `outputs/corner_360_features.csv` | 360 coverage, visible player counts, `passes_filter` | `corner_id` |
| `outputs/sequence_events_audit.csv` | every event in every sequence, if you need sequence-level detail | `corner_id` |
| `outputs/match_split.csv` | match to split mapping | `competition`, `match_id` |

Regenerate everything with the commands in "Reproduce Phase 1". Do not hand-edit outputs.

### Which columns are safe as model inputs

Only use information known at the moment of delivery. Anything describing what happened afterwards leaks the label. Models should read `outputs/model_features.csv`, which contains only the allowed columns below; `baseline.py` stops with an error if a post-kick column appears in it. Use `delivery_type_prekick` (technique only) instead of `delivery_type` / `is_short`, which can use the landing spot.

| Allowed features (known before the kick) | Do **not** use as features (leak the outcome) |
|---|---|
| `corner_side`, `mirrored`, `corner_y_m`, `technique`, `delivery_type`, `is_short`, `pass_height`, `body_part`, `period`, `minute`, `competition`, `competition_stage`, `home_away`, `score_diff`, `score_state`, `attacking_team` (with shrinkage) | `delivery_outcome`, `delivery_completed` (`pass.outcome`), `pass.recipient`, `led_to_shot_assist` (`shot_assist` / `goal_assist` / `assisted_shot_id`), `first_contact`, `outcome`, `terminal_reason`, `shot`, `goal`, `sequence_action_count`, `elapsed_seconds`, everything in `corner_sequences.csv` |
| End-location features, **only in the "with end location" model**: `pass_length`, `pass_angle_m`, `end_x`, `end_y_m`, `target_zone` | |
| 360 (only where `passes_filter = 1`): `box_coverage`, `six_yard_coverage`, `visible_attackers_box`, `visible_defenders_box`, `keeper_visible` | |

`end_location` is where the pass ended. For a cleared corner, that is often where a defender met it. Fit every model **with and without** these features:

- **Without:** a pre-kick model.
- **With:** describes where the ball arrived. It is not a pre-kick prediction.

### Recommended model and evaluation

- **Model.** L2-regularized logistic regression for `shot`. Tune the regularization strength on the validation split, and optionally compare a gradient-boosted tree.
- **Comparisons.**
  - The two Phase 1 baselines.
  - A **pre-kick** logistic model using `corner_side`, `delivery_type`, `pass_height` and the context features.
  - The same model **plus** end-location features (`target_zone`, `end_x`, `end_y_m`, `pass_length`).
  - The full model (delivery + 360 features), fit on the 360-filtered subset. Report the delivery-only model on that same subset too, so the comparison is fair.
- **Metrics.** Log loss and Brier against the base-rate model (primary), ROC AUC, and a calibration plot, on both the random test split and the World Cup 2022 holdout. Report bootstrap 95% intervals resampled by match.
- **Rules.** Fit on train, select on validation, and evaluate on test **once**. Never compute rates, encodings or scalers on validation or test data.

### Descriptive tables

`python descriptives.py` writes `outputs/descriptive_tables.md`: shot rate with n and a 95% Wilson CI by competition, delivery type, height, side, target zone, score state, home/away, period, first contact and team.

| Delivery type | n | Shot rate | 95% CI |
|---|---:|---:|---|
| outswinging | 379 | 39.3% | 34.5% - 44.3% |
| inswinging | 426 | 29.8% | 25.7% - 34.3% |
| short | 192 | 25.0% | 19.4% - 31.6% |
| straight | 33 | 36.4% | 22.2% - 53.4% |

These tables cover all eligible corners. The rates are associations: delivery choice is confounded with team quality and with the setup in the box.

### Sample size per team

44 teams; median 20 corners per team (range 1-68). 22 teams have at least 20 corners, and 13 have at least 30. The most corners belong to Spain (68), Denmark (60), Switzerland (56), England (54) and France (53).

- For per-team distributions, shrink each team's rates toward the overall rate (for example a Beta prior centred on 0.326). Show the raw count next to every team figure.
- Pick dossier opponents from teams with 30 or more corners.
- Tournament teams play only 3 to 7 matches. For defensible team comparisons, the professor recommends a full league season, for example the 2015/16 Premier League, which has no 360 data.
  - Adding one is a team decision.
  - Do not commit its raw JSON to GitHub, because the files are large.

### Clustering plan

- **Features.** One-hot `corner_side`, `delivery_type`, `pass_height` and `target_zone`, plus standardized `pass_length`, `end_x` and `end_y`. On the 360 subset, add the visible-player counts. Never include outcome columns.
- **Setup features (360).** Visible attackers and defenders per box zone (six-yard box, penalty spot, far post, edge), using only frames whose visible area covers the box.
- **Data.** Delivery-only clustering can use all 1,030 corners. 360 clustering uses only the 536 corners with `passes_filter = 1`.
- **Method.** K-Means as the main method. Use Gower distance with hierarchical clustering or PAM as a robustness check.
- **Choosing k.** Try k = 2-10. Use silhouette (primary), Calinski-Harabasz, Davies-Bouldin and the elbow plot. Add bootstrap stability (adjusted Rand index across resamples), and require clusters to be tactically readable.
- **After clustering.** Attach shot rates per cluster, with intervals.

### 360 visible-area filter

A corner is used for 360 features only if its freeze frame exists and the `visible_area` polygon covers at least **80%** of the attacking penalty area (x >= 102, 18 <= y <= 62).

- 560 of 1,032 corners have a frame, and 536 pass the filter.
- Counts include visible players only. Unseen players are unknown, not absent.
- For sensitivity, the 90% threshold keeps 390 corners (see `outputs/three_sixty_report.md`).

### Known limitations to carry forward

- About 52% of corners have usable 360 data, so any 360 result applies to that subset.
- A defence foul in the box is labelled `shot = 0`. Penalties are flagged in `penalty_awarded` (4 cases).
- The 15 s cap is a modelling choice. The shot rate moves from 30.5% at 10 s to 35.1% at 60 s.
- StatsBomb sometimes keeps the possession number through a brief opponent touch, so such a sequence continues.
- `time_cutoff` can be the terminal reason of a sequence that contains a goal, when the next event comes more than 15 s after the corner. The labels are correct (see METHODOLOGY.md).
- Open Data covers 2 tournaments and 115 matches, so team samples are small and results are associations, not causes.

## Repository layout

```
data/
  euro_2020/{events,matches,three-sixty}/
  world_cup_2022/{events,matches,three-sixty}/
outputs/                       generated, see below
available_competitions.csv     competition / season list
choosedataset.py               list StatsBomb competitions
download_data.py               download events + 360 for a competition/season
check_data.py                  count downloaded files
extract_corners.py             corners, delivery features, sequences, validation report
audit_corners.py               checks the extractor against the 100-corner manual audit; builds the hard-case addendum
audit_fresh.py                 fresh random-sample audit; `python audit_fresh.py score` writes outputs/audit_fresh_report.md
baseline.py                    match-level split + baselines
three_sixty.py                 360 availability + visible-area filter
descriptives.py                rates with n and 95% CI, corners per team
METHODOLOGY.md
EXIT_CRITERIA.md
```

## Reproduce Phase 1

From the repo root (Python 3.10+):

```
pip install -r requirements.txt
python check_data.py
python extract_corners.py
python audit_corners.py
python baseline.py
python three_sixty.py
python descriptives.py
```

Every script is deterministic (seed 42).

## Outputs

| File | Contents |
|---|---|
| `corners.csv` | one row per corner: IDs, team, taker, side, technique, short flag, height, length, end location, target zone, delivery outcome |
| `corner_sequences.csv` | one row per corner: event/action counts, elapsed seconds, terminal event, reason, outcome, `shot`, `goal`, first-shot xG |
| `sequence_events_audit.csv` | every event in every sequence, with raw index and possession number |
| `validation_report.md` | counts, integrity checks, label and delivery distributions |
| `audit_sample.csv`, `audit_results.csv`, `audit_report.md`, `audit_sheet.md` | audit sample, per-corner checks, summary, human-readable sheet |
| `audit_addendum.csv` | 37 hard cases with reviewer answers and notes |
| `audit_fresh_report.md` | fresh random-sample audit results |
| `match_split.csv` | match -> train / validation / test |
| `model_dataset.csv` | corners + labels + split, ready for Phase 2 |
| `baseline_metrics.csv`, `baseline_report.md` | baseline results |
| `model_features.csv`, `leakage_check.md` | leakage-safe modelling table and the checks behind it |
| `corner_360_features.csv`, `three_sixty_report.md` | 360 coverage, visible player counts, filter flag |
| `manual_audit.csv` | manual audit form (never overwritten) |
| `descriptive_tables.md`, `team_corner_counts.csv` | rates with n and 95% CI; corners per team |

## Data source

[StatsBomb Open Data](https://github.com/statsbomb/open-data). Open Data contains selected matches, so counts describe this dataset, not full competitions. 360 frames show only players visible on the broadcast, so counts from them are lower bounds.
