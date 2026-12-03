# Dealer-level results (pseudonymized)

> **Pseudonym note.** The source company is referred to throughout this repository as **Company X**. Real dealer names are replaced with labels **Dealer A, Dealer B, ...**, assigned in order of agreement volume (Dealer A is the largest in this listing). The same label always refers to the same dealer across every table and chart. Two entries in the dealer field were internal accounts rather than dealers and are labeled **Non-dealer account 1 / 2**. States are shown as in the original. Dealer IDs and city names are not shown. All numbers are unchanged from the original analysis.

The adjusted dealer model estimated one effect per dealer. The notebook's printed output covers the **48 dealers** below (the adjusted model contained 62 dealers). Tables here use the fixed 24-month outcome (maturity-filtered).

## 1. Dealers in the printed output
Odds ratios are **adjusted odds ratios from the logistic model relative to the reference dealer** (the model's default reference category, **Dealer AN**, a small dealer with a very high charge-off rate; see section 3). A dash means the notebook output did not print an odds ratio for that dealer.

| Dealer | Agreements | Charge-offs | Charge-off rate | Adjusted odds ratio |
|---|---:|---:|---:|---:|
| Dealer A | 3,072 | 551 | 17.94% | - |
| Dealer B | 2,443 | 562 | 23.00% | - |
| Dealer C | 2,033 | 176 | 8.66% | 0.529 |
| Dealer D | 1,933 | 521 | 26.95% | - |
| Dealer E | 1,672 | 360 | 21.53% | - |
| Dealer F | 1,672 | 394 | 23.56% | 1.527 |
| Dealer G | 1,553 | 201 | 12.94% | 0.530 |
| Dealer H | 1,546 | 423 | 27.36% | - |
| Dealer I | 1,312 | 386 | 29.42% | - |
| Dealer J | 515 | 166 | 32.23% | 1.321 |
| Dealer K | 494 | 91 | 18.42% | - |
| Dealer L | 485 | 101 | 20.82% | - |
| Non-dealer account 1 | 434 | 0 | 0.00% | 0.057 |
| Dealer M | 406 | 133 | 32.76% | 1.404 |
| Non-dealer account 2 | 404 | 28 | 6.93% | 0.335 |
| Dealer N | 376 | 136 | 36.17% | - |
| Dealer O | 367 | 188 | 51.23% | - |
| Dealer P | 345 | 69 | 20.00% | 0.510 |
| Dealer Q | 333 | 58 | 17.42% | 1.817 |
| Dealer R | 329 | 58 | 17.63% | 0.456 |
| Dealer S | 310 | 184 | 59.35% | 1.681 |
| Dealer T | 306 | 124 | 40.52% | 1.781 |
| Dealer U | 300 | 22 | 7.33% | 0.390 |
| Dealer V | 277 | 66 | 23.83% | - |
| Dealer W | 271 | 88 | 32.47% | 2.257 |
| Dealer X | 236 | 56 | 23.73% | - |
| Dealer Y | 235 | 51 | 21.70% | - |
| Dealer Z | 225 | 25 | 11.11% | 0.218 |
| Dealer AA | 215 | 52 | 24.19% | - |
| Dealer AB | 206 | 48 | 23.30% | 0.467 |
| Dealer AC | 202 | 56 | 27.72% | 0.572 |
| Dealer AD | 200 | 56 | 28.00% | 1.718 |
| Dealer AE | 197 | 117 | 59.39% | 3.031 |
| Dealer AF | 173 | 16 | 9.25% | 0.480 |
| Dealer AG | 167 | 50 | 29.94% | 1.456 |
| Dealer AH | 167 | 17 | 10.18% | 0.332 |
| Dealer AI | 162 | 40 | 24.69% | - |
| Dealer AJ | 159 | 94 | 59.12% | 1.620 |
| Dealer AK | 158 | 70 | 44.30% | 1.320 |
| Dealer AL | 153 | 24 | 15.69% | 0.562 |
| Dealer AM | 138 | 33 | 23.91% | 0.548 |
| Dealer AN | 137 | 87 | 63.50% | - |
| Dealer AO | 132 | 43 | 32.58% | - |
| Dealer AP | 119 | 52 | 43.70% | 1.784 |
| Dealer AQ | 118 | 7 | 5.93% | 0.450 |
| Dealer AR | 115 | 32 | 27.83% | 3.225 |
| Dealer AS | 115 | 50 | 43.48% | - |
| Dealer AT | 111 | 38 | 34.23% | 2.244 |

## 2. Highest and lowest adjusted odds ratios
**Highest 15**

| Dealer | Adjusted OR | Agreements | Charge-off rate |
|---|---:|---:|---:|
| Dealer AR | 3.225 | 115 | 27.83% |
| Dealer AE | 3.031 | 197 | 59.39% |
| Dealer W | 2.257 | 271 | 32.47% |
| Dealer AT | 2.244 | 111 | 34.23% |
| Dealer Q | 1.817 | 333 | 17.42% |
| Dealer AP | 1.784 | 119 | 43.70% |
| Dealer T | 1.781 | 306 | 40.52% |
| Dealer AD | 1.718 | 200 | 28.00% |
| Dealer S | 1.681 | 310 | 59.35% |
| Dealer AJ | 1.620 | 159 | 59.12% |
| Dealer F | 1.527 | 1,672 | 23.56% |
| Dealer AG | 1.456 | 167 | 29.94% |
| Dealer M | 1.404 | 406 | 32.76% |
| Dealer J | 1.321 | 515 | 32.23% |
| Dealer AK | 1.320 | 158 | 44.30% |

**Lowest 15**

| Dealer | Adjusted OR | Agreements | Charge-off rate |
|---|---:|---:|---:|
| Non-dealer account 1 | 0.057 | 434 | 0.00% |
| Dealer Z | 0.218 | 225 | 11.11% |
| Dealer AH | 0.332 | 167 | 10.18% |
| Non-dealer account 2 | 0.335 | 404 | 6.93% |
| Dealer U | 0.390 | 300 | 7.33% |
| Dealer AQ | 0.450 | 118 | 5.93% |
| Dealer R | 0.456 | 329 | 17.63% |
| Dealer AB | 0.467 | 206 | 23.30% |
| Dealer AF | 0.480 | 173 | 9.25% |
| Dealer P | 0.510 | 345 | 20.00% |
| Dealer C | 0.529 | 2,033 | 8.66% |
| Dealer G | 0.530 | 1,553 | 12.94% |
| Dealer AM | 0.548 | 138 | 23.91% |
| Dealer AL | 0.562 | 153 | 15.69% |
| Dealer AC | 0.572 | 202 | 27.72% |

Adjusted odds ratios range from 0.057 to 3.225, a spread of more than an order of magnitude. Several of the lowest are internal accounts or very small dealers; many of the highest are dealers with fewer than 300 agreements, so these ratios are imprecise (see the sample-size caveat below).

![Adjusted dealer odds ratios](../figures/22_dealer_adjusted_odds_ratios_pseudonymized.png)

## 3. Why the reference dealer was changed
The default reference was **Dealer AN** (137 agreements, 63.50% charged off, far above the portfolio's 24.15%), which makes every other ratio look low. The model was refit with **Dealer F** (1,672 agreements, 23.56%, closest to the portfolio rate) as the reference. The two sets of dealer odds ratios agree closely (**Spearman rank correlation 0.989**), so dealer rankings are robust to the reference choice, but individual magnitudes shift.

| Dealer | Agreements | Actual rate | Avg. prediction, original reference | Avg. prediction, alternative reference |
|---|---:|---:|---:|---:|
| Dealer AN | 137 | 63.50% | 44.50% | 63.13% |
| Dealer F | 1,672 | 23.56% | 23.55% | 22.14% |

## 3a. Largest dealers
![Largest dealers by volume](../figures/23_largest_dealers_by_volume_pseudonymized.png)

## 4. Highest-charge-off dealers among 2024 originations
Top 15 dealers by 24-month charge-off rate, 2024 originations. Small samples; interpret with care.

| Rank | Dealer | Charge-off rate | Agreements |
|---:|---|---:|---:|
| 1 | Dealer AU | 25.64% | 39 |
| 2 | Dealer AV | 16.67% | 30 |
| 3 | Dealer AW | 16.67% | 48 |
| 4 | Dealer AA | 15.79% | 57 |
| 5 | Dealer AX | 15.62% | 32 |
| 6 | Dealer N | 13.16% | 38 |
| 7 | Dealer AD | 12.96% | 54 |
| 8 | Dealer AY | 11.84% | 76 |
| 9 | Dealer AZ | 11.59% | 69 |
| 10 | Dealer G | 10.93% | 878 |
| 11 | Dealer AR | 10.81% | 37 |
| 12 | Dealer BA | 10.26% | 39 |
| 13 | Dealer BB | 9.84% | 61 |
| 14 | Dealer K | 9.49% | 274 |
| 15 | Dealer H | 9.33% | 611 |

![2024 dealer charge-off rates](../figures/24_2024_dealer_charge_off_rates_pseudonymized.png)

## 5. In-sample dealer prediction errors
When one effect per dealer is fit (full one-hot model), average predicted risk reproduces each dealer's own rate almost exactly **in-sample**. The 15 largest absolute errors were all about 1 percentage point or less:

| Dealer | Agreements | Actual rate | Avg. predicted | Error (pp) |
|---|---:|---:|---:|---:|
| Dealer AR | 115 | 27.83% | 26.76% | -1.06 |
| Dealer AN | 137 | 63.50% | 62.60% | -0.91 |
| Dealer AS | 115 | 43.48% | 42.61% | -0.87 |
| Dealer AH | 167 | 10.18% | 11.01% | +0.83 |
| Dealer AT | 111 | 34.23% | 33.45% | -0.79 |
| Non-dealer account 1 | 434 | 0.00% | 0.68% | +0.68 |
| Dealer AJ | 159 | 59.12% | 58.49% | -0.62 |
| Dealer AM | 138 | 23.91% | 24.48% | +0.57 |
| Non-dealer account 2 | 404 | 6.93% | 7.41% | +0.48 |
| Dealer Z | 225 | 11.11% | 11.53% | +0.42 |
| Dealer T | 306 | 40.52% | 40.11% | -0.41 |
| Dealer AO | 132 | 32.58% | 32.22% | -0.36 |
| Dealer O | 367 | 51.23% | 50.94% | -0.29 |
| Dealer AQ | 118 | 5.93% | 6.22% | +0.29 |
| Dealer U | 300 | 7.33% | 7.62% | +0.28 |

This is **not** out-of-time performance: it shows only that dealer fixed effects can describe past dealer behavior. Out-of-time results (dealers new in the test period, state-level bias) are in [`EMPIRICAL_FINDINGS.md`](EMPIRICAL_FINDINGS.md).

## 6. Prediction error by dealer size (anonymous)
| Dealer size | Dealers | Agreements | Average absolute error (pp) | Maximum error (pp) | Agreement-weighted error (pp) |
|---|---:|---:|---:|---:|---:|
| Small | 36 | 6,078 | 0.2836 | 1.0612 | 0.2528 |
| Medium | 17 | 6,018 | 0.2012 | 0.6791 | 0.2111 |
| Large | 1 | 515 | 0.0588 | 0.0588 | 0.0588 |
| Very large | 9 | 17,236 | 0.0390 | 0.0890 | 0.0383 |

Smaller dealers have larger errors; the Pearson correlation between dealer size and absolute prediction error was **-0.322**.

## Caveats
- Dealers with few agreements have wide uncertainty; 95% confidence intervals for dealer rates were computed in the notebook and are wide for small dealers.
- Dealer differences are descriptive. They can reflect customer mix, device mix, local conditions, onboarding practices, or data entry, none of which the model sees. They are not evidence about any dealer's conduct.
- The archive notebook refers to the original default reference dealer as "Reference Dealer A" (= **Dealer AN**) and the alternative reference as "Reference Dealer B" (= **Dealer F**).
