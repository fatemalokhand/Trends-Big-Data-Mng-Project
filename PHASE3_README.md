# Phase 3: Spatial Corner Setup Mining Using StatsBomb 360

## 1. Objective

The objective of Phase 3 is to characterize spatial positioning at corners using StatsBomb 360 freeze-frame data, assess whether positioning varies continuously or forms distinct groups, and investigate associations with delivery characteristics and subsequent outcomes.

The analysis addresses the following research questions:

- Does spatial positioning vary along a continuous axis or form distinct groups?
- How reproducible is the descriptive partition under alternative clustering configurations?
- Are spatial setups associated with different delivery techniques and target locations?
- Are certain spatial setups associated with higher shot production, goal production or expected goals?

## 2. Dataset

The spatial analysis uses StatsBomb Open Data from:

- UEFA Euro 2020
- FIFA World Cup 2022

The original tournament dataset contains 1,032 corners across 115 matches.

After identifying available StatsBomb 360 freeze frames, excluding direct corner shots and applying the initial 80% penalty-area visibility requirement, 534 corners were retained for spatial feature engineering.

The extracted spatial dataset contains 9,943 player observations, of which 8,040 are located within the defined penalty area.

## 3. Spatial Feature Engineering

Player coordinates were extracted from StatsBomb 360 freeze frames and normalized by mirroring right-sided corners to a consistent orientation.

The penalty area was divided into six equal-area spatial zones:

| Zone | Description |
|---|---|
| Z1 | Close near side |
| Z2 | Close central |
| Z3 | Close far side |
| Z4 | Deep near side |
| Z5 | Deep central |
| Z6 | Deep far side |

For each zone, the number of visible attackers and defenders was calculated.

This produced 12 numerical spatial features, together with six zone-level visibility measurements.

Player observations outside the nominal pitch boundaries were retained in the extracted dataset but excluded from penalty-area counts.

## 4. Visibility Filtering

StatsBomb 360 freeze frames do not necessarily capture the entire pitch. Consequently, an observed player count of zero does not always establish that a region is empty.

Zone-level visibility was calculated using the intersection between the visible-area polygon and each spatial zone.

Two clustering experiments were conducted:

| Configuration | Primary | Full-box sensitivity |
|---|---|---|
| Selected zones | Z1, Z2, Z4, Z5 | All six zones |
| Minimum visibility per selected zone | 95% | 80% |
| Numerical features | 8 | 12 |
| Eligible corners | 513 | 90 |
| Selected K | 2 | 2 |

The primary experiment was selected because it retained substantially more observations and demonstrated greater clustering stability.

## 5. Clustering Methodology

K-means clustering was applied to raw attacker and defender counts.

Candidate values of K from 2 to 8 were evaluated using:

- Within-cluster sum of squares (inertia)
- Silhouette score
- Davies–Bouldin index
- Minimum cluster size

The clustering configuration used a random state of 42 and 50 initializations.

Both experiments selected K = 2.

| Experiment | Silhouette score | Davies–Bouldin index |
|---|---:|---:|
| Primary | 0.3456 | 1.0914 |
| Full-box | 0.3300 | 1.1148 |

The silhouette scores provide limited evidence of distinct natural groups. The professor’s independent Gaussian benchmark (approximately 0.31–0.33 for a single blob with comparable covariance) is close to the primary score of 0.3456; this benchmark was not independently reproduced by the project team. The primary silhouette decreases as K increases. K-means is retained as a descriptive partition, not evidence of discrete tactical types.

## 6. Descriptive Spatial Groups

### Cluster 0: Deep Central Concentration

This cluster contains 252 corners, representing 49.12% of the primary dataset.

Attackers are concentrated predominantly in the deep central penalty-area zone, with an average of approximately 3.64 attackers in Z5 and 1.02 attackers in Z2.

### Cluster 1: Goal-Side Central Concentration

This cluster contains 261 corners, representing 50.88% of the primary dataset.

Attackers are concentrated closer to goal, with an average of approximately 3.12 attackers in Z2 and 1.82 attackers in Z5.

These labels describe observed player positioning at the corner event rather than confirmed tactical intentions or subsequent player movements.

### Continuous positioning axis (primary interpretation)

PCA was fitted to the eight standardized zone counts for the 513 eligible corners. PC1 explains 35.64% of standardized feature variance. The dominant loadings are attackers Z2 (−0.512), defenders Z2 (−0.444), attackers Z5 (+0.509) and defenders Z5 (+0.511). Positive scores represent deeper positioning. The histogram is broadly single-peaked with no clear separation at the median.

A median split agrees with 491 of 513 original K-means assignments (95.71%; one median tie). The existing labels are retained as an approximate median partition, not an exact median split or two natural tactical types.

![PC1 histogram](outputs/phase3/continuum/pc1_histogram.png)

PC1 scores were standardized to unit variance and entered into a binomial logistic regression with competition, delivery type and score state controls and match-clustered standard errors (111 matches). The adjusted OR per SD is 1.0053 (95% CI 0.8119–1.2448, p = 0.9610). There is no detectable association with shot production; the interval does not rule out meaningful effects. The raw-PC1-unit interval is approximately 0.884–1.139, which may explain the difference from the professor’s independently reported interval; his exact scaling is unverified.

Outputs in `outputs/phase3/continuum/`: `pc1_scores.csv`, `pc1_loadings.csv`, `pc1_histogram.png`, `median_split_agreement.csv`, `continuous_shot_regression.csv`, `continuum_report.txt`.

## 7. Cluster Stability

Cluster stability was evaluated using 50 random-seed repetitions, 50 match-level subsampling repetitions, feature scaling sensitivity and cross-experiment agreement.

Match-level subsampling retained approximately 80% of matches during each repetition.

The Adjusted Rand Index (ARI) was used to compare cluster assignments.

| Stability metric | Primary | Full-box |
|---|---:|---:|
| Mean random-seed ARI | 1.0000 | 1.0000 |
| Mean match-subsampling ARI | 0.9918 | 0.7979 |
| Mean held-out-match ARI | 0.9926 | 0.7357 |
| Raw versus standardized feature ARI | 0.8936 | 0.5660 |

The two experiments shared 88 corners, of which 87 received equivalent cluster assignments after label alignment.

Cross-experiment ARI was 0.9545.

The primary partition demonstrated strong reproducibility, but stability cannot distinguish natural clusters from a consistent division of a continuous distribution. The full-box experiment exhibited greater sensitivity to subsampling and feature scaling.

Held-out-match ARI measures agreement with the descriptive reference clustering and should not be interpreted as independent predictive performance.

## 8. Visualization

The spatial visualization pipeline generates:

- Cluster centroid pitch diagrams
- Player-position density heatmaps
- Representative corner freeze frames
- PCA cluster projections
- Spatial feature comparisons
- Competition-level cluster distributions
- Team-level cluster distributions
- Cluster stability comparisons

The original PCA visualization explains approximately 78.49% of feature variance across its first two components. This is separate from the standardized PCA continuum analysis below.

The primary dataset contains 55 team-tournament combinations; 22 with at least 10 eligible corners are displayed. All combinations are retained in the CSV.

## 9. Corner Outcome Analysis

The continuous PC1 regression below is the primary spatial outcome analysis. The original cluster comparisons are retained as secondary descriptive analyses.

Spatial cluster assignments were merged with delivery characteristics and reconstructed corner sequence outcomes using `corner_id`.

All 513 primary corners were successfully matched to eligible outcome sequences across 111 matches.

| Metric | Deep central | Goal-side central |
|---|---:|---:|
| Corners | 252 | 261 |
| Shot-producing corners | 79 | 81 |
| Shot rate | 31.35% | 31.03% |
| Goal-producing corners | 7 | 4 |
| Goal rate | 2.78% | 1.53% |
| Mean xG per corner | 0.0335 | 0.0355 |
| Mean total xG given a shot | 0.1069 | 0.1144 |

Fisher's exact test found no statistically significant difference in shot production (p = 1.000) or goal production (p = 0.375).

A logistic regression model controlling for competition, delivery type and score state, with match-clustered standard errors, produced an odds ratio of 1.024 for goal-side setups relative to deep central setups (95% CI: 0.677–1.548, p = 0.911).

The results do not establish a statistically significant difference in shot production between the two spatial patterns.

## 10. Delivery Characteristics

The spatial clusters exhibited different delivery characteristics despite delivery variables not being used as clustering inputs.

| Characteristic | Deep central | Goal-side central |
|---|---:|---:|
| Inswinging | 36.90% | 54.41% |
| Outswinging | 48.02% | 35.63% |
| Penalty spot area | 53.57% | 35.63% |
| Near post | 13.89% | 23.37% |
| Central six-yard area | 9.52% | 18.01% |

Exploratory chi-square tests identified delivery type and target zone as the strongest associated delivery characteristics.

Cramér's V was 0.1813 for delivery type and 0.2887 for target zone.

Both associations remained significant under a Bonferroni correction for the four delivery characteristics tested, subject to the assumptions and limitations of the exploratory tests.

## 11. Outcome Sensitivity Analysis

Outcome sensitivity was evaluated using alternative sequence windows and spatial clustering configurations.

### Outcome-window sensitivity

The shot rate difference between the primary spatial clusters remained below one percentage point across outcome windows of 10, 15, 20 and 60 seconds.

### Full-box outcome sensitivity

| Experiment | Corners | Deep central shot rate | Goal-side shot rate | Difference (percentage points) |
|---|---:|---:|---:|---:|
| Primary | 513 | 31.35% | 31.03% | -0.31 |
| Full-box | 90 | 31.37% | 30.77% | -0.60 |
| Shared primary labels | 88 | 32.00% | 26.32% | -5.68 |
| Shared full-box labels | 88 | 31.37% | 27.03% | -4.35 |

None of the four exploratory comparisons identified a statistically significant difference in shot production.

The delivery characteristics also remained directionally consistent across all configurations. Deep central setups were more frequently associated with outswinging deliveries and penalty spot targets, while goal-side setups were more frequently associated with inswinging deliveries and targets closer to goal.

The shared-corner comparison suggests that changing the spatial representation has a limited effect on cluster assignments. However, the magnitude of observed outcome differences remains sensitive to sample composition.

## 12. Reproduction Instructions

Ensure that the original tournament data and Phase 1 corner extraction outputs are available.

Required upstream files include:

- `outputs/corners.csv`
- `outputs/corner_sequences.csv`
- `outputs/corner_360_features.csv`
- Tournament StatsBomb 360 JSON files

Install the required Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the Phase 3 scripts in the following order:

```bash
python extract_360_positions.py
python setup_features.py
python cluster_setups.py
python cluster_stability.py
python visualize_clusters.py
python cluster_outcomes.py
python analyze_setup_continuum.py
python full_box_outcomes.py
python analyze_360_selection.py
python analyze_corner_routines.py
python interpret_cluster_effect.py
```

Run all commands from the repository root. Alternatively, run `python main.py --phase 3` after the upstream outputs and data are available.

## 13. Output Structure

```text
outputs/phase3/
├── corner_player_positions.csv
├── corner_visible_areas.csv
├── corner_players_with_zones.csv
├── corner_setup_features.csv
├── zone_summary.csv
├── zone_visibility_summary.csv
├── clustering/
│   ├── high_visibility_cluster_assignments.csv
│   ├── full_box_cluster_assignments.csv
│   ├── high_visibility_centroids.csv
│   ├── full_box_centroids.csv
│   ├── experiment_summary.csv
│   └── stability/
├── continuum/
├── selection_bias/
├── visualizations/
├── outcomes/
│   ├── cluster_outcome_dataset.csv
│   ├── cluster_outcome_summary.csv
│   ├── cluster_logistic_regression.csv
│   ├── cluster_delivery_patterns.csv
│   └── outcome_window_sensitivity.csv
└── outcome_sensitivity/
    ├── outcome_sensitivity_comparison.csv
    ├── outcome_rate_differences.csv
    ├── key_delivery_comparison.csv
    └── shared_cluster_label_agreement.csv
```

Additional statistical tables and visualization files are generated within these directories.

## 14. Handover to Phase 4: Predictive Modelling

The recommended spatial input dataset is:

`outputs/phase3/corner_setup_features.csv`

The primary spatial features are:

```python
SPATIAL_FEATURES = [
    "attackers_z1",
    "attackers_z2",
    "attackers_z4",
    "attackers_z5",
    "defenders_z1",
    "defenders_z2",
    "defenders_z4",
    "defenders_z5"
]
```

The primary visibility filter is:

```python
COVERAGE_COLUMNS = [
    "coverage_z1",
    "coverage_z2",
    "coverage_z4",
    "coverage_z5"
]

eligible = features[
    features[COVERAGE_COLUMNS]
    .ge(0.95 - 1e-9)
    .all(axis=1)
].copy()
```

Merge eligible spatial features with delivery characteristics and sequence outcomes using `corner_id`.

The recommended binary prediction target is `shot` from `outputs/corner_sequences.csv`.

Predictive modelling should:

- Use match-level training and testing splits.
- Compare delivery-only and delivery-plus-spatial models using identical evaluation samples.
- Fit preprocessing transformations using training data only.
- Fit K-means using training data only if cluster membership is included as a predictive feature.
- Exclude outcome-derived variables from predictive inputs.
- Use only information available at the moment of delivery; exclude recorded destination and subsequent events from the primary predictive model.

Existing cluster assignments were generated for descriptive analysis using the complete eligible dataset. They should not be directly reused as independently trained predictive features.

## 15. Limitations

- StatsBomb 360 coverage is incomplete and may introduce sample-selection bias.
- The primary experiment excludes two far-side zones because of insufficient visibility.
- Player counts represent observed players rather than guaranteed complete player counts.
- Freeze frames capture static player positions rather than complete movement trajectories.
- The clustering analysis is restricted to two international tournaments.
- Silhouette and stability do not establish natural clusters; the broadly single-peaked PC1 distribution supports a continuum interpretation.
- The full-box sample contains only 90 corners and one goal-producing corner.
- Fisher's exact tests, Wilson intervals and chi-square tests do not account for within-match dependence.
- Sparse categorical counts limit the reliability of some full-box chi-square tests.
- The sensitivity experiments contain overlapping observations and are not independent replications.
- Observational associations do not establish causal tactical advantages.

## 16. Conclusion

Phase 3 identified a main positioning continuum from goal-side to deep central positioning. The original K-means groups approximate a median split (95.71% agreement) and are retained for descriptive comparisons.

The descriptive groups differ in delivery technique and recorded target location. Continuous PC1 regression found no detectable association with shot production (OR per SD 1.0053, 95% CI 0.8119–1.2448). Meaningful associations are not ruled out.

The findings provide a structured spatial representation of corner setups and a foundation for evaluating the incremental predictive value of spatial features in Phase 4.


## Spatial Sample Selection and Potential Selection Bias

To assess whether the spatial clustering sample is representative of the overall corner dataset, we compared delivery-type distributions between corners included in and excluded from the primary clustering analysis.

Of the 1,032 detected corners, 1,030 were pass-type corners, 558 had available StatsBomb 360 freeze frames, 534 satisfied the overall visibility requirement, and 513 satisfied the final zone-level visibility requirements.

| Delivery type | Total corners | Included | Excluded | Retention rate |
|---|---:|---:|---:|---:|
| Inswinging | 426 | 235 | 191 | 55.16% |
| Outswinging | 379 | 214 | 165 | 56.46% |
| Short | 192 | 46 | 146 | 23.96% |
| Straight | 33 | 18 | 15 | 54.55% |
| Total | 1,030 | 513 | 517 | 49.81% |

Short and straight deliveries collectively accounted for 21.84% of all pass-type corners but only 12.48% of the primary clustering sample. Further examination revealed that this difference was primarily driven by short corners, which had a substantially lower retention rate of 23.96%, compared with approximately 55–56% for other delivery types.

An exploratory chi-square test of independence indicated a statistically significant association between delivery type and inclusion in the clustering sample (p = 1.204 × 10⁻¹³, Cramér's V = 0.248). This test does not account for within-match dependence.

These findings indicate that the primary spatial clustering sample is more representative of conventional inswinging and outswinging deliveries than short-corner routines. Consequently, the identified spatial setups and their associated outcomes should not be generalized to all corner deliveries without acknowledging this limitation. The stage-specific analysis below identifies missing freeze frames as the primary source of short-corner exclusions; the reason for missing frames is not established.

### Stage-specific retention

| Metric | Short | Other deliveries |
|---|---:|---:|
| All pass corners | 192 | 838 |
| Freeze frames available | 52 (27.08%) | 506 (60.38%) |
| Overall visibility eligible | 48 | 486 |
| Final spatially eligible | 46 | 467 |
| Final eligibility given frame | 88.46% | 92.29% |

Of 146 excluded short corners, 140 (95.89%) lacked a freeze frame, four failed overall visibility and two failed the final visibility requirement. Missing frames, rather than visibility filtering, are the primary source of underrepresentation. Broadcast close-ups of the taker are a possible explanation, but footage was not examined. Spatial findings are conditional on availability and eligibility.

![Stage retention](outputs/phase3/selection_bias/stage_retention_rates.png)

### Generated Outputs

- `outputs/phase3/selection_bias/stage_retention_rates.csv`
- `outputs/phase3/selection_bias/short_vs_other_retention.csv`
- `outputs/phase3/selection_bias/stage_retention_rates.png`
- `outputs/phase3/selection_bias/sample_flow.csv`
- `outputs/phase3/selection_bias/delivery_counts_by_stage.csv`
- `outputs/phase3/selection_bias/delivery_percentages_by_stage.csv`
- `outputs/phase3/selection_bias/included_vs_excluded.csv`
- `outputs/phase3/selection_bias/selection_association.csv`
- `outputs/phase3/selection_bias/delivery_composition.png`

### Reproduction

```bash
python3 analyze_360_selection.py
```


## Combined Spatial Setup and Delivery Analysis

To investigate whether combining spatial setups with delivery characteristics reveals additional tactical patterns, we examined four corner routines formed by combining the two descriptive spatial groups (Deep central and Goal-side central) with inswinging and outswinging deliveries.

The analysis included 449 of the 513 clustered corners (87.52%). Short and straight deliveries were excluded from this comparison.

| Spatial setup | Delivery type | Corners | Shots | Shot rate | 95% Wilson CI |
|---|---|---:|---:|---:|---:|
| Deep central | Inswinging | 93 | 28 | 30.11% | 21.73–40.07% |
| Deep central | Outswinging | 121 | 42 | 34.71% | 26.82–43.55% |
| Goal-side central | Inswinging | 142 | 39 | 27.46% | 20.79–35.33% |
| Goal-side central | Outswinging | 93 | 34 | 36.56% | 27.49–46.70% |

Outswinging deliveries exhibited higher observed shot rates within both spatial clusters. The difference between outswinging and inswinging deliveries was approximately 4.60 percentage points within the Deep central cluster and 9.09 percentage points within the Goal-side central cluster.

The Goal-side central outswinging routine produced the highest observed shot rate (36.56%), whereas the Goal-side central inswinging routine produced the lowest (27.46%). However, the latter recorded the highest mean expected goals per corner (0.0402), illustrating that shot frequency and expected attacking threat do not necessarily follow the same pattern.

These findings suggest that combining spatial positioning and delivery characteristics provides a more detailed description of corner routines. Nevertheless, the wide confidence intervals and relatively small subgroup sample sizes prevent strong conclusions about the superiority of individual routines. The analysis is exploratory and does not formally test an interaction between spatial setup and delivery type. Furthermore, the Wilson confidence intervals do not account for within-match dependence.

The results provide additional descriptive information that can support the team-specific tournament profiles.

### Generated Outputs

- `outputs/phase3/outcomes/combined_corner_routines.csv`
- `outputs/phase3/outcomes/combined_corner_routines.png`

### Reproduction

```bash
python3 analyze_corner_routines.py
```


## Interpretation of Outcome Effect Size and Uncertainty

The match-clustered logistic regression produced an adjusted odds ratio of 1.024 (95% CI: 0.677–1.548, p = 0.911) for the association between spatial cluster membership and shot production.

To provide a more interpretable measure of the uncertainty, the odds ratio and its confidence bounds were converted into illustrative differences in shot probability using the observed Deep central shot rate of 31.35% as a fixed reference probability.

| Metric | Value |
|---|---:|
| Reference shot probability | 31.35% |
| Adjusted odds ratio | 1.024 |
| 95% odds ratio confidence interval | 0.677–1.548 |
| Illustrative shot-rate difference | +0.51 percentage points |
| Illustrative lower confidence bound | −7.72 percentage points |
| Illustrative upper confidence bound | +10.06 percentage points |

Although the estimated difference is close to zero, the confidence interval remains compatible with potentially meaningful differences in shot probability. Therefore, the absence of a statistically significant association should not be interpreted as evidence that the two spatial setups are equally effective.

The available sample does not provide sufficient precision to rule out smaller or moderately sized associations between spatial positioning and shot production.

This probability conversion is illustrative and conditional on the selected reference probability. It should not be interpreted as a directly estimated marginal or causal effect.

### Generated Output

- `outputs/phase3/outcomes/cluster_effect_interpretation.csv`

### Reproduction

```bash
python3 interpret_cluster_effect.py
```

## Team-Tournament Spatial Setup Analysis

To avoid pooling tactical behaviours across different competitions, team-level spatial cluster distributions were calculated separately for each team-tournament combination. This accounts for potential changes in personnel, coaching strategies, and tactical approaches between tournaments.

The primary clustering dataset contained 513 corners distributed across 55 team-tournament combinations. Of these, 22 combinations had at least 10 eligible spatial corners and were included in the team-level cluster distribution visualization.

All team-tournament combinations were retained in the accompanying CSV, including those below the visualization threshold.

The results reveal variation in spatial setup preferences across teams. For example, at Euro 2020:

- England used the Deep central setup in 18 of 19 eligible corners (94.74%).
- Belgium used the Goal-side central setup in 10 of 12 eligible corners (83.33%).
- Denmark used the Goal-side central setup in 15 of 19 eligible corners (78.95%).

These differences demonstrate the potential descriptive and scouting value of spatial clustering, even in the absence of a statistically significant association between cluster membership and shot production.

The minimum threshold of 10 eligible corners was retained for visualization purposes to reduce the influence of very small samples. This threshold is not a statistical guarantee of reliable tactical preferences. Team-level distributions should therefore be interpreted descriptively, with consideration of sample size and spatial sample selection bias.

### Generated Outputs

- `outputs/phase3/visualizations/team_cluster_distribution.csv`
- `outputs/phase3/visualizations/07_cluster_distribution_team.png`

### Reproduction

```bash
python3 visualize_clusters.py
```
