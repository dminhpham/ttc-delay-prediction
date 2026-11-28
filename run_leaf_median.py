"""
Experiment C (ablation): leaf mean vs leaf median.

Fit the tuned Decision Tree once on 2014-2022, then predict 2023 two ways with the SAME tree:
    leaf = mean    model.predict() (what sklearn does: squared error -> mean)
    leaf = median  leaf_median_predict() (what MAE prefers)
Only the leaf values differ, so any change in MAE comes from mean -> median.

Run from the repo root:
    python run_leaf_median.py

Writes results/leaf_median.csv and appends 2 rows to results/experiment_log.csv.
The test year (2024) is never requested.
"""

import time

import pandas as pd
import yaml

from src.data.clean import clean_data
from src.data.split import get_split
from src.evaluate import bootstrap_diff_ci, evaluate, mae
from src.experiment_log import log_experiment
from src.features.build import add_time_features
from src.models.tree import leaf_median_predict, make_decision_tree

CONFIG_PATH = "config/config.yaml"
TARGET = "min_delay"
TREE_PARAMS = {"max_depth": None, "min_samples_leaf": 100}  # winner of the tuning grid
THRESHOLD = 0.02 


def main():
    with open(CONFIG_PATH) as f:
        config = yaml.safe_load(f)
    seed = config["seed"]

    df = clean_data(config)
    train = add_time_features(get_split(df, config, "training_set"))
    val = add_time_features(get_split(df, config, "validation_set"))
    X_train, y_train = train.drop(columns=TARGET), train[TARGET]
    X_val, y_val = val.drop(columns=TARGET), val[TARGET]

    # One tree, fitted once
    model = make_decision_tree(seed, **TREE_PARAMS)
    t0 = time.perf_counter()
    model.fit(X_train, y_train)
    fit_seconds = time.perf_counter() - t0

    # Two predictions from the same tree
    versions = {
        "leaf = mean": (model.predict(X_train), model.predict(X_val)),
        "leaf = median": (leaf_median_predict(model, X_train, y_train, X_train),
                          leaf_median_predict(model, X_train, y_train, X_val)),
    }

    rows = []
    for name, (train_pred, val_pred) in versions.items():
        scores = evaluate(y_val, val_pred, seed=seed)
        rows.append({
            "version": name,
            "train_mae": mae(y_train, train_pred),
            "val_mae": scores["mae"],
            "mae_ci_low": scores["mae_ci_low"],
            "mae_ci_high": scores["mae_ci_high"],
            "val_rmse": scores["rmse"],
            "rmse_ci_low": scores["rmse_ci_low"],
            "rmse_ci_high": scores["rmse_ci_high"],
        })

    # Paired difference: MAE(median) - MAE(mean). Negative = the median is better.
    diff, low, high = bootstrap_diff_ci(y_val, versions["leaf = median"][1],
                                        versions["leaf = mean"][1], seed=seed)
    rows[1].update({"diff_vs_mean": diff, "diff_ci_low": low, "diff_ci_high": high})

    table = pd.DataFrame(rows)
    table.round(4).to_csv("results/leaf_median.csv", index=False)

    comparison = f"MAE(median) - MAE(mean) = {diff:+.3f} [{low:+.3f}, {high:+.3f}] (paired bootstrap)"
    for row in rows:
        log_experiment({
            "experiment": "C leaf median",
            "model": f"decision tree, {row['version']}",
            "params": "max_depth=None, min_samples_leaf=100",
            "train_years": "2014-2022",
            "n_train": len(y_train),
            "train_mae": round(row["train_mae"], 4),
            "val_mae": round(row["val_mae"], 4),
            "mae_ci_low": round(row["mae_ci_low"], 4),
            "mae_ci_high": round(row["mae_ci_high"], 4),
            "val_rmse": round(row["val_rmse"], 4),
            "fit_seconds": round(fit_seconds, 1),
            "observation": "reference (sklearn default)" if row["version"] == "leaf = mean" else comparison,
        })

    print(table.round(3).to_string(index=False))
    print("\n" + comparison)
    adopt = diff < -THRESHOLD
    print(f"Rule (improve by more than {THRESHOLD} min): {'ADOPT median' if adopt else 'KEEP mean'}")
    print("\nWrote results/leaf_median.csv and appended 2 rows to results/experiment_log.csv")


if __name__ == "__main__":
    main()
