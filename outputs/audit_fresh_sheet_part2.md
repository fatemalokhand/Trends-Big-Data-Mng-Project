# Blind audit sheet

No extractor labels are shown. For each corner record `last_event_id` (last event inside the sequence, or `none`), `shot_15s` (yes/no), `goal` (yes/no) and `first_contact` (attack/defence/none).

Sequence rule. Read events in order. The sequence stops at the FIRST of: an event more than 15.0 s after the kick (excluded); a Half End or a new period (excluded); or any of the following, where the event itself is INCLUDED: a restart pass (throw-in, goal kick, corner), a Foul Committed, an Offside (or a Pass with an offside outcome), an Injury Stoppage, a change of possession number or possession team, or a Shot taken directly from the corner kick. Foul Won is not included. Other shots do not stop the sequence.

First contact. Take the first on-ball action. Skip Pressure, Foul Won and similar off-ball records, and skip a Ball Receipt* whose Detail says Incomplete. `attack` if that event's Team is the attacking team, `defence` otherwise, `none` if a foul or offside comes first.

## Euro 2020_3788741_3833e165-a584-468f-a086-5980eec69685
Attacking team: Italy, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.4 | ce963750-05b6-44b9-9849-cf838fffbbdf | Ball Receipt* | Italy | 172 | Italy | Incomplete |
| 2 | 1.4 | 8052e03f-574c-4fe8-84f7-a969bcc3b76f | Foul Committed | Italy | 172 | Italy |  |
| 3 | 1.4 | 62e7b2e7-3da2-4574-878e-3131d046c200 | Foul Won | Turkey | 172 | Italy |  |
| 4 | 13.8 | b5073b16-d91c-459d-820c-0c3601fdf3ab | Pass | Turkey | 173 | Turkey | Free Kick |
| 5 | 15.7 | 1f93bb7e-8893-4ffe-9189-bf92bea68fa6 | Ball Receipt* | Turkey | 173 | Turkey |  |
| 6 | 15.7 | 1d3ab2e1-9c0b-4821-80dd-1455855cecb4 | Carry | Turkey | 173 | Turkey |  |
| 7 | 17.7 | 25495697-53b1-4ee0-a8ef-eb946615be92 | Pressure | Italy | 173 | Turkey |  |
| 8 | 18.3 | 397df21b-5817-4d12-9cd5-ef10e7e10e48 | Pass | Turkey | 173 | Turkey |  |
| 9 | 19.6 | f65746da-cd54-426c-ab64-e31577ed4309 | Ball Receipt* | Turkey | 173 | Turkey |  |
| 10 | 19.6 | 2264faad-dc2f-4ba1-b037-17717e34f86f | Pass | Turkey | 173 | Turkey |  |

## World Cup 2022_3857284_4cf029ce-961d-4e1c-85db-d8da69bd1228
Attacking team: Germany, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.2 | 89a11122-6782-4e13-a42b-a188879d9d96 | Clearance | Japan | 144 | Germany |  |
| 2 | 3.1 | 8888e408-cfff-48bd-913d-4611f2bd064d | Clearance | Japan | 144 | Germany |  |
| 3 | 6.4 | 53577f47-d6dd-4659-b811-9bb310fbbc01 | Pass | Germany | 144 | Germany | Recovery |
| 4 | 9.4 | 84235376-a724-4a98-9c09-fe278e4edb08 | Ball Receipt* | Germany | 144 | Germany |  |
| 5 | 9.4 | 5e2be8c0-104e-4062-8866-e9847d566895 | Pass | Germany | 144 | Germany |  |
| 6 | 10.8 | 0fc4053c-7c9b-4797-99da-447c0f545d13 | Pressure | Japan | 144 | Germany |  |
| 7 | 11.1 | 9071606d-e1b1-47df-ba38-f7aae5ec430f | Ball Receipt* | Germany | 144 | Germany |  |
| 8 | 11.1 | 8fe0211f-4695-40da-ac7e-ec204edfa3ac | Carry | Germany | 144 | Germany |  |
| 9 | 12.8 | ea758680-ed0d-4c05-8a69-c5e908ca5eb5 | Dribble | Germany | 144 | Germany |  |
| 10 | 12.8 | 678dee26-6ffe-4043-a1fe-b650e9aed1c7 | Duel | Japan | 144 | Germany | Tackle |
| 11 | 18.8 | fa7f9053-afa2-4bf4-9be9-7a9d0deecf2b | Pass | Germany | 145 | Germany | Throw-in |
| 12 | 19.9 | f4549121-927e-4f99-a75a-a752bd585abc | Ball Receipt* | Germany | 145 | Germany |  |
| 13 | 19.9 | f9e83ba6-4372-486b-a292-7ac80c37fc6e | Miscontrol | Germany | 145 | Germany |  |

## Euro 2020_3788754_669397be-1e73-4d3f-b95b-92c917bc90a2
Attacking team: Italy, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.4 | 5323c575-730e-4064-8902-613db477f01e | Ball Receipt* | Italy | 68 | Italy | Incomplete |
| 2 | 1.4 | e608df81-0f55-4e20-8938-c768b9ca2fba | Duel | Italy | 68 | Italy | Aerial Lost |
| 3 | 1.4 | 0833f08e-75b4-4bdd-af99-32728552a3c5 | Clearance | Switzerland | 68 | Italy |  |
| 4 | 3.5 | b39c55e4-5772-4929-a95c-9f93c51a695a | Clearance | Switzerland | 68 | Italy |  |
| 5 | 5.8 | 436ef369-b4f3-4ee1-b5a7-8d92d15ce808 | Pass | Italy | 68 | Italy | Recovery |
| 6 | 7.2 | 3364b9bb-ed44-4c41-9e36-bfea8d07b11e | Ball Receipt* | Italy | 68 | Italy |  |
| 7 | 7.2 | 282ee53b-b68e-411b-8e17-dc97497d44c1 | Carry | Italy | 68 | Italy |  |
| 8 | 13.4 | 10bf0756-8675-460d-8cfa-d51e189cc12f | Pass | Italy | 68 | Italy |  |
| 9 | 14.5 | 08a1bf53-b5a1-4f1e-a937-45b2d3198660 | Ball Receipt* | Italy | 68 | Italy |  |
| 10 | 14.5 | b1afb9b2-8912-41a7-955c-1e6babb5e9ef | Pass | Italy | 68 | Italy |  |
| 11 | 15.8 | 01945d4b-1445-4adf-95fa-5ccb4210227f | Ball Receipt* | Italy | 68 | Italy |  |
| 12 | 15.8 | be09bff4-1a8e-49f4-9bcc-436bd439c985 | Carry | Italy | 68 | Italy |  |
| 13 | 15.9 | 85c6982e-118a-49b1-884b-96bcc6c0864c | Pass | Italy | 68 | Italy |  |
| 14 | 17.1 | 3049615f-9461-4a26-aeec-f4892a9f747d | Ball Receipt* | Italy | 68 | Italy |  |
| 15 | 17.1 | 214074c7-e648-4479-ba41-877bfd75bf9e | Carry | Italy | 68 | Italy |  |
| 16 | 19.2 | 3584031f-ba94-40d3-8042-8301a1863180 | Pass | Italy | 68 | Italy |  |

## Euro 2020_3788758_7b463784-8139-485c-a6a4-dff3bd923322
Attacking team: Ukraine, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.2 | 110ec456-3a17-4a32-8308-68c34028ca38 | Ball Receipt* | Ukraine | 15 | Ukraine |  |
| 2 | 1.2 | fc0edf11-ee52-4b7e-8d88-9e0d402f1601 | Shot | Ukraine | 15 | Ukraine | Blocked |
| 3 | 1.4 | 90e96116-1c78-4c09-ba55-d37fcc662686 | Block | North Macedonia | 15 | Ukraine |  |
| 4 | 1.6 | a8819286-8297-4ea3-bdbc-f41196d77174 | Goal Keeper | North Macedonia | 15 | Ukraine |  |
| 5 | 2.2 | bdeff35d-5837-4910-a4b2-79d646acd8ef | Ball Recovery | Ukraine | 15 | Ukraine |  |
| 6 | 2.2 | b5f4b1b8-d5f1-4462-a54b-bdc523a8dc17 | Carry | Ukraine | 15 | Ukraine |  |
| 7 | 2.5 | d22ab5df-cae9-4601-8537-3070cd368303 | Dispossessed | Ukraine | 15 | Ukraine |  |
| 8 | 2.5 | 750926dd-a924-47d8-8c14-ba4c05f422e2 | Duel | North Macedonia | 15 | Ukraine | Tackle |
| 9 | 2.8 | 3185cc31-720f-4405-9182-684abb57046f | Block | Ukraine | 15 | Ukraine |  |
| 10 | 3.0 | 2fee5024-6d1c-4da1-95db-de0fe7a1d63b | Ball Recovery | North Macedonia | 15 | Ukraine |  |
| 11 | 3.0 | e349bc83-d0ce-4c77-9902-de3288c08c3a | Carry | North Macedonia | 15 | Ukraine |  |
| 12 | 3.4 | 367ce6a5-64a8-4ded-b3d2-8f17ab7dde90 | Pass | North Macedonia | 15 | Ukraine |  |
| 13 | 10.3 | 09a2ea2c-1083-430f-9b33-c60c41134761 | Pass | Ukraine | 16 | Ukraine | Throw-in |
| 14 | 11.3 | bf01f53a-8d7a-4113-99a1-437445a3c636 | Pressure | North Macedonia | 16 | Ukraine |  |
| 15 | 11.6 | aaa3540a-845f-4a87-80a3-6f5d4dbaac4e | Ball Receipt* | Ukraine | 16 | Ukraine |  |
| 16 | 11.6 | 901c4049-ad75-4ed0-9b91-6ce7212ef68d | Carry | Ukraine | 16 | Ukraine |  |
| 17 | 11.9 | 5056e6c8-b1f7-45b2-ac1d-7b36b0b81262 | Pass | Ukraine | 16 | Ukraine |  |
| 18 | 13.2 | 41856b4c-f91b-4867-91f6-4f8b5a996fc9 | Ball Receipt* | Ukraine | 16 | Ukraine |  |
| 19 | 13.2 | 7d065e03-f907-451f-ac64-060eaf754112 | Carry | Ukraine | 16 | Ukraine |  |
| 20 | 13.6 | 48960236-5ea1-4dfa-a5f3-55fd4f50a82c | Pass | Ukraine | 16 | Ukraine |  |
| 21 | 14.3 | 61662f6b-f3ce-45f2-a2f8-39cab128a7fe | Ball Receipt* | Ukraine | 16 | Ukraine |  |
| 22 | 14.3 | 7afd3f9c-df2f-41c6-be0c-534545498ec5 | Carry | Ukraine | 16 | Ukraine |  |
| 23 | 15.0 | 651e900a-1c03-4936-aadf-23cad57ace11 | Pressure | North Macedonia | 16 | Ukraine |  |
| 24 | 15.3 | 7abf8df5-5f03-4db2-891d-4c265bfd9a1f | Shot | Ukraine | 16 | Ukraine | Saved |
| 25 | 16.2 | 9e989ae7-b6d5-42f6-aec3-e20f39b86f31 | Goal Keeper | North Macedonia | 16 | Ukraine |  |

## Euro 2020_3794690_396e62d8-8347-4851-a748-989aa1220403
Attacking team: Netherlands, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.8 | 22d40490-8642-4306-ae81-6c118cb43cd8 | Ball Receipt* | Netherlands | 27 | Netherlands | Incomplete |
| 2 | 1.8 | ea1bb7e5-1115-4b65-a18a-7a2e431cf4bd | Duel | Netherlands | 27 | Netherlands | Aerial Lost |
| 3 | 1.8 | 485a0168-f2f0-47c2-b101-36b140eb93b2 | Clearance | Czech Republic | 27 | Netherlands |  |
| 4 | 4.4 | 5da876a0-5a90-4db0-af9a-d82a43700c5b | Duel | Czech Republic | 27 | Netherlands | Aerial Lost |
| 5 | 4.4 | 70fdd350-de12-4885-b7c4-a87ae232a4f5 | Pass | Netherlands | 27 | Netherlands | Recovery |
| 6 | 7.1 | 757aec64-abac-4ca6-a8c1-e3395fd2ec3c | Ball Receipt* | Netherlands | 27 | Netherlands | Incomplete |

## World Cup 2022_3869354_0e61ea7e-84cc-4f16-8268-33243d7a0e7e
Attacking team: England, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.1 | c33b5079-54d4-4c2d-b9e9-9994280af1ab | Clearance | France | 92 | England |  |
| 2 | 3.5 | 85f55751-5540-4172-9414-6ee3fa55b33c | Pass | England | 92 | England | Recovery |
| 3 | 4.7 | 4a1d75ef-278c-480b-9d95-fa02dbf74e5a | Ball Receipt* | England | 92 | England |  |
| 4 | 4.7 | 1005a0cd-efda-4b12-92a0-edec3f740581 | Shot | England | 92 | England | Saved |
| 5 | 5.4 | e6f44ffb-091d-413c-8d67-80705ae7ecc1 | Goal Keeper | France | 92 | England |  |

## Euro 2020_3788756_4002618b-9586-4e8c-b827-23d199bd2ffe
Attacking team: Austria, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.5 | 9ef74279-b3a4-4477-bd9c-d91d961721d7 | Ball Receipt* | Austria | 156 | Austria | Incomplete |
| 2 | 2.5 | 911edcc2-af60-4450-8ef5-59afa686cbc1 | Duel | Austria | 156 | Austria | Aerial Lost |
| 3 | 2.5 | 65b448a5-a2fe-496b-8533-4755d65f36a0 | Clearance | Netherlands | 156 | Austria |  |
| 4 | 15.7 | ad63f2d8-002c-4082-b60c-df0e061c2d0d | Pressure | Netherlands | 156 | Austria |  |
| 5 | 15.8 | 2a722cf7-5c56-46c0-a0ba-0b24cc9557cc | Pass | Austria | 157 | Austria | Throw-in |
| 6 | 16.5 | 774a310b-9a84-469c-b3a5-68022fe0c359 | Ball Receipt* | Austria | 157 | Austria |  |
| 7 | 16.5 | d7527e8b-c527-4c7c-aa5d-efbebd5d73be | Carry | Austria | 157 | Austria |  |
| 8 | 16.6 | 15389114-40e8-4280-86f7-d0ddc0a3b93a | Pass | Austria | 157 | Austria |  |
| 9 | 17.6 | a162ed24-fe20-431a-a38f-f8ede9d8e09b | Ball Receipt* | Austria | 157 | Austria |  |
| 10 | 17.6 | 7f1aeeb4-2127-49f2-a1cc-7fd0c098c35e | Carry | Austria | 157 | Austria |  |
| 11 | 17.8 | 3ac90031-5476-4149-9222-6ef740db13fb | Pass | Austria | 157 | Austria |  |
| 12 | 18.5 | 1c253321-9a1c-4f38-b2e0-498253736f09 | Ball Receipt* | Austria | 157 | Austria |  |
| 13 | 18.5 | 4590183a-6c3d-4cc1-868c-d1bf9a8739fa | Carry | Austria | 157 | Austria |  |

## World Cup 2022_3857263_51d5ec95-c8c4-4cd9-930d-6aa9b3266cbb
Attacking team: Germany, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.0 | 72aa7bbb-2170-4290-a3ed-1cd67ce88044 | Clearance | Spain | 115 | Germany |  |
| 2 | 4.9 | b600a761-39bc-471a-a4b0-15c72f3508dd | Duel | Spain | 115 | Germany | Aerial Lost |
| 3 | 4.9 | 968eba59-1616-42f9-b18d-a660f160bec2 | Pass | Germany | 115 | Germany | Recovery |
| 4 | 6.7 | 2c4d0f21-a2cf-42ec-85ea-761de7850e97 | Pressure | Spain | 115 | Germany |  |
| 5 | 7.0 | fe7ec2f2-3559-4056-90c9-643a69f6bf40 | Ball Receipt* | Germany | 115 | Germany |  |
| 6 | 7.0 | 26e314c0-b480-47fa-a588-0ca5e3c6ff58 | Carry | Germany | 115 | Germany |  |
| 7 | 8.5 | fabca2ea-b066-42f2-976f-9290e015bf33 | Pressure | Spain | 115 | Germany |  |
| 8 | 9.1 | e406e99e-0c0f-4b7f-be60-2c2e8abf6e38 | Dispossessed | Germany | 115 | Germany |  |
| 9 | 9.1 | 83a5983b-b8a3-4f64-b45a-75321c3f8f35 | Duel | Spain | 116 | Spain | Tackle |
| 10 | 10.3 | 922fa670-f9ce-4de5-b255-92044e219481 | Ball Recovery | Spain | 116 | Spain |  |
| 11 | 10.3 | d60548a7-cb72-4b90-b6ff-3eb945fdfbea | Carry | Spain | 116 | Spain |  |
| 12 | 11.2 | 75f1b4cc-ec1d-446a-b39f-ff908ff58584 | Pass | Spain | 116 | Spain |  |
| 13 | 13.2 | c6da3eea-3cf2-48aa-b919-902d28446cc2 | Ball Receipt* | Spain | 116 | Spain |  |
| 14 | 13.2 | d52c48d9-381e-40b5-87f6-527515fc2ce4 | Carry | Spain | 116 | Spain |  |
| 15 | 15.1 | b9d7db82-262c-4bae-9683-4c7586c836c5 | Pressure | Germany | 116 | Spain |  |
| 16 | 17.8 | 5597ba75-8442-4613-846a-8830b7e41f8c | Foul Committed | Germany | 116 | Spain |  |
| 17 | 17.8 | 718c690d-aa22-4692-86ac-0a6262b0ea6c | Foul Won | Spain | 116 | Spain |  |

## Euro 2020_3788742_733e6737-1f96-41cb-8dd2-dc7d12cbc1e6
Attacking team: Denmark, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.4 | a6d2816c-adb5-40e4-9425-937bd59afb01 | Clearance | Finland | 57 | Denmark |  |
| 2 | 4.4 | f231cecf-7a0f-493a-83b5-9892e1675b50 | Ball Recovery | Denmark | 57 | Denmark |  |
| 3 | 10.6 | e4b3d1b0-650d-44df-8ef1-ec41b1a5fa90 | Injury Stoppage | Finland | 57 | Denmark |  |
| 4 | 13.1 | 0281412e-3e08-402c-9b74-8bfa9192e79d | Injury Stoppage | Denmark | 57 | Denmark |  |

## World Cup 2022_3869321_f069cf38-3a81-45d6-80d8-56cf96eac05f
Attacking team: Netherlands, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 0.9 | fa3bc889-fe47-4533-8b91-5d6754efb918 | Ball Receipt* | Netherlands | 33 | Netherlands |  |
| 2 | 0.9 | e8e98dc3-0966-4170-909b-ade242eeea67 | Carry | Netherlands | 33 | Netherlands |  |
| 3 | 1.5 | cc10324d-4712-40a7-93fb-eab14b9d3f6b | Pass | Netherlands | 33 | Netherlands |  |
| 4 | 2.6 | 5c30e366-dea6-4c19-85b3-17372c08015f | Ball Receipt* | Netherlands | 33 | Netherlands |  |
| 5 | 2.6 | 954a8600-04c1-4e7b-b131-17632a3d45c8 | Carry | Netherlands | 33 | Netherlands |  |
| 6 | 3.3 | 7d9bbec6-e4b8-4092-ba84-38f80cf6b3b9 | Pass | Netherlands | 33 | Netherlands |  |
| 7 | 4.1 | 3e3dd7a2-a747-4ed6-a705-3ea37f5d3a17 | Clearance | Argentina | 33 | Netherlands |  |
| 8 | 6.6 | cf8a30e9-7ae0-4c06-a799-4532b97e9f5d | Ball Recovery | Netherlands | 33 | Netherlands |  |
| 9 | 8.3 | 25e65ee5-0ae3-4a5f-801b-d7dea2123e5e | Pressure | Argentina | 33 | Netherlands |  |
| 10 | 9.7 | db44474c-778b-4aa9-942a-520a82e0e75b | Ball Recovery | Netherlands | 33 | Netherlands |  |
| 11 | 9.7 | 36195be5-b5d6-47c2-b4d5-19dc4edbee5d | Carry | Netherlands | 33 | Netherlands |  |
| 12 | 10.4 | 7e02d0ba-e854-4cec-9a84-1ece5da78edc | Pass | Netherlands | 33 | Netherlands |  |
| 13 | 11.6 | 9d4f07bc-447e-43a1-8130-458a758e009e | Pressure | Argentina | 33 | Netherlands |  |
| 14 | 11.6 | 7a5f70b0-f727-4d96-9985-ab66c845ba29 | Ball Receipt* | Netherlands | 33 | Netherlands |  |
| 15 | 11.6 | dade640e-714f-4f36-a0bd-5acf07e8bd75 | Pass | Netherlands | 33 | Netherlands |  |
| 16 | 12.3 | 0fa83410-a1d4-4ad5-b814-218d795c4741 | Ball Receipt* | Netherlands | 33 | Netherlands |  |
| 17 | 12.3 | f970b362-9faf-4f97-9227-34dceaeb6bf0 | Pass | Netherlands | 33 | Netherlands |  |
| 18 | 13.6 | a236e092-800f-423c-8a5e-8088edf3c59c | Ball Receipt* | Netherlands | 33 | Netherlands | Incomplete |
| 19 | 13.6 | c63e38ed-0866-4095-9cff-e0e773a1013f | Interception | Argentina | 34 | Argentina |  |
| 20 | 13.6 | 5f58dece-99b7-4fb8-b35a-cf79d0b72696 | Carry | Argentina | 34 | Argentina |  |
| 21 | 15.2 | 0732732e-d008-4608-8a87-0dd579aea355 | Pressure | Netherlands | 34 | Argentina |  |
| 22 | 15.4 | d21e0ddc-8d52-4ebf-ba8c-92f17a6eb878 | Pass | Argentina | 34 | Argentina |  |
| 23 | 17.1 | 5e45b612-b1f3-4eea-81ea-b6c972aaf957 | Ball Receipt* | Argentina | 34 | Argentina |  |
| 24 | 17.1 | 7208f41a-fb0a-42d9-96fa-7b593080e5dd | Carry | Argentina | 34 | Argentina |  |
| 25 | 17.9 | 1f5f8fea-c8b1-4eac-8246-09ea3281e1ab | Pass | Argentina | 34 | Argentina |  |
| 26 | 18.4 | 737d80de-a914-4f86-ac6c-2b9f5940ff2c | Ball Receipt* | Argentina | 34 | Argentina | Incomplete |
| 27 | 18.4 | b17c2758-3c6a-45e7-8f36-93218cc8114c | Interception | Netherlands | 34 | Argentina |  |
| 28 | 19.5 | b4d8f200-c3ff-407c-8803-ab8c37d1dfdf | Clearance | Netherlands | 34 | Argentina |  |

## World Cup 2022_3857292_ee219672-e20b-46b3-9da8-f8e145a49719
Attacking team: Germany, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.7 | 8911070a-ecbd-4d9d-910e-2ae1f9df879c | Clearance | Costa Rica | 25 | Germany |  |
| 2 | 4.1 | 5db18b2c-5d9a-4ef8-b1e0-7570a4b729fd | Ball Recovery | Costa Rica | 25 | Germany |  |
| 3 | 4.1 | 0cdc18b5-4515-4ee3-bd9e-0ac292a66536 | Carry | Costa Rica | 25 | Germany |  |
| 4 | 5.9 | 11cb55ee-86eb-49de-a4ba-6194470bc13c | Pressure | Germany | 25 | Germany |  |
| 5 | 6.5 | f8f9beac-aaa6-4815-b082-800c3ff31743 | Miscontrol | Costa Rica | 25 | Germany |  |
| 6 | 6.6 | 2ee07efe-fdae-4e61-9983-ac3639acfbbc | Pressure | Germany | 25 | Germany |  |
| 7 | 7.9 | cc218f88-a125-4cdb-b1ad-59fde3c2f58a | Foul Committed | Costa Rica | 25 | Germany |  |
| 8 | 7.9 | 09aab0bc-bdfe-447a-84df-fcd3d282179a | Foul Won | Germany | 25 | Germany |  |

## World Cup 2022_3857292_9a1c0409-3e94-4a3d-9947-9379b7f448e6
Attacking team: Germany, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.4 | a60f9c9b-c3d8-46ca-8529-f1aafd7de4bc | Ball Receipt* | Germany | 102 | Germany | Incomplete |
| 2 | 1.4 | 11e4f49a-6725-43fa-b71f-a2b18293db47 | Interception | Costa Rica | 103 | Costa Rica |  |
| 3 | 1.4 | 667fff5b-4152-4cfd-9d36-9aef26832184 | Carry | Costa Rica | 103 | Costa Rica |  |
| 4 | 3.4 | e01174d9-1222-4039-accf-7e0e99d4731a | Pass | Costa Rica | 103 | Costa Rica |  |
| 5 | 5.5 | ca2213d6-b261-49a3-ab9a-85846344db6f | Ball Receipt* | Costa Rica | 103 | Costa Rica | Incomplete |
| 6 | 5.5 | f7749824-0c88-43ed-b0eb-ed878b627b0f | Pass | Germany | 103 | Costa Rica | Recovery |
| 7 | 8.1 | c38a3876-9f4b-40ab-ab67-afbd28225b38 | Pass | Costa Rica | 103 | Costa Rica | Recovery |
| 8 | 11.8 | 31f91282-6ab3-4269-8285-325dd3b85d92 | Ball Receipt* | Costa Rica | 103 | Costa Rica |  |
| 9 | 11.8 | 74c733f8-c79b-439c-a4ba-87aa883e5df6 | Duel | Germany | 103 | Costa Rica | Aerial Lost |
| 10 | 11.8 | cef906ed-6afb-45d7-ae29-16a8920c852d | Pass | Costa Rica | 103 | Costa Rica |  |
| 11 | 15.0 | b80a23c7-7489-4346-92e4-587c38fafa66 | Ball Receipt* | Costa Rica | 103 | Costa Rica | Incomplete |
| 12 | 15.0 | 12f99e0d-9b7d-49e5-b183-201b66bdf2ef | Ball Recovery | Germany | 104 | Germany |  |
| 13 | 15.0 | 34ff3889-15d9-40c1-a6a9-48110de944da | Carry | Germany | 104 | Germany |  |
| 14 | 17.2 | 59cf2e89-8692-407d-8e62-cf382e84bca8 | Pass | Germany | 104 | Germany |  |
| 15 | 18.3 | 3e8fa710-04f0-4960-be4b-d582ba1a92a2 | Ball Receipt* | Germany | 104 | Germany |  |
| 16 | 18.3 | b1cc69e3-4042-45ca-b1b3-8a196083bf04 | Pass | Germany | 104 | Germany |  |
| 17 | 19.1 | 82aff058-7d44-455b-8ad5-cbfc670abd3e | Ball Receipt* | Germany | 104 | Germany |  |
| 18 | 19.1 | a39ada3a-64f9-4003-9bbb-945f20b0c99c | Carry | Germany | 104 | Germany |  |

## Euro 2020_3794692_9ba79da7-2476-4b2f-989d-009d6644ca3e
Attacking team: Sweden, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.0 | fce9f151-7393-4e95-ab72-c68657e7231a | Ball Receipt* | Sweden | 101 | Sweden | Incomplete |
| 2 | 2.0 | 1125049d-c29e-40a5-9c7b-29023bf031c1 | Duel | Sweden | 101 | Sweden | Aerial Lost |
| 3 | 2.0 | 061e8a5b-94e4-48eb-bb16-8f7ec84a6744 | Clearance | Ukraine | 101 | Sweden |  |
| 4 | 3.9 | 7c4bc17b-dec7-4a40-9397-e84b2239df1e | Ball Recovery | Sweden | 101 | Sweden |  |
| 5 | 3.9 | 758d381a-49f4-48fe-9a1c-8acbf1dc64c2 | Carry | Sweden | 101 | Sweden |  |
| 6 | 6.0 | 03f9061e-5030-4da7-bf41-6c8fa17ab678 | Pressure | Ukraine | 101 | Sweden |  |
| 7 | 6.7 | 6599c970-fc80-42b9-b33e-cc6ab9ad3e21 | Shot | Sweden | 101 | Sweden | Saved |
| 8 | 7.4 | 7171546b-9403-495e-8a5a-154d6c5ef31a | Goal Keeper | Ukraine | 101 | Sweden |  |

## Euro 2020_3788770_a6ed33dc-b596-4959-ad39-ca3985a1f80b
Attacking team: Netherlands, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 4.6 | 78656b9f-d8fe-42f1-b543-be729e3f83c7 | Ball Receipt* | Netherlands | 65 | Netherlands |  |
| 2 | 4.6 | a40d27d3-93ca-4276-bf5c-e535c477f6f6 | Carry | Netherlands | 65 | Netherlands |  |
| 3 | 5.1 | ad508c1f-148a-4b51-b9dc-e2aa137bef13 | Pressure | North Macedonia | 65 | Netherlands |  |
| 4 | 8.1 | dd837c5f-596a-4bb4-ae82-e2a6414ff269 | Dispossessed | Netherlands | 65 | Netherlands |  |
| 5 | 8.1 | 3e194c3c-2ff5-4199-8db5-3c4f4a4fef80 | Duel | North Macedonia | 65 | Netherlands | Tackle |
| 6 | 9.0 | 92c5d2d3-ff7d-47fb-94ff-3f46e37a83e6 | Ball Recovery | Netherlands | 65 | Netherlands |  |
| 7 | 9.0 | e267707e-2fd1-4c6d-9ca8-34f5a4003a9e | Carry | Netherlands | 65 | Netherlands |  |
| 8 | 10.2 | c07efb29-71d1-4662-bf4b-2dd41c7485d5 | Pressure | North Macedonia | 65 | Netherlands |  |
| 9 | 10.6 | cce296bb-ed25-44fa-9fcf-949b64df12c1 | Dribble | Netherlands | 65 | Netherlands |  |
| 10 | 10.6 | 6ae69bab-a4b1-459d-a087-72b2d5af6c8e | Duel | North Macedonia | 65 | Netherlands | Tackle |

## World Cup 2022_3857254_a99a1ae7-392d-4884-acd9-f1a450e4f527
Attacking team: Denmark, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.3 | 5bbaaa35-bce2-44b8-9f48-dcdadbb07159 | Ball Receipt* | Denmark | 191 | Denmark |  |
| 2 | 2.3 | 5284c9b0-dada-4805-8719-da4fdfdd4a15 | Duel | Tunisia | 191 | Denmark | Aerial Lost |
| 3 | 2.3 | c58e2f4e-aec8-490c-a773-c32f43fd00ed | Shot | Denmark | 191 | Denmark | Saved |
| 4 | 4.0 | be564759-efb9-482e-8f91-c170c339bf11 | Goal Keeper | Tunisia | 191 | Denmark |  |
| 5 | 19.3 | e1531648-0748-4b88-898b-c18b88add4c4 | Pass | Tunisia | 192 | Tunisia |  |

## Euro 2020_3788776_8910ef35-1e09-4857-97f1-c1753f3cd537
Attacking team: Poland, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.7 | 9dba97a0-2983-4e89-9819-73d8de64dc22 | Duel | Poland | 86 | Poland | Aerial Lost |
| 2 | 1.7 | c5de5ede-e031-4ec0-b8a5-6a86470ba969 | Clearance | Sweden | 86 | Poland |  |
| 3 | 3.3 | d2facd58-8263-491f-abd4-24eedb7d5dc4 | Clearance | Sweden | 86 | Poland |  |
| 4 | 8.1 | 62c46a02-b067-47e4-8dcc-0595f2be7a2f | Pass | Poland | 86 | Poland | Recovery |
| 5 | 9.7 | fe8eb984-12d5-4365-a676-f41d6fff7c0e | Ball Receipt* | Poland | 86 | Poland |  |
| 6 | 9.7 | 9417cd97-4db7-453f-ac3b-288aa1ba477d | Carry | Poland | 86 | Poland |  |
| 7 | 11.8 | a5f790e8-dda4-49c5-9e4b-98209e418da8 | Pass | Poland | 86 | Poland |  |
| 8 | 14.6 | 8001ffb9-8516-478b-a390-58d850101c7c | Ball Receipt* | Poland | 86 | Poland |  |
| 9 | 14.6 | f1c0df51-7d32-4b2a-9c78-7d801ec2d39b | Pass | Poland | 86 | Poland |  |
| 10 | 14.6 | 6b657679-3cb0-4627-87c4-1d9193c3ebc9 | Duel | Sweden | 86 | Poland | Aerial Lost |
| 11 | 16.2 | 2b245c05-4c3e-4305-b91b-f8068d522620 | Clearance | Sweden | 86 | Poland |  |

## Euro 2020_3795109_4b417d27-0e78-44fd-aa38-d244ae5dbaa0
Attacking team: Czech Republic, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.7 | 5b03fe3a-b951-497b-9cea-1d814f5161dc | Ball Receipt* | Czech Republic | 66 | Czech Republic |  |
| 2 | 2.6 | 12250fb7-9e6e-4d5f-831b-d731f8002ebf | Pass | Czech Republic | 66 | Czech Republic |  |
| 3 | 2.8 | 09c12305-0892-4631-8ea4-404b4bf4aee6 | Block | Denmark | 66 | Czech Republic |  |
| 4 | 19.1 | 612bbc09-46c3-4343-8327-5c148bce81d6 | Pass | Czech Republic | 67 | Czech Republic | Throw-in |

## Euro 2020_3795109_f7219cf3-7cb8-485a-8d85-e18f90510dab
Attacking team: Czech Republic, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 0.7 | a5aa1e39-528b-4a92-b4d7-907420ffc35a | Ball Receipt* | Czech Republic | 95 | Czech Republic |  |
| 2 | 2.4 | 4492542d-f6fa-4298-b521-5748546d3be7 | Pass | Czech Republic | 95 | Czech Republic |  |
| 3 | 4.5 | ff8e706a-9523-47ff-8b3e-3586babb1cd4 | Clearance | Denmark | 95 | Czech Republic |  |
| 4 | 6.2 | 96346fdd-6198-4b7b-84ca-7008fb74324f | Clearance | Denmark | 95 | Czech Republic |  |
| 5 | 8.5 | 888efbf6-6e33-4e8a-9300-c87ef98c29d8 | Pass | Denmark | 95 | Czech Republic | Recovery |
| 6 | 11.2 | 7dd569b5-cb50-45f5-8562-d104d07551e1 | Ball Receipt* | Denmark | 95 | Czech Republic |  |
| 7 | 11.2 | 3b09e332-e60b-4ad0-8784-916b53e9108a | Pass | Denmark | 95 | Czech Republic |  |
| 8 | 12.6 | f44aa46d-0eeb-449e-9d18-8febf974e7c8 | Ball Recovery | Czech Republic | 95 | Czech Republic |  |
| 9 | 12.6 | 6fd596c2-243d-414c-b223-d51abf941cfd | Carry | Czech Republic | 95 | Czech Republic |  |
| 10 | 13.7 | 708c7e8c-48fa-40c0-9794-99ee6d2cc12f | Pass | Czech Republic | 95 | Czech Republic |  |
| 11 | 15.5 | ce85f1dd-e43a-4501-b2fa-91780bae03da | Ball Receipt* | Czech Republic | 95 | Czech Republic | Incomplete |
| 12 | 15.5 | f79bd153-f0ae-4cef-b8b9-115943186c50 | Interception | Denmark | 95 | Czech Republic |  |
| 13 | 16.9 | 2a4eba6f-713c-4f69-82e1-748377947bf5 | Ball Recovery | Czech Republic | 95 | Czech Republic |  |
| 14 | 16.9 | e9328d13-50df-4c7c-811e-df2cb5a39f22 | Carry | Czech Republic | 95 | Czech Republic |  |
| 15 | 17.2 | b25f1f52-f7df-40cd-a9a1-8ffd81b4fe9e | Pressure | Denmark | 95 | Czech Republic |  |
| 16 | 19.5 | bba9fcf7-ccf0-4c83-9591-85025b40b458 | Pass | Czech Republic | 95 | Czech Republic |  |

## World Cup 2022_3869254_c953c4aa-70fb-4ce3-b0b3-bd3ef7b85411
Attacking team: Portugal, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.1 | 4d375a0b-2a1a-4c42-b17c-8eebabbfe370 | Ball Receipt* | Portugal | 88 | Portugal |  |
| 2 | 1.3 | 634ecff1-3b98-453c-9909-c8a59c1c9ba3 | Duel | Switzerland | 88 | Portugal | Aerial Lost |
| 3 | 1.3 | 4232fdf4-5a2b-47bf-ae3b-0f5fdeea3684 | Shot | Portugal | 88 | Portugal | Wayward |
| 4 | 1.3 | 44e87ce5-d03c-45d3-9146-e603c7948212 | Goal Keeper | Switzerland | 88 | Portugal |  |
| 5 | 1.9 | 5c6a17f0-c985-4a44-b735-0ae55fb61306 | Clearance | Switzerland | 88 | Portugal |  |
| 6 | 3.4 | 560074de-c22e-43ce-a1de-cfaaf82c8142 | Ball Recovery | Switzerland | 88 | Portugal |  |
| 7 | 3.4 | 44253882-925c-4e6d-8bac-94eb7ea67482 | Carry | Switzerland | 88 | Portugal |  |
| 8 | 4.3 | 208d71b4-1418-4a03-85a6-f1366b770116 | Pressure | Portugal | 88 | Portugal |  |
| 9 | 5.1 | 285ee532-8431-460c-a0a5-5a7d5154aa2b | Pass | Switzerland | 88 | Portugal |  |
| 10 | 5.9 | 3aea9cee-ca4a-4ecc-8e69-771649677aae | Ball Receipt* | Switzerland | 88 | Portugal |  |
| 11 | 5.9 | 4b8d5b7e-e5b7-41f3-bf30-a8d69db4a993 | Carry | Switzerland | 88 | Portugal |  |
| 12 | 6.2 | f47f1baa-545c-4858-8285-efa512c346e7 | Pressure | Portugal | 88 | Portugal |  |
| 13 | 6.5 | 232a14e5-5f2d-40c5-b5cd-6d2074266adc | Pass | Switzerland | 88 | Portugal |  |
| 14 | 9.5 | 380a95af-ae81-48cc-a004-9f03fdfaaf02 | Pass | Portugal | 88 | Portugal | Recovery |
| 15 | 12.4 | 105d0721-d9f9-478c-9186-bd9ffea98400 | Ball Receipt* | Portugal | 88 | Portugal |  |
| 16 | 12.4 | 83f388ab-7db8-4540-a257-23b209448c05 | Carry | Portugal | 88 | Portugal |  |
| 17 | 16.2 | 14c10d83-8132-4060-9349-b8f94b604326 | Pass | Portugal | 88 | Portugal |  |

## Euro 2020_3795221_f777b163-6114-4a0c-bd6b-2c6fed64cefc
Attacking team: Denmark, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.6 | 19cca084-9e99-4b68-a331-6c025a1ff50b | Goal Keeper | England | 35 | Denmark |  |
| 2 | 2.9 | c07707e8-799a-4b8d-9273-c2bb1e88ba1c | Clearance | England | 35 | Denmark |  |
| 3 | 4.1 | 540c08d8-9940-4bd9-b392-e7cd0be9664e | Pressure | England | 35 | Denmark |  |
| 4 | 4.8 | 4acdea47-7d19-491b-baac-51f5bc1588df | Pass | Denmark | 35 | Denmark | Recovery |
| 5 | 7.2 | bf8e424f-955d-4b0c-ab80-c495ab2fee26 | Ball Receipt* | Denmark | 35 | Denmark |  |
| 6 | 7.2 | 02a747b4-d592-4540-87f9-d4136c6c6c53 | Carry | Denmark | 35 | Denmark |  |
| 7 | 9.5 | 4371128d-55d6-43c9-9353-a5f22939f804 | Pressure | England | 35 | Denmark |  |
| 8 | 10.9 | 2046f4c0-9bcf-4cf2-9e56-685b0d99de38 | Miscontrol | Denmark | 35 | Denmark |  |
| 9 | 11.1 | 0ddc0000-e1a2-4114-a3a9-6557c85de7d9 | Ball Recovery | England | 36 | England |  |
| 10 | 11.1 | 59b1a484-1afc-4645-a5c9-56102b95d550 | Carry | England | 36 | England |  |
| 11 | 12.6 | 18fc79de-a628-4247-ac5d-ab80d3d0dbaa | Foul Committed | Denmark | 36 | England |  |
| 12 | 12.6 | 33946339-2355-4100-af6f-659c9ac94757 | Foul Won | England | 36 | England |  |

## World Cup 2022_3857301_bbdc4af3-5146-4d22-901b-c02f024c9a21
Attacking team: Qatar, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.4 | 7675a466-e7a6-4dd0-97f9-d5bf7b670736 | Clearance | Senegal | 83 | Qatar |  |
| 2 | 4.8 | b8a5ee84-34c7-41e2-8424-b46151ea68f7 | Pressure | Qatar | 83 | Qatar |  |
| 3 | 5.0 | 4c04f6aa-0abe-4c71-ad7e-890ced9b75f3 | Ball Recovery | Senegal | 83 | Qatar |  |
| 4 | 5.0 | 9c463e1c-94b1-42b9-9565-eea9d7c98fba | Carry | Senegal | 83 | Qatar |  |
| 5 | 5.1 | 79b7015e-161c-4cec-8596-1d17a6bcc19f | Dribble | Senegal | 83 | Qatar |  |
| 6 | 5.1 | 1cf6fd8b-9171-4d0d-9924-b0de788585e1 | Duel | Qatar | 83 | Qatar | Tackle |

## World Cup 2022_3857271_17a20b7f-3896-414b-a779-7fd08690bc89
Attacking team: England, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.3 | 6f6e16e0-774e-43da-a64a-04aea9e8ba0e | Ball Receipt* | England | 49 | England |  |
| 2 | 2.3 | f038e085-87e2-487e-8469-ced289962231 | Duel | Iran | 49 | England | Aerial Lost |
| 3 | 2.3 | 917f981b-83d2-4be6-b1bd-e36f295c5193 | Pass | England | 49 | England |  |
| 4 | 3.6 | ef3d0022-dcf8-4497-a477-5b753293686e | Ball Receipt* | England | 49 | England |  |
| 5 | 3.7 | c9bdb7ab-5b37-4fea-a46b-5969a3563175 | Shot | England | 49 | England | Goal |
| 6 | 3.7 | fd28a0d9-b984-4342-8d41-ee4c79b7f51a | Block | Iran | 50 | Iran |  |
| 7 | 4.4 | d8975b1e-2997-4d50-bd81-76caac98586a | Goal Keeper | Iran | 50 | Iran |  |

## World Cup 2022_3857287_5f4bded2-2fa6-4b2c-8dec-824f21f6ee7f
Attacking team: South Korea, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.0 | daa0c1ab-b39b-4180-888f-34ccea41c3e3 | Clearance | Uruguay | 18 | South Korea |  |
| 2 | 5.3 | 9c35c065-3ea4-4ad4-9852-4a6d68bb049f | Ball Recovery | South Korea | 18 | South Korea |  |
| 3 | 5.3 | 8e439976-ea0f-4c4e-85cc-dcc01b136b8a | Carry | South Korea | 18 | South Korea |  |
| 4 | 6.6 | a00b8303-9324-4d83-b939-000906758f07 | Pass | South Korea | 18 | South Korea |  |
| 5 | 6.7 | db16499e-467c-4c3d-a615-07441d0bedb3 | Block | Uruguay | 18 | South Korea |  |

## Euro 2020_3788753_cb118979-b508-4b13-96d0-81b5d4dc14c6
Attacking team: Russia, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.3 | 4e9ff05d-e8eb-4b46-91e3-e88435c5ee2e | Clearance | Finland | 5 | Russia |  |
| 2 | 4.4 | d74ee8d8-41a3-44c6-a83d-1940549f146e | Ball Recovery | Russia | 5 | Russia |  |
| 3 | 4.4 | 199eb71c-3fd1-49b1-b53f-009483ada47c | Carry | Russia | 5 | Russia |  |
| 4 | 5.7 | eac2c947-f22a-46fb-abcf-ee8f8c1f8788 | Pressure | Finland | 5 | Russia |  |
| 5 | 6.7 | 460eccb1-a437-4d3e-90c7-b8952fae08c5 | Pass | Russia | 5 | Russia |  |
| 6 | 9.0 | 407f1cac-87f2-4115-bb89-ff75a9cba9ae | Ball Receipt* | Russia | 5 | Russia |  |
| 7 | 9.0 | 2d04c4c4-c761-4020-9216-6386f0aba5a8 | Carry | Russia | 5 | Russia |  |
| 8 | 9.2 | ad90de40-93f8-4da8-b7d1-3594293a4174 | Pass | Russia | 5 | Russia |  |
| 9 | 10.4 | fa286e2e-59d2-4c2b-bf45-e2abd71b50ef | Ball Receipt* | Russia | 5 | Russia |  |
| 10 | 10.4 | b89798fc-9cd9-4383-8912-8920ae406544 | Carry | Russia | 5 | Russia |  |
| 11 | 11.9 | c769ba2a-0911-4032-9741-af9869079650 | Pass | Russia | 5 | Russia |  |
| 12 | 14.6 | 3975cdfe-c2df-4459-9c3e-8c34bb710169 | Ball Receipt* | Russia | 5 | Russia |  |
| 13 | 14.6 | c29d8e43-3983-408f-873a-45995cf81aa5 | Carry | Russia | 5 | Russia |  |
| 14 | 16.8 | dab5d070-13fd-4cdd-8b2f-1975aaf3c660 | Pass | Russia | 5 | Russia |  |
| 15 | 17.7 | f438b200-610d-470d-931f-a5723d87c002 | Ball Receipt* | Russia | 5 | Russia |  |
| 16 | 17.7 | e45a2e7c-2864-478a-89fb-163354f2ed0b | Carry | Russia | 5 | Russia |  |
| 17 | 18.9 | d75ae0db-33ab-4cd3-b9da-c8993ae71ad7 | Pass | Russia | 5 | Russia |  |

## World Cup 2022_3857299_791471b4-f2c9-4c4a-a2ed-09272dae8fc5
Attacking team: South Korea, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.4 | 08a16fb6-2730-4bdc-b883-8d1be4991ca6 | Clearance | Ghana | 144 | South Korea |  |
| 2 | 3.6 | 17858cae-3fe2-4bad-8ed6-1387a0357450 | Pass | South Korea | 144 | South Korea | Recovery |
| 3 | 5.4 | e9b86275-5ab4-4872-99a5-63765e9c5c12 | Ball Receipt* | South Korea | 144 | South Korea |  |
| 4 | 5.4 | 4c9b16f6-00e3-4ee3-aefd-77304e477288 | Carry | South Korea | 144 | South Korea |  |
| 5 | 5.7 | b8614a3f-d848-422c-abc2-3d597973c5d0 | Pressure | Ghana | 144 | South Korea |  |
| 6 | 7.8 | 0d4e8ac4-8565-4672-b417-1b53c7af5095 | Pass | South Korea | 144 | South Korea |  |
| 7 | 10.0 | 6ed61bed-c8ad-4e67-99cd-53496668b658 | Clearance | Ghana | 144 | South Korea |  |
| 8 | 11.8 | 6bfbf99c-e531-467f-8b0c-e9998f854a42 | Pass | South Korea | 144 | South Korea | Recovery |
| 9 | 13.5 | aae4e85e-8690-4b47-bdd6-a81b54a0daab | Ball Receipt* | South Korea | 144 | South Korea |  |
| 10 | 13.5 | 23d5ec11-6531-4b3b-9829-c595569aef85 | Carry | South Korea | 144 | South Korea |  |
| 11 | 14.8 | eeaac1d0-d003-4f31-9679-65b61258d9c5 | Pass | South Korea | 144 | South Korea |  |
| 12 | 16.7 | 042cd50b-2fda-4d87-abcb-10029c2d1570 | Ball Receipt* | South Korea | 144 | South Korea |  |
| 13 | 18.1 | 9fe8b332-1562-4800-a9bb-073819af691c | Pass | South Korea | 144 | South Korea |  |
| 14 | 19.4 | e1e06a34-2e03-40a6-999a-0d3af432aff8 | Ball Receipt* | South Korea | 144 | South Korea |  |
| 15 | 19.8 | 02be4c3c-77af-48d0-8c22-2fc1110ece83 | Pass | South Korea | 144 | South Korea |  |

