# Audit report

Sample: 100 corners (seed 42). Hard cases were sampled on purpose, then the rest at random.

## Sample composition

| Case type | n |
|---|---:|
| direct_corner_shot | 2 |
| short_corner | 15 |
| second_phase_shot | 15 |
| wins_another_corner | 12 |
| penalty_awarded | 2 |
| foul_or_penalty | 10 |
| random | 44 |

## Automated cross-check

A second, independently written implementation re-derives each sequence from the raw JSON.

| Check | Passed | Rate | 95% CI (Wilson) |
|---|---:|---:|---|
| corner_found | 100/100 | 100.0% | 96.3% - 100.0% |
| membership_ok | 100/100 | 100.0% | 96.3% - 100.0% |
| order_ok | 100/100 | 100.0% | 96.3% - 100.0% |
| terminal_ok | 100/100 | 100.0% | 96.3% - 100.0% |
| outcome_ok | 100/100 | 100.0% | 96.3% - 100.0% |
| shot_label_ok | 100/100 | 100.0% | 96.3% - 100.0% |
| cutoff_ok | 100/100 | 100.0% | 96.3% - 100.0% |
| **all checks** | 100/100 | 100.0% | 96.3% - 100.0% |

Failures: none.

Cutoff sensitivity: 1 sampled `shot = 0` corners have an attacking shot in the same possession shortly after the stopping point (correct under the rule).

## Manual review

Not yet filled in. Reviewers mark `events_ok`, `terminal_ok`, `outcome_ok`, `first_contact_ok` as 1/0 in `outputs/manual_audit.csv`, plus `error_type` and `fix_applied` for any 0.
