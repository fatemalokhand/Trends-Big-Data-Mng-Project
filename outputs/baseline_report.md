# Baseline report

Target: `shot` (1 = attacking-team shot within the corner sequence). Seed 42.

## Split (by match, stratified by competition)

| Split | Matches | Corners | Shot rate |
|---|---:|---:|---:|
| train | 81 | 747 | 32.3% |
| validation | 18 | 138 | 31.9% |
| test | 16 | 145 | 35.2% |

Direct corner shots (`eligible = 0`) are excluded.

Second scheme (held-out competition, also later in time): train on Euro 2020 (461 corners, shot rate 35.8%), test on World Cup 2022 (569 corners, shot rate 30.1%).

Training shot rate: **0.3226**. Majority class: **no shot**.

## Metrics

| Split | Baseline | Accuracy | Balanced acc. | Log loss | Brier | ROC AUC |
|---|---|---:|---:|---:|---:|---:|
| holdout_train_euro2020 | majority_class | 0.642 | 0.500 | 12.362 | 0.358 | 0.50 |
| holdout_train_euro2020 | training_shot_rate | 0.642 | 0.500 | 0.652 | 0.230 | 0.50 |
| holdout_test_worldcup2022 | majority_class | 0.700 | 0.500 | 10.380 | 0.300 | 0.50 |
| holdout_test_worldcup2022 | training_shot_rate | 0.700 | 0.500 | 0.619 | 0.213 | 0.50 |
| train | majority_class | 0.677 | 0.500 | 11.143 | 0.323 | 0.50 |
| train | training_shot_rate | 0.677 | 0.500 | 0.629 | 0.218 | 0.50 |
| validation | majority_class | 0.681 | 0.500 | 11.012 | 0.319 | 0.50 |
| validation | training_shot_rate | 0.681 | 0.500 | 0.626 | 0.217 | 0.50 |
| test | majority_class | 0.648 | 0.500 | 12.148 | 0.352 | 0.50 |
| test | training_shot_rate | 0.648 | 0.500 | 0.650 | 0.229 | 0.50 |

## Bar for Phase 2

A Phase 2 model is useful only if, on the **test** split and on the **World Cup 2022 holdout**, it beats `training_shot_rate` on log loss and Brier score (and has ROC AUC above 0.5). Also report a calibration plot. Accuracy is not informative: always predicting no shot already scores 65-69%. The majority-class baseline sets the accuracy floor; its log loss is very large because it assigns probability 0 to every shot.

The test split must not be used for model selection; use validation for that.
