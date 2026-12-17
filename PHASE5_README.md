Phase 5 – Team Tournament Profiles
Objective
Phase 5 translates the descriptive and spatial clustering analyses from previous phases into retrospective tournament profiles. The objective is to demonstrate how corner-event data and spatial positioning patterns can support football tactical analysis.
Selected Teams
Three team-tournament combinations were selected based on their available corner samples and contrasting tactical tendencies.
Team	Competition	Pass-type corners	Spatial corners	Spatial coverage
Spain	Euro 2020	47	26	55.32%
Argentina	World Cup 2022	38	14	36.84%
France	World Cup 2022	38	14	36.84%
Total		123	54	43.90%


Teams are analyzed separately by competition to avoid pooling tactical behaviours across tournaments. Each profile covers the entire tournament; Argentina and France therefore include the 2022 World Cup final. These are retrospective summaries, not pre-final scouting reports.
Methodology
The scouting analysis combines corner delivery characteristics, sequence outcomes and spatial cluster assignments from the previous phases.

The original K-means labels are retained as descriptive groups approximating a median split of the standardized PC1 positioning continuum (95.71% agreement). They are not evidence of two distinct tactical types.

Two distinct analytical populations are used:
- All pass-type corners for delivery preferences, target-zone distributions and overall outcomes.
- Spatially eligible corners for cluster distributions and combined spatial-delivery routines.
For each team, the analysis calculates:
- Delivery-type frequencies and percentages.
- Target-zone frequencies and percentages.
- Distributions of descriptive spatial groups.
- Combined spatial setup and delivery patterns.
- Shot, goal and second-phase shot rates.
- Mean expected goals per corner.
- Wilson 95% confidence intervals for binary outcomes.
Goal outcomes include regular goals and own goals, consistent with the Phase 3 outcome definition.
Key Findings
Spain – Euro 2020
Spain demonstrated a balanced delivery strategy, with 16 inswinging, 16 outswinging and 15 short corners. The penalty spot area was the most frequent target zone, accounting for 36.17% of deliveries.

The spatial sample was evenly divided between Deep central and Goal-side central setups.

Spain produced shots from 14 of 47 corners (29.79%) and goals from three corners (6.38%).

Scouting considerations include preparing for varied delivery types, short-corner routines and deliveries towards the penalty spot.
Argentina – World Cup 2022
Argentina most frequently used outswinging deliveries (44.74%), followed by short corners (28.95%) and inswinging deliveries (26.32%).

The penalty spot area and outside-box zones were equally frequent delivery destinations, each accounting for 31.58% of corners.

The Goal-side central setup accounted for nine of 14 spatially eligible corners (64.29%).

Argentina produced shots from 12 of 38 corners (31.58%) and a goal from one corner (2.63%).

Scouting considerations include outswinging deliveries, near-post movements and routines involving deliveries outside the penalty area.
France – World Cup 2022
France most frequently used inswinging deliveries (47.37%). The penalty spot area accounted for 52.63% of all deliveries.

The Deep central setup accounted for 10 of 14 spatially eligible corners (71.43%).

France produced shots from 19 of 38 corners (50.00%) and goals from two corners (5.26%). Eight corners produced second-phase shots (21.05%).

Scouting considerations include penalty-spot deliveries, deeper attacking positioning and defensive organization during second-phase situations.
Outcome Comparison
Team	Shot rate	95% Wilson CI	Goal rate	Second-phase shot rate
Spain	29.79%	18.65–43.98%	6.38%	8.51%
Argentina	31.58%	19.08–47.46%	2.63%	5.26%
France	50.00%	34.85–65.15%	5.26%	21.05%


These differences are descriptive and should not be interpreted as evidence of statistically superior corner performance.
Generated Outputs
Statistical Tables
Located in outputs/phase5/:
- team_eligibility.csv
- team_summary.csv
- team_delivery_preferences.csv
- team_target_preferences.csv
- team_spatial_preferences.csv
- team_outcomes.csv
- team_combined_routines.csv
Visualizations
Located in outputs/phase5/visualizations/.

Each team has three visualizations:
- Delivery-type distribution.
- Target-zone distribution.
- Spatial cluster distribution.
Tournament Profiles
Located in outputs/phase5/dossiers/ (legacy directory name retained for compatibility):
- spain_euro_2020.pdf
- argentina_world_cup_2022.pdf
- france_world_cup_2022.pdf
Each profile summarizes the team's corner tendencies, spatial positioning, outcomes, scouting considerations and methodological limitations.
Reproduction
From the project root, execute:
python3 generate_team_dossiers.py
python3 visualize_team_dossiers.py
Required Python packages include pandas, statsmodels, matplotlib and reportlab.

The statistical tables and reports are generated automatically from the upstream datasets, allowing the profiles to be regenerated following extraction or clustering revisions.
Limitations
- The analysis is based on relatively small tournament-specific samples.
- Spatial coverage varies across teams.
- Short corners are underrepresented primarily because freeze frames are missing (27.1% available versus 60.4% for other deliveries).
- Wilson confidence intervals do not account for within-match dependence.
- Individual combined routines have very small sample sizes.
- Observed delivery destinations do not necessarily represent intended targets.
- Tactical observations are descriptive rather than causal.
- Suggested defensive considerations have not been experimentally validated.
The profiles should be used to identify recurring tactical tendencies and support further scouting rather than establish the superiority of particular corner routines.
Conclusion
Phase 5 demonstrates the practical application of the corner-mining pipeline. The continuous spatial analysis found no detectable association with shot production (adjusted OR per SD 1.005, 95% CI 0.812–1.245). The descriptive spatial groups nevertheless summarize team-specific positioning tendencies.

Combining delivery characteristics, target zones, spatial positioning and sequence outcomes provides a more comprehensive scouting profile than analyzing any individual feature in isolation.