# Methodology

## 1. Data
Agreement-level records with: agreement (origination) date, payment terms, agreement amount, original cost, a pricing factor, state, city, dealer, open/closed status, closed date, and a closure-reason code. Customer-identifying fields were not used in modeling. The working source contained **68,655** records.

## 2. Outcome definition
Closure reasons were mapped to readable categories (charged off, early buyout, returned, full term, and a small number of rare reasons such as stolen or repossessed).

**Naive label (rejected).** "Closed as charged off" treats open contracts as non-events. Recent originations then look artificially safe: the naive charge-off rate falls to roughly 0.4% for 2025-2026 originations simply because those contracts are still open.

**Fixed-horizon target (used).** `Charge_Off_24M`:
- `1`: charged off, with a valid closed date on or after origination and within 24 months.
- `0`: any other observed outcome, still open at the cutoff, or a charge-off after the 24-month horizon.
- **Maturity filter:** keep only agreements whose 24-month horizon ends on or before the observation cutoff (**30 September 2026**), so every row has the same observation window.
- Charge-offs with a closed date **before** the origination date were treated as data errors and excluded.

The final modeling set had **37,875** records: **9,146** charge-offs (24.15%) and **28,729** non-charge-offs (75.85%).

*Competing outcomes.* Returns, buyouts and other closures can preclude a later charge-off but are treated as non-events. This is a deliberate simplification of the estimand, not a competing-risks model.

## 3. Descriptive diagnostics
Charge-off rate by origination year and month (with a 3-month rolling rate), monthly sample sizes, 12- vs 24-month horizon comparison, charge-off **timing** (cumulative distribution and early-vs-late shares), and association of payment terms and amount/cost groups with charge-off (chi-square, Cramér's V). The pricing factor, original cost and agreement amount were checked for redundancy.

## 4. Chronological validation
No random splits. Primary design: **train on 2018-2022 originations, test on 2023-2024**. Calibration design: **fit 2018-2021, calibrate on 2022, test 2023-2024**. Temporal shift was quantified as differences in prevalence between cohorts and, for categorical features, the Jensen-Shannon distance between training and test category distributions and the share of test records in categories never seen in training.

## 5. Models
Logistic regression with a standardized numeric feature (original cost; agreement amount is original cost times the pricing factor, so it is redundant) and one-hot categorical features (payment terms, state, dealer). Class-weighted and unweighted variants were compared. Because a one-hot dealer effect depends on its reference category, results were re-run under alternative reference dealers; dealer odds-ratio rankings were very stable (Spearman 0.989 between two reference choices).

## 6. Evaluation
- **Ranking:** ROC-AUC, Average Precision (against the test-period prevalence).
- **Probability quality:** Brier score and log loss, always against a **constant historical-prevalence predictor**.
- **Calibration:** decile tables (predicted vs actual rate), Platt scaling, isotonic regression.
- **Explanation:** coefficients, SHAP (linear explainer) in the exploratory stage, permutation importance (ROC-AUC and Average Precision), and feature ablation (drop dealer / state / both).

## 6a. Group audit
See [`FAIRNESS_AUDIT.md`](FAIRNESS_AUDIT.md).

## 7. Uncertainty and sensitivity
Binomial confidence intervals for group rates, bootstrap resampling (including a **dealer-cluster bootstrap**, since records from one dealer are not independent), and a decision-threshold sensitivity analysis.

## Software
Python, pandas, NumPy, scikit-learn, SciPy, statsmodels, SHAP, Fairlearn, Matplotlib, Seaborn. Reusable pieces are in [`../src/analysis_utils.py`](../src/analysis_utils.py).
