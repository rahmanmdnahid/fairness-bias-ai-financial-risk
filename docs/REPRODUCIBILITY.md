# Reproducibility

## Status: reproducibility-limited
The empirical results come from confidential data that cannot be shared. They **cannot** be regenerated from this repository.

## What you can run
- `notebooks/Research_Methodology_Demo.ipynb` executes the whole workflow (outcome construction, chronological validation, benchmark comparison, calibration, permutation importance, ablation, state-level audit, dealer-cluster bootstrap, threshold sensitivity) on **synthetic data** from `src/synthetic_data.py`. It runs top to bottom with a fixed seed.
- `src/analysis_utils.py` contains the evaluation functions and can be applied to any contract-level table with an origination date, a closed date and a closure-reason code.

## What the synthetic data do and do not show
The generator builds in right-censoring, a drifting charge-off rate, payment-term effects and group differences so that the method has something to detect. Numbers from it are illustrative and **must not be compared with, or cited as, the study's findings**.

## Applying the method to your own data
1. Prepare a table with `Agreement Date`, `Closed Date`, `Closed Reason`, and your features.
2. Build the target with `build_fixed_horizon_target(df, cutoff=..., horizon_months=24, charge_off_code=...)`.
3. Split with `chronological_split`, fit with `make_pipeline`, and evaluate with `ranking_metrics`, `probability_metrics` and `prevalence_baseline`.
4. Audit groups with `group_metrics`, `group_error_rates` and `rate_heterogeneity`.

## Archive notebook
`notebooks/archive/Original_Analysis_Code_Archive.ipynb` is an output-free record of the original exploratory code. It needs the confidential dataset and some of its cells depend on earlier cells that were not preserved, so it is a code record rather than a runnable pipeline.

## Environment
See `requirements.txt` (Python 3.10+).
