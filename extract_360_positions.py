import json
from pathlib import Path

import pandas as pd
from shapely.geometry import Polygon, box

#Configuration
BASE_DIR = Path(__file__).resolve().parent
OUT = BASE_DIR / "outputs"
PHASE3_OUT = OUT / "phase3"

PHASE3_OUT.mkdir(parents = True, exist_ok = True)

FOLDERS = {
    "World Cup 2022" : (
        BASE_DIR / "data" / "world_cup_2022" / "three-sixty"
    ),

    "Euro 2020" : (
        BASE_DIR / "data" / "euro_2020" / "three-sixty"
    ),
}

COVERAGE_THRESHOLD = 0.80
PENALTY_AREA = box(102, 18, 120, 62)


#Load eligible corners
def load_corners():
    corners = pd.read_csv(OUT / "corners.csv")
    features = pd.read_csv(OUT / "corner_360_features.csv")

    features = features[
        [
            "corner_id",
            "has_360",
            "box_coverage",
            "passes_filter",
            "visible_attackers_box",
            "visible_defenders_box",   
        ]
    ]

    merged = corners.merge(
        features,
        on = "corner_id",
        how = "left",
        validate = "one_to_one"
    )

    ###
    print("\nFILTER DIAGNOSTICS")
    print("=" * 50)

    print("\nCompetition counts:")
    print(merged["competition"].value_counts(dropna=False))

    print("\nCorner types:")
    print(merged["corner_kind"].value_counts(dropna=False))

    print("\n360 availability:")
    print(merged["has_360"].value_counts(dropna=False))

    print("\nVisibility filter:")
    print(merged["passes_filter"].value_counts(dropna=False))

    print("\nCorners with at least 80% coverage:")
    print((merged["box_coverage"] >= 0.80).sum())

    print("\nCorners with at least 90% coverage:")
    print((merged["box_coverage"] >= 0.90).sum())

    print("\n360 coverage by competition:")

    print(
        merged.groupby("competition")[
            ["has_360", "passes_filter"]
        ].sum()
    )

    # Check how many corners remain after each filter

    step1 = merged[
        merged["competition"].isin(FOLDERS)
    ]

    step2 = step1[
        step1["corner_kind"] == "pass"
    ]

    step3 = step2[
        step2["has_360"] == 1
    ]

    step4 = step3[
        step3["passes_filter"] == 1
    ]

    print("\nSequential filtering:")
    print(f"Total corners: {len(merged)}")
    print(f"Matching competitions: {len(step1)}")
    print(f"Corner passes: {len(step2)}")
    print(f"With 360 data: {len(step3)}")
    print(f"Passing visibility filter: {len(step4)}")
    ###

    eligible = merged[
        (merged["competition"].isin(FOLDERS))
        & (merged["corner_kind"] == "pass")
        & (merged["has_360"] == 1)
        & (merged["passes_filter"] == 1)
    ].copy()

    print(f"Total corners: {len(corners)}")
    print(f"Eligible corners: {len(eligible)}")

    if eligible.empty:
        raise ValueError("No eligible corners found")

    return eligible


#Load matching StatsBomb 360 freeze frames
def load_freeze_frames(corners):
    frames = {}

    required = {
        (row.competition, int(row.match_id), row.event_id)
        for row in corners.itertuples()
    }

    for competition, folder in FOLDERS.items():
        if not folder.exists():
            raise FileNotFoundError(folder)

        files = sorted(folder.glob("*.json"))

        print(f"{competition}: {len(files)} 360 files")

        for path in files:

            match_id = int(path.stem)

            with open(path, encoding = "utf-8") as file:
                data = json.load(file)

            for frame in data:
                key = (
                    competition,
                    match_id,
                    frame["event_uuid"]
                )

                #Only retain frames needed for clustering
                if key in required: 
                    frames[key] = frame

    print(f"Matching freeze frames: {len(frames)}")
    return frames


#Normalize coordinates
def normalize_location(x, y, mirrored):
    if mirrored:
        y = 80 - y

    return x, y


def normalize_visible_area(flat_coordinates, mirrored):
    points = list(
        zip(
            flat_coordinates[0::2],
            flat_coordinates[1::2]
        )
    )

    normalized = [
        normalize_location(x, y, mirrored)
        for x, y in points
    ]

    return normalized


#Extract individual player positions
def extract_positions(corners, frames):
    player_rows = []
    frame_rows = []

    for _, corner in corners.iterrows():
        key = (
            corner["competition"],
            int(corner["match_id"]),
            corner["event_id"]
        )

        frame = frames.get(key)

        if frame is None:
            raise ValueError(
                f"Missing freeze frame: {key}"
            )

        mirrored = bool(int(corner["mirrored"]))

        visible_area = normalize_visible_area(
            frame["visible_area"],
            mirrored
        )

        polygon = Polygon(visible_area)

        if not polygon.is_valid:
            polygon = polygon.buffer(0)

        coverage = (
            polygon.intersection(PENALTY_AREA).area
            / PENALTY_AREA.area 
        )

        if coverage < COVERAGE_THRESHOLD: 
            raise ValueError(
                f"Coverage mismatch: {corner['corner_id']}"
            )

        attackers_box = 0
        defenders_box = 0

        for index, player in enumerate(
            frame["freeze_frame"]
        ):
            original_x, original_y = player["location"]

            x, y = normalize_location(
                original_x,
                original_y,
                mirrored
            )

            is_attacker = int(player["teammate"])

            inside_box = int(
                102 <= x <= 120
                and 18 <= y <= 62
            )

            if inside_box:
                if is_attacker:
                    attackers_box += 1
                else:
                    defenders_box += 1

            player_rows.append({
                "corner_id": corner["corner_id"],
                "event_id": corner["event_id"],
                "match_id": corner["match_id"],
                "competition": corner["competition"],
                "attacking_team": corner["attacking_team"],

                "player_index": index,

                "x_original": original_x,
                "y_original": original_y,

                "x": x,
                "y": y,

                "is_attacker": is_attacker,
                "is_keeper": int(
                    player.get("keeper", False)
                ),
                "is_actor": int(
                    player.get("actor", False)
                ),

                "inside_box": inside_box,
                "mirrored": int(mirrored),
                "box_coverage": coverage,          
            })

        #Verify counts against exisitng phase 3 features
        if attackers_box != corner["visible_attackers_box"]:
            raise ValueError(
                f"Attacker count mismatch: {corner['corner_id']}"
            )

        if defenders_box != corner["visible_defenders_box"]:
            raise ValueError(
                f"Defender count mismatch: {corner['corner_id']}"
            )

        frame_rows.append({
            "corner_id": corner["corner_id"],
            "competition": corner["competition"],
            "match_id": corner["match_id"],
            "attacking_team": corner["attacking_team"],

            "mirrored": int(mirrored),
            "box_coverage": coverage,

            "visible_area": json.dumps(visible_area),

            "visible_players": len(frame["freeze_frame"]),
            "attackers_box": attackers_box,
            "defenders_box": defenders_box,           
        })

    return(
        pd.DataFrame(player_rows),
        pd.DataFrame(frame_rows)
    )


#Validate extracted data

def validate_positions(players, frames, corners):

    assert len(frames) == len(corners)
    assert frames["corner_id"].is_unique

    assert not players.duplicated(
        ["corner_id", "player_index"]
    ).any()

    assert players["is_attacker"].isin([0, 1]).all()
    assert set(players["corner_id"]) == set(
        corners["corner_id"]
    )

    # Check for missing or non-finite coordinates
    assert players[["x", "y"]].notna().all().all()

    assert not players[["x", "y"]].isin(
        [float("inf"), float("-inf")]
    ).any().any()

    # Identify players outside the pitch
    out_of_bounds = players[
        ~players["x"].between(0, 120)
        | ~players["y"].between(0, 80)
    ]

    print(f"\nOut-of-bounds players: {len(out_of_bounds)}")

    if not out_of_bounds.empty:

        print(
            out_of_bounds[
                [
                    "corner_id",
                    "competition",
                    "x_original",
                    "y_original",
                    "x",
                    "y",
                    "is_actor",
                    "inside_box"
                ]
            ].to_string(index=False)
        )

        # Players outside the pitch must not be
        # classified as inside the penalty area
        assert (out_of_bounds["inside_box"] == 0).all()

    # Verify players classified as inside the box
    inside = players[players["inside_box"] == 1]

    assert inside["x"].between(102, 120).all()
    assert inside["y"].between(18, 62).all()

    print("\nAll structural validation checks passed.")


#Main
def main():
    print("Phase 3: Player position extraction")
    print("=" * 50)

    corners = load_corners()
    frames = load_freeze_frames(corners)
    
    players, frame_data = extract_positions(
        corners,
        frames
    )

    validate_positions(
        players,
        frame_data,
        corners
    )

    players.to_csv(
        PHASE3_OUT / "corners_player_positions.csv",
        index = False
    )

    frame_data.to_csv(
        PHASE3_OUT / "corner_visible_areas.csv",
        index = False 
    )

    print("\nEXTRACTION SUMMARY")
    print("=" * 50)

    print(f"Corners extracted: {len(frame_data)}")
    print(f"Player observations: {len(players)}")

    print(
        f"Visible attackers: "
        f"{players['is_attacker'].sum()}"
    )

    print(
        f"Visible defenders: "
        f"{(players['is_attacker'] == 0).sum()}"
    )

    print(
        f"Players inside penalty area: "
        f"{players['inside_box'].sum()}"
    )

    print("\nCorners by competition:")
    print(
        frame_data.groupby("competition")
        .size()
        .to_string()
    )

    print("\nAverage players inside penalty area:")

    print(
        frame_data[
            ["attackers_box", "defenders_box"]
        ].mean()
    )

    print("\nOutput files:")
    print(PHASE3_OUT / "corner_player_positions.csv")
    print(PHASE3_OUT / "corner_visible_areas.csv")


if __name__ == "__main__":
    main()



