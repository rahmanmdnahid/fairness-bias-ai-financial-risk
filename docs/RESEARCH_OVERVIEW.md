# Research overview

## Motivation
Financial-risk models are usually judged by a single accuracy-style number measured on a random hold-out. That can hide three problems: an outcome definition that quietly favors recent data, performance that decays when the model is used on later periods, and error patterns that differ across groups. This project asks how a simple, interpretable model behaves once those three issues are examined directly.

## Setting
A confidential portfolio of historical lease-to-own agreements (68,655 records, originated 2018-2026). The organization is intentionally not named. The prediction target is whether an agreement is **charged off within 24 months of origination**.

## Research questions
1. How well can origination-time agreement characteristics predict charge-off within a fixed 24-month horizon?
2. How stable is performance across chronologically separated origination cohorts?
3. Do predicted risks and classification errors vary across states and dealers?
4. How do dealer and state features affect out-of-time performance?
5. What can and cannot be concluded about fairness when protected demographic attributes are unavailable?

## Contribution
- A worked example of **outcome design under right-censoring**: why naive labels fail and how a fixed horizon plus maturity filter repairs them.
- A **benchmark-relative** evaluation: models are compared with a constant historical-prevalence predictor on probability quality, not only on ranking.
- A **time-aware** validation and calibration protocol (fit / calibrate / test on three consecutive periods).
- A **group-level audit** using contextual variables, with explicit boundaries on what such an audit can claim.
- A reusable, data-agnostic helper library and a runnable synthetic-data demonstration of the full method.

## What this is not
Not a production credit model, not evidence of discrimination, and not a causal study. See [`LIMITATIONS_AND_ETHICS.md`](LIMITATIONS_AND_ETHICS.md).
