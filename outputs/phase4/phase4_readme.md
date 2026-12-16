# Phase 4 – Outcome Prediction

## Objective

Phase 4 asks how much can be predicted **at the moment of delivery**: does a corner kick lead to a shot by the attacking team? Logistic regression models using delivery information, with and without 360 player positioning, are compared with a constant base-rate model.

**Main result.** The delivery model ranks corners slightly better than chance (ROC-AUC 0.574) but is not clearly better than the base rate overall. Adding attacker and defender counts from the 360 freeze frames does not improve prediction. The only clear improvement is in the group-stage-to-knockout holdout.

This is the revised version of Phase 4, following the professor's feedback. The first version (single test split, tuning on the validation split) is kept in `outputs/phase4_old/` for reference.

## Data

| Dataset | Corners | Matches | Shots | Used for |
|---|---:|---:|---:|---|
| All corners (`outputs/model_dataset.csv`) | 1,030 | 115 | 336 (32.6%) | Delivery model |
| 360 subset (`outputs/phase3/corner_setup_features.csv`) | 513 | 111 | — | Delivery vs Delivery + spatial |

**Target.** `shot = 1` if the attacking team takes at least one shot within the corner sequence (up to the first possession change, stoppage, new set piece, end of period or 15 seconds), else `0`. Goals and own goals count as shots. The 2 direct corner shots are excluded.

**360 subset.** Corners whose freeze frame covers at least 95% of each of the four zones Z1, Z2, Z4 and Z5, the same filter used for the Phase 3 clustering. Zones Z3 and Z6 (far side) are often outside the camera view and are not used.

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

**Excluded features.** Prediction happens at the moment of delivery, so anything known only after the kick is left out:

| Excluded | Reason |
|---|---|
| `first_contact` | First on-ball action after the kick |
| `target_zone`, `end_x`, `end_y_m`, `pass_length`, `pass_angle_m` | Based on where the pass ended |
| Pass outcome, recipient | Known only after the kick |
| `outcome`, `terminal_reason`, `goal` | The outcome itself |

**Model.** L2-regularised logistic regression in a single scikit-learn pipeline: one-hot encoding for categorical features, standard scaling for numerical ones. C is chosen from 0.001, 0.01, 0.1, 1, 10 and 100 by four-fold match-grouped cross-validation on log loss.

## Evaluation

1. **Repeated match-grouped cross-validation.** Five folds, repeated ten times with matches shuffled into folds differently each time (seed 42). All corners from one match stay in the same fold. Each corner's prediction is averaged over the ten repeats.
2. **Nested tuning.** Encoding, scaling and the choice of C are fitted inside each training fold only, so the test fold is never used for training or tuning.
3. **Same corners, same folds.** All models are evaluated on identical corners and folds. The base rate is the shot rate of each training fold.
4. **ROC-AUC within folds.** Computed in each fold and averaged, so the base-rate model scores exactly 0.5. (Pooling predictions across folds would give the base rate an artificial AUC, because its value changes from fold to fold.)
5. **Paired differences.** Log loss and Brier score of each model minus the comparison model, on the same corners. 95% intervals come from a match-level bootstrap (2,000 resamples). An improvement is **clear** only when both intervals lie entirely below zero.
6. **Holdouts.**
   - Group stage → knockouts: train on 741 group-stage corners (33.2% shots), test on 289 knockout corners (31.1%).
   - Euro 2020 → World Cup 2022: train on 461 Euro 2020 corners (35.8%), test on 569 World Cup corners (30.1%). `competition` is removed, because it takes a single value in each tournament.
7. **Calibration.** Predicted probabilities against observed shot rates in five equal-sized bins.

## Results

Differences are first model minus second: **negative means the first model is better**.

| Evaluation | Comparison | Log loss diff [95% CI] | Brier diff [95% CI] | ROC-AUC | Clear |
|---|---|---|---|---:|---|
| All corners (n = 1,030) | Delivery − base rate | −0.0061 [−0.0133, 0.0016] | −0.0027 [−0.0058, 0.0007] | 0.574 | No |
| 360 subset (n = 513) | Delivery − base rate | +0.0014 [−0.0006, 0.0037] | +0.0006 [−0.0003, 0.0016] | 0.508 | No |
| 360 subset (n = 513) | Delivery + spatial − base rate | +0.0017 [−0.0004, 0.0037] | +0.0007 [−0.0001, 0.0016] | 0.500 | No |
| 360 subset (n = 513) | Delivery + spatial − Delivery | +0.0003 [−0.0019, 0.0025] | +0.0001 [−0.0008, 0.0011] | — | No |
| Group stage → knockouts (n = 289) | Delivery − base rate | −0.0086 [−0.0154, −0.0011] | −0.0037 [−0.0068, −0.0003] | 0.597 | **Yes** |
| Euro 2020 → World Cup 2022 (n = 569) | Delivery − base rate | −0.0035 [−0.0082, 0.0009] | −0.0016 [−0.0037, 0.0005] | 0.574 | No |

Cross-validation numbers can differ in the third or fourth decimal between scikit-learn versions; the holdout results do not.

### All corners

The delivery model ranks corners above chance (ROC-AUC 0.574). Both differences favour it over the base rate, but both intervals include zero, so the improvement is not clear.

### 360 subset: does player positioning help?

No. In the 513 corners with usable 360 data, neither model beats the base rate (ROC-AUC 0.508 and 0.500), and both differences are slightly positive. Adding the zone counts changes log loss by +0.0003 and Brier by +0.0001, with intervals around zero.

### Holdouts

- **Group stage → knockouts:** ROC-AUC 0.597, and both intervals lie below zero. This is the only clear improvement over the base rate, although the upper limits are close to zero.
- **Euro 2020 → World Cup 2022:** ROC-AUC 0.574; both differences favour the model but include zero.

### Calibration

| Plot | What it shows |
|---|---|
| `calibration_all_corners.png` | Predictions from about 0.25 to 0.40, close to the diagonal; observed rates rise from about 27% to 37–38% |
| `calibration_group_stage.png` | Observed rates rise steadily from about 19% to 41% across the bins |
| `calibration_euro_2020.png` | Rising pattern, but below the diagonal: the model over-predicts, because Euro 2020 had more shots than the World Cup (35.8% vs 30.1%) |
| `calibration_360_subset.png` | Predictions only between about 0.29 and 0.34, with no consistent pattern in observed rates |

## Interpretation

- Predicted probabilities stay close to the base rate of about one in three. The model can rank corners as somewhat more or less likely to produce a shot, but it cannot give confident predictions for individual corners.
- Probabilities need recalibrating when the model is applied to a competition with a different shot rate.
- Player positioning from a single freeze frame does not add predictive value, which matches the Phase 3 finding that the two setup clusters have the same shot rate.
- Whether a corner produces a shot appears to depend mostly on what happens after the delivery (first contact, second balls), which pre-kick features cannot capture. As the professor anticipated, the signal is modest; this phase gives a measured answer to how much can be predicted at the moment of delivery.

## Response to feedback

| Feedback point | How it is handled |
|---|---|
| Predict at the moment of delivery | Only pre-kick features: technique, height, side, foot, score state, minute, competition, zone counts |
| Exclude first contact, target zone, length, angle, pass outcome and recipient | Excluded from every model |
| A single test set of about 100 corners is too noisy | Replaced by five-fold match-grouped CV repeated ten times |
| Compare delivery-only with delivery + spatial through paired differences, alongside a base-rate model | Paired log loss and Brier differences with match-bootstrap 95% intervals, all models on the same corners and folds |
| Add Euro 2024 (optional) | Not added. Generalisation to an unseen tournament is tested with the Euro 2020 → World Cup 2022 holdout |

## Limitations

- The 360 subset has 513 corners and under-represents short corners (Phase 3 selection analysis), so the spatial result may not apply to short corners.
- The zone counts come from one broadcast snapshot at the kick. They show where visible players stand, not their runs or marking.
- Only two tournaments: the World Cup holdout is the only test on an unseen competition.
- The confidence intervals are wide relative to the differences, so small effects cannot be ruled out.

## Reproduction

From the repository root, after Phases 1 and 3:

```
python phase4_modelling.py
```

or, for the whole pipeline, `python main.py` (`python main.py --phase 4` for this phase only). Runtime is about two minutes.

Required packages: pandas, numpy, scikit-learn, matplotlib.

## Generated outputs

All in `outputs/phase4/`:

| File | Contents |
|---|---|
| `summary.csv` | Every comparison: log loss and Brier differences with 95% intervals, and whether the improvement is clear |
| `calibration_all_corners.png` | Calibration, Delivery model, all corners |
| `calibration_360_subset.png` | Calibration, Delivery and Delivery + spatial, 360 subset |
| `calibration_group_stage.png` | Calibration, group stage → knockouts |
| `calibration_euro_2020.png` | Calibration, Euro 2020 → World Cup 2022 |
| `outcome_by_split.csv` | Outcome categories (no shot, shot without goal, goal, own goal) by Phase 1 split |
| `terminal_reason_by_split.csv` | How sequences ended, by Phase 1 split |

ROC-AUC values are printed by the script when it runs.