"""Reusable, data-agnostic helpers for fixed-horizon risk modeling and group-level auditing.

Nothing in this module depends on any particular organization or dataset. It expects a
pandas DataFrame of contract-level records with an origination date, an optional closed
date, and a closure-reason code.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency
from sklearn.compose import ColumnTransformer
from sklearn.inspection import permutation_importance
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, brier_score_loss, log_loss,
                             roc_auc_score)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


# --------------------------------------------------------------------------- outcome
def build_fixed_horizon_target(df, cutoff, horizon_months=24, charge_off_code=9,
                               date_col="Agreement Date", closed_col="Closed Date",
                               reason_col="Closed Reason", target_col="Charge_Off_24M"):
    """Build a fixed-horizon binary target with a maturity filter.

    Only contracts whose full horizon ends on or before ``cutoff`` are kept, so every
    row has been observed for the same length of time. Charge-offs whose closed date
    precedes the origination date are treated as invalid and dropped.

    target = 1  charge-off closed on/after origination and within the horizon
    target = 0  any other observed outcome (still open, other closure, late charge-off)
    """
    out = df.copy()
    out["Horizon End Date"] = out[date_col] + pd.DateOffset(months=horizon_months)
    out = out[out["Horizon End Date"] <= pd.Timestamp(cutoff)].copy()

    is_co = out[reason_col] == charge_off_code
    invalid = is_co & (out[closed_col] < out[date_col])
    n_invalid = int(invalid.sum())
    out = out[~invalid].copy()

    is_co = out[reason_col] == charge_off_code
    out[target_col] = (is_co & (out[closed_col] >= out[date_col])
                       & (out[closed_col] <= out["Horizon End Date"])).astype(int)
    out.attrs["n_invalid_chargeoffs_dropped"] = n_invalid
    return out


def chronological_split(df, date_col="Agreement Date", train_end_year=2022):
    """Train on origination years <= train_end_year, test on later years."""
    year = df[date_col].dt.year
    return df[year <= train_end_year].copy(), df[year > train_end_year].copy()


# --------------------------------------------------------------------------- model
def make_pipeline(num_features, cat_features, class_weight="balanced", C=1.0, seed=42):
    pre = ColumnTransformer([
        ("num", StandardScaler(), list(num_features)),
        ("cat", OneHotEncoder(handle_unknown="ignore"), list(cat_features)),
    ])
    clf = LogisticRegression(max_iter=2000, class_weight=class_weight, C=C,
                             random_state=seed)
    return Pipeline([("prep", pre), ("clf", clf)])


# --------------------------------------------------------------------------- metrics
def ranking_metrics(y, p):
    return {"ROC_AUC": roc_auc_score(y, p), "Average_Precision": average_precision_score(y, p)}


def probability_metrics(y, p):
    p = np.clip(np.asarray(p, dtype=float), 1e-6, 1 - 1e-6)
    return {"Brier_Score": brier_score_loss(y, p), "Log_Loss": log_loss(y, p)}


def prevalence_baseline(y_train, n):
    """Constant-probability benchmark: always predict the historical training prevalence."""
    return np.full(n, float(np.mean(y_train)))


def decile_calibration(y, p, n_bins=10):
    d = pd.DataFrame({"y": np.asarray(y), "p": np.asarray(p)})
    d["Risk_Decile"] = pd.qcut(d["p"].rank(method="first"), n_bins, labels=range(1, n_bins + 1))
    t = d.groupby("Risk_Decile", observed=True).agg(
        Agreements=("y", "size"), Predicted_Rate=("p", "mean"), Actual_Rate=("y", "mean")
    ).reset_index()
    t["Calibration_Error_pp"] = (t["Predicted_Rate"] - t["Actual_Rate"]) * 100
    return t


def fit_calibrators(p_cal, y_cal):
    """Platt scaling (1-D logistic) and isotonic regression fit on a held-out period."""
    p_cal = np.asarray(p_cal).reshape(-1, 1)
    platt = LogisticRegression(max_iter=1000).fit(p_cal, y_cal)
    iso = IsotonicRegression(out_of_bounds="clip").fit(p_cal.ravel(), y_cal)
    return (lambda p: platt.predict_proba(np.asarray(p).reshape(-1, 1))[:, 1]), iso.predict


# --------------------------------------------------------------------------- groups
def group_metrics(y, p, groups, min_n=100):
    """Per-group performance and calibration bias (groups with < min_n rows are omitted)."""
    d = pd.DataFrame({"y": np.asarray(y), "p": np.asarray(p), "g": np.asarray(groups)})
    rows = []
    for g, s in d.groupby("g"):
        if len(s) < min_n:
            continue
        both = s["y"].nunique() == 2
        pp = np.clip(s["p"], 1e-6, 1 - 1e-6)
        rows.append({
            "Group": g, "Agreements": len(s),
            "Actual_Rate": s["y"].mean(), "Predicted_Risk": s["p"].mean(),
            "Bias_pp": (s["p"].mean() - s["y"].mean()) * 100,
            "ROC_AUC": roc_auc_score(s["y"], s["p"]) if both else np.nan,
            "Average_Precision": average_precision_score(s["y"], s["p"]) if both else np.nan,
            "Brier_Score": brier_score_loss(s["y"], pp),
        })
    return pd.DataFrame(rows).sort_values("Agreements", ascending=False).reset_index(drop=True)


def group_error_rates(y, y_pred, groups, min_n=100):
    """Group TPR / FPR / selection rate at a fixed decision threshold."""
    d = pd.DataFrame({"y": np.asarray(y), "yhat": np.asarray(y_pred), "g": np.asarray(groups)})
    rows = []
    for g, s in d.groupby("g"):
        if len(s) < min_n:
            continue
        pos, neg = (s["y"] == 1).sum(), (s["y"] == 0).sum()
        rows.append({
            "Group": g, "Agreements": len(s), "Positives": int(pos), "Negatives": int(neg),
            "TPR": ((s["yhat"] == 1) & (s["y"] == 1)).sum() / pos if pos else np.nan,
            "FPR": ((s["yhat"] == 1) & (s["y"] == 0)).sum() / neg if neg else np.nan,
            "Selection_Rate": s["yhat"].mean(),
        })
    return pd.DataFrame(rows)


def cramers_v(table):
    """Cramer's V for a contingency table (rows = groups, cols = outcome classes)."""
    table = np.asarray(table)
    chi2 = chi2_contingency(table, correction=False)[0]
    k = min(table.shape) - 1
    return float(np.sqrt(chi2 / (table.sum() * k))) if k > 0 and table.sum() > 0 else np.nan


def rate_heterogeneity(y, y_pred, groups, kind="FPR", min_n=100):
    """Chi-square test and Cramer's V for whether TPR (or FPR) differs across groups."""
    d = pd.DataFrame({"y": np.asarray(y), "yhat": np.asarray(y_pred), "g": np.asarray(groups)})
    d = d[d["y"] == (1 if kind == "TPR" else 0)]
    d = d[d.groupby("g")["g"].transform("size") >= min_n]
    tab = pd.crosstab(d["g"], d["yhat"])
    if tab.shape[0] < 2 or tab.shape[1] < 2:
        return {"chi2": np.nan, "p_value": np.nan, "cramers_v": np.nan, "groups": tab.shape[0]}
    chi2, p, dof, _ = chi2_contingency(tab, correction=False)
    return {"chi2": chi2, "p_value": p, "dof": dof, "cramers_v": cramers_v(tab),
            "groups": tab.shape[0]}


# --------------------------------------------------------------------------- explanation
def permutation_table(model, X, y, scoring="roc_auc", n_repeats=10, seed=42):
    r = permutation_importance(model, X, y, scoring=scoring, n_repeats=n_repeats,
                               random_state=seed)
    return (pd.DataFrame({"Feature": X.columns, "Importance_Mean": r.importances_mean,
                          "Importance_Std": r.importances_std})
            .sort_values("Importance_Mean", ascending=False).reset_index(drop=True))


def ablation_table(train, test, target, num_features, cat_features, drop_sets, seed=42):
    """Refit the model with feature groups removed and compare out-of-time performance."""
    rows = []
    for name, drop in drop_sets.items():
        num = [c for c in num_features if c not in drop]
        cat = [c for c in cat_features if c not in drop]
        m = make_pipeline(num, cat, seed=seed).fit(train[num + cat], train[target])
        p = m.predict_proba(test[num + cat])[:, 1]
        rows.append({"Model": name, "Features": len(num) + len(cat),
                     **ranking_metrics(test[target], p), **probability_metrics(test[target], p)})
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------- uncertainty
def cluster_bootstrap_auc(y, p, clusters, n_boot=500, seed=42):
    """Percentile CI for ROC-AUC, resampling whole clusters (e.g. dealers) with replacement."""
    rng = np.random.default_rng(seed)
    y, p, clusters = np.asarray(y), np.asarray(p), np.asarray(clusters)
    idx = {c: np.where(clusters == c)[0] for c in np.unique(clusters)}
    keys = list(idx)
    out = []
    for _ in range(n_boot):
        pick = rng.choice(len(keys), size=len(keys), replace=True)
        ii = np.concatenate([idx[keys[k]] for k in pick])
        if len(np.unique(y[ii])) == 2:
            out.append(roc_auc_score(y[ii], p[ii]))
    out = np.array(out)
    return {"auc_mean": out.mean(), "ci_low": np.percentile(out, 2.5),
            "ci_high": np.percentile(out, 97.5), "n_valid_resamples": len(out)}


def threshold_sensitivity(y, p, thresholds=(0.2, 0.3, 0.4, 0.5, 0.6)):
    y, p = np.asarray(y), np.asarray(p)
    rows = []
    for t in thresholds:
        yhat = (p >= t).astype(int)
        tp = ((yhat == 1) & (y == 1)).sum(); fp = ((yhat == 1) & (y == 0)).sum()
        fn = ((yhat == 0) & (y == 1)).sum(); tn = ((yhat == 0) & (y == 0)).sum()
        rows.append({"Threshold": t, "Selection_Rate": yhat.mean(),
                     "TPR": tp / max(tp + fn, 1), "FPR": fp / max(fp + tn, 1),
                     "Precision": tp / max(tp + fp, 1)})
    return pd.DataFrame(rows)
