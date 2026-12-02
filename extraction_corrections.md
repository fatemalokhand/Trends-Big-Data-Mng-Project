# Extraction script corrections

1. Remove the 10-event hard stop: Use a time cap and actual boundaries. In the sample, the old `10-event cutoff` terminal reason appeared 40 times: 23 early stops, 5 overlong captures relative to 15 seconds, 8 event sets that coincided with the 15-second window and 4 cases categorized as missed shot/goal.
2. Do not stop at the first shot: The old extractor stopped at a first-shot label in 38 cases. In 31 it omitted subsequent sequence events and in 7 it also missed a later shot in the same primary sequence.
3. Continue after shots until a real boundary: Include subsequent goalkeeper actions, rebounds, clearances, recoveries and second-phase actions. The audit identified 23 clearance-before-shot cases within the same possession up to 60 seconds.
4. Apply independent 10/15/20/60 sec checks: Each window must stop at the first possession/stoppage/restart boundary and must not cross periods. The 15-second rule remains the main extraction rule.
5. Use possession IDs/teams and explicit restart/stoppage events: Handle period end, offside, foul events and restart pass types. Do not use `play_pattern = From Corner` as a boundary.
6. Keep direct corner shots as a separate starting category: Include `Shot` events with `shot.type.name = Corner`. The 100-row sample contains no such starting event.
7. Do not infer first contact: Record the winner only where the first recorded aerial duel provides evidence otherwise just write `unknown`. The first ball touch and the eventual possession team are different concepts.
8. Persist event UUID evidence and terminal metadata: Store the actual terminal event ID/type/reason and all event IDs in the reconstructed sequence so future audits can compare event streams rather than outcome labels alone.
9. Add direct corner shots as their own start category: A scan of the 70 JSON files found 2 `Shot` events with `shot.type.name = Corner` but neither of them appear in `corner_sequences.csv`, `sequence_events_audit.csv` or `corner_delivery_features.csv` files. Their UUIDs and metadata are in `direct_corner_shots_found.csv`.
