# Phase 4 – Outcome Prediction

## Objective

Phase 4 asks how much can be predicted **at the moment of delivery**: does a corner kick lead to a shot by the attacking team? Logistic regression models using delivery information, with and without 360 player positioning, are compared with a constant base-rate model.

**Main result.** Delivery information carries a small but real signal. Trained on the full 2015/16 Premier League season and tested on all 1,030 tournament corners, the delivery model is clearly better than the base rate, but only by about 1.3% in log loss and 1.7% in Brier score (ROC-AUC 0.590). Trained on tournament data alone, the improvement is not clear. Adding attacker and defender counts from the 360 freeze frames gives no detectable gain, although the 513-corner subset is too small to test this properly. Most of what decides a corner happens after the kick.

This is the revised version of Phase 4, following the professor's feedback. The first version (single test split, tuning on the validation split) is kept in `outputs/phase4_old/` for reference.

## Data

| Dataset | Corners | Matches | Shot rate | Used for |
|---|---:|---:|---:|---|
| All tournament corners (`outputs/model_dataset.csv`) | 1,030 | 115 | 32.6% | Delivery model (cross-validation, holdouts) |
| 360 subset (`outputs/phase3/corner_setup_features.csv`) | 513 | 111 | 31.2% | Delivery vs Delivery + spatial |
| Premier League 2015/16 (`outputs/premier_league_2015_2016/`) | 4,107 | 380 | 31.7% | Training set for the Premier League → tournaments test |

**Target.** `shot = 1` if the attacking team takes at least one shot within the corner sequence (up to the first possession change, stoppage, new set piece, end of period or 15 seconds), else `0`. Goals and own goals count as shots. Direct corner shots are excluded.

**360 subset.** Corners whose freeze frame covers at least 95% of each of the four zones Z1, Z2, Z4 and Z5, the same filter used for the Phase 3 setup analysis. Zones Z3 and Z6 (far side) are often outside the camera view and are not used.

| Zone | Description |
|---|---|
| Z1 | Close near side |
| Z2 | Close central |
| Z4 | Deep near side |
| Z5 | Deep central |

## Models

| Model | Features |
|---|---|
| Base rate | None: predicts the training shot rate for every corner |
| Delivery | `delivery_type`, `pass_height`, `corner_side`, `body_part`, `score_state`, `competition`, `minute` |
| Delivery + spatial | Delivery features + `attackers_z1`, `attackers_z2`, `attackers_z4`, `attackers_z5`, `defenders_z1`, `defenders_z2`, `defenders_z4`, `defenders_z5` |
| Delivery + destination (sensitivity check only) | Delivery features + `end_x`, `end_y_m`, `pass_length`, `pass_angle_m` |

**Excluded features.** Prediction happens at the moment of delivery, so anything known only after the kick is left out of the main models:

| Excluded | Reason |
|---|---|
| `first_contact` | First on-ball action after the kick |
| `target_zone`, `end_x`, `end_y_m`, `pass_length`, `pass_angle_m` | Based on where the pass ended (destination features are tested only in the sensitivity check) |
| Pass outcome, recipient | Known only after the kick |
| `outcome`, `terminal_reason`, `goal` | The outcome itself |

**Model.** L2-regularised logistic regression in a single scikit-learn pipeline: one-hot encoding for categorical features, standard scaling for numerical ones. C is chosen from 0.001, 0.01, 0.1, 1, 10 and 100 by four-fold match-grouped cross-validation, minimising log loss. The C chosen in every fit is saved.

## Evaluation

1. **Repeated match-grouped cross-validation.** Five folds, repeated ten times with matches shuffled into folds differently each time (seed 42). All corners from one match stay in the same fold. Each corner's prediction is averaged over the ten repeats.
2. **Nested tuning.** Encoding, scaling and the choice of C are fitted inside each training fold only, so the test fold is never used for training or tuning.
3. **Same corners, same folds.** All models are evaluated on identical corners and folds. The base rate is the shot rate of each training fold.
4. **Holdouts.** The delivery model is trained on one set and tested on another, against a base rate equal to the training shot rate:
   - Group stage → knockouts: 741 group-stage corners (33.2% shots) → 289 knockout corners (31.1%).
   - Euro 2020 → World Cup 2022: 461 Euro 2020 corners (35.8%) → 569 World Cup corners (30.1%).
   - Premier League → tournaments: 4,107 Premier League corners (31.7%) → all 1,030 tournament corners, about four times as much training data.
   - `competition` is removed in the last two, because it takes a single value within each training set. Delivery + spatial is not used in the holdouts, because 360 data covers only part of each test set and none of the Premier League.
5. **Paired differences.** Log loss and Brier score of each model minus the comparison model, on the same corners. 95% intervals come from a match-level bootstrap (2,000 resamples). An improvement is **clear** only when both intervals lie entirely below zero.
6. **Skill scores.** 1 − model score ÷ base-rate score, as a percentage: the improvement over the base rate.
7. **ROC-AUC with 95% intervals.** In cross-validation, computed within each fold and averaged, so the base rate scores exactly 0.5 (pooling predictions across folds would give the base rate an artificial AUC). Intervals come from the same match-level bootstrap.
8. **Calibration.** Predicted probabilities against observed shot rates in five equal-sized bins.

## Results

Differences are first model minus second: **negative differences and positive skill mean the first model is better**.

| Evaluation | Comparison | Log loss diff [95% CI] | Brier diff [95% CI] | Skill: log loss / Brier | ROC-AUC [95% CI] | Clear |
|---|---|---|---|---|---|---|
| **Premier League → tournaments (n = 1,030)** | Delivery − base rate | −0.0085 [−0.0138, −0.0035] | −0.0037 [−0.0060, −0.0016] | 1.35% / 1.67% | 0.590 [0.554, 0.626] | **Yes** |
| All corners, CV (n = 1,030) | Delivery − base rate | −0.0061 [−0.0133, 0.0016] | −0.0027 [−0.0058, 0.0007] | 0.96% / 1.21% | 0.574 [0.540, 0.604] | No |
| 360 subset, CV (n = 513) | Delivery − base rate | +0.0014 [−0.0006, 0.0037] | +0.0006 [−0.0003, 0.0016] | −0.23% / −0.28% | 0.508 [0.466, 0.553] | No |
| 360 subset, CV (n = 513) | Delivery + spatial − base rate | +0.0017 [−0.0004, 0.0037] | +0.0007 [−0.0001, 0.0016] | −0.27% / −0.35% | 0.500 [0.463, 0.538] | No |
| 360 subset, CV (n = 513) | Delivery + spatial − Delivery | +0.0003 [−0.0019, 0.0025] | +0.0001 [−0.0008, 0.0011] | — | — | No |
| Group stage → knockouts (n = 289) | Delivery − base rate | −0.0086 [−0.0154, −0.0011] | −0.0037 [−0.0068, −0.0003] | 1.38% / 1.73% | 0.597 [0.532, 0.658] | Yes |
| Euro 2020 → World Cup 2022 (n = 569) | Delivery − base rate | −0.0035 [−0.0082, 0.0009] | −0.0016 [−0.0037, 0.0005] | 0.57% / 0.73% | 0.574 [0.526, 0.625] | No |
| Sensitivity: all corners, CV (n = 1,030) | Delivery + destination − Delivery | +0.0003 [−0.0031, 0.0034] | +0.0003 [−0.0012, 0.0016] | — | 0.580 [0.548, 0.612] | No |

Each model's own log loss and Brier score are in `summary.csv` (`log_loss_model`, `brier_model`). Cross-validation numbers can differ in the third or fourth decimal between scikit-learn versions; the holdout results do not.

### Premier League → tournaments

With a full league season for training, the delivery model is clearly better than the base rate on all 1,030 tournament corners: both intervals lie entirely below zero. The gain is small, about 1.3% in log loss and 1.7% in Brier score.

### Tournament data only

In cross-validation on the 1,030 tournament corners, the delivery model ranks corners above chance (ROC-AUC 0.574), and both differences favour it, but both intervals include zero. Of the two tournament-only holdouts, group stage → knockouts has intervals just below zero and Euro 2020 → World Cup 2022 does not. With only one of three tournament-only evaluations clear, the group-stage result should not be over-interpreted. Together with the Premier League result, this suggests that tournament data alone is too small to show the signal clearly.

### 360 subset: does player positioning help?

There is no detectable gain, but this test cannot rule one out. Neither model beats the base rate (ROC-AUC 0.508 and 0.500), and adding the zone counts changes log loss by +0.0003. The inner tuning chose the strongest regularisation (C = 0.001) in 31 of 50 fits for the delivery model and 39 of 50 for delivery + spatial, shrinking both almost to the base rate. Even the delivery model falls to chance level in this subset, although outswinging corners still lead to shots more often than inswinging ones there (35.5% vs 28.5%). So 513 corners are too few for this model to learn from either feature set.

### Destination sensitivity

Adding end location, pass length and pass angle makes no difference (log loss +0.0003, 95% CI −0.0031 to 0.0034; ROC-AUC 0.580 vs 0.574). Excluding these after-delivery features costs essentially no predictive accuracy.

### Chosen C

| Evaluation | Model | 0.001 | 0.01 | 0.1 | 1 | 10 | 100 |
|---|---|---:|---:|---:|---:|---:|---:|
| All corners (50 fits) | Delivery | 1 | 15 | 29 | 4 | 0 | 1 |
| All corners (50 fits) | Delivery + destination | 1 | 37 | 12 | 0 | 0 | 0 |
| 360 subset (50 fits) | Delivery | 31 | 18 | 0 | 0 | 0 | 1 |
| 360 subset (50 fits) | Delivery + spatial | 39 | 10 | 1 | 0 | 0 | 0 |
| Each holdout (1 fit) | Delivery | | 1 | | | | |

### Calibration

| Plot | What it shows |
|---|---|
| `calibration_premier_league.png` | Predictions from about 0.27 to 0.37, close to the diagonal; observed rates rise from about 24% to 44% |
| `calibration_all_corners.png` | Predictions from about 0.25 to 0.40, close to the diagonal; observed rates rise from about 27% to 37–38% |
| `calibration_group_stage.png` | Observed rates rise from about 19% to 41% across the bins |
| `calibration_euro_2020.png` | Rising pattern, but below the diagonal: the model over-predicts, because Euro 2020 had more shots than the World Cup (35.8% vs 30.1%) |
| `calibration_360_subset.png` | Predictions only between about 0.29 and 0.34, with no consistent pattern in observed rates, consistent with the strong regularisation |

## Interpretation

- Delivery information carries a small but real signal. It becomes clear only with enough training data.
- Predicted probabilities stay close to the base rate of about one in three. The model can rank corners as somewhat more or less likely to produce a shot, but it cannot give confident predictions for individual corners.
- Probabilities need recalibrating when the model is applied to a competition with a different shot rate.
- The 360 comparison shows no detectable gain from player positioning, but the subset is too small to rule one out.
- Most of what decides a corner happens after the delivery (first contact, second balls), which features available at the moment of delivery cannot capture.

## Response to feedback

| Feedback point | How it is handled |
|---|---|
| Predict at the moment of delivery | Only features known at the moment of delivery: technique, height, side, foot, score state, minute, competition, zone counts |
| Exclude first contact, target zone, length, angle, pass outcome and recipient | Excluded from every main model; destination features tested only as a sensitivity check |
| A single test set of about 100 corners is too noisy | Replaced by five-fold match-grouped CV repeated ten times |
| Compare delivery-only with delivery + spatial through paired differences, alongside a base-rate model | Paired log loss and Brier differences with match-bootstrap 95% intervals, all models on the same corners and folds |
| Add Euro 2024 (optional) | Not added. Generalisation to unseen data is tested with Euro 2020 → World Cup 2022 and Premier League → tournaments |
| Use the Premier League corners for Phase 4 | Delivery model trained on the Premier League, tested on all tournament corners |
| Report skill scores and ROC-AUC with intervals for every evaluation | Added to `summary.csv` and the results table |
| Don't headline group stage → knockouts | Reported as one of three tournament-only evaluations |
| 360 result: report the chosen C values; "no detectable gain" | `chosen_c.csv`; wording changed |
| Say "at the moment of delivery", not "pre-kick" | Used throughout |

## Limitations

- The 360 subset has 513 corners and under-represents short corners (Phase 3 selection analysis), so the spatial result may not apply to short corners. It is also too small for the model to learn from, so a positioning effect cannot be ruled out.
- The zone counts come from one broadcast snapshot at the kick. They show where visible players stand, not their runs or marking.
- The Premier League labels come from the same extraction as the tournaments; their audit is reported in Phase 1.
- The intervals are wide relative to the differences, so small effects cannot be ruled out.

## Reproduction

From the repository root, after Phases 1–3:

```
python phase4_modelling.py
```

or `python main.py --phase 4` (`python main.py` runs the whole pipeline). Runtime is about three minutes.

Required packages: pandas, numpy, scikit-learn, matplotlib.

## Generated outputs

All in `outputs/phase4/`:

| File | Contents |
|---|---|
| `summary.csv` | Every comparison: each model's own log loss and Brier score, differences with 95% intervals, skill scores, ROC-AUC with 95% intervals, and whether the improvement is clear |
| `chosen_c.csv` | How often each value of C was chosen, per evaluation and model |
| `calibration_premier_league.png` | Calibration, Premier League → tournaments |
| `calibration_all_corners.png` | Calibration, Delivery model, all corners |
| `calibration_360_subset.png` | Calibration, Delivery and Delivery + spatial, 360 subset |
| `calibration_group_stage.png` | Calibration, group stage → knockouts |
| `calibration_euro_2020.png` | Calibration, Euro 2020 → World Cup 2022 |
| `outcome_by_split.csv` | Outcome categories (no shot, shot without goal, goal, own goal) by Phase 1 split |
| `terminal_reason_by_split.csv` | How sequences ended, by Phase 1 split |