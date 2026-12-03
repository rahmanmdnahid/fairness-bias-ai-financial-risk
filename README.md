# Fairness and Bias in AI-Based Financial Risk Assessment

**Research portfolio project | Python · Logistic Regression · Temporal Validation · Calibration · Group-Level Fairness Auditing**

An empirical case study of how reliable a binary financial-risk model is once it is tested the way it would actually be used (trained on the past, scored on the future), and whether its errors differ across geographic and business-context groups.

> **Scope note.** This is a retrospective, observational research exercise. It is **not** a validated credit-scoring product, an underwriting recommendation, or an automated decision system, and it does not establish discrimination or causal effects.

## Executive summary

> **Pseudonym note.** The source organization is referred to as **Company X**. Individual dealers appear as **Dealer A, Dealer B, Dealer C, ...** (lettered by descending agreement volume; two non-dealer internal accounts are "Non-dealer account 1/2"). Real names are withheld. States, metrics, models and code are unchanged and are the real outputs of the analysis.

The analysis uses a confidential portfolio of **68,655 historical lease-to-own agreement records** (originated 2018-2026) from **Company X** (pseudonym for the source organization). It builds a fixed **24-month charge-off** outcome, trains logistic-regression models chronologically, and then audits whether prediction errors differ across **states** and **dealers**.

Main takeaways:

- **Naive labels mislead.** Treating "charged off so far" as the outcome makes recent years look safe only because those contracts are still open. A fixed 24-month horizon with a maturity filter fixes this and is the foundation of every result below.
- **Limited discrimination.** Trained on 2018-2022 and tested on 2023-2024, the model reached **ROC-AUC 0.6008** and **Average Precision 0.2151** (test-period prevalence 0.1650).
- **Probabilities did not beat a naive benchmark.** A constant historical-prevalence benchmark had a better Brier score (0.1485) and log loss (0.4780) than every tested logistic model, including after Platt and isotonic calibration.
- **Strong temporal shift.** The charge-off rate was **30.19%** in the 2018-2022 fitting cohort and **16.50%** in the 2023-2024 test cohort, and about one in five test records came from dealers never seen in training.
- **Group-level disparities.** Across the 21 states with at least 100 test agreements, the model **over-predicted risk in every state** (by +9.8 to +35.9 percentage points) and its discrimination ranged from **ROC-AUC 0.418 to 0.679**, with six states below chance.

These are **observed group disparities**, not proof of demographic discrimination. Protected demographic attributes were unavailable, and state/dealer are contextual business variables, not substitutes for them.

![State-level calibration and discrimination](figures/21_state_level_calibration_and_discrimination.png)

## Research questions

1. How well can origination-time agreement characteristics predict charge-off within a fixed 24-month horizon?
2. How stable is model performance across chronologically separated origination cohorts?
3. Do predicted risks and classification errors vary across states and dealers?
4. How do dealer and state features affect out-of-time performance?
5. What can and cannot be concluded about fairness when protected demographic attributes are unavailable?

## Methods and techniques

| Stage | Technique |
|---|---|
| Data quality | Cleaning, closure-reason mapping, invalid-date detection (charge-offs closing before origination) |
| Outcome design | Fixed 24-month target, **maturity filtering**, right-censoring diagnostics, 12- vs 24-month comparison |
| Validation | **Chronological** train/test split, three-way fit / calibrate / test design, temporal distribution-shift diagnostics (Jensen-Shannon distance, new-category share) |
| Modeling | Logistic regression (class-weighted vs unweighted), one-hot and standardized features, reference-category sensitivity |
| Evaluation | ROC-AUC, Average Precision, Brier score, log loss, **comparison against a historical-prevalence benchmark** |
| Calibration | Decile calibration tables, Platt scaling, isotonic regression |
| Explanation | Coefficients, SHAP (exploratory), permutation importance (ROC-AUC and AP), feature ablation |
| Group audit | Per-state and per-dealer calibration bias and discrimination, existing-vs-new dealer comparison, TPR/FPR error rates, chi-square tests and Cramér's V |
| Uncertainty | Confidence intervals, dealer-cluster bootstrap, threshold sensitivity |

## Selected findings

**Predictive modeling** (train 2018-2022, test 2023-2024)

| Metric | Result |
|---|---:|
| ROC-AUC | 0.6008 |
| Average Precision | 0.2151 |
| Test-set charge-off prevalence (AP reference) | 0.1650 |
| Historical-prevalence benchmark: Brier / log loss | 0.1485 / 0.4780 |

**Calibration experiment** (fit 2018-2021, calibrate 2022, test 2023-2024; a separate protocol from the row above)

| Method | Brier | Log loss |
|---|---:|---:|
| Original logistic | 0.2074 | 0.5998 |
| Platt scaling | 0.1753 | 0.5335 |
| Isotonic | 0.1764 | 0.5349 |
| *Historical benchmark* | *0.1485* | *0.4780* |

Calibration helped, but not enough to beat the benchmark. **Feature ablation** pointed the same way: removing dealer and state improved probability quality (Brier 0.1867 to 0.1528) while lowering ranking ability.

Full tables, the state-level results, and interpretation are in [`docs/EMPIRICAL_FINDINGS.md`](docs/EMPIRICAL_FINDINGS.md) [`docs/FAIRNESS_AUDIT.md`](docs/FAIRNESS_AUDIT.md) and [`docs/DEALER_LEVEL_RESULTS.md`](docs/DEALER_LEVEL_RESULTS.md).

## Repository contents

| Path | Purpose |
|---|---|
| `notebooks/Research_Methodology_Demo.ipynb` | **Runnable** end-to-end workflow on **synthetic data only** |
| `notebooks/archive/Original_Analysis_Code_Archive.ipynb` | Output-free record of the original exploratory analysis code (not runnable without the private data) |
| `docs/RESEARCH_OVERVIEW.md` | Motivation, questions, contribution |
| `docs/METHODOLOGY.md` | Outcome definition, validation, modeling, evaluation |
| `docs/EMPIRICAL_FINDINGS.md` | Aggregate results from the original analysis |
| `docs/DEALER_LEVEL_RESULTS.md` | Per-dealer volumes, rates and adjusted odds ratios (pseudonymized) |
| `docs/FAIRNESS_AUDIT.md` | Group-disparity methods and interpretation boundaries |
| `docs/LIMITATIONS_AND_ETHICS.md` | Limitations and ethical boundaries |
| `docs/REPRODUCIBILITY.md` | What can and cannot be reproduced |
| `docs/DATA_GOVERNANCE.md` | Confidentiality and release boundaries |
| `src/analysis_utils.py` | Reusable, data-agnostic evaluation functions |
| `src/synthetic_data.py` | Generator for the synthetic demonstration data |
| `figures/` | Aggregate charts from the original analysis (see `figures/README.md`) |

## Reproducibility

The empirical findings are **reproducibility-limited**: the source data are confidential and are not distributed. The demonstration notebook runs the complete method on randomly generated data with the same structure, so anyone can inspect and execute the workflow, but **its numbers are not the study's results**.

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Research_Methodology_Demo.ipynb
```

## Confidentiality

No source dataset, customer-level record, customer identifier, real dealer name or ID, or row-level model output is included, and the source organization is pseudonymized as Company X. Aggregate results can still be sensitive; see [`docs/DATA_GOVERNANCE.md`](docs/DATA_GOVERNANCE.md).

## Responsible-use statement

Group disparities warrant investigation. They do not by themselves establish unlawful discrimination, unfair treatment, or causal effects, and the model should not be used for automated customer decisions.

## Tools

Python, Jupyter / Google Colab, pandas, NumPy, scikit-learn, SciPy, statsmodels, SHAP, Fairlearn, Matplotlib, Seaborn.

## Author

**Md Nahid Rahman** · [LinkedIn](https://www.linkedin.com/in/md-nahid-rahman) · [Portfolio](https://mdnahidrahman.com)

To cite this work, see [`CITATION.cff`](CITATION.cff).
