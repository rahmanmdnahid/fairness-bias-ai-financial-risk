# Empirical findings (aggregate)

All results below come from the original confidential analysis. No row-level data are shown. The organization is pseudonymized as Company X and dealers as Dealer A, B, C, ... (see [`DEALER_LEVEL_RESULTS.md`](DEALER_LEVEL_RESULTS.md)). Figures are in [`../figures`](../figures/README.md).

## 1. Outcome and sample
| Item | Value |
|---|---:|
| Source agreement records | 68,655 |
| Observation cutoff | 30 Sep 2026 |
| Fixed-horizon modeling records (maturity-filtered, valid dates) | 37,875 |
| Charge-offs within 24 months | 9,146 (24.15%) |
| Non-charge-offs | 28,729 (75.85%) |

**Right-censoring is real.** The naive charge-off rate for 2025-2026 originations is about 0.4% only because those contracts are still open (figures 02-04). Charge-offs are also back-loaded: of all observed charge-offs, about 17.6% occurred by month 12 and about 69.4% by month 24 (figure 05), which is why a 12-month horizon understates risk for the same cohorts (figure 10).

## 2. Charge-off rate by origination year (24-month horizon)
| Year | Agreements | Charge-offs | Rate |
|---|---:|---:|---:|
| 2018 | 236 | 82 | 34.75% |
| 2019 | 1,600 | 353 | 22.06% |
| 2020 | 1,980 | 372 | 18.79% |
| 2021 | 4,352 | 1,386 | 31.85% |
| 2022 | 7,104 | 2,417 | 34.02% |
| 2023 | 7,727 | 1,854 | 23.99% |
| 2024 | 6,848 | 551 | 8.05% |

Cohort prevalence: **30.19%** (2018-2022 fitting cohort), **26.85%** (2018-2021), **34.02%** (2022 calibration year), **16.50%** (2023-2024 test cohort). The test period differs materially from the training period.

Categorical shift (test vs training): 22 of 55 test-period dealer categories were never seen in training, covering **19.81%** of test records (Jensen-Shannon distance 0.60). For state, 9 new categories covered 0.30% of test records (JS 0.42); payment terms were stable (JS 0.06).

## 3. Drivers examined
- **Payment terms:** 24-month charge-off rates of 25.8% (W), 23.5% (B), 20.8% (M) and 18.8% (S). Year-by-year chi-square tests were significant in some years, but the association was weak (Cramér's V at most 0.08).
- **Agreement amount / original cost:** essentially flat across quintiles (about 23.5% to 25.7%).

## 4. Predictive performance (train 2018-2022, test 2023-2024)
| Metric | Result |
|---|---:|
| ROC-AUC | 0.6008 |
| Average Precision | 0.2151 |
| Test prevalence (AP reference) | 0.1650 |

Limited discrimination. Average Precision exceeds the prevalence reference, but the model's probabilities did not beat the benchmark (section 5).

**Calibration by decile** (test period): predicted risk exceeded the actual rate in nine of ten deciles, with the gap growing from -0.27 pp in the lowest-risk decile to **+27.26 pp** in the highest (figure 20).

## 5. Probability quality and calibration
Separate protocol: fit 2018-2021, calibrate 2022, test 2023-2024.

| Model | ROC-AUC | Avg. Precision | Brier | Log loss |
|---|---:|---:|---:|---:|
| Historical-prevalence benchmark | n/a | n/a | **0.1485** | **0.4780** |
| Original logistic | 0.5403 | 0.1796 | 0.2074 | 0.5998 |
| Platt scaling | 0.5403 | 0.1796 | 0.1753 | 0.5335 |
| Isotonic | 0.5400 | 0.1781 | 0.1764 | 0.5349 |

Mean absolute decile error fell from 23.73 pp (original) to 17.67 pp (Platt) and 17.52 pp (isotonic), but no calibrated model beat the benchmark. This protocol uses a different training window from section 4, so its ROC-AUC (0.54) should not be compared with 0.6008.

## 6. Feature importance and ablation
Permutation importance (test period): by ROC-AUC the order was dealer (0.0256), state (0.0215), payment terms (0.0055), with original cost slightly negative; by Average Precision, state (0.0112) then dealer (0.0094).

| Model | Features | ROC-AUC | Avg. Precision | Brier | Log loss |
|---|---:|---:|---:|---:|---:|
| Full | 4 | 0.5398 | 0.1787 | 0.1867 | 0.5574 |
| Without dealer | 3 | 0.5229 | 0.1741 | 0.2027 | 0.5924 |
| Without state | 3 | 0.5519 | 0.1912 | 0.1617 | 0.5085 |
| Without dealer and state | 2 | 0.5042 | 0.1705 | 0.1528 | 0.4879 |
| *Historical-prevalence benchmark* | 0 | n/a | n/a | *0.1485* | *0.4780* |

Dealer and state carry most of the ranking signal, but also most of the miscalibration: dropping both gave the best probabilities and the worst ranking, and even then the benchmark was still slightly better. Feature importance is model- and cohort-dependent and is not causal.

## 7. Group-level results
### Existing vs new dealers
| Group | Agreements | Actual rate | Avg. predicted | Bias (pp) | ROC-AUC | Avg. Precision | Brier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Existing dealers | 11,688 | 15.42% | 36.66% | +21.25 | 0.5470 | 0.1712 | 0.1958 |
| New dealers | 2,887 | 20.89% | 49.50% | +28.62 | 0.4547 | 0.1984 | 0.2543 |

### By state (test cohort; states with 100+ agreements)
| State | Agreements | Actual rate | Avg. predicted | Bias (pp) | ROC-AUC | Avg. Precision | Brier |
|---|---:|---:|---:|---:|---:|---:|---:|
| AR | 2,392 | 11.54% | 21.37% | +9.83 | 0.5493 | 0.1288 | 0.1133 |
| TX | 1,943 | 19.71% | 45.90% | +26.18 | 0.5358 | 0.2086 | 0.2368 |
| TN | 1,597 | 23.17% | 41.11% | +17.94 | 0.5240 | 0.2496 | 0.2148 |
| GA | 1,136 | 15.40% | 46.61% | +31.21 | 0.5601 | 0.2279 | 0.2465 |
| FL | 1,075 | 18.79% | 40.05% | +21.25 | 0.4669 | 0.1854 | 0.2135 |
| WA | 1,059 | 16.24% | 42.53% | +26.29 | 0.5315 | 0.1871 | 0.2080 |
| OH | 574 | 13.07% | 48.93% | +35.87 | 0.4295 | 0.1174 | 0.2697 |
| NC | 569 | 15.82% | 50.93% | +35.11 | 0.5307 | 0.1815 | 0.2764 |
| LA | 414 | 14.98% | 40.83% | +25.86 | 0.5323 | 0.1824 | 0.2087 |
| AL | 373 | 19.03% | 44.01% | +24.98 | 0.5191 | 0.2178 | 0.2428 |
| NY | 354 | 12.99% | 43.80% | +30.80 | 0.6792 | 0.2346 | 0.2152 |
| MI | 324 | 19.75% | 43.59% | +23.83 | 0.5613 | 0.2433 | 0.2374 |
| MO | 318 | 10.69% | 26.05% | +15.36 | 0.5297 | 0.1321 | 0.1275 |
| SC | 306 | 14.71% | 42.52% | +27.82 | 0.4567 | 0.1758 | 0.2317 |
| CA | 284 | 18.31% | 38.22% | +19.91 | 0.5075 | 0.1928 | 0.2222 |
| VA | 241 | 14.11% | 35.10% | +20.99 | 0.4729 | 0.1458 | 0.2032 |
| AZ | 217 | 12.44% | 43.29% | +30.85 | 0.5477 | 0.1441 | 0.2162 |
| PA | 162 | 14.81% | 40.86% | +26.04 | 0.5575 | 0.2210 | 0.2054 |
| IL | 152 | 10.53% | 38.59% | +28.06 | 0.4825 | 0.1091 | 0.2171 |
| MS | 152 | 22.37% | 40.75% | +18.38 | 0.4182 | 0.1897 | 0.2618 |
| IN | 117 | 14.53% | 43.64% | +29.11 | 0.6429 | 0.2074 | 0.2181 |

Predicted risk exceeded the actual rate in **all 21** states (+9.83 to +35.87 pp). ROC-AUC ranged from 0.4182 (MS) to 0.6792 (NY); **six** states (MS, OH, SC, FL, VA, IL) were below 0.5. See [`FAIRNESS_AUDIT.md`](FAIRNESS_AUDIT.md) for interpretation limits.

### By dealer
Adjusted dealer odds ratios (reference-dealer model) spanned more than an order of magnitude, and rankings were stable to the choice of reference dealer (Spearman 0.989). Larger dealers had smaller absolute prediction errors (Pearson r = -0.322). Per-dealer results under pseudonyms are in [`DEALER_LEVEL_RESULTS.md`](DEALER_LEVEL_RESULTS.md).

## 8. Not reported
The dealer-cluster bootstrap and threshold-sensitivity analyses are implemented in the code, but their numeric outputs were not preserved in the exported notebook, so no intervals are quoted here.
