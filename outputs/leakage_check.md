# Leakage check

`outputs/model_features.csv` is the only table Phase 2 models should read. It keeps IDs, splits, the label `shot`, and two feature groups. `outputs/model_dataset.csv` still has every column, for descriptive tables only.

## Feature groups

- **Pre-kick** (known when the taker strikes the ball): `period`, `minute`, `home_away`, `competition_stage`, `score_diff`, `score_state`, `corner_side`, `mirrored`, `corner_y_m`, `technique`, `delivery_type_prekick`, `pass_height`, `body_part`.
- **End-location** (where the pass ended; for a cleared corner often where a defender met it): `pass_length`, `pass_angle_m`, `end_x`, `end_y_m`, `target_zone`. Fit every model with and without this group.

`delivery_type_prekick` is built from the technique label only. The original `delivery_type` / `is_short` can also use pass length and landing zone, so they were removed. In this data the two agree on 1030/1030 corners.

## Removed (post-kick)

| Column | Comes from |
|---|---|
| `delivery_outcome` | pass.outcome |
| `delivery_completed` | pass.outcome |
| `led_to_shot_assist` | pass.shot_assist / goal_assist / assisted_shot_id |
| `first_contact` | events after the kick |
| `outcome` | sequence result |
| `terminal_reason` | sequence result |
| `goal` | sequence result |
| `sequence_action_count` | sequence length |
| `elapsed_seconds` | sequence length |
| `is_short` | may use end_location (length < 25 and landing outside the box) |
| `delivery_type` | built from is_short, so may use end_location |
| `end_y` | unmirrored end_location (use end_y_m in the end-location group) |
| `pass_angle` | unmirrored (use pass_angle_m) |

`pass.recipient` was never extracted.

## Automated checks

1. No feature column is a known post-kick field or contains a banned name (recipient, outcome, assist, assisted_shot, first_contact, terminal, goal, elapsed, action_count): **pass**.
2. Purity scan: no single feature value with n >= 20 has a 0% or 100% shot rate: **pass**.

The same scan on removed columns shows why they had to go (value: n, shot rate):

- `led_to_shot_assist`: 0: n=839, 16.7%; 1: n=191, 100.0%
- `delivery_completed`: 0: n=567, 13.4%; 1: n=463, 55.1%
- `first_contact`: attack: n=464, 55.0%; defence: n=529, 14.4%; foul: n=22, 0.0%; none: n=15, 0.0%
