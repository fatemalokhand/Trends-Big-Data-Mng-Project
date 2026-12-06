# Phase 3: Spatial Corner Setup Mining Using StatsBomb 360

## 1. Objective

The objective of Phase 3 is to identify recurring spatial corner setups using StatsBomb 360 freeze-frame data, evaluate their reproducibility, and investigate their relationships with corner delivery characteristics and subsequent outcomes.

The analysis addresses the following research questions:

- Can recurring spatial corner setups be identified using unsupervised learning?
- Are the discovered spatial patterns stable under alternative clustering configurations?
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

The silhouette scores indicate moderate rather than perfect cluster separation.

## 6. Identified Spatial Patterns

### Cluster 0: Deep Central Concentration

This cluster contains 252 corners, representing 49.12% of the primary dataset.

Attackers are concentrated predominantly in the deep central penalty-area zone, with an average of approximately 3.64 attackers in Z5 and 1.02 attackers in Z2.

### Cluster 1: Goal-Side Central Concentration

This cluster contains 261 corners, representing 50.88% of the primary dataset.

Attackers are concentrated closer to goal, with an average of approximately 3.12 attackers in Z2 and 1.82 attackers in Z5.

These labels describe observed player positioning at the corner event rather than confirmed tactical intentions or subsequent player movements.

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

The primary experiment demonstrated strong reproducibility. The full-box experiment exhibited greater sensitivity to subsampling and feature scaling.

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

The first two principal components explain approximately 78.49% of total feature variance.

The primary dataset includes 43 national teams. Team distribution visualizations display the 19 teams with at least 10 eligible corners, while the complete team distribution is retained in the corresponding CSV file.

## 9. Corner Outcome Analysis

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
pip install numpy pandas matplotlib shapely scikit-learn scipy statsmodels
```

Run the Phase 3 scripts in the following order:

```bash
python extract_360_positions.py
python setup_features.py
python cluster_setups.py
python cluster_stability.py
python visualize_clusters.py
python cluster_outcomes.py
python full_box_outcomes.py
```

Run all commands from the repository root.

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
- Clearly define whether prediction occurs before or after observing the corner delivery.

Existing cluster assignments were generated for descriptive analysis using the complete eligible dataset. They should not be directly reused as independently trained predictive features.

## 15. Limitations

- StatsBomb 360 coverage is incomplete and may introduce sample-selection bias.
- The primary experiment excludes two far-side zones because of insufficient visibility.
- Player counts represent observed players rather than guaranteed complete player counts.
- Freeze frames capture static player positions rather than complete movement trajectories.
- The clustering analysis is restricted to two international tournaments.
- Moderate silhouette scores indicate overlap between spatial patterns.
- The full-box sample contains only 90 corners and one goal-producing corner.
- Fisher's exact tests, Wilson intervals and chi-square tests do not account for within-match dependence.
- Sparse categorical counts limit the reliability of some full-box chi-square tests.
- The sensitivity experiments contain overlapping observations and are not independent replications.
- Observational associations do not establish causal tactical advantages.

## 16. Conclusion

Phase 3 identified two reproducible and interpretable spatial corner setups using StatsBomb 360 freeze-frame data.

Deep central and goal-side central setups exhibit consistent differences in delivery technique and target location. However, neither setup demonstrates a statistically significant advantage in shot production within the analyzed dataset.

The findings provide a structured spatial representation of corner setups and a foundation for evaluating the incremental predictive value of spatial features in Phase 4.