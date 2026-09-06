"""S9 cluster C1 — Squeeze internals at the daily Squeeze Ultra fire (clean-room port, features only).

Specs implemented (section 3 'Computation' of each):
  domains/technical-systems/simpler/indicators/squeeze-ultra.md        (bands, tier, histogram, tier transitions)
  domains/technical-systems/simpler/indicators/squeeze-stats-ultra.md  (sqLen / fired / completedSqLen bookkeeping)
Event and per-run bookkeeping conventions are those of S1b-v2 (research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py),
which S9 HYPOTHESIS.md section 2 inherits verbatim: L = 21 (daily), EMA = ewm(span=L, adjust=False), sigma = population
std (ddof=0), TR = max(high, close[1]) - min(low, close[1]), ATR14 = 14-bar simple mean of TR, per-ticker on dates ascending.

Daily bars only; no weekly resample is needed for this cluster. No outcome column is read anywhere in this module.

OUTPUT COLUMNS (all rows; NaN where undefined):
  c1_tier            squeeze-ultra.md s3 'Compression tier': 3 if D_1.0 <= 0, else 2 if D_1.5 <= 0, else 1 if D_2.0 <= 0,
                     else 0, where D_k = BB_up - KC_up(k), BB_up = EMA_L(close) + 2*StDev_L(close),
                     KC_up(k) = SMA_L(close) + k*EMA_L(TrueRange), L = 21. NaN during warm-up (any band undefined).
  c1_sqz_len         squeeze-stats-ultra.md s3 'Squeeze duration' sqLen: consecutive bars with inSqueeze true, 0 otherwise;
                     inSqueeze = c1_tier >= 1 (operator ruling 2026-09-04: the black dot is in squeeze; S1b-v2 s2).
  c1_tier_from       tier[1] on a fire bar (squeeze-ultra.md s3 'Tier transition events', squeezeType[1]); NaN elsewhere.
                     Fire = tier == 0 and tier[1] >= 1 and sqz_len[1] >= 3 (S9 HYPOTHESIS s2 = S1b-v2 s2).
  c1_sqz_len_at_fire squeeze-stats-ultra.md s3 completedSqLen = sqLen[1] on a fired bar; NaN elsewhere.
  c1_tier_max        max of c1_tier over the completed in-squeeze run that ends on the fire bar (the run's tightest tier,
                     squeeze-ultra.md s3 tier codes 1..3); NaN elsewhere. S1b-v2 definition, S9 s3 row C1.
  c1_n_red           number of bars with c1_tier >= 2 (Mid or High, red/orange dots; squeeze-ultra.md s3) in the completed
                     run that ends on the fire bar; NaN elsewhere. S1b-v2 definition, S9 s3 row C1.
  c1_hist_abs_atr    |hist| / ATR14, hist = LinReg_L(close - 0.5*[0.5*(Highest_L(high) + Lowest_L(low)) + EMA_L(close)])
                     (squeeze-ultra.md s3 'Momentum histogram', formula written out in multi-histogram-ultra.md s3);
                     LinReg_L = end-point of the least-squares line over the last L values. All rows.
  c1_hist_slope3_atr (hist - hist[3]) / ATR14 — the histogram slope over the last 3 bars, in ATR14 units (S9 s3 row C1).
                     All rows; NaN for the first 3 bars after the histogram becomes defined.

AMBIGUITY (minimal choices, all logged; none invents a threshold):
  1. StDev population vs sample (squeeze-ultra.md s6/s9 leaves it open): population (ddof=0), as S1b-v2 and S9 s2.
  2. EMA seed: pandas ewm(adjust=False) seeds with the first close (squeeze-ultra.md s5 warm-up note).
  3. TrueRange on the first bar of a ticker (close[1] undefined): high - low (NaN legs ignored), as S1b-v2.
  4. ATR14 is not defined in either spec; it is the S1b-v2 / S9 s4 barrier unit (14-bar simple mean of TR), used here only
     as the normaliser of the histogram features.
  5. 'Histogram slope over 3 bars' (S9 s3 row C1) is taken literally as hist_t - hist_{t-3}; squeeze-stats-ultra.md s3
     defines rising/falling legs (upStart/downStart) but no 3-bar slope, so no leg length is used.
  6. inSqueeze uses the Squeeze Ultra hybrid tiers (EMA-basis BB vs SMA-basis KC with EMA-smoothed TR), not
     squeeze-stats-ultra.md definition (a) (undisclosed built-in) or (b) (SMA-smoothed TR); squeeze-stats-ultra.md s6
     itself recommends the hybrid 'so the stats match the dots', and S9 s2 fixes the event on the hybrid.
  7. Fire-conditioned columns (tier_from, tier_max, sqz_len_at_fire, n_red) are NaN on non-fire rows; the row's own
     tier and run length are carried separately as c1_tier / c1_sqz_len. c1_tier is NaN (not -1) during warm-up.
  8. When the input frame already carries the S1b-v2 event columns (tier, sqz_len, fire, tier_from, tier_max,
     sqz_len_at_fire, n_red, mom, atr14) they are used as-is (they are the registered event table); otherwise everything
     is recomputed from OHLC by the formulas above. The --sample run cross-checks the two paths on the same tickers.

NOT COMPUTABLE from daily OHLCV (and therefore not emitted):
  - squeeze-stats-ultra.md definition (a): the platform's built-in TTM Squeeze alert plot — its band construction is
    undisclosed by the platform (spec s3, s9).
  - squeeze-stats-ultra.md chart-wide aggregates (Squeeze Count, Fired Long/Short, Ave/Longest Post Squeeze Run,
    Ave/Biggest Post Squeeze Move, Ave Rising/Falling Hist): cumulative statistics over the loaded history, and the
    run/move quantities are measured AFTER the fire — they are outcomes, not fire-bar features (spec s5; S9 hard rule 1).
  - Intraday variants (L = 13, chart aggregation < DAY): no intraday bars in the lake (S9 s0 scope).
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

L = 21                      # squeeze-ultra.md s2: 21 on daily and above
KC_K = (1.0, 1.5, 2.0)      # squeeze-ultra.md s2: High 1.0, Mid 1.5, Low 2.0
NBB = 2.0                   # squeeze-ultra.md s2: nBB
MIN_SQZ = 3                 # S9 s2 / S1b-v2 s2: fire needs >= 3 in-squeeze bars
ATR_N = 14                  # S1b-v2 barrier unit
SLOPE_BARS = 3              # S9 s3 row C1

KEY = "c1_"
COLUMNS = [KEY + c for c in ("tier", "sqz_len", "tier_from", "tier_max", "sqz_len_at_fire", "n_red",
                             "hist_abs_atr", "hist_slope3_atr")]
EVENT_COLS = ["tier", "sqz_len", "fire", "tier_from", "tier_max", "sqz_len_at_fire", "n_red", "mom", "atr14"]
OUTCOME_COLS = ("mfe_up", "mae_up", "tb", "ret5", "ret10", "ret20", "umed5", "umed10", "umed20")   # never read


# ----------------------------------------------------------------------------------------------------------------------
# primitives (spec s3)
# ----------------------------------------------------------------------------------------------------------------------
def true_range(h: pd.Series, l: pd.Series, c: pd.Series) -> pd.Series:
    """TR = max(high, close[1]) - min(low, close[1]); first bar high - low (ambiguity 3)."""
    pc = c.shift(1)
    return pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)


def linreg_endpoint(y: pd.Series, n: int) -> pd.Series:
    """End-point of the n-bar least-squares line (thinkorswim Inertia), closed form via rolling sums.
    Identical to the rolling-apply form in S1b-v2 (checked in test_spec to 1e-9)."""
    idx = np.arange(n, dtype=float)
    xm = idx.mean()
    denom = ((idx - xm) ** 2).sum()
    t = pd.Series(np.arange(len(y), dtype=float), index=y.index)
    s1 = y.rolling(n, min_periods=n).sum()
    s2 = (y * t).rolling(n, min_periods=n).sum()
    sum_ky = s2 - (t - n + 1) * s1          # sum_k k*y_k with k = 0..n-1 inside the window
    slope = (sum_ky - xm * s1) / denom
    return s1 / n + slope * (n - 1 - xm)


def _per_ticker(g: pd.DataFrame) -> pd.DataFrame:
    """All C1 quantities for one ticker, dates ascending. Returns raw (unprefixed) columns."""
    c, h, l = g["close"].astype(float), g["high"].astype(float), g["low"].astype(float)
    tr = true_range(h, l, c)
    atr14 = tr.rolling(ATR_N, min_periods=ATR_N).mean()
    # --- bands and tier, squeeze-ultra.md s3 ---
    ema = c.ewm(span=L, adjust=False).mean()
    bb_up = ema + NBB * c.rolling(L, min_periods=L).std(ddof=0)
    shift = tr.ewm(span=L, adjust=False).mean()
    sma = c.rolling(L, min_periods=L).mean()
    d10, d15, d20 = (bb_up - (sma + k * shift) for k in KC_K)
    tier = pd.Series(np.select([d10 <= 0, d15 <= 0, d20 <= 0], [3, 2, 1], default=0), index=g.index).astype(float)
    tier[bb_up.isna() | shift.isna() | sma.isna()] = np.nan
    # --- run bookkeeping, squeeze-stats-ultra.md s3 with inSqueeze = tier >= 1 ---
    on = tier >= 1
    grp = (~on).cumsum()
    sqz_len = on.groupby(grp).cumsum().where(on, 0).astype(float)
    prev_len = sqz_len.shift(1).fillna(0)
    prev_tier = tier.shift(1)
    fire = (tier == 0) & (prev_tier >= 1) & (prev_len >= MIN_SQZ)
    run_id = grp.where(on)
    tier_max = tier.where(on).groupby(run_id).cummax().shift(1)
    n_red = (tier >= 2).astype(float).where(on).groupby(run_id).cumsum().shift(1)
    # --- histogram, squeeze-ultra.md s3 / multi-histogram-ultra.md s3 ---
    don_mid = (h.rolling(L, min_periods=L).max() + l.rolling(L, min_periods=L).min()) / 2
    hist = linreg_endpoint(c - (don_mid + ema) / 2, L)
    out = pd.DataFrame({
        "tier": tier, "sqz_len": sqz_len, "fire": fire.astype(float),
        "tier_from": prev_tier.where(fire, np.nan),
        "tier_max": tier_max.where(fire, np.nan),
        "sqz_len_at_fire": prev_len.where(fire, np.nan),
        "n_red": n_red.where(fire, np.nan),
        "mom": hist, "atr14": atr14,
    }, index=g.index)
    return out


def _from_events(df: pd.DataFrame) -> pd.DataFrame:
    """Ambiguity 8: the S1b-v2 event columns are present — carry them, recomputing nothing but the slope."""
    out = pd.DataFrame(index=df.index)
    tier = df["tier"].astype(float)
    out["tier"] = tier.where(tier >= 0, np.nan)
    fire = df["fire"].astype(bool)
    out["sqz_len"] = df["sqz_len"].astype(float)
    out["fire"] = fire.astype(float)
    for cc in ("tier_from", "tier_max", "sqz_len_at_fire", "n_red"):
        out[cc] = df[cc].astype(float).where(fire, np.nan)
    out["mom"] = df["mom"].astype(float)
    out["atr14"] = df["atr14"].astype(float)
    return out


def compute(panel: pd.DataFrame) -> pd.DataFrame:
    """C1 features for every input row. Output: ['ticker','trade_date'] + COLUMNS, rows sorted by (ticker, trade_date)."""
    need = ["ticker", "trade_date", "open", "high", "low", "close", "volume"]
    use_events = all(cc in panel.columns for cc in EVENT_COLS)
    missing = [cc for cc in (["ticker", "trade_date"] if use_events else need) if cc not in panel.columns]
    if missing:
        raise ValueError(f"compute(): missing input columns {missing}")
    cols = [cc for cc in need if cc in panel.columns] + ([cc for cc in EVENT_COLS if cc not in need] if use_events else [])
    df = panel[cols].copy()
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    df = df.sort_values(["ticker", "trade_date"], kind="mergesort").reset_index(drop=True)
    parts = []
    for _, g in df.groupby("ticker", sort=False):
        r = _from_events(g) if use_events else _per_ticker(g)
        r["hist_abs_atr"] = r["mom"].abs() / r["atr14"]
        r["hist_slope3_atr"] = (r["mom"] - r["mom"].shift(SLOPE_BARS)) / r["atr14"]
        parts.append(r)
    raw = pd.concat(parts)
    raw = raw.loc[df.index]
    out = df[["ticker", "trade_date"]].copy()
    for cc in COLUMNS:
        out[cc] = raw[cc[len(KEY):]].astype(float).values
    return out


# ----------------------------------------------------------------------------------------------------------------------
# spec tests (synthetic bars; same-day logic only)
# ----------------------------------------------------------------------------------------------------------------------
def _synthetic(n: int = 400, seed: int = 0, ticker: str = "SYN") -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    vol = np.where((np.arange(n) // 60) % 2 == 0, 0.002, 0.03)     # quiet / noisy regimes so every tier boundary is crossed
    c = 100 * np.exp(np.cumsum(rng.normal(0, vol)))
    return pd.DataFrame({"ticker": ticker, "trade_date": pd.bdate_range("2020-01-01", periods=n), "open": c,
                         "high": c * (1 + vol), "low": c * (1 - vol), "close": c, "volume": 1e6})


def _linreg_apply(x: pd.Series, n: int) -> pd.Series:
    """The S1b-v2 rolling-apply form, used as an independent reference for linreg_endpoint."""
    idx = np.arange(n); xm = idx.mean(); denom = ((idx - xm) ** 2).sum()

    def f(w):
        ym = w.mean(); slope = ((idx - xm) * (w - ym)).sum() / denom
        return ym + slope * (n - 1 - xm)
    return x.rolling(n, min_periods=n).apply(f, raw=True)


def test_spec() -> list[dict]:
    T: list[dict] = []

    def rec(name, passed, negative=False):
        T.append({"name": name, "passed": bool(passed), "negative": bool(negative)})

    g = _synthetic()
    r = compute(g)
    # independent recompute of the deltas (spec s3) for the tier table
    c, h, l = g["close"], g["high"], g["low"]
    pc = c.shift(1); tr = pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)
    bb = c.ewm(span=L, adjust=False).mean() + 2 * c.rolling(L).std(ddof=0)
    sh = tr.ewm(span=L, adjust=False).mean(); sma = c.rolling(L).mean()
    d = {k: bb - (sma + k * sh) for k in KC_K}
    tier = r["c1_tier"]; ok = tier.notna()
    rec("tier: warm-up rows (< L bars) are NaN", tier.iloc[:L - 1].isna().all() and ok.iloc[L - 1:].all())
    rec("tier 3 <=> D_1.0 <= 0", ((tier == 3) == (d[1.0] <= 0))[ok].all())
    rec("tier >= 2 <=> D_1.5 <= 0", ((tier >= 2) == (d[1.5] <= 0))[ok].all())
    rec("tier >= 1 <=> D_2.0 <= 0", ((tier >= 1) == (d[2.0] <= 0))[ok].all())
    rec("tier NEG: a bar with D_2.0 > 0 is tier 0 (never a squeeze)", (tier[ok & (d[2.0] > 0)] == 0).all() and (ok & (d[2.0] > 0)).any(), True)
    rec("tier NEG: a bar with D_1.0 > 0 is never tier 3", (tier[ok & (d[1.0] > 0)] != 3).all() and (ok & (d[1.0] > 0) & (d[1.5] <= 0)).any(), True)
    rec("tier: all four codes occur on the synthetic series", set(tier.dropna().unique()) == {0, 1, 2, 3})
    # run length
    sl = r["c1_sqz_len"]; on = tier >= 1
    expect = on.groupby((~on).cumsum()).cumsum().where(on, 0).astype(float)
    rec("sqz_len equals consecutive in-squeeze count (tier >= 1)", (sl[ok] == expect[ok]).all() and (sl.max() >= 3))
    rec("sqz_len NEG: tier-0 bars carry 0", (sl[ok & (tier == 0)] == 0).all() and (ok & (tier == 0)).any(), True)
    rec("sqz_len: a black-only (tier 1) bar counts as in squeeze (operator ruling)", (sl[ok & (tier == 1)] >= 1).all() and (ok & (tier == 1)).any())
    # fire-conditioned features
    fire_rows = r["c1_tier_from"].notna()
    prev_t = tier.shift(1); prev_l = sl.shift(1)
    exp_fire = (tier == 0) & (prev_t >= 1) & (prev_l >= MIN_SQZ)
    rec("fire rows = tier 0 after >= 3 in-squeeze bars (S9 s2)", (fire_rows == exp_fire).all() and fire_rows.sum() >= 2)
    rec("tier_from = tier[1] on fire rows", (r.loc[fire_rows, "c1_tier_from"] == prev_t[fire_rows]).all())
    rec("sqz_len_at_fire = sqz_len[1] on fire rows", (r.loc[fire_rows, "c1_sqz_len_at_fire"] == prev_l[fire_rows]).all())
    rel_short = (tier == 0) & (prev_t >= 1) & (prev_l < MIN_SQZ)
    rec("fire NEG: a release after < 3 in-squeeze bars carries NaN in all four fire columns",
        rel_short.any() and r.loc[rel_short, ["c1_tier_from", "c1_tier_max", "c1_sqz_len_at_fire", "c1_n_red"]].isna().all().all(), True)
    rec("fire NEG: in-squeeze bars and plain tier-0 bars carry NaN in the fire columns",
        r.loc[~fire_rows, ["c1_tier_from", "c1_tier_max", "c1_sqz_len_at_fire", "c1_n_red"]].isna().all().all(), True)
    # tier_max / n_red against a direct per-run recount
    tm_ok = nr_ok = True; any_red0 = False; any_tmax_gt_from = False
    for i in np.where(fire_rows.values)[0]:
        j = i - 1; run = []
        while j >= 0 and tier.iloc[j] >= 1:
            run.append(tier.iloc[j]); j -= 1
        tm_ok &= r["c1_tier_max"].iloc[i] == max(run)
        nr_ok &= r["c1_n_red"].iloc[i] == sum(1 for t in run if t >= 2)
        any_red0 |= (sum(1 for t in run if t >= 2) == 0)
        any_tmax_gt_from |= (max(run) > tier.iloc[i - 1])
    rec("tier_max = max tier over the completed run", tm_ok)
    rec("n_red = count of tier >= 2 bars in the completed run", nr_ok)
    rec("tier_max >= tier_from and n_red <= sqz_len_at_fire on every fire",
        (r.loc[fire_rows, "c1_tier_max"] >= r.loc[fire_rows, "c1_tier_from"]).all()
        and (r.loc[fire_rows, "c1_n_red"] <= r.loc[fire_rows, "c1_sqz_len_at_fire"]).all())
    # deterministic black-only run: a run that was never red must have n_red 0 and tier_max 1 (negative for n_red)
    g2 = _synthetic(seed=3); r2 = compute(g2)
    f2 = r2["c1_tier_from"].notna()
    black_only = f2 & (r2["c1_tier_max"] == 1)
    if not black_only.any():
        for s in range(4, 40):
            g2 = _synthetic(seed=s); r2 = compute(g2); f2 = r2["c1_tier_from"].notna(); black_only = f2 & (r2["c1_tier_max"] == 1)
            if black_only.any():
                break
    rec("n_red NEG: a black-only run (tier_max 1) fires with n_red 0", black_only.any() and (r2.loc[black_only, "c1_n_red"] == 0).all(), True)
    rec("n_red: some run with red/orange bars fires with n_red > 0", (r.loc[fire_rows, "c1_n_red"] > 0).any() or (r2.loc[f2, "c1_n_red"] > 0).any())
    # histogram
    don = (h.rolling(L).max() + l.rolling(L).min()) / 2
    delta = c - (don + c.ewm(span=L, adjust=False).mean()) / 2
    ref = _linreg_apply(delta, L)
    atr = tr.rolling(ATR_N).mean()
    mine = linreg_endpoint(delta, L)
    rec("hist: closed-form LinReg_21 end-point == rolling OLS reference (|diff| < 1e-9)", np.nanmax(np.abs(mine - ref)) < 1e-9)
    w = delta.iloc[100:121].values
    pf = np.polyval(np.polyfit(np.arange(L), w, 1), L - 1)
    rec("hist: matches np.polyfit end-point on one window", abs(mine.iloc[120] - pf) < 1e-9)
    rec("hist_abs_atr == |hist| / ATR14", np.allclose(r["c1_hist_abs_atr"], (ref.abs() / atr), equal_nan=True))
    f0 = int(ref.notna().values.argmax())          # first defined histogram bar: 2L-2 (L-bar Donchian/EMA warm-up, then L values)
    rec("hist: first defined bar is 2L-2 = 40 (warm-up of the reference, then L values for the regression)", f0 == 2 * L - 2)
    rec("hist_abs_atr NEG: never negative, NaN before the histogram is defined, defined from bar 2L-2",
        (r["c1_hist_abs_atr"].dropna() >= 0).all() and r["c1_hist_abs_atr"].iloc[:f0].isna().all() and pd.notna(r["c1_hist_abs_atr"].iloc[f0]), True)
    rec("hist_slope3_atr == (hist - hist[3]) / ATR14", np.allclose(r["c1_hist_slope3_atr"], (ref - ref.shift(3)) / atr, equal_nan=True))
    rec("hist_slope3 NEG: first 3 bars after hist is defined are NaN, the 4th is not",
        r["c1_hist_slope3_atr"].iloc[f0:f0 + 3].isna().all() and pd.notna(r["c1_hist_slope3_atr"].iloc[f0 + 3]), True)
    # a linear-trend histogram: slope over 3 bars has the sign of the trend; a falling one is negative (negative case)
    n = 120; up = pd.DataFrame({"ticker": "UP", "trade_date": pd.bdate_range("2021-01-01", periods=n), "close": 100 + 0.5 * np.arange(n) ** 1.5 / 10})
    up["open"] = up["close"]; up["high"] = up["close"] + 0.5; up["low"] = up["close"] - 0.5; up["volume"] = 1.0
    ru = compute(up); dn = up.copy(); dn["close"] = 200 - up["close"] + 100; dn["open"] = dn["close"]; dn["high"] = dn["close"] + 0.5; dn["low"] = dn["close"] - 0.5
    rd = compute(dn)
    rec("hist_slope3: accelerating up-trend -> positive slope on the last bar", ru["c1_hist_slope3_atr"].iloc[-1] > 0)
    rec("hist_slope3 NEG: the mirrored down-trend -> negative slope on the last bar", rd["c1_hist_slope3_atr"].iloc[-1] < 0, True)
    # no look-ahead: appending future bars must not change earlier rows
    r_short = compute(g.iloc[:300]); r_full = compute(g)
    same = np.allclose(r_short[COLUMNS].values, r_full[COLUMNS].iloc[:300].values, equal_nan=True)
    rec("no look-ahead: rows 0..299 identical with and without the 100 future bars", same)
    r_short2 = compute(g.iloc[:150])
    rec("no look-ahead: rows 0..149 identical with and without the 250 future bars", np.allclose(r_short2[COLUMNS].values, r_full[COLUMNS].iloc[:150].values, equal_nan=True))
    # multi-ticker independence and ordering
    g3 = pd.concat([_synthetic(seed=5, ticker="B"), g], ignore_index=True).sample(frac=1, random_state=1)
    r3 = compute(g3)
    rec("multi-ticker: output sorted by (ticker, trade_date) with one row per input row",
        len(r3) == len(g3) and (r3["ticker"].values[:400] == "B").all() and r3["trade_date"].iloc[400:].is_monotonic_increasing)
    rec("multi-ticker: ticker SYN identical whether computed alone or with another ticker (shuffled input)",
        np.allclose(r3[r3["ticker"] == "SYN"][COLUMNS].values, r_full[COLUMNS].values, equal_nan=True))
    # events-column path (ambiguity 8): the registered columns are carried, not recomputed
    ev = g.copy()
    ev["tier"] = r["c1_tier"].fillna(-1).astype("int8"); ev["sqz_len"] = r["c1_sqz_len"]; ev["fire"] = fire_rows
    for cc in ("tier_from", "tier_max", "sqz_len_at_fire", "n_red"):
        ev[cc] = r["c1_" + cc]
    ev["mom"] = mine; ev["atr14"] = atr
    r_ev = compute(ev)
    rec("events path: given the S1b-v2 columns, output equals the recompute path", np.allclose(r_ev[COLUMNS].values, r[COLUMNS].values, equal_nan=True))
    ev2 = ev.copy(); ev2.loc[ev2["fire"], "n_red"] = 99.0
    rec("events path NEG: a changed events value is carried (not silently recomputed)", (compute(ev2).loc[fire_rows.values, "c1_n_red"] == 99.0).all(), True)
    rec("no outcome column is referenced by the module source",
        not any(oc in Path(__file__).read_text().replace("OUTCOME_COLS = (", "").split("# never read")[1] for oc in ("mfe_up", "ret10", "umed10", '"tb"')))
    return T


# ----------------------------------------------------------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------------------------------------------------------
def _sample(n: int, seed: int = 7) -> None:
    root = Path(__file__).resolve().parents[4]
    ppath = root / "lake" / "s1_panel_v1" / "panel.parquet"
    epath = root / "lake" / "s1_panel_v1" / "s1b2_events.parquet"
    tick = pd.read_parquet(ppath, columns=["ticker"])["ticker"].unique()
    rng = np.random.default_rng(seed)
    keep = rng.choice(np.sort(tick), size=n, replace=False)
    panel = pd.read_parquet(ppath, columns=["ticker", "trade_date", "open", "high", "low", "close", "volume"],
                            filters=[("ticker", "in", list(keep))])
    t0 = time.time(); out = compute(panel); dt = time.time() - t0
    print(f"sample: {n} tickers (seed {seed}), rows={len(out):,}, runtime={dt:.1f}s ({dt / len(out) * 4_528_291 / 60:.1f} min projected for the full panel)")
    print(f"{'column':22s} {'nonmiss':>8s} {'min':>12s} {'median':>12s} {'max':>12s}")
    for cc in COLUMNS:
        s = out[cc]
        print(f"{cc:22s} {s.notna().mean():8.4f} {s.min():12.4f} {s.median():12.4f} {s.max():12.4f}")
    print(f"fire rows (c1_tier_from non-missing): {int(out['c1_tier_from'].notna().sum()):,}")
    if epath.exists():   # cross-check the recompute path against the registered event table — feature columns only
        ev = pd.read_parquet(epath, columns=["ticker", "trade_date"] + EVENT_COLS, filters=[("ticker", "in", list(keep))])
        ev_out = compute(ev)
        m = out.merge(ev_out, on=["ticker", "trade_date"], suffixes=("", "_ev"))
        print(f"cross-check vs s1b2_events.parquet on {len(m):,} rows:")
        for cc in COLUMNS:
            a, b = m[cc].values, m[cc + "_ev"].values
            both = ~np.isnan(a) & ~np.isnan(b)
            tol = 1e-4 * np.maximum(1.0, np.abs(a[both])) if cc.startswith("c1_hist") else 0.0
            agree = (np.isnan(a) == np.isnan(b)).mean()
            close = (np.abs(a[both] - b[both]) <= (tol + 1e-6)).mean() if both.any() else float("nan")
            print(f"  {cc:22s} missingness-agreement={agree:.6f} value-agreement={close:.6f}")


if __name__ == "__main__":
    if "--sample" in sys.argv:
        _sample(int(sys.argv[sys.argv.index("--sample") + 1]))
    else:
        tests = test_spec()
        for t in tests:
            print(f"{'PASS' if t['passed'] else 'FAIL'}  {'[neg] ' if t['negative'] else '      '}{t['name']}")
        npass = sum(t["passed"] for t in tests); nneg = sum(t["negative"] for t in tests)
        print(f"{npass}/{len(tests)} passed, {len(tests) - npass} failed, {nneg} negative cases")
        sys.exit(0 if npass == len(tests) else 1)
