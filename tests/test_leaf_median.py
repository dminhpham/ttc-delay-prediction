# tests/test_leaf_median.py — run with: python -m tests.test_leaf_median
"""
Checks for leaf_median_predict on a tiny tree whose leaves are worked out by hand.

"""

import numpy as np
import pandas as pd

from src.models.tree import leaf_median_predict, make_decision_tree


def make_rows(modes):
    """One row per entry in `modes`; every other feature is the same constant."""
    n = len(modes)
    return pd.DataFrame({
        "mode": modes,
        "incident": ["Mechanical"] * n,
        "direction": ["North"] * n,
        "day_of_week": [0] * n,
        "route": [504] * n,
        "hour_sin": [0.0] * n,
        "hour_cos": [1.0] * n,
        "month_sin": [0.0] * n,
        "month_cos": [1.0] * n,
        "rush_hour": [0] * n,
    })


def fit_test_tree(y_index=None):
    """Fit the test tree. Returns (model, X_train, y_train)."""
    X_train = make_rows(["Bus"] * 4 + ["Streetcar"] * 4)
    y_train = pd.Series([5, 6, 7, 30, 2, 3, 4, 40], index=y_index)
    model = make_decision_tree(42, max_depth=1).fit(X_train, y_train)
    return model, X_train, y_train


def test_leaf_medians_by_hand():
    model, X_train, y_train = fit_test_tree()
    pred = leaf_median_predict(model, X_train, y_train, make_rows(["Bus", "Streetcar"]))
    assert np.allclose(pred, [6.5, 3.5]), f"expected leaf medians [6.5, 3.5], got {pred}"


if __name__ == "__main__":
    tests = [f for name, f in sorted(globals().items()) if name.startswith("test_") and callable(f)]
    for test in tests:
        test()
        print(f"{test.__name__} passed")
    print(f"{len(tests)} tests passed")
