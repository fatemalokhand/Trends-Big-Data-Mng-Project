# Premier League 2015/2016 Team Corner Analysis

## Dataset

- Eligible corner passes: 4107
- Teams: 20
- Matches represented: 380
- Season: Premier League 2015/2016
- Direct corner shots are excluded.

## Team summary

      attacking_team  corners  shots  goals  matches  shot_rate_percent  goal_rate_percent
           Liverpool      266     81      8       38              30.45               3.01
     Manchester City      257     97     10       38              37.74               3.89
   Tottenham Hotspur      254     83     10       38              32.68               3.94
             Chelsea      239     54      5       38              22.59               2.09
   Manchester United      228     55      5       38              24.12               2.19
             Arsenal      227     73      5       38              32.16               2.20
     West Ham United      224     80      7       38              35.71               3.12
     AFC Bournemouth      221     61      8       38              27.60               3.62
         Southampton      220     72      8       38              32.73               3.64
      Crystal Palace      219     86     11       37              39.27               5.02
             Everton      218     68      9       38              31.19               4.13
      Leicester City      196     80      6       37              40.82               3.06
West Bromwich Albion      188     51      9       38              27.13               4.79
        Norwich City      188     66      7       36              35.11               3.72
         Aston Villa      166     53      6       35              31.93               3.61
             Watford      164     46      5       38              28.05               3.05
        Swansea City      163     54      3       36              33.13               1.84
    Newcastle United      162     48      7       36              29.63               4.32
          Stoke City      154     45      2       37              29.22               1.30
          Sunderland      153     50      6       37              32.68               3.92

## Chi-square tests of team preferences

### delivery_type

- Teams: 20
- Categories: 4
- Observations: 4107
- Chi-square statistic: 693.4390
- Degrees of freedom: 57
- p-value: 3.53331e-110
- Cramer's V: 0.2372
- Minimum expected count: 15.0131
- Expected cells below 5: 0 (0.00%)
- Expected cells below 1: 0

### target_zone

- Teams: 20
- Categories: 8
- Observations: 4107
- Chi-square statistic: 608.1628
- Degrees of freedom: 133
- p-value: 7.15374e-62
- Cramer's V: 0.1454
- Minimum expected count: 2.3097
- Expected cells below 5: 20 (12.50%)
- Expected cells below 1: 0

## Interpretation notes

- The chi-square tests assess whether corner-category distributions differ across teams.
- Cramer's V describes the strength of the association.
- A small p-value indicates evidence that preferences are not distributed identically across teams.
- Expected cell counts must be inspected before relying on the chi-square approximation.
- These are descriptive team comparisons, not causal results.
- Shot rates describe observed outcomes and do not establish that a team's delivery preference caused those outcomes.

## Output files

- team_summary.csv
- delivery_type_counts.csv
- delivery_type_percentages.csv
- target_zone_counts.csv
- target_zone_percentages.csv
- chi_square_tests.csv