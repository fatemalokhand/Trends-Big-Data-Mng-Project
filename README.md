# P6-a: Set-piece mining on open data (corner kicks)

COMP 4900H, Project 6: Set-Piece Intelligence. Sub-project P6-a uses StatsBomb Open Data to study corner kicks.

> **Question.** Does a corner kick lead to a shot by the attacking team, and what can be known about it at the moment of delivery?

Results at a glance (final Phase 1 and Phase 2 feedback revisions are in progress):

| Phase | What it does | Main result |
|---|---|---|
| 1. Extraction, audit, baseline | Extracts every corner and the sequence after it, labels shots, audits the labels by hand | 1,030 corners, 32.6% lead to a shot. Fresh audit: 50/50 correct. Baseline log loss 0.650, Brier 0.229 |
| 2. Descriptive and team analysis | Shot rates by delivery and context, team delivery preferences | Outswingers beat inswingers (39.3% vs 29.8%; OR 1.52, p = 0.007). Teams differ clearly in delivery choice |
| 3. 360 spatial positioning | Zone counts, descriptive clustering and continuous PCA analysis | A main positioning continuum; 95.71% median-split agreement; no detectable shot association (OR 1.005 per SD, 95% CI 0.812–1.245) |
| 4. Outcome prediction | Logistic regression at the moment of delivery vs a base-rate model | Trained on the Premier League season: clearly better than the base rate, but small (1.3% / 1.7% skill, ROC-AUC 0.590); no detectable gain from 360 counts |
| 5. Tournament profiles | Retrospective one-page profiles | Spain (Euro 2020), Argentina and France (World Cup 2022, including the final) |

## Contents

- [Data](#data)
- [How to run](#how-to-run)
- [Phase 1: Corner extraction, audit and baseline](#phase-1-corner-extraction-audit-and-baseline)
- [Phase 2: Descriptive and team analysis](#phase-2-descriptive-and-team-analysis)
- [Phase 3: 360 setups, clustering and outcomes](#phase-3-360-setups-clustering-and-outcomes)
- [Phase 4: Outcome prediction](#phase-4-outcome-prediction)
- [Phase 5: Team tournament profiles](#phase-5-team-tournament-profiles)
- [Response to feedback](#response-to-feedback)
- [Limitations](#limitations)
- [Repository layout](#repository-layout)

Detailed write-ups per phase: [README_phase1.md](README_phase1.md) and [METHODOLOGY.md](METHODOLOGY.md) (Phase 1), [README_fatema_work.md](README_fatema_work.md) (Phase 2), [PHASE3_README.md](PHASE3_README.md), [phase4_readme.md](outputs/phase4/phase4_readme.md), [PHASE5_README.md](PHASE5_README.md).

## Data

[StatsBomb Open Data](https://github.com/statsbomb/open-data):

| Competition | Matches | Corners | Events | 360 freeze frames |
|---|---:|---:|---|---|
| Euro 2020 | 51 | 461 | Yes | Yes |
| World Cup 2022 | 64 | 571 | Yes | Yes |
| Premier League 2015/16 | 380 | 4,107 | Yes | No (used for full-season team analysis and external model training) |

Open Data contains selected matches, so counts describe this dataset, not full competitions. 360 frames are static snapshots at the moment of the kick and show only players visible on the broadcast, so counts from them are lower bounds.

**Target.** `shot = 1` if the attacking team takes at least one shot within the corner sequence, else `0`. The sequence runs until the first possession change, stoppage, new set piece, end of period or 15 seconds. Goals count as shots. Two direct corner shots are kept as a separate category and excluded.

## How to run

Python 3.10+, from the repository root.

```
python -m pip install -r requirements.txt
python main.py                   # runs Phases 1-5 in order (about 3 minutes)
```

The StatsBomb data is already committed in `data/`, so no download is needed. To fetch it again from StatsBomb, use `python download_data.py` (choose Euro 2020 and World Cup 2022) and `python download_premier_league.py`.

| Command | Effect |
|---|---|
| `python main.py` | run every phase |
| `python main.py --phase 4` | run one phase |
| `python main.py --from 3` | run Phase 3 and everything after it |
| `python main.py --list` | list the steps without running them |

`P6a_full_pipeline.ipynb` provides a phase-by-phase walkthrough with tables and figures. Use `main.py` for the current execution sequence. Every script uses fixed seeds, so reruns give the same results (Phase 4 cross-validation can differ in the third or fourth decimal across scikit-learn versions).

`main.py` never overwrites the completed audit files; it runs `audit_fresh.py score`, not `make`.

---

## Phase 1: Corner extraction, audit and baseline

**Extraction.** 115 matches, 1,032 corners: 1,030 corner passes and 2 direct corner shots. 336 of the 1,030 passes (**32.6%**, 95% CI 29.8% to 35.5%) produce an attacking shot, and 30 produce a goal (2 of them own goals).

**Sensitivity to the time cap:**

| Window | 10 s | 15 s (primary) | 20 s | 60 s |
|---|---:|---:|---:|---:|
| Shot rate | 30.5% | 32.6% | 33.1% | 35.1% |

**Audit.** A manual review of 100 corners against the raw JSON found that **75 of 100 original extractions were wrong**:

| Error | Cases |
|---|---:|
| Stopped too early after the first shot | 31 |
| Stopped too early by the event-count cutoff | 23 |
| Missed shot | 10 |
| Continued past the 15 s cap | 10 |
| Missed goal | 1 |
| Correct | 25 |

After the fixes:

| Check | Corners | Agreement |
|---|---:|---|
| Same 100 corners (regression check, not independent) | 100 | 100/100 |
| Hard-case addendum (corners winning corners, penalties, own goals, short corners, fouls) | 37 | 37/37, 0 errors |
| **Fresh random sample, never used in the fixes (reported accuracy)** | 50 | **50/50 (95% CI 92.9% to 100%)** |
| Second reviewer on the fresh sample | 25 | 24/25; inter-reviewer kappa 0.93 on first contact |

**First contact** is the first on-ball action after the kick by either team: attack 597 (46.1% lead to a shot), defence 397 (15.4%), none 36. It happens after the kick, so it is descriptive only and never a model input.

**Split and baseline.** Matches, not corners, are split 70/15/15 within each competition (seed 42). The baseline predicts the training shot rate (0.3226) for every corner.

| Test set | Corners | Shot rate | Log loss | Brier | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Random-split test matches | 145 | 35.2% | 0.650 | 0.229 | 0.50 |
| World Cup 2022 (trained on Euro 2020) | 569 | 30.1% | 0.619 | 0.213 | 0.50 |

**Leakage.** Post-kick fields (pass outcome, recipient, first contact, sequence length, outcome) are removed from `outputs/model_features.csv`, and `baseline.py` stops if any appear (`outputs/leakage_check.md`).

**360 availability.** 560 corners (54.3%) have a freeze frame; 536 have at least 80% of the penalty area visible.

Outputs: `outputs/validation_report.md`, `audit_report.md`, `audit_fresh_report.md`, `baseline_report.md`, `three_sixty_report.md`, `model_dataset.csv`, `model_features.csv`.

## Phase 2: Descriptive and team analysis

All rates are associations, not causal effects. Every rate has its n and a 95% Wilson CI in `outputs/descriptive_tables.md`.

**Shot rate by delivery type** (one merged variable; the 192 ground passes are the 192 short corners):

| Delivery type | Corners | Share | Shots | Shot rate | 95% CI |
|---|---:|---:|---:|---:|---|
| Outswinging | 379 | 36.8% | 149 | 39.3% | 34.5% to 44.3% |
| Straight | 33 | 3.2% | 12 | 36.4% | 22.2% to 53.4% |
| Inswinging | 426 | 41.4% | 127 | 29.8% | 25.7% to 34.3% |
| Short | 192 | 18.6% | 48 | 25.0% | 19.4% to 31.6% |

**Outswinging vs inswinging.** Logistic regression with match-clustered standard errors, controlling for competition and score state (805 corners, 115 matches): odds ratio **1.52** (95% CI 1.12 to 2.08, p = 0.007).

**Other contrasts.** Euro 2020 35.8% vs World Cup 2022 30.1%; right side 35.2% vs left 30.2%. By where the ball ended, the penalty spot area had the highest rate among large groups (42.5%, n = 426); this is descriptive only, because the end location is known only after the kick.

**Team delivery preferences.** Teams are counted per tournament (56 team-tournaments, at most 47 corners each). Per-team shot rates are too noisy to compare, so team differences are tested on delivery choice. Chi-square tests with Monte Carlo p-values and Holm correction, teams with at least 20 corners:

| Competition | Variable | Teams | Cramér's V | Holm-adjusted p | Differs |
|---|---|---:|---:|---:|---|
| World Cup 2022 | Delivery type | 14 | 0.33 | < 0.001 | Yes |
| World Cup 2022 | Target zone | 14 | 0.28 | < 0.001 | Yes |
| Euro 2020 | Delivery type | 11 | 0.24 | 0.009 | Yes |
| Euro 2020 | Target zone | 11 | 0.19 | 0.31 | No |

**Premier League 2015/16 (full season).** 4,107 corners, overall shot rate 31.7%. Team shot rates range from 22.6% (Chelsea) to 40.8% (Leicester City). Teams differ in delivery type (Cramér's V 0.24, p < 0.001) and target zone (V 0.15, p < 0.001).

Outputs: `outputs/descriptive_tables.md`, `team_corner_counts.csv`, `outputs/international_team_analysis/`, `outputs/premier_league_2015_2016/team_analysis/`, `outputs/figures/`.

## Phase 3: 360 setups, clustering and outcomes

**Features.** From the 360 freeze frames, visible attackers and defenders are counted in six penalty-box zones: Z1 close near side, Z2 close central, Z3 close far side, Z4 deep near side, Z5 deep central, Z6 deep far side. Z3 and Z6 are often outside the camera view, so clustering uses Z1, Z2, Z4 and Z5 on the corners where each is at least 95% visible.

**Sample flow:** 1,032 detected corners → 1,030 pass-type corners → 558 with available freeze frames → 534 with at least 80% overall penalty-area visibility → **513** with at least 95% visibility in each selected zone (111 matches).

**Spatial positioning continuum.** PCA on the eight standardized attacker and defender counts identifies a principal positioning axis explaining 35.64% of feature variance. Positive PC1 scores correspond to deeper central positioning (Z5), while negative scores correspond to positioning closer to goal (Z2). The histogram has a broad central peak without a clear gap. A median split agrees with the original K-means assignments for 491 of 513 corners (95.71%). The groups are therefore retained as descriptive partitions of a continuum, not distinct natural tactical configurations.

![PC1 distribution](outputs/phase3/continuum/pc1_histogram.png)

**Continuous outcome analysis.** Logistic regression controlling for competition, delivery type and score state, with match-clustered standard errors (513 corners, 111 matches), gives an adjusted odds ratio of **1.0053 per standard deviation of PC1** (95% CI 0.8119–1.2448, p = 0.9610). No association is detectable, but the interval does not exclude potentially meaningful associations.

**Descriptive spatial groups** (K-means on raw counts, k = 2, silhouette 0.35):

| Cluster | Corners | Attackers Z2 | Attackers Z5 | Defenders Z2 | Shot rate | 95% CI |
|---|---:|---:|---:|---:|---:|---|
| Deep central | 252 | 1.0 | 3.6 | 4.5 | 31.3% | 25.9% to 37.3% |
| Goal-side central | 261 | 3.1 | 1.8 | 7.0 | 31.0% | 25.7% to 36.9% |

**Stability.** Identical across seeds (ARI 1.00); mean ARI 0.99 across match subsamples and on held-out corners. Stability establishes reproducibility of the partition, not natural separation.

**Binary group outcome sensitivity.** Difference 0.3 percentage points (Fisher p = 1.0). Adjusted for competition, delivery type and score state, with match-clustered errors: odds ratio 1.02 (95% CI 0.68 to 1.55, p = 0.91). Using the observed Deep central shot rate as a fixed reference, that interval corresponds to illustrative shot-rate differences of roughly −8 to +10 percentage points. These are not estimated marginal or causal effects; meaningful associations cannot be excluded.

**Setup × delivery routines:**

| Setup | Delivery | Corners | Shot rate | 95% CI |
|---|---|---:|---:|---|
| Deep central | Inswinging | 93 | 30.1% | 21.7% to 40.1% |
| Deep central | Outswinging | 121 | 34.7% | 26.8% to 43.5% |
| Goal-side central | Inswinging | 142 | 27.5% | 20.8% to 35.3% |
| Goal-side central | Outswinging | 93 | 36.6% | 27.5% to 46.7% |

These routine comparisons are descriptive, not a formal interaction test. Wilson intervals and exploratory Fisher and chi-square tests do not account for within-match dependence.

**Selection bias.** Short corners are underrepresented primarily because of missing freeze frames rather than subsequent visibility filtering.

| Selection stage | Short corners | Other deliveries |
|---|---:|---:|
| All pass-type corners | 192 | 838 |
| Freeze frames available | 52 | 506 |
| Overall visibility eligible | 48 | 486 |
| Final spatially eligible | 46 | 467 |
| Freeze-frame availability | 27.08% | 60.38% |
| Retention given an available frame | 88.46% | 92.29% |
| Overall retention | 23.96% | 55.73% |

Missing freeze frames account for 140 of 146 excluded short corners (95.89%). Delivery type is associated with inclusion (exploratory chi-square p < 0.001, Cramér's V = 0.248). The underlying reason for lower freeze-frame availability is unverified. Spatial findings are conditional on availability and visibility eligibility.

![Stage-specific retention](outputs/phase3/selection_bias/stage_retention_rates.png)

**Sensitivity.** Full-box clustering on the 90 corners with all six zones visible is less stable (mean subsample ARI 0.80) and also shows no clear outcome difference.

**Team-tournament analysis.** All 55 team-tournament combinations are retained in the tables; 22 with at least 10 eligible corners are visualized.

Details: [PHASE3_README.md](PHASE3_README.md).

Outputs: `outputs/phase3/` (`clustering/`, `continuum/`, `outcomes/`, `outcome_sensitivity/`, `selection_bias/`, `visualizations/`).

## Phase 4: Outcome prediction

Prediction is made **at the moment of delivery**. Details: [phase4_readme.md](outputs/phase4/phase4_readme.md).

**Models.**
- **Base rate:** the training shot rate for every corner (the benchmark).
- **Delivery:** delivery type, pass height, corner side, body part, score state, competition, minute.
- **Delivery + spatial:** Delivery plus attacker and defender counts in Z1, Z2, Z4 and Z5.
- **Delivery + destination:** Delivery plus end location, pass length and angle (sensitivity check only).

First contact, target zone, end location, pass length and angle, pass outcome and recipient are excluded from the main models, because they are known only after the kick.

**Evaluation.**
- L2 logistic regression. One-hot encoding, scaling and the choice of C (grid 0.001 to 100, four-fold grouped CV on log loss) are fitted inside each training fold only; the chosen C is saved.
- Five-fold match-grouped cross-validation, repeated ten times with a different match assignment each time; predictions averaged over repeats. All models use the same corners and folds.
- Three holdouts for the delivery model: group stage → knockouts; Euro 2020 → World Cup 2022; Premier League 2015/16 (4,107 corners) → all 1,030 tournament corners. Competition is dropped in the last two.
- Paired differences in log loss and Brier score with match-bootstrap 95% intervals (2,000 resamples); an improvement is clear only when both intervals are below zero. Skill scores (1 − model ÷ base rate) and ROC-AUC with bootstrap intervals for every evaluation; in CV, AUC is computed within each fold and averaged.

**Results.** Differences are first model minus second; negative differences and positive skill mean the first model is better.

| Evaluation | Comparison | Log loss diff [95% CI] | Brier diff [95% CI] | Skill: log loss / Brier | ROC-AUC [95% CI] | Clear |
|---|---|---|---|---|---|---|
| **Premier League → tournaments (n = 1,030)** | Delivery − base rate | −0.0085 [−0.0138, −0.0035] | −0.0037 [−0.0060, −0.0016] | 1.35% / 1.67% | 0.590 [0.554, 0.626] | **Yes** |
| All corners, CV (n = 1,030) | Delivery − base rate | −0.0061 [−0.0133, 0.0016] | −0.0027 [−0.0058, 0.0007] | 0.96% / 1.21% | 0.574 [0.540, 0.604] | No |
| 360 subset, CV (n = 513) | Delivery − base rate | +0.0014 [−0.0006, 0.0037] | +0.0006 [−0.0003, 0.0016] | −0.23% / −0.28% | 0.508 [0.466, 0.553] | No |
| 360 subset, CV (n = 513) | Delivery + spatial − base rate | +0.0017 [−0.0004, 0.0037] | +0.0007 [−0.0001, 0.0016] | −0.27% / −0.35% | 0.500 [0.463, 0.538] | No |
| 360 subset, CV (n = 513) | Delivery + spatial − Delivery | +0.0003 [−0.0019, 0.0025] | +0.0001 [−0.0008, 0.0011] | — | — | No |
| Group stage → knockouts (n = 289) | Delivery − base rate | −0.0086 [−0.0154, −0.0011] | −0.0037 [−0.0068, −0.0003] | 1.38% / 1.73% | 0.597 [0.532, 0.658] | Yes |
| Euro 2020 → World Cup 2022 (n = 569) | Delivery − base rate | −0.0035 [−0.0082, 0.0009] | −0.0016 [−0.0037, 0.0005] | 0.57% / 0.73% | 0.574 [0.526, 0.625] | No |
| Sensitivity, CV (n = 1,030) | Delivery + destination − Delivery | +0.0003 [−0.0031, 0.0034] | +0.0003 [−0.0012, 0.0016] | — | 0.580 [0.548, 0.612] | No |

**360 subset.** Tuning chose the strongest regularisation (C = 0.001) in 31 of 50 fits for Delivery and 39 of 50 for Delivery + spatial, shrinking both to the base rate. The result is "no detectable gain" from player positioning: 513 corners are too few for this model to learn from.

**Calibration.** Trained on the Premier League, predictions range from about 0.27 to 0.37 and lie close to the observed rates. On the World Cup holdout the model over-predicts, because Euro 2020 had a higher shot rate (35.8% vs 30.1%).

**Conclusion.** Delivery information carries a small but real signal: with a full league season for training, the delivery model is clearly better than the base rate, by about 1–2%. Predictions stay close to the base rate of about one in three, so the model can rank corners but not give confident predictions for individual corners. Most of what decides a corner happens after the kick. Euro 2024 was not added.

Outputs: `outputs/phase4/summary.csv`, `chosen_c.csv`, five `calibration_*.png` plots, `outcome_by_split.csv`, `terminal_reason_by_split.csv`. The first version (single test split) is kept in `outputs/phase4_old/` for reference.

## Phase 5: Team tournament profiles

Retrospective one-page profiles for three selected team-tournaments, each with delivery mix, recorded target zones, descriptive spatial groups and outcomes. Binary outcome rates include sample sizes and 95% Wilson confidence intervals.

| Team | Competition | Corners | Most used delivery | Most common target | Main spatial group (360 corners) | Shot rate | Goals |
|---|---|---:|---|---|---|---:|---:|
| Spain | Euro 2020 | 47 | Even: inswinging 16, outswinging 16, short 15 | Penalty spot area (36%) | Even split (13 / 13 of 26) | 29.8% | 3 |
| Argentina | World Cup 2022 | 38 | Outswinging (45%) | Penalty spot / outside box (32% each) | Goal-side central (9 of 14) | 31.6% | 1 |
| France | World Cup 2022 | 38 | Inswinging (47%) | Penalty spot area (53%) | Deep central (10 of 14) | 50.0% | 2 |

Each profile covers the full tournament campaign. Argentina and France include the 2022 World Cup final; these are retrospective summaries, not pre-final scouting reports. Spatial groups approximate a median split of the positioning continuum and describe observed positioning, not distinct tactical configurations or evidence of effectiveness. Incomplete spatial coverage, missing freeze frames, small samples and within-match dependence limit inference.

**Tournament profiles:** [Spain — Euro 2020](outputs/phase5/dossiers/spain_euro_2020.pdf), [Argentina — World Cup 2022](outputs/phase5/dossiers/argentina_world_cup_2022.pdf), [France — World Cup 2022](outputs/phase5/dossiers/france_world_cup_2022.pdf).

Details: [PHASE5_README.md](PHASE5_README.md).

Outputs: `outputs/phase5/dossiers/*.pdf`, `outputs/phase5/team_*.csv`, `outputs/phase5/visualizations/`.

---

## Response to feedback

| Feedback point | How it is handled |
|---|---|
| Keep the 75/100 audit finding | Kept (Phase 1 audit table) |
| Independent accuracy estimate | Part B (37 hard cases, 0 errors); fresh random sample of 50, 50/50; second reviewer on 25, kappa 0.93 |
| Merge delivery type and technique | One `delivery_type` variable |
| Use team-tournament | Team counts, delivery tests and profiles are per team per tournament |
| First contact as first on-ball action, descriptive only | Redefined; never a predictor; same for target zone |
| Test outswinging vs inswinging | Match-clustered logistic regression: OR 1.52 (1.12 to 2.08) |
| Test team delivery mix | Chi-square by team-tournament, teams with ≥ 20 corners |
| Compare corners with and without 360 frames | `outputs/phase3/selection_bias/` |
| Quantify uncertainty in the group comparison | Illustrative −8 to +10 percentage points at a fixed reference probability; meaningful associations remain possible |
| Setup × delivery routines | Four combinations with intervals |
| Predict at the moment of delivery; exclude post-kick fields | Phase 4 models |
| Repeated grouped CV with paired differences vs base rate | Phase 4 evaluation |
| Euro 2024 (optional) | Not added; unseen-data tests via Euro 2020 → World Cup 2022 and Premier League → tournaments |
| Use the Premier League corners for Phase 4; skill scores and AUC intervals | Premier League → tournaments holdout; added to `summary.csv` |
| 360 result: report chosen C, "no detectable gain" | `chosen_c.csv`; wording changed |
| Interpret spatial clustering as a continuum | Standardized PC1 explains 35.64% of variance; median split agrees with 95.71% of K-means assignments |
| Test positioning continuously | Match-clustered regression: OR 1.0053 per SD (95% CI 0.8119–1.2448) |
| Separate missing frames from visibility exclusions | Missing frames account for 95.89% of excluded short corners |
| Interpret clustering stability cautiously | Reproducible descriptive partitions, not evidence of natural separation |
| Rename scouting reports to tournament profiles | Retrospective profiles for Spain, Argentina and France |
| Clarify inclusion of the final | Explicitly stated in Argentina and France profiles |

Earlier feedback (Dec 1) is answered in [README_phase1.md](README_phase1.md).

## Limitations

- Open Data covers two tournaments (115 matches), so team samples are small (at most 47 corners) and results are associations, not causes.
- About half of tournament corners have usable 360 data. Short corners are disproportionately excluded primarily because of missing freeze frames; spatial results are conditional on availability and visibility.
- Reproducible spatial groups approximate a median split of a continuum, rather than demonstrating naturally distinct tactical configurations.
- 360 frames are single snapshots: they show where players stand at the kick, not their runs.
- The 15 s cap is a modelling choice; the shot rate moves from 30.5% at 10 s to 35.1% at 60 s.
- A defensive foul in the box is labelled `shot = 0`; penalties are flagged in `penalty_awarded`.

## Repository layout

```
main.py                         runs Phases 1-5
P6a_full_pipeline.ipynb         same, phase by phase, with results
requirements.txt

download_data.py, download_premier_league.py, choosedataset.py, check_data.py      data

extract_corners.py, audit_corners.py, audit_fresh.py,                               Phase 1
extract_delivery_features.py, validate_delivery_features.py,
verify_completed_corners.py, baseline.py, three_sixty.py

descriptives.py, team_analysis.py, international_team_tournament_analysis.py,      Phase 2
extract_premier_league_corners.py, premier_league_team_analysis.py,
visualizations.py, outswing_inswing_regression.py

extract_360_positions.py, setup_features.py, cluster_setups.py,                     Phase 3
cluster_stability.py, visualize_clusters.py, cluster_outcomes.py,
full_box_outcomes.py, analyze_360_selection.py, analyze_corner_routines.py,
interpret_cluster_effect.py, analyze_setup_continuum.py

phase4_modelling.py                                                                 Phase 4

generate_team_dossiers.py, visualize_team_dossiers.py                               Phase 5

data/        raw StatsBomb JSON (events, 360 frames, match lists)
outputs/     everything generated by the scripts
```
