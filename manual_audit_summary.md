# P6-a Set-Piece Mining on Open Data — Summary of Manual Audit

- Sample rows: 100
- Unique corner IDs: 100
- Duplicate corner IDs: 0
- Unique match IDs represented: 70 (World Cup 2022: 54 sampled corners and Euro 2020: 46 sampled corners)
- Metadata mismatches (team/timestamp/period): 0
- All located sample starts were verified as `Pass` with `pass.type.name = Corner`
- Direct `Shot` / `shot.type.name = Corner` events in the 100-row sample: 0
- Separate scan of all 70 match JSON files found 2 direct corner-shot events and neither of them are represented in the corner sequence, sequence-event or delivery-feature CSVs. See `direct_corner_shots_found.csv`.

## Audit methodology

The original StatsBomb JSON event streams were used. For each sample row, the final UUID component of `corner_id` was matched against the event `id` in the JSON file identified by the name in `raw_match_json`. Match ID, team and timestamp were checked against the sample. Period was cross-checked against `corner_delivery_features.csv` file because the sample CSV itself has no period column. All 100 checks matched.

The main sequence starts at the corner `Pass` event and includes subsequent same-period events until the first applicable boundary: a changed StatsBomb possession/possession team, a stoppage event (including offside/period end/injury stoppage), a `Foul Committed` event, a new set-piece pass or the 15-second cap. `play_pattern = From Corner` was not used as a boundary. Shots were not treated as sequence-ending events. Concrete boundary events are included in the recorded event count. When the 15-second cap is reached, no artificial terminal event ID is invented. `manual_sequence_event_count` counts events after the corner, matching the convention in the supplied `sequence_event_count` (the corner event itself is excluded).

The 10-, 20- and 60-second shot checks were calculated independently with each stopping at the first possession/stoppage/restart boundary. The 60-second value means a shot by the attacking team within the same uninterrupted possession, not a shot after a possession change. Wilson score 95% binomial confidence intervals are reported below.

The extraction comparison uses event UUIDs. The original captured event IDs were compared with the reconstructed primary-sequence IDs including a concrete boundary event when present. An extraction was marked correct only when the event-ID sets matched exactly. A sequence was not accepted just because its outcome label matched.

- Total sampled corners: 100
- Correct original extractions: 25
- Incorrect original extractions: 75

### Main categories for errors

| Category                                    | Cases |
| ------------------------------------------- | ----: |
| Stopped too early after first shot          |    31 |
| Stopped too early at 10-event cutoff        |    23 |
| Missed a shot event in the primary sequence |    10 |
| Missed a goal event in the primary sequence |     1 |
| Continued beyond the 15-second boundary     |    10 |
| Other early-stop error                      |     0 |
| Correct                                     |    25 |

The original `terminal_reason` was `10-event cutoff` in 40 sample rows. Of those, 23 were classified as early cutoffs, 5 continued beyond the 15-second boundary, 8 happened to contain the same event set as the 15-second reconstruction and the remaining 4 are counted in the missed-shot/missed-goal categories. The original extraction ended at a first-shot label in 38 cases, 31 of these omitted continuation events after the shot.
Missed shot events in the original captured event lists: 11 cases
Missed goal events: 1 case. The goal is included within the 15-second primary sequence and is not inferred from the old outcome label.

## Sequence outcomes and event characteristics

- Attacking-team goal within the primary 15-second sequence: 3
- Second-phase shot after a clearance within the same possession up to 60 seconds: 23 cases
- Second-phase cases where the later shot event was absent from the old extracted event list: 10
- Short-corner deliveries under the operational `pass.length <= 20m` rule: 28
- Another corner awarded within the primary 15-second sequence: 0
- Foul committed within the primary sequence: 14
- Penalty restart/event within the primary sequence: 0
- Other restart within the primary sequence (free kick, goal kick, throw-in, kick-off): 4
- First-contact contest winner unknown: 64

### Main terminal reasons

| Reason             | Cases |
| ------------------ | ----: |
| 15_second_time_cap |    70 |
| possession_change  |    14 |
| foul_restart       |    14 |
| stoppage           |     2 |

## Shot rates and comparison with professor's benchmark

| Window | Shots/reviewed corners |  Rate | Wilson 95% CI | Prof's reference | Difference |
| ------ | ---------------------: | ----: | ------------: | ---------------: | ---------: |
| 10s    |                 38/100 | 38.0% |   29.1%–47.8% |              34% |    +4.0 pp |
| 15s    |                 42/100 | 42.0% |   32.8%–51.8% |              37% |    +5.0 pp |
| 20s    |                 44/100 | 44.0% |   34.7%–53.8% |              39% |    +5.0 pp |
| 60s    |                 45/100 | 45.0% |   35.6%–54.8% |              41% |    +4.0 pp |

The sample was stratified toward difficult cases such as old cutoff, clearance-then-shot, shot outcome, restart/foul etc.

## First-contact and short-corner interpretation

The literal first player/team to touch the ball can't be determined reliably from these event fields and hence `first_contact_team` is `unknown` for all 100 rows. A team-level winner of the first recorded aerial contest is supported in 36 cases by the first recorded `Duel` being tagged `Aerial Lost` and the opposing team is recorded as the contest winner. In the remaining 64 cases, there is no first recorded aerial duel that establishes a winner or the first recorded duel is a tackle.

I used short corner as StatsBomb `pass.length <= 20m` as the prof did not specify a numeric cutoff. We need to confirm this threshold with the professor. All 100 sample starts are corner passes so the sample itself does not test the separate direct-shot-from-corner category. But a scan of the match JSON files found 2 `Shot` events with `shot.type.name = Corner` that are absent from all three CSV files. These are listed in `direct_corner_shots_found.csv`.

## Corrections

1. Remove the hard 10-event cutoff as a sequence-ending rule. The audit found both early truncations and a small number of cases where the cutoff retained events beyond 15 seconds.
2. Do not terminate a sequence at the first shot. Continue inspecting the same possession until a true boundary or the time cap. 31 cases omitted post-shot continuation and 7 additional cases contained a later shot missed after the first-shot stop.
3. Retain all events after a shot within the relevant sequence including goalkeeper actions, rebounds, clearances, recoveries and second-phase attacks. There were 23 clearance-before-shot cases within the same possession up to 60 seconds.
4. Make shot windows independent (10/15/20/60 secs) and stop each at the first possession/stoppage/restart boundary. Do not use `play_pattern = From Corner` as the boundary.
5. Compare possession IDs and possession teams, and handle period changes, offside, foul/stoppage events and restart pass types explicitly. Do not attribute a later shot after a possession change to the original corner.
6. Keep direct `Shot` events with `shot.type.name = Corner` in a separate starting-event category in the extractor. The 100-row sample contains none but the 70 match JSON scan found 2 such events absent from all CSVs (see `direct_corner_shots_found.csv`).
7. Keep first-contact winner as `unknown` unless the first recorded duel supports a team-level aerial-contest winner. Do not infer literal first contact from `Ball Receipt*` or final possession.
