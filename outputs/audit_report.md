# Phase 1 audit report

## Original extraction (before corrections)

The team reviewed 100 corners by hand against the raw StatsBomb JSON, comparing event-ID sets. 75 of 100 original extractions were wrong.

| Error category | Cases |
|---|---:|
| stopped_too_early_after_first_shot | 31 |
| correct | 25 |
| stopped_too_early_event_count_cutoff | 23 |
| missed_shot | 10 |
| continued_too_long_past_15s_cap | 10 |
| missed_goal | 1 |

Corrections applied in `extract_corners.py`: no 10-action cap, shots do not end the sequence, possession compared by number and team, explicit restart / foul / offside / stoppage / period boundaries, direct corner shots kept as a separate category, first contact as the first on-ball action after the kick, and every sequence event ID stored.

## Corrected extraction against the manual audit (regression check, not independent)

These 100 corners were used to find and fix the errors, so agreement here does not estimate accuracy. See `audit_fresh.py` for the independent audit.

Corners found in the new output: 100 of 100

| Check | Agree | Rate | 95% CI |
|---|---:|---:|---|
| Terminal event | 100/100 | 100% | 96% - 100% |
| Event count | 100/100 | 100% | 96% - 100% |
| Shot within 15 s | 100/100 | 100% | 96% - 100% |
| Shot within 10 / 20 / 60 s | 100/100 | 100% | 96% - 100% |
| Goal | 100/100 | 100% | 96% - 100% |
| All checks | 100/100 | 100% | 96% - 100% |


The manual sample was stratified toward difficult cases (old cutoff, shot outcome, clearance then shot, ground pass, foul or restart, missing technique), so its shot rate is higher than the full-data rate.

## Hard cases (Part B)

The manual sample contains no corner that wins another corner and no penalty. `outputs/audit_addendum.csv` lists 37 corners from outside the sample:

| Hard case | Corners |
|---|---:|
| won_another_corner | 6 |
| penalty_awarded | 4 |
| own_goal | 2 |
| short_corner | 5 |
| second_phase_shot_after_clearance | 5 |
| foul_by_defence | 5 |
| foul_by_attack | 5 |
| multiple_shots | 5 |

Status: reviewed 37 of 37 in `audit_addendum_reviewed.csv`; 0 wrong.
