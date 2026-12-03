"""Generate a fully synthetic contract-level dataset with the same *structure* as the
confidential data used in the original study. Every value is randomly generated; nothing
here is derived from real records, and results from it are illustrative only.

The generator deliberately builds in the features the workflow is meant to handle:
right-censoring (recent contracts are still open), a drifting charge-off rate over time,
payment-term effects, and group (state / dealer) differences in risk.
"""
import numpy as np
import pandas as pd

STATES = ["AA", "BB", "CC", "DD", "EE", "FF", "GG", "HH", "JJ", "KK", "LL", "MM"]  # placeholders


def generate_synthetic_agreements(n=24000, seed=7, cutoff="2026-09-30"):
    rng = np.random.default_rng(seed)
    cutoff = pd.Timestamp(cutoff)
    start = pd.Timestamp("2018-06-01")

    # volume grows over time
    span = (cutoff - start).days
    days = (rng.beta(2.2, 1.3, n) * span).astype(int)
    date = start + pd.to_timedelta(days, unit="D")
    year = date.year.values

    # dealers: a heavy-tailed size distribution, each dealer tied to one state and a start date
    n_dealers = 70
    w = rng.pareto(1.6, n_dealers) + 1
    dealer_state = rng.choice(STATES, n_dealers, p=np.linspace(2, 1, len(STATES)) / np.linspace(2, 1, len(STATES)).sum())
    dealer_start = start + pd.to_timedelta(rng.integers(0, int(span * 0.8), n_dealers), unit="D")
    dealer_eff = rng.normal(0, 0.45, n_dealers)
    state_eff = dict(zip(STATES, rng.normal(0, 0.35, len(STATES))))
    d_idx = np.empty(n, dtype=int)
    for i in range(n):
        ok = np.where(dealer_start <= date[i])[0]
        pr = w[ok] / w[ok].sum()
        d_idx[i] = rng.choice(ok, p=pr)
    dealer = np.array([f"Dealer {j + 1:03d}" for j in d_idx])
    dealer_id = np.array([f"D{j + 1:03d}" for j in d_idx])
    state = dealer_state[d_idx]

    terms = rng.choice(["W", "B", "M", "S"], n, p=[0.40, 0.45, 0.08, 0.07])
    cost = np.round(np.exp(rng.normal(6.35, 0.55, n)), 2)
    factor = np.full(n, 2.2)
    amount = np.round(cost * factor, 2)

    # latent 24-month charge-off probability with a hump around 2021-2023
    year_eff = {2018: 0.1, 2019: -0.5, 2020: -0.6, 2021: 0.2, 2022: 0.5, 2023: 0.2, 2024: -0.5,
                2025: -0.5, 2026: -0.5}
    term_eff = {"W": 0.15, "B": 0.05, "M": -0.1, "S": -0.25}
    logit = (-1.35 + dealer_eff[d_idx] + np.array([state_eff[s] for s in state])
             + np.array([year_eff[y] for y in year]) + np.array([term_eff[t] for t in terms])
             + rng.normal(0, 0.25, n))
    p_co = 1 / (1 + np.exp(-logit))

    outcome = np.where(rng.random(n) < p_co, "CO", "other")
    other_kind = rng.choice(["BUYOUT", "RETURN", "FULL", "OPEN_END"], n, p=[0.30, 0.22, 0.30, 0.18])
    months = np.where(outcome == "CO", np.clip(rng.gamma(4.0, 3.6, n), 1, 40),
                      np.where(other_kind == "BUYOUT", rng.uniform(3, 20, n),
                      np.where(other_kind == "RETURN", rng.uniform(1, 18, n),
                      np.where(other_kind == "FULL", rng.uniform(12, 24, n), 400))))
    closed = date + pd.to_timedelta((months * 30.4).astype(int), unit="D")
    reason = np.where(outcome == "CO", 9, np.select(
        [other_kind == "BUYOUT", other_kind == "RETURN", other_kind == "FULL"], [10, 2, 3], default=np.nan))

    is_open = (closed > cutoff) | np.isnan(reason)          # right-censoring
    closed = pd.Series(closed).where(~is_open, pd.NaT)
    reason = np.where(is_open, np.nan, reason)

    # a tiny share of corrupted records (closed date before origination) to exercise validation
    bad = rng.random(n) < 0.004
    closed = closed.where(~(bad & ~is_open), pd.Series(date) - pd.to_timedelta(rng.integers(5, 60, n), unit="D"))

    df = pd.DataFrame({
        "Account #": np.arange(1, n + 1), "Agreement #": np.arange(10001, 10001 + n),
        "Agreement Date": pd.Series(date).dt.normalize(), "Open?": np.where(is_open, "Y", "N"),
        "Closed Date": pd.Series(closed).dt.normalize(), "Closed Reason": reason,
        "Payment Terms": terms, "Agreement Amount": amount, "Original Cost": cost,
        "Factor": factor, "State": state, "Dealer Name": dealer, "Dealer ID": dealer_id,
    }).sort_values("Agreement Date").reset_index(drop=True)
    return df
