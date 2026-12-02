# Trends-Big-Data-Mng-Project

COMP 4900H, P6-a: corner-kick analytics on StatsBomb Open Data.

Phase 1 builds a validated dataset of corner kicks and their outcome sequences and sets the baseline for the question:

> Does a corner kick lead to a shot by the attacking team?

Rules and definitions: [METHODOLOGY.md](METHODOLOGY.md). Phase 1 status: [EXIT_CRITERIA.md](EXIT_CRITERIA.md).

## Results at a glance

- 115 matches (World Cup 2022: 64, Euro 2020: 51) and 1,032 corners. Of these, 1,030 are corner passes (eligible) and 2 are direct corner shots, kept as a separate category.
- 331 of 1,030 eligible corners (**32.1%**, 95% CI 29.4% to 35.0%) produce an attacking shot within the sequence, and 24 produce a goal.
- Sensitivity to the window, following the same StatsBomb possession:

  | Window | Shot rate |
  |---|---:|
  | 10 s | 30.5% |
  | 15 s | 32.6% |
  | 20 s | 33.2% |
  | 60 s | 35.3% |

- First contact: when the attack touches the ball first (n = 464), 55.0% of corners produce a shot. When the defence touches it first (n = 529), 14.4% do.
- Audit of 100 corners, sampled with hard cases on purpose:
  - Automated cross-check: 100/100 pass (95% CI 96.3% to 100%).
  - Manual review: pending in `outputs/manual_audit.csv`.
- Baselines (constant training shot rate):

  | Test set | Log loss | Brier |
  |---|---:|---:|
  | Random-split test matches | 0.651 | 0.229 |
  | Train Euro 2020, test World Cup 2022 | 0.614 | 0.211 |

- 360 freeze frames: 558 corners have one, and 534 pass the 80% penalty-area visibility filter.
- Every rate with n and a 95% CI: `outputs/descriptive_tables.md`. Corners per team: `outputs/team_corner_counts.csv`.

## Response to Dec 1 feedback

| Feedback point | Where it is handled |
|---|---|
| Precise start, end and outcome rules (not `play_pattern`) | METHODOLOGY.md, "Sequence extraction" |
| Direct corner shots as a separate category | `corner_kind = direct_shot`, `eligible = 0` |
| Goals and first contact recorded | `goal`, `first_contact` columns |
| Sensitivity check at 10 / 15 / 20 / 60 s | `validation_report.md`, `shot_poss_*` columns |
| ~100-sequence audit with hard cases | `audit_corners.py`, `audit_sheet.md`, `manual_audit.csv` |
| Errors found and how they were fixed | METHODOLOGY.md, "Errors found and fixed" |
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

**Target.** `shot = 1` if the attacking team takes at least one shot within the corner sequence (15 s / 10 on-ball actions, or earlier terminal event), else `0`. A goal counts as a shot. The 1,030 corner passes are eligible. The 2 direct corner shots are excluded.

**Split.** By match, not by corner, so corners from one game never appear in two splits. Matches are shuffled with seed 42 inside each competition and assigned 70 / 15 / 15. The assignment is saved in `outputs/match_split.csv` and the `split` column of `outputs/model_dataset.csv`.

| Split | Matches | Corners | Shot rate |
|---|---:|---:|---:|
| train | 81 | 747 | 31.7% |
| validation | 18 | 138 | 31.2% |
| test | 16 | 145 | 35.2% |

**Baselines.** Both are fit on the training split only.

- `majority_class`: always predict "no shot" (the training majority).
- `training_shot_rate`: predict P(shot) = **0.3173** for every corner.

| Split | Baseline | Accuracy | Balanced acc. | Log loss | Brier | ROC AUC |
|---|---|---:|---:|---:|---:|---:|
| validation | majority_class | 0.688 | 0.500 | 10.762 | 0.312 | 0.50 |
| validation | training_shot_rate | 0.688 | 0.500 | 0.620 | 0.214 | 0.50 |
| test | majority_class | 0.648 | 0.500 | 12.148 | 0.352 | 0.50 |
| test | training_shot_rate | 0.648 | 0.500 | **0.651** | **0.229** | 0.50 |

The majority-class log loss is huge because it gives probability 0 to every shot. It is only an accuracy floor. The number to beat is the `training_shot_rate` row.

**Held-out competition.** The second scheme (`split_competition`) trains on Euro 2020 (461 corners, shot rate 35.4%) and tests on World Cup 2022 (569 corners, shot rate 29.5%). That holdout is a different competition and also later in time. Its baseline is log loss **0.614** and Brier **0.211**.

**Success bar for Phase 2.** A model adds value only if it beats the constant base rate on **both** test sets:

- Random-split test: log loss below **0.651** and Brier below **0.229**.
- World Cup 2022 holdout: log loss below **0.614** and Brier below **0.211**.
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
| outswinging | 379 | 39.1% | 34.3% - 44.0% |
| inswinging | 426 | 28.9% | 24.8% - 33.4% |
| short | 192 | 25.0% | 19.4% - 31.6% |
| straight | 33 | 36.4% | 22.2% - 53.4% |

These tables cover all eligible corners. The rates are associations: delivery choice is confounded with team quality and with the setup in the box.

### Sample size per team

44 teams; median 20 corners per team (range 1-68). 22 teams have at least 20 corners, and 13 have at least 30. The most corners belong to Spain (68), Denmark (60), Switzerland (56), England (54) and France (53).

- For per-team distributions, shrink each team's rates toward the overall rate (for example a Beta prior centred on 0.317). Show the raw count next to every team figure.
- Pick dossier opponents from teams with 30 or more corners.
- Tournament teams play only 3 to 7 matches. For defensible team comparisons, the professor recommends a full league season, for example the 2015/16 Premier League, which has no 360 data.
  - Adding one is a team decision.
  - Do not commit its raw JSON to GitHub, because the files are large.

### Clustering plan

- **Features.** One-hot `corner_side`, `delivery_type`, `pass_height` and `target_zone`, plus standardized `pass_length`, `end_x` and `end_y`. On the 360 subset, add the visible-player counts. Never include outcome columns.
- **Setup features (360).** Visible attackers and defenders per box zone (six-yard box, penalty spot, far post, edge), using only frames whose visible area covers the box.
- **Data.** Delivery-only clustering can use all 1,030 corners. 360 clustering uses only the 534 corners with `passes_filter = 1`.
- **Method.** K-Means as the main method. Use Gower distance with hierarchical clustering or PAM as a robustness check.
- **Choosing k.** Try k = 2-10. Use silhouette (primary), Calinski-Harabasz, Davies-Bouldin and the elbow plot. Add bootstrap stability (adjusted Rand index across resamples), and require clusters to be tactically readable.
- **After clustering.** Attach shot rates per cluster, with intervals.

### 360 visible-area filter

A corner is used for 360 features only if its freeze frame exists and the `visible_area` polygon covers at least **80%** of the attacking penalty area (x >= 102, 18 <= y <= 62).

- 558 of 1,030 corners have a frame, and 534 pass the filter.
- Counts include visible players only. Unseen players are unknown, not absent.
- For sensitivity, the 90% threshold keeps 388 corners (see `outputs/three_sixty_report.md`).

### Known limitations to carry forward

- About 52% of corners have usable 360 data, so any 360 result applies to that subset.
- A defence foul in the box is labelled `shot = 0`. Penalties are flagged in `penalty_awarded` (2 cases).
- The 15 s / 10-action window is a modelling choice. The shot rate moves from 30.5% at 10 s to 35.3% at 60 s.
- StatsBomb sometimes keeps the possession number through a brief opponent touch, so such a sequence continues.
- The audit cross-check is automated. The manual review in `outputs/manual_audit.csv` still needs to be filled in.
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
audit_corners.py               100-sequence audit against raw events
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
| `match_split.csv` | match -> train / validation / test |
| `model_dataset.csv` | corners + labels + split, ready for Phase 2 |
| `baseline_metrics.csv`, `baseline_report.md` | baseline results |
| `model_features.csv`, `leakage_check.md` | leakage-safe modelling table and the checks behind it |
| `corner_360_features.csv`, `three_sixty_report.md` | 360 coverage, visible player counts, filter flag |
| `manual_audit.csv` | manual audit form (never overwritten) |
| `descriptive_tables.md`, `team_corner_counts.csv` | rates with n and 95% CI; corners per team |

## Data source

[StatsBomb Open Data](https://github.com/statsbomb/open-data). Open Data contains selected matches, so counts describe this dataset, not full competitions. 360 frames show only players visible on the broadcast, so counts from them are lower bounds.
COMP5118 P6-a: Corner-Kick Analytics
Project Overview
This project uses StatsBomb Open Data to study corner kicks in football (soccer). The Phase 1 objective is to build a reliable dataset of corner-kick sequences that can later support descriptive analysis and prediction.

The initial prediction question is:

Does a corner kick lead to a shot?

Phase 1 focuses on data acquisition, sequence extraction, outcome labeling, and manual validation—not on building the final predictive model yet.

corner_project/
├── data/
├── outputs/
├── available_competitions.csv
├── check_data.py
├── choose_dataset.py
├── download_data.py
├── extract_corners.py
└── README.md

The exact folder names must match the paths used in the Python scripts. Keep competitions separate during downloading and verification so that the source of each match remains identifiable.

The outputs/ folder is intended for generated datasets, audit samples, and analysis results.
Data Source
The project uses StatsBomb Open Data, which provides selected football match data in JSON format.

Two kinds of data are relevant:
- Event data: chronological match events, including passes, shots, fouls, possession information, and other actions.
- 360 data: snapshots of player and pitch positioning for certain events in selected matches. Availability of a 360 file does not guarantee that every event or corner has a usable 360 snapshot.
  
The Open Data repository contains selected matches, not necessarily every match in an official competition season. Therefore, downloaded match counts should be reported as actual dataset coverage rather than official competition totals.
Scripts and Their Responsibilities
1. choose_dataset.py
  Purpose: Help identify available StatsBomb competitions and seasons.
What it does:
  1. Retrieves the StatsBomb Open Data competition information.
  2. Displays competition and season information.
  3. Helps identify the competition ID and season ID needed by the downloader.
  Output: Competition/season information for selecting datasets.

Important note: The competition listing alone does not establish how many match event files or usable 360 snapshots are available. Those counts must be checked separately.

2. available_competitions.csv
- Purpose: Store competition information obtained during dataset selection.

- What it contains: Competition and season metadata, such as IDs, names, countries, and available 360-related metadata when supplied by the source.

- Use: Reference this file when selecting competition and season IDs for downloading.


3. download_data.py
Purpose: Download match data for a selected competition and season.

General workflow:
1. Ask for a competition ID and season ID.
2. Retrieve the match list for that competition/season.
3. Download each available match event JSON.
4. Attempt to download the corresponding 360 JSON.
5. Save downloaded files into local data folders.
Expected data products:
- One event JSON file per downloaded match.
- A 360 JSON file for matches where the corresponding file is available.
Important note: The script's actual destination folders determine where check_data.py must look. Confirm these paths before assuming that a download failed.


4. check_data.py
Purpose: Verify that downloaded data files exist locally.

What it is intended to do:
1. Locate the event-data folders.
2. Count event JSON files.
3. Locate the 360-data folders.
4. Count 360 JSON files.
5. Display a summary and warnings if files are missing.
Expected output: A download summary showing the number of event and 360 files for each competition.

Troubleshooting: If it reports zero files, check:
- The current working directory.
- The exact folder names.
- Whether the JSON files are nested one level deeper.
- Whether the script paths match the downloader's save paths.
A zero count does not necessarily mean that the files were not downloaded.


5. extract_corners.py
Purpose: Create an initial dataset of corner-kick sequences from event JSON files.

Initial extraction logic:
1. Read match event JSON files.
2. Identify corner kicks using pass events whose pass type is Corner.
3. Record the corner's match, period, timestamp, team, and location.
4. Examine subsequent events to reconstruct the attacking sequence.
5. Stop the sequence according to the initial terminal-event and safety-cutoff rules.
6. Assign an outcome and terminal reason.
7. Write a corner-level dataset and an event-level audit file.
Initial sequence-ending rules:
- Shot: Stop at the first shot event, including a goal, saved shot, blocked shot, or off-target shot.
- Foul: Stop when a foul terminates the attacking sequence.
- Offside: Stop when an offside event terminates the sequence.
- Restart: Stop at a relevant restart, such as a goal kick, throw-in, free kick, or another corner.
- Possession loss: Stop when the defending team gains possession, subject to verification of the event fields used.
- Safety cutoff: Stop after 15 seconds of game time or 10 subsequent events, whichever comes first.
- No clear terminal outcome: Use this when the safety cutoff is reached without a clear terminal event.
Expected output files:
- outputs/corner_sequences.csv — one row per extracted corner sequence.
- outputs/sequence_events_audit.csv — event-level records used to inspect reconstructed sequences.
Important limitation: This is an initial implementation and must be tested against raw event JSON before it is treated as a validated extraction method. In particular, possession-loss detection, restart detection, event ordering, and cutoff handling require manual checks.


6. audit_corners.py (planned/next script)
Purpose: Support manual validation of extracted corner sequences.

Expected workflow:
1. Randomly select up to 100 extracted sequences.
2. Create a review file containing the selected sequences.
3. Add fields for the manually verified outcome, correctness, and notes.
4. Compare each sequence against the original match event JSON.
5. Record disagreements and correct the extraction logic.
Expected output:
- outputs/audit_sample_100.csv
The audit should verify both the events included in the sequence and the assigned terminal outcome.
Phase 1 Deliverables
The intended Phase 1 deliverables are:
1. A documented and reproducible dataset selection.
2. Downloaded and verified match event files.
3. A corner-level dataset with one row per corner.
4. An event-level sequence audit file.
5. Explicit terminal-outcome labels.
6. A manually audited sample of at least 100 sequences, where the dataset contains enough sequences.
7. A cleaned and finalized dataset suitable for descriptive analysis and modelling.
8. A documented baseline for the prediction question.
Prediction target
The initial binary target is:

Will this corner sequence produce a shot?

Proposed mapping:
Sequence outcome	Binary target
Goal	1
Shot without goal	1
No shot / possession loss	0
Ball out without shot	0
Foul or offside without shot	0
No clear terminal outcome before cutoff	Review; define treatment explicitly


The last category should not automatically be treated as a definite no-shot outcome without documenting the decision. It may be excluded from the initial binary analysis or handled according to a clearly stated rule.
Baseline and Evaluation Plan
Baseline calculations should be performed after sequence extraction, outcome labeling, and validation.

Recommended process:
1. Finalize the extracted corner dataset.
2. Split matches into training, validation, and test groups so that corners from the same match do not leak across splits.
3. Calculate baseline values using training data only.
4. Compare a simple baseline against a logistic regression model.
5. Evaluate final performance on held-out test matches.
Possible baselines:
- Majority-class baseline: always predict the most frequent outcome.
- Training-set shot-rate baseline: predict the training-set probability of a corner producing a shot.
Possible evaluation metrics include log loss, Brier score, and suitable classification metrics. The choice should be documented before reporting final results.


Current Progress
Based on the current project files and work completed:
- [x] Created project folders (data/ and outputs/).
- [x] Created competition-selection script.
- [x] Saved competition information to CSV.
- [x] Created data-download script.
- [x] Downloaded an initial competition dataset (La Liga 2020/21 was previously downloaded; reported coverage was 35 match event files and 35 360 files).
- [x] Created a data-checking script.
- [x] Created an initial corner-extraction script.
- [ ] Confirm folder paths and verify all selected competition files.
- [ ] Run and inspect the extraction output.
- [ ] Validate extracted sequences against raw events.
- [ ] Complete the manual audit.
- [ ] Correct and finalize the extraction logic.
- [ ] Finalize the clean corner dataset.
- [ ] Establish the baseline and document the evaluation split.


Immediate Next Steps
1. Inspect the contents of data/ and confirm the exact event/360 folder paths.
2. Update check_data.py to match those paths and run it.
3. Open extract_corners.py and confirm its input paths match the data folders.
4. Run the extraction script.
5. Inspect the first few rows of outputs/corner_sequences.csv.
6. Compare several extracted sequences with their original match event JSON.
7. Refine the extraction logic before running the 100-sequence audit.
