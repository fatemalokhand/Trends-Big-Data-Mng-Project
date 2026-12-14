# Phase 4: Predicting Shots from Corner Kicks

## 1. Purpose

Phase 4 tests whether delivery features can help predict if a corner kick produces a shot. It compares models using delivery type, pass characteristics, destination and player setup data from StatsBomb 360.

The analysis uses 1,030 corner passes from Euro 2020 and the 2022 World Cup, covering 115 matches. Two direct shots from corners are excluded.

The main finding is that delivery features carry some information about shot outcomes. The strongest results appear when models trained on group-stage matches predict knockout matches. Adding player counts from 360 data provides no improvement.

## 2. Data and target

The target variable, `shot`, records whether the attacking team takes at least one shot during the corner sequence. Goals count as shots.

A sequence ends at the first possession change, stoppage, new set piece, end of period, 15 seconds or 10 actions.

| Outcome | Corners | Share | `shot` |
|---|---:|---:|:---:|
| No shot | 694 | 67.4% | 0 |
| Shot, no goal | 306 | 29.7% | 1 |
| Goal | 28 | 2.7% | 1 |
| Own goal | 2 | 0.2% | 1 |

A total of 336 corners (32.6%) produced a shot.

### Data splits

Phase 1 assigned complete matches to the training, validation and test sets using a 70/15/15 split within each competition. The random seed was 42. Keeping each match within one split prevents corners from the same match appearing in both training and testing.

| Split | Matches | Corners | Shot rate |
|---|---:|---:|---:|
| Train | 81 | 747 | 32.3% |
| Validation | 18 | 138 | 31.9% |
| Test | 16 | 145 | 35.2% |

The splits remained fixed throughout Phase 4 so every model could be compared against the same baseline.

## 3. Models and modelling decisions

Four models were used to test the contribution of different information. Each model adds one group of features to the previous model.

| Model | Information used | Features |
|---|---|---|
| M0: Base rate | Overall training shot rate | Predicts 0.3226 for every corner |
| M1: Delivery | How the ball was kicked | Corner side, delivery type, pass height and kicking foot |
| M2: Destination | Delivery and where the ball went | M1 features, mirrored end location (`end_x`, `end_y_m`), pass length and mirrored pass angle |
| M4: Player setup | Delivery, destination and player positions | M2 features plus attacker and defender counts in zones Z1, Z2, Z4 and Z5 from StatsBomb 360 freeze frames |

### Logistic regression

Logistic regression was selected because it produces a probability for each corner. This allows the models to be evaluated using log loss, Brier score and calibration. It also works with the available training sample of 747 corners and produces coefficients that can be interpreted as odds ratios.

### Comparing feature groups

The model sequence separates the contribution of each feature group.

- M0 vs M1 tests whether delivery information improves on the base rate.
- M1 vs M2 tests whether destination, pass length and angle add information.
- M2 vs M4 tests whether player setup counts add information.

M1 can be used as soon as the delivery is known. M2 requires the ball's destination, so it supports analysis after the delivery.

### Base-rate benchmark

M0 predicts the training shot rate of 32.26% for every corner. It provides a benchmark for measuring the value of the additional features.

Accuracy was excluded because predicting no shot for every corner already gives an accuracy of approximately 65–69%. Log loss and Brier score provide a more useful comparison of predicted probabilities.

### Leakage prevention and model tuning

The models use information available at the moment of delivery. Columns describing events after the kick, such as `outcome`, `terminal_reason`, `first_contact` and `delivery_outcome`, are blocked by an automatic check.

Encoding and scaling are fitted on training data within a scikit-learn pipeline. This keeps information from validation and test corners out of model training.

The regularisation strength `C` was selected through grouped 5-fold cross-validation on the training matches. The search covered values from 0.0001 to 100. Grouping by match keeps corners from the same match together during validation.

The validation split selected the strongest regularisation for every model and produced predictions close to the base rate. The final values were:

- M1: `C = 100`
- M2: `C = 1`

Default class weights were retained because rebalancing the classes would distort the predicted probabilities.

## 4. Evaluation approach

The models were evaluated using probability-based metrics.

- **Log loss:** Measures the quality of predicted probabilities. Lower values indicate better predictions. Confident incorrect predictions receive a larger penalty.
- **Brier score:** Measures the squared difference between predicted probabilities and actual outcomes. Lower values indicate better predictions.
- **ROC-AUC:** Measures how often a shot corner receives a higher predicted probability than a non-shot corner. A score of 0.5 represents chance-level ranking.
- **Calibration:** Compares predicted probabilities with the observed shot rates. A well-calibrated model produces points close to the diagonal.

Calibration plots divide corners into five groups based on predicted probability. Each point compares the group's average prediction with its observed shot rate.

### Confidence intervals

The analysis uses 2,000 bootstrap resamples of complete matches to calculate 95% confidence intervals. This accounts for the relationship between corners from the same match. Model comparisons use paired differences from the same resamples.

### Additional test sets

The fixed random test split contains 145 corners. Additional tests examine how the models perform across different match stages and competitions.

| Test | Training data | Test data | Purpose |
|---|---|---|---|
| Random test split | 747 training corners | 145 corners | Evaluates the models on the fixed Phase 1 test set |
| Group stage to knockouts | 741 group-stage corners | 289 knockout corners | Tests predictions on a later stage of the tournaments |
| Euro 2020 to World Cup 2022 | 461 Euro 2020 corners | 569 World Cup corners | Tests transfer to a different competition |
| 360 subset | 513 corners with good 360 coverage | Grouped 5-fold cross-validation and a 61-corner test split | Evaluates the contribution of player setup features |

The 360 analysis uses only 513 corners with at least 95% visibility in the relevant zones. This gives the player counts a consistent level of camera coverage. The M2 subset model was refitted on the same 513 corners as M4 to keep the comparison fair.

## 5. Results and visualisations

### 5.1 Random test split

The random test split contains 145 corners across 16 matches.

| Model | Log loss | Brier score | ROC-AUC |
|---|---:|---:|---:|
| M0: Base rate | 0.650 [0.587, 0.713] | 0.229 [0.199, 0.259] | 0.500 |
| M1 | 0.698 [0.598, 0.821] | 0.232 [0.197, 0.265] | 0.557 [0.466, 0.639] |
| M2 | 0.660 [0.582, 0.736] | 0.231 [0.196, 0.265] | 0.575 [0.491, 0.657] |

M0 reproduces the Phase 1 baseline. M1 and M2 have slightly higher ROC-AUC scores, but both confidence intervals include 0.5. Their log loss and Brier scores also remain close to the baseline.

The small test sample makes these differences difficult to distinguish from variation between matches. M1 is also affected by the low-pass category. All 13 low-pass corners in training produced no shot, so the model assigns these deliveries probabilities close to zero. Two of the six low-pass corners in the test set produced a shot.

**Metric comparison**

![Test-set metrics with 95% match-bootstrap intervals](phase4_figures/metric_bars_test.png)

The bars show similar performance across the three models. Their confidence intervals overlap on every metric. M1 has a wider log loss interval because of its low-pass predictions.

**ROC curves**

![ROC curves on the test split](phase4_figures/roc_test.png)

Both model curves sit slightly above the diagonal. M1 has an AUC of 0.557 and M2 has an AUC of 0.575. This means both models rank shot corners slightly better than chance. M2 rises faster at the beginning of the curve, indicating that its highest-rated corners contain a greater share of shot outcomes.

**Calibration**

![Calibration on the test split](phase4_figures/calibration_test.png)

The calibration points vary across the five groups. Each group contains approximately 29 corners, so a small number of outcomes can shift the observed shot rate considerably. The highest-rated group has the largest observed shot rate, around 52–55%. M1's prediction histogram also shows the low-pass corners grouped near zero probability.

Together, these plots show a small ranking signal and considerable uncertainty in the predicted probabilities on this test split.

### 5.2 Adding destination, length and angle: M2 vs M1

M2 adds the delivery's destination, pass length and angle to the features used by M1.

Adding these features reduced test log loss by 0.038, with a 95% interval of [-0.105, 0.008]. The Brier score changed by -0.0003 [-0.006, 0.005].

M2 performed better on average, but the confidence intervals include zero. The test results therefore provide limited evidence of an improvement.

Delivery type already gives some information about the ball's destination. Outswinging deliveries tend to land around the penalty spot, while inswinging deliveries tend to land closer to goal. M2 adds more detail about the delivery, but much of this information overlaps with M1.

### 5.3 Group stage to knockout matches

The group-stage model was trained on 741 corners and tested on 289 knockout-match corners.

| Model | Log loss | Base-rate log loss | ROC-AUC |
|---|---:|---:|---:|
| M1 | 0.599 | 0.621 | 0.659 [0.601, 0.719] |
| M2 | 0.598 | 0.621 | 0.675 [0.615, 0.729] |

Both models achieved lower log loss than the base rate. M2 reduced log loss by 0.023, with a 95% interval of [-0.034, -0.010].

The group-stage and knockout shot rates were similar at 33.2% and 31.1%. This gave the models a more consistent outcome rate between training and testing. The 289-corner test set also provided more observations than the random test split.

**Knockout calibration**

![Calibration, group stage to knockouts](phase4_figures/calibration_knockouts.png)

The calibration points rise steadily and remain close to the diagonal. Corners in the lowest predicted group produced a shot 14–16% of the time, compared with predictions of approximately 23–25%. The highest predicted group produced a shot 36–52% of the time, with predictions around 37–39%.

This test provides the strongest evidence that delivery features help distinguish corners with different shot probabilities.

### 5.4 Euro 2020 to World Cup 2022

The models were trained on 461 Euro 2020 corners and tested on 569 World Cup 2022 corners.

| Model | Log loss | Base-rate log loss | ROC-AUC |
|---|---:|---:|---:|
| M1 | 0.611 | 0.619 | 0.567 [0.517, 0.618] |
| M2 | 0.611 | 0.619 | 0.586 [0.532, 0.639] |

Both models achieved lower log loss than the base rate and ranked corners above chance. Their probability estimates were less accurate because the shot rates differed between competitions. In Euro 2020, 35.8% of corners produced a shot, compared with 30.1% at the World Cup.

The models therefore carried some ranking information into the new competition, while their predicted probabilities remained too high.

**World Cup calibration**

![Calibration, Euro 2020 to World Cup 2022](phase4_figures/calibration_world_cup.png)

The calibration points rise from left to right, showing that the models still rank corners by shot probability. At the higher end, the points fall below the diagonal. The models predict probabilities of up to approximately 43%, while the observed shot rates are around 34–39%.

The difference in shot rates affects calibration. Recalibrating the probabilities to the new competition's shot rate would be necessary before using the model for scouting in that competition.

### 5.5 Player setup features from StatsBomb 360

M4 adds attacker and defender counts from four penalty-box zones to the delivery and destination features. It was tested on 513 corners across 111 matches with sufficient 360 coverage.

M4 was compared with M2 refitted on the same subset.

| Evaluation | M4 minus M2 subset, log loss | Result |
|---|---:|---|
| Grouped 5-fold cross-validation | +0.0003 [-0.013, 0.014] | No improvement |
| Test split (61 corners) | -0.010 [-0.041, 0.022] | Unclear difference |

In cross-validation, both models had a log loss of 0.634, compared with 0.621 for the base rate. Their ROC-AUC scores were close to 0.50.

Phase 3 also found similar shot rates across the two setup clusters, at 31.4% and 31.0%. The clusters were strongly related to delivery type and target zone. This suggests that the player counts largely repeat information already captured by the delivery features.

The 360 data records player positions at the moment of the kick. It does not capture the runs players make after delivery. The analysis also uses visible players only, excludes far-side zones Z3 and Z6, and covers about half of the original corners. These factors limit what the setup features can represent.

To keep the comparison consistent, M2 and M4 use the same 513 corners. The main evaluation uses grouped cross-validation by match. Phase 3 cluster labels are excluded because the clustering process included test corners. M4 also reuses M2's selected `C` value.

**360 calibration**

![Calibration, 360 subset](phase4_figures/calibration_360.png)

Both calibration lines remain almost flat around 30%. M2's highest predicted group has an observed shot rate of approximately 24%. Higher predicted probabilities therefore do not correspond to higher observed shot rates on this subset.

The results show that static player counts in the selected zones add little predictive information. These features were excluded from the final delivery model.

### 5.6 M2 feature associations

The M2 logistic regression coefficients can be expressed as odds ratios. Each value describes how a feature is associated with the odds of a shot when the other model features are held constant.

The reference category is a high inswinging corner taken with the right foot from the left side. Numeric features are scaled by one standard deviation.

| Feature | Odds ratio | Interpretation |
|---|---:|---|
| End position across the box (`end_y_m`, per 14.5 units) | 1.75 | Landing further from the corner's side is associated with higher shot odds |
| Left foot | 1.30 | Approximately 30% higher shot odds |
| Straight delivery | 1.30 | Higher shot odds; based on only 33 corners |
| Outswinging | 1.22 | Approximately 22% higher shot odds than inswinging |
| Pass angle (per 0.33 rad) | 1.15 | Slightly higher shot odds |
| Corner from the right | 1.14 | Slightly higher shot odds |
| End position toward the goal line (`end_x`, per 5.1 units) | 0.78 | Landing closer to the goal line is associated with lower shot odds |
| Short corner | 0.64 | Approximately 36% lower shot odds |
| Pass length (per 13.2 units) | 0.58 | Longer passes are associated with lower shot odds |
| Low pass | 0.25 | Lower estimated shot odds; based on 13 training corners with no shots |

These odds ratios describe associations between delivery features and shot outcomes in the dataset. They show how the model relates each feature to shot odds while accounting for the other included features. Pass length, angle and end position overlap, so their individual estimates should be read with that overlap in mind. The straight-delivery and low-pass estimates also have limited support because they occur infrequently.

## 6. Findings and next steps

The results support using delivery features to describe corner tendencies across matches. Outswinging deliveries, left-footed deliveries and deliveries landing further across the box were associated with higher shot odds in M2.

The models provide a modest ranking signal. Their probabilities are less reliable for individual corners, especially when the model is applied to a competition with a different shot rate. Scouting reports should therefore use these features to compare patterns across many corners rather than treat the predictions as certain outcomes.

The 360 player counts did not improve prediction. Future work could examine player movement after the kick using tracking data, which would capture information that static freeze frames cannot provide.

A larger dataset would also help assess the delivery effects and support comparisons between teams. Further work should examine the rare low-pass category and use grouped cross-validation across the full dataset.

The Phase 1 audit of 100 sequences passed after corrections. A further 37 hard cases in `outputs/audit_addendum.csv` still require human review. The analysis also covers only two international tournaments, so the findings describe patterns in this dataset.

## 7. Reproducing the analysis

Run the following command from the repository root:

```bash
python phase4_model.py