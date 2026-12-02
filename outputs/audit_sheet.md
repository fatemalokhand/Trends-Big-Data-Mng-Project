# Corner audit sheet (manual review)

For each block, open the raw match JSON (or read the rows below, which come from it) and check: (1) the listed events are exactly the raw events after the corner, in order; (2) the sequence stops at the right event; (3) the outcome and `shot` label are right; (4) first contact is right. Record your marks in `outputs/manual_audit.csv`.

## 1. World Cup 2022_3857258_e51adb42-5138-49bc-a974-06f3acd44e75

Case: **direct_corner_shot** | team: Brazil | delivery: direct_shot -> goal | outcome: `shot_no_goal` | reason: `direct_corner_shot` | shot: 1 | first contact: attack | 0.0 s, 0 actions

| # | raw index | type | team | time | possession | detail |
|---|-----------|------|------|------|------------|--------|
| 0 | 535 | Corner | Brazil | 00:12:53.811 | 30 | direct_shot -> goal |
| next 1 (excluded) | 536 | Goal Keeper | Serbia | 00:12:55.143 | 30 |  |
| next 2 (excluded) | 537 | Pass | Brazil | 00:13:24.357 | 31 | Corner |
| next 3 (excluded) | 538 | Goal Keeper | Serbia | 00:13:26.045 | 32 |  |

## 2. World Cup 2022_3857264_530b01f6-fd0d-4c7d-96c6-2d4443005a6d

Case: **direct_corner_shot** | team: Argentina | delivery: direct_shot -> goal | outcome: `shot_no_goal` | reason: `direct_corner_shot` | shot: 1 | first contact: attack | 0.0 s, 0 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1298 | Corner | Argentina | 00:32:17.089 | 57 | direct_shot -> goal |
| next 1 (excluded) | 1299 | Goal Keeper | Poland | 00:32:18.554 | 57 |  |
| next 2 (excluded) | 1300 | Pass | Argentina | 00:32:54.848 | 58 | Corner |
| next 3 (excluded) | 1301 | Clearance | Poland | 00:32:55.972 | 58 |  |

## 3. World Cup 2022_3869552_c2c17bfa-57d7-4313-9d18-51d23bb8ae0d

Case: **short_corner** | team: Morocco | delivery: short -> outside_box | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 6.6 s, 6 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3461 | Corner | Morocco | 00:48:00.791 | 147 | short -> outside_box |
| 1 | 3462 | Ball Receipt* | Morocco | 00:48:02.114 | 147 |  |
| 2 | 3463 | Carry | Morocco | 00:48:02.114 | 147 |  |
| 3 | 3464 | Pass | Morocco | 00:48:03.404 | 147 | Incomplete |
| 4 | 3465 | Clearance | France | 00:48:04.848 | 147 |  |
| 5 | 3466 | Ball Recovery | Morocco | 00:48:06.285 | 147 |  |
| 6 | 3467 | Carry | Morocco | 00:48:06.285 | 147 |  |
| 7 | 3468 | Shot | Morocco | 00:48:07.372 | 147 | Blocked |
| next 1 (excluded) | 3469 | Block | France | 00:48:07.696 | 147 |  |
| next 2 (excluded) | 3470 | Goal Keeper | France | 00:48:07.919 | 147 |  |
| next 3 (excluded) | 3471 | Clearance | France | 00:48:09.329 | 147 |  |

## 4. Euro 2020_3794692_043e3883-c6a6-40eb-bc16-1352a94a56c6

Case: **short_corner** | team: Ukraine | delivery: short -> outside_box | outcome: `no_shot` | reason: `action_cutoff` | shot: 0 | first contact: attack | 14.9 s, 10 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 4298 | Corner | Ukraine | 00:16:29.029 | 142 | short -> outside_box |
| 1 | 4299 | Ball Receipt* | Ukraine | 00:16:30.446 | 142 |  |
| 2 | 4300 | Carry | Ukraine | 00:16:30.446 | 142 |  |
| 3 | 4301 | Pass | Ukraine | 00:16:31.304 | 142 |  |
| 4 | 4302 | Ball Receipt* | Ukraine | 00:16:33.354 | 142 |  |
| 5 | 4303 | Carry | Ukraine | 00:16:33.354 | 142 |  |
| 6 | 4304 | Pass | Ukraine | 00:16:34.783 | 142 |  |
| 7 | 4305 | Ball Receipt* | Ukraine | 00:16:36.088 | 142 |  |
| 8 | 4306 | Carry | Ukraine | 00:16:36.088 | 142 |  |
| 9 | 4307 | Pass | Ukraine | 00:16:37.139 | 142 | Incomplete |
| 10 | 4308 | Clearance | Sweden | 00:16:38.244 | 142 |  |
| 11 | 4309 | Pass | Ukraine | 00:16:40.727 | 142 | Recovery |
| 12 | 4310 | Ball Receipt* | Ukraine | 00:16:42.517 | 142 |  |
| 13 | 4311 | Carry | Ukraine | 00:16:42.517 | 142 |  |
| 14 | 4312 | Pass | Ukraine | 00:16:43.886 | 142 |  |
| next 1 (excluded) | 4313 | Ball Receipt* | Ukraine | 00:16:44.747 | 142 |  |
| next 2 (excluded) | 4314 | Carry | Ukraine | 00:16:44.747 | 142 |  |
| next 3 (excluded) | 4315 | Pass | Ukraine | 00:16:46.084 | 142 |  |

## 5. Euro 2020_3794688_bc6c9aee-0814-489c-ba19-7599b8f7bb9e

Case: **short_corner** | team: Germany | delivery: short -> near_box_wide | outcome: `restart` | reason: `restart_throw-in` | shot: 0 | first contact: attack | 4.6 s, 5 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2305 | Corner | Germany | 00:12:01.644 | 129 | short -> near_box_wide |
| 1 | 2306 | Pressure | England | 00:12:02.934 | 129 |  |
| 2 | 2307 | Ball Receipt* | Germany | 00:12:03.254 | 129 |  |
| 3 | 2308 | Carry | Germany | 00:12:03.254 | 129 |  |
| 4 | 2309 | Pass | Germany | 00:12:03.294 | 129 |  |
| 5 | 2310 | Ball Receipt* | Germany | 00:12:04.317 | 129 |  |
| 6 | 2311 | Carry | Germany | 00:12:04.317 | 129 |  |
| 7 | 2312 | Pressure | England | 00:12:04.825 | 129 |  |
| 8 | 2313 | Pass | Germany | 00:12:05.327 | 129 | Incomplete |
| 9 | 2314 | Clearance | England | 00:12:06.198 | 129 |  |
| next 1 (excluded) | 2315 | Pass | Germany | 00:12:18.202 | 130 | Throw-in |
| next 2 (excluded) | 2316 | Pressure | England | 00:12:19.020 | 130 |  |
| next 3 (excluded) | 2317 | Ball Receipt* | Germany | 00:12:19.259 | 130 |  |

## 6. Euro 2020_3794686_28c7d7e2-d58f-4d26-b0ac-cef7a7044b9c

Case: **short_corner** | team: Spain | delivery: short -> edge_of_box | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: attack | 5.6 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 629 | Corner | Spain | 00:15:46.315 | 28 | short -> edge_of_box |
| 1 | 630 | Ball Receipt* | Spain | 00:15:48.370 | 28 |  |
| 2 | 631 | Carry | Spain | 00:15:48.370 | 28 |  |
| 3 | 632 | Pass | Spain | 00:15:49.126 | 28 |  |
| 4 | 633 | Ball Receipt* | Spain | 00:15:50.817 | 28 |  |
| 5 | 634 | Pass | Spain | 00:15:50.817 | 28 | Incomplete |
| 6 | 635 | Ball Receipt* | Spain | 00:15:51.935 | 28 |  |
| 7 | 636 | Clearance | Croatia | 00:15:51.935 | 28 |  |
| next 1 (excluded) | 637 | Pass | Spain | 00:16:12.056 | 29 | Corner |
| next 2 (excluded) | 638 | Ball Receipt* | Spain | 00:16:13.474 | 29 |  |
| next 3 (excluded) | 639 | Carry | Spain | 00:16:13.474 | 29 |  |

## 7. Euro 2020_3788765_90e5626f-6e27-4c59-80a8-56c7d6609bfb

Case: **short_corner** | team: Turkey | delivery: short -> outside_box | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 3.3 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3767 | Corner | Turkey | 00:48:00.236 | 185 | short -> outside_box |
| 1 | 3768 | Ball Receipt* | Turkey | 00:48:01.357 | 185 |  |
| 2 | 3769 | Pass | Turkey | 00:48:02.325 | 185 |  |
| 3 | 3770 | Ball Receipt* | Turkey | 00:48:03.518 | 185 |  |
| 4 | 3771 | Shot | Turkey | 00:48:03.558 | 185 | Blocked |
| next 1 (excluded) | 3772 | Block | Switzerland | 00:48:03.568 | 185 |  |
| next 2 (excluded) | 3773 | Goal Keeper | Switzerland | 00:48:03.688 | 185 |  |
| next 3 (excluded) | 3774 | Pass | Turkey | 00:48:28.375 | 186 | Corner |

## 8. World Cup 2022_3869519_bc70b10a-3a5b-4178-ac26-71e4af7b4978

Case: **short_corner** | team: Croatia | delivery: short -> outside_box | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 7.4 s, 8 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 762 | Corner | Croatia | 00:15:45.001 | 29 | short -> outside_box |
| 1 | 763 | Pressure | Argentina | 00:15:46.041 | 29 |  |
| 2 | 764 | Ball Receipt* | Croatia | 00:15:46.163 | 29 |  |
| 3 | 765 | Carry | Croatia | 00:15:46.163 | 29 |  |
| 4 | 766 | Pass | Croatia | 00:15:46.243 | 29 |  |
| 5 | 767 | Ball Receipt* | Croatia | 00:15:47.486 | 29 |  |
| 6 | 768 | Carry | Croatia | 00:15:47.486 | 29 |  |
| 7 | 769 | Pass | Croatia | 00:15:48.738 | 29 |  |
| 8 | 770 | Ball Receipt* | Croatia | 00:15:49.841 | 29 |  |
| 9 | 771 | Carry | Croatia | 00:15:49.841 | 29 |  |
| 10 | 772 | Pass | Croatia | 00:15:49.975 | 29 |  |
| 11 | 773 | Ball Receipt* | Croatia | 00:15:52.360 | 29 |  |
| 12 | 774 | Duel | Argentina | 00:15:52.400 | 29 |  |
| 13 | 775 | Shot | Croatia | 00:15:52.400 | 29 | Off T |
| next 1 (excluded) | 776 | Goal Keeper | Argentina | 00:15:53.335 | 29 |  |
| next 2 (excluded) | 777 | Pass | Argentina | 00:16:51.680 | 30 | Goal Kick |
| next 3 (excluded) | 778 | Pressure | Croatia | 00:16:54.859 | 30 |  |

## 9. Euro 2020_3788760_cfd4f23f-d741-4c06-b08a-bae34d6d117f

Case: **short_corner** | team: Croatia | delivery: short -> near_box_wide | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 3.9 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 784 | Corner | Croatia | 00:22:40.859 | 46 | short -> near_box_wide |
| 1 | 785 | Pressure | Czech Republic | 00:22:41.761 | 46 |  |
| 2 | 786 | Ball Receipt* | Croatia | 00:22:42.365 | 46 |  |
| 3 | 787 | Pass | Croatia | 00:22:42.365 | 46 |  |
| 4 | 788 | Ball Receipt* | Croatia | 00:22:43.469 | 46 |  |
| 5 | 789 | Pass | Croatia | 00:22:43.469 | 46 |  |
| 6 | 790 | Ball Receipt* | Croatia | 00:22:44.742 | 46 |  |
| 7 | 791 | Shot | Croatia | 00:22:44.742 | 46 | Saved |
| next 1 (excluded) | 792 | Goal Keeper | Czech Republic | 00:22:45.564 | 46 |  |
| next 2 (excluded) | 793 | Pass | Czech Republic | 00:23:03.769 | 47 |  |
| next 3 (excluded) | 794 | Pressure | Croatia | 00:23:07.677 | 47 |  |

## 10. World Cup 2022_3869253_6c15be4d-df9e-4c11-ad20-5e9cd88d0175

Case: **short_corner** | team: South Korea | delivery: short -> outside_box | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 6.6 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 560 | Corner | South Korea | 00:16:34.302 | 24 | short -> outside_box |
| 1 | 561 | Ball Receipt* | South Korea | 00:16:35.491 | 24 |  |
| 2 | 562 | Carry | South Korea | 00:16:35.491 | 24 |  |
| 3 | 563 | Pass | South Korea | 00:16:36.783 | 24 |  |
| 4 | 564 | Ball Receipt* | South Korea | 00:16:38.481 | 24 |  |
| 5 | 565 | Carry | South Korea | 00:16:38.481 | 24 |  |
| 6 | 566 | Shot | South Korea | 00:16:40.878 | 24 | Off T |
| next 1 (excluded) | 567 | Goal Keeper | Brazil | 00:16:41.764 | 24 |  |
| next 2 (excluded) | 568 | Pass | Brazil | 00:16:57.560 | 25 | Goal Kick |
| next 3 (excluded) | 569 | Ball Receipt* | Brazil | 00:16:59.732 | 25 |  |

## 11. World Cup 2022_3857291_3f136e08-487e-4dd4-874a-5bc2f568a97c

Case: **short_corner** | team: Spain | delivery: short -> outside_box | outcome: `no_shot` | reason: `action_cutoff` | shot: 0 | first contact: attack | 11.4 s, 10 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2562 | Corner | Spain | 00:07:03.910 | 80 | short -> outside_box |
| 1 | 2563 | Ball Receipt* | Spain | 00:07:04.527 | 80 |  |
| 2 | 2564 | Carry | Spain | 00:07:04.527 | 80 |  |
| 3 | 2565 | Pass | Spain | 00:07:06.145 | 80 |  |
| 4 | 2566 | Ball Receipt* | Spain | 00:07:07.127 | 80 |  |
| 5 | 2567 | Carry | Spain | 00:07:07.127 | 80 |  |
| 6 | 2568 | Pressure | Costa Rica | 00:07:08.181 | 80 |  |
| 7 | 2569 | Pass | Spain | 00:07:08.632 | 80 |  |
| 8 | 2570 | Ball Receipt* | Spain | 00:07:09.674 | 80 |  |
| 9 | 2571 | Carry | Spain | 00:07:09.674 | 80 |  |
| 10 | 2572 | Pass | Spain | 00:07:10.335 | 80 |  |
| 11 | 2573 | Ball Receipt* | Spain | 00:07:11.198 | 80 |  |
| 12 | 2574 | Carry | Spain | 00:07:11.198 | 80 |  |
| 13 | 2575 | Pass | Spain | 00:07:12.821 | 80 |  |
| 14 | 2576 | Ball Receipt* | Spain | 00:07:14.851 | 80 |  |
| 15 | 2577 | Carry | Spain | 00:07:14.851 | 80 |  |
| 16 | 2578 | Pass | Spain | 00:07:15.343 | 80 | Incomplete |
| next 1 (excluded) | 2579 | Clearance | Costa Rica | 00:07:15.963 | 80 |  |
| next 2 (excluded) | 2580 | Ball Recovery | Costa Rica | 00:07:16.927 | 80 |  |
| next 3 (excluded) | 2581 | Carry | Costa Rica | 00:07:16.927 | 80 |  |

## 12. Euro 2020_3788758_b22d64ca-c618-4570-88f2-8164e4ff2f11

Case: **short_corner** | team: North Macedonia | delivery: short -> outside_box | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 13.3 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2172 | Corner | North Macedonia | 00:08:59.730 | 103 | short -> outside_box |
| 1 | 2173 | Ball Receipt* | North Macedonia | 00:09:03.628 | 103 |  |
| 2 | 2174 | Pass | North Macedonia | 00:09:10.884 | 103 |  |
| 3 | 2175 | Ball Receipt* | North Macedonia | 00:09:12.215 | 103 |  |
| 4 | 2176 | Carry | North Macedonia | 00:09:12.215 | 103 |  |
| 5 | 2177 | Shot | North Macedonia | 00:09:13.039 | 103 | Saved to Post |
| next 1 (excluded) | 2178 | Goal Keeper | Ukraine | 00:09:13.956 | 103 |  |
| next 2 (excluded) | 2179 | Pressure | North Macedonia | 00:09:15.739 | 103 |  |
| next 3 (excluded) | 2180 | Foul Committed | Ukraine | 00:09:16.847 | 103 |  |

## 13. World Cup 2022_3857299_9ae935a1-f36d-4981-894d-bb6cdd6da52f

Case: **short_corner** | team: South Korea | delivery: short -> outside_box | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 5.3 s, 6 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 208 | Corner | South Korea | 00:07:09.016 | 18 | short -> outside_box |
| 1 | 209 | Ball Receipt* | South Korea | 00:07:09.515 | 18 |  |
| 2 | 210 | Carry | South Korea | 00:07:09.515 | 18 |  |
| 3 | 211 | Pass | South Korea | 00:07:10.875 | 18 | Incomplete |
| 4 | 212 | Clearance | Ghana | 00:07:11.982 | 18 |  |
| 5 | 213 | Ball Recovery | South Korea | 00:07:13.156 | 18 |  |
| 6 | 214 | Carry | South Korea | 00:07:13.156 | 18 |  |
| 7 | 215 | Shot | South Korea | 00:07:14.286 | 18 | Blocked |
| next 1 (excluded) | 216 | Block | Ghana | 00:07:14.310 | 18 |  |
| next 2 (excluded) | 217 | Goal Keeper | Ghana | 00:07:14.360 | 18 |  |
| next 3 (excluded) | 218 | Pass | South Korea | 00:07:48.509 | 19 | Corner |

## 14. World Cup 2022_3857269_90de6992-0f7f-4af5-bc6b-85faa2e10c33

Case: **short_corner** | team: Brazil | delivery: short -> outside_box | outcome: `possession_loss` | reason: `possession_change` | shot: 0 | first contact: attack | 11.9 s, 7 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1713 | Corner | Brazil | 00:37:30.506 | 67 | short -> outside_box |
| 1 | 1714 | Ball Receipt* | Brazil | 00:37:31.686 | 67 |  |
| 2 | 1715 | Carry | Brazil | 00:37:31.686 | 67 |  |
| 3 | 1716 | Pass | Brazil | 00:37:32.185 | 67 |  |
| 4 | 1717 | Ball Receipt* | Brazil | 00:37:34.042 | 67 |  |
| 5 | 1718 | Carry | Brazil | 00:37:34.042 | 67 |  |
| 6 | 1719 | Pass | Brazil | 00:37:35.099 | 67 |  |
| 7 | 1720 | Ball Receipt* | Brazil | 00:37:36.221 | 67 |  |
| 8 | 1721 | Carry | Brazil | 00:37:36.221 | 67 |  |
| 9 | 1722 | Pressure | Switzerland | 00:37:38.684 | 67 |  |
| 10 | 1723 | Pass | Brazil | 00:37:40.932 | 67 | Incomplete |
| 11 | 1724 | Ball Receipt* | Brazil | 00:37:42.401 | 67 |  |
| 12 | 1725 | Goal Keeper | Switzerland | 00:37:42.401 | 68 |  |
| next 1 (excluded) | 1726 | Carry | Switzerland | 00:37:42.401 | 68 |  |
| next 2 (excluded) | 1727 | Pass | Switzerland | 00:37:47.096 | 68 |  |
| next 3 (excluded) | 1728 | Ball Receipt* | Switzerland | 00:37:49.253 | 68 |  |

## 15. Euro 2020_3788750_c78d9842-773c-4b6c-afaa-602885db39bc

Case: **short_corner** | team: Spain | delivery: short -> outside_box | outcome: `possession_loss` | reason: `possession_change` | shot: 0 | first contact: attack | 6.2 s, 5 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 965 | Corner | Spain | 00:24:57.164 | 39 | short -> outside_box |
| 1 | 966 | Ball Receipt* | Spain | 00:24:58.497 | 39 |  |
| 2 | 967 | Carry | Spain | 00:24:58.497 | 39 |  |
| 3 | 968 | Pass | Spain | 00:24:59.597 | 39 | Incomplete |
| 4 | 969 | Ball Receipt* | Spain | 00:25:01.359 | 39 |  |
| 5 | 970 | Duel | Spain | 00:25:01.359 | 39 |  |
| 6 | 971 | Clearance | Sweden | 00:25:01.359 | 39 |  |
| 7 | 972 | Pass | Sweden | 00:25:03.320 | 40 | Recovery |
| next 1 (excluded) | 973 | Ball Receipt* | Sweden | 00:25:03.947 | 40 |  |
| next 2 (excluded) | 974 | Carry | Sweden | 00:25:03.947 | 40 |  |
| next 3 (excluded) | 975 | Pass | Sweden | 00:25:05.042 | 40 |  |

## 16. Euro 2020_3788749_28e8ccca-0e55-4264-a59b-37382fb45dae

Case: **short_corner** | team: Poland | delivery: short -> outside_box | outcome: `restart` | reason: `restart_goal_kick` | shot: 0 | first contact: attack | 10.6 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2464 | Corner | Poland | 00:13:28.195 | 102 | short -> outside_box |
| 1 | 2465 | Ball Receipt* | Poland | 00:13:29.415 | 102 |  |
| 2 | 2466 | Carry | Poland | 00:13:29.415 | 102 |  |
| 3 | 2467 | Pressure | Slovakia | 00:13:30.162 | 102 |  |
| 4 | 2468 | Pass | Poland | 00:13:31.042 | 102 |  |
| 5 | 2469 | Ball Receipt* | Poland | 00:13:33.201 | 102 |  |
| 6 | 2470 | Pass | Poland | 00:13:33.201 | 102 | Out |
| 7 | 2471 | Pressure | Poland | 00:13:38.197 | 102 |  |
| 8 | 2472 | Shield | Slovakia | 00:13:38.755 | 102 |  |
| next 1 (excluded) | 2473 | Pass | Slovakia | 00:14:14.393 | 103 | Goal Kick |
| next 2 (excluded) | 2474 | Ball Receipt* | Slovakia | 00:14:17.936 | 103 |  |
| next 3 (excluded) | 2475 | Pass | Poland | 00:14:17.936 | 103 | Interception |

## 17. Euro 2020_3788759_97271afe-4ceb-4b04-b0c0-8b4c1631ab89

Case: **short_corner** | team: Scotland | delivery: short -> near_box_wide | outcome: `no_shot` | reason: `time_cutoff` | shot: 0 | first contact: attack | 8.4 s, 7 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1573 | Corner | Scotland | 00:44:21.675 | 70 | short -> near_box_wide |
| 1 | 1574 | Ball Receipt* | Scotland | 00:44:23.171 | 70 |  |
| 2 | 1575 | Pass | Scotland | 00:44:23.171 | 70 |  |
| 3 | 1576 | Ball Receipt* | Scotland | 00:44:24.711 | 70 |  |
| 4 | 1577 | Pass | Scotland | 00:44:24.711 | 70 |  |
| 5 | 1578 | Ball Receipt* | Scotland | 00:44:27.881 | 70 |  |
| 6 | 1579 | Duel | England | 00:44:27.881 | 70 |  |
| 7 | 1580 | Pass | Scotland | 00:44:27.881 | 70 | Incomplete |
| 8 | 1581 | Pressure | Scotland | 00:44:28.740 | 70 |  |
| 9 | 1582 | Ball Receipt* | Scotland | 00:44:29.076 | 70 |  |
| 10 | 1583 | Ball Recovery | England | 00:44:29.076 | 70 |  |
| 11 | 1584 | Carry | England | 00:44:29.076 | 70 |  |
| 12 | 1585 | Pass | England | 00:44:30.117 | 70 | Incomplete |
| next 1 (excluded) | 1586 | Ball Recovery | Scotland | 00:44:37.311 | 70 |  |
| next 2 (excluded) | 1587 | Carry | Scotland | 00:44:37.311 | 70 |  |
| next 3 (excluded) | 1588 | Pass | Scotland | 00:44:38.503 | 70 |  |

## 18. Euro 2020_3788776_e2af6130-2bc0-4cbb-99a8-fda42a5e1af7

Case: **second_phase_shot** | team: Sweden | delivery: inswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 4.2 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1617 | Corner | Sweden | 00:04:57.066 | 100 | inswinging -> penalty_spot_area |
| 1 | 1618 | Goal Keeper | Poland | 00:04:58.534 | 100 |  |
| 2 | 1619 | Ball Recovery | Sweden | 00:05:01.244 | 100 |  |
| 3 | 1620 | Duel | Poland | 00:05:01.297 | 100 |  |
| 4 | 1621 | Shot | Sweden | 00:05:01.297 | 100 | Off T |
| next 1 (excluded) | 1622 | Goal Keeper | Poland | 00:05:02.642 | 100 |  |
| next 2 (excluded) | 1623 | Pass | Poland | 00:05:07.855 | 101 | Goal Kick |
| next 3 (excluded) | 1624 | Ball Receipt* | Poland | 00:05:11.643 | 101 |  |

## 19. Euro 2020_3794686_b71f47a1-172a-48de-8f8d-651e7c5540fe

Case: **second_phase_shot** | team: Spain | delivery: outswinging -> central_six_yard | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 4.9 s, 5 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1484 | Corner | Spain | 00:36:24.640 | 70 | outswinging -> central_six_yard |
| 1 | 1485 | Clearance | Croatia | 00:36:26.060 | 70 |  |
| 2 | 1486 | Ball Recovery | Spain | 00:36:26.985 | 70 |  |
| 3 | 1487 | Carry | Spain | 00:36:26.985 | 70 |  |
| 4 | 1488 | Pass | Spain | 00:36:27.628 | 70 |  |
| 5 | 1489 | Ball Receipt* | Spain | 00:36:29.513 | 70 |  |
| 6 | 1490 | Shot | Spain | 00:36:29.513 | 70 | Wayward |
| next 1 (excluded) | 1491 | Goal Keeper | Croatia | 00:36:30.034 | 70 |  |
| next 2 (excluded) | 1492 | Block | Spain | 00:36:30.056 | 70 |  |
| next 3 (excluded) | 1493 | Ball Recovery | Spain | 00:36:30.096 | 70 |  |

## 20. World Cup 2022_3857279_b8824dd2-4067-47ca-a86b-f206525c46de

Case: **second_phase_shot** | team: France | delivery: inswinging -> penalty_spot_area | outcome: `goal` | reason: `shot` | shot: 1 | first contact: defence | 8.6 s, 5 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1001 | Corner | France | 00:25:53.672 | 40 | inswinging -> penalty_spot_area |
| 1 | 1002 | Clearance | Australia | 00:25:54.983 | 40 |  |
| 2 | 1003 | Pass | France | 00:25:58.404 | 40 | Recovery |
| 3 | 1004 | Ball Receipt* | France | 00:25:59.482 | 40 |  |
| 4 | 1005 | Carry | France | 00:25:59.482 | 40 |  |
| 5 | 1006 | Pass | France | 00:26:00.603 | 40 |  |
| 6 | 1007 | Ball Receipt* | France | 00:26:02.241 | 40 |  |
| 7 | 1008 | Shot | France | 00:26:02.241 | 40 | Goal |
| next 1 (excluded) | 1009 | Goal Keeper | Australia | 00:26:03.248 | 40 |  |
| next 2 (excluded) | 1010 | Pass | Australia | 00:27:12.305 | 41 | Kick Off |
| next 3 (excluded) | 1011 | Ball Receipt* | Australia | 00:27:13.616 | 41 |  |

## 21. World Cup 2022_3857300_dca0952c-b5c4-4a26-870e-473477a1b5a9

Case: **second_phase_shot** | team: Argentina | delivery: outswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 12.4 s, 9 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3186 | Corner | Argentina | 00:54:51.210 | 153 | outswinging -> penalty_spot_area |
| 1 | 3187 | Ball Receipt* | Argentina | 00:54:53.327 | 153 |  |
| 2 | 3188 | Duel | Argentina | 00:54:53.327 | 153 |  |
| 3 | 3189 | Clearance | Saudi Arabia | 00:54:53.327 | 153 |  |
| 4 | 3190 | Duel | Argentina | 00:54:55.343 | 153 |  |
| 5 | 3191 | Clearance | Saudi Arabia | 00:54:55.343 | 153 |  |
| 6 | 3192 | Pass | Argentina | 00:54:57.444 | 153 | Recovery |
| 7 | 3193 | Ball Receipt* | Argentina | 00:54:59.807 | 153 |  |
| 8 | 3194 | Carry | Argentina | 00:54:59.807 | 153 |  |
| 9 | 3195 | Pass | Argentina | 00:55:01.517 | 153 |  |
| 10 | 3196 | Ball Receipt* | Argentina | 00:55:03.562 | 153 |  |
| 11 | 3197 | Duel | Saudi Arabia | 00:55:03.562 | 153 |  |
| 12 | 3198 | Shot | Argentina | 00:55:03.562 | 153 | Saved |
| next 1 (excluded) | 3199 | Goal Keeper | Saudi Arabia | 00:55:04.495 | 154 |  |
| next 2 (excluded) | 3200 | Pass | Saudi Arabia | 00:55:17.843 | 155 |  |
| next 3 (excluded) | 3201 | Pressure | Argentina | 00:55:20.423 | 155 |  |

## 22. Euro 2020_3788744_a5580b33-e037-44d2-a4c5-503d0990f764

Case: **second_phase_shot** | team: Wales | delivery: straight -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 3.4 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2014 | Corner | Wales | 00:15:26.665 | 101 | straight -> penalty_spot_area |
| 1 | 2015 | Clearance | Switzerland | 00:15:28.197 | 101 |  |
| 2 | 2016 | Ball Recovery | Wales | 00:15:28.988 | 101 |  |
| 3 | 2017 | Carry | Wales | 00:15:28.988 | 101 |  |
| 4 | 2018 | Shot | Wales | 00:15:30.047 | 101 | Blocked |
| next 1 (excluded) | 2019 | Block | Switzerland | 00:15:30.290 | 101 |  |
| next 2 (excluded) | 2020 | Goal Keeper | Switzerland | 00:15:30.370 | 101 |  |
| next 3 (excluded) | 2021 | Pass | Wales | 00:15:59.045 | 102 | Corner |

## 23. World Cup 2022_3857296_28e674f3-dfce-4afc-9b86-d1965ee635e2

Case: **second_phase_shot** | team: Belgium | delivery: outswinging -> near_post | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 3.0 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2270 | Corner | Belgium | 00:02:51.608 | 79 | outswinging -> near_post |
| 1 | 2271 | Clearance | Croatia | 00:02:52.775 | 79 |  |
| 2 | 2272 | Ball Recovery | Belgium | 00:02:54.422 | 79 |  |
| 3 | 2273 | Shot | Belgium | 00:02:54.574 | 79 | Wayward |
| next 1 (excluded) | 2274 | Goal Keeper | Croatia | 00:02:54.868 | 79 |  |
| next 2 (excluded) | 2275 | Clearance | Croatia | 00:02:55.522 | 79 |  |
| next 3 (excluded) | 2276 | Clearance | Croatia | 00:02:56.031 | 79 |  |

## 24. Euro 2020_3788776_bb0cfe19-3746-4d00-9a22-217b1d0165fb

Case: **second_phase_shot** | team: Poland | delivery: inswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 3.6 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2425 | Corner | Poland | 00:35:11.135 | 144 | inswinging -> penalty_spot_area |
| 1 | 2426 | Clearance | Sweden | 00:35:13.066 | 144 |  |
| 2 | 2427 | Error | Sweden | 00:35:13.103 | 144 |  |
| 3 | 2428 | Ball Recovery | Poland | 00:35:14.600 | 144 |  |
| 4 | 2429 | Shot | Poland | 00:35:14.711 | 144 | Off T |
| next 1 (excluded) | 2430 | Goal Keeper | Sweden | 00:35:15.317 | 144 |  |
| next 2 (excluded) | 2431 | Pass | Sweden | 00:35:47.061 | 145 | Goal Kick |
| next 3 (excluded) | 2432 | Pass | Poland | 00:35:50.830 | 145 | Recovery |

## 25. World Cup 2022_3869253_f5d18e92-4891-4841-a68b-cd47d56d1e8b

Case: **second_phase_shot** | team: South Korea | delivery: inswinging -> near_post | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 8.9 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 938 | Corner | South Korea | 00:24:48.744 | 34 | inswinging -> near_post |
| 1 | 939 | Clearance | Brazil | 00:24:49.721 | 34 |  |
| 2 | 940 | Pass | South Korea | 00:24:54.748 | 34 | Recovery |
| 3 | 941 | Ball Receipt* | South Korea | 00:24:55.863 | 34 |  |
| 4 | 942 | Carry | South Korea | 00:24:55.863 | 34 |  |
| 5 | 943 | Shot | South Korea | 00:24:57.619 | 34 | Saved |
| next 1 (excluded) | 944 | Goal Keeper | Brazil | 00:24:58.908 | 35 |  |
| next 2 (excluded) | 945 | Pass | Brazil | 00:25:02.909 | 36 |  |
| next 3 (excluded) | 946 | Ball Receipt* | Brazil | 00:25:05.394 | 36 |  |

## 26. World Cup 2022_3857292_88ac6d03-e86b-4edd-bc30-fe6b8cf0fe00

Case: **second_phase_shot** | team: Germany | delivery: outswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 12.8 s, 8 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2615 | Corner | Germany | 00:16:29.838 | 118 | outswinging -> penalty_spot_area |
| 1 | 2616 | Clearance | Costa Rica | 00:16:30.929 | 118 |  |
| 2 | 2617 | Pass | Germany | 00:16:33.898 | 118 | Recovery |
| 3 | 2618 | Ball Receipt* | Germany | 00:16:35.153 | 118 |  |
| 4 | 2619 | Carry | Germany | 00:16:35.153 | 118 |  |
| 5 | 2620 | Pressure | Costa Rica | 00:16:35.668 | 118 |  |
| 6 | 2621 | Pass | Germany | 00:16:37.078 | 118 |  |
| 7 | 2622 | Ball Receipt* | Germany | 00:16:39.409 | 118 |  |
| 8 | 2623 | Pass | Germany | 00:16:39.409 | 118 |  |
| 9 | 2624 | Ball Receipt* | Germany | 00:16:41.515 | 118 |  |
| 10 | 2625 | Carry | Germany | 00:16:41.515 | 118 |  |
| 11 | 2626 | Pass | Germany | 00:16:41.879 | 118 |  |
| 12 | 2627 | Ball Receipt* | Germany | 00:16:42.494 | 118 |  |
| 13 | 2628 | Pressure | Costa Rica | 00:16:42.562 | 118 |  |
| 14 | 2629 | Shot | Germany | 00:16:42.607 | 118 | Post |
| next 1 (excluded) | 2630 | Goal Keeper | Costa Rica | 00:16:43.012 | 118 |  |
| next 2 (excluded) | 2631 | Pass | Costa Rica | 00:17:12.807 | 119 | Goal Kick |
| next 3 (excluded) | 2632 | Ball Receipt* | Costa Rica | 00:17:16.960 | 119 |  |

## 27. World Cup 2022_3857267_a663ae78-c466-407e-8b31-5da07044a382

Case: **second_phase_shot** | team: Senegal | delivery: inswinging -> central_six_yard | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 4.4 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 721 | Corner | Senegal | 00:24:16.207 | 39 | inswinging -> central_six_yard |
| 1 | 722 | Goal Keeper | Ecuador | 00:24:17.607 | 39 |  |
| 2 | 723 | Ball Recovery | Senegal | 00:24:19.534 | 39 |  |
| 3 | 724 | Carry | Senegal | 00:24:19.534 | 39 |  |
| 4 | 725 | Shot | Senegal | 00:24:20.572 | 39 | Blocked |
| next 1 (excluded) | 726 | Block | Ecuador | 00:24:20.957 | 39 |  |
| next 2 (excluded) | 727 | Goal Keeper | Ecuador | 00:24:21.182 | 39 |  |
| next 3 (excluded) | 728 | Ball Recovery | Senegal | 00:24:22.306 | 39 |  |

## 28. Euro 2020_3794685_e80baff3-dd6e-435c-a909-65d3332dd1fc

Case: **second_phase_shot** | team: Austria | delivery: outswinging -> central_six_yard | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 2.8 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2803 | Corner | Austria | 00:17:18.296 | 123 | outswinging -> central_six_yard |
| 1 | 2804 | Goal Keeper | Italy | 00:17:19.886 | 123 |  |
| 2 | 2805 | Ball Recovery | Austria | 00:17:21.029 | 123 |  |
| 3 | 2806 | Shot | Austria | 00:17:21.064 | 123 | Wayward |
| next 1 (excluded) | 2807 | Goal Keeper | Italy | 00:17:22.216 | 123 |  |
| next 2 (excluded) | 2808 | Duel | Austria | 00:17:23.852 | 123 |  |
| next 3 (excluded) | 2809 | Clearance | Italy | 00:17:23.852 | 123 |  |

## 29. World Cup 2022_3857269_6d787c5f-c6e5-4a97-a3ad-aaef41273863

Case: **second_phase_shot** | team: Switzerland | delivery: inswinging -> central_six_yard | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 4.5 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2403 | Corner | Switzerland | 00:09:06.010 | 93 | inswinging -> central_six_yard |
| 1 | 2404 | Goal Keeper | Brazil | 00:09:07.398 | 93 |  |
| 2 | 2405 | Duel | Brazil | 00:09:09.503 | 93 |  |
| 3 | 2406 | Pass | Switzerland | 00:09:09.503 | 93 | Recovery |
| 4 | 2407 | Ball Receipt* | Switzerland | 00:09:10.400 | 93 |  |
| 5 | 2408 | Shot | Switzerland | 00:09:10.477 | 93 | Wayward |
| next 1 (excluded) | 2409 | Goal Keeper | Brazil | 00:09:11.457 | 93 |  |
| next 2 (excluded) | 2410 | Ball Recovery | Brazil | 00:09:12.222 | 93 |  |
| next 3 (excluded) | 2411 | Carry | Brazil | 00:09:12.222 | 93 |  |

## 30. World Cup 2022_3857299_4794ed21-6659-40ce-bb60-80d0294e3e03

Case: **second_phase_shot** | team: Ghana | delivery: outswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 2.7 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2828 | Corner | Ghana | 00:37:28.089 | 134 | outswinging -> penalty_spot_area |
| 1 | 2829 | Ball Receipt* | Ghana | 00:37:29.269 | 134 |  |
| 2 | 2830 | Duel | Ghana | 00:37:29.269 | 134 |  |
| 3 | 2831 | Clearance | South Korea | 00:37:29.269 | 134 |  |
| 4 | 2832 | Ball Recovery | Ghana | 00:37:30.720 | 134 |  |
| 5 | 2833 | Shot | Ghana | 00:37:30.832 | 134 | Off T |
| next 1 (excluded) | 2834 | Goal Keeper | South Korea | 00:37:31.717 | 134 |  |
| next 2 (excluded) | 2835 | Tactical Shift | Ghana | 00:37:35.801 | 134 |  |
| next 3 (excluded) | 2836 | Injury Stoppage | South Korea | 00:37:40.341 | 134 |  |

## 31. Euro 2020_3795108_52fd51b0-6fb1-4b96-9d0a-08a4d552a02f

Case: **second_phase_shot** | team: Spain | delivery: short -> outside_box | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 9.5 s, 9 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3040 | Corner | Spain | 00:30:56.093 | 130 | short -> outside_box |
| 1 | 3041 | Ball Receipt* | Spain | 00:30:57.240 | 130 |  |
| 2 | 3042 | Pass | Spain | 00:30:58.255 | 130 |  |
| 3 | 3043 | Ball Receipt* | Spain | 00:30:59.618 | 130 |  |
| 4 | 3044 | Carry | Spain | 00:30:59.618 | 130 |  |
| 5 | 3045 | Pass | Spain | 00:31:00.664 | 130 |  |
| 6 | 3046 | Ball Receipt* | Spain | 00:31:02.034 | 130 |  |
| 7 | 3047 | Carry | Spain | 00:31:02.034 | 130 |  |
| 8 | 3048 | Pass | Spain | 00:31:03.664 | 130 | Incomplete |
| 9 | 3049 | Duel | Spain | 00:31:05.422 | 130 |  |
| 10 | 3050 | Clearance | Switzerland | 00:31:05.422 | 130 |  |
| 11 | 3051 | Ball Recovery | Spain | 00:31:05.602 | 130 |  |
| 12 | 3052 | Shot | Spain | 00:31:05.636 | 130 | Wayward |
| next 1 (excluded) | 3053 | Goal Keeper | Switzerland | 00:31:05.682 | 130 |  |
| next 2 (excluded) | 3054 | Ball Recovery | Switzerland | 00:31:06.924 | 131 |  |
| next 3 (excluded) | 3055 | Pass | Switzerland | 00:31:17.619 | 131 |  |

## 32. Euro 2020_3788741_07fe4cc0-a5ae-4fe7-aa6c-74daaa445214

Case: **second_phase_shot** | team: Italy | delivery: inswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 3.7 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2442 | Corner | Italy | 00:13:08.742 | 135 | inswinging -> penalty_spot_area |
| 1 | 2443 | Ball Receipt* | Italy | 00:13:10.515 | 135 |  |
| 2 | 2444 | Duel | Italy | 00:13:10.515 | 135 |  |
| 3 | 2445 | Clearance | Turkey | 00:13:10.515 | 135 |  |
| 4 | 2446 | Ball Recovery | Italy | 00:13:12.326 | 135 |  |
| 5 | 2447 | Shot | Italy | 00:13:12.483 | 135 | Blocked |
| next 1 (excluded) | 2448 | Block | Turkey | 00:13:12.624 | 135 |  |
| next 2 (excluded) | 2449 | Goal Keeper | Turkey | 00:13:12.664 | 135 |  |
| next 3 (excluded) | 2450 | Pass | Italy | 00:13:13.869 | 135 | Recovery |

## 33. World Cup 2022_3857300_f473656d-09ba-45f0-8beb-feeefa1dbf1d

Case: **wins_another_corner** | team: Argentina | delivery: outswinging -> penalty_spot_area | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: defence | 9.9 s, 9 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3174 | Corner | Argentina | 00:54:27.576 | 152 | outswinging -> penalty_spot_area |
| 1 | 3175 | Clearance | Saudi Arabia | 00:54:29.465 | 152 |  |
| 2 | 3176 | Ball Recovery | Argentina | 00:54:31.355 | 152 |  |
| 3 | 3177 | Carry | Argentina | 00:54:31.355 | 152 |  |
| 4 | 3178 | Pass | Argentina | 00:54:32.816 | 152 |  |
| 5 | 3179 | Ball Receipt* | Argentina | 00:54:34.700 | 152 |  |
| 6 | 3180 | Pass | Argentina | 00:54:34.700 | 152 |  |
| 7 | 3181 | Ball Receipt* | Argentina | 00:54:35.676 | 152 |  |
| 8 | 3182 | Carry | Argentina | 00:54:35.676 | 152 |  |
| 9 | 3183 | Pass | Argentina | 00:54:36.587 | 152 | Incomplete |
| 10 | 3184 | Clearance | Saudi Arabia | 00:54:36.950 | 152 |  |
| 11 | 3185 | Clearance | Saudi Arabia | 00:54:37.496 | 152 |  |
| next 1 (excluded) | 3186 | Pass | Argentina | 00:54:51.210 | 153 | Corner |
| next 2 (excluded) | 3187 | Ball Receipt* | Argentina | 00:54:53.327 | 153 |  |
| next 3 (excluded) | 3188 | Duel | Argentina | 00:54:53.327 | 153 |  |

## 34. World Cup 2022_3857301_ed5735aa-559e-4010-8df5-d04ef575e306

Case: **wins_another_corner** | team: Qatar | delivery: inswinging -> near_post | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: defence | 1.1 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2489 | Corner | Qatar | 00:17:33.004 | 124 | inswinging -> near_post |
| 1 | 2490 | Clearance | Senegal | 00:17:34.142 | 124 |  |
| next 1 (excluded) | 2491 | Pass | Qatar | 00:17:54.363 | 125 | Corner |
| next 2 (excluded) | 2492 | Ball Receipt* | Qatar | 00:17:56.286 | 125 |  |
| next 3 (excluded) | 2493 | Carry | Qatar | 00:17:56.286 | 125 |  |

## 35. Euro 2020_3788776_08013ee4-2a19-41e3-9083-be0900a3d9ef

Case: **wins_another_corner** | team: Sweden | delivery: outswinging -> penalty_spot_area | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: defence | 1.1 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1838 | Corner | Sweden | 00:11:46.075 | 114 | outswinging -> penalty_spot_area |
| 1 | 1839 | Clearance | Poland | 00:11:47.202 | 114 |  |
| next 1 (excluded) | 1840 | Pass | Sweden | 00:12:17.401 | 115 | Corner |
| next 2 (excluded) | 1841 | Ball Receipt* | Sweden | 00:12:20.825 | 115 |  |
| next 3 (excluded) | 1842 | Shot | Sweden | 00:12:20.825 | 115 | Off T |

## 36. World Cup 2022_3857293_bb87cbc7-4f25-4c07-a5ba-f772337a3b9e

Case: **wins_another_corner** | team: Ghana | delivery: inswinging -> near_post | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: defence | 1.2 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1052 | Corner | Ghana | 00:36:44.352 | 66 | inswinging -> near_post |
| 1 | 1053 | Clearance | Uruguay | 00:36:45.582 | 66 |  |
| next 1 (excluded) | 1054 | Pass | Ghana | 00:37:03.268 | 67 | Corner |
| next 2 (excluded) | 1055 | Clearance | Uruguay | 00:37:04.334 | 67 |  |
| next 3 (excluded) | 1056 | Pass | Ghana | 00:37:07.364 | 67 | Recovery |

## 37. World Cup 2022_3857261_da82f168-b466-4da6-94d4-af34d1cf4681

Case: **wins_another_corner** | team: England | delivery: outswinging -> far_box_wide | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: attack | 8.6 s, 6 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1420 | Corner | England | 00:40:28.273 | 67 | outswinging -> far_box_wide |
| 1 | 1421 | Ball Receipt* | England | 00:40:30.902 | 67 |  |
| 2 | 1422 | Pass | England | 00:40:30.942 | 67 | Incomplete |
| 3 | 1423 | Ball Receipt* | England | 00:40:31.528 | 67 |  |
| 4 | 1424 | Ball Recovery | Wales | 00:40:31.528 | 67 |  |
| 5 | 1425 | Pressure | Wales | 00:40:32.428 | 67 |  |
| 6 | 1426 | Pass | England | 00:40:32.594 | 67 | Recovery |
| 7 | 1427 | Ball Receipt* | England | 00:40:34.014 | 67 |  |
| 8 | 1428 | Pass | England | 00:40:34.014 | 67 | Incomplete |
| 9 | 1429 | Ball Receipt* | England | 00:40:36.898 | 67 |  |
| 10 | 1430 | Duel | England | 00:40:36.898 | 67 |  |
| 11 | 1431 | Clearance | Wales | 00:40:36.898 | 67 |  |
| next 1 (excluded) | 1432 | Pass | England | 00:40:59.782 | 68 | Corner |
| next 2 (excluded) | 1433 | Clearance | Wales | 00:41:01.476 | 68 |  |
| next 3 (excluded) | 1434 | Pass | England | 00:41:18.438 | 69 | Throw-in |

## 38. Euro 2020_3795108_7ca62407-f504-42e5-89b7-3ddae51e5572

Case: **wins_another_corner** | team: Switzerland | delivery: short -> outside_box | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: attack | 3.2 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2278 | Corner | Switzerland | 00:10:02.767 | 90 | short -> outside_box |
| 1 | 2279 | Ball Receipt* | Switzerland | 00:10:04.095 | 90 |  |
| 2 | 2280 | Carry | Switzerland | 00:10:04.095 | 90 |  |
| 3 | 2281 | Pass | Switzerland | 00:10:05.296 | 90 | Incomplete |
| 4 | 2282 | Ball Receipt* | Switzerland | 00:10:05.936 | 90 |  |
| 5 | 2283 | Clearance | Spain | 00:10:05.936 | 90 |  |
| next 1 (excluded) | 2284 | Pass | Switzerland | 00:10:26.965 | 91 | Corner |
| next 2 (excluded) | 2285 | Ball Receipt* | Switzerland | 00:10:28.669 | 91 |  |
| next 3 (excluded) | 2286 | Duel | Spain | 00:10:28.699 | 91 |  |

## 39. Euro 2020_3794692_4b4c0b51-69d1-4a1c-b67a-3fbf924698d3

Case: **wins_another_corner** | team: Ukraine | delivery: outswinging -> near_box_wide | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: defence | 0.9 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 4296 | Corner | Ukraine | 00:16:09.400 | 141 | outswinging -> near_box_wide |
| 1 | 4297 | Block | Sweden | 00:16:10.286 | 141 |  |
| next 1 (excluded) | 4298 | Pass | Ukraine | 00:16:29.029 | 142 | Corner |
| next 2 (excluded) | 4299 | Ball Receipt* | Ukraine | 00:16:30.446 | 142 |  |
| next 3 (excluded) | 4300 | Carry | Ukraine | 00:16:30.446 | 142 |  |

## 40. Euro 2020_3788775_8b2f0280-d129-4d56-a883-ac09d024b85f

Case: **wins_another_corner** | team: Spain | delivery: inswinging -> penalty_spot_area | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: attack | 10.0 s, 8 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 868 | Corner | Spain | 00:23:46.395 | 50 | inswinging -> penalty_spot_area |
| 1 | 869 | Ball Receipt* | Spain | 00:23:47.683 | 50 |  |
| 2 | 870 | Miscontrol | Spain | 00:23:47.683 | 50 |  |
| 3 | 871 | Pass | Spain | 00:23:49.204 | 50 | Recovery |
| 4 | 872 | Ball Receipt* | Spain | 00:23:50.006 | 50 |  |
| 5 | 873 | Duel | Spain | 00:23:50.006 | 50 |  |
| 6 | 874 | Clearance | Slovakia | 00:23:50.006 | 50 |  |
| 7 | 875 | Pressure | Slovakia | 00:23:51.048 | 50 |  |
| 8 | 876 | Pass | Spain | 00:23:51.075 | 50 | Recovery |
| 9 | 877 | Ball Receipt* | Spain | 00:23:52.176 | 50 |  |
| 10 | 878 | Clearance | Slovakia | 00:23:52.176 | 50 |  |
| 11 | 879 | Pass | Spain | 00:23:54.155 | 50 | Recovery |
| 12 | 880 | Pressure | Spain | 00:23:55.785 | 50 |  |
| 13 | 881 | Ball Receipt* | Spain | 00:23:56.437 | 50 |  |
| 14 | 882 | Interception | Slovakia | 00:23:56.437 | 50 |  |
| next 1 (excluded) | 883 | Pass | Spain | 00:24:24.493 | 51 | Corner |
| next 2 (excluded) | 884 | Ball Receipt* | Spain | 00:24:25.968 | 51 |  |
| next 3 (excluded) | 885 | Duel | Spain | 00:24:25.968 | 51 |  |

## 41. Euro 2020_3794689_b6bf3a43-0de8-4681-b38c-9480bebb3abf

Case: **wins_another_corner** | team: Denmark | delivery: outswinging -> penalty_spot_area | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: defence | 1.7 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 746 | Corner | Denmark | 00:20:03.776 | 34 | outswinging -> penalty_spot_area |
| 1 | 747 | Ball Receipt* | Denmark | 00:20:05.210 | 34 |  |
| 2 | 748 | Clearance | Wales | 00:20:05.210 | 34 |  |
| 3 | 749 | Block | Denmark | 00:20:05.366 | 34 |  |
| 4 | 750 | Block | Wales | 00:20:05.450 | 34 |  |
| next 1 (excluded) | 751 | Pass | Denmark | 00:20:41.232 | 35 | Corner |
| next 2 (excluded) | 752 | Clearance | Wales | 00:20:42.671 | 35 |  |
| next 3 (excluded) | 753 | Pressure | Wales | 00:20:46.110 | 35 |  |

## 42. World Cup 2022_3869684_474509a3-50a6-40d3-a79d-4ea2bdf8ce20

Case: **wins_another_corner** | team: Morocco | delivery: short -> outside_box | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: attack | 3.6 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1321 | Corner | Morocco | 00:35:55.284 | 63 | short -> outside_box |
| 1 | 1322 | Ball Receipt* | Morocco | 00:35:56.515 | 63 |  |
| 2 | 1323 | Carry | Morocco | 00:35:56.515 | 63 |  |
| 3 | 1324 | Dribble | Morocco | 00:35:58.914 | 63 |  |
| 4 | 1325 | Duel | Croatia | 00:35:58.914 | 63 |  |
| next 1 (excluded) | 1326 | Pass | Morocco | 00:36:18.423 | 64 | Corner |
| next 2 (excluded) | 1327 | Ball Receipt* | Morocco | 00:36:19.592 | 64 |  |
| next 3 (excluded) | 1328 | Duel | Croatia | 00:36:19.592 | 64 |  |

## 43. World Cup 2022_3869321_752818fe-f1fd-44fb-81ae-8c24cc77e541

Case: **wins_another_corner** | team: Argentina | delivery: inswinging -> central_six_yard | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: defence | 1.2 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 4653 | Corner | Argentina | 00:14:51.223 | 217 | inswinging -> central_six_yard |
| 1 | 4654 | Goal Keeper | Netherlands | 00:14:52.416 | 217 |  |
| next 1 (excluded) | 4655 | Pass | Argentina | 00:15:03.169 | 218 | Corner |
| next 2 (excluded) | 4656 | Ball Receipt* | Argentina | 00:15:04.540 | 218 |  |
| next 3 (excluded) | 4657 | Carry | Argentina | 00:15:04.540 | 218 |  |

## 44. Euro 2020_3788771_c1f46e0b-5f18-4f08-8732-4e02e012e271

Case: **wins_another_corner** | team: Croatia | delivery: outswinging -> penalty_spot_area | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: defence | 2.0 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3051 | Corner | Croatia | 00:31:09.041 | 146 | outswinging -> penalty_spot_area |
| 1 | 3052 | Duel | Croatia | 00:31:11.074 | 146 |  |
| 2 | 3053 | Clearance | Scotland | 00:31:11.074 | 146 |  |
| next 1 (excluded) | 3054 | Pass | Croatia | 00:31:49.012 | 147 | Corner |
| next 2 (excluded) | 3055 | Ball Receipt* | Croatia | 00:31:50.099 | 147 |  |
| next 3 (excluded) | 3056 | Duel | Scotland | 00:31:50.105 | 147 |  |

## 45. Euro 2020_3788760_c59fd991-f5a2-4409-af6a-3b15b21d31ad

Case: **penalty_awarded** | team: Czech Republic | delivery: short -> edge_of_box | outcome: `foul_by_defence` | reason: `foul` | shot: 0 | first contact: attack | 6.0 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1249 | Corner | Czech Republic | 00:32:30.157 | 63 | short -> edge_of_box |
| 1 | 1250 | Ball Receipt* | Czech Republic | 00:32:31.868 | 63 |  |
| 2 | 1251 | Carry | Czech Republic | 00:32:31.868 | 63 |  |
| 3 | 1252 | Pass | Czech Republic | 00:32:32.607 | 63 |  |
| 4 | 1253 | Ball Receipt* | Czech Republic | 00:32:34.043 | 63 |  |
| 5 | 1254 | Pass | Czech Republic | 00:32:34.043 | 63 | Unknown |
| 6 | 1255 | Ball Receipt* | Czech Republic | 00:32:35.859 | 63 |  |
| 7 | 1256 | Foul Committed | Croatia | 00:32:36.140 | 63 |  |
| next 1 (excluded) | 1257 | Foul Won | Czech Republic | 00:32:36.140 | 63 |  |
| next 2 (excluded) | 1258 | Injury Stoppage | Croatia | 00:32:47.781 | 63 |  |
| next 3 (excluded) | 1259 | Shot | Czech Republic | 00:36:51.660 | 64 | Goal |

## 46. World Cup 2022_3857300_55e879b1-9c8d-494c-a082-5d0a5bed2679

Case: **penalty_awarded** | team: Argentina | delivery: outswinging -> penalty_spot_area | outcome: `foul_by_defence` | reason: `foul` | shot: 0 | first contact: foul | 1.0 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 209 | Corner | Argentina | 00:05:58.859 | 9 | outswinging -> penalty_spot_area |
| 1 | 210 | Foul Committed | Saudi Arabia | 00:05:59.843 | 9 |  |
| next 1 (excluded) | 211 | Foul Won | Argentina | 00:05:59.843 | 9 |  |
| next 2 (excluded) | 212 | Shot | Argentina | 00:09:15.590 | 10 | Goal |
| next 3 (excluded) | 213 | Goal Keeper | Saudi Arabia | 00:09:16.158 | 10 |  |

## 47. Euro 2020_3788761_3f669e3d-dd8a-40a8-9887-84d0f7290fbb

Case: **foul_or_penalty** | team: Slovakia | delivery: straight -> far_post | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: foul | 2.1 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3823 | Corner | Slovakia | 00:46:45.673 | 131 | straight -> far_post |
| 1 | 3824 | Foul Committed | Slovakia | 00:46:47.821 | 131 |  |
| next 1 (excluded) | 3825 | Foul Won | Sweden | 00:46:47.821 | 131 |  |
| next 2 (excluded) | 3826 | Substitution | Sweden | 00:47:29.979 | 131 |  |
| next 3 (excluded) | 3827 | Pass | Sweden | 00:47:44.128 | 132 | Free Kick |

## 48. World Cup 2022_3857288_ffe801a8-eb76-4c4b-8330-aff6b03ef8f9

Case: **foul_or_penalty** | team: Tunisia | delivery: inswinging -> penalty_spot_area | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: foul | 1.8 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1648 | Corner | Tunisia | 00:01:11.163 | 95 | inswinging -> penalty_spot_area |
| 1 | 1649 | Foul Committed | Tunisia | 00:01:12.994 | 95 |  |
| next 1 (excluded) | 1650 | Foul Won | Australia | 00:01:12.994 | 95 |  |
| next 2 (excluded) | 1651 | Pass | Australia | 00:01:53.163 | 96 | Free Kick |
| next 3 (excluded) | 1652 | Ball Receipt* | Australia | 00:01:56.481 | 96 |  |

## 49. World Cup 2022_3857282_f1407f36-d99c-46a1-80c0-a4bb9f29669f

Case: **foul_or_penalty** | team: Wales | delivery: inswinging -> central_six_yard | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: defence | 1.9 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2061 | Corner | Wales | 00:04:17.675 | 88 | inswinging -> central_six_yard |
| 1 | 2062 | Goal Keeper | United States | 00:04:19.540 | 88 |  |
| 2 | 2063 | Foul Committed | Wales | 00:04:19.622 | 88 |  |
| next 1 (excluded) | 2064 | Foul Won | United States | 00:04:19.622 | 88 |  |
| next 2 (excluded) | 2065 | Pass | United States | 00:04:44.114 | 89 | Free Kick |
| next 3 (excluded) | 2066 | Ball Receipt* | United States | 00:04:46.526 | 89 |  |

## 50. World Cup 2022_3857272_c40737af-b2fb-459c-a14b-efd7719e0150

Case: **foul_or_penalty** | team: United States | delivery: inswinging -> penalty_spot_area | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: defence | 4.3 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2299 | Corner | United States | 00:13:29.031 | 93 | inswinging -> penalty_spot_area |
| 1 | 2300 | Clearance | England | 00:13:30.681 | 93 |  |
| 2 | 2301 | Foul Committed | United States | 00:13:33.283 | 93 |  |
| next 1 (excluded) | 2302 | Foul Won | England | 00:13:33.283 | 93 |  |
| next 2 (excluded) | 2303 | Pass | England | 00:13:54.291 | 94 | Free Kick |
| next 3 (excluded) | 2304 | Ball Receipt* | England | 00:13:57.488 | 94 |  |

## 51. Euro 2020_3788767_224850ad-8d22-40be-9279-49e69cde8a10

Case: **foul_or_penalty** | team: Austria | delivery: outswinging -> penalty_spot_area | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: attack | 3.5 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 117 | Corner | Austria | 00:02:42.809 | 7 | outswinging -> penalty_spot_area |
| 1 | 118 | Ball Receipt* | Austria | 00:02:44.827 | 7 |  |
| 2 | 119 | Pass | Austria | 00:02:45.107 | 7 |  |
| 3 | 120 | Pressure | Ukraine | 00:02:45.829 | 7 |  |
| 4 | 121 | Ball Receipt* | Austria | 00:02:45.932 | 7 |  |
| 5 | 122 | Carry | Austria | 00:02:45.932 | 7 |  |
| 6 | 123 | Miscontrol | Austria | 00:02:46.009 | 7 |  |
| 7 | 124 | Foul Committed | Austria | 00:02:46.334 | 7 |  |
| next 1 (excluded) | 125 | Pass | Ukraine | 00:02:57.270 | 8 | Free Kick |
| next 2 (excluded) | 126 | Ball Receipt* | Ukraine | 00:02:59.180 | 8 |  |
| next 3 (excluded) | 127 | Pass | Ukraine | 00:03:04.570 | 8 |  |

## 52. World Cup 2022_3857299_e8e5e0ee-a19b-42e5-90e1-8d2acfbcac71

Case: **foul_or_penalty** | team: South Korea | delivery: outswinging -> near_post | outcome: `foul_by_defence` | reason: `foul` | shot: 0 | first contact: defence | 6.7 s, 5 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3154 | Corner | South Korea | 00:49:17.918 | 150 | outswinging -> near_post |
| 1 | 3155 | Clearance | Ghana | 00:49:19.094 | 150 |  |
| 2 | 3156 | Clearance | Ghana | 00:49:19.825 | 150 |  |
| 3 | 3157 | Ball Recovery | South Korea | 00:49:22.940 | 150 |  |
| 4 | 3158 | Carry | South Korea | 00:49:22.940 | 150 |  |
| 5 | 3159 | Pressure | Ghana | 00:49:24.093 | 150 |  |
| 6 | 3160 | Foul Committed | Ghana | 00:49:24.608 | 150 |  |
| next 1 (excluded) | 3161 | Foul Won | South Korea | 00:49:24.608 | 150 |  |
| next 2 (excluded) | 3162 | Pass | South Korea | 00:49:46.078 | 151 | Free Kick |
| next 3 (excluded) | 3163 | Duel | South Korea | 00:49:47.611 | 151 |  |

## 53. Euro 2020_3788742_6a5062fc-c355-412e-ad7e-c07ec565a3f6

Case: **foul_or_penalty** | team: Denmark | delivery: inswinging -> penalty_spot_area | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: attack | 11.3 s, 9 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 174 | Corner | Denmark | 00:05:02.114 | 11 | inswinging -> penalty_spot_area |
| 1 | 175 | Ball Receipt* | Denmark | 00:05:04.639 | 11 |  |
| 2 | 176 | Duel | Finland | 00:05:04.639 | 11 |  |
| 3 | 177 | Pass | Denmark | 00:05:04.639 | 11 |  |
| 4 | 178 | Ball Receipt* | Denmark | 00:05:07.813 | 11 |  |
| 5 | 179 | Carry | Denmark | 00:05:07.813 | 11 |  |
| 6 | 180 | Pass | Denmark | 00:05:08.925 | 11 | Incomplete |
| 7 | 181 | Goal Keeper | Finland | 00:05:10.109 | 11 |  |
| 8 | 182 | Pressure | Finland | 00:05:11.599 | 11 |  |
| 9 | 183 | Pass | Denmark | 00:05:12.202 | 11 | Recovery |
| 10 | 184 | Ball Receipt* | Denmark | 00:05:13.035 | 11 |  |
| 11 | 185 | Ball Recovery | Finland | 00:05:13.035 | 11 |  |
| 12 | 186 | Carry | Finland | 00:05:13.035 | 11 |  |
| 13 | 187 | Pressure | Denmark | 00:05:13.161 | 11 |  |
| 14 | 188 | Foul Committed | Denmark | 00:05:13.413 | 11 |  |
| next 1 (excluded) | 189 | Foul Won | Finland | 00:05:13.413 | 11 |  |
| next 2 (excluded) | 190 | Pass | Finland | 00:05:31.222 | 12 | Free Kick |
| next 3 (excluded) | 191 | Pass | Denmark | 00:05:34.393 | 13 | Recovery |

## 54. World Cup 2022_3857289_c9fd2c40-0f6c-4902-bf3c-9def1659f492

Case: **foul_or_penalty** | team: Argentina | delivery: outswinging -> penalty_spot_area | outcome: `foul_by_defence` | reason: `foul` | shot: 0 | first contact: defence | 7.4 s, 5 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1127 | Corner | Argentina | 00:32:16.662 | 49 | outswinging -> penalty_spot_area |
| 1 | 1128 | Ball Receipt* | Argentina | 00:32:18.116 | 49 |  |
| 2 | 1129 | Duel | Argentina | 00:32:18.116 | 49 |  |
| 3 | 1130 | Clearance | Mexico | 00:32:18.116 | 49 |  |
| 4 | 1131 | Ball Recovery | Argentina | 00:32:20.035 | 49 |  |
| 5 | 1132 | Carry | Argentina | 00:32:20.035 | 49 |  |
| 6 | 1133 | Pressure | Mexico | 00:32:21.264 | 49 |  |
| 7 | 1134 | Foul Committed | Mexico | 00:32:24.071 | 49 |  |
| next 1 (excluded) | 1135 | Foul Won | Argentina | 00:32:24.071 | 49 |  |
| next 2 (excluded) | 1136 | Injury Stoppage | Argentina | 00:32:28.476 | 49 |  |
| next 3 (excluded) | 1137 | Pass | Argentina | 00:33:47.466 | 50 | Free Kick |

## 55. World Cup 2022_3857254_89c41538-c281-4aa2-b63c-ed835917cff5

Case: **foul_or_penalty** | team: Denmark | delivery: outswinging -> penalty_spot_area | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: foul | 0.8 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3605 | Corner | Denmark | 00:47:13.553 | 186 | outswinging -> penalty_spot_area |
| 1 | 3606 | Foul Committed | Denmark | 00:47:14.316 | 186 |  |
| next 1 (excluded) | 3607 | Foul Won | Tunisia | 00:47:14.316 | 186 |  |
| next 2 (excluded) | 3608 | Injury Stoppage | Denmark | 00:48:08.255 | 186 |  |
| next 3 (excluded) | 3609 | Pass | Tunisia | 00:49:47.062 | 187 | Free Kick |

## 56. World Cup 2022_3857271_01962daf-4deb-45e3-8254-d6a7a0eddfb8

Case: **foul_or_penalty** | team: England | delivery: outswinging -> near_post | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: defence | 3.2 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2136 | Corner | England | 00:11:11.172 | 88 | outswinging -> near_post |
| 1 | 2137 | Ball Receipt* | England | 00:11:12.376 | 88 |  |
| 2 | 2138 | Duel | England | 00:11:12.376 | 88 |  |
| 3 | 2139 | Clearance | Iran | 00:11:12.376 | 88 |  |
| 4 | 2140 | Foul Committed | England | 00:11:14.381 | 88 |  |
| next 1 (excluded) | 2141 | Foul Won | Iran | 00:11:14.381 | 88 |  |
| next 2 (excluded) | 2142 | Pass | Iran | 00:11:26.206 | 89 | Free Kick |
| next 3 (excluded) | 2143 | Ball Receipt* | Iran | 00:11:27.919 | 89 |  |

## 57. Euro 2020_3788757_e33105b7-06ed-406b-ac9c-eb1b8fa5c7d2

Case: **random** | team: Belgium | delivery: inswinging -> central_six_yard | outcome: `no_shot` | reason: `action_cutoff` | shot: 0 | first contact: defence | 14.1 s, 10 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1438 | Corner | Belgium | 00:31:59.958 | 74 | inswinging -> central_six_yard |
| 1 | 1439 | Goal Keeper | Denmark | 00:32:01.425 | 74 |  |
| 2 | 1440 | Pass | Belgium | 00:32:05.204 | 74 | Recovery |
| 3 | 1441 | Interception | Denmark | 00:32:06.409 | 74 |  |
| 4 | 1442 | Pass | Denmark | 00:32:07.727 | 74 | Recovery |
| 5 | 1443 | Ball Receipt* | Denmark | 00:32:08.349 | 74 |  |
| 6 | 1444 | Carry | Denmark | 00:32:08.349 | 74 |  |
| 7 | 1445 | Dispossessed | Denmark | 00:32:09.458 | 74 |  |
| 8 | 1446 | Duel | Belgium | 00:32:09.458 | 74 |  |
| 9 | 1447 | Ball Recovery | Belgium | 00:32:10.191 | 74 |  |
| 10 | 1448 | Carry | Belgium | 00:32:10.191 | 74 |  |
| 11 | 1449 | Pass | Belgium | 00:32:14.068 | 74 |  |
| next 1 (excluded) | 1450 | Ball Receipt* | Belgium | 00:32:16.494 | 74 |  |
| next 2 (excluded) | 1451 | Carry | Belgium | 00:32:16.494 | 74 |  |
| next 3 (excluded) | 1452 | Pass | Belgium | 00:32:19.853 | 74 |  |

## 58. World Cup 2022_3869486_b4763cf3-afbb-431f-a915-6bfaafe0e82c

Case: **random** | team: Portugal | delivery: inswinging -> central_six_yard | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: defence | 1.7 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2636 | Corner | Portugal | 00:28:51.884 | 131 | inswinging -> central_six_yard |
| 1 | 2637 | Goal Keeper | Morocco | 00:28:53.626 | 131 |  |
| next 1 (excluded) | 2638 | Pass | Portugal | 00:29:16.046 | 132 | Corner |
| next 2 (excluded) | 2639 | Ball Receipt* | Portugal | 00:29:18.545 | 132 |  |
| next 3 (excluded) | 2640 | Duel | Morocco | 00:29:18.585 | 132 |  |

## 59. Euro 2020_3795108_fc1aefba-60c8-4c67-8f3c-272852c4c272

Case: **random** | team: Switzerland | delivery: inswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 1.6 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1590 | Corner | Switzerland | 00:38:32.768 | 61 | inswinging -> penalty_spot_area |
| 1 | 1591 | Ball Receipt* | Switzerland | 00:38:34.343 | 61 |  |
| 2 | 1592 | Duel | Spain | 00:38:34.347 | 61 |  |
| 3 | 1593 | Shot | Switzerland | 00:38:34.347 | 61 | Off T |
| next 1 (excluded) | 1594 | Goal Keeper | Spain | 00:38:34.885 | 61 |  |
| next 2 (excluded) | 1595 | Pass | Spain | 00:38:48.944 | 62 | Goal Kick |
| next 3 (excluded) | 1596 | Ball Receipt* | Spain | 00:38:50.055 | 62 |  |

## 60. Euro 2020_3788751_8823e61a-7485-4bf4-b216-fa3b72accac5

Case: **random** | team: Germany | delivery: outswinging -> penalty_spot_area | outcome: `no_shot` | reason: `time_cutoff` | shot: 0 | first contact: defence | 14.0 s, 7 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3101 | Corner | Germany | 00:25:00.892 | 117 | outswinging -> penalty_spot_area |
| 1 | 3102 | Clearance | France | 00:25:02.240 | 117 |  |
| 2 | 3103 | Ball Recovery | Germany | 00:25:07.021 | 117 |  |
| 3 | 3104 | Carry | Germany | 00:25:07.021 | 117 |  |
| 4 | 3105 | Pass | Germany | 00:25:08.061 | 117 |  |
| 5 | 3106 | Ball Receipt* | Germany | 00:25:10.204 | 117 |  |
| 6 | 3107 | Pass | Germany | 00:25:10.204 | 117 |  |
| 7 | 3108 | Ball Receipt* | Germany | 00:25:11.384 | 117 |  |
| 8 | 3109 | Carry | Germany | 00:25:11.384 | 117 |  |
| 9 | 3110 | Pass | Germany | 00:25:14.924 | 117 |  |
| next 1 (excluded) | 3111 | Ball Receipt* | Germany | 00:25:17.006 | 117 |  |
| next 2 (excluded) | 3112 | Pass | Germany | 00:25:17.006 | 117 |  |
| next 3 (excluded) | 3113 | Ball Receipt* | Germany | 00:25:18.295 | 117 |  |

## 61. World Cup 2022_3857269_3404cae0-0c29-489b-abce-4d5071f29d61

Case: **random** | team: Brazil | delivery: inswinging -> central_six_yard | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: defence | 3.8 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3311 | Corner | Brazil | 00:35:54.666 | 140 | inswinging -> central_six_yard |
| 1 | 3312 | Clearance | Switzerland | 00:35:56.227 | 140 |  |
| 2 | 3313 | Ball Recovery | Brazil | 00:35:58.383 | 140 |  |
| 3 | 3314 | Shot | Brazil | 00:35:58.444 | 140 | Saved |
| next 1 (excluded) | 3315 | Goal Keeper | Switzerland | 00:35:59.377 | 141 |  |
| next 2 (excluded) | 3316 | Pass | Switzerland | 00:36:03.340 | 142 |  |
| next 3 (excluded) | 3317 | Pressure | Switzerland | 00:36:07.454 | 142 |  |

## 62. Euro 2020_3794686_26c5bf16-5d26-4766-a3d1-b7abc8cdd377

Case: **random** | team: Spain | delivery: outswinging -> near_box_wide | outcome: `no_shot` | reason: `time_cutoff` | shot: 0 | first contact: defence | 13.8 s, 8 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3784 | Corner | Spain | 00:07:34.410 | 192 | outswinging -> near_box_wide |
| 1 | 3785 | Clearance | Croatia | 00:07:35.502 | 192 |  |
| 2 | 3786 | Pass | Spain | 00:07:37.684 | 192 | Recovery |
| 3 | 3787 | Ball Receipt* | Spain | 00:07:41.812 | 192 |  |
| 4 | 3788 | Pass | Spain | 00:07:41.812 | 192 |  |
| 5 | 3789 | Ball Receipt* | Spain | 00:07:42.815 | 192 |  |
| 6 | 3790 | Carry | Spain | 00:07:42.815 | 192 |  |
| 7 | 3791 | Pass | Spain | 00:07:43.608 | 192 |  |
| 8 | 3792 | Ball Receipt* | Spain | 00:07:45.404 | 192 |  |
| 9 | 3793 | Carry | Spain | 00:07:45.404 | 192 |  |
| 10 | 3794 | Pass | Spain | 00:07:47.168 | 192 |  |
| 11 | 3795 | Ball Receipt* | Spain | 00:07:48.161 | 192 |  |
| 12 | 3796 | Carry | Spain | 00:07:48.161 | 192 |  |
| next 1 (excluded) | 3797 | Pass | Spain | 00:07:49.638 | 192 |  |
| next 2 (excluded) | 3798 | Ball Receipt* | Spain | 00:07:51.023 | 192 |  |
| next 3 (excluded) | 3799 | Pass | Spain | 00:07:51.023 | 192 |  |

## 63. World Cup 2022_3869117_675967eb-d7e5-42f9-a375-1e35eb009c40

Case: **random** | team: Netherlands | delivery: inswinging -> penalty_spot_area | outcome: `restart` | reason: `restart_goal_kick` | shot: 0 | first contact: defence | 7.9 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1058 | Corner | Netherlands | 00:28:39.305 | 46 | inswinging -> penalty_spot_area |
| 1 | 1059 | Clearance | United States | 00:28:41.086 | 46 |  |
| 2 | 1060 | Ball Recovery | Netherlands | 00:28:43.430 | 46 |  |
| 3 | 1061 | Carry | Netherlands | 00:28:43.430 | 46 |  |
| 4 | 1062 | Pass | Netherlands | 00:28:44.664 | 46 | Out |
| 5 | 1063 | Ball Receipt* | Netherlands | 00:28:47.206 | 46 |  |
| next 1 (excluded) | 1064 | Pass | United States | 00:29:15.381 | 47 | Goal Kick |
| next 2 (excluded) | 1065 | Ball Recovery | Netherlands | 00:29:20.662 | 48 |  |
| next 3 (excluded) | 1066 | Pass | Netherlands | 00:29:23.615 | 48 |  |

## 64. World Cup 2022_3857278_5c14ce46-badc-40ec-8f1d-108a9861c1a6

Case: **random** | team: United States | delivery: inswinging -> near_post | outcome: `no_shot` | reason: `time_cutoff` | shot: 0 | first contact: defence | 14.5 s, 7 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2028 | Corner | United States | 00:03:38.137 | 95 | inswinging -> near_post |
| 1 | 2029 | Duel | United States | 00:03:39.496 | 95 |  |
| 2 | 2030 | Clearance | Iran | 00:03:39.496 | 95 |  |
| 3 | 2031 | Ball Recovery | Iran | 00:03:43.421 | 95 |  |
| 4 | 2032 | Carry | Iran | 00:03:43.421 | 95 |  |
| 5 | 2033 | Pressure | United States | 00:03:44.645 | 95 |  |
| 6 | 2034 | Pressure | United States | 00:03:49.831 | 95 |  |
| 7 | 2035 | Miscontrol | Iran | 00:03:52.548 | 95 |  |
| 8 | 2036 | Ball Recovery | United States | 00:03:52.639 | 95 |  |
| 9 | 2037 | Carry | United States | 00:03:52.639 | 95 |  |
| next 1 (excluded) | 2038 | Pressure | Iran | 00:03:54.389 | 95 |  |
| next 2 (excluded) | 2039 | Foul Committed | Iran | 00:03:55.367 | 95 |  |
| next 3 (excluded) | 2040 | Foul Won | United States | 00:03:55.367 | 95 |  |

## 65. World Cup 2022_3857276_e7de7604-d0aa-470e-9c66-934051d58ec0

Case: **random** | team: Canada | delivery: outswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 1.8 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2738 | Corner | Canada | 00:25:53.928 | 126 | outswinging -> penalty_spot_area |
| 1 | 2739 | Ball Receipt* | Canada | 00:25:55.749 | 126 |  |
| 2 | 2740 | Duel | Morocco | 00:25:55.749 | 126 |  |
| 3 | 2741 | Shot | Canada | 00:25:55.749 | 126 | Post |
| next 1 (excluded) | 2742 | Goal Keeper | Morocco | 00:25:56.249 | 126 |  |
| next 2 (excluded) | 2743 | Ball Recovery | Canada | 00:25:57.657 | 126 |  |
| next 3 (excluded) | 2744 | Duel | Morocco | 00:25:57.737 | 126 |  |

## 66. World Cup 2022_3869254_9ac1505e-50a3-4959-94b3-d16adb330772

Case: **random** | team: Portugal | delivery: short -> outside_box | outcome: `no_shot` | reason: `time_cutoff` | shot: 0 | first contact: attack | 14.6 s, 6 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1706 | Corner | Portugal | 00:47:01.687 | 77 | short -> outside_box |
| 1 | 1707 | Ball Receipt* | Portugal | 00:47:02.407 | 77 |  |
| 2 | 1708 | Pass | Portugal | 00:47:08.879 | 77 |  |
| 3 | 1709 | Ball Receipt* | Portugal | 00:47:10.041 | 77 |  |
| 4 | 1710 | Carry | Portugal | 00:47:10.041 | 77 |  |
| 5 | 1711 | Pass | Portugal | 00:47:11.122 | 77 |  |
| 6 | 1712 | Ball Receipt* | Portugal | 00:47:13.250 | 77 |  |
| 7 | 1713 | Carry | Portugal | 00:47:13.250 | 77 |  |
| 8 | 1714 | Pass | Portugal | 00:47:14.633 | 77 |  |
| 9 | 1715 | Ball Receipt* | Portugal | 00:47:16.273 | 77 |  |
| 10 | 1716 | Carry | Portugal | 00:47:16.273 | 77 |  |
| next 1 (excluded) | 1717 | Shot | Portugal | 00:47:18.346 | 77 | Off T |
| next 2 (excluded) | 1718 | Goal Keeper | Switzerland | 00:47:19.263 | 77 |  |
| next 3 (excluded) | 1719 | Pass | Switzerland | 00:47:31.508 | 78 | Goal Kick |

## 67. World Cup 2022_3869219_ffb6f22a-afcd-49a3-a8e6-296e955f87fc

Case: **random** | team: Japan | delivery: inswinging -> penalty_spot_area | outcome: `possession_loss` | reason: `possession_change` | shot: 0 | first contact: attack | 11.0 s, 5 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2255 | Corner | Japan | 00:08:49.752 | 86 | inswinging -> penalty_spot_area |
| 1 | 2256 | Ball Receipt* | Japan | 00:08:50.993 | 86 |  |
| 2 | 2257 | Pass | Japan | 00:08:50.993 | 86 |  |
| 3 | 2258 | Ball Receipt* | Japan | 00:08:53.097 | 86 |  |
| 4 | 2259 | Pass | Japan | 00:08:53.097 | 86 | Incomplete |
| 5 | 2260 | Clearance | Croatia | 00:08:54.439 | 86 |  |
| 6 | 2261 | Ball Recovery | Croatia | 00:08:58.261 | 86 |  |
| 7 | 2262 | Ball Recovery | Croatia | 00:09:00.739 | 87 |  |
| next 1 (excluded) | 2263 | Carry | Croatia | 00:09:00.739 | 87 |  |
| next 2 (excluded) | 2264 | Pass | Croatia | 00:09:02.261 | 87 |  |
| next 3 (excluded) | 2265 | Ball Receipt* | Croatia | 00:09:03.777 | 87 |  |

## 68. Euro 2020_3795108_0626acf2-bf72-471d-ab14-5677de9e775b

Case: **random** | team: Spain | delivery: inswinging -> far_post | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: foul | 1.6 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 4188 | Corner | Spain | 00:13:16.415 | 181 | inswinging -> far_post |
| 1 | 4189 | Foul Committed | Spain | 00:13:18.007 | 181 |  |
| next 1 (excluded) | 4190 | Foul Won | Switzerland | 00:13:18.007 | 181 |  |
| next 2 (excluded) | 4191 | Pass | Switzerland | 00:14:01.294 | 182 | Free Kick |
| next 3 (excluded) | 4192 | Ball Receipt* | Switzerland | 00:14:05.048 | 182 |  |

## 69. World Cup 2022_3857272_7fe0b3db-1e8e-4cce-bb19-5b8157e67e2b

Case: **random** | team: United States | delivery: outswinging -> penalty_spot_area | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: defence | 4.9 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2442 | Corner | United States | 00:19:16.038 | 100 | outswinging -> penalty_spot_area |
| 1 | 2443 | Clearance | England | 00:19:17.286 | 100 |  |
| 2 | 2444 | Pressure | England | 00:19:18.523 | 100 |  |
| 3 | 2445 | Ball Recovery | United States | 00:19:18.639 | 100 |  |
| 4 | 2446 | Pressure | United States | 00:19:19.667 | 100 |  |
| 5 | 2447 | Foul Committed | United States | 00:19:20.985 | 100 |  |
| next 1 (excluded) | 2448 | Foul Won | England | 00:19:20.985 | 100 |  |
| next 2 (excluded) | 2449 | Pass | England | 00:19:44.012 | 101 | Free Kick |
| next 3 (excluded) | 2450 | Ball Receipt* | England | 00:19:46.743 | 101 |  |

## 70. Euro 2020_3788765_794a946e-bc48-4860-b9c4-98fd8394ee25

Case: **random** | team: Switzerland | delivery: inswinging -> penalty_spot_area | outcome: `foul_by_defence` | reason: `foul` | shot: 0 | first contact: defence | 6.1 s, 7 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2349 | Corner | Switzerland | 00:07:07.668 | 108 | inswinging -> penalty_spot_area |
| 1 | 2350 | Clearance | Turkey | 00:07:08.755 | 108 |  |
| 2 | 2351 | Ball Recovery | Turkey | 00:07:09.937 | 108 |  |
| 3 | 2352 | Carry | Turkey | 00:07:09.937 | 108 |  |
| 4 | 2353 | Miscontrol | Turkey | 00:07:11.182 | 108 |  |
| 5 | 2354 | Ball Recovery | Switzerland | 00:07:11.565 | 108 |  |
| 6 | 2355 | Carry | Switzerland | 00:07:11.565 | 108 |  |
| 7 | 2356 | Pressure | Turkey | 00:07:12.262 | 108 |  |
| 8 | 2357 | Foul Committed | Turkey | 00:07:13.809 | 108 |  |
| next 1 (excluded) | 2358 | Foul Won | Switzerland | 00:07:13.809 | 108 |  |
| next 2 (excluded) | 2359 | Pass | Switzerland | 00:07:33.174 | 109 | Free Kick |
| next 3 (excluded) | 2360 | Ball Receipt* | Switzerland | 00:07:33.968 | 109 |  |

## 71. World Cup 2022_3857287_08561bec-352b-4fc1-ab4c-c6d415a07be0

Case: **random** | team: Uruguay | delivery: inswinging -> far_post | outcome: `possession_loss` | reason: `possession_change` | shot: 0 | first contact: defence | 2.1 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3388 | Corner | Uruguay | 00:50:42.641 | 151 | inswinging -> far_post |
| 1 | 3389 | Goal Keeper | South Korea | 00:50:44.766 | 152 |  |
| next 1 (excluded) | 3390 | Carry | South Korea | 00:50:44.766 | 152 |  |
| next 2 (excluded) | 3391 | Pass | South Korea | 00:50:52.833 | 152 |  |
| next 3 (excluded) | 3392 | Ball Receipt* | South Korea | 00:50:56.613 | 152 |  |

## 72. Euro 2020_3788750_7309b88b-f2a1-40b9-948c-54cf0ab7f167

Case: **random** | team: Spain | delivery: inswinging -> near_post | outcome: `no_shot` | reason: `time_cutoff` | shot: 0 | first contact: attack | 14.7 s, 9 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 153 | Corner | Spain | 00:03:09.744 | 6 | inswinging -> near_post |
| 1 | 154 | Ball Receipt* | Spain | 00:03:10.822 | 6 |  |
| 2 | 155 | Miscontrol | Spain | 00:03:10.822 | 6 |  |
| 3 | 156 | Clearance | Sweden | 00:03:13.259 | 6 |  |
| 4 | 157 | Pass | Spain | 00:03:15.187 | 6 | Recovery |
| 5 | 158 | Ball Receipt* | Spain | 00:03:16.781 | 6 |  |
| 6 | 159 | Carry | Spain | 00:03:16.781 | 6 |  |
| 7 | 160 | Pass | Spain | 00:03:17.863 | 6 |  |
| 8 | 161 | Ball Receipt* | Spain | 00:03:19.033 | 6 |  |
| 9 | 162 | Carry | Spain | 00:03:19.033 | 6 |  |
| 10 | 163 | Pass | Spain | 00:03:21.842 | 6 |  |
| 11 | 164 | Ball Receipt* | Spain | 00:03:23.278 | 6 |  |
| 12 | 165 | Carry | Spain | 00:03:23.278 | 6 |  |
| 13 | 166 | Pass | Spain | 00:03:24.396 | 6 |  |
| next 1 (excluded) | 167 | Ball Receipt* | Spain | 00:03:26.065 | 6 |  |
| next 2 (excluded) | 168 | Carry | Spain | 00:03:26.065 | 6 |  |
| next 3 (excluded) | 169 | Pass | Spain | 00:03:28.056 | 6 |  |

## 73. Euro 2020_3788747_24db7659-93f3-4ea6-a52a-491393bbfd24

Case: **random** | team: Austria | delivery: inswinging -> penalty_spot_area | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: defence | 5.5 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1362 | Corner | Austria | 00:34:02.660 | 75 | inswinging -> penalty_spot_area |
| 1 | 1363 | Goal Keeper | North Macedonia | 00:34:04.053 | 75 |  |
| 2 | 1364 | Pass | Austria | 00:34:06.470 | 75 | Recovery |
| 3 | 1365 | Foul Committed | Austria | 00:34:08.120 | 75 |  |
| next 1 (excluded) | 1366 | Foul Won | North Macedonia | 00:34:08.120 | 75 |  |
| next 2 (excluded) | 1367 | Pass | North Macedonia | 00:35:06.344 | 76 | Free Kick |
| next 3 (excluded) | 1368 | Ball Receipt* | North Macedonia | 00:35:09.846 | 76 |  |

## 74. World Cup 2022_3857282_6c875d8c-f0a6-4794-b4f8-56e459a5e75d

Case: **random** | team: United States | delivery: inswinging -> far_post | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 2.2 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3006 | Corner | United States | 00:31:31.607 | 137 | inswinging -> far_post |
| 1 | 3007 | Ball Receipt* | United States | 00:31:33.788 | 137 |  |
| 2 | 3008 | Duel | Wales | 00:31:33.788 | 137 |  |
| 3 | 3009 | Shot | United States | 00:31:33.788 | 137 | Off T |
| next 1 (excluded) | 3010 | Goal Keeper | Wales | 00:31:34.384 | 137 |  |
| next 2 (excluded) | 3011 | Pass | Wales | 00:31:43.785 | 138 | Goal Kick |
| next 3 (excluded) | 3012 | Ball Receipt* | Wales | 00:31:45.205 | 138 |  |

## 75. Euro 2020_3788769_f0d4e936-1aee-46a0-93bb-c122e82e2c38

Case: **random** | team: Denmark | delivery: straight -> near_post | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: foul | 2.0 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 313 | Corner | Denmark | 00:08:36.409 | 23 | straight -> near_post |
| 1 | 314 | Ball Receipt* | Denmark | 00:08:38.120 | 23 |  |
| 2 | 315 | Foul Committed | Denmark | 00:08:38.387 | 23 |  |
| next 1 (excluded) | 316 | Foul Won | Russia | 00:08:38.387 | 23 |  |
| next 2 (excluded) | 317 | Pass | Russia | 00:09:10.365 | 24 | Free Kick |
| next 3 (excluded) | 318 | Ball Receipt* | Russia | 00:09:13.860 | 24 |  |

## 76. World Cup 2022_3857296_464f6908-6bb4-46e1-b680-f4967b6c3137

Case: **random** | team: Belgium | delivery: outswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 1.6 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3539 | Corner | Belgium | 00:32:39.564 | 133 | outswinging -> penalty_spot_area |
| 1 | 3540 | Ball Receipt* | Belgium | 00:32:41.208 | 133 |  |
| 2 | 3541 | Duel | Croatia | 00:32:41.208 | 133 |  |
| 3 | 3542 | Shot | Belgium | 00:32:41.208 | 133 | Blocked |
| next 1 (excluded) | 3543 | Block | Croatia | 00:32:41.308 | 133 |  |
| next 2 (excluded) | 3544 | Goal Keeper | Croatia | 00:32:41.532 | 133 |  |
| next 3 (excluded) | 3545 | Pass | Croatia | 00:33:25.273 | 134 | Goal Kick |

## 77. Euro 2020_3794685_4d18bc9a-7052-41c3-9dd6-c7a09a6b1e31

Case: **random** | team: Austria | delivery: inswinging -> near_box_wide | outcome: `goal` | reason: `shot` | shot: 1 | first contact: attack | 1.1 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 4655 | Corner | Austria | 00:08:34.641 | 221 | inswinging -> near_box_wide |
| 1 | 4656 | Ball Receipt* | Austria | 00:08:35.730 | 221 |  |
| 2 | 4657 | Duel | Italy | 00:08:35.734 | 221 |  |
| 3 | 4658 | Shot | Austria | 00:08:35.734 | 221 | Goal |
| next 1 (excluded) | 4659 | Goal Keeper | Italy | 00:08:36.336 | 221 |  |
| next 2 (excluded) | 4660 | Pass | Italy | 00:09:09.149 | 222 | Kick Off |
| next 3 (excluded) | 4661 | Ball Receipt* | Italy | 00:09:14.711 | 222 |  |

## 78. Euro 2020_3788751_f569c190-c4c4-4ec7-908b-808722e708ce

Case: **random** | team: Germany | delivery: outswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 2.0 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3065 | Corner | Germany | 00:24:02.891 | 114 | outswinging -> penalty_spot_area |
| 1 | 3066 | Ball Receipt* | Germany | 00:24:04.864 | 114 |  |
| 2 | 3067 | Duel | France | 00:24:04.864 | 114 |  |
| 3 | 3068 | Shot | Germany | 00:24:04.864 | 114 | Saved |
| next 1 (excluded) | 3069 | Goal Keeper | France | 00:24:07.324 | 114 |  |
| next 2 (excluded) | 3070 | Pass | France | 00:24:11.393 | 115 |  |
| next 3 (excluded) | 3071 | Ball Receipt* | France | 00:24:14.145 | 115 |  |

## 79. World Cup 2022_3869219_9d5c65f2-64b3-4422-bbbb-f5c0bd970e39

Case: **random** | team: Croatia | delivery: inswinging -> near_post | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: defence | 4.9 s, 5 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2942 | Corner | Croatia | 00:32:18.716 | 128 | inswinging -> near_post |
| 1 | 2943 | Ball Receipt* | Croatia | 00:32:19.913 | 128 |  |
| 2 | 2944 | Duel | Croatia | 00:32:19.913 | 128 |  |
| 3 | 2945 | Clearance | Japan | 00:32:19.913 | 128 |  |
| 4 | 2946 | Pass | Croatia | 00:32:21.796 | 128 | Recovery |
| 5 | 2947 | Ball Receipt* | Croatia | 00:32:23.010 | 128 |  |
| 6 | 2948 | Interception | Japan | 00:32:23.022 | 128 |  |
| 7 | 2949 | Foul Committed | Croatia | 00:32:23.569 | 128 |  |
| next 1 (excluded) | 2950 | Foul Won | Japan | 00:32:23.569 | 128 |  |
| next 2 (excluded) | 2951 | Pass | Japan | 00:33:10.679 | 129 | Free Kick |
| next 3 (excluded) | 2952 | Ball Receipt* | Japan | 00:33:14.145 | 129 |  |

## 80. Euro 2020_3788770_6ca61fd5-d2a7-48d4-9902-a58708c3b3f9

Case: **random** | team: North Macedonia | delivery: short -> outside_box | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 5.6 s, 4 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1602 | Corner | North Macedonia | 00:38:36.713 | 68 | short -> outside_box |
| 1 | 1603 | Ball Receipt* | North Macedonia | 00:38:37.750 | 68 |  |
| 2 | 1604 | Carry | North Macedonia | 00:38:37.750 | 68 |  |
| 3 | 1605 | Pass | North Macedonia | 00:38:38.760 | 68 |  |
| 4 | 1606 | Ball Receipt* | North Macedonia | 00:38:40.068 | 68 |  |
| 5 | 1607 | Carry | North Macedonia | 00:38:40.068 | 68 |  |
| 6 | 1608 | Shot | North Macedonia | 00:38:42.355 | 68 | Blocked |
| next 1 (excluded) | 1609 | Block | Netherlands | 00:38:42.558 | 68 |  |
| next 2 (excluded) | 1610 | Goal Keeper | Netherlands | 00:38:42.946 | 68 |  |
| next 3 (excluded) | 1611 | Ball Recovery | North Macedonia | 00:38:45.479 | 68 |  |

## 81. World Cup 2022_3869220_9a5e0f60-d3fd-4ceb-975a-ee79a9ebe3cb

Case: **random** | team: Spain | delivery: short -> outside_box | outcome: `no_shot` | reason: `time_cutoff` | shot: 0 | first contact: attack | 14.5 s, 8 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3226 | Corner | Spain | 00:35:14.009 | 139 | short -> outside_box |
| 1 | 3227 | Ball Receipt* | Spain | 00:35:14.597 | 139 |  |
| 2 | 3228 | Pass | Spain | 00:35:17.318 | 139 |  |
| 3 | 3229 | Ball Receipt* | Spain | 00:35:18.390 | 139 |  |
| 4 | 3230 | Carry | Spain | 00:35:18.390 | 139 |  |
| 5 | 3231 | Pass | Spain | 00:35:20.023 | 139 |  |
| 6 | 3232 | Ball Receipt* | Spain | 00:35:22.111 | 139 |  |
| 7 | 3233 | Carry | Spain | 00:35:22.111 | 139 |  |
| 8 | 3234 | Pass | Spain | 00:35:23.568 | 139 | Incomplete |
| 9 | 3235 | Clearance | Morocco | 00:35:25.212 | 139 |  |
| 10 | 3236 | Pass | Morocco | 00:35:27.536 | 139 | Recovery |
| 11 | 3237 | Ball Receipt* | Morocco | 00:35:28.522 | 139 |  |
| 12 | 3238 | Pass | Morocco | 00:35:28.522 | 139 | Incomplete |
| next 1 (excluded) | 3239 | Ball Recovery | Spain | 00:35:30.919 | 139 |  |
| next 2 (excluded) | 3240 | Carry | Spain | 00:35:30.919 | 139 |  |
| next 3 (excluded) | 3241 | Pass | Spain | 00:35:31.041 | 139 |  |

## 82. Euro 2020_3788755_60349544-268e-479f-8f19-be3b88478d48

Case: **random** | team: Turkey | delivery: inswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 1.9 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3099 | Corner | Turkey | 00:41:51.677 | 158 | inswinging -> penalty_spot_area |
| 1 | 3100 | Ball Receipt* | Turkey | 00:41:53.547 | 158 |  |
| 2 | 3101 | Duel | Wales | 00:41:53.547 | 158 |  |
| 3 | 3102 | Shot | Turkey | 00:41:53.547 | 158 | Saved |
| next 1 (excluded) | 3103 | Goal Keeper | Wales | 00:41:54.040 | 158 |  |
| next 2 (excluded) | 3104 | Pass | Turkey | 00:42:09.767 | 159 | Corner |
| next 3 (excluded) | 3105 | Ball Receipt* | Turkey | 00:42:11.137 | 159 |  |

## 83. Euro 2020_3795109_07de4e05-6dfd-48e6-891f-8a34a8971c0c

Case: **random** | team: Denmark | delivery: outswinging -> penalty_spot_area | outcome: `goal` | reason: `shot` | shot: 1 | first contact: attack | 1.8 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 159 | Corner | Denmark | 00:04:49.194 | 11 | outswinging -> penalty_spot_area |
| 1 | 160 | Ball Receipt* | Denmark | 00:04:50.946 | 11 |  |
| 2 | 161 | Shot | Denmark | 00:04:50.997 | 11 | Goal |
| next 1 (excluded) | 162 | Goal Keeper | Czech Republic | 00:04:51.792 | 11 |  |
| next 2 (excluded) | 163 | Pass | Czech Republic | 00:05:41.368 | 12 | Kick Off |
| next 3 (excluded) | 164 | Ball Receipt* | Czech Republic | 00:05:42.742 | 12 |  |

## 84. Euro 2020_3788776_49583452-4f9a-4da5-b8fe-733b52c52140

Case: **random** | team: Sweden | delivery: outswinging -> penalty_spot_area | outcome: `restart` | reason: `restart_throw-in` | shot: 0 | first contact: attack | 4.8 s, 7 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 515 | Corner | Sweden | 00:14:23.522 | 32 | outswinging -> penalty_spot_area |
| 1 | 516 | Ball Receipt* | Sweden | 00:14:24.793 | 32 |  |
| 2 | 517 | Duel | Poland | 00:14:24.803 | 32 |  |
| 3 | 518 | Miscontrol | Sweden | 00:14:24.803 | 32 |  |
| 4 | 519 | Duel | Poland | 00:14:27.026 | 32 |  |
| 5 | 520 | Pass | Sweden | 00:14:27.026 | 32 | Recovery |
| 6 | 521 | Pass | Poland | 00:14:27.517 | 32 | Recovery |
| 7 | 522 | Ball Receipt* | Poland | 00:14:28.097 | 32 |  |
| 8 | 523 | Carry | Poland | 00:14:28.097 | 32 |  |
| 9 | 524 | Pass | Poland | 00:14:28.292 | 32 | Out |
| next 1 (excluded) | 525 | Pass | Sweden | 00:14:57.513 | 33 | Throw-in |
| next 2 (excluded) | 526 | Ball Receipt* | Sweden | 00:14:58.451 | 33 |  |
| next 3 (excluded) | 527 | Pass | Sweden | 00:14:58.451 | 33 |  |

## 85. World Cup 2022_3857257_a1b3e765-711a-4d06-9532-07cf6058e72c

Case: **random** | team: Denmark | delivery: straight -> penalty_spot_area | outcome: `no_shot` | reason: `time_cutoff` | shot: 0 | first contact: defence | 14.5 s, 9 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2523 | Corner | Denmark | 00:19:40.518 | 128 | straight -> penalty_spot_area |
| 1 | 2524 | Duel | Denmark | 00:19:43.194 | 128 |  |
| 2 | 2525 | Clearance | Australia | 00:19:43.194 | 128 |  |
| 3 | 2526 | Pressure | Denmark | 00:19:47.586 | 128 |  |
| 4 | 2527 | Ball Recovery | Australia | 00:19:47.843 | 128 |  |
| 5 | 2528 | Carry | Australia | 00:19:47.843 | 128 |  |
| 6 | 2529 | Pass | Australia | 00:19:49.663 | 128 |  |
| 7 | 2530 | Ball Receipt* | Australia | 00:19:50.209 | 128 |  |
| 8 | 2531 | Carry | Australia | 00:19:50.209 | 128 |  |
| 9 | 2532 | Pressure | Denmark | 00:19:50.286 | 128 |  |
| 10 | 2533 | Pass | Australia | 00:19:50.970 | 128 | Incomplete |
| 11 | 2534 | Ball Recovery | Denmark | 00:19:54.986 | 128 |  |
| 12 | 2535 | Carry | Denmark | 00:19:54.986 | 128 |  |
| next 1 (excluded) | 2536 | Pass | Denmark | 00:19:56.709 | 128 |  |
| next 2 (excluded) | 2537 | Ball Receipt* | Denmark | 00:19:59.010 | 128 |  |
| next 3 (excluded) | 2538 | Carry | Denmark | 00:19:59.010 | 128 |  |

## 86. World Cup 2022_3857279_ab20d03b-07ad-46fc-9897-c62475dc0f5f

Case: **random** | team: France | delivery: outswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 1.6 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2680 | Corner | France | 00:17:30.053 | 94 | outswinging -> penalty_spot_area |
| 1 | 2681 | Ball Receipt* | France | 00:17:31.657 | 94 |  |
| 2 | 2682 | Duel | Australia | 00:17:31.687 | 94 |  |
| 3 | 2683 | Shot | France | 00:17:31.687 | 94 | Off T |
| next 1 (excluded) | 2684 | Goal Keeper | Australia | 00:17:32.092 | 94 |  |
| next 2 (excluded) | 2685 | Pass | Australia | 00:18:06.305 | 95 | Goal Kick |
| next 3 (excluded) | 2686 | Ball Receipt* | Australia | 00:18:09.889 | 95 |  |

## 87. World Cup 2022_3869118_a94008b9-0631-4682-a9ab-644cb5a598e5

Case: **random** | team: England | delivery: inswinging -> penalty_spot_area | outcome: `restart` | reason: `restart_throw-in` | shot: 0 | first contact: defence | 5.4 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1637 | Corner | England | 00:45:01.235 | 69 | inswinging -> penalty_spot_area |
| 1 | 1638 | Ball Receipt* | England | 00:45:03.133 | 69 |  |
| 2 | 1639 | Duel | England | 00:45:03.133 | 69 |  |
| 3 | 1640 | Clearance | Senegal | 00:45:03.133 | 69 |  |
| 4 | 1641 | Shield | England | 00:45:06.590 | 69 |  |
| next 1 (excluded) | 1642 | Pass | England | 00:45:11.454 | 70 | Throw-in |
| next 2 (excluded) | 1643 | Ball Receipt* | England | 00:45:14.254 | 70 |  |
| next 3 (excluded) | 1644 | Carry | England | 00:45:14.254 | 70 |  |

## 88. Euro 2020_3795108_20259e4a-c633-4f75-a45b-42e4ab241a5e

Case: **random** | team: Switzerland | delivery: outswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 1.7 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2284 | Corner | Switzerland | 00:10:26.965 | 91 | outswinging -> penalty_spot_area |
| 1 | 2285 | Ball Receipt* | Switzerland | 00:10:28.669 | 91 |  |
| 2 | 2286 | Duel | Spain | 00:10:28.699 | 91 |  |
| 3 | 2287 | Shot | Switzerland | 00:10:28.699 | 91 | Off T |
| next 1 (excluded) | 2288 | Goal Keeper | Spain | 00:10:29.780 | 91 |  |
| next 2 (excluded) | 2289 | Pass | Spain | 00:10:50.070 | 92 | Goal Kick |
| next 3 (excluded) | 2290 | Ball Receipt* | Spain | 00:10:50.766 | 92 |  |

## 89. Euro 2020_3788762_10932413-823f-42db-98b6-7119a34548bd

Case: **random** | team: Spain | delivery: inswinging -> penalty_spot_area | outcome: `foul_by_attack` | reason: `foul` | shot: 0 | first contact: foul | 1.9 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2740 | Corner | Spain | 00:23:22.455 | 115 | inswinging -> penalty_spot_area |
| 1 | 2741 | Ball Receipt* | Spain | 00:23:24.130 | 115 |  |
| 2 | 2742 | Foul Committed | Spain | 00:23:24.337 | 115 |  |
| next 1 (excluded) | 2743 | Pass | Poland | 00:24:55.643 | 116 | Free Kick |
| next 2 (excluded) | 2744 | Ball Receipt* | Poland | 00:24:59.707 | 116 |  |
| next 3 (excluded) | 2745 | Miscontrol | Poland | 00:24:59.707 | 116 |  |

## 90. Euro 2020_3795108_328f325f-683e-4ce7-86bb-5a8e0ddfd836

Case: **random** | team: Switzerland | delivery: inswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 1.7 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1966 | Corner | Switzerland | 00:02:24.938 | 79 | inswinging -> penalty_spot_area |
| 1 | 1967 | Ball Receipt* | Switzerland | 00:02:26.675 | 79 |  |
| 2 | 1968 | Duel | Spain | 00:02:26.683 | 79 |  |
| 3 | 1969 | Shot | Switzerland | 00:02:26.683 | 79 | Wayward |
| next 1 (excluded) | 1970 | Goal Keeper | Spain | 00:02:26.728 | 79 |  |
| next 2 (excluded) | 1971 | Block | Spain | 00:02:26.848 | 79 |  |
| next 3 (excluded) | 1972 | Ball Recovery | Spain | 00:02:28.176 | 80 |  |

## 91. Euro 2020_3795107_b0d7e029-6d8a-4866-bd72-1f8f3216beea

Case: **random** | team: Italy | delivery: inswinging -> near_box_wide | outcome: `restart` | reason: `restart_corner` | shot: 0 | first contact: attack | 1.2 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1997 | Corner | Italy | 00:02:49.857 | 82 | inswinging -> near_box_wide |
| 1 | 1998 | Ball Receipt* | Italy | 00:02:50.953 | 82 |  |
| 2 | 1999 | Pass | Italy | 00:02:50.953 | 82 | Incomplete |
| 3 | 2000 | Duel | Belgium | 00:02:50.953 | 82 |  |
| 4 | 2001 | Block | Belgium | 00:02:51.073 | 82 |  |
| next 1 (excluded) | 2002 | Pass | Italy | 00:02:58.096 | 83 | Corner |
| next 2 (excluded) | 2003 | Ball Receipt* | Italy | 00:02:59.625 | 83 |  |
| next 3 (excluded) | 2004 | Carry | Italy | 00:02:59.625 | 83 |  |

## 92. Euro 2020_3788767_6f5c07db-7df4-4b3a-a6fb-7247f9e185cb

Case: **random** | team: Austria | delivery: inswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 1.7 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 444 | Corner | Austria | 00:10:07.841 | 27 | inswinging -> penalty_spot_area |
| 1 | 445 | Ball Receipt* | Austria | 00:10:09.503 | 27 |  |
| 2 | 446 | Duel | Ukraine | 00:10:09.511 | 27 |  |
| 3 | 447 | Shot | Austria | 00:10:09.511 | 27 | Off T |
| next 1 (excluded) | 448 | Goal Keeper | Ukraine | 00:10:10.613 | 27 |  |
| next 2 (excluded) | 449 | Pass | Ukraine | 00:10:25.834 | 28 | Goal Kick |
| next 3 (excluded) | 450 | Ball Receipt* | Ukraine | 00:10:27.568 | 28 |  |

## 93. World Cup 2022_3857283_497267ac-82df-4ec2-933d-6088fc1da517

Case: **random** | team: Belgium | delivery: outswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 1.9 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2077 | Corner | Belgium | 00:06:50.654 | 94 | outswinging -> penalty_spot_area |
| 1 | 2078 | Ball Receipt* | Belgium | 00:06:52.504 | 94 |  |
| 2 | 2079 | Duel | Morocco | 00:06:52.504 | 94 |  |
| 3 | 2080 | Shot | Belgium | 00:06:52.504 | 94 | Off T |
| next 1 (excluded) | 2081 | Goal Keeper | Morocco | 00:06:53.466 | 94 |  |
| next 2 (excluded) | 2082 | Pass | Morocco | 00:07:14.043 | 95 | Goal Kick |
| next 3 (excluded) | 2083 | Ball Receipt* | Morocco | 00:07:15.694 | 95 |  |

## 94. Euro 2020_3788774_cfddb8d8-dcd2-41b2-8da4-d48af52d420a

Case: **random** | team: Germany | delivery: short -> outside_box | outcome: `no_shot` | reason: `action_cutoff` | shot: 0 | first contact: attack | 10.8 s, 10 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2684 | Corner | Germany | 00:19:38.078 | 132 | short -> outside_box |
| 1 | 2685 | Ball Receipt* | Germany | 00:19:39.541 | 132 |  |
| 2 | 2686 | Carry | Germany | 00:19:39.541 | 132 |  |
| 3 | 2687 | Pressure | Hungary | 00:19:39.812 | 132 |  |
| 4 | 2688 | Pass | Germany | 00:19:40.377 | 132 |  |
| 5 | 2689 | Ball Receipt* | Germany | 00:19:41.231 | 132 |  |
| 6 | 2690 | Carry | Germany | 00:19:41.231 | 132 |  |
| 7 | 2691 | Pass | Germany | 00:19:41.311 | 132 |  |
| 8 | 2692 | Ball Receipt* | Germany | 00:19:43.233 | 132 |  |
| 9 | 2693 | Carry | Germany | 00:19:43.233 | 132 |  |
| 10 | 2694 | Pass | Germany | 00:19:44.678 | 132 | Incomplete |
| 11 | 2695 | Ball Receipt* | Germany | 00:19:46.669 | 132 |  |
| 12 | 2696 | Duel | Germany | 00:19:46.669 | 132 |  |
| 13 | 2697 | Clearance | Hungary | 00:19:46.669 | 132 |  |
| 14 | 2698 | Ball Recovery | Hungary | 00:19:48.920 | 132 |  |
| 15 | 2699 | Carry | Hungary | 00:19:48.920 | 132 |  |
| next 1 (excluded) | 2700 | Pass | Hungary | 00:19:52.252 | 132 |  |
| next 2 (excluded) | 2701 | Ball Receipt* | Hungary | 00:19:53.382 | 132 |  |
| next 3 (excluded) | 2702 | Carry | Hungary | 00:19:53.382 | 132 |  |

## 95. World Cup 2022_3857286_5e58f444-b57d-4135-a17b-83b97e94ac6b

Case: **random** | team: Ecuador | delivery: inswinging -> near_post | outcome: `restart` | reason: `restart_throw-in` | shot: 0 | first contact: defence | 1.3 s, 1 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 348 | Corner | Ecuador | 00:12:01.674 | 19 | inswinging -> near_post |
| 1 | 349 | Clearance | Qatar | 00:12:02.956 | 19 |  |
| next 1 (excluded) | 350 | Pass | Ecuador | 00:12:16.470 | 20 | Throw-in |
| next 2 (excluded) | 351 | Ball Receipt* | Ecuador | 00:12:18.130 | 20 |  |
| next 3 (excluded) | 352 | Carry | Ecuador | 00:12:18.130 | 20 |  |

## 96. World Cup 2022_3869684_2c367ce1-d027-4e13-96d0-df21671d92a8

Case: **random** | team: Morocco | delivery: outswinging -> penalty_spot_area | outcome: `possession_loss` | reason: `possession_change` | shot: 0 | first contact: defence | 8.7 s, 5 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 2315 | Corner | Morocco | 00:15:19.453 | 104 | outswinging -> penalty_spot_area |
| 1 | 2316 | Player Off | Croatia | 00:15:19.542 | 104 |  |
| 2 | 2317 | Clearance | Croatia | 00:15:21.120 | 104 |  |
| 3 | 2318 | Ball Recovery | Morocco | 00:15:25.163 | 104 |  |
| 4 | 2319 | Carry | Morocco | 00:15:25.163 | 104 |  |
| 5 | 2320 | Pass | Morocco | 00:15:26.887 | 104 | Incomplete |
| 6 | 2321 | Ball Receipt* | Morocco | 00:15:28.141 | 104 |  |
| 7 | 2322 | Interception | Croatia | 00:15:28.141 | 105 |  |
| next 1 (excluded) | 2323 | Carry | Croatia | 00:15:28.141 | 105 |  |
| next 2 (excluded) | 2324 | Pass | Croatia | 00:15:30.278 | 105 |  |
| next 3 (excluded) | 2325 | Ball Receipt* | Croatia | 00:15:31.632 | 105 |  |

## 97. World Cup 2022_3857284_770b7019-2017-4d80-a99f-55a0edcd7735

Case: **random** | team: Germany | delivery: inswinging -> central_six_yard | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 1.6 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3267 | Corner | Germany | 00:34:44.928 | 141 | inswinging -> central_six_yard |
| 1 | 3268 | Ball Receipt* | Germany | 00:34:46.552 | 141 |  |
| 2 | 3269 | Duel | Japan | 00:34:46.552 | 141 |  |
| 3 | 3270 | Shot | Germany | 00:34:46.552 | 141 | Off T |
| next 1 (excluded) | 3271 | Goal Keeper | Japan | 00:34:47.433 | 141 |  |
| next 2 (excluded) | 3272 | Pass | Japan | 00:35:13.954 | 142 | Goal Kick |
| next 3 (excluded) | 3273 | Ball Receipt* | Japan | 00:35:15.267 | 142 |  |

## 98. World Cup 2022_3857280_dfaef8aa-4741-4f12-9136-785acf4208c9

Case: **random** | team: Cameroon | delivery: outswinging -> penalty_spot_area | outcome: `no_shot` | reason: `time_cutoff` | shot: 0 | first contact: defence | 8.1 s, 5 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 1784 | Corner | Cameroon | 00:02:08.976 | 76 | outswinging -> penalty_spot_area |
| 1 | 1785 | Ball Receipt* | Cameroon | 00:02:10.278 | 76 |  |
| 2 | 1786 | Duel | Cameroon | 00:02:10.278 | 76 |  |
| 3 | 1787 | Clearance | Brazil | 00:02:10.278 | 76 |  |
| 4 | 1788 | Ball Recovery | Cameroon | 00:02:12.244 | 76 |  |
| 5 | 1789 | Carry | Cameroon | 00:02:12.244 | 76 |  |
| 6 | 1790 | Pass | Cameroon | 00:02:13.129 | 76 |  |
| 7 | 1791 | Ball Receipt* | Cameroon | 00:02:14.838 | 76 |  |
| 8 | 1792 | Injury Stoppage | Cameroon | 00:02:14.895 | 76 |  |
| 9 | 1793 | Injury Stoppage | Brazil | 00:02:17.068 | 76 |  |
| next 1 (excluded) | 1794 | Player Off | Brazil | 00:03:41.924 | 76 |  |
| next 2 (excluded) | 1795 | Referee Ball-Drop | Cameroon | 00:03:49.931 | 77 |  |
| next 3 (excluded) | 1796 | Referee Ball-Drop | Brazil | 00:03:50.539 | 78 |  |

## 99. Euro 2020_3788750_e7ff8868-19c2-4d84-9e4e-d6c3ea46bcd5

Case: **random** | team: Spain | delivery: inswinging -> penalty_spot_area | outcome: `shot_no_goal` | reason: `shot` | shot: 1 | first contact: attack | 2.0 s, 2 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 3646 | Corner | Spain | 00:50:09.088 | 134 | inswinging -> penalty_spot_area |
| 1 | 3647 | Ball Receipt* | Spain | 00:50:10.962 | 134 |  |
| 2 | 3648 | Duel | Sweden | 00:50:11.095 | 134 |  |
| 3 | 3649 | Shot | Spain | 00:50:11.095 | 134 | Off T |
| next 1 (excluded) | 3650 | Goal Keeper | Sweden | 00:50:11.996 | 134 |  |
| next 2 (excluded) | 3651 | Pass | Sweden | 00:50:45.308 | 135 | Goal Kick |
| next 3 (excluded) | 3652 | Pass | Spain | 00:50:49.279 | 136 | Recovery |

## 100. World Cup 2022_3857275_cc0477d8-f477-46f3-9d56-2573394dd2d9

Case: **random** | team: France | delivery: outswinging -> penalty_spot_area | outcome: `possession_loss` | reason: `possession_change` | shot: 0 | first contact: defence | 4.0 s, 3 actions

| # | raw index | type | team | time | possession | detail |
|---|---|---|---|---|---|---|
| 0 | 401 | Corner | France | 00:15:08.977 | 33 | outswinging -> penalty_spot_area |
| 1 | 402 | Duel | France | 00:15:11.076 | 33 |  |
| 2 | 403 | Clearance | Tunisia | 00:15:11.076 | 33 |  |
| 3 | 404 | Pressure | France | 00:15:12.843 | 33 |  |
| 4 | 405 | Ball Recovery | Tunisia | 00:15:13.000 | 34 |  |
| next 1 (excluded) | 406 | Carry | Tunisia | 00:15:13.000 | 34 |  |
| next 2 (excluded) | 407 | Pressure | France | 00:15:18.770 | 34 |  |
| next 3 (excluded) | 408 | Dribbled Past | France | 00:15:21.593 | 34 |  |

