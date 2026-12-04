# Reproducibility check

Goal: anyone can rebuild our results from a fresh clone by following the README only, and get the
same numbers. Three scripts produce the tables in the report:

| Script | Rebuilds | Time | Re-run? |
|---|---|---|---|
| `python run_baseline.py` | `results/baseline_table.csv` (Milestone 3) | ~20 s | yes, any time |
| `python run_main.py` | `results/main_table.csv` + `seeds_tree.csv` (**main result**, validation 2023) | ~4 min | yes, any time |
| `python run_test.py` | `results/test_table.csv` (test 2024) | ~2 min | **no**, single use (see below) |

## How to check (quick: about 5 minutes after install)

```
git clone https://github.com/dminhpham/ttc-delay-prediction.git
cd ttc-delay-prediction
python -m venv .venv
.venv\Scripts\activate             # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python run_main.py
git diff results/main_table.csv results/seeds_tree.csv
```

**Pass:** every MAE, RMSE and confidence-interval value is unchanged. Only the `fit_seconds` column
may differ, because it is wall-clock time. The same applies to `python run_baseline.py`:
`baseline_table.csv` should be unchanged. `results/run_log.txt` will differ in the date, commit,
platform and possibly package versions; that file records the environment, it is not a result,
but its row counts must match (raw 852,320, deduped 850,590, cleaned 809,682, train 683,475,
validation 62,924). The `run_*.py` scripts also append rows to `results/experiment_log.csv`; in a
throwaway clone, ignore them.

**Test year (2024).** `run_test.py` refuses to run if `results/test_table.csv` exists, because the
test year is used once (protocol in `docs/test_protocol.md`, settings frozen at tag
`v0.6-locked-setting`). It is not re-run as part of this check. To verify it anyway, use a
**throwaway clone**: delete `results/test_table.csv` there, run `python run_test.py`, and compare
the new table with the committed one. Never do this in a working copy you commit from.

## Runs: baseline table (`run_baseline.py`)

| # | Who / where | OS | Python | numpy / pandas / scikit-learn | Result |
|---|---|---|---|---|---|
| 1 | Thanh Thuy, development run (commit `038c59f`) | Linux x86_64 | 3.13.16 | 2.5.3 / 3.0.5 / 1.9.1 | First full run; LR val MAE 7.7059 |
| 2 | Thanh Thuy, fresh clone into a new folder, new venv | Linux x86_64 | 3.13.16 | 2.5.3 / 3.0.5 / 1.9.1 | `baseline_table.csv` and row counts byte-identical to run 1 |
| 3 | Thanh Thuy, own laptop, fresh clone, `pip install -r requirements.txt` | macOS arm64 | 3.14.0 | 2.5.3 / 3.0.6 / 1.9.1 | Medians and row counts identical; Linear Regression differs only in the 4th decimal (val MAE 7.7055 vs 7.7059, RMSE 14.6175 vs 14.6174). Accepted, see notes |
| 4 | Minh, own laptop, after adding `clean_incident` (commit `a201536`, Nov 14) | Windows 11 | 3.13.7 | 2.5.3 / 3.0.6 / 1.9.1 | **New baseline, not a repeat:** `clean_incident` merged incident labels (36 → 31), so the Linear Regression features changed. Medians and row counts identical to run 3; LR val MAE 7.7055 (unchanged), CI high 7.8038 → 7.8040, RMSE 14.6175 → 14.6180. **This run produced the committed table** |

## Runs: main table (`run_main.py`)

| # | Who / where | OS | Python | numpy / pandas / scikit-learn | Result |
|---|---|---|---|---|---|
| 5 | Minh, own laptop, existing clone, re-run of `run_main.py` (HEAD `615943f`, Dec 3) | Windows 11 | 3.13.7 | 2.5.3 / 3.0.6 / 1.9.1 | **Identical:** every MAE, RMSE and CI value in `main_table.csv` and all 5 seeds in `seeds_tree.csv` matched the committed files; only `fit_seconds` differed. Checked with `git diff`; the timing-only changes and their log rows were then discarded, not committed |
| 6 | _to fill: fresh clone used for the demo recording_ | | | | |
