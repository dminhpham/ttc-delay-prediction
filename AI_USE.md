# AI Use Disclosure for TTC Delay Prediction

# Names: 

Minh Pham, Thanh Thuy Nguyen, Ngoc Kieu Minh Do, Nimra Rehman


## Overview

We used AI to plan the project, clarify assignment requirements, and help draft, organize, and proofread our documents and slides. We also used it to understand and review code, troubleshoot errors, suggest code comments, and work through simple ML examples. We checked AI explanations against course materials, reviewed our deliverables against the milestone requirements, and checked the final repository against the saved results.

## Tools used

ChatGPT and Claude Code (Anthropic). Claude Code was used in the terminal and VS Code.

## Proposal

| File | AI use statement |
| --- | --- |
| `docs/team_contract.md` | We used AI to brainstorm ways to divide responsibilities and plan how team members would coordinate their work across milestones. |
| `docs/proposal.md` | AI helped us narrow the project scope, outline the proposal, and proofread the draft for grammar and clarity. |

## Dataset and Problem Approval

| File | AI use statement |
| --- | --- |
| `src/data/load.py` | We used AI for comments on the CSV loader, which standardizes headers and combines bus and streetcar records. During baseline reproduction, AI also helped us trace how loaded records entered the pipeline and interpret errors encountered while debugging it. We also used AI to review and explain the team’s loading code. |
| `src/data/clean.py` | AI helped with comments on preprocessing steps such as timestamp parsing and route and delay filtering. In later milestones, we also consulted AI to work through errors in the cleaning pipeline. AI assisted with reviewing and explaining the preprocessing code. |
| `README.md` | AI helped organize the README as it grew across milestones. We used suggestions for the layout of the data and setup sections, the baseline run instructions, and the links to experiment and final evaluation outputs. |
| `requirements.txt` | We used AI for formatting guidance on the dependency list and to clarify how the baseline environment setup should be documented. |
| `LICENSE` | We recorded formatting assistance for the file containing the project's MIT License. |
| `CONTRIBUTIONS.md` | AI helped with the layout of the contributor table and the presentation of role changes as responsibilities shifted across milestones. |
| `config/config.yaml` | We consulted AI about how to organize the YAML settings and make the filtering thresholds and chronological split sections easier to locate. |
| `notebooks/raw_data_profile.ipynb` | We sought help with the notebook's headings and cell organization so readers could follow the comparison across transit modes and the checks for missing delays and inconsistent incident labels. |
| `docs/cleaning.md` | AI provided formatting suggestions for the sections on removed rows, corrected fields, excluded features, and row counts. |
| `docs/data_card.md` | We used AI to help lay out the data card tables for dataset coverage, cleaned columns, and chronological splits. |

## Baseline Reproduction

| File | AI use statement |
| --- | --- |
| `run_baseline.py` | AI helped us follow the sequence from raw files to the 2023 validation table and interpret errors while debugging the baseline run. We also used it for commenting assistance during the experiments milestone. |
| `src/data/split.py` | We consulted AI to understand how the year ranges in the configuration become chronological subsets of the timestamped records. |
| `src/features/build.py` | AI helped us follow how time features are derived and how the preprocessing pipeline encodes route frequency and categorical fields. |
| `src/models/baselines.py` | We used AI as a reference when working through the baseline code, including how the route by hour median falls back to the global training median for unseen pairs. We also used AI to review and explain the baseline implementations. |
| `src/evaluate.py` | AI helped us understand the metric helpers during baseline reproduction. Later assistance covered debugging and comments in the evaluation code, which computes MAE, RMSE, and bootstrap intervals. We used AI to review the evaluation code and clarify its structure and underlying ML concepts. |
| `tests/test_filter.py` | AI helped us work through the assertions that check whether cleaned delays fall within the configured bounds. |
| `tests/test_no_leakage.py` | We consulted AI to understand how the test checks that `min_gap` stays out of the model features and to interpret assertion failures while debugging. |
| `results/baseline_table.csv` | We used AI for guidance on the baseline table's presentation and the milestone's reporting requirements. The CSV values came from the team's baseline run. |
| `docs/expected_results.md` | AI helped arrange the written expectations, their rationale, and the outcomes that would surprise us. We also used formatting suggestions when adding the decision tree section. |
| `.gitignore` | We used AI for guidance on organizing ignore rules for regenerated data, Python environment files, and notebook checkpoints. |

## Presentation and Midpoint Check-In

| Deliverable | AI use statement |
| --- | --- |
| Midpoint presentation | We used AI to outline the presentation and work out the order of the topics for the check in. |
| Midpoint report | AI proofread the report draft for grammar and clarity. |

## Experiments and Results

| File | AI use statement |
| --- | --- |
| `run_experiments.py` | We used AI for debugging and comments in the tuning script, which includes a quick run on a sample of the training rows and a full run on the complete training set. This was part of our use of AI to review and explain the modelling pipeline. |
| `src/experiment_log.py` | AI assisted with debugging and clarifying comments in the helper that appends one CSV row per model fit and writes the header when the file is created. We used AI to review the logging code and understand how it was organized. |
| `src/analysis.py` | During the experiments milestone, we used AI for debugging and commenting on the helpers that group incidents and summarize prediction error. For the final milestone, AI helped with comments explaining the delay buckets and signed bias. |
| `src/models/linear.py` | We consulted AI while debugging the linear regression pipeline and for comments explaining how the shared preprocessor feeds the model. AI also helped us review and understand this part of the pipeline. |
| `src/models/tree.py` | AI provided debugging and commenting assistance in the tree module, which contains the decision tree pipeline and the helper for predicting with training medians within leaves. We used AI to review how these components fit together. |
| `tests/test_analysis.py` | Our experiments stage AI-use table records debugging and commenting assistance for this test file. |
| `tests/test_evaluate.py` | We used AI while troubleshooting the evaluation tests and clarifying comments around their checks. These include manually worked examples and repeatability with a fixed bootstrap seed. |
| `notebooks/error_analysis.ipynb` | AI helped organize the 2023 validation notebook so readers could follow the overall error, breakdowns by incident group, and individual case studies. |
| `results/README.md` | Our AI use table records help with the layout and organization of this results documentation during the experiments milestone. |
| `docs/experiment_log.md` | We used AI to help structure the dated experiment entries, settings, observations, and tables. That editorial help carried through to the documentation of the final test run. |
| `docs/notes.md` | AI helped group the team's data observations by issue, including changing CSV headers, inconsistent time formats, and variant incident labels. |
| `docs/reproducibility.md` | We used AI to arrange the fresh-clone instructions and format the reproduction tables, including how to record scores, timings, and environment differences. For the related repository work, we used AI to clarify the Git workflow. |
| `docs/results_draft.md` | AI gave us organizational suggestions for presenting the validation comparisons and laying out the limitations discussed in the draft. |
| `docs/theory_tree_split.md` | We sought editorial help with the sequence of the decision-tree explanation, from the split rule through the worked example and the discussion of mean and median leaf predictions. |

## Final Evaluation, Report, and Presentation

| File or deliverable | AI use statement |
| --- | --- |
| `run_main.py` | We used AI for comments describing how the main validation script produces the comparison table and repeats the tree run with different seeds. |
| `run_test.py` | AI assisted with comments documenting the single-run guard, the refit on 2014 to 2023, and the outputs from scoring the frozen models on 2024. |
| `docs/test_protocol.md` | AI helped organize the written protocol into sections for the frozen settings, training period, metrics, and expected test results. |
| `notebooks/test_error_analysis.ipynb` | We used AI to generate the test error-analysis notebook. AI also helped organize the 2023 and 2024 error comparisons and the written observations. The team verified the notebook’s tuned-tree test MAE against `results/test_table.csv`. |
| Result figures | AI assistance for figures was limited to planning what to show, structuring how to present it, and proofreading the accompanying text. |
| Final report | We used AI to draft the report and check its claims against the saved results. AI also helped organize and proofread the writing. |
| Final presentation | We used AI to draft the presentation script and slides and to check the slides against `results/`. AI helped plan the slide sequence and proofread the slide text. |

## Verification

We traced every number in the final report to a file in `results/` and reran code changes from the repository root. The error-analysis notebook reproduced the tuned decision tree’s 2024 test MAE of 6.839 minutes, rounded from 6.8388 in `results/test_table.csv`.

## Team decisions and independent work

The team chose the research question, dataset, evaluation design, success criterion, and test protocol. We found and read the cited sources, obtained peer feedback, and made the final decisions about models, results, and what to submit independently of AI.
