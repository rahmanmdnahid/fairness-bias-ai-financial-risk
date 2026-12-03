# Fairness audit: methods and interpretation boundaries

## What was and was not available
Protected demographic attributes (race/ethnicity, gender, age, etc.) were **not available**. The audit therefore examines **contextual groups** that are present in the data: **state** and **dealer**. These are business and geographic variables. They are **not** substitutes for protected-class measurements, and group differences observed on them cannot be read as demographic disparities.

## Methods
1. **Group calibration bias.** For each group with at least 100 test agreements: actual charge-off rate, average predicted risk, and bias (predicted minus actual, in percentage points).
2. **Group discrimination.** ROC-AUC, Average Precision, Brier score and log loss computed within each group.
3. **Existing vs new dealers.** Dealers present in the training period versus dealers first seen in the test period, compared on rate, predicted risk, bias and performance.
4. **Dealer-level behavior** (pseudonymized; see [`DEALER_LEVEL_RESULTS.md`](DEALER_LEVEL_RESULTS.md)). Adjusted dealer odds ratios (with alternative reference dealers), dealer-level calibration and the relationship between dealer size and prediction error.
5. **Error-rate parity at a fixed threshold.** True-positive and false-positive rates by group at a 0.50 diagnostic threshold, with chi-square tests of heterogeneity and Cramér's V. This is implemented in `src/analysis_utils.py` and demonstrated on synthetic data in the demo notebook.
6. **Uncertainty.** Confidence intervals, dealer-cluster bootstrap, minimum-sample-size rules.

## Selected findings (temporal test cohort, 2023-2024)
- **Systematic over-prediction.** In all 21 states with 100+ test agreements, average predicted risk exceeded the actual charge-off rate, by **+9.83 to +35.87 percentage points**.
- **Uneven discrimination.** State-level ROC-AUC ranged from **0.418 (MS)** to **0.679 (NY)**; six states (MS, OH, SC, FL, VA, IL) were **below 0.5**.
- **New dealers did worse.** Dealers first appearing in the test period accounted for 19.81% of test records, had a higher actual rate (20.89% vs 15.42%), larger over-prediction (+28.62 vs +21.25 pp), and a **ROC-AUC of 0.4547** versus 0.5470 for existing dealers.
- **Dealer effects are large.** Adjusted dealer odds ratios spanned more than an order of magnitude, and prediction error was larger for small dealers (Pearson r = -0.322 between dealer size and absolute error).
- **Dealer and state carry the signal, and the disparity.** Permutation importance ranked dealer and state above all other features; removing them improved probability quality but reduced ranking power (see `EMPIRICAL_FINDINGS.md`).

The full state table is in [`EMPIRICAL_FINDINGS.md`](EMPIRICAL_FINDINGS.md).

## Interpretation boundaries
- These are **observed group disparities in model behavior**, not findings of discrimination, disparate treatment, or causation.
- Large dealer or state effects can reflect real differences in underwriting, customer mix, product, collections practice, or data quality that the model cannot see.
- State and dealer are **included as model features**, so differences across them are partly by construction; the audit asks whether the resulting errors are even or uneven, not whether using the feature is appropriate.
- Small groups yield unstable rates. A 100-agreement minimum was applied to state results, and dealer-level extremes are noisy.
- A 0.50 threshold is a diagnostic choice, not an operational one.

## Earlier exploratory pass
An early fairness pass using Fairlearn `MetricFrame` (TPR/FPR by state and dealer) was run on an outcome that had not yet been maturity-filtered. Because that outcome definition was later replaced, those exploratory error rates are not reported.
