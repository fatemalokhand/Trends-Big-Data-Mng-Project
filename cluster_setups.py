from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.metrics import(
    silhouette_score,
    davies_bouldin_score
)

#Configuration
BASE_DIR = Path(__file__).resolve().parent
PHASE3_OUT = BASE_DIR / "outputs" / "phase3"
CLUSTER_OUT = PHASE3_OUT / "clustering"
CLUSTER_OUT.mkdir(parents = True, exist_ok = True)
RANDOM_STATE = 42
K_VALUES = range(2, 9)
N_INIT = 50
EXPERIMENTS = {
        "high_visibility": {
        "zones": ["z1", "z2", "z4", "z5"],
        "threshold": 0.95
    },

    "full_box": {
        "zones": ["z1", "z2", "z3",
                  "z4", "z5", "z6"],
        "threshold": 0.80
    }
}


#Load spatial features
def load_data():
    features = pd.read_csv(
        PHASE3_OUT / "corner_setup_features.csv"
    )

    assert features["corner_id"].is_unique
    print(f"Total corner loaded: {len(features)}")
    return features


#Prepare clustering dataset
def prepare_dataset(features, zones, threshold):
    feature_columns = [
        f"{role}_{zone}"
        for role in ["attackers", "defenders"]
        for zone in zones
    ]

    coverage_columns = [
        f"coverage_{zone}"
        for zone in zones 
    ]

    #every selected zone must pass the threshold
    eligible = features[
        features[coverage_columns]
        .ge(threshold - 1e-9)
        .all(axis = 1)
    ].copy()

    X = eligible[feature_columns].to_numpy(
        dtype = float
    )

    assert np.isfinite(X).all()

    print(f"\nSelected zones: {zones}")
    print(f"Visibility threshold: {threshold: .0%}")
    print(f"Eligible corners: {len(eligible)}")
    print(f"Number of features: {len(feature_columns)}")

    print("\nCorners by competition:")

    print(
        eligible["competition"]
        .value_counts()
        .to_string()
    )

    print(
        f"\nRetained percentage: "
        f"{100 * len(eligible) / len(features): .2f}%"
    )

    return eligible, X, feature_columns


#Evaluate different K values
def evaluate_kmean(X):
    results = []
    models = {}
    unique_rows = len(
        np.unique(X, axis = 0)
    )

    for k in K_VALUES:
        if k >= len(X) or k > unique_rows:
            continue

        model = KMeans(
            n_clusters = k,
            random_state = RANDOM_STATE,
            n_init = N_INIT
        )

        labels = model.fit_predict(X)

        if len(np.unique(labels)) != k:
            continue

        cluster_sizes = np.bincount(
            labels,
            minlength = k 
        )

        silhouette = silhouette_score(
            X,
            labels
        )

        db_score = davies_bouldin_score(
            X,
            labels
        )

        results.append({
            "k" : k,
            "inertia" : model.inertia_,
            "silhouette_score" : silhouette,
            "davies_bouldin_score": db_score,
            "smallest_cluster": cluster_sizes.min(),
            "largest_cluster": cluster_sizes.max(),
            "smallest_cluster_pct": (
                100 * cluster_sizes.min() / len(X)
            )

        })

        models[k] = model

    if not results: 
        raise ValueError(
            "Not enough distinct observations to evaluate clustering"
        )

    return pd.DataFrame(results), models


#Select a provisional K
def select_best_k(results):
    #avoid solutions with extremely small clusters
    valid = results[
        (results["smallest_cluster"] >= 10)
        & (results["smallest_cluster_pct"] >= 5)
    ]

    if valid.empty:
        print(
            "\nWARNING: No model satisfies the minimum cluster-size requirements"
        )

        valid = results

    best = valid.sort_values(
        by = ["silhouette_score", "k"],
        ascending = [False, True]
    ).iloc[0]

    return int(best["k"])


#Plot model evaluation results
def plot_evaluation(results, experiment_name):
    fig, ax = plt.subplots(figsize = (8, 5))

    ax.plot(
        results["k"],
        results["inertia"],
        marker = "o"
    )

    ax.set_xlabel("Number of clusters (K)")
    ax.set_ylabel("Inertia")
    ax.set_title(f"Elbow Method - {experiment_name}")

    ax.set_xticks(results["k"])
    ax.grid(alpha = 0.3)

    fig.tight_layout()

    fig.savefig(
        CLUSTER_OUT /
        f"{experiment_name}_elbow.png", dpi = 300
    )

    plt.close(fig)

    #Silhouette plot
    fig, ax = plt.subplots(figsize = (8, 5))

    ax.plot(
        results["k"],
        results["silhouette_score"],
        marker = "o"
    )

    ax.set_xlabel("Number of cluster (K)")
    ax.set_ylabel("Silhouette score")
    ax.set_title(f"Silhouette Analysis - {experiment_name}")

    ax.set_xticks(results["k"])
    ax.grid(alpha = 0.3)

    fig.tight_layout()

    fig.savefig(
        CLUSTER_OUT / 
        f"{experiment_name}_silhouette.png", dpi = 300
    )

    plt.close(fig)


#Save cluster assignments and centroids
def save_clusters(eligible, model, feature_columns, experiment_name):
    clustered = eligible.copy()
    clustered["cluster"] = model.labels_

    clustered.to_csv(
        CLUSTER_OUT /
        f"{experiment_name}_cluster_assignments.csv",
        index = False
    )

    centroids = pd.DataFrame(
        model.cluster_centers_,
        columns = feature_columns
    )

    centroids.insert(
       0,
       "cluster",
       range(model.n_clusters)  
    )

    sizes = (
        clustered["cluster"]
        .value_counts()
        .sort_index()
    )

    centroids["cluster_size"] = (
        centroids["cluster"].map(sizes)
    )

    centroids["cluster_percentage"] = (
        100 * centroids["cluster_size"]
        / len(clustered)
    )

    centroids.to_csv(
        CLUSTER_OUT / 
        f"{experiment_name}_centroids.csv",
        index = False
    )

    print("\nCluster centroids:")
    print(
        centroids.round(3)
        .to_string(index = False)
    )

    print("\nCluster sizes:")
    print(sizes.to_string())
    print("\nClusters by competition:")
    print(
        pd.crosstab(
            clustered["cluster"],
            clustered["competition"]
        )
    )


#Run one clustering experiment
def run_experiment(features, experiment_name, configuration):
    print("\n" + "=" * 60)
    print(f"EXPERIMENT: {experiment_name.upper()}")
    print("=" * 60)

    eligible, X, feature_columns = prepare_dataset(
        features,
        configuration["zones"],
        configuration["threshold"]
    )

    results, models = evaluate_kmean(X)

    print("\nK-means evaluation: ")
    print(
        results.round(4)
        .to_string(index = False)
    )

    best_k = select_best_k(results)

    print(f"\nProvisional best K: {best_k}")

    best_model = models[best_k]

    results.to_csv(
        CLUSTER_OUT /
        f"{experiment_name}_k_evaluation.csv",
        index = False
    )

    plot_evaluation(
        results,
        experiment_name
    )

    save_clusters(
        eligible,
        best_model,
        feature_columns,
        experiment_name
    )

    return{
        "experiment": experiment_name,
        "eligible_corners": len(eligible),
        "features": len(feature_columns),
        "provisional_k": best_k,
        "silhouette_score": silhouette_score(
            X,
            best_model.labels_
        )
    }


#Main
def main():
    print("PHASE 3: K-MEANS CORNER SETUP CLUSTERING")
    print("=" * 60)

    features = load_data()
    summaries = []

    for name, configuration in EXPERIMENTS.items():
        summary = run_experiment(
            features,
            name,
            configuration
        )

        summaries.append(summary)

    summary_df = pd.DataFrame(summaries)

    summary_df.to_csv(
        CLUSTER_OUT / "experiment_summary.csv",
        index = False
    ) 

    print("\nEXPERIMENT SUMMARY")
    print("=" * 60)

    print(
        summary_df.round(4)
        .to_string(index = False)
    )

    print(f"\nResults saved to: {CLUSTER_OUT}")

if __name__ == "__main__":
    main()
