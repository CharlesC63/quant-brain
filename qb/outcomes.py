"""qb.outcomes — the statistics every registry evaluation reports: three cluster units, PSR, DSR, PBO by CSCV.

Nothing here knows what a strategy is. It takes a daily net-return series (or a matrix of candidate series) and
returns numbers. The conventions are the record's: cluster bootstrap of the mean at entry-date (iid), ISO-week and
calendar-month units, never iid alone; Sharpe annualised by sqrt(252); PSR and DSR per Bailey–López de Prado (2014);
PBO by combinatorially symmetric cross-validation (Bailey et al. 2016).
"""
from __future__ import annotations

from itertools import combinations

import numpy as np
import pandas as pd
from scipy.stats import kurtosis, norm, skew


def cluster_ci(x: np.ndarray, groups: np.ndarray, n_boot: int = 2000, seed: int = 7) -> tuple[float, float, float]:
    g = pd.factorize(groups)[0]; s = np.bincount(g, weights=x); n = np.bincount(g).astype(float); G = len(s)
    rng = np.random.default_rng(seed); draws = rng.integers(0, G, size=(n_boot, G))
    means = s[draws].sum(1) / n[draws].sum(1)
    lo, hi = np.percentile(means, [2.5, 97.5]); p = 2 * min((means <= 0).mean(), (means >= 0).mean())
    return float(lo), float(hi), float(p)


def three_units(net: pd.Series) -> dict:
    d = pd.to_datetime(net.index); x = net.values
    return {"day": cluster_ci(x, np.arange(len(x))), "week": cluster_ci(x, d.strftime("%G-%V").values), "month": cluster_ci(x, d.strftime("%Y-%m").values)}


def ann_sr(x: np.ndarray) -> float:
    return float(x.mean() / max(x.std(ddof=1), 1e-12) * np.sqrt(252.0))


def max_dd(x: np.ndarray) -> float:
    c = np.cumsum(x); return float((c - np.maximum.accumulate(c)).min())


def psr(x: np.ndarray, sr_star: float = 0.0) -> float:
    """Probabilistic Sharpe ratio of a per-observation series against sr_star (per observation)."""
    sr = float(x.mean() / max(x.std(ddof=1), 1e-12)); T = len(x)
    g3 = float(skew(x)); g4 = float(kurtosis(x, fisher=False))
    den = np.sqrt(max(1e-12, 1 - g3 * sr + (g4 - 1) / 4 * sr ** 2))
    return float(norm.cdf((sr - sr_star) * np.sqrt(T - 1) / den))


def dsr_threshold(n_trials: int, var_sr: float) -> float:
    g = 0.5772156649
    if n_trials <= 1: return 0.0
    return float(np.sqrt(max(var_sr, 0.0)) * ((1 - g) * norm.ppf(1 - 1 / n_trials) + g * norm.ppf(1 - 1 / (n_trials * np.e))))


def dsr(x: np.ndarray, n_trials: int, var_sr: float) -> float:
    return psr(x, dsr_threshold(n_trials, var_sr))


def pbo_cscv(M: np.ndarray, S: int = 16) -> float:
    """Probability of backtest overfitting. M: T × N matrix of candidate returns (columns = trials). Splits the rows
    into S blocks, and over every half/half combination ranks the in-sample winner out of sample; PBO = share of
    combinations where that winner is below the OOS median. Requires N >= 2 and T >= S."""
    T, N = M.shape
    if N < 2 or T < S: return float("nan")
    blocks = np.array_split(np.arange(T), S); lam = []
    for comb in combinations(range(S), S // 2):
        ins = np.concatenate([blocks[i] for i in comb]); oos = np.concatenate([blocks[i] for i in range(S) if i not in comb])
        sr_in = M[ins].mean(0) / (M[ins].std(0, ddof=1) + 1e-12); sr_out = M[oos].mean(0) / (M[oos].std(0, ddof=1) + 1e-12)
        best = int(np.argmax(sr_in)); rank = (sr_out < sr_out[best]).sum() / (N - 1)
        w = min(max(rank, 1e-6), 1 - 1e-6); lam.append(np.log(w / (1 - w)))
    lam = np.array(lam); return float((lam <= 0).mean())


def summarize(net: pd.Series) -> dict:
    x = net.values; d = pd.to_datetime(net.index)
    yrs = pd.Series(x, index=d.year).groupby(level=0).sum()
    ci = three_units(net)
    return {"n": len(x), "mean_bp": float(x.mean() * 1e4), "sd_bp": float(x.std(ddof=1) * 1e4), "sr_ann": ann_sr(x), "max_dd": max_dd(x),
            "hit": float((x > 0).mean()), "years_pos": f"{int((yrs > 0).sum())}/{len(yrs)}", "years_pos_share": float((yrs > 0).mean()),
            "ci_day_bp": [ci["day"][0] * 1e4, ci["day"][1] * 1e4], "ci_week_bp": [ci["week"][0] * 1e4, ci["week"][1] * 1e4],
            "ci_month_bp": [ci["month"][0] * 1e4, ci["month"][1] * 1e4], "p_month": ci["month"][2],
            "excl0_all_units": bool(min(ci["day"][0], ci["week"][0], ci["month"][0]) > 0), "psr0": psr(x), "skew": float(skew(x)), "kurt": float(kurtosis(x, fisher=False))}
