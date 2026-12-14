# COMP 4900H — P6-a: Corner-Kick Analytics

This project uses StatsBomb Open Data to study corner-kick delivery, setup and outcomes. The primary outcome question is:

> Does a corner kick lead to a shot by the attacking team?

The project is scoped to P6-a. Runs, marking schemes and defensive optimization belong to P6-b/P6-c and are outside this repository's current scope.

For extraction rules and definitions, see [METHODOLOGY.md](METHODOLOGY.md). For Phase 1 validation evidence, see [EXIT_CRITERIA.md](EXIT_CRITERIA.md).

---

## Current project status

### Phase 1 — Data collection, extraction and validation

**Completed.** The current validated dataset contains 115 matches (64 World Cup 2022 and 51 Euro 2020), 1,032 corner events, 1,030 eligible corner passes and 2 direct corner shots recorded separately.

- 336/1,030 eligible corners lead to an attacking shot: 32.6% (95% Wilson CI: 29.8%–35.5%).
- 30 goals are recorded, including 2 own goals.
- The 100-corner manual audit agreed with the corrected extractor on all 100 reviewed cases. A further 37 hard cases were also manually checked; the methodology records 0/37 errors. In total, 137 sequences were checked against raw event data.
- Baseline results are documented in `outputs/baseline_report.md` and `outputs/baseline_metrics.csv`.
- Leakage checks and the match-level and competition-level splits are documented in `outputs/leakage_check.md` and the modelling files.

See `EXIT_CRITERIA.md` and `METHODOLOGY.md` for details. The older introductory Phase 1 notes formerly appended to this README have been consolidated into the current instructions below.

### Phase 2 — Descriptive analysis and modelling

| Task | Status | Evidence / remaining work |
|---|---|---|
| Delivery frequencies | **Complete** | `descriptives.py` generates `outputs/descriptive_tables.md`. |
| Corner outcome analysis | **Complete** | Outcome rates are summarized with sample sizes and 95% Wilson intervals in the descriptive tables. |
| Team delivery/outcome summaries | **Partially complete** | `team_analysis.py` generates `outputs/team_analysis.csv` and `outputs/team_analysis.md`, including counts, raw rates, Wilson intervals and shrunken rates. Current tournament samples are not full-season team samples. |
| Visualizations and spatial heatmaps | **Complete** | `visualizations.py` generates the figures listed in the outputs table below. The end-location heatmap shows where the ball ended, not necessarily the intended target. |
| Sample size (`n`) beside reported rates | **Complete in generated descriptive/team outputs** | Check that any new tables and figures also show their denominators. |
| 95% confidence intervals for outcome rates | **Complete in generated descriptive/team outputs** | Wilson intervals are used for descriptive rates. New team comparisons must also show uncertainty. |
| Full-season team comparison dataset | **Not complete** | Add a full league season, then rerun team summaries. The project `available_competitions.csv` lists the 2015/16 Premier League (competition ID `2`, season ID `27`); no 360 availability is listed for that season. Confirm actual downloaded match coverage rather than assuming a complete official season. |
| Number of corners per team | **Complete for current tournament dataset** | `outputs/team_analysis.csv`, `outputs/team_analysis.md` and `outputs/team_corner_counts.csv` (where present) report team sample sizes. |
| K-means setup clustering | **Not yet confirmed complete** | The Phase 2/Phase 3 clustering work remains to be run, evaluated and interpreted. |
| Gower/hierarchical robustness check | **Not started / not confirmed** | Required as a robustness comparison to the primary K-means solution. |
| Outcome prediction model | **Not started / not confirmed** | Fit and evaluate the models described below. |
| Scouting-dossier skeleton and descriptive write-up | **Not started / not confirmed** | Prepare a reusable team dossier structure and evidence-based first write-up. |

**Important limitation:** the existing World Cup 2022 and Euro 2020 team samples are tournament samples, not full league seasons. Team counts and exploratory rates are useful descriptively, but should not be presented as robust full-season team rankings. Keep raw counts visible and use shrinkage for small-sample rates. The full-season data addition is a separate task from the 360 clustering subset.

### Phase 3 — Setup clustering workstream

Phase 3 setup clustering substantially overlaps with the clustering task already listed in Phase 2. Avoid implementing two separate, inconsistent clustering pipelines. Use one documented pipeline and carry its outputs into the Phase 3 deliverables.

| Phase 3 activity | Current status |
|---|---|
| Identify matches with usable StatsBomb 360 data | **Completed for the current WC22/Euro20 dataset** — see `outputs/three_sixty_report.md`. |
| Extract player positions from 360 snapshots | **Completed at the corner-level summary stage** — `three_sixty.py` joins freeze frames to corner events and counts visible players. Raw player coordinates are read from the snapshots; a separate per-player/per-zone feature table has not yet been created. |
| Select frames where visible area covers the penalty box | **Completed** — current threshold is at least 80% coverage of the attacking penalty area. |
| Divide the penalty box into tactical zones | **Not complete** — zone boundaries and definitions need to be documented and implemented. |
| Count attacking and defending players in each zone | **Not complete** — current script counts visible attackers/defenders in the penalty area overall, not by tactical zone. |
| Apply K-means clustering | **Not yet confirmed complete** — planned for delivery/setup features; outcome columns must not be clustering inputs. |
| Check cluster stability | **Not complete** — use bootstrap resampling and adjusted Rand index. |
| Interpret and visualize clusters | **Not complete** — cluster profiles and representative setup diagrams are required. |

---

## Dataset and key files

The core Phase 1/Phase 2 files are:

| File | Purpose | Important notes |
|---|---|---|
| `outputs/corners.csv` | One delivery record per corner | Includes delivery and end-location information. |
| `outputs/corner_sequences.csv` | One row per corner sequence | Contains sequence outcome and event-sequence details. |
| `outputs/model_dataset.csv` | Descriptive dataset | Contains post-kick/outcome fields; **do not use as model input**. |
| `outputs/model_features.csv` | Leakage-checked modelling table | Use this for outcome modelling. Join key: `corner_id`. |
| `outputs/corner_360_features.csv` | 360 availability, coverage and visible-player summaries | Join to the corner/model data by `corner_id`. |
| `outputs/sequence_events_audit.csv` | Events included in each reconstructed sequence | Use for sequence-level inspection. |
| `outputs/match_split.csv` | Match-to-split mapping | Splits are by match, not by individual corner. |
| `outputs/leakage_check.md` | Safe/unsafe feature audit | Read before feature engineering. |
| `outputs/three_sixty_report.md` | 360 availability and coverage filter report | Documents the 80% coverage threshold. |
| `outputs/validation_report.md` | Extraction counts and integrity checks | Phase 1 validation evidence. |
| `outputs/baseline_report.md`, `outputs/baseline_metrics.csv` | Baseline performance | Values to beat for the prediction models. |

### Current 360 coverage

The current report identifies 560 freeze frames among 1,032 corners. Of these, 536 meet the 80% penalty-area visibility threshold. The threshold sensitivity report shows 390 corners at 90% coverage.

The visible-area polygon is compared with the attacking penalty area (`x >= 102`, `18 <= y <= 62`) on the 120 × 80 StatsBomb pitch. Freeze-frame player counts describe **visible players only**. An unseen player is unknown, not absent. The 360 sample is a selected subset and should not be treated as a representative sample of all corners without qualification.

### Important feature/leakage rules

- Never include `shot`, `goal`, `first_contact`, sequence outcome, terminal reason, elapsed time, event count or other post-kick outcome information as clustering inputs or prediction features.
- For pre-kick prediction, use only information available before the delivery (for example, corner side, technique, pass height and match context).
- End-location features (`pass_length`, `pass_angle_m`, `end_x`, `end_y_m`, `target_zone`) describe where the ball ended. They are not known before the kick and must be reported as a separate, post-delivery model.
- Use `delivery_type_prekick` rather than a delivery-type field derived from the eventual landing point when constructing a pre-kick model.
- For 360-based clustering, use only rows with `passes_filter = 1`. Do not interpret low visible-player counts as proof that fewer players were present.
- Cluster first, then attach outcome rates (`shot`, etc.) for interpretation. Do not use the outcomes to form the clusters.

---

## Reproducing the current descriptive analysis

Run commands from the repository root, after the Phase 1 data and outputs have been generated. Use the same Python environment as the rest of the project.

```bash
python descriptives.py
python visualizations.py
python team_analysis.py
```

Expected generated outputs from the completed scripts:

| Script | Output |
|---|---|
| `descriptives.py` | `outputs/descriptive_tables.md`, `outputs/team_corner_counts.csv` |
| `visualizations.py` | `outputs/figures/delivery_frequencies.png`, `outputs/figures/shot_rate_by_delivery_type.png`, `outputs/figures/shot_rate_by_target_zone.png`, `outputs/figures/delivery_end_location_heatmap.png` |
| `team_analysis.py` | `outputs/team_analysis.csv`, `outputs/team_analysis.md` |

If a script is missing from the shared repository, add/commit it before asking another group member to run it. Generated outputs should be reproducible from the scripts; do not hand-edit CSV or report outputs. After each run, check that the expected files were created and inspect the report for errors or empty groups.

The original Phase 1/360 generation sequence is:

```bash
python check_data.py
python extract_corners.py
python audit_corners.py
python baseline.py
python three_sixty.py
```

Only rerun the Phase 1 scripts when the underlying source data or extraction logic changes. `three_sixty.py` requires Shapely (`shapely>=2.0`; see `requirements.txt`).

---

## Remaining Phase 2 work — implementation requirements

### 1. Full-season team comparison

Add one suitable full league season. The project competition index lists:

- Competition: Premier League
- Season: 2015/16
- Competition ID: `2`
- Season ID: `27`

The competition index does not guarantee that every official match is present. Download the available match list and event files, report the actual match coverage, and keep this season's data in a separate competition-specific folder. Do not overwrite or mix the existing WC22/Euro20 files.

Then:
1. Run the existing corner extraction/validation workflow on the added season, adapting paths/configuration so the existing data remains intact.
2. Count corners by attacking team and report each team's `n`.
3. Calculate delivery-category frequencies and corner outcome rates per team.
4. Report raw rates, shots/corners, and 95% Wilson intervals.
5. Apply the same Beta-prior-style shrinkage approach used by `team_analysis.py`, with the overall rate as the prior centre. Document the prior strength and show raw counts next to smoothed rates.
6. Compare delivery patterns and outcomes cautiously. Distinguish the league-season results from tournament results.
7. Regenerate the team tables and any team comparison charts; include sample sizes and intervals everywhere a rate is shown.

No 360 data is listed for this Premier League season in the supplied competition index. Do not assume it can be used in the 360 clustering analysis.

### 2. Setup clustering and robustness

Use the clustering plan below and the Phase 3 zone feature work. Keep the clustering inputs separate from the outcome columns.

- Delivery-only clustering can use all eligible corners in the current dataset.
- 360-based clustering must use only corners that pass the 80% visibility filter.
- Try K-means values `k = 2..10`.
- Report silhouette score (primary), Calinski–Harabasz, Davies–Bouldin and inertia/elbow results.
- Assess bootstrap stability with adjusted Rand index (ARI) across resamples.
- Add a Gower-distance hierarchical-clustering or PAM solution as a mixed-data robustness check.
- Profile each cluster using its delivery and setup characteristics. Only after assigning clusters, attach shot rates with `n` and 95% confidence intervals.
- Decide whether the clusters are tactically interpretable; do not choose `k` solely because it gives the highest numerical score.

### 3. Outcome prediction model

Use `outputs/model_features.csv` as the modelling table. Read `outputs/leakage_check.md` first.

Required comparisons:
1. Constant training-shot-rate baseline and majority-class baseline.
2. Pre-kick logistic regression using safe pre-kick delivery and context features.
3. The same model with end-location features added, clearly labelled as a post-delivery model rather than a pre-kick prediction.
4. On the 360-filtered subset, compare a delivery-only model against a delivery-plus-360 model using the same rows.

Recommended procedure:
- Use L2-regularized logistic regression as the primary model.
- Fit on training data, tune regularization using validation data, and evaluate on the test set only once.
- Preserve match-level splits. Also evaluate the held-out competition split (train Euro 2020, test World Cup 2022).
- Primary metrics: log loss and Brier score. Also report ROC AUC, balanced accuracy and calibration plots.
- Calculate 95% bootstrap confidence intervals by resampling matches, not individual corners.
- Do not use accuracy alone and do not calculate preprocessing statistics or encodings using validation/test data.

Baseline values to beat:

| Evaluation set | Baseline log loss | Baseline Brier |
|---|---:|---:|
| Random match-level test | 0.650 | 0.229 |
| Train Euro 2020, test World Cup 2022 | 0.619 | 0.213 |

A model should demonstrate improvement over the corresponding constant-rate baseline on both test schemes. Report uncertainty and calibration, not just a single metric.

### 4. Scouting-dossier skeleton and descriptive write-up

Create a reusable dossier template for a team selected from a sufficiently large sample. Include:
- dataset/competition scope and number of corners (`n`);
- delivery frequencies and preferred delivery patterns;
- outcome rates with confidence intervals and raw counts;
- setup-cluster frequencies and cluster descriptions, once clustering is complete;
- visualizations with clear captions and sample sizes;
- limitations, including tournament/league coverage and 360 visibility;
- practical scouting observations phrased as associations, not causal claims.

The first descriptive write-up should summarize what the data supports, distinguish robust findings from exploratory observations, and avoid claims that the current small tournament samples cannot justify.

---

## Phase 3 — Setup clustering checklist

Phase 3 is the detailed implementation of the setup-clustering workstream above. Suggested sequence:

1. Confirm which matches and corner events have usable 360 frames.
2. Join each corner event to its freeze frame using the event UUID / `corner_id` mapping already used in `three_sixty.py`.
3. Extract player coordinates and team-side indicators from each freeze frame.
4. Apply the existing 80% attacking-penalty-area visible-area filter before interpreting player counts.
5. Define and document non-overlapping tactical zones in the attacking penalty area (for example, six-yard area, near-post channel, central/penalty-spot area, far-post channel and edge-of-box area). Specify the exact coordinate boundaries and ensure each point is assigned consistently.
6. Count visible attacking and defending players per zone. Preserve keeper visibility as a separate indicator if useful. Do not infer unseen players.
7. Build the clustering feature table and keep `corner_id`, match/team metadata and outcome fields outside the feature matrix.
8. Run K-means for `k=2..10`, evaluate the metrics and bootstrap ARI stability, and perform a Gower/hierarchical or PAM robustness check.
9. Interpret and visualize the resulting clusters using zone counts, delivery characteristics and representative examples.
10. Attach cluster outcome rates only after clustering; report `n`, shots and confidence intervals.

The proposed zone names above are a starting design, not a fixed professor-approved partition. The group should agree on exact boundaries and record the rationale before calculating the zone features.

---

## Data source and limitations

Data source: [StatsBomb Open Data](https://github.com/statsbomb/open-data). Open Data contains selected matches and may not contain every match from a named competition or season. Always report the actual matches and events downloaded. StatsBomb 360 freeze frames show only visible players; unseen players are unknown, not absent.

All descriptive differences are observational associations. Delivery selection, team strength, opponent setup, match state and broadcast visibility can affect the observed rates and clusters. Do not interpret these analyses as causal effects.
