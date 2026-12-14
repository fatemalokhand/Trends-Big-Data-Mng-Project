# International Team-Tournament Corner Analysis

## Method

- Competitions are analyzed separately.
- Only eligible corner passes are included.
- Teams must have at least 20 eligible corners.
- Direct corner shots are excluded.
- Delivery type and target zone are analyzed separately.
- Pearson chi-square statistics compare qualifying teams.
- Monte Carlo p-values use fixed row and column totals.
- Each test uses 100,000 simulations.
- Asymptotic p-values are retained for comparison.
- Holm correction is applied across the four statistical tests.
- Cramer's V measures the strength of association.

## Eligible corner counts by team

   competition  attacking_team  corners  meets_threshold
     Euro 2020           Spain       47             True
     Euro 2020         Denmark       39             True
     Euro 2020     Switzerland       36             True
     Euro 2020           Italy       31             True
     Euro 2020         England       29             True
     Euro 2020  Czech Republic       28             True
     Euro 2020         Austria       21             True
     Euro 2020         Belgium       20             True
     Euro 2020     Netherlands       20             True
     Euro 2020          Sweden       20             True
     Euro 2020          Turkey       20             True
     Euro 2020        Scotland       18            False
     Euro 2020         Germany       17            False
     Euro 2020          Poland       16            False
     Euro 2020          France       15            False
     Euro 2020        Portugal       15            False
     Euro 2020         Ukraine       15            False
     Euro 2020           Wales       13            False
     Euro 2020         Croatia       11            False
     Euro 2020 North Macedonia       10            False
     Euro 2020          Russia        9            False
     Euro 2020        Slovakia        8            False
     Euro 2020         Hungary        2            False
     Euro 2020         Finland        1            False
World Cup 2022       Argentina       38             True
World Cup 2022          France       38             True
World Cup 2022          Brazil       36             True
World Cup 2022         Croatia       30             True
World Cup 2022        Portugal       28             True
World Cup 2022         England       25             True
World Cup 2022         Germany       25             True
World Cup 2022     South Korea       24             True
World Cup 2022   United States       22             True
World Cup 2022         Denmark       21             True
World Cup 2022         Senegal       21             True
World Cup 2022           Spain       21             True
World Cup 2022         Tunisia       21             True
World Cup 2022     Switzerland       20             True
World Cup 2022           Japan       19            False
World Cup 2022     Netherlands       19            False
World Cup 2022         Belgium       17            False
World Cup 2022          Mexico       16            False
World Cup 2022           Ghana       13            False
World Cup 2022        Cameroon       12            False
World Cup 2022          Canada       12            False
World Cup 2022         Morocco       12            False
World Cup 2022         Ecuador       11            False
World Cup 2022          Poland       11            False
World Cup 2022           Qatar        9            False
World Cup 2022          Serbia        9            False
World Cup 2022       Australia        8            False
World Cup 2022            Iran        8            False
World Cup 2022    Saudi Arabia        8            False
World Cup 2022         Uruguay        8            False
World Cup 2022           Wales        6            False
World Cup 2022      Costa Rica        1            False

## Qualifying teams

   competition attacking_team  corners  meets_threshold
     Euro 2020          Spain       47             True
     Euro 2020        Denmark       39             True
     Euro 2020    Switzerland       36             True
     Euro 2020          Italy       31             True
     Euro 2020        England       29             True
     Euro 2020 Czech Republic       28             True
     Euro 2020        Austria       21             True
     Euro 2020        Belgium       20             True
     Euro 2020    Netherlands       20             True
     Euro 2020         Sweden       20             True
     Euro 2020         Turkey       20             True
World Cup 2022      Argentina       38             True
World Cup 2022         France       38             True
World Cup 2022         Brazil       36             True
World Cup 2022        Croatia       30             True
World Cup 2022       Portugal       28             True
World Cup 2022        England       25             True
World Cup 2022        Germany       25             True
World Cup 2022    South Korea       24             True
World Cup 2022  United States       22             True
World Cup 2022        Denmark       21             True
World Cup 2022        Senegal       21             True
World Cup 2022          Spain       21             True
World Cup 2022        Tunisia       21             True
World Cup 2022    Switzerland       20             True

## Chi-square tests and Cramer's V

### World Cup 2022 - delivery_type

- Qualifying teams: 14
- Categories: 4
- Observations: 370
- Chi-square statistic: 122.5970
- Degrees of freedom: 39
- Asymptotic p-value: 1.42979e-10
- Monte Carlo p-value: 9.9999e-06
- Holm-adjusted Monte Carlo p-value: 3.99996e-05
- Monte Carlo standard error: 9.9999e-06
- Monte Carlo simulations: 100,000
- Cramer's V: 0.3323
- Minimum expected count: 0.8649
- Expected cells below 5: 20 (35.71%)
- Expected cells below 1: 6
- Significant after Holm correction: True

### World Cup 2022 - target_zone

- Qualifying teams: 14
- Categories: 8
- Observations: 370
- Chi-square statistic: 204.5917
- Degrees of freedom: 91
- Asymptotic p-value: 1.01084e-10
- Monte Carlo p-value: 9.9999e-06
- Holm-adjusted Monte Carlo p-value: 3.99996e-05
- Monte Carlo standard error: 9.9999e-06
- Monte Carlo simulations: 100,000
- Cramer's V: 0.2811
- Minimum expected count: 0.1622
- Expected cells below 5: 85 (75.89%)
- Expected cells below 1: 39
- Significant after Holm correction: True

### Euro 2020 - delivery_type

- Qualifying teams: 11
- Categories: 4
- Observations: 311
- Chi-square statistic: 54.4694
- Degrees of freedom: 30
- Asymptotic p-value: 0.004074
- Monte Carlo p-value: 0.00458995
- Holm-adjusted Monte Carlo p-value: 0.00917991
- Monte Carlo standard error: 0.00021375
- Monte Carlo simulations: 100,000
- Cramer's V: 0.2416
- Minimum expected count: 0.4502
- Expected cells below 5: 19 (43.18%)
- Expected cells below 1: 10
- Significant after Holm correction: True

### Euro 2020 - target_zone

- Qualifying teams: 11
- Categories: 8
- Observations: 311
- Chi-square statistic: 75.3223
- Degrees of freedom: 70
- Asymptotic p-value: 0.310323
- Monte Carlo p-value: 0.307187
- Holm-adjusted Monte Carlo p-value: 0.307187
- Monte Carlo standard error: 0.00145885
- Monte Carlo simulations: 100,000
- Cramer's V: 0.1860
- Minimum expected count: 0.3215
- Expected cells below 5: 73 (82.95%)
- Expected cells below 1: 26
- Significant after Holm correction: False

## Interpretation notes

- The Holm-adjusted Monte Carlo p-value is the primary significance result.
- The asymptotic p-value is provided for comparison.
- The Monte Carlo test preserves the observed row and column totals.
- Holm correction is applied across the four statistical tests.
- Cramer's V describes the strength of the association.
- Sparse expected counts are documented as a limitation.
- A small adjusted p-value provides evidence that category distributions differ between qualifying teams within that competition.
- Corners from the same match may be related; the test does not account for match-level dependence.
- These comparisons do not establish causation.

## Output files

- team_tournament_corner_counts.csv
- delivery_type_counts.csv
- delivery_type_percentages.csv
- target_zone_counts.csv
- target_zone_percentages.csv
- chi_square_tests.csv