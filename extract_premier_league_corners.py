
from pathlib import Path

import extract_corners as extractor


# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Premier League 2015/2016 dataset
PREMIER_LEAGUE_DIR = (
    BASE_DIR / "data" / "premier_league_2015_2016"
)

# Save these outputs separately from the international tournaments
OUTPUT_DIR = (
    BASE_DIR / "outputs" / "premier_league_2015_2016"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Reuse the existing extraction functions and definitions
extractor.DATASETS = {
    "Premier League 2015/2016": PREMIER_LEAGUE_DIR
}

extractor.OUT = OUTPUT_DIR


if __name__ == "__main__":
    print("Extracting Premier League 2015/2016 corners...")
    extractor.main()
    print(f"\nPremier League outputs saved to: {OUTPUT_DIR}")
