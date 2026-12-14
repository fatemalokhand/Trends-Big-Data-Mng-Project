from pathlib import Path
import json

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from matplotlib.patches import Rectangle, Patch
from matplotlib.lines import Line2D

from sklearn.decomposition import PCA


#Configuration
BASE_DIR = Path(__file__).resolve().parent
PHASE3_OUT = BASE_DIR / "outputs" / "phase3"
CLUSTER_OUT = PHASE3_OUT / "clustering"
STABILITY_OUT = CLUSTER_OUT / "stability"
VIS_OUT = PHASE3_OUT / "visualizations"
VIS_OUT.mkdir(parents = True, exist_ok = True)

CLUSTER_NAMES = {
    0: "Deep central concentration",
    1: "Goal-side central concentration"
}

CLUSTER_COLORS = {
    0: "#2563eb",
    1: "#0d9488"
}

ATTACKER_COLOR = "#60a5fa"
DEFENDER_COLOR = "#f87171"
PITCH_COLOR = "#28794b"

SELECTED_ZONES = ["z1", "z2", "z4", "z5"]

FEATURE_COLUMNS = [
    f"{role}_{zone}"
    for role in ["attackers", "defenders"]
    for zone in SELECTED_ZONES
]

#StatsBomb penalty-area coordinates
X_MIN = 102
X_MAX = 120

Y_MIN = 18
Y_MAX = 62

X_MID = (X_MIN + X_MAX) / 2
Y_FIRST = Y_MIN + (Y_MAX - Y_MIN) / 3
Y_SECOND = Y_MIN + 2 * (Y_MAX - Y_MIN) / 3


#Zone boundaries: xmin, xmax, ymin, ymax
ZONES = {
    "z1": (X_MID, X_MAX, Y_MIN, Y_FIRST),
    "z2": (X_MID, X_MAX, Y_FIRST, Y_SECOND),
    "z3": (X_MID, X_MAX, Y_SECOND, Y_MAX),

    "z4": (X_MIN, X_MID, Y_MIN, Y_FIRST),
    "z5": (X_MIN, X_MID, Y_FIRST, Y_SECOND),
    "z6": (X_MIN, X_MID, Y_SECOND, Y_MAX)
}

MIN_TEAM_CORNERS = 10

#Load clustering and spatial data
def load_data():
    assignments = pd.read_csv(
        CLUSTER_OUT /
        "high_visibility_cluster_assignments.csv"
    )

    centroids = pd.read_csv(
        CLUSTER_OUT / 
        "high_visibility_centroids.csv"
    )

    players = pd.read_csv(
        PHASE3_OUT / 
        "corner_player_positions.csv"
    )

    frames = pd.read_csv(
        PHASE3_OUT / 
        "corner_visible_areas.csv"
    )

    assert assignments["corner_id"].is_unique
    assert centroids["cluster"].is_unique
    assert frames["corner_id"].is_unique
    assert set(assignments["cluster"]) == {0, 1}

    assert set(assignments["corner_id"]).issubset(
        set(players["corner_id"])
    )

    assert set(assignments["corner_id"]).issubset(
        set(frames["corner_id"])
    )

    #Join player observation to cluster assignments
    clustered_players = players.merge(
        assignments[["corner_id", "cluster"]],
        on="corner_id",
        how="inner",
        validate="many_to_one"
    )

    clustered_frames = frames.merge(
        assignments[["corner_id", "cluster"]],
        on="corner_id",
        how="inner",
        validate="one_to_one"
    )

    assert len(clustered_frames) == len(assignments)

    #Verify centroid values against assignments
    for cluster in [0, 1]:
        observed_mean = assignments.loc[
            assignments["cluster"] == cluster,
            FEATURE_COLUMNS
        ].mean().to_numpy()

        saved_mean = centroids.loc[
            centroids["cluster"] == cluster,
            FEATURE_COLUMNS
        ].iloc[0].to_numpy(dtype=float)

        assert np.allclose(
            observed_mean,
            saved_mean,
            atol=1e-6
        )

    print(f"Corners loaded: {len(assignments)}")
    print(f"Centroids loaded: {len(centroids)}")

    print(
        f"Player observations loaded: "
        f"{len(clustered_players)}"
    )

    print(
        f"Visibility frames loaded: "
        f"{len(clustered_frames)}"
    )

    print("All visualization data checks passed")

    return (
        assignments,
        centroids,
        clustered_players,
        clustered_frames
    )

#Draw the penalty area
def draw_pitch(ax, shade_excluded=True):
    ax.set_facecolor(PITCH_COLOR)

    #Penalty area
    ax.add_patch(
        Rectangle(
            (18, 102),
            44,
            18,
            fill=False,
            edgecolor="white",
            linewidth=1.5
        )
    )

    #Six-yard box
    ax.add_patch(
        Rectangle(
            (30, 114),
            20,
            6,
            fill=False,
            edgecolor="white",
            linewidth=1.2
        )
    )

    #Goal
    ax.add_patch(
        Rectangle(
            (36, 120),
            8,
            1.5,
            fill=False,
            edgecolor="white",
            linewidth=1.5
        )
    )

    #Goal line
    ax.plot(
        [15, 65],
        [120, 120],
        color="white",
        linewidth=1.5
    )

    #Penalty spot
    ax.scatter(
        40,
        108,
        color="white",
        s=12
    )

    #Spatial zones
    for zone, bounds in ZONES.items():
        xmin, xmax, ymin, ymax = bounds
        excluded = zone not in SELECTED_ZONES

        ax.add_patch(
            Rectangle(
                (ymin, xmin),
                ymax - ymin,
                xmax - xmin,
                facecolor=(
                    "#17251d"
                    if excluded and shade_excluded
                    else "none"
                ),
                edgecolor="white",
                linestyle="--",
                linewidth=0.8,
                alpha=0.65
            )
        )

        ax.text(
            (ymin + ymax) / 2,
            xmax - 0.7,
            zone.upper(),
            color="white",
            fontsize=9,
            ha="center",
            va="top"
        )

    ax.set_xlim(15, 65)
    ax.set_ylim(100, 123)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])

    for spine in ax.spines.values():
        spine.set_visible(False)


def save_figure(fig, filename):
    fig.tight_layout()

    fig.savefig(
        VIS_OUT / filename,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)
    print(f"Saved: {filename}")



#Cluster centroid diagrams
def plot_centroids(centroids):
    fig, axes = plt.subplots(
        1,
        2,
        figsize=(16, 6)
    )

    for ax, cluster in zip(axes, [0, 1]):
        draw_pitch(ax)

        centroid = centroids.loc[
            centroids["cluster"] == cluster
        ].iloc[0]

        for zone, bounds in ZONES.items():
            xmin, xmax, ymin, ymax = bounds
            center_x = (xmin + xmax) / 2
            center_y = (ymin + ymax) / 2

            if zone not in SELECTED_ZONES:
                ax.text(
                    center_y,
                    center_x,
                    "Excluded",
                    color="white",
                    ha="center",
                    va="center",
                    fontsize=9
                )

                continue

            attackers = centroid[
                f"attackers_{zone}"
            ]

            defenders = centroid[
                f"defenders_{zone}"
            ]

            ax.scatter(
                center_y - 3,
                center_x,
                s=200 + attackers * 120,
                color=ATTACKER_COLOR,
                edgecolor="white",
                zorder=3
            )

            ax.scatter(
                center_y + 3,
                center_x,
                s=200 + defenders * 120,
                color=DEFENDER_COLOR,
                edgecolor="white",
                zorder=3
            )

            ax.text(
                center_y - 3,
                center_x,
                f"{attackers:.2f}",
                ha="center",
                va="center",
                fontsize=9,
                fontweight="bold"
            )

            ax.text(
                center_y + 3,
                center_x,
                f"{defenders:.2f}",
                ha="center",
                va="center",
                fontsize=9,
                fontweight="bold"
            )

        n = int(centroid["cluster_size"])
        percentage = centroid[
            "cluster_percentage"
        ]

        ax.set_title(
            f"Cluster {cluster}: "
            f"{CLUSTER_NAMES[cluster]}\n"
            f"n = {n} ({percentage:.1f}%)",
            fontsize=12
        )

    legend = [
        Patch(
            facecolor=ATTACKER_COLOR,
            label="Mean attackers"
        ),

        Patch(
            facecolor=DEFENDER_COLOR,
            label="Mean defenders"
        ),

        Patch(
            facecolor="#17251d",
            label="Excluded zone"
        )
    ]

    fig.legend(
        handles=legend,
        loc="lower center",
        ncol=3
    )

    fig.suptitle(
        "Spatial Corner Setup Cluster Centroids",
        fontsize=16
    )

    fig.subplots_adjust(bottom=0.15)

    save_figure(
        fig,
        "01_cluster_centroids.png"
    )


#Player-position density heatmaps
def plot_player_density(players, assignments):
    selected_players = players[
        (players["inside_box"] == 1)
        & (players["y"] < Y_SECOND)
    ].copy()

    x_edges = np.linspace(
        X_MIN,
        X_MAX,
        19
    )

    y_edges = np.linspace(
        Y_MIN,
        Y_MAX,
        45
    )

    cluster_sizes = (
        assignments["cluster"]
        .value_counts()
        .to_dict()
    )

    densities = {}
    for cluster in [0, 1]:
        for role in [1, 0]:
            subset = selected_players[
                (selected_players["cluster"] == cluster)
                & (selected_players["is_attacker"] == role)
            ]

            histogram, _, _ = np.histogram2d(
                subset["x"],
                subset["y"],
                bins=[x_edges, y_edges]
            )

            #Mean observed players per bin per corner
            histogram = (
                histogram / cluster_sizes[cluster]
            )

            densities[(cluster, role)] = histogram

    fig, axes = plt.subplots(
        2,
        2,
        figsize=(14, 9),
        constrained_layout=True
    )

    for row, role in enumerate([1, 0]):
        role_name = (
            "Attackers" if role == 1 else "Defenders"
        )

        cmap = "Blues" if role == 1 else "Reds"

        #Same colour scale for both clusters
        vmax = max(
            densities[(0, role)].max(),
            densities[(1, role)].max()
        )

        vmax = max(vmax, 1e-9)

        for cluster in [0, 1]:
            ax = axes[row, cluster]
            draw_pitch(ax)
            histogram = densities[(cluster, role)]

            masked = np.ma.masked_where(
                histogram == 0,
                histogram
            )

            image = ax.pcolormesh(
                y_edges,
                x_edges,
                masked,
                cmap=cmap,
                vmin=0,
                vmax=vmax,
                shading="auto",
                alpha=0.9
            )

            ax.set_title(
                f"Cluster {cluster} — {role_name}"
            )

        fig.colorbar(
            image,
            ax=axes[row, :],
            label="Mean observed players per bin per corner",
            shrink=0.8
        )

    fig.suptitle(
        "Player Position Density by Corner Setup",
        fontsize=16
    )

    fig.savefig(
        VIS_OUT / "02_player_density_heatmaps.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)
    print("Saved: 02_player_density_heatmaps.png")


#Select representative corners
def select_representative_corners(assignments, centroids):
    representatives = []

    for cluster in [0, 1]:
        subset = assignments[
            assignments["cluster"] == cluster
        ].copy()

        centroid = centroids.loc[
            centroids["cluster"] == cluster,
            FEATURE_COLUMNS
        ].iloc[0].to_numpy(dtype=float)

        X = subset[FEATURE_COLUMNS].to_numpy(
            dtype=float
        )

        distances = np.linalg.norm(
            X - centroid,
            axis=1
        )

        subset["centroid_distance"] = distances

        representative = subset.sort_values(
            ["centroid_distance", "corner_id"]
        ).iloc[0]

        representatives.append(representative)

    representatives = pd.DataFrame(
        representatives
    )

    representatives.to_csv(
        VIS_OUT / "representative_corners.csv",
        index=False
    )

    print("\nRepresentative corners:")

    print(
        representatives[
            [
                "cluster",
                "corner_id",
                "competition",
                "attacking_team",
                "centroid_distance"
            ]
        ].to_string(index=False)
    )

    return representatives

#Plot representative freeze frames
def plot_representative_corners(representatives, players, frames):

    fig, axes = plt.subplots(
        1,
        2,
        figsize=(16, 6)
    )

    for ax, (_, corner) in zip(
        axes,
        representatives.iterrows()
    ):

        draw_pitch(ax)
        corner_id = corner["corner_id"]
        cluster = int(corner["cluster"])

        subset = players[
            (players["corner_id"] == corner_id)
            & (players["inside_box"] == 1)
        ]

        attackers = subset[
            subset["is_attacker"] == 1
        ]

        defenders = subset[
            subset["is_attacker"] == 0
        ]

        #Plot actual camera visibility boundary
        frame = frames.loc[
            frames["corner_id"] == corner_id
        ].iloc[0]

        polygon = np.asarray(
            json.loads(frame["visible_area"]),
            dtype=float
        ).reshape(-1, 2)

        polygon = np.vstack([
            polygon,
            polygon[0]
        ])

        ax.plot(
            polygon[:, 1],
            polygon[:, 0],
            color="#facc15",
            linestyle=":",
            linewidth=2,
            zorder=2
        )

        ax.scatter(
            attackers["y"],
            attackers["x"],
            color=ATTACKER_COLOR,
            edgecolor="white",
            s=90,
            zorder=3
        )

        ax.scatter(
            defenders["y"],
            defenders["x"],
            color=DEFENDER_COLOR,
            edgecolor="white",
            s=90,
            zorder=3
        )

        ax.set_title(
            f"Cluster {cluster}: "
            f"{CLUSTER_NAMES[cluster]}\n"
            f"{corner['attacking_team']} | "
            f"{corner['competition']}",
            fontsize=11
        )

    legend = [
        Line2D(
            [0], [0],
            marker="o",
            color="none",
            markerfacecolor=ATTACKER_COLOR,
            markersize=9,
            label="Attacker"
        ),

        Line2D(
            [0], [0],
            marker="o",
            color="none",
            markerfacecolor=DEFENDER_COLOR,
            markersize=9,
            label="Defender"
        ),

        Line2D(
            [0], [0],
            color="#facc15",
            linestyle=":",
            label="Camera visibility boundary"
        )
    ]

    fig.legend(
        handles=legend,
        loc="lower center",
        ncol=3
    )

    fig.suptitle(
        "Representative Corner Freeze Frames",
        fontsize=16
    )

    fig.subplots_adjust(bottom=0.15)

    save_figure(
        fig,
        "03_representative_corners.png"
    )


#PCA visualization
def plot_pca(assignments, centroids):
    X = assignments[FEATURE_COLUMNS].to_numpy(
        dtype=float
    )

    pca = PCA(n_components=2)
    coordinates = pca.fit_transform(X)

    projected_centroids = pca.transform(
        centroids[FEATURE_COLUMNS].to_numpy(
            dtype=float
        )
    )

    explained = (
        pca.explained_variance_ratio_ * 100
    )

    fig, ax = plt.subplots(
        figsize=(9, 7)
    )

    labels = assignments["cluster"].to_numpy()

    for cluster in [0, 1]:
        mask = labels == cluster

        ax.scatter(
            coordinates[mask, 0],
            coordinates[mask, 1],
            color=CLUSTER_COLORS[cluster],
            alpha=0.6,
            s=35,
            label=CLUSTER_NAMES[cluster]
        )

    ax.scatter(
        projected_centroids[:, 0],
        projected_centroids[:, 1],
        marker="X",
        color="black",
        edgecolor="white",
        s=200,
        label="Cluster centroids"
    )

    ax.set_xlabel(
        f"PC1 ({explained[0]:.1f}% variance)"
    )

    ax.set_ylabel(
        f"PC2 ({explained[1]:.1f}% variance)"
    )

    ax.set_title(
        "PCA Projection of Spatial Corner Setups"
    )

    ax.legend()
    ax.grid(alpha=0.2)

    save_figure(
        fig,
        "04_pca_cluster_projection.png"
    )

    pca_results = assignments[
        ["corner_id", "cluster"]
    ].copy()

    pca_results["PC1"] = coordinates[:, 0]
    pca_results["PC2"] = coordinates[:, 1]

    pca_results.to_csv(
        VIS_OUT / "pca_coordinates.csv",
        index=False
    )

    loadings = pd.DataFrame(
        pca.components_.T,
        index=FEATURE_COLUMNS,
        columns=["PC1", "PC2"]
    )

    loadings.to_csv(
        VIS_OUT / "pca_loadings.csv"
    )

    print("\nPCA explained variance:")
    print(f"PC1: {explained[0]:.2f}%")
    print(f"PC2: {explained[1]:.2f}%")

    print(
        f"Combined: {explained.sum():.2f}%"
    )


#Compare cluster features
def plot_feature_comparison(centroids):
    fig, ax = plt.subplots(
        figsize=(12, 6)
    )

    positions = np.arange(
        len(FEATURE_COLUMNS)
    )

    width = 0.36

    for cluster in [0, 1]:
        values = centroids.loc[
            centroids["cluster"] == cluster,
            FEATURE_COLUMNS
        ].iloc[0].to_numpy(dtype=float)

        offset = (
            -width / 2
            if cluster == 0
            else width / 2
        )

        ax.bar(
            positions + offset,
            values,
            width,
            color=CLUSTER_COLORS[cluster],
            label=CLUSTER_NAMES[cluster]
        )

    ax.set_xticks(positions)

    ax.set_xticklabels(
        FEATURE_COLUMNS,
        rotation=35,
        ha="right"
    )

    ax.set_ylabel("Mean observed player count")

    ax.set_title(
        "Spatial Feature Comparison Between Clusters"
    )

    ax.legend()
    ax.grid(axis="y", alpha=0.2)

    save_figure(
        fig,
        "05_cluster_feature_comparison.png"
    )


#Cluster distribution by competition
def plot_competition_distribution(assignments):
    counts = pd.crosstab(
        assignments["competition"],
        assignments["cluster"]
    ).reindex(
        columns=[0, 1],
        fill_value=0
    )

    percentages = counts.div(
        counts.sum(axis=1),
        axis=0
    ) * 100

    fig, ax = plt.subplots(
        figsize=(9, 5)
    )

    percentages.plot(
        kind="bar",
        stacked=True,
        color=[
            CLUSTER_COLORS[0],
            CLUSTER_COLORS[1]
        ],
        ax=ax
    )

    for container in ax.containers:
        ax.bar_label(
            container,
            fmt="%.1f%%",
            label_type="center",
            color="white"
        )

    ax.set_xticklabels(
        [
            f"{name}\n(n={counts.loc[name].sum()})"
            for name in counts.index
        ],
        rotation=0
    )

    ax.set_ylim(0, 100)
    ax.set_xlabel("Competition")
    ax.set_ylabel("Percentage of eligible corners")
    ax.set_title(
        "Corner Setup Distribution by Competition"
    )

    ax.legend(
        [
            CLUSTER_NAMES[0],
            CLUSTER_NAMES[1]
        ],
        loc="upper center",
        bbox_to_anchor=(0.5, -0.15),
        ncol=2
    )

    save_figure(
        fig,
        "06_cluster_distribution_competition.png"
    )

    counts.to_csv(
        VIS_OUT / "competition_cluster_counts.csv"
    )

    percentages.to_csv(
        VIS_OUT / "competition_cluster_percentages.csv"
    )

#Cluster distribution by team
def plot_team_distribution(assignments):
    counts = pd.crosstab(
    [
        assignments["competition"],
        assignments["attacking_team"]
    ],
    assignments["cluster"]
    ).reindex(
        columns=[0, 1],
        fill_value=0
    )

    counts["total_corners"] = counts.sum(
        axis=1
    )

    counts["deep_central_pct"] = (
        counts[0] / counts["total_corners"] * 100
    )

    counts["goal_side_pct"] = (
        counts[1] / counts["total_corners"] * 100
    )

    counts["included_in_plot"] = (
        counts["total_corners"] >= MIN_TEAM_CORNERS
    )

    counts.to_csv(
        VIS_OUT / "team_cluster_distribution.csv"
    )

    eligible = counts[
        counts["included_in_plot"]
    ].copy()

    eligible = eligible.sort_values(
        "deep_central_pct"
    )

    print(
        f"\nTeams in cluster dataset: "
        f"{len(counts)}"
    )

    print(
        f"Teams with at least "
        f"{MIN_TEAM_CORNERS} eligible corners: "
        f"{len(eligible)}"
    )

    if eligible.empty:
        print("No teams satisfy the plotting threshold.")
        return

    fig, ax = plt.subplots(
        figsize=(
            11,
            max(6, len(eligible) * 0.45)
        )
    )

    positions = np.arange(len(eligible))

    ax.barh(
        positions,
        eligible["deep_central_pct"],
        color=CLUSTER_COLORS[0],
        label=CLUSTER_NAMES[0]
    )

    ax.barh(
        positions,
        eligible["goal_side_pct"],
        left=eligible["deep_central_pct"],
        color=CLUSTER_COLORS[1],
        label=CLUSTER_NAMES[1]
    )

    ax.set_yticks(positions)

    ax.set_yticklabels([
        f"{team} – {competition} (n={int(row['total_corners'])})"
        for (competition, team), row in eligible.iterrows()
    ])

    ax.set_xlim(0, 100)
    ax.set_xlabel(
        "Percentage of eligible corners"
    )

    ax.set_title(
        "Spatial Corner Setup Preferences by Team\n"
        f"Minimum {MIN_TEAM_CORNERS} eligible corners"
    )

    ax.axvline(
        50,
        linestyle="--",
        color="black",
        alpha=0.5
    )

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.08),
        ncol=2
    )

    save_figure(
        fig,
        "07_cluster_distribution_team.png"
    )


#Stability comparison
def plot_stability_comparison():
    summary = pd.read_csv(
        STABILITY_OUT /
        "stability_summary.csv"
    ).set_index("experiment")

    metrics = [
        "mean_seed_ari",
        "mean_subsample_ari",
        "mean_held_out_ari",
        "scaling_ari"
    ]

    metric_names = [
        "Random seeds",
        "Match subsampling",
        "Held-out matches",
        "Feature scaling"
    ]

    positions = np.arange(len(metrics))
    width = 0.35
    fig, ax = plt.subplots(
        figsize=(11, 6)
    )

    for i, experiment in enumerate(
        ["high_visibility", "full_box"]
    ):
        values = summary.loc[
            experiment,
            metrics
        ].to_numpy(dtype=float)

        bars = ax.bar(
            positions + (i - 0.5) * width,
            values,
            width,
            label=experiment.replace("_", " ").title()
        )

        ax.bar_label(
            bars,
            fmt="%.3f",
            padding=3,
            fontsize=9
        )

    ax.set_xticks(positions)
    ax.set_xticklabels(metric_names)
    ax.set_ylim(-1, 1.12)
    ax.set_ylabel("Adjusted Rand Index")
    ax.set_title(
        "Clustering Stability Across Experiments"
    )

    ax.axhline(
        0,
        color="black",
        linewidth=0.8
    )

    ax.legend()
    ax.grid(axis="y", alpha=0.2)

    save_figure(
        fig,
        "08_cluster_stability_comparison.png"
    )


#Main
def main():
    print("PHASE 3: CORNER CLUSTER VISUALIZATION")
    print("=" * 60)
    (
        assignments,
        centroids,
        players,
        frames
    ) = load_data()

    print("\nGenerating cluster visualizations")
    print("=" * 60)

    #Centroid pitch diagrams
    plot_centroids(centroids)

    #Player density heatmaps
    plot_player_density(
        players,
        assignments
    )

    #Representative freeze frames
    representatives = (
        select_representative_corners(
            assignments,
            centroids
        )
    )

    plot_representative_corners(
        representatives,
        players,
        frames
    )

    #PCA projection
    plot_pca(
        assignments,
        centroids
    )

    #Feature comparison
    plot_feature_comparison(
        centroids
    )

    #Competition distribution
    plot_competition_distribution(
        assignments
    )

    #Team distribution
    plot_team_distribution(
        assignments
    )

    #Stability comparison
    plot_stability_comparison()
    print("\nVISUALIZATION COMPLETE")
    print("=" * 60)
    print(f"Results saved to: {VIS_OUT}")


if __name__ == "__main__":
    main()
