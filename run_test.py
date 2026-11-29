"""
The final exam: score the frozen models ONCE on the test year (2024).

Every setting was chosen on 2023 and frozen in docs/test_protocol.md. Here each model is refitted
on 2014-2023 with those settings and scored on 2024. Nothing is chosen from these numbers.

Run from the repo root, once:
    python run_test.py

Refuses to run if results/test_table.csv already exists (the test year is used once).

Writes:
    results/test_table.csv          one row per model: MAE, RMSE, 95% intervals
    results/test_paired_diffs.csv   tree vs each other model (paired bootstrap)
    results/test_predictions.csv    every 2024 row with each model's prediction (for error analysis)
and appends one row per model to results/experiment_log.csv.
"""

import os
import time

import pandas as pd
import yaml

from src.data.clean import clean_data
from src.data.split import get_split
from src.evaluate import bootstrap_diff_ci, evaluate
from src.experiment_log import log_experiment
from src.features.build import add_time_features
from src.models.baselines import GlobalMedian, RouteHourMedian
from src.models.linear import make_linear_regression
from src.models.tree import leaf_median_predict, make_decision_tree

CONFIG_PATH = "config/config.yaml"
TARGET = "min_delay"
TEST_TABLE = "results/test_table.csv"
TREE_NAME = "Decision Tree (tuned)"
MEDIAN_TREE_NAME = "Decision Tree, leaf = median"
TREE_PARAMS = {"max_depth": None, "min_samples_leaf": 100}

def main():
    # Single-use guard: if the test has been run before, stop before touching 2024
    if os.path.exists(TEST_TABLE):
        raise SystemExit(f"{TEST_TABLE} exists: the test has already been run. The test year is used once.")

    with open(CONFIG_PATH) as f:
        config = yaml.safe_load(f)
    seed = config["seed"]

    # Training 2014-2023 (train + validation), test 2024
    df = clean_data(config)
    train = add_time_features(get_split(df, config, "final_training_set"))
    test = add_time_features(get_split(df, config, "testing_set"))
    X_train, y_train = train.drop(columns=TARGET), train[TARGET]
    X_test, y_test = test.drop(columns=TARGET), test[TARGET]

    # ---- 1. Refit every model and predict 2024 ----
    models = {
        "Global median": GlobalMedian(),
        "Route x hour median": RouteHourMedian(),
        "Linear Regression": make_linear_regression(),
        TREE_NAME: make_decision_tree(seed, **TREE_PARAMS),
    }
    predictions, fit_seconds = {}, {}
    for name, model in models.items():
        start = time.perf_counter()
        model.fit(X_train, y_train)
        fit_seconds[name] = time.perf_counter() - start
        predictions[name] = model.predict(X_test)

    # Same fitted tree, median leaves (passed experiment C on 2023)
    predictions[MEDIAN_TREE_NAME] = leaf_median_predict(models[TREE_NAME], X_train, y_train, X_test)
    fit_seconds[MEDIAN_TREE_NAME] = fit_seconds[TREE_NAME]

    # ---- 2. Score each model on 2024 ----
    rows = []
    for name, pred in predictions.items():
        scores = evaluate(y_test, pred, seed=seed)  # MAE and RMSE with 95% bootstrap intervals
        rows.append({
            "model": name,
            "test_mae": scores["mae"],
            "mae_ci_low": scores["mae_ci_low"],
            "mae_ci_high": scores["mae_ci_high"],
            "test_rmse": scores["rmse"],
            "rmse_ci_low": scores["rmse_ci_low"],
            "rmse_ci_high": scores["rmse_ci_high"],
            "fit_seconds": fit_seconds[name],
        })
        log_experiment({
            "experiment": "test run (single use)", "model": name,
            "params": str(TREE_PARAMS) if name in (TREE_NAME, MEDIAN_TREE_NAME) else "default",
            "train_years": "2014-2023", "n_train": len(y_train),
            "val_mae": round(scores["mae"], 4), "mae_ci_low": round(scores["mae_ci_low"], 4),
            "mae_ci_high": round(scores["mae_ci_high"], 4), "val_rmse": round(scores["rmse"], 4),
            "fit_seconds": round(fit_seconds[name], 1),
            "observation": "TEST 2024 (scores in val_* columns are test scores)",
        })
        print(f"{name:<30} test MAE {scores['mae']:.3f}  RMSE {scores['rmse']:.3f}")

    # ---- 3. Paired comparison: tree vs each other model, on the same 2024 rows ----
    # diff = MAE(tree) - MAE(other). Negative = the tree is better.
    diff_rows = []
    for name in predictions:
        if name == TREE_NAME:
            continue
        diff, low, high = bootstrap_diff_ci(y_test, predictions[TREE_NAME], predictions[name], seed=seed)
        diff_rows.append({"comparison": f"tree - {name}", "mae_diff": diff,
                          "diff_ci_low": low, "diff_ci_high": high})

    # ---- 4. Save ----
    # Predictions first, the table last: the table is the guard file, so it is written only
    # when everything else has succeeded.
    out = test[["timestamp", "mode", "route", "direction", "incident", TARGET]].copy()
    for name, pred in predictions.items():
        out[f"pred {name}"] = pred
    out.to_csv("results/test_predictions.csv", index=False)
    diffs = pd.DataFrame(diff_rows)
    diffs.round(4).to_csv("results/test_paired_diffs.csv", index=False)
    table = pd.DataFrame(rows)
    table.round(4).to_csv(TEST_TABLE, index=False)

    print("\n" + table.round(3).to_string(index=False))
    print("\n" + diffs.round(3).to_string(index=False))
    print(f"\nWrote {TEST_TABLE}, results/test_paired_diffs.csv, results/test_predictions.csv")


if __name__ == "__main__":
    main()
