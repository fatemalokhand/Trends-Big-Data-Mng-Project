import json
from pathlib import Path

import pandas as pd
from shapely.geometry import Polygon, box 


#Configuration
BASE_DIR = Path(__file__).resolve().parent
PHASE3_OUT = BASE_DIR / "outputs" / "phase3"

#Penalty area boundaries
X_MIN = 102
X_MAX = 120
Y_MIN = 18
Y_MAX = 62

#Divide the penalty area into 6 equal zones
X_MID = (X_MIN + X_MAX) / 2

Y_FIRST = Y_MIN + (Y_MAX - Y_MIN) / 3
Y_SECOND = Y_MIN + 2 * (Y_MAX - Y_MIN) / 3

ZONES = {
    "z1": box(X_MID, Y_MIN, X_MAX, Y_FIRST),
    "z2": box(X_MID, Y_FIRST, X_MAX, Y_SECOND),
    "z3": box(X_MID, Y_SECOND, X_MAX, Y_MAX),

    "z4": box(X_MIN, Y_MIN, X_MID, Y_FIRST),
    "z5": box(X_MIN, Y_FIRST, X_MID, Y_SECOND),
    "z6": box(X_MIN, Y_SECOND, X_MID, Y_MAX),  
}

ZONE_NAMES = {
    "z1": "Close near side",
    "z2": "Close central",
    "z3": "Close far side",
    "z4": "Deep near side",
    "z5": "Deep central",
    "z6": "Deep far side", 
}

ZONE_THRESHOLDS = [0.60, 0.70, 0.80, 0.90, 1.00]

FEATURE_COLUMNS = [
    f"{role}_{zone}"
    for role in ["attackers", "defenders"]
    for zone in ZONES 
]

COVERAGE_COLUMNS = [
    f"coverage_{zone}"
    for zone in ZONES 
]

#Load Phase 3 datasets
def load_data():
    players = pd.read_csv(
        PHASE3_OUT / "corner_player_positions.csv"
    )

    frames = pd.read_csv(
        PHASE3_OUT / "corner_visible_areas.csv"
    )

    print(f"Corners loaded: {len(frames)}")
    print(f"Player observation loaded: {len(players)}")

    assert frames["corner_id"].is_unique 

    assert set(players["corner_id"]) == set(
        frames["corner_id"]
    )

    return players, frames


#Assign each player to a spatial zone
def assign_zone(x, y):
    #exclude eplayers outside the penalty area
    if not(
        X_MIN <= x <= X_MAX
        and Y_MIN <= y <= Y_MAX
    ):
        return None

    #determine lateral position
    if y < Y_FIRST:
        column = 1
    elif y < Y_SECOND:
        column = 2
    else:
        column = 3

    #Determine distance from goal
    if x >= X_MID:
        zone_number = column
    else:
        zone_number = column + 3

    return f"z{zone_number}"


def assign_player_zones(players):
    players = players.copy()

    players["zone"] = [
        assign_zone(x, y)
        for x, y in zip(
            players["x"],
            players["y"]
        )
    ]

    assigned = players["zone"].notna()

    #Every inside-box player must have exactly 1 zone
    assert(
        assigned == players["inside_box"].eq(1)
    ).all()

    print(
        f"Players assigned to zones: "
        f"{assigned.sum()}"
    )

    return players 


#Calculate zone-level visibility
def calculate_zone_coverage(visible_area):
    coordinates = json.loads(visible_area)
    polygon = Polygon(coordinates)

    if not polygon.is_valid:
        polygon = polygon.buffer(0)

    coverage = {}

    for zone_name, zone_polygon in ZONES.items():
        intersection = polygon.intersection(
            zone_polygon
        )

        ratio = (
            intersection.area
            / zone_polygon.area
        )

        #protect against floating-point rounding
        ratio = min(1.0, max(0.0, ratio))

        coverage[f"coverage_{zone_name}"] = ratio

    return coverage


#Count attackers and defenders per zone
def count_players(players):
    inside = players[
        players["zone"].notna()
    ].copy()

    counts = (
        inside.groupby(
            ["corner_id", "zone", "is_attacker"]
        )
        .size()
        .to_dict()
    )

    return counts 


#Construct one feature vector per corner

def build_setup_features(players, frames):

    counts = count_players(players)

    rows = []

    for _, frame in frames.iterrows():

        corner_id = frame["corner_id"]

        row = {
            "corner_id": corner_id,
            "competition": frame["competition"],
            "match_id": frame["match_id"],
            "attacking_team": frame["attacking_team"],
            "box_coverage": frame["box_coverage"],
        }

        # Initialize all 12 player count features
        for zone_name in ZONES:

            row[f"attackers_{zone_name}"] = counts.get(
                (corner_id, zone_name, 1),
                0
            )

            row[f"defenders_{zone_name}"] = counts.get(
                (corner_id, zone_name, 0),
                0
            )

        # Verify that all 12 features were created
        missing_features = [
            column
            for column in FEATURE_COLUMNS
            if column not in row
        ]

        if missing_features:
            raise ValueError(
                f"Corner {corner_id} is missing "
                f"features: {missing_features}"
            )

        # Calculate zone visibility
        coverage = calculate_zone_coverage(
            frame["visible_area"]
        )

        row.update(coverage)

        row["min_zone_coverage"] = min(
            coverage.values()
        )

        row["mean_zone_coverage"] = (
            sum(coverage.values()) / len(ZONES)
        )

        # Calculate total observed attackers
        row["total_attackers_box"] = sum(
            row[f"attackers_{zone}"]
            for zone in ZONES
        )

        # Calculate total observed defenders
        row["total_defenders_box"] = sum(
            row[f"defenders_{zone}"]
            for zone in ZONES
        )

        # Compare visibility thresholds
        for threshold in ZONE_THRESHOLDS:

            percentage = int(round(threshold * 100))

            row[f"passes_zone_{percentage}"] = int(
                row["min_zone_coverage"]
                >= threshold - 1e-9
            )

        rows.append(row)

    return pd.DataFrame(rows)


#Validate clustering features
def validate_features(features, players, frames):
    assert len(features) == len(frames)
    assert features["corner_id"].is_unique

    assert not features[
        FEATURE_COLUMNS
    ].isna().any().any()

    assert(
        features[FEATURE_COLUMNS] >= 0
    ).all().all()

    assert(
        features[FEATURE_COLUMNS] % 1 == 0
    ).all().all()

    assert features[COVERAGE_COLUMNS].apply(
        lambda column: column.between(0, 1).all()
    ).all()

    #Since all 6 zones have equal area, their average coverage must be equal box coverage
    coverage_difference = (
        features["mean_zone_coverage"]
        - features["box_coverage"]
    ).abs()

    assert(coverage_difference < 1e-6).all()

    #Compare reconstructed player counts with the previous extraction results
    comparison = features.merge(
        frames[
            [
                "corner_id",
                "attackers_box",
                "defenders_box"
            ]
        ],
        on = "corner_id",
        validate = "one_to_one"
    )

    assert(
        comparison["total_attackers_box"] == comparison["attackers_box"]
    ).all()

    assert(
        comparison["total_defenders_box"] == comparison["defenders_box"]
    ).all()

    #Verify that no inside-box players were lost
    total_counted = (
        features[FEATURE_COLUMNS].sum().sum()
    )

    total_inside = players["inside_box"].sum()

    assert total_counted == total_inside

    print("\nAll feature validation checks passed")


#Produce descriptive summaries
def summarize_zones(features):
    rows = []

    for zone in ZONES:
        rows.append({
            "zone" : zone,
            "description" : ZONE_NAMES[zone],

            "mean_attackers" : features[
                f"attackers_{zone}"
            ].mean(),

            "mean_defenders": features[
                f"defenders_{zone}"
            ].mean(),

            "mean_coverage" : features[
                f"coverage_{zone}"
            ].mean(),

            "fully_visible_corners" : (
                features[f"coverage_{zone}"] >= 1 - 1e-9
            ).sum(),

        })

    return pd.DataFrame(rows)


def summarize_thresholds(features):
    rows = []

    for threshold in ZONE_THRESHOLDS:
        percentage = int(round(threshold * 100))

        eligible = features[
            features[f"passes_zone_{percentage}"] == 1
        ]

        rows.append({
            "minimum_zone_coverage": threshold,
            "eligible_corners": len(eligible),

            "retained_percentage": (
                100 * len(eligible) / len(features)
            ),

            "world_cup_2022": (
                eligible["competition"]
                == "World Cup 2022"
            ).sum(),

            "euro_2020": (
                eligible["competition"]
                == "Euro 2020"
            ).sum(),

        })

    return pd.DataFrame(rows)


#Main
def main():
    print("PHASE 3 : SPATIAL SETUP FEATURES")
    print("=" * 50)

    players, frames = load_data()

    players = assign_player_zones(players)

    features = build_setup_features(
        players,
        frames
    )

    validate_features(
        features,
        players,
        frames
    )

    zone_summary = summarize_zones(features)

    threshold_summary = summarize_thresholds(features)

    #Save generated datasets
    players.to_csv(
        PHASE3_OUT / "corners_players_with_zones.csv",
        index = False
    )

    features.to_csv(
        PHASE3_OUT / "corner_setup_features.csv",
        index = False
    )

    zone_summary.to_csv(
        PHASE3_OUT / "zone_summary.csv",
        index = False
    )

    threshold_summary.to_csv(
        PHASE3_OUT / "zone_visibility_summary.csv",
        index = False
    )

    print("\nFEATURE EXTRACTION SUMMARY")
    print("=" * 50)

    print(f"Total corners: {len(features)}")

    print(
        f"Clustering features: "
        f"{len(FEATURE_COLUMNS)}"
    )

    print(
        f"Players counted: "
        f"{features[FEATURE_COLUMNS].sum().sum()}"
    )

    print(
        f"Players counted: "
        f"{features[FEATURE_COLUMNS].sum().sum()}"
    )

    print("\nAverage player counts by zone:")

    print(
        zone_summary.round(3)
        .to_string(index = False)
    )

    print("\nZone visibility threshold comparison:")

    print(
        threshold_summary.round(3)
        .to_string(index = False)
    )

    print("\nExample feature vectors:")

    print(
        features[FEATURE_COLUMNS]
        .head()
        .to_string(index = False)
    )

    print(f"\nResults saved to: {PHASE3_OUT}")


if __name__ == "__main__":
    main()


