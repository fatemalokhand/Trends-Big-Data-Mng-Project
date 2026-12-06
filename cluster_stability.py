from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
from sklearn.preprocessing import StandardScaler


#Configuration
BASE_DIR = Path(__file__).resolve().parent
CLUSTER_OUT = (BASE_DIR / "outputs" / "phase3" / "clustering")
STABILITY_OUT = CLUSTER_OUT / "stability"
STABILITY_OUT.mkdir(parents = True, exist_ok = True)
RANDOM_STATE = 42
N_REPEATS = 50
SAMPLE_FRACTION = 0.80
N_INIT = 50
K = 2
EXPERIMENTS = {
    "high_visibility": ["z1", "z2", "z4", "z5"],
    "full_box": [
        "z1", "z2", "z3",
        "z4", "z5", "z6"
    ] 
}


#Load existing clustering results
def load_experiment(name, zones):
    data = pd.read_csv(
        CLUSTER_OUT / 
        f"{name}_cluster_assignments.csv"
    )

    feature_columns = [
        f"{role}_{zone}"
        for role in ["attackers", "defenders"]
        for zone in zones
    ]

    X = data[feature_columns].to_numpy(
        dtype = float
    )

    reference_labels = data["cluster"].to_numpy()
    assert data["corner_id"].is_unique
    assert np.isfinite(X).all()
    assert len(np.unique(reference_labels)) == K
    return data, X, reference_labels


#Random seed stability
def test_random_seeds(X, reference_labels):
    results = []

    for seed in range(N_REPEATS):
        model = KMeans(
            n_clusters = K,
            random_state = seed,
            n_init = N_INIT
        )

        labels = model.fit_predict(X)

        ari = adjusted_rand_score(
            reference_labels,
            labels
        )

        results.append({
            "seed" : seed,
            "ari" : ari
        })

    return pd.DataFrame(results)


#Match-level subsampling stability
def test_match_subsampling(data, X, reference_labels):
    rng = np.random.default_rng(
        RANDOM_STATE
    )

    #identify matches using competition and match ID
    match_keys = (
        data["competition"].astype(str)
        + "_"
        + data["match_id"].astype(str)
    )

    unique_matches = match_keys.unique()
    n_matches = len(unique_matches)

    if n_matches < 2:
        raise ValueError(
            "At least two matches are required"
        )

    sample_size = max(
        1,
        int(n_matches * SAMPLE_FRACTION)
    )

    sample_size = min(
        sample_size,
        n_matches - 1
    )

    results = []

    for iteration in range(N_REPEATS):
        sampled_matches = rng.choice(
            unique_matches,
            size = sample_size,
            replace = False 
        )

        train_mask = match_keys.isin(
            sampled_matches
        ).to_numpy()

        test_mask = ~train_mask
        X_sample = X[train_mask]

        if len(np.unique(X_sample, axis = 0)) < K:
            continue

        model = KMeans(
            n_clusters = K,
            random_state = RANDOM_STATE,
            n_init = N_INIT
        )

        model.fit(X_sample)

        #predict cluster membership for all corners
        predicted_labels = model.predict(X)

        ari_all = adjusted_rand_score(
            reference_labels,
            predicted_labels
        )

        #agreement on matches excluded from fitting
        if test_mask.sum() >= 2:
            ari_held_out = adjusted_rand_score(
                reference_labels[test_mask],
                predicted_labels[test_mask]
            )

        else:
            ari_held_out = np.nan

        results.append({
            "iteration": iteration,
            "sampled_matches": sample_size,
            "training_corners": train_mask.sum(),
            "held_out_corners": test_mask.sum(),
            "ari_all": ari_all,
            "ari_held_out": ari_held_out

        })

    if not results:
        raise ValueError(
            "No valid subsampling runs completed"
        )

    return pd.DataFrame(results)


#Feature scaling sensitivity
def test_scaling(X, reference_labels):
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = KMeans(
        n_clusters = K,
        random_state = RANDOM_STATE,
        n_init = N_INIT
    )

    scaled_labels = model.fit_predict(
        X_scaled
    )

    ari = adjusted_rand_score(
        reference_labels,
        scaled_labels
    )

    return ari


#Compare both clustering experiments
def compare_experiments():
    primary = pd.read_csv(
        CLUSTER_OUT / 
        "high_visibility_cluster_assignments.csv"
    )

    full_box = pd.read_csv(
        CLUSTER_OUT /
        "full_box_cluster_assignments.csv"
    )

    shared = primary[
        ["corner_id", "cluster"]
    ].merge(
        full_box[["corner_id", "cluster"]],
        on="corner_id",
        suffixes=("_primary", "_full_box"),
        validate="one_to_one"
    )

    if len(shared) < 2:
        raise ValueError(
            "Insufficient shared corners"
        )

    ari = adjusted_rand_score(
        shared["cluster_primary"],
        shared["cluster_full_box"]
    )

    agreement_table = pd.crosstab(
        shared["cluster_primary"],
        shared["cluster_full_box"]
    )

    shared.to_csv(
        STABILITY_OUT /
        "shared_corner_assignments.csv",
        index = False
    )

    agreement_table.to_csv(
        STABILITY_OUT / 
        "cross_experiment_agreement.csv"
    )

    print("\nCROSS-EXPERIMENT AGREEMENT")
    print("=" * 60)

    print(f"Shared corners: {len(shared)}")
    print(f"Adjusted Rand Index: {ari:.4f}")
    print("\nCluster agreement table:")
    print(agreement_table.to_string())

    return len(shared), ari


#visualize stability results
def plot_stability(seed_results, sample_results, name):
    fig, ax = plt.subplots(figsize = (9,5))

    ax.boxplot(
        [
            seed_results["ari"],
            sample_results["ari_all"],
            sample_results["ari_held_out"].dropna()
        ]
    )

    ax.set_xticks([1, 2, 3])

    ax.set_xticklabels([
        "Random seeds",
        "Match subsampling",
        "Held-out matches"
    ])

    ax.set_ylabel("Adjusted Rand Index")

    ax.set_title(
        f"Cluster Stability - {name}"
    )

    ax.set_ylim(-1.05, 1.05)

    ax.axhline(
        y = 0,
        linestyle = "--",
        alpha = 0.5
    )

    ax.grid(axis = "y", alpha = 0.3)
    fig.tight_layout()

    fig.savefig(
        STABILITY_OUT /
        f"{name}_stability.png",
        dpi=300
    )

    plt.close(fig)


#Run stability tests
def run_stability(name, zones):
    print("\n" + "=" * 60)
    print(f"EXPERIMENT: {name.upper()}")
    print("=" * 60)

    data, X, reference_labels = load_experiment(
        name,
        zones
    )

    print(f"Corners: {len(data)}")
    print(f"Features: {X.shape[1]}")

    seed_results = test_random_seeds(
        X,
        reference_labels
    )

    sample_results = test_match_subsampling(
        data,
        X,
        reference_labels
    )

    scaling_ari = test_scaling(
        X,
        reference_labels
    )

    seed_results.to_csv(
        STABILITY_OUT /
        f"{name}_seed_stability.csv",
        index=False
    )

    sample_results.to_csv(
        STABILITY_OUT /
        f"{name}_subsample_stability.csv",
        index=False
    )

    plot_stability(
        seed_results,
        sample_results,
        name
    )

    print("\nRandom seed stability:")
    print(
        seed_results["ari"]
        .describe()
        .round(4)
        .to_string()
    )

    print("\nMatch subsampling stability:")

    print(
        sample_results[
            ["ari_all", "ari_held_out"]
        ]
        .describe()
        .round(4)
        .to_string()
    )

    print("\nFeature scaling sensitivity:")

    print(
        f"Raw counts vs standardized counts "
        f"ARI: {scaling_ari:.4f}"
    )

    return {

        "experiment": name,
        "corners": len(data),

        "mean_seed_ari":
            seed_results["ari"].mean(),

        "min_seed_ari":
            seed_results["ari"].min(),

        "mean_subsample_ari":
            sample_results["ari_all"].mean(),

        "min_subsample_ari":
            sample_results["ari_all"].min(),

        "mean_held_out_ari":
            sample_results["ari_held_out"].mean(),

        "scaling_ari": scaling_ari

    }

#Main

def main():
    print("PHASE 3: CLUSTER STABILITY ANALYSIS")
    print("=" * 60)
    summaries = []

    for name, zones in EXPERIMENTS.items():
        summary = run_stability(
            name,
            zones
        )

        summaries.append(summary)

    shared_count, cross_ari = compare_experiments()
    summary_df = pd.DataFrame(summaries)

    summary_df.to_csv(
        STABILITY_OUT /
        "stability_summary.csv",
        index=False
    )

    pd.DataFrame([{
        "shared_corners": shared_count,
        "cross_experiment_ari": cross_ari
    }]).to_csv(
        STABILITY_OUT /
        "cross_experiment_summary.csv",
        index=False
    )

    print("\nSTABILITY SUMMARY")
    print("=" * 60)
    print(
        summary_df.round(4)
        .to_string(index=False)
    )

    print(f"\nResults saved to: {STABILITY_OUT}")


if __name__ == "__main__":
    main()
