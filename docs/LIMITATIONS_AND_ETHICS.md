# Limitations and ethical boundaries

## Limitations
1. **Observational, single portfolio.** Results describe one historical portfolio and may not generalize.
2. **No protected attributes.** Race/ethnicity, gender and age were unavailable. State and dealer are contextual business variables, not measurements of any protected class, so they cannot support demographic-fairness claims.
3. **Simplified estimand.** Other closure types are treated as non-events; no competing-risks or survival model was fit.
4. **Strong temporal shift.** Charge-off prevalence fell sharply between training and test periods, and about a fifth of test records came from unseen dealers. Part of the poor probability quality is a consequence of that shift.
5. **Class weighting.** The primary models use balanced class weights, which help ranking but inflate predicted probabilities. This likely contributes to the systematic over-prediction; calibration experiments were included for this reason.
6. **Limited feature set.** Only origination-time contract attributes were used (no payment behavior, credit data, or collections information).
7. **Small groups.** Group and dealer rates are unstable when counts are small; minimum-size rules were used but do not remove the noise.
8. **Threshold choice.** The 0.50 threshold used for error-rate diagnostics is arbitrary.
9. **Reproducibility.** Source data are confidential, so the empirical results cannot be independently reproduced from this repository.

## Ethical boundaries
- The model is **not** recommended for customer-facing or automated decisions.
- Group differences are **not** evidence of unlawful or unfair treatment, and they are not causal.
- Findings about specific dealers or states should be treated as prompts for investigation, not conclusions about those businesses or regions.
- Customer-level data and identifiers were never published, and the source organization is not named.
- Using location or business-context variables in real credit decisions can create fair-lending risk even when protected attributes are absent, and would need legal and compliance review.
