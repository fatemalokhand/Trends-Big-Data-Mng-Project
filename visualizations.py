
"""Creates descriptive visualizations for the P6-a corner analysis.

Input:
    outputs/model_dataset.csv
    outputs/premier_league_2015_2016/team_analysis/team_summary.csv

Outputs:
    outputs/figures/delivery_frequencies.png
    outputs/figures/shot_rate_by_delivery_type.png
    outputs/figures/shot_rate_by_competition.png
    outputs/figures/shot_rate_by_target_zone.png
    outputs/figures/delivery_end_location_heatmap.png
    outputs/figures/premier_league_team_shot_rates.png

Notes:
    International data are pooled only for explicitly overall descriptive
    charts. Competition-specific comparisons are shown separately.

    Target zones and delivery end locations are post-kick observations.
    They are descriptive and are not used as pre-kick predictors.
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

PREMIER_LEAGUE_TEAM_FILE = (
    OUTPUT_DIR
    / "premier_league_2015_2016"
    / "team_analysis"
    / "team_summary.csv"
)


def read_csv(path):
    """Read a CSV file and return its rows."""
    if not path.exists():
        raise FileNotFoundError(f"Could not find: {path}")

    with path.open("r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        raise ValueError(f"The file contains no rows: {path}")

    return rows


def read_data():
    """Read and validate the international corner dataset."""
    rows = read_csv(DATA_FILE)

    required = {
        "corner_id",
        "competition",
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

    return rows


def valid_category(value):
    """Replace missing category values with 'unknown'."""
    value = (value or "").strip()
    return value if value else "unknown"


def wilson_interval(successes, total, z=1.96):
    """Calculate a Wilson 95% confidence interval for a proportion."""
    if total == 0:
        return 0.0, 0.0

    proportion = successes / total
    denominator = 1 + (z**2 / total)

    centre = (
        proportion + (z**2 / (2 * total))
    ) / denominator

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

    return (
        max(0.0, centre - margin),
        min(1.0, centre + margin),
    )


def calculate_category_rates(rows, column):
    """Calculate shot rates and Wilson intervals for each category."""
    groups = defaultdict(list)

    for row in rows:
        category = valid_category(row[column])
        groups[category].append(int(row["shot"]))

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

    results.sort(key=lambda item: item["n"], reverse=True)

    return results


def create_delivery_frequency_chart(rows):
    """Plot the overall frequency of each international delivery type."""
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

    ax.set_title(
        f"Corner Delivery Frequencies: Euro 2020 and World Cup 2022 "
        f"(n = {total})"
    )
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


def create_shot_rate_chart(rows, column, title, filename):
    """Plot shot rates with 95% Wilson confidence intervals."""
    results = calculate_category_rates(rows, column)

    categories = [
        item["category"] for item in results
    ]

    rates = [
        item["rate"] * 100 for item in results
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
        item["n"] for item in results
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

    ax.set_title(title)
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


def create_competition_comparison_chart(rows):
    """Compare delivery-type shot rates separately by competition."""
    competitions = sorted({
        valid_category(row["competition"])
        for row in rows
    })

    delivery_types = [
        "inswinging",
        "outswinging",
        "short",
        "straight",
    ]

    results = {}

    for competition in competitions:
        competition_rows = [
            row for row in rows
            if valid_category(row["competition"]) == competition
        ]

        results[competition] = {
            item["category"]: item
            for item in calculate_category_rates(
                competition_rows,
                "delivery_type",
            )
        }

    fig, ax = plt.subplots(figsize=(11, 7))

    positions = list(range(len(delivery_types)))
    width = 0.8 / max(len(competitions), 1)

    for index, competition in enumerate(competitions):
        rates = []
        lower_errors = []
        upper_errors = []
        labels = []

        for delivery_type in delivery_types:
            item = results[competition].get(delivery_type)

            if item is None:
                rates.append(0)
                lower_errors.append(0)
                upper_errors.append(0)
                labels.append("")
            else:
                rates.append(item["rate"] * 100)
                lower_errors.append(
                    (item["rate"] - item["lower"]) * 100
                )
                upper_errors.append(
                    (item["upper"] - item["rate"]) * 100
                )
                labels.append(
                    f"{item['rate'] * 100:.1f}%\n(n={item['n']})"
                )

        offset = (
            index - (len(competitions) - 1) / 2
        ) * width

        bars = ax.bar(
            [position + offset for position in positions],
            rates,
            width=width,
            yerr=[lower_errors, upper_errors],
            capsize=3,
            label=competition,
        )

        for bar, label, rate in zip(bars, labels, rates):
            if label:
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    min(rate + 4, 96),
                    label,
                    ha="center",
                    va="bottom",
                    fontsize=8,
                )

    ax.set_xticks(positions)
    ax.set_xticklabels(delivery_types)

    ax.set_title(
        "Shot Rate by Delivery Type and Competition"
    )
    ax.set_xlabel("Delivery type")
    ax.set_ylabel("Corners producing an attacking shot (%)")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", alpha=0.25)
    ax.legend(title="Competition")

    fig.tight_layout()
    fig.savefig(
        FIGURE_DIR / "shot_rate_by_competition.png",
        dpi=300,
    )
    plt.close(fig)


def draw_pitch(ax):
    """Draw a simplified 120 x 80 StatsBomb pitch."""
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


def create_end_location_heatmap(rows):
    """Plot observed delivery end locations, not intended target locations."""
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
        f"n = {len(end_x_values)}; mirrored coordinates"
    )

    fig.colorbar(
        heatmap[3],
        ax=ax,
        label="Number of deliveries",
    )

    fig.text(
        0.5,
        0.02,
        "Descriptive only: an observed end location may reflect an "
        "interception or clearance, not the taker's intended target.",
        ha="center",
        fontsize=9,
    )

    fig.tight_layout(rect=[0, 0.05, 1, 1])

    fig.savefig(
        FIGURE_DIR / "delivery_end_location_heatmap.png",
        dpi=300,
    )

    plt.close(fig)


def create_premier_league_team_chart():
    """Plot full-season Premier League team shot rates."""
    if not PREMIER_LEAGUE_TEAM_FILE.exists():
        print(
            "\nPremier League team summary not found. "
            "Skipping the Premier League team chart."
        )
        return

    rows = read_csv(PREMIER_LEAGUE_TEAM_FILE)

    required = {
        "attacking_team",
        "corners",
        "shots",
        "shot_rate_percent",
    }

    missing = required - set(rows[0].keys())

    if missing:
        raise ValueError(
            "Premier League team_summary.csv is missing columns: "
            + ", ".join(sorted(missing))
        )

    for row in rows:
        row["corners"] = int(row["corners"])
        row["shots"] = int(row["shots"])
        row["shot_rate_percent"] = float(
            row["shot_rate_percent"]
        )

    rows.sort(
        key=lambda row: row["shot_rate_percent"],
        reverse=True,
    )

    teams = [
        row["attacking_team"] for row in rows
    ]

    rates = [
        row["shot_rate_percent"] for row in rows
    ]

    sample_sizes = [
        row["corners"] for row in rows
    ]

    fig, ax = plt.subplots(figsize=(12, 9))

    positions = list(range(len(teams)))

    bars = ax.barh(positions, rates)

    ax.set_yticks(positions)
    ax.set_yticklabels(teams)
    ax.invert_yaxis()

    ax.set_title(
        "Premier League 2015/2016: Corner Shot Rate by Team"
    )
    ax.set_xlabel("Corners producing an attacking shot (%)")
    ax.set_ylabel("Attacking team")
    ax.set_xlim(0, max(rates) + 10)
    ax.grid(axis="x", alpha=0.25)

    for bar, rate, n in zip(
        bars, rates, sample_sizes
    ):
        ax.text(
            bar.get_width() + 0.5,
            bar.get_y() + bar.get_height() / 2,
            f"{rate:.1f}% (n={n})",
            va="center",
            fontsize=8,
        )

    fig.text(
        0.5,
        0.015,
        "Descriptive comparison of team shot rates; "
        "differences do not establish team effectiveness or causation.",
        ha="center",
        fontsize=9,
    )

    fig.tight_layout(rect=[0, 0.04, 1, 1])

    fig.savefig(
        FIGURE_DIR / "premier_league_team_shot_rates.png",
        dpi=300,
    )

    plt.close(fig)


def main():
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)

    rows = read_data()

    print(f"Loaded {len(rows)} eligible international corner passes.")

    competition_counts = Counter(
        valid_category(row["competition"])
        for row in rows
    )

    print("\nCorners by competition:")

    for competition, count in sorted(competition_counts.items()):
        print(f"- {competition}: {count}")

    create_delivery_frequency_chart(rows)

    create_shot_rate_chart(
        rows,
        column="delivery_type",
        title="Overall Shot Rate by Corner Delivery Type",
        filename="shot_rate_by_delivery_type.png",
    )

    create_competition_comparison_chart(rows)

    create_shot_rate_chart(
        rows,
        column="target_zone",
        title="Shot Rate by Observed Delivery End Zone (Descriptive)",
        filename="shot_rate_by_target_zone.png",
    )

    create_end_location_heatmap(rows)

    create_premier_league_team_chart()

    print("\nVisualizations created successfully:")

    for path in sorted(FIGURE_DIR.glob("*.png")):
        print(f"- {path.relative_to(BASE_DIR)}")


if __name__ == "__main__":
    main()
