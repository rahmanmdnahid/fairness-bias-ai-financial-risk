# Figures

Aggregate charts from the original analysis. Charts 22-24 label dealers only by pseudonym (Dealer A, B, ...). No chart shows a real dealer name, city or customer. Charts that did (dealer rankings, dealer coefficients, SHAP plots listing dealer and city names, dealer-ID plots) were excluded.

> Some charts were produced at earlier stages of data preparation, so a small number of values can differ slightly from the tables in `docs/EMPIRICAL_FINDINGS.md`. The tables are the authoritative figures.

## Outcome design and censoring
| File | Shows |
|---|---|
| `02_naive_charge_off_rate_by_year_shows_censoring.png` | The naive rate collapses for recent years because contracts are still open |
| `03_closure_reason_mix_by_origination_year.png` | Mix of closure outcomes by origination year |
| `04_open_vs_closed_agreements_by_year.png` | Open vs closed contracts by year |
| `05_cumulative_charge_off_timing.png` | Charge-offs are back-loaded in time |
| `10_12m_vs_24m_charge_off_rate_by_year.png` | A 12-month horizon understates risk |
| `11_early_vs_late_charge_off_share_by_year.png`, `12_early_minus_late_difference_by_year.png` | Early vs late charge-off timing |

## Temporal behavior
| File | Shows |
|---|---|
| `06_fixed_24m_charge_off_rate_train_vs_test.png` | Fixed-horizon rate by year, training vs test |
| `07_monthly_24m_charge_off_rate.png`, `09_monthly_vs_3month_rolling_rate.png` | Monthly and rolling rate |
| `08_agreements_by_origination_month.png` | Monthly sample sizes |
| `16_2024_monthly_24m_rate.png`, `17_2024_monthly_rate_by_payment_term.png` | 2024 monthly detail |

## Drivers
| File | Shows |
|---|---|
| `14_24m_rate_by_payment_terms.png`, `13_charge_off_timing_by_payment_terms.png` | Payment-term effects |
| `15_24m_rate_by_agreement_amount_group.png` | Amount groups are essentially flat |

## Calibration and groups
| File | Shows |
|---|---|
| `20_calibration_error_by_risk_decile.png` | Over-prediction grows with predicted risk |
| `21_state_level_calibration_and_discrimination.png` | Predicted vs actual rate and ROC-AUC by state |
| `01_top15_states_by_agreement_volume.png` | Portfolio concentration by state |
| `18_actual_vs_predicted_rate_by_dealer_anonymous.png` | Dealer-level calibration (in-sample, unlabeled) |
| `19_dealer_size_vs_prediction_error.png` | Smaller dealers have larger errors |
| `22_dealer_adjusted_odds_ratios_pseudonymized.png` | Highest/lowest adjusted dealer odds ratios (reference Dealer AN) |
| `23_largest_dealers_by_volume_pseudonymized.png` | Largest dealers by volume with charge-off rates |
| `24_2024_dealer_charge_off_rates_pseudonymized.png` | Top 15 dealers by 2024 charge-off rate |
