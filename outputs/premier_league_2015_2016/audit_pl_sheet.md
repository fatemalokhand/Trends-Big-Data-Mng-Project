# Blind audit sheet: Premier League 2015/16

No extractor labels are shown. For each corner record `last_event_id` (last event inside the sequence, or `none`), `shot_15s` (yes/no), `goal` (yes/no, an own goal for the attacking team counts) and `first_contact` (attack/defence/none).

Sequence rule. Read events in order. The sequence stops at the FIRST of: an event more than 15.0 s after the kick (excluded); a Half End or a new period (excluded); or any of the following, where the event itself is INCLUDED: a restart pass (throw-in, goal kick, free kick, corner), a Foul Committed, an Offside (or a Pass with an offside outcome), an Injury Stoppage or Referee Ball-Drop, a change of possession number or possession team. Foul Won is not included. Shots do not stop the sequence.

First contact. Take the first on-ball action after the kick, by either team. Skip Pressure, Foul Won and similar off-ball records, and skip a Ball Receipt* whose Detail says Incomplete. `attack` if that event's Team is the attacking team, `defence` otherwise, `none` if a foul or offside comes first.

## Premier League 2015/2016_3754054_cccc6e37-b3e7-4d3a-a7ff-65207fc28530
Attacking team: Manchester City, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.2 | 31a32a4a-41c5-4c3e-b085-3b3ab6b9027e | Clearance | Sunderland | 91 | Manchester City |  |
| 2 | 3.5 | dded06f6-89d1-4566-9423-545a01433fe6 | Pressure | Sunderland | 91 | Manchester City |  |
| 3 | 3.9 | 42d9f506-10f3-443f-bfe6-62e1d1f3f34d | Ball Recovery | Manchester City | 91 | Manchester City |  |
| 4 | 3.9 | b84d821d-2b27-4041-aaf9-3e8fb438826a | Carry | Manchester City | 91 | Manchester City |  |
| 5 | 5.2 | a65f0e15-4991-48dc-9651-4190c3cc6dac | Pass | Manchester City | 91 | Manchester City |  |
| 6 | 10.1 | f8862100-d3e3-44a7-82b9-be75f92dbfe5 | Ball Receipt* | Manchester City | 91 | Manchester City |  |
| 7 | 10.1 | 2b699882-70f3-438e-a2a5-2a5a25df545c | Carry | Manchester City | 91 | Manchester City |  |
| 8 | 14.1 | c1ae4c90-b856-442f-b487-07d2592532be | Pass | Manchester City | 91 | Manchester City |  |
| 9 | 16.3 | e00f3485-b18c-492f-9d79-2c3c59ce95bd | Ball Receipt* | Manchester City | 91 | Manchester City |  |
| 10 | 16.3 | 5d6f4c21-e00f-47d8-8dde-83cc4986c3cb | Carry | Manchester City | 91 | Manchester City |  |
| 11 | 19.7 | d7dee5ed-b4ee-4d9e-a55f-8698a06a851e | Pass | Manchester City | 91 | Manchester City |  |

## Premier League 2015/2016_3754327_73a0c6ce-fe90-4343-a828-0d9002d2cea8
Attacking team: Aston Villa, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.1 | 67c65813-057a-46cd-bec5-581dee221630 | Ball Receipt* | Aston Villa | 123 | Aston Villa |  |
| 2 | 2.1 | 6bf9900d-b092-443d-a261-bd28635977dc | Carry | Aston Villa | 123 | Aston Villa |  |
| 3 | 3.4 | f1f2e85e-1c5e-4efa-966c-daccfc9add98 | Pass | Aston Villa | 123 | Aston Villa |  |
| 4 | 5.5 | d4c89fc4-cffb-429e-8ccf-e5586cbad1bd | Ball Receipt* | Aston Villa | 123 | Aston Villa |  |
| 5 | 5.5 | 4794e27d-6522-458f-afd1-41e031475a79 | Carry | Aston Villa | 123 | Aston Villa |  |
| 6 | 6.5 | b5dbd7e0-dfae-45bc-a958-d36988ee6428 | Pass | Aston Villa | 123 | Aston Villa |  |
| 7 | 8.4 | b7f93d06-16f4-4b60-a964-ca96dda3c48f | Ball Receipt* | Aston Villa | 123 | Aston Villa | Incomplete |
| 8 | 8.4 | 9358ffaa-27be-41ca-b66c-832ab8f1f804 | Clearance | Everton | 123 | Aston Villa |  |
| 9 | 10.6 | 931b73b7-8ef8-4193-8668-add238b74f68 | Ball Recovery | Everton | 123 | Aston Villa |  |
| 10 | 11.3 | 3ad36c5e-1d51-408d-b0c3-b9257df5aa2d | Shield | Aston Villa | 123 | Aston Villa |  |

## Premier League 2015/2016_3754034_2fce5128-8fc6-404c-955a-9efa30cd6c05
Attacking team: Everton, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.1 | 3f853e3a-9bd0-4cb5-a50e-0b6c7076d299 | Ball Receipt* | Everton | 152 | Everton |  |
| 2 | 2.1 | a003ab04-5337-402c-a6b5-cff63f4ff958 | Duel | Southampton | 152 | Everton | Aerial Lost |
| 3 | 2.1 | ac32c1eb-218b-4e07-a222-f0496cd88d4b | Shot | Everton | 152 | Everton | Saved Off Target |
| 4 | 4.0 | badb466d-898e-4d1d-a841-74ab79b9dcad | Goal Keeper | Southampton | 152 | Everton |  |

## Premier League 2015/2016_3753982_3bf23ece-c72d-4055-b5c5-f2c4e6d89094
Attacking team: Southampton, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.6 | 087c825e-a5e0-40b9-b2aa-88a9d527c064 | Ball Receipt* | Southampton | 69 | Southampton | Incomplete |
| 2 | 1.6 | 60164ac4-81ff-4b18-902f-836a7141aa03 | Foul Committed | Southampton | 69 | Southampton |  |
| 3 | 1.6 | 046b1c35-a4ba-45d1-b285-2efeeae1984b | Foul Won | Leicester City | 69 | Southampton |  |

## Premier League 2015/2016_3754217_e2387253-dc85-44fe-99c3-b0130b9209d3
Attacking team: Chelsea, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.8 | 71dc9a37-5b79-48c5-9c58-126e8725c230 | Ball Receipt* | Chelsea | 160 | Chelsea |  |
| 2 | 1.8 | f56839e3-3144-4692-8064-1a9a4c74948e | Carry | Chelsea | 160 | Chelsea |  |
| 3 | 1.9 | 3b47223d-a5d6-4661-9e6e-3cca531d29d1 | Pressure | Arsenal | 160 | Chelsea |  |
| 4 | 3.3 | ba0d52f5-2386-411b-a03e-84ff60009a0e | Pass | Chelsea | 160 | Chelsea |  |
| 5 | 3.8 | efdb9c65-1564-45a6-a890-6cc86bd787e7 | Pressure | Arsenal | 160 | Chelsea |  |
| 6 | 6.5 | 824adc0b-6afb-416e-a4d5-00173e95a5e1 | Ball Receipt* | Chelsea | 160 | Chelsea |  |
| 7 | 6.5 | d14cbd9a-45b2-4916-91f4-d979c7995fc4 | Pass | Chelsea | 160 | Chelsea |  |
| 8 | 7.4 | c479cc48-db95-4b70-8a02-47237ca0927a | Ball Receipt* | Chelsea | 160 | Chelsea |  |
| 9 | 7.4 | dbe43a25-e44e-41f6-b619-bbd01e0837d4 | Carry | Chelsea | 160 | Chelsea |  |
| 10 | 7.8 | dea02d58-f20e-4fec-8f01-d628a59c8075 | Pass | Chelsea | 160 | Chelsea |  |
| 11 | 9.0 | ae1dec57-b744-4e31-aed9-9ce1b97852cf | Ball Receipt* | Chelsea | 160 | Chelsea |  |
| 12 | 9.0 | cfe97dc6-2b42-470b-9108-911222b6a07b | Carry | Chelsea | 160 | Chelsea |  |
| 13 | 9.7 | f2c4d278-cbfd-4595-a4b3-066c0a6de796 | Pass | Chelsea | 160 | Chelsea |  |
| 14 | 11.0 | 5bfc4766-142a-49ff-91a7-b7511b2818be | Ball Receipt* | Chelsea | 160 | Chelsea |  |
| 15 | 11.0 | a48f79b8-8db7-431d-9be0-338e774b56b1 | Carry | Chelsea | 160 | Chelsea |  |
| 16 | 11.9 | 1af4deb2-e9a6-4ebc-9204-e2d9700031d1 | Pass | Chelsea | 160 | Chelsea |  |
| 17 | 14.1 | 4e5a0d06-ccfa-446c-8f02-83dc138bff30 | Ball Receipt* | Chelsea | 160 | Chelsea |  |
| 18 | 14.1 | 516469fc-475d-4bde-b32c-e62b3d9708ce | Pass | Chelsea | 160 | Chelsea |  |
| 19 | 15.8 | 471bcd8e-0a3c-4dc5-9242-a3213980b34f | Ball Receipt* | Chelsea | 160 | Chelsea |  |
| 20 | 15.8 | 7a867d8e-1c75-4fe7-82b6-3ed313ec9ae7 | Pass | Chelsea | 160 | Chelsea |  |
| 21 | 17.0 | 83c42316-c4d9-4a51-8b5d-b318a4ee57cd | Ball Receipt* | Chelsea | 160 | Chelsea |  |
| 22 | 17.0 | 3db47e27-3c10-4a59-8904-f4e089cd2d02 | Carry | Chelsea | 160 | Chelsea |  |
| 23 | 18.9 | e689b97d-aaef-47d5-80de-34d5e7bfcd40 | Pass | Chelsea | 160 | Chelsea |  |

## Premier League 2015/2016_3754282_f0d4c372-d0c4-4a79-ab9e-e59d53421dd4
Attacking team: Aston Villa, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.6 | 07775292-4850-478c-a8f6-ed0e65157ad6 | Ball Receipt* | Aston Villa | 93 | Aston Villa |  |
| 2 | 1.7 | cbd44b79-73b3-4964-bb46-796f870e3b7d | Duel | Southampton | 93 | Aston Villa | Aerial Lost |
| 3 | 1.7 | 125009d6-8ad9-43c0-bbb9-c57685e10eb7 | Shot | Aston Villa | 93 | Aston Villa | Off T |
| 4 | 2.0 | 82dee38b-fba3-4bb5-84fb-6d30a417d0fa | Goal Keeper | Southampton | 93 | Aston Villa |  |

## Premier League 2015/2016_3754110_c4672bc1-7aee-46e7-81d6-800b5c691215
Attacking team: West Ham United, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.6 | 28661a97-a82f-418a-831a-cbe07d276758 | Ball Receipt* | West Ham United | 76 | West Ham United | Incomplete |
| 2 | 1.6 | cd8dc881-0c4a-42e1-ab3c-76947d5cb3ca | Clearance | Manchester City | 76 | West Ham United |  |
| 3 | 5.7 | d43d632b-3b4a-44ca-a672-ae5c91bb482b | Ball Recovery | West Ham United | 76 | West Ham United |  |
| 4 | 5.7 | 2849d302-afc2-4612-b895-35d0ba2565ad | Carry | West Ham United | 76 | West Ham United |  |
| 5 | 6.3 | b1e33182-811a-4534-8b19-5b9d4b5e0b3a | Pass | West Ham United | 76 | West Ham United |  |
| 6 | 7.5 | 6efd0302-970c-4b1d-8150-5e296284135c | Ball Receipt* | West Ham United | 76 | West Ham United |  |
| 7 | 7.5 | a743bbc5-2b4f-40c6-aa3c-e599e5bcfac8 | Carry | West Ham United | 76 | West Ham United |  |
| 8 | 9.0 | ed1c897a-8549-4403-888f-ea37944e4bd5 | Pressure | Manchester City | 76 | West Ham United |  |
| 9 | 11.4 | cb986232-ee29-4869-bd62-a52a60f6c2c5 | Pass | West Ham United | 76 | West Ham United |  |
| 10 | 12.6 | f0b8ccb8-4f4f-46e5-80f0-138c5da07ae2 | Ball Receipt* | West Ham United | 76 | West Ham United |  |
| 11 | 12.6 | 7c0a9e4c-6e7e-43db-8ceb-3c05b4097768 | Carry | West Ham United | 76 | West Ham United |  |
| 12 | 12.9 | 20577892-9093-46e4-9a49-27faa2cf9d7a | Pass | West Ham United | 76 | West Ham United |  |
| 13 | 14.0 | b520472d-ed25-4e15-965c-b17165b4075e | Ball Receipt* | West Ham United | 76 | West Ham United |  |
| 14 | 14.0 | 6f6dbfaf-ad2b-4795-87e6-63a8d0213a69 | Carry | West Ham United | 76 | West Ham United |  |
| 15 | 15.2 | 4d3c1764-269c-4ad7-b8a8-07b07d2da536 | Pass | West Ham United | 76 | West Ham United |  |
| 16 | 17.3 | 3ad5bddf-8d61-4cb7-99eb-b4c1c0ec4a22 | Ball Receipt* | West Ham United | 76 | West Ham United | Incomplete |
| 17 | 17.3 | 38231566-0a37-4b8a-8d52-deeb5b4d4ccf | Clearance | Manchester City | 76 | West Ham United |  |

## Premier League 2015/2016_3754277_f62ba558-de38-4197-be6d-bca317563b71
Attacking team: West Ham United, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.3 | b5b12f36-64c6-4ac1-80d3-a41983ef7f89 | Clearance | Everton | 131 | West Ham United |  |
| 2 | 3.2 | dad93f55-d0c5-4160-8769-e524f3f7ebdc | Ball Recovery | West Ham United | 131 | West Ham United |  |
| 3 | 3.2 | 507c0b3e-b989-43b0-8a9f-8ef2bffa3077 | Carry | West Ham United | 131 | West Ham United |  |
| 4 | 7.8 | d0c52d30-4019-45a4-ac12-e4746320ddc9 | Pass | West Ham United | 131 | West Ham United |  |
| 5 | 11.0 | f2bc2f6b-ab42-4ce9-b176-1a61dc9f6586 | Ball Receipt* | West Ham United | 131 | West Ham United |  |
| 6 | 11.0 | bb370eec-2d57-47fb-8572-c3da64c8f1f0 | Carry | West Ham United | 131 | West Ham United |  |
| 7 | 12.7 | ef6bcf00-1591-499d-9627-1adcc8820cd3 | Pass | West Ham United | 131 | West Ham United |  |
| 8 | 14.0 | 4ba7532c-57e5-4df1-a5aa-99fe53da9128 | Ball Receipt* | West Ham United | 131 | West Ham United |  |
| 9 | 14.0 | ff481c31-dcf8-47bc-a27c-cfdd5e2ed52b | Carry | West Ham United | 131 | West Ham United |  |
| 10 | 14.8 | 1f5d9e56-2e1a-4c05-87a7-3cc85ba04613 | Pass | West Ham United | 131 | West Ham United |  |
| 11 | 16.5 | 7563400f-b892-423e-ae04-183fa737f37c | Ball Recovery | Everton | 131 | West Ham United |  |

## Premier League 2015/2016_3754107_84f46965-98b4-40d0-82ca-ef1d7673605e
Attacking team: Manchester United, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.9 | 1145b3ca-2d15-42a5-9ecf-8da7c598c57a | Goal Keeper | Aston Villa | 130 | Aston Villa |  |
| 2 | 1.9 | 3778906b-eb97-4da6-878a-5e21c864fa19 | Carry | Aston Villa | 130 | Aston Villa |  |
| 3 | 17.9 | 40d5a0af-31f1-4d13-bb59-6621e334336a | Pass | Aston Villa | 130 | Aston Villa |  |

## Premier League 2015/2016_3754237_4ed2b274-a3ea-4dac-b5f2-16e22005f4a5
Attacking team: Leicester City, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 4.8 | 89fd81c4-4b31-4528-bd59-bb964de12e66 | Ball Recovery | Sunderland | 24 | Leicester City |  |
| 2 | 4.8 | 1c3fa06e-8241-4570-9da1-8e7d5343db74 | Carry | Sunderland | 24 | Leicester City |  |
| 3 | 5.0 | 50f040f4-9c81-4d47-9fa4-508952017c6a | Pressure | Leicester City | 24 | Leicester City |  |
| 4 | 7.2 | 96d261dd-4adc-43f1-bfce-bdd75b13d8b1 | Pass | Sunderland | 24 | Leicester City |  |
| 5 | 8.7 | 5322029e-c551-4fff-8e0a-b476ba816153 | Ball Receipt* | Sunderland | 24 | Leicester City |  |
| 6 | 8.7 | 731392fb-7700-456a-9c62-364a3e9de4f8 | Carry | Sunderland | 24 | Leicester City |  |
| 7 | 8.9 | 54256961-982b-4323-bc23-97972cc938fc | Pressure | Leicester City | 24 | Leicester City |  |
| 8 | 11.0 | ee43b05a-81eb-4380-98f2-4ad8d146326b | Pressure | Leicester City | 24 | Leicester City |  |
| 9 | 11.7 | 20047825-21d0-4858-94cb-a86705cd0e00 | Dispossessed | Sunderland | 24 | Leicester City |  |
| 10 | 11.7 | 3dfbc5b5-6ccd-4fa0-a088-e589c1a003f9 | Duel | Leicester City | 24 | Leicester City | Tackle |

## Premier League 2015/2016_3754106_379103d4-c1d5-498a-a846-91cfe591a603
Attacking team: Aston Villa, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.2 | f46268c1-11b4-4fb2-b5d3-364b70559bb7 | Ball Receipt* | Aston Villa | 89 | Aston Villa |  |
| 2 | 1.2 | 9b5a0c61-cad5-45d0-86bf-4452781d1389 | Duel | Leicester City | 89 | Aston Villa | Aerial Lost |
| 3 | 1.2 | d9eadd53-c7b8-41c9-b2a6-38bf3672d82d | Shot | Aston Villa | 89 | Aston Villa | Blocked |
| 4 | 1.3 | ef79d087-b8a5-4fb1-aa3d-4eedfa3f0090 | Block | Leicester City | 89 | Aston Villa |  |
| 5 | 1.5 | 46de42ad-3280-4616-94a9-f80d440eb0be | Goal Keeper | Leicester City | 89 | Aston Villa |  |
| 6 | 2.0 | e3caf00a-5135-4d5d-ad3c-dc97304727e1 | Pass | Aston Villa | 89 | Aston Villa | Recovery |
| 7 | 2.8 | 67847ef0-1716-4ffe-80f7-a3ea767611dd | Pressure | Leicester City | 89 | Aston Villa |  |
| 8 | 3.1 | e6bf2a67-6073-46f2-b0ab-a09235400e44 | Ball Receipt* | Aston Villa | 89 | Aston Villa |  |
| 9 | 3.2 | f9c34795-c887-4098-9d44-839fddee7e00 | Shot | Aston Villa | 89 | Aston Villa | Blocked |
| 10 | 3.3 | e7ff4724-d8e9-43d9-858f-6902652f0fc4 | Block | Leicester City | 89 | Aston Villa |  |
| 11 | 3.3 | 4b320ae6-9a06-48f2-a969-b0215122aea1 | Goal Keeper | Leicester City | 89 | Aston Villa |  |
| 12 | 3.9 | b6cca480-05ec-4c09-883d-95801cc967db | Ball Recovery | Aston Villa | 89 | Aston Villa |  |
| 13 | 3.9 | 2960e8b7-207c-4ba8-ba2d-1615dc01a9a6 | Carry | Aston Villa | 89 | Aston Villa |  |
| 14 | 4.6 | 4a4f019f-b26c-4a8c-ad34-2ba764a60677 | Pressure | Leicester City | 89 | Aston Villa |  |
| 15 | 4.9 | 639f5c4c-037a-4d47-8c2b-c42edbceeac1 | Pass | Aston Villa | 89 | Aston Villa |  |
| 16 | 6.8 | 842872e5-8c57-4433-a03e-5bc8bcb903c4 | Ball Receipt* | Aston Villa | 89 | Aston Villa |  |
| 17 | 6.8 | dc152366-1a60-4a4a-9585-2ceb6f14ad67 | Shot | Aston Villa | 89 | Aston Villa | Goal |
| 18 | 7.8 | 80d095e5-d9c7-45c7-acff-0d6c49d9dd15 | Goal Keeper | Leicester City | 89 | Aston Villa |  |

## Premier League 2015/2016_3754181_c6615f06-676f-4ca9-b386-2aece92ab420
Attacking team: Crystal Palace, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.1 | f85f186a-b94e-46be-b978-e62225f552ea | Ball Receipt* | Crystal Palace | 161 | Crystal Palace |  |
| 2 | 1.2 | 387bad58-d595-47f7-9490-31ba40462dfa | Duel | Leicester City | 161 | Crystal Palace | Aerial Lost |
| 3 | 1.2 | 5c5381de-b17b-4992-97f3-c0ff350203fa | Pass | Crystal Palace | 161 | Crystal Palace |  |
| 4 | 1.9 | 2095b8c5-d60a-4bd1-9c13-6a44abb715ff | Clearance | Leicester City | 161 | Crystal Palace |  |
| 5 | 3.4 | 37765a9c-0b4c-4fd3-8531-1634f9ba604b | Ball Recovery | Crystal Palace | 161 | Crystal Palace |  |
| 6 | 3.5 | 8f09a027-6216-4877-b3ff-907ca023cf64 | Shot | Crystal Palace | 161 | Crystal Palace | Blocked |
| 7 | 3.9 | 9e7f9fc2-9d68-4982-bd2c-5d2e9479c2c5 | Block | Leicester City | 161 | Crystal Palace |  |
| 8 | 4.2 | 4ef67eb8-31af-445a-933a-65c2a64f07e2 | Goal Keeper | Leicester City | 161 | Crystal Palace |  |

## Premier League 2015/2016_3754192_0819438c-ab3c-45d5-a5a0-86264aa059cc
Attacking team: West Bromwich Albion, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.3 | 780183a5-b3f8-43f7-9417-bd0ef7066082 | Clearance | West Ham United | 29 | West Bromwich Albion |  |
| 2 | 4.0 | f3b3d8c8-3d46-4893-a0bb-9ff14f0db76b | Pass | West Bromwich Albion | 29 | West Bromwich Albion | Recovery |
| 3 | 6.5 | 576cf2b9-4e7d-417e-940e-0eec592dd90f | Duel | West Bromwich Albion | 29 | West Bromwich Albion | Aerial Lost |
| 4 | 6.5 | 822db876-066b-4de5-ba65-d309053b86f0 | Clearance | West Ham United | 29 | West Bromwich Albion |  |
| 5 | 8.0 | 1c3fc078-f0d1-4559-80d6-8ab17f63c8d4 | Pass | West Bromwich Albion | 29 | West Bromwich Albion | Recovery |
| 6 | 10.5 | 4e901a11-2741-4eb2-bdf9-0793c58d14da | Ball Receipt* | West Bromwich Albion | 29 | West Bromwich Albion | Incomplete |
| 7 | 10.5 | 5e22cab4-48d4-4ecb-b486-dab146a35f2e | Pass | West Ham United | 29 | West Bromwich Albion | Recovery |
| 8 | 11.5 | b8432c3a-42d9-4e39-81a6-23fccd4188dd | Pressure | West Ham United | 29 | West Bromwich Albion |  |
| 9 | 12.5 | 86188fa2-4427-43b3-b9f7-37389cccd75d | Shield | West Bromwich Albion | 29 | West Bromwich Albion |  |

## Premier League 2015/2016_3754032_79306e7a-b354-4f7d-83cf-ce049379a967
Attacking team: Stoke City, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.8 | 2bd1ebde-e01a-4fff-906e-7a9738da1991 | Clearance | Norwich City | 93 | Stoke City |  |
| 2 | 4.4 | a3fb2cce-4921-49da-94ce-e8b0c947c1e3 | Pass | Stoke City | 93 | Stoke City | Recovery |
| 3 | 5.8 | f1fa16b6-64a8-4037-b873-0d6fa7135654 | Clearance | Norwich City | 93 | Stoke City |  |
| 4 | 7.9 | d6cd9ec2-13e6-4248-8f4f-86f0f2343a51 | Ball Recovery | Stoke City | 93 | Stoke City |  |
| 5 | 7.9 | 0cb4b833-3b61-4f96-96a3-15c4b622ca7b | Carry | Stoke City | 93 | Stoke City |  |
| 6 | 10.0 | 44d1c2db-f086-45d7-aaf6-49019a0549f1 | Pass | Stoke City | 93 | Stoke City |  |
| 7 | 12.2 | 0314d31d-26c2-4fad-8db3-7d2e7ff835be | Duel | Stoke City | 93 | Stoke City | Aerial Lost |
| 8 | 12.2 | 6c25fd84-da6f-473e-9793-3f161aeb8159 | Clearance | Norwich City | 93 | Stoke City |  |
| 9 | 14.1 | ba36225a-1bba-4dc7-b81e-07b8ebfe8c98 | Duel | Stoke City | 93 | Stoke City | Aerial Lost |
| 10 | 14.1 | 83dfa812-9c46-45e7-b485-45fa0280db92 | Pass | Norwich City | 93 | Stoke City | Recovery |
| 11 | 15.5 | 003d4153-68e3-424f-ac8e-5c0b6e51a93b | Ball Receipt* | Norwich City | 93 | Stoke City |  |
| 12 | 15.5 | f70c0f99-2c0f-4934-932c-9f1eab5235f6 | Pass | Norwich City | 93 | Stoke City |  |

## Premier League 2015/2016_3754232_d2b51ca4-2fd8-4648-895e-40e2c3a3137b
Attacking team: Watford, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.1 | bf318cb5-08d8-4b3e-9d0c-5b9adc4df19d | Ball Receipt* | Watford | 23 | Watford |  |
| 2 | 2.1 | 24df8c86-83a3-46b0-bd8d-4aaf731f7d83 | Carry | Watford | 23 | Watford |  |
| 3 | 2.2 | f52dc353-dbac-4e34-8ba2-314859f943a2 | Miscontrol | Watford | 23 | Watford |  |

## Premier League 2015/2016_3754201_3df1d988-dd28-443b-9e96-511731695d43
Attacking team: Arsenal, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.3 | 6846415d-e158-429d-bc26-f70c07189dfe | Ball Receipt* | Arsenal | 184 | Arsenal |  |
| 2 | 2.3 | dc905e8a-1f24-4603-a727-9de7b9a5a951 | Carry | Arsenal | 184 | Arsenal |  |
| 3 | 3.1 | 20b5aa12-5a12-4841-b9a5-721a40807bc1 | Pressure | Southampton | 184 | Arsenal |  |
| 4 | 3.5 | f64c0497-4a1c-48b8-b7d9-cde574740abc | Shot | Arsenal | 184 | Arsenal | Blocked |
| 5 | 4.1 | cea5068e-c5dd-4725-b0d7-661289185c04 | Block | Southampton | 184 | Arsenal |  |
| 6 | 4.3 | 30bcfa3c-7de2-4c9b-9308-0807e3741a72 | Goal Keeper | Southampton | 184 | Arsenal |  |
| 7 | 5.0 | 33efeddf-6172-44eb-8dfd-bc163d0349a1 | Ball Recovery | Arsenal | 184 | Arsenal |  |
| 8 | 5.0 | df5e11b2-ba8d-4bcb-b1fc-62e1d6f6543b | Shot | Arsenal | 184 | Arsenal | Wayward |
| 9 | 5.7 | 6a69af4d-bdf2-49cd-bd14-b4a90ecf3153 | Goal Keeper | Southampton | 184 | Arsenal |  |
| 10 | 7.4 | c1f965d4-a65c-4985-b5a3-ffae1e439ab4 | Ball Recovery | Arsenal | 184 | Arsenal |  |
| 11 | 7.5 | 0c2fc7ae-e8aa-4b15-ac66-34694f51e99a | Shot | Arsenal | 184 | Arsenal | Off T |
| 12 | 7.9 | 57dd6b33-3d66-4a5f-b355-9e06b27333f1 | Goal Keeper | Southampton | 184 | Arsenal |  |

## Premier League 2015/2016_3754024_afd00637-e2b4-44a7-96c7-8c549a7bca5b
Attacking team: Newcastle United, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.4 | 7031ab90-f5bb-4ce5-b1d0-63acc3f4e4a1 | Clearance | Swansea City | 65 | Newcastle United |  |
| 2 | 5.4 | fae14a0c-6b55-4dfe-8a7d-f99934bd0b85 | Pressure | Newcastle United | 65 | Newcastle United |  |
| 3 | 5.8 | eac04269-ee7d-4c36-b84d-7d5b4a6c7cd1 | Pass | Swansea City | 65 | Newcastle United | Recovery |
| 4 | 6.6 | b3a80186-9459-48f9-8f58-1557b3b01608 | Ball Receipt* | Swansea City | 65 | Newcastle United |  |
| 5 | 6.6 | c522c83d-9c58-42b7-aa84-627579794c49 | Carry | Swansea City | 65 | Newcastle United |  |
| 6 | 6.7 | abe072fc-9f1e-4365-aa80-35165237711f | Pass | Swansea City | 65 | Newcastle United |  |
| 7 | 11.7 | ecadcaf4-9b6b-461a-9ca8-680978065b94 | Ball Recovery | Newcastle United | 65 | Newcastle United |  |
| 8 | 11.7 | b4d25a3f-ce95-4489-9342-b973d61f9ece | Carry | Newcastle United | 65 | Newcastle United |  |
| 9 | 14.1 | 66fc5c2e-ba26-4e47-87cf-bb1b5d3b05a6 | Pass | Newcastle United | 65 | Newcastle United |  |
| 10 | 17.7 | 74e91bb0-113a-4d75-a38a-6fc1debb4b88 | Ball Receipt* | Newcastle United | 65 | Newcastle United |  |
| 11 | 17.7 | e9b24506-56e1-4fe2-9459-0b7a469ff04a | Duel | Swansea City | 65 | Newcastle United | Aerial Lost |
| 12 | 17.7 | ccb40ef4-6b4f-46f7-9a1e-f48cdee9ca7a | Miscontrol | Newcastle United | 65 | Newcastle United |  |

## Premier League 2015/2016_3754166_627b544d-7390-4a6c-af5a-166db6101ab5
Attacking team: Everton, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.3 | 78fc13df-7fab-49db-b857-20afb46b8eaf | Ball Receipt* | Everton | 15 | Everton |  |
| 2 | 1.3 | 1ccd1c28-cbc5-46f3-a391-d88a24a6a241 | Carry | Everton | 15 | Everton |  |
| 3 | 2.5 | 9b33deee-65f5-440d-8d17-89493c24f911 | Pass | Everton | 15 | Everton |  |
| 4 | 3.7 | bf32931a-0a8f-472b-bbb9-37104628ec8e | Ball Receipt* | Everton | 15 | Everton | Incomplete |
| 5 | 3.7 | d1a985c0-7d87-4f3e-8135-19625e1aee17 | Ball Recovery | Leicester City | 15 | Everton |  |
| 6 | 3.7 | f0757e52-7ad2-4080-953d-91d79b3d1852 | Carry | Leicester City | 15 | Everton |  |
| 7 | 4.0 | 4d6f309f-418b-4cf6-b982-e30b68bbf3c2 | Dribbled Past | Everton | 15 | Everton |  |
| 8 | 4.0 | eceb1e1e-dc56-4c9d-9bdf-444f028f697f | Dribble | Leicester City | 15 | Everton |  |
| 9 | 15.8 | a7ff9738-ed78-49de-a4f3-1bc856460853 | Pass | Everton | 16 | Everton | Throw-in |
| 10 | 17.6 | 487ea1b9-57bd-4e00-a625-d2e18f572028 | Ball Receipt* | Everton | 16 | Everton |  |
| 11 | 17.6 | 79ee1b44-c1b3-47cd-b7ea-1e67aa748c0e | Carry | Everton | 16 | Everton |  |
| 12 | 18.6 | edf79433-82e4-4222-b159-e66c988a4ae9 | Pressure | Leicester City | 16 | Everton |  |
| 13 | 19.9 | b985bef3-b4df-4d73-adcb-cfe847b2bf7e | Pass | Everton | 16 | Everton |  |

## Premier League 2015/2016_3754166_8600cbd8-20f7-4112-a8d1-1c0f20ca2c68
Attacking team: Everton, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.3 | 22184dcd-5c44-4c40-85ca-b8264d9a8ad0 | Ball Receipt* | Everton | 123 | Everton |  |
| 2 | 1.3 | 7fcf6311-009f-4447-83fc-564876b6554f | Pass | Everton | 123 | Everton |  |
| 3 | 2.1 | db432859-1fee-4578-baea-e96850c25569 | Ball Receipt* | Everton | 123 | Everton |  |
| 4 | 2.1 | 485b7d01-c70b-4c33-bc9a-47db6a58c329 | Carry | Everton | 123 | Everton |  |
| 5 | 3.8 | 0ce1ea37-51cf-480f-a790-bf1a1af69a2f | Pressure | Leicester City | 123 | Everton |  |
| 6 | 5.7 | 0926a634-07ac-4538-ac36-c20e5d29264e | Pressure | Leicester City | 123 | Everton |  |
| 7 | 5.9 | 401212b5-b884-4824-bbbf-377049f1881f | Dribbled Past | Leicester City | 123 | Everton |  |
| 8 | 5.9 | 07829ea4-d4a9-4102-91ec-fa7aa148281c | Dribble | Everton | 123 | Everton |  |
| 9 | 5.9 | bd30a5d3-bb74-4cf6-a481-be1e2926d7de | Carry | Everton | 123 | Everton |  |
| 10 | 7.2 | e625ffa0-4c48-4e62-b5e8-59eb113b602f | Pass | Everton | 123 | Everton |  |
| 11 | 8.5 | f5ddb3f5-1afc-4c28-a26b-84b324c2099f | Ball Receipt* | Everton | 123 | Everton |  |
| 12 | 8.5 | ce6d5084-bd59-4bc1-abb9-d4e1cd0279b8 | Carry | Everton | 123 | Everton |  |
| 13 | 9.3 | c21a8e2a-bf35-49a0-a5ff-4924bc1c4d3a | Pass | Everton | 123 | Everton |  |
| 14 | 9.8 | 5a39b336-08f8-41c2-b97f-95297d720251 | Clearance | Leicester City | 123 | Everton |  |
| 15 | 12.8 | 3141742a-4fd9-4ea3-9d58-fa09bcb86706 | Duel | Leicester City | 123 | Everton | Aerial Lost |
| 16 | 12.8 | 95b39b92-7078-4005-9da1-e148ca203e81 | Pass | Everton | 123 | Everton | Recovery |
| 17 | 13.7 | 5b8d54ac-3f0c-4bbc-a670-6fa2ebbb3dcc | Pass | Leicester City | 123 | Everton | Recovery |
| 18 | 18.3 | 9d3ade4b-a0e2-4a56-8153-d4a1e1e01a28 | Ball Receipt* | Leicester City | 123 | Everton |  |
| 19 | 18.3 | 48c75136-45cc-42e9-a4f6-2dd1f77832ba | Miscontrol | Leicester City | 123 | Everton |  |
| 20 | 19.2 | 12f4f404-d72a-4dcd-b72e-ec6a045666ed | Pass | Everton | 123 | Everton | Recovery |

## Premier League 2015/2016_3754297_b617a3b3-7b83-44eb-a5b3-706f60eda352
Attacking team: Manchester United, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.6 | 13691d16-1c26-40de-a9c0-c1f414b27d40 | Clearance | West Bromwich Albion | 53 | Manchester United |  |
| 2 | 2.4 | c654e251-8dd8-4b52-a6d7-face9ad2d0cf | Duel | West Bromwich Albion | 53 | Manchester United | Aerial Lost |
| 3 | 2.4 | 68801635-33fb-4a28-9c6b-017e52906962 | Pass | Manchester United | 53 | Manchester United | Recovery |
| 4 | 4.1 | 6f5c4da3-c1fa-467f-8d24-440282598287 | Ball Receipt* | Manchester United | 53 | Manchester United |  |
| 5 | 4.1 | c3e7d02e-c68e-4e65-bc69-bdfb04b4d1d2 | Shot | Manchester United | 53 | Manchester United | Off T |
| 6 | 5.9 | 1635232e-635c-4671-9273-c65cbb1269e0 | Goal Keeper | West Bromwich Albion | 53 | Manchester United |  |

## Premier League 2015/2016_3754145_01f6e341-24e5-495b-a614-27c6b3bfd636
Attacking team: Manchester City, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.2 | 6c234d4b-e0ed-4c36-90af-bdea9b9fee82 | Clearance | West Bromwich Albion | 42 | Manchester City |  |
| 2 | 4.0 | 99c32e9b-a1de-4428-9046-288944e6c033 | Pass | Manchester City | 42 | Manchester City | Recovery |
| 3 | 4.0 | d6e54936-8131-4537-b329-88b47bb6c737 | Duel | West Bromwich Albion | 42 | Manchester City | Aerial Lost |
| 4 | 6.5 | c9880d5a-9f56-4021-9f97-d9b19eb0282f | Pressure | Manchester City | 42 | Manchester City |  |
| 5 | 6.9 | b230023c-f663-48d8-9e22-ef4fc8b04c00 | Ball Recovery | West Bromwich Albion | 43 | West Bromwich Albion |  |
| 6 | 6.9 | 654cef16-a6d7-430c-99d9-dca3fcef55a7 | Carry | West Bromwich Albion | 43 | West Bromwich Albion |  |
| 7 | 19.4 | 5d7f2466-2643-48ea-b607-5c82f80f2392 | Pass | West Bromwich Albion | 43 | West Bromwich Albion |  |

## Premier League 2015/2016_3754089_5afd98b5-e229-4bf5-b983-4c12e3dfb18a
Attacking team: Crystal Palace, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 2.1 | 66b5b704-dded-4ba1-b5f5-de319c6e123b | Ball Receipt* | Crystal Palace | 57 | Crystal Palace | Incomplete |
| 2 | 2.1 | 6b26d2e1-8f90-42c1-8574-a4b7fc6413a3 | Duel | Crystal Palace | 57 | Crystal Palace | Aerial Lost |
| 3 | 2.1 | e531bf5d-1b03-4278-b231-1beacaab1515 | Clearance | AFC Bournemouth | 57 | Crystal Palace |  |
| 4 | 6.6 | 90b94c6d-4101-4662-a348-d1f6b60ed9db | Pass | Crystal Palace | 57 | Crystal Palace | Recovery |
| 5 | 8.2 | d8cc8408-2feb-4dce-9c61-0a53ab41feec | Ball Receipt* | Crystal Palace | 57 | Crystal Palace |  |
| 6 | 8.2 | 422954e4-ec0a-4b13-9ad6-16ee04747d6a | Carry | Crystal Palace | 57 | Crystal Palace |  |
| 7 | 10.1 | 6d69b3f7-f6bb-468b-9318-131e57dab1a7 | Pass | Crystal Palace | 57 | Crystal Palace |  |
| 8 | 10.7 | 20f0376c-5b73-4d79-aeb5-699906261ca7 | Ball Receipt* | Crystal Palace | 57 | Crystal Palace |  |
| 9 | 10.7 | ed0bc635-dcb3-427b-866e-5d217b30d2b7 | Shot | Crystal Palace | 57 | Crystal Palace | Goal |
| 10 | 10.9 | 09c3d371-696a-4363-9af5-b734959b7cc6 | Goal Keeper | AFC Bournemouth | 57 | Crystal Palace |  |

## Premier League 2015/2016_3754230_587ba0f6-afd7-4738-b747-88edae48eb2e
Attacking team: Liverpool, period 2

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.6 | cdfea3fd-a1a1-4812-a5e9-1f50a95e42ca | Clearance | Southampton | 191 | Liverpool |  |
| 2 | 4.9 | 1f020b9a-8d7f-442f-aa12-487e34e9afe0 | Pressure | Liverpool | 191 | Liverpool |  |
| 3 | 5.6 | a9a30306-0b0d-4c64-9a97-46dded59d8cd | Ball Recovery | Southampton | 191 | Liverpool |  |
| 4 | 5.6 | 3fab1ba1-9658-41da-823b-32454ffc4eb3 | Carry | Southampton | 191 | Liverpool |  |
| 5 | 6.1 | 745babdb-5e14-4cd7-ab36-b0a11e751d7b | Pass | Southampton | 191 | Liverpool |  |

## Premier League 2015/2016_3754236_16e616e4-7e1f-4a04-91f3-4116cb247241
Attacking team: Crystal Palace, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.1 | 7443b238-a4f7-44b1-a5c1-94511131f9b7 | Ball Receipt* | Crystal Palace | 36 | Crystal Palace |  |
| 2 | 1.2 | 37935837-fee2-4ca6-ae90-c6b075ee3a09 | Duel | West Bromwich Albion | 36 | Crystal Palace | Aerial Lost |
| 3 | 1.2 | 781a8f5b-7b95-4aa5-86cf-6186d04f11d6 | Shot | Crystal Palace | 36 | Crystal Palace | Off T |
| 4 | 2.2 | e67e510c-50c8-416d-b16e-2fe35350b3eb | Goal Keeper | West Bromwich Albion | 36 | Crystal Palace |  |

## Premier League 2015/2016_3754137_40f8fdef-37d8-45d8-8144-4096212f27b4
Attacking team: Southampton, period 1

| # | +sec | Event ID | Type | Team | Poss | Poss team | Detail |
|---:|---:|---|---|---|---:|---|---|
| 1 | 1.4 | ac6afe57-5066-449c-bd6f-07d51017c30c | Ball Receipt* | Southampton | 88 | Southampton |  |
| 2 | 1.4 | e41c7dde-27a4-41a5-b34c-0e538c4a9b34 | Carry | Southampton | 88 | Southampton |  |
| 3 | 1.5 | d4ad01de-8a98-4ac4-a90b-d97750c25f87 | Pass | Southampton | 88 | Southampton |  |
| 4 | 2.3 | 52b9cb2f-970c-4c8a-a7d5-fb5caf13a22f | Ball Receipt* | Southampton | 88 | Southampton |  |
| 5 | 2.3 | 8ecd412d-2d10-408a-ab37-64b34735cdb6 | Carry | Southampton | 88 | Southampton |  |
| 6 | 3.2 | 10d8fcbc-c75c-47df-a177-d760edc02042 | Shot | Southampton | 88 | Southampton | Off T |
| 7 | 4.0 | db9ba211-295f-4187-aa5c-0ff6c72808c8 | Goal Keeper | Everton | 88 | Southampton |  |
| 8 | 9.1 | a87d9b95-23fc-4ae7-8068-40ab15a2b477 | Half End | Southampton | 88 | Southampton |  |
| 9 | 9.1 | b96dfd6f-ad95-45a6-bfb1-f8bc6057a985 | Half End | Everton | 88 | Southampton |  |

