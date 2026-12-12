# Blind audit sheet

No extractor labels are shown. For each corner record `last_event_id` (last event inside the sequence, or `none`), `shot_15s` (yes/no), `goal` (yes/no) and `first_contact` (attack/defence/none).

Sequence rule. Read events in order. The sequence stops at the FIRST of: an event more than 15.0 s after the kick (excluded); a Half End or a new period (excluded); or any of the following, where the event itself is INCLUDED: a restart pass (throw-in, goal kick, corner), a Foul Committed, an Offside (or a Pass with an offside outcome), an Injury Stoppage, a change of possession number or possession team, or a Shot taken directly from the corner kick. Foul Won is not included. Other shots do not stop the sequence.

First contact. Take the first on-ball action. Skip Pressure, Foul Won and similar off-ball records, and skip a Ball Receipt* whose Detail says Incomplete. `attack` if that event's Team is the attacking team, `defence` otherwise, `none` if a foul or offside comes first.

## Euro 2020_3788759_58ce3d6a-9c75-4ffc-a88c-09a9981fab29
Attacking team: England, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.3 | 0ce7e1da-f256-451e-a3ca-e311bbe0cbb8 | Clearance | Scotland | 38 | England |  |
| 2 | 4.2 | ba05d6d2-e454-4f4e-93fd-1908b2776581 | Pass | England | 38 | England | Recovery |
| 3 | 4.2 | 646296a2-9af9-4b00-ad94-a65cc8404107 | Duel | Scotland | 38 | England | Aerial Lost |
| 4 | 4.7 | 96917114-14d0-404d-ad29-b700f962a292 | Ball Recovery | Scotland | 38 | England |  |
| 5 | 5.6 | 6c19952b-05d0-4b7d-9f7d-81e5a4ad0e8f | Pass | Scotland | 38 | England | Recovery |
| 6 | 6.9 | 5ffcaf7c-1749-4c39-b0a9-7a1054cf59fe | Ball Receipt* | Scotland | 38 | England |  |
| 7 | 6.9 | 1bf3aafe-29f2-466c-9773-f6b33ec952ed | Carry | Scotland | 38 | England |  |
| 8 | 7.8 | 4a2d1d7b-980b-477d-a8d2-098ecbe91e47 | Pressure | England | 38 | England |  |
| 9 | 8.7 | 4c54ba84-f901-4d86-84b0-3f9849ea71a2 | Dribble | Scotland | 38 | England |  |
| 10 | 8.7 | e35cb091-76af-4f25-86c3-1a8273e49ea4 | Duel | England | 38 | England | Tackle |
| 11 | 15.3 | 107cf66b-aeb5-493a-b611-7e06c93037b8 | Pass | England | 38 | England | Recovery |
| 12 | 16.7 | 0f8449c6-a82c-436a-881f-60866a82d114 | Ball Receipt* | England | 38 | England |  |
| 13 | 16.7 | 214e77f2-5485-404d-a106-362c4ea5e849 | Carry | England | 38 | England |  |
| 14 | 18.1 | 1d92519c-bbd7-4c90-9355-c91cbc31ac95 | Pass | England | 38 | England |  |
| 15 | 20.0 | cea95d52-be98-4470-87ab-8894093debf9 | Ball Receipt* | England | 38 | England |  |
| 16 | 20.0 | 72914ae1-ff54-4035-98da-e3c1408c7054 | Carry | England | 38 | England |  |

## Euro 2020_3795107_391f6e5b-6ef2-48c4-98bb-af01fac173bf
Attacking team: Italy, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.0 | 6748d018-e824-4431-8197-d989926148e0 | Ball Receipt* | Italy | 53 | Italy | Incomplete |
| 2 | 1.0 | a91de75a-5e4c-46fc-8b73-ebae6eb0c99f | Duel | Italy | 53 | Italy | Aerial Lost |
| 3 | 1.0 | 7c2883c1-a125-4332-a36e-cc07ca2be51d | Clearance | Belgium | 53 | Italy |  |

## World Cup 2022_3857269_90de6992-0f7f-4af5-bc6b-85faa2e10c33
Attacking team: Brazil, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.2 | af5d0954-82e0-4cd0-9fcd-1f99eb1a27c5 | Ball Receipt* | Brazil | 67 | Brazil |  |
| 2 | 1.2 | 1fb3770b-4499-4c21-aa45-b850842e2d99 | Carry | Brazil | 67 | Brazil |  |
| 3 | 1.7 | c218df67-a5a0-48a2-88a6-7d2331d478ea | Pass | Brazil | 67 | Brazil |  |
| 4 | 3.5 | fe162d55-61ae-45ae-b8eb-91849e7c91c5 | Ball Receipt* | Brazil | 67 | Brazil |  |
| 5 | 3.5 | 4c918dde-4b9e-443d-a06f-508c67ad8ac6 | Carry | Brazil | 67 | Brazil |  |
| 6 | 4.6 | b44c50f1-8818-4f40-89d6-2e4bfd55b906 | Pass | Brazil | 67 | Brazil |  |
| 7 | 5.7 | 245615f4-b9b6-4947-b058-3967b2ec819b | Ball Receipt* | Brazil | 67 | Brazil |  |
| 8 | 5.7 | bf5ab0da-6afc-4fe5-a893-dcf3fd3dd14d | Carry | Brazil | 67 | Brazil |  |
| 9 | 8.2 | 40caab94-3d3a-49e3-bd80-dc3cc7bea2b0 | Pressure | Switzerland | 67 | Brazil |  |
| 10 | 10.4 | 00207d72-2604-4d16-84f2-025966f7c9bc | Pass | Brazil | 67 | Brazil |  |
| 11 | 11.9 | e7bf9eab-fbce-4f8f-a147-bc430ecc7960 | Ball Receipt* | Brazil | 67 | Brazil | Incomplete |
| 12 | 11.9 | 083a99b3-9ab6-42f2-8fa2-9da87407ae59 | Goal Keeper | Switzerland | 68 | Switzerland |  |
| 13 | 11.9 | ed046b0b-e686-41aa-b838-15744f8181b4 | Carry | Switzerland | 68 | Switzerland |  |
| 14 | 16.6 | 455a09b4-4e24-47c4-8d47-6048523ea0d8 | Pass | Switzerland | 68 | Switzerland |  |
| 15 | 18.7 | 9ebc6450-188e-40b0-8c7a-a4f741223fcc | Ball Receipt* | Switzerland | 68 | Switzerland |  |
| 16 | 18.7 | 9d8ae393-984d-4396-9b7d-f15aa3d366c1 | Carry | Switzerland | 68 | Switzerland |  |

## World Cup 2022_3857271_16b024ed-4cd8-4753-922f-e84779b61213
Attacking team: England, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.8 | b1e36936-303c-420f-8a1b-fee7e95bbd90 | Ball Receipt* | England | 122 | England | Incomplete |
| 2 | 1.8 | 2fbaf3d9-517f-4777-8f0d-67270783d828 | Foul Committed | England | 122 | England |  |
| 3 | 1.8 | 75ca9785-3d37-403b-b3a6-3a0b6b12e082 | Foul Won | Iran | 122 | England |  |

## World Cup 2022_3857288_ee9bd871-c675-4d17-a6f5-b61f7a3c0632
Attacking team: Tunisia, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.6 | 8c70027b-baca-460c-b146-06b30841d641 | Ball Receipt* | Tunisia | 77 | Tunisia | Incomplete |
| 2 | 1.6 | 45c4376a-c103-47d1-97aa-fcf4b707bca2 | Duel | Tunisia | 77 | Tunisia | Aerial Lost |
| 3 | 1.6 | a433b5ba-1dc5-42ca-baaf-d60e03dc37fb | Clearance | Australia | 77 | Tunisia |  |
| 4 | 3.0 | 055b66d0-ee86-4584-a3c6-18df2941ce32 | Clearance | Australia | 77 | Tunisia |  |
| 5 | 6.3 | eff430fe-5661-49a5-8854-a7aa310bdaed | Ball Recovery | Tunisia | 77 | Tunisia |  |
| 6 | 6.3 | 980fb67b-cc85-4ffa-bc15-62ef769b4228 | Carry | Tunisia | 77 | Tunisia |  |
| 7 | 7.3 | 57c89a94-60ac-4e7a-bfc0-e10faa03149d | Pass | Tunisia | 77 | Tunisia |  |
| 8 | 9.7 | 9f22882e-d086-4867-b744-e38941986696 | Ball Receipt* | Tunisia | 77 | Tunisia |  |
| 9 | 9.7 | 43507cd7-9225-4ce3-bc91-6b474845160f | Carry | Tunisia | 77 | Tunisia |  |
| 10 | 13.7 | 2bbd5895-1961-4d5a-b155-6cab435c9b16 | Pass | Tunisia | 77 | Tunisia |  |
| 11 | 15.8 | 3d6314f7-dc91-4096-8b08-d2a14d090e9d | Ball Receipt* | Tunisia | 77 | Tunisia | Incomplete |
| 12 | 15.8 | eac38b6f-664e-4de4-96bc-b4f50f3ee85b | Foul Committed | Tunisia | 77 | Tunisia |  |
| 13 | 15.8 | e4600fda-dd59-4c19-b254-c3a0e696634a | Foul Won | Australia | 77 | Tunisia |  |

## World Cup 2022_3869684_8014aa86-0780-463d-8897-165e2ce2e384
Attacking team: Croatia, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 0.9 | c4d75b96-c296-4a90-a33f-e3e9f53d4ce5 | Clearance | Morocco | 26 | Croatia |  |
| 2 | 19.9 | 978195e8-a545-42f5-ad3b-6e17bcbc9afd | Pass | Croatia | 27 | Croatia | Throw-in |

## Euro 2020_3788757_5bc53747-543e-4efd-aee0-0e46805a4348
Attacking team: Belgium, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.8 | 17287d30-628a-43c7-b4af-c4b50f23672d | Ball Receipt* | Belgium | 193 | Belgium |  |
| 2 | 1.8 | bbed747c-3b17-450c-a1c9-726502fcec8e | Carry | Belgium | 193 | Belgium |  |
| 3 | 2.7 | 356f9af2-da64-4691-ba26-8bed38bfeb3c | Pass | Belgium | 193 | Belgium |  |
| 4 | 4.7 | 41c7146a-db06-474b-93fe-153f3c9f5c7b | Ball Receipt* | Belgium | 193 | Belgium |  |
| 5 | 4.7 | 8fe630fc-1a51-4673-9084-157016d30f0e | Carry | Belgium | 193 | Belgium |  |
| 6 | 5.5 | 5b2bd179-beea-4698-b428-4a972c280bad | Pass | Belgium | 193 | Belgium |  |
| 7 | 6.5 | 0ee9f1db-a618-40fe-bfb6-4e515b760714 | Ball Receipt* | Belgium | 193 | Belgium |  |
| 8 | 6.5 | d5cbe444-4e45-4754-84bb-a103d79c08d5 | Carry | Belgium | 193 | Belgium |  |
| 9 | 6.5 | 493fc290-ef81-4427-8d13-75717189eb9f | Pass | Belgium | 193 | Belgium |  |
| 10 | 7.3 | f4c6d1d2-9e71-4242-b548-60b85f48152d | Ball Receipt* | Belgium | 193 | Belgium |  |
| 11 | 7.3 | 4e30c74a-ec16-4a28-b164-0585ee20eb36 | Carry | Belgium | 193 | Belgium |  |
| 12 | 9.0 | e7c69080-cbb2-4bc7-b083-0f36b2e7d08e | Pass | Belgium | 193 | Belgium |  |
| 13 | 10.7 | adbded9b-396b-4f09-b2d2-7ad7a0f92894 | Ball Receipt* | Belgium | 193 | Belgium |  |
| 14 | 10.7 | de1234af-4780-44d9-a133-0aa91fde7098 | Carry | Belgium | 193 | Belgium |  |
| 15 | 11.4 | 3058a7ed-fb07-4207-8229-3baaded8fcd5 | Pass | Belgium | 193 | Belgium |  |
| 16 | 12.1 | 1e5de6c2-c88c-4eae-951d-9a3def2fdfa8 | Ball Receipt* | Belgium | 193 | Belgium |  |
| 17 | 12.1 | aa242468-435a-4d18-bfb6-eecd74fd72f3 | Carry | Belgium | 193 | Belgium |  |
| 18 | 12.9 | f230812a-a0ec-48e0-beac-74d4171b552d | Pass | Belgium | 193 | Belgium |  |
| 19 | 13.7 | 2c7e27aa-4e24-43ac-a790-9231fd50fe75 | Ball Receipt* | Belgium | 193 | Belgium |  |
| 20 | 13.7 | 61a019bb-b808-4700-bc5c-14cf61f280d3 | Carry | Belgium | 193 | Belgium |  |
| 21 | 14.4 | b0b8a860-4f00-4792-97ee-68d621f42331 | Pass | Belgium | 193 | Belgium |  |
| 22 | 15.6 | c33abab9-6749-4c54-9ff5-6e6c064dc2b2 | Ball Receipt* | Belgium | 193 | Belgium |  |
| 23 | 15.6 | b13aebea-eec6-4fa5-94f7-f248b2f3d505 | Carry | Belgium | 193 | Belgium |  |
| 24 | 19.6 | 3952b2cc-1721-45f9-80a0-5317473f1146 | Pass | Belgium | 193 | Belgium |  |

## Euro 2020_3788771_e44ff79f-fbdb-4bbb-8d3c-6ec377e49283
Attacking team: Croatia, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.1 | 7b0b2e2f-2b88-433f-9d45-8c89fdcf1c0f | Ball Receipt* | Croatia | 147 | Croatia |  |
| 2 | 1.1 | 427f2a2c-3c62-4a3c-b2dc-ff4ac3fad998 | Duel | Scotland | 147 | Croatia | Aerial Lost |
| 3 | 1.1 | 56d4b40f-cf16-41b5-b2c0-c1e2bddaacde | Shot | Croatia | 147 | Croatia | Goal |
| 4 | 1.9 | 72902000-4943-4290-91bd-05c8209ab212 | Goal Keeper | Scotland | 147 | Croatia |  |

## World Cup 2022_3857283_0bb1a2fb-9b56-4a6e-85f7-d58c5248aca8
Attacking team: Belgium, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.4 | d1ad70d2-ccb1-4da4-b76c-4d41f2a81c80 | Ball Receipt* | Belgium | 10 | Belgium | Incomplete |
| 2 | 1.4 | abad4412-6fee-45c7-9dee-64a92bdabafb | Duel | Belgium | 10 | Belgium | Aerial Lost |
| 3 | 1.4 | b236d0e4-7bdc-405b-bfaa-efcf83b3edda | Clearance | Morocco | 10 | Belgium |  |
| 4 | 3.2 | e894f5f7-bec7-4fa4-b781-5f4a592ca764 | Pass | Belgium | 10 | Belgium | Recovery |
| 5 | 5.6 | 313320e7-13ab-49e1-8045-8c3e5182489b | Ball Receipt* | Belgium | 10 | Belgium |  |
| 6 | 5.6 | 61e7db11-46c1-49d5-8474-72d1acc374fd | Carry | Belgium | 10 | Belgium |  |
| 7 | 7.6 | 37a1c274-a802-4e31-830c-6daa04462d56 | Pass | Belgium | 10 | Belgium |  |
| 8 | 7.7 | e4116de2-bc44-43e5-9c7e-0303c68c7860 | Block | Morocco | 10 | Belgium |  |
| 9 | 9.6 | d60dacfc-e430-4cbd-933c-236b8f04d9ac | Pass | Belgium | 10 | Belgium | Recovery |
| 10 | 10.6 | ff208c9d-3216-45aa-b285-c766a7240f76 | Clearance | Morocco | 10 | Belgium |  |
| 11 | 16.5 | fe5ea4c0-457e-4d09-a285-93b6e4c4ee3a | Pass | Belgium | 10 | Belgium | Recovery |
| 12 | 17.6 | b3124687-aba0-4edc-913b-beb1ebc665c3 | Ball Receipt* | Belgium | 10 | Belgium |  |
| 13 | 17.6 | 3ebf90f0-3835-4f00-90da-840b26fb9b19 | Carry | Belgium | 10 | Belgium |  |
| 14 | 19.7 | fedc5c85-5317-4a5c-ad10-b24efab579b7 | Pass | Belgium | 10 | Belgium |  |

## World Cup 2022_3857285_3b61c202-b667-46eb-8265-0a8972727ea1
Attacking team: Netherlands, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.5 | 6805e92f-0905-493e-a908-d7a8a52d29d9 | Clearance | Senegal | 66 | Netherlands |  |
| 2 | 4.1 | 5debe736-014f-4613-8a8e-0d1b5d682f3d | Ball Recovery | Netherlands | 66 | Netherlands |  |
| 3 | 4.1 | 7214576b-9163-45db-8b4b-e692ff93a542 | Carry | Netherlands | 66 | Netherlands |  |
| 4 | 7.1 | cbb699b4-3aaa-4835-9e70-92994f79550d | Pass | Netherlands | 66 | Netherlands |  |
| 5 | 8.6 | 0d35c1d2-fcf6-4db6-beec-e35aecf0eed9 | Clearance | Senegal | 66 | Netherlands |  |
| 6 | 18.4 | ead213b8-b055-49cf-8cda-686d11ec1d77 | Pass | Netherlands | 67 | Netherlands | Throw-in |

## World Cup 2022_3857276_3dca6069-de5d-4251-a566-ff80b35d590d
Attacking team: Canada, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.1 | 794b747b-dfa3-46ac-a557-04bd13c856e5 | Ball Receipt* | Canada | 146 | Canada |  |
| 2 | 1.1 | 5d36235a-d112-486c-8082-f6e38fb49304 | Pass | Canada | 146 | Canada |  |

## World Cup 2022_3857259_9f9e72f2-7aff-41a3-a65f-18819a82d48a
Attacking team: Cameroon, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.0 | b461cfae-9211-4513-9117-c29fabb4f908 | Clearance | Serbia | 88 | Cameroon |  |
| 2 | 7.2 | 2849f94e-71c5-42ff-b1c7-6e86a70e9fd7 | Half End | Cameroon | 88 | Cameroon |  |
| 3 | 7.2 | 5e9e8869-6f4f-4372-b53a-a967c27c5248 | Half End | Serbia | 88 | Cameroon |  |

## World Cup 2022_3869220_6adfb596-7824-488b-8087-2a4c36656456
Attacking team: Spain, period 3

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.6 | 426dd6aa-9fba-4d4d-936c-4aeb1fa81efb | Goal Keeper | Morocco | 192 | Spain |  |
| 2 | 3.4 | 9bbe33e1-072a-4188-9ed7-768a711b53a0 | Ball Recovery | Spain | 192 | Spain |  |
| 3 | 3.6 | 487e6618-8287-4346-9221-ec6bd1666314 | Shot | Spain | 192 | Spain | Blocked |
| 4 | 4.2 | fb8a4458-76a8-4d41-9466-2c5791741ab8 | Block | Morocco | 192 | Spain |  |
| 5 | 4.3 | eadf50e1-ebfc-44f7-b844-ea999b4dfba3 | Goal Keeper | Morocco | 192 | Spain |  |

## World Cup 2022_3857279_78817c44-69a6-49eb-ba1b-955e0327d410
Attacking team: Australia, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.0 | 66b3ada8-4e42-46e2-b5dc-5d17499e2dfe | Clearance | France | 75 | Australia |  |
| 2 | 3.9 | da9156ab-6b1f-4ca7-9389-28d32ac69d87 | Ball Recovery | Australia | 75 | Australia |  |
| 3 | 3.9 | 6eb1b2a8-4933-4ac6-b3cb-e779414aae6d | Carry | Australia | 75 | Australia |  |
| 4 | 4.4 | 8d72805c-16d7-46ff-ab72-0d0063ad9715 | Pass | Australia | 75 | Australia |  |
| 5 | 5.9 | 255d29db-a9c9-4778-98a8-1e5cc180ee87 | Ball Receipt* | Australia | 75 | Australia |  |
| 6 | 5.9 | a13b42e0-8a24-401b-8774-7ed8c4da6a26 | Carry | Australia | 75 | Australia |  |
| 7 | 6.6 | 0c52c441-087f-47ee-8766-fcf4cb912dc2 | Pass | Australia | 75 | Australia |  |
| 8 | 9.5 | 532f1adc-548d-4797-a5fe-a01f28347dea | Ball Receipt* | Australia | 75 | Australia |  |
| 9 | 9.5 | 50ee632a-4e94-4cc4-bcbc-453bc17f1fb0 | Carry | Australia | 75 | Australia |  |
| 10 | 10.1 | 8727a936-7673-4b70-8cf3-eb23829d0cd7 | Pass | Australia | 75 | Australia |  |
| 11 | 11.4 | 37a537d8-86aa-43a7-bce5-04874fe0dc3d | Ball Receipt* | Australia | 75 | Australia |  |
| 12 | 11.4 | b4b5318a-f77c-4436-bbad-96576648a8f2 | Carry | Australia | 75 | Australia |  |
| 13 | 14.2 | c5b2feb6-ca87-4e44-a852-6355b183953e | Pass | Australia | 75 | Australia |  |
| 14 | 15.7 | 2382bfd2-13f0-4c6c-aee7-02361d9a5ac8 | Ball Receipt* | Australia | 75 | Australia |  |
| 15 | 15.7 | c7de3b56-af14-4733-99ef-2b558b586bb0 | Carry | Australia | 75 | Australia |  |
| 16 | 18.1 | b2cc5311-5f5e-48dd-8fd7-5e0635a9eb72 | Pass | Australia | 75 | Australia |  |
| 17 | 20.0 | cdbed7eb-33b9-4250-9c87-b0ce9b10e8b3 | Ball Receipt* | Australia | 75 | Australia |  |
| 18 | 20.0 | e0f1fcbe-2bfb-48dd-a13f-5fa74139282b | Carry | Australia | 75 | Australia |  |

## World Cup 2022_3857275_88efae93-b660-4b65-bdc8-6951851eb384
Attacking team: France, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 0.9 | 6f262d8b-e7ca-40a9-bdf6-1257bb67ac0a | Ball Receipt* | France | 32 | France |  |
| 2 | 1.0 | 0c3009e7-70d6-4217-8bd9-6d0d006583ff | Duel | Tunisia | 32 | France | Aerial Lost |
| 3 | 1.0 | e4bcbe75-9610-43c3-a458-9fdccd5195e3 | Pass | France | 32 | France |  |
| 4 | 1.9 | cc8487dd-c1fc-44bf-93ba-0b19cfe38836 | Clearance | Tunisia | 32 | France |  |

## World Cup 2022_3869486_ce7a1924-2dd9-446e-a5af-4bb50a00590c
Attacking team: Portugal, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.1 | 07e845d7-6784-4c62-a082-82a84663f143 | Ball Receipt* | Portugal | 170 | Portugal |  |
| 2 | 3.0 | ac51e953-979d-4f33-b5db-50b8abc889ea | Pass | Portugal | 170 | Portugal |  |
| 3 | 4.0 | 55380be4-3fec-4de9-a20d-1acea515e494 | Clearance | Morocco | 170 | Portugal |  |
| 4 | 15.8 | d9401f06-0451-4401-bc78-fea7f092d593 | Pass | Portugal | 171 | Portugal | Throw-in |
| 5 | 18.4 | 1980cf70-5d43-496a-bff9-03e68da66539 | Ball Receipt* | Portugal | 171 | Portugal |  |
| 6 | 19.2 | 062e8a61-40fb-405e-8f7f-8da7ab9a951d | Pass | Portugal | 171 | Portugal |  |

## World Cup 2022_3857299_e6bb508b-d180-4ddc-9abc-19e27b2192e6
Attacking team: South Korea, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.3 | 558ba8e2-fe44-4408-bac3-7b55da7e0428 | Duel | South Korea | 154 | South Korea | Aerial Lost |
| 2 | 1.3 | 34fee9b6-2814-48bf-a757-89cde10760c4 | Clearance | Ghana | 154 | South Korea |  |
| 3 | 3.7 | 62e3472c-18d8-4d39-9a2f-66c8a9bc4c29 | Ball Recovery | South Korea | 154 | South Korea |  |
| 4 | 3.7 | 9968b962-3e7b-46a5-b29f-d68f78266015 | Carry | South Korea | 154 | South Korea |  |
| 5 | 5.0 | 99f5f0c4-80aa-49cc-87a2-725964058f8c | Pass | South Korea | 154 | South Korea |  |
| 6 | 6.4 | 897a8445-b0a7-4c60-beae-18892a08a23c | Ball Receipt* | South Korea | 154 | South Korea |  |
| 7 | 6.4 | ec961242-97c4-4a18-b217-28d329d556e0 | Carry | South Korea | 154 | South Korea |  |
| 8 | 7.5 | 4eeae736-df43-4324-9b93-05a83dbb6aa7 | Pass | South Korea | 154 | South Korea |  |
| 9 | 9.4 | 103fc78b-6fae-4770-92c9-843f22496d96 | Ball Receipt* | South Korea | 154 | South Korea | Incomplete |
| 10 | 9.4 | db6613ad-b9ab-4393-ae45-c24f2960009e | Clearance | Ghana | 154 | South Korea |  |
| 11 | 17.7 | 778b8e85-9350-4be6-9ec1-93069ab6091e | Pass | South Korea | 155 | South Korea | Throw-in |
| 12 | 18.4 | ac51151a-19e9-44bf-b94f-bcf4665c5ccd | Pressure | Ghana | 155 | South Korea |  |
| 13 | 18.7 | 0d477f7c-9140-4ac1-ade1-d7b987ff540f | Ball Receipt* | South Korea | 155 | South Korea |  |
| 14 | 18.7 | e2850e5d-4797-4d79-8960-c2cfc140938f | Pass | South Korea | 155 | South Korea |  |
| 15 | 19.8 | 11f253c0-ba12-402f-bcd1-29200bc16752 | Ball Receipt* | South Korea | 155 | South Korea |  |
| 16 | 19.8 | cd244080-414c-4969-8ab0-2f7ded8d4133 | Pass | South Korea | 155 | South Korea |  |

## World Cup 2022_3869219_9d5c65f2-64b3-4422-bbbb-f5c0bd970e39
Attacking team: Croatia, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.2 | 9fe46fcf-7ea2-4406-ad84-f9db18e79b1a | Ball Receipt* | Croatia | 128 | Croatia | Incomplete |
| 2 | 1.2 | 64d56b6a-f8c6-4527-868b-1d8171f6b33c | Duel | Croatia | 128 | Croatia | Aerial Lost |
| 3 | 1.2 | 8c627be1-c9c4-4693-aa0f-7fbeb6ac3800 | Clearance | Japan | 128 | Croatia |  |
| 4 | 3.1 | 4081f8c7-c323-440d-b9cf-83016e896db4 | Pass | Croatia | 128 | Croatia | Recovery |
| 5 | 4.3 | bbe5370e-aff6-44f3-90da-aaa9134f29f7 | Ball Receipt* | Croatia | 128 | Croatia | Incomplete |
| 6 | 4.3 | 6b15c72d-9f7a-4d56-b9b7-e2e643a85b35 | Interception | Japan | 128 | Croatia |  |
| 7 | 4.9 | 5f2fea87-2f09-43a4-a48b-97473a1dfc06 | Foul Committed | Croatia | 128 | Croatia |  |
| 8 | 4.9 | 3b212dd2-1660-42ce-8472-31816f7135ab | Foul Won | Japan | 128 | Croatia |  |

## World Cup 2022_3869152_9bc25dba-c010-4898-af31-32383fb8d366
Attacking team: Poland, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.8 | 60b34768-2dcc-4c97-8f2c-f6a9ffac7ba4 | Ball Receipt* | Poland | 77 | Poland |  |
| 2 | 2.8 | ab7da792-c093-4534-9c24-f985c63c5ec4 | Pass | Poland | 77 | Poland |  |
| 3 | 4.9 | 7680bf70-63fe-48b2-a212-ec4d807891fc | Goal Keeper | France | 77 | Poland |  |
| 4 | 5.2 | 6e2a2d9e-d13e-4018-9378-869d856c1bf8 | Block | Poland | 77 | Poland |  |
| 5 | 6.2 | f1b286f5-3a7e-4a8d-83df-e51e4dbf7508 | Ball Recovery | France | 78 | France |  |
| 6 | 19.8 | 5211d14d-512b-441a-ac69-0e6ef9a85ed6 | Pass | France | 78 | France |  |

## World Cup 2022_3857267_f1bb6155-b360-4ebb-9734-91473b9317dd
Attacking team: Senegal, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.0 | a5076b30-51a2-41d9-ade9-6baef26e57b2 | Clearance | Ecuador | 137 | Senegal |  |
| 2 | 11.3 | 34e72bf1-46c3-43ae-b3ef-bb0f4a52a968 | Pass | Senegal | 138 | Senegal | Throw-in |
| 3 | 12.9 | 53adec40-b113-4fa7-906a-5c521c8f7606 | Ball Receipt* | Senegal | 138 | Senegal |  |
| 4 | 12.9 | df20893f-7460-488a-9808-43216b40e4be | Carry | Senegal | 138 | Senegal |  |
| 5 | 13.0 | 34012335-76e5-4470-bf28-115ef95b59cb | Pressure | Ecuador | 138 | Senegal |  |
| 6 | 13.7 | ee8c6571-7530-440d-b30a-e60fbd61255d | Dispossessed | Senegal | 138 | Senegal |  |
| 7 | 13.7 | 5ecec429-6be6-45ff-ae5c-3ca028a61adc | Duel | Ecuador | 138 | Senegal | Tackle |

## World Cup 2022_3869117_0ba29580-e824-42f4-a639-17c02486facb
Attacking team: Netherlands, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.9 | 605c9d86-278b-448f-b755-a2f3097b71b5 | Ball Receipt* | Netherlands | 113 | Netherlands |  |
| 2 | 1.9 | 4a89fc4b-de82-47a4-b37e-f0288684ec0f | Duel | United States | 113 | Netherlands | Aerial Lost |
| 3 | 1.9 | ef5c7933-4077-49df-9152-d32b29d5bb12 | Shot | Netherlands | 113 | Netherlands | Off T |
| 4 | 2.9 | 14096a64-7d00-425d-9f21-cfe364b0e7f7 | Goal Keeper | United States | 113 | Netherlands |  |
| 5 | 16.9 | e2a44e11-a234-4f78-aafd-7792bacf7702 | Pass | United States | 114 | United States | Goal Kick |
| 6 | 18.3 | d86766f8-4ab7-44da-b186-7f4beb16fe50 | Ball Receipt* | United States | 114 | United States |  |
| 7 | 18.3 | d2a5fa18-146d-4d7b-bef3-f077548921f5 | Carry | United States | 114 | United States |  |

## World Cup 2022_3869219_08c594ef-d0b2-454a-b54b-b8e63519673f
Attacking team: Japan, period 3

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.1 | a81138a7-db56-48fa-834f-46df8d943009 | Ball Receipt* | Japan | 160 | Japan |  |
| 2 | 1.1 | 0ac4b920-e24a-478f-902c-d3793cf26db0 | Shot | Japan | 160 | Japan | Off T |
| 3 | 1.6 | a9731188-6759-4c19-af95-e5ae8d9aeedc | Goal Keeper | Croatia | 160 | Japan |  |

## World Cup 2022_3857280_ebcda4cf-6ebd-48ab-94c0-6cad0de31795
Attacking team: Brazil, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.9 | 473db0ac-992c-4e3b-baf5-ce202e7e8ccb | Clearance | Cameroon | 26 | Brazil |  |
| 2 | 5.0 | 93551259-f84c-4c17-a717-39ff557b55ec | Pressure | Brazil | 26 | Brazil |  |
| 3 | 5.1 | ac25f0a5-d402-447c-8e0b-fdd4f0f8a6b3 | Ball Recovery | Cameroon | 27 | Cameroon |  |
| 4 | 5.1 | e5bb3315-739c-4ec3-83b0-ea987d31534a | Carry | Cameroon | 27 | Cameroon |  |
| 5 | 5.7 | b12f45cf-4254-4f4f-97e3-490b4064113e | Foul Committed | Brazil | 27 | Cameroon |  |
| 6 | 5.7 | a27bf7d3-3dd0-48b6-9cbf-498dc86d4f74 | Foul Won | Cameroon | 27 | Cameroon |  |
| 7 | 18.5 | ef81191c-386a-4e10-a151-55b06a4d8232 | Pass | Cameroon | 28 | Cameroon | Free Kick |

## World Cup 2022_3857262_45c564f6-9e96-4d72-988a-34f2a12c3b17
Attacking team: South Korea, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.5 | ce791598-eec7-4924-9994-1960d21c5c89 | Ball Receipt* | South Korea | 21 | South Korea |  |
| 2 | 1.5 | c486d7b9-0f09-4a74-a043-93d16cce0452 | Carry | South Korea | 21 | South Korea |  |
| 3 | 2.4 | d1ba23ba-7aa0-4964-acc7-01d3cb54368c | Pass | South Korea | 21 | South Korea |  |
| 4 | 3.7 | e7ef1de1-da62-45bf-8993-b2ddf474324b | Ball Receipt* | South Korea | 21 | South Korea |  |
| 5 | 3.7 | 8fd940d0-710d-47c4-a7ff-ba8d5a8fe58b | Carry | South Korea | 21 | South Korea |  |
| 6 | 4.8 | e09d7a82-cda9-4737-b6fc-59ddcad1bc16 | Pass | South Korea | 21 | South Korea |  |
| 7 | 5.7 | c3b0f1a3-2f6f-4e62-956b-3fd1744e25cf | Ball Receipt* | South Korea | 21 | South Korea |  |
| 8 | 5.7 | 959fabc4-2b98-4a57-a9c1-1999400662dd | Shot | South Korea | 21 | South Korea | Saved |
| 9 | 6.3 | 6d064dd6-88bd-4fd1-af5f-1472cff223b8 | Goal Keeper | Portugal | 21 | South Korea |  |
| 10 | 6.5 | 0eb08dce-9edd-4cbe-bd64-5243093f988f | Block | South Korea | 21 | South Korea |  |
| 11 | 7.3 | 08b2f716-562d-4aa2-b9d6-30ea2c0599e3 | Offside | South Korea | 21 | South Korea |  |

## Euro 2020_3788775_58e2cc99-5c00-4ea9-aa68-d5e3c65e5923
Attacking team: Spain, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.5 | 4cda9cb7-f5e7-41a6-ade3-459fe8dceee1 | Ball Receipt* | Spain | 51 | Spain | Incomplete |
| 2 | 1.5 | 3179b678-9ce2-4608-a862-254dd6732b19 | Duel | Spain | 51 | Spain | Aerial Lost |
| 3 | 1.5 | 51f59054-8c38-47a1-8624-e34a60d00bbb | Clearance | Slovakia | 51 | Spain |  |

