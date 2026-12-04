"""This file creates descriptive and spatial visualizations

Input: outputs/model_dataset.csv
Outputs: outputs/figures/delivery_frequencies.png, outputs/figures/shot_rate_by_delivery_type.png,
outputs/figures/shot_rate_by_target_zone.png, outputs/figures/delivery_end_location_heatmap.png

NOTES: model_dataset.csv is used here only for descriptive analysis. End locations are 
post-kick observations and not pre-kick predictions.
"""

import csv
from collections import Counter, defaultdict
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Arc

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
FIGURE_DIR = OUTPUT_DIR / "figures"
DATA_FILE = OUTPUT_DIR / "model_dataset.csv"

# Reads the eligible corner-pass dataset
def read_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Could not find {DATA_FILE}. "
            "Run the Phase 1 extraction and dataset-generation scripts first."
        )

    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        raise ValueError("model_dataset.csv contains no rows.")

    required = {
        "corner_id",
        "delivery_type",
        "shot",
        "target_zone",
        "end_x",
        "end_y_m",
    }

    missing = required - set(rows[0].keys())
    if missing:
        raise ValueError(
            "model_dataset.csv is missing required columns: "
            + ", ".join(sorted(missing))
        )

    return rows

# Returns the Wilson 95% confidence interval for a proportion
def wilson_interval(successes, total, z=1.96):
    if total == 0:
        return 0.0, 0.0
    proportion = successes / total
    denominator = 1 + (z**2 / total)
    centre = (proportion + (z**2 / (2 * total))) / denominator

    margin = (
        z
        * (
            (
                proportion * (1 - proportion)
                + z**2 / (4 * total)
            )
            / total
        ) ** 0.5
    ) / denominator

    return max(0.0, centre - margin), min(1.0, centre + margin)

# this normalizes missing category values
def valid_category(value):
    value = (value or "").strip()
    return value if value else "unknown"

# this plots how frequently each delivery type occurs
def create_delivery_frequency_chart(rows):
    counts = Counter(
        valid_category(row["delivery_type"])
        for row in rows
    )
    categories = sorted(
        counts,
        key=lambda category: counts[category],
        reverse=True,
    )
    values = [counts[category] for category in categories]
    total = sum(values)
    percentages = [
        count / total * 100
        for count in values
    ]

    fig, ax = plt.subplots(figsize=(9, 6))
    bars = ax.bar(categories, values)
    ax.set_title(f"Corner Delivery Frequencies (n = {total})", fontsize=14,)
    ax.set_xlabel("Delivery type")
    ax.set_ylabel("Number of corners")
    ax.grid(axis="y", alpha=0.25)

    for bar, count, percentage in zip(
        bars, values, percentages
    ):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{count}\n({percentage:.1f}%)",
            ha="center",
            va="bottom",
        )

    fig.tight_layout()
    fig.savefig(
        FIGURE_DIR / "delivery_frequencies.png",
        dpi=300,
    )
    plt.close(fig)

# this calculates Wilson intervals and shot rates by category
def calculate_category_rates(rows, column):
    groups = defaultdict(list)
    for row in rows:
        category = valid_category(row[column])
        shot = int(row["shot"])
        groups[category].append(shot)
    results = []
    for category, outcomes in groups.items():
        total = len(outcomes)
        shots = sum(outcomes)
        rate = shots / total
        lower, upper = wilson_interval(shots, total)
        results.append({
            "category": category,
            "n": total,
            "shots": shots,
            "rate": rate,
            "lower": lower,
            "upper": upper,
        })
    results.sort(
        key=lambda item: item["n"],
        reverse=True,
    )
    return results

# this is to plot shot rates with 95% Wilson confidence intervals
def create_shot_rate_chart(rows, column, title, filename):
    results = calculate_category_rates(rows, column)
    categories = [
        item["category"]
        for item in results
    ]
    rates = [
        item["rate"] * 100
        for item in results
    ]
    lower_errors = [
        (item["rate"] - item["lower"]) * 100
        for item in results
    ]
    upper_errors = [
        (item["upper"] - item["rate"]) * 100
        for item in results
    ]
    sample_sizes = [
        item["n"]
        for item in results
    ]
    fig, ax = plt.subplots(figsize=(10, 6))
    positions = list(range(len(categories)))
    ax.bar(
        positions,
        rates,
        yerr=[lower_errors, upper_errors],
        capsize=5,
    )
    ax.set_xticks(positions)
    ax.set_xticklabels(categories, rotation=20, ha="right")
    ax.set_title(title, fontsize=14)
    ax.set_xlabel(column.replace("_", " ").title())
    ax.set_ylabel("Corners producing an attacking shot (%)")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", alpha=0.25)
    for position, rate, n in zip(
        positions, rates, sample_sizes
    ):
        ax.text(
            position,
            min(rate + 5, 96),
            f"{rate:.1f}%\nn={n}",
            ha="center",
            va="bottom",
            fontsize=9,
        )
    fig.tight_layout()
    fig.savefig(
        FIGURE_DIR / filename,
        dpi=300,
    )
    plt.close(fig)

# this draws a simplified 120 x 80 StatsBomb pitch 
def draw_pitch(ax):
    pitch = Rectangle(
        (0, 0), 120, 80,
        linewidth=1.5,
        fill=False,
    )
    ax.add_patch(pitch)
    ax.plot([60, 60], [0, 80], linewidth=1)
    ax.add_patch(Circle((60, 40), 9.15, fill=False))
    ax.add_patch(Rectangle((102, 18), 18, 44, fill=False))
    ax.add_patch(Rectangle((114, 30), 6, 20, fill=False))
    ax.add_patch(Circle((108, 40), 0.5))
    ax.add_patch(
        Arc(
            (108, 40),
            18.3,
            18.3,
            theta1=125,
            theta2=235,
        )
    )

    ax.plot([120, 120], [36, 44], linewidth=3)
    ax.set_xlim(0, 120)
    ax.set_ylim(0, 80)
    ax.set_aspect("equal")
    ax.set_xlabel("Pitch length")
    ax.set_ylabel("Mirrored pitch width")

# this plots observed delivery end locations on a pitch
def create_end_location_heatmap(rows):
    end_x_values = []
    end_y_values = []

    for row in rows:
        try:
            x = float(row["end_x"])
            y = float(row["end_y_m"])
        except (TypeError, ValueError):
            continue
        if 0 <= x <= 120 and 0 <= y <= 80:
            end_x_values.append(x)
            end_y_values.append(y)

    if not end_x_values:
        print("No valid delivery end locations found; heatmap skipped.")
        return

    fig, ax = plt.subplots(figsize=(12, 8))
    heatmap = ax.hist2d(
        end_x_values,
        end_y_values,
        bins=(30, 20),
        range=[[0, 120], [0, 80]],
    )

    draw_pitch(ax)
    ax.set_title(
        "Observed Corner Delivery End Locations\n"
        f"n = {len(end_x_values)}; mirrored coordinates",
        fontsize=14,
    )
    fig.colorbar(
        heatmap[3],
        ax=ax,
        label="Number of deliveries",
    )
    fig.text(
        0.5,
        0.02,
        "Descriptive only: end location may reflect an interception or clearance, "
        "not the taker's intended target.",
        ha="center",
        fontsize=9,
    )
    fig.tight_layout(rect=[0, 0.05, 1, 1])
    fig.savefig(
        FIGURE_DIR / "delivery_end_location_heatmap.png",
        dpi=300,
    )
    plt.close(fig)

def main():
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    rows = read_data()
    corner_ids = [row["corner_id"] for row in rows]
    if len(corner_ids) != len(set(corner_ids)):
        raise ValueError("Duplicate corner_id values found.")
    invalid_shot_values = [
        row["shot"]
        for row in rows
        if row["shot"] not in {"0", "1"}
    ]
    if invalid_shot_values:
        raise ValueError(
            "The shot column contains values other than 0 and 1."
        )

    print(f"Loaded {len(rows)} eligible corner passes.")
    create_delivery_frequency_chart(rows)

    create_shot_rate_chart(
        rows,
        column="delivery_type",
        title="Shot Rate by Corner Delivery Type",
        filename="shot_rate_by_delivery_type.png",
    )
    create_shot_rate_chart(
        rows,
        column="target_zone",
        title="Shot Rate by Observed Delivery End Zone",
        filename="shot_rate_by_target_zone.png",
    )

    create_end_location_heatmap(rows)
    print("\nVisualizations created successfully:")
    for path in sorted(FIGURE_DIR.glob("*.png")):
        print(f"- {path.relative_to(BASE_DIR)}")

if __name__ == "__main__":
    main()
