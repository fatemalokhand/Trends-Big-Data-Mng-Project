import json
import requests
from pathlib import Path
from collections import Counter

# StatsBomb Open Data URL
BASE_URL = (
    "https://raw.githubusercontent.com/"
    "statsbomb/open-data/master/data"
)

# Premier League 2015/2016
COMPETITION_ID = 2
SEASON_ID = 27

# Project directories
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data/premier_league_2015_2016"
EVENTS_DIR = DATA_DIR / "events"
MATCHES_DIR = DATA_DIR / "matches"

# Create directories
EVENTS_DIR.mkdir(parents=True, exist_ok=True)
MATCHES_DIR.mkdir(parents=True, exist_ok=True)

session = requests.Session()


def download_json(url):
    response = session.get(url, timeout=60)
    response.raise_for_status()
    return response.json()


def save_json(data, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f)


# 1. Download match information

print("Downloading Premier League 2015/2016 match data...")

matches_url = (
    f"{BASE_URL}/matches/"
    f"{COMPETITION_ID}/{SEASON_ID}.json"
)

matches = download_json(matches_url)

save_json(matches, MATCHES_DIR / "2_27.json")

print(f"Available matches: {len(matches)}")


# 2. Verify team and season coverage

team_counts = Counter()

for match in matches:
    home = match["home_team"]["home_team_name"]
    away = match["away_team"]["away_team_name"]

    team_counts[home] += 1
    team_counts[away] += 1

print(f"\nNumber of teams: {len(team_counts)}")

for team, count in sorted(team_counts.items()):
    print(f"{team}: {count} matches")

match_ids = {match["match_id"] for match in matches}

full_season = (
    len(matches) == 380
    and len(match_ids) == 380
    and len(team_counts) == 20
    and all(count == 38 for count in team_counts.values())
)

if full_season:
    print("\nFull season coverage verified.")
else:
    print("\nWARNING: Dataset does not contain a full season.")


# 3. Download event data for every available match

failed = []
successful = set()

print("\nDownloading match event data...")

for i, match in enumerate(matches, start=1):

    match_id = match["match_id"]
    output_path = EVENTS_DIR / f"{match_id}.json"

    # Skip valid files that are already downloaded
    if output_path.exists():
        try:
            with open(output_path, encoding="utf-8") as f:
                existing = json.load(f)

            if isinstance(existing, list) and existing:
                print(
                    f"[{i}/{len(matches)}] "
                    f"Match {match_id} already downloaded."
                )

                successful.add(match_id)
                continue

        except (ValueError, OSError):
            pass

    print(
        f"[{i}/{len(matches)}] "
        f"Downloading match {match_id}..."
    )

    try:
        events_url = f"{BASE_URL}/events/{match_id}.json"

        events = download_json(events_url)

        if not isinstance(events, list) or not events:
            raise ValueError("Empty or invalid event data")

        save_json(events, output_path)
        successful.add(match_id)

    except (requests.RequestException, ValueError, OSError) as error:
        print(f"Failed to download match {match_id}: {error}")
        failed.append(match_id)


# 4. Print download summary

print("\nDOWNLOAD SUMMARY")
print("=" * 50)

print("Competition: Premier League")
print("Season: 2015/2016")
print(f"Available matches: {len(matches)}")
print(f"Unique match IDs: {len(match_ids)}")
print(f"Successfully downloaded: {len(successful)}")
print(f"Number of teams: {len(team_counts)}")
print(f"Failed downloads: {len(failed)}")
print(f"Full season coverage: {full_season}")
print(f"Data saved to: {DATA_DIR}")

if failed:
    print(f"\nFailed match IDs: {failed}")
    print("Run this script again to retry failed downloads.")

elif full_season and successful == match_ids:
    print("\nFULL SEASON DOWNLOAD COMPLETE!")

else:
    print("\nAvailable data downloaded, but season is incomplete.")
