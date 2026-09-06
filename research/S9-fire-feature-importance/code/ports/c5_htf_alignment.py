"""S9 cluster C5 — higher-timeframe alignment (HYPOTHESIS.md §3, row C5). Clean-room port; features only, no outcomes.

Specs implemented (domains/technical-systems/simpler/indicators/):
  * multi-squeeze-ultra.md  §3  — weekly slot of the Squeeze Ultra tier / ideal classifier, L = 21 (aP = WEEK ≥ DAY)
  * squeeze-ultra.md        §3  — the band / tier block the multi study copies (tier logic replicated exactly as
                                   research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py does it: EMA = ewm(span=L,
                                   adjust=False); sigma = population std (ddof=0); TR = max(high, close[1]) − min(low, close[1]);
                                   tier = np.select([Δ1.0 ≤ 0, Δ1.5 ≤ 0, Δ2.0 ≤ 0], [3, 2, 1], 0); warm-up undefined)
  * multi-histogram-ultra.md §3 — weekly slot of the TTM momentum histogram state (sign × slope), L = 21
  * squeeze-rotation.md     §3.1–3.3 — per-slot 20-bar histogram, four-state code, aggregate counts (daily + weekly slots)
  * trend-rotation.md       §3.1, 3.2, 3.4 — per-slot EMA3 − EMA10 oscillator (Reg) and its 200-bar z-score (SD),
                                   rising / falling flags, aggregate counts (daily + weekly slots)

Slots. The rotation studies carry six aggregations (defaults 1…10 min); this study's lake is daily bars, so the only
slots that can be built honestly are DAILY (the chart aggregation) and WEEKLY (resampled from completed daily bars).
Every "sum" below is therefore over TWO slots (range 0…2 / −2…0), never "6 of 6".

Weekly bars and availability (task rule 2). Per ticker, a week = the Monday…Friday block keyed by its Friday
(trade_date + (4 − weekday) days). Weekly OHLC = first open / max high / min low / last close of the ticker's daily
rows in that week. The weekly bar CLOSES on the ticker's last daily row of the week (Friday, or Thursday before a
Friday holiday — 17 such weeks in the panel). A weekly value becomes available on that closing day (inclusive) and
stays constant until the next week closes; before that day the prior completed week's value applies. The ticker's
FINAL week is complete only if its last row is a Friday; otherwise it is the partial current week and is never used.
Mapping daily ← weekly is searchsorted(close_dates, trade_date, side='right') − 1, i.e. strictly ≤ semantics.

OUTPUT COLUMNS (all prefixed c5_; NaN where undefined; booleans 0/1 floats):

  Weekly Squeeze Ultra (multi-squeeze-ultra.md §3, L = 21 on weekly bars C_H, H_H, L_H):
    BB_up = EMA_21(C_H) + 2.0·StDev_21(C_H) (ddof=0);  shift = EMA_21(TR_H);  KC_up(k) = SMA_21(C_H) + k·shift;
    Δ_k = BB_up − KC_up(k), k ∈ {1.0, 1.5, 2.0}.
    c5_w_tier        : 3 if Δ_1.0 ≤ 0; 2 if Δ_1.5 ≤ 0; 1 if Δ_2.0 ≤ 0; else 0 (priority order; squeeze-ultra.md §3 / s1b2_fire.py).
                       NaN while BB_up, shift or SMA_21 is undefined (< 21 weekly bars).
    c5_w_ideal_bull  : isBullish ∧ isSlopingUp ∧ Δ_1.0 ≥ 0 ∧ Δ_1.5 ≤ 0, with isBullish = EMA8 > EMA13 > EMA21 of C_H and
                       isSlopingUp = EMA13 > EMA13[1] ∧ EMA21 > EMA21[1] ([1] = previous WEEKLY bar). showType = Both (default).
    c5_w_ideal_bear  : isBearish ∧ isSlopingDown ∧ Δ_1.0 ≥ 0 ∧ Δ_1.5 ≤ 0, isBearish = EMA8 < EMA13 < EMA21 ∧ C_H ≤ SMA50(C_H);
                       isSlopingDown = EMA13 < EMA13[1] ∧ EMA21 < EMA21[1]. NaN while SMA50 (50 weekly bars) is undefined.
    c5_w_state       : multi-squeeze-ultra.md §3 state code, priority 4 = ideal long, 5 = ideal short, 3 = High (Δ_1.0 ≤ 0),
                       2 = Mid (Δ_1.5 ≤ 0), 1 = Low (Δ_2.0 ≤ 0), 0 = none. NaN while any input above is undefined.

  Weekly momentum histogram (multi-histogram-ultra.md §3, L = 21 on weekly bars):
    DM = ½(Highest_21(H_H) + Lowest_21(L_H));  R = ½(DM + EMA_21(C_H));  hist = LinReg_21(C_H − R) (OLS end-point, Inertia).
    c5_w_hist_state  : 3 if hist > 0 ∧ hist > hist[1]; 2 if hist > 0 ∧ hist < hist[1]; 1 if hist < 0 ∧ hist < hist[1]; else 0.
                       NaN while hist or hist[1] is undefined (see AMBIGUITY 4).

  Squeeze Rotation (squeeze-rotation.md §3.1–3.3; length 20 fixed on EVERY slot, no per-timeframe scaling):
    hEst_k = LinRegValue(c − (½(Highest(h,20) + Lowest(l,20)) + EMA(c,20))/2, 20) in slot k's bar-space.
    c5_sr_d_state    : daily slot, §3.2: 3 if hEst > 0 ∧ hEst > hEst[1]; 2 if hEst > 0 otherwise; 1 if hEst < 0 ∧ hEst < hEst[1];
                       else 0 (negative-flat / negative-rising / exactly zero). NaN in warm-up.
    c5_sr_w_state    : weekly slot, same code ([1] = previous weekly bar).
    c5_sr_sumP       : §3.3, zeroLineFilter = NO (default): number of slots with state ∈ {3, 0}  (0…2).
    c5_sr_sumN       : −(number of slots with state ∈ {1, 2})  (−2…0).
    c5_sr_sumPF      : §3.3 with zeroLineFilter = YES: number of slots with state 3.
    c5_sr_sumNF      : −(number of slots with state 1).
                       All four sums NaN while either slot's state is undefined (AMBIGUITY 5).

  Trend Rotation, Reg variant (trend-rotation.md §3.1, §3.4; averageType EXPONENTIAL, fast 3, slow 10, price close):
    Value_k = EMA_3(close@slot k) − EMA_10(close@slot k).
    c5_tr_d_dir      : daily slot: +1 if Value > Value[1] (rising); −1 if Value < Value[1] (falling); 0 if equal. NaN on the first bar.
    c5_tr_w_dir      : weekly slot, same.
    c5_tr_sumP       : §3.4 base Reg: number of slots rising (0…2).   c5_tr_sumN : −(number of slots falling) (−2…0).
                       NaN while either slot's flag is undefined.
  Trend Rotation, SD variant (trend-rotation.md §3.2, §3.4; standardDeviationLength 200 bars of the slot's aggregation):
    Z_k = (Value_k − SMA_200(Value_k)) / StDev_200(Value_k) (ddof=0).
    c5_trsd_d_r      : daily slot: +1 if Z > Z[1] else −1 (no neutral state: flat counts as falling). NaN while Z or Z[1] undefined.
    c5_trsd_w_r      : weekly slot, same (200 weekly bars ≈ 3.9 years of warm-up: defined from ~2020-05 for names present since 2016).
    c5_trsd_sumP     : number of slots with r = +1 (0…2).   c5_trsd_sumN : −(number with r = −1) (−2…0). NaN while either slot undefined.

AMBIGUITY (minimal choices, recorded rather than guessed silently):
  1. StDev divisor: the specs leave thinkorswim's StDev population/sample open (squeeze-ultra.md §9, trend-rotation.md §9).
     Population (ddof=0) throughout, the S1b-v2 logged choice, so the weekly tier is the same classifier as the daily one.
  2. Weekly bar completion is per ticker (the ticker's own last row of the week closes the bar); a ticker's final week is
     complete only if that row is a Friday. Consequence: a Thursday-before-holiday row at the very END of the input is treated
     as partial (prior week applies) although with later data present the same row would close the week — the conservative side.
  3. The ideal flags use the multi-squeeze-ultra.md §3 form (Δ_1.0 ≥ 0 ∧ Δ_1.5 ≤ 0), not the single-TF `tier == 2` form
     (squeeze-ultra.md §3); the spec itself notes the two differ only at Δ_1.0 exactly 0 (measure zero). C5's named spec wins.
  4. Warm-up is NaN, not the spec's display value: multi-histogram-ultra.md §3 says a NaN histogram "shows yellow" (state 0) and
     trend-rotation.md §3.2 says a NaN z-score "counts as falling" (−1). A feature table must keep undefined distinguishable
     from measured (output contract), so those bars are NaN here and the sums are NaN whenever a slot is undefined.
  5. Sums with an undefined slot: the specs say disabled/NaN slots "count as 0" (squeeze-rotation.md §3.3). Both slots are
     enabled here, so a NaN slot only ever means warm-up; the sum is NaN rather than a fabricated "0 slots agree".
  6. Ideal flags where the tier is defined but SMA50 is not (weekly bars 21…49): c5_w_ideal_bear and c5_w_state are NaN
     (thinkorswim would evaluate the NaN comparison as false and print the raw tier); c5_w_ideal_bull is defined.
  7. Bars are UNADJUSTED closes (panel convention, same as S1b-v2): a split appears as a jump inside every window that
     straddles it, on both the daily and the weekly slot. Not corrected — the spec is applied to the bars as stored.
  8. Trend Rotation SD: StDev_200 = 0 (constant oscillator) gives an undefined z → NaN, not ±inf.

NOT COMPUTABLE from daily OHLCV (and therefore not emitted):
  * The four intraday slots of Multi-Squeeze Ultra / Multi-Histogram Ultra (15 min, 1 h, 4 h defaults) and the "2 Days"
    slot — no intraday bars for single names in the lake; a 2-day aggregation has no defined session anchor in thinkorswim
    that can be reproduced from daily rows without the platform's bar-count convention, so it is not attempted.
  * The six 1…10-minute default slots of Squeeze Rotation / Trend Rotation — intraday.
  * The bar-alignment gate b_k, the Signals arrows / bubbles / alerts and the cross / turn events (squeeze-rotation.md §3.4–3.5,
    trend-rotation.md §3.3): per-slot Signals-study objects, outside the "states and sums" this port was asked for; the
    cross/turn events ARE computable from these series and can be added by amendment.
  * Label text, icons and colors (cosmetic).
  * The daily slot of Multi-Squeeze Ultra / Multi-Histogram Ultra is NOT emitted here: on a daily chart it is the chart's own
    Squeeze Ultra tier / histogram, already carried by cluster C1 (`tier`, `mom` in s1b2_events.parquet) — one signal, one name.

Usage:
    ~/.venvs/quant-brain-py311/bin/python research/S9-fire-feature-importance/code/ports/c5_htf_alignment.py             # test_spec
    ~/.venvs/quant-brain-py311/bin/python research/S9-fire-feature-importance/code/ports/c5_htf_alignment.py --sample 40  # panel sample
No outcome column (mfe_up, mae_up, tb, ret*, umed*) is read anywhere in this module.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

CLUSTER = "c5"
L_ULTRA = 21          # Squeeze Ultra / Multi-Histogram Ultra length for aP ≥ DAY (weekly slot)
L_ROT = 20            # Squeeze Rotation histogram length, every slot
KC_K = (1.0, 1.5, 2.0)
BB_N = 2.0
TR_FAST, TR_SLOW, TR_SD = 3, 10, 200

COLUMNS: list[str] = [
    "c5_w_tier", "c5_w_ideal_bull", "c5_w_ideal_bear", "c5_w_state",
    "c5_w_hist_state",
    "c5_sr_d_state", "c5_sr_w_state", "c5_sr_sumP", "c5_sr_sumN", "c5_sr_sumPF", "c5_sr_sumNF",
    "c5_tr_d_dir", "c5_tr_w_dir", "c5_tr_sumP", "c5_tr_sumN",
    "c5_trsd_d_r", "c5_trsd_w_r", "c5_trsd_sumP", "c5_trsd_sumN",
]
_WEEKLY_COLS = ["c5_w_tier", "c5_w_ideal_bull", "c5_w_ideal_bear", "c5_w_state", "c5_w_hist_state",
                "c5_sr_w_state", "c5_tr_w_dir", "c5_trsd_w_r"]
_DAILY_COLS = ["c5_sr_d_state", "c5_tr_d_dir", "c5_trsd_d_r"]
PANEL = Path(__file__).resolve().parents[4] / "lake" / "s1_panel_v1" / "panel.parquet"


# ----------------------------------------------------------------------------------------------------------------------
# primitives (identical conventions to s1b2_fire.py)
# ----------------------------------------------------------------------------------------------------------------------
def _ema(x: pd.Series, span: int) -> pd.Series:
    return x.ewm(span=span, adjust=False).mean()


def _tr(h: pd.Series, l: pd.Series, c: pd.Series) -> pd.Series:
    """TrueRange = max(high, close[1]) − min(low, close[1]); first bar = high − low (s1b2_fire._tr form)."""
    pc = c.shift(1)
    return pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)


def _linreg_endpoint(y: np.ndarray, n: int) -> np.ndarray:
    """End-point of the n-bar OLS line (thinkorswim Inertia / LinRegValue) as a fixed-weight FIR filter.
    Algebraically identical to s1b2_fire._linreg_last (ym + slope·(n−1−xm)); NaN for the first n−1 bars and wherever the
    window holds a NaN."""
    y = np.asarray(y, dtype=float)
    out = np.full(len(y), np.nan)
    if len(y) < n:
        return out
    idx = np.arange(n, dtype=float)
    xm = idx.mean()
    denom = ((idx - xm) ** 2).sum()
    w = 1.0 / n + (idx - xm) * (n - 1 - xm) / denom
    out[n - 1:] = np.convolve(y, w[::-1], mode="valid")
    return out


def _ttm_hist(h: pd.Series, l: pd.Series, c: pd.Series, n: int) -> pd.Series:
    """multi-histogram-ultra.md §3 / squeeze-rotation.md §3.1: LinReg_n(close − ½(½(Highest_n(high) + Lowest_n(low)) + EMA_n(close)))."""
    dm = (h.rolling(n).max() + l.rolling(n).min()) / 2.0
    r = (dm + _ema(c, n)) / 2.0
    return pd.Series(_linreg_endpoint((c - r).values, n), index=c.index)


def _hist_state(hist: pd.Series) -> pd.Series:
    """squeeze-rotation.md §3.2 four-state code (used for the Squeeze Rotation slots).
    3: >0 & rising; 2: >0 & not rising; 1: <0 & falling; 0: otherwise. NaN while hist or hist[1] undefined (AMBIGUITY 4)."""
    prev = hist.shift(1)
    st = np.select([(hist > 0) & (hist > prev), hist > 0, (hist < 0) & (hist < prev)], [3.0, 2.0, 1.0], default=0.0)
    st = pd.Series(st, index=hist.index)
    st[hist.isna() | prev.isna()] = np.nan
    return st


def _hist_state_strict(hist: pd.Series) -> pd.Series:
    """multi-histogram-ultra.md §3 STRICT form (used for c5_w_hist_state): 3: >0 & hist > hist[1]; 2: >0 & hist < hist[1];
    1: <0 & hist < hist[1]; 0 otherwise — so a positive-and-exactly-flat bar is 0, not 2 (fixed 2026-09-06 after the spec
    verifier found the shared rotation form applied here; 0 of 88,167 weekly bars on a 200-ticker sample are positive-flat,
    so no panel value changed). NaN while hist or hist[1] undefined."""
    prev = hist.shift(1)
    st = np.select([(hist > 0) & (hist > prev), (hist > 0) & (hist < prev), (hist < 0) & (hist < prev)], [3.0, 2.0, 1.0], default=0.0)
    st = pd.Series(st, index=hist.index)
    st[hist.isna() | prev.isna()] = np.nan
    return st


def _squeeze_ultra_weekly(o: pd.Series, h: pd.Series, l: pd.Series, c: pd.Series) -> pd.DataFrame:
    """multi-squeeze-ultra.md §3 on one slot's bars (here weekly), L = 21; tier as s1b2_fire.py."""
    L = L_ULTRA
    tr = _tr(h, l, c)
    ema = _ema(c, L)
    bb_up = ema + BB_N * c.rolling(L).std(ddof=0)
    shift = _ema(tr, L)
    sma = c.rolling(L).mean()
    d10, d15, d20 = (bb_up - (sma + k * shift) for k in KC_K)
    tier = pd.Series(np.select([d10 <= 0, d15 <= 0, d20 <= 0], [3.0, 2.0, 1.0], default=0.0), index=c.index)
    undefined = bb_up.isna() | shift.isna() | sma.isna()
    tier[undefined] = np.nan
    e8, e13, e21 = (_ema(c, s) for s in (8, 13, 21))
    sma50 = c.rolling(50).mean()
    is_bull = (e8 > e13) & (e13 > e21)
    slope_up = (e13 > e13.shift(1)) & (e21 > e21.shift(1))
    is_bear = (e8 < e13) & (e13 < e21) & (c <= sma50)
    slope_dn = (e13 < e13.shift(1)) & (e21 < e21.shift(1))
    band_ok = (d10 >= 0) & (d15 <= 0)
    ideal_bull = (is_bull & slope_up & band_ok).astype(float)
    ideal_bear = (is_bear & slope_dn & band_ok).astype(float)
    ideal_bull[undefined | e13.shift(1).isna()] = np.nan
    ideal_bear[undefined | e13.shift(1).isna() | sma50.isna()] = np.nan
    state = pd.Series(np.select([ideal_bull == 1, ideal_bear == 1, d10 <= 0, d15 <= 0, d20 <= 0], [4.0, 5.0, 3.0, 2.0, 1.0], default=0.0), index=c.index)
    state[ideal_bull.isna() | ideal_bear.isna()] = np.nan
    return pd.DataFrame({"c5_w_tier": tier, "c5_w_ideal_bull": ideal_bull, "c5_w_ideal_bear": ideal_bear, "c5_w_state": state})


def _trend_rotation(c: pd.Series) -> tuple[pd.Series, pd.Series]:
    """trend-rotation.md §3.1 (Reg) and §3.2 (SD) on one slot's closes. Returns (dir_reg ∈ {+1, 0, −1}, r_sd ∈ {+1, −1})."""
    v = _ema(c, TR_FAST) - _ema(c, TR_SLOW)
    pv = v.shift(1)
    d = pd.Series(np.where(v > pv, 1.0, np.where(v < pv, -1.0, 0.0)), index=c.index)
    d[pv.isna()] = np.nan
    sd = v.rolling(TR_SD).std(ddof=0)
    z = (v - v.rolling(TR_SD).mean()) / sd.where(sd > 0)
    pz = z.shift(1)
    r = pd.Series(np.where(z > pz, 1.0, -1.0), index=c.index)
    r[z.isna() | pz.isna()] = np.nan
    return d, r


def _sum_pair(a: pd.Series, b: pd.Series, pos: set, neg: set) -> tuple[pd.Series, pd.Series]:
    """(#slots with value ∈ pos, −#slots with value ∈ neg) over the two slots; NaN if either slot is NaN (AMBIGUITY 5)."""
    und = a.isna() | b.isna()
    p = a.isin(pos).astype(float) + b.isin(pos).astype(float)
    n = 0.0 - (a.isin(neg).astype(float) + b.isin(neg).astype(float))   # 0.0 − x, so an empty count is +0.0 not −0.0
    p[und] = np.nan
    n[und] = np.nan
    return p, n


# ----------------------------------------------------------------------------------------------------------------------
# weekly bars
# ----------------------------------------------------------------------------------------------------------------------
def weekly_bars(g: pd.DataFrame) -> pd.DataFrame:
    """Completed weekly bars for one ticker (rows sorted by trade_date). Columns: week_end (Friday key), close_date (the daily
    row that closed the bar), open, high, low, close, volume. The final week is kept only if its last row is a Friday."""
    d = g["trade_date"]
    wk = d + pd.to_timedelta(4 - d.dt.weekday, unit="D")
    w = g.groupby(wk.values, sort=True).agg(close_date=("trade_date", "last"), open=("open", "first"), high=("high", "max"),
                                           low=("low", "min"), close=("close", "last"), volume=("volume", "sum"))
    w.index.name = "week_end"
    w = w.reset_index()
    if len(w) and w["close_date"].iloc[-1].weekday() != 4:
        w = w.iloc[:-1]
    return w.reset_index(drop=True)


def _weekly_features(w: pd.DataFrame) -> pd.DataFrame:
    o, h, l, c = w["open"], w["high"], w["low"], w["close"]
    out = _squeeze_ultra_weekly(o, h, l, c)
    out["c5_w_hist_state"] = _hist_state_strict(_ttm_hist(h, l, c, L_ULTRA))
    out["c5_sr_w_state"] = _hist_state(_ttm_hist(h, l, c, L_ROT))
    out["c5_tr_w_dir"], out["c5_trsd_w_r"] = _trend_rotation(c)
    return out


def _daily_features(g: pd.DataFrame) -> pd.DataFrame:
    h, l, c = g["high"], g["low"], g["close"]
    out = pd.DataFrame(index=g.index)
    out["c5_sr_d_state"] = _hist_state(_ttm_hist(h, l, c, L_ROT))
    out["c5_tr_d_dir"], out["c5_trsd_d_r"] = _trend_rotation(c)
    return out


def per_ticker(g: pd.DataFrame) -> pd.DataFrame:
    """All C5 columns for one ticker. g must be sorted ascending by trade_date with a clean RangeIndex."""
    daily = _daily_features(g)
    w = weekly_bars(g)
    wf = _weekly_features(w) if len(w) else pd.DataFrame(columns=_WEEKLY_COLS)
    # availability: the latest completed week whose closing row is ≤ this row's date (inclusive on the closing day)
    pos = np.searchsorted(w["close_date"].values.astype("datetime64[ns]"), g["trade_date"].values.astype("datetime64[ns]"), side="right") - 1
    res = pd.DataFrame({"ticker": g["ticker"].values, "trade_date": g["trade_date"].values})
    for col in _WEEKLY_COLS:
        vals = wf[col].values.astype(float) if len(wf) else np.array([], dtype=float)
        res[col] = np.where(pos >= 0, vals[np.clip(pos, 0, None)] if len(vals) else np.nan, np.nan)
    for col in _DAILY_COLS:
        res[col] = daily[col].values
    res["c5_sr_sumP"], res["c5_sr_sumN"] = _sum_pair(res["c5_sr_d_state"], res["c5_sr_w_state"], {3.0, 0.0}, {1.0, 2.0})
    res["c5_sr_sumPF"], res["c5_sr_sumNF"] = _sum_pair(res["c5_sr_d_state"], res["c5_sr_w_state"], {3.0}, {1.0})
    res["c5_tr_sumP"], res["c5_tr_sumN"] = _sum_pair(res["c5_tr_d_dir"], res["c5_tr_w_dir"], {1.0}, {-1.0})
    res["c5_trsd_sumP"], res["c5_trsd_sumN"] = _sum_pair(res["c5_trsd_d_r"], res["c5_trsd_w_r"], {1.0}, {-1.0})
    return res[["ticker", "trade_date"] + COLUMNS]


def compute(panel: pd.DataFrame) -> pd.DataFrame:
    need = ["ticker", "trade_date", "open", "high", "low", "close", "volume"]
    p = panel[need].copy()
    p["trade_date"] = pd.to_datetime(p["trade_date"])
    p = p.sort_values(["ticker", "trade_date"], kind="mergesort").reset_index(drop=True)
    parts = [per_ticker(g.reset_index(drop=True)) for _, g in p.groupby("ticker", sort=False)]
    out = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=["ticker", "trade_date"] + COLUMNS)
    out[COLUMNS] = out[COLUMNS].astype("float32")
    return out


# ----------------------------------------------------------------------------------------------------------------------
# test_spec — synthetic bars, one negative case per indicator, no-look-ahead
# ----------------------------------------------------------------------------------------------------------------------
def _synthetic(n: int = 1400, seed: int = 3, ticker: str = "SYN") -> pd.DataFrame:
    """Regime-switching random walk with a drifting trend so the weekly bands cross every tier boundary and both
    ideal directions occur. Business days from 2018-01-01 (Monday); a few Fridays removed to make holiday-Thursday weeks."""
    rng = np.random.default_rng(seed)
    t = np.arange(n)
    vol = np.where((t // 90) % 2 == 0, 0.003, 0.025)
    drift = 0.0015 * np.sign(np.sin(t / 120.0))
    c = 100 * np.exp(np.cumsum(drift + rng.normal(0, vol)))
    dates = pd.bdate_range("2018-01-01", periods=n)
    g = pd.DataFrame({"ticker": ticker, "trade_date": dates, "open": c * (1 + rng.normal(0, vol / 2)), "close": c, "volume": 1e6})
    g["high"] = np.maximum(g["open"], g["close"]) * (1 + np.abs(rng.normal(0, vol)))
    g["low"] = np.minimum(g["open"], g["close"]) * (1 - np.abs(rng.normal(0, vol)))
    drop = dates[(dates.weekday == 4)][::37]        # some Fridays missing → Thursday closes the week
    return g[~g["trade_date"].isin(drop)].reset_index(drop=True)


def _polyfit_endpoint(y: np.ndarray, n: int) -> np.ndarray:
    out = np.full(len(y), np.nan)
    for i in range(n - 1, len(y)):
        wdw = y[i - n + 1:i + 1]
        if np.isnan(wdw).any():
            continue
        a, b = np.polyfit(np.arange(n), wdw, 1)
        out[i] = b + a * (n - 1)
    return out


def _same(a: pd.DataFrame, b: pd.DataFrame, cols) -> bool:
    for col in cols:
        x, y = a[col].values.astype(float), b[col].values.astype(float)
        if not np.array_equal(np.isnan(x), np.isnan(y)):
            return False
        m = ~np.isnan(x)
        if not np.allclose(x[m], y[m], atol=1e-9, rtol=0):
            return False
    return True


def test_spec() -> list[dict]:
    T: list[dict] = []

    def rec(name, passed, negative=False):
        T.append({"name": name, "passed": bool(passed), "negative": negative})

    g = _synthetic()
    full = compute(g)
    assert len(full) == len(g) and (full["trade_date"].values == g["trade_date"].values).all()
    w = weekly_bars(g)
    wf = _weekly_features(w)

    # ---- weekly bar construction ------------------------------------------------------------------------------------
    d = g["trade_date"]
    wk = d + pd.to_timedelta(4 - d.dt.weekday, unit="D")
    chk = g.groupby(wk.values)
    rec("weekly_bar_ohlc: first open / max high / min low / last close per Friday-keyed week",
        np.allclose(w["high"].values, chk["high"].max().values[:len(w)]) and np.allclose(w["low"].values, chk["low"].min().values[:len(w)])
        and np.allclose(w["close"].values, chk["close"].last().values[:len(w)]) and np.allclose(w["open"].values, chk["open"].first().values[:len(w)]))
    rec("weekly_bar_keys: every week_end is a Friday and close_date ≤ week_end", (w["week_end"].dt.weekday == 4).all() and (w["close_date"] <= w["week_end"]).all())
    thursday_weeks = w[w["close_date"].dt.weekday == 3]
    rec("weekly_bar_holiday: a week whose last row is Thursday closes on that Thursday (Friday-holiday weeks exist in synthetic)", len(thursday_weeks) > 0)
    # partial final week: cut the daily data on a Wednesday → that week must not appear in weekly_bars
    cut_wed = g[g["trade_date"].dt.weekday == 2]["trade_date"].iloc[-3]
    w_cut = weekly_bars(g[g["trade_date"] <= cut_wed].reset_index(drop=True))
    rec("weekly_bar_partial (negative): the current week ending on a non-Friday row is NOT a completed bar",
        w_cut["close_date"].max() < cut_wed and w_cut["close_date"].max().weekday() in (3, 4), negative=True)

    # ---- availability rule -------------------------------------------------------------------------------------------
    m = full.merge(g[["trade_date"]], on="trade_date")
    wk_of = (m["trade_date"] + pd.to_timedelta(4 - m["trade_date"].dt.weekday, unit="D"))
    close_of = w.set_index("week_end")["close_date"]
    is_close_day = m["trade_date"].values == close_of.reindex(wk_of.values).values
    exp_week = np.where(is_close_day, wk_of.values, (wk_of - pd.Timedelta(days=7)).values)   # previous Friday key; may need ≤ lookup
    # expected value: latest completed week with close_date ≤ trade_date — brute force by pandas
    wc = w.set_index("close_date")["c5_w_tier"] if "c5_w_tier" in w else None
    wf_idx = wf.set_index(w["close_date"].values)
    exp_tier = [wf_idx["c5_w_tier"].loc[:dt].iloc[-1] if (wf_idx.index <= dt).any() else np.nan for dt in m["trade_date"]]
    rec("availability_rule: weekly value on each daily row = latest week whose closing row ≤ that date (inclusive)",
        _same(pd.DataFrame({"x": exp_tier}), pd.DataFrame({"x": full["c5_w_tier"].values}), ["x"]))
    # on the closing day the value is the completed week's own; the day before it is the PRIOR week's (negative for look-ahead)
    cd = w["close_date"].iloc[60]
    i_cd = int(np.where(g["trade_date"] == cd)[0][0])
    rec("availability_closing_day: weekly hist state on the closing row equals that week's bar value",
        full.loc[i_cd, "c5_w_hist_state"] == wf.loc[60, "c5_w_hist_state"] or (np.isnan(wf.loc[60, "c5_w_hist_state"]) and np.isnan(full.loc[i_cd, "c5_w_hist_state"])))
    # Negative for look-ahead, review fix 2026-09-06: the old form compared one fixed pair of weekly bars (59 vs 60) that happened
    # to be identical in every weekly column, so a leak of the forming week passed it. Now: every completed week j whose bar
    # DIFFERS from bar j−1 in at least one weekly column is a discriminating case; on every daily row of week j before its
    # closing row, all weekly columns must equal bar j−1 (the prior completed week) and must NOT equal bar j (the forming week).
    wa = wf[_WEEKLY_COLS].values.astype(float)
    close_dates = w["close_date"].values.astype("datetime64[ns]")
    dates = g["trade_date"].values.astype("datetime64[ns]")
    fa = full[_WEEKLY_COLS].values.astype(float)

    def _row_eq(x, y):          # elementwise equality with NaN == NaN
        return (x == y) | (np.isnan(x) & np.isnan(y))

    disc_weeks = [j for j in range(1, len(w)) if not _row_eq(wa[j], wa[j - 1]).all()]
    n_rows_checked, prior_ok, forming_rejected = 0, True, True
    for j in disc_weeks:
        rows = np.where((dates > close_dates[j - 1]) & (dates < close_dates[j]))[0]     # week j's rows before its close
        for i in rows:
            n_rows_checked += 1
            prior_ok &= bool(_row_eq(fa[i], wa[j - 1]).all())
            forming_rejected &= not bool(_row_eq(fa[i], wa[j]).all())
    rec("availability_prior_week (negative): on every pre-close row of each of the "
        f"{len(disc_weeks)} weeks whose bar differs from the prior bar ({n_rows_checked} rows), all weekly columns equal the PRIOR "
        "completed week's bar and differ from the forming week's bar",
        len(disc_weeks) >= 50 and n_rows_checked >= 200 and prior_ok and forming_rejected, negative=True)
    # leak-injection self-check: map each row to the week that will close at-or-after it (side='left' = the forming week) and
    # confirm that this leaked mapping changes the weekly columns on many rows and would be rejected by the assertion above
    pos_leak = np.searchsorted(close_dates, dates, side="left")
    leak_ok = pos_leak < len(w)
    fa_leak = np.where(leak_ok[:, None], wa[np.clip(pos_leak, 0, len(w) - 1)], np.nan)
    n_leak_rows = int((~_row_eq(fa_leak, fa).all(axis=1)).sum())
    leak_caught = False
    for j in disc_weeks:
        rows = np.where((dates > close_dates[j - 1]) & (dates < close_dates[j]))[0]
        if any(not _row_eq(fa_leak[i], wa[j - 1]).all() for i in rows):
            leak_caught = True
            break
    rec("availability_leak_injected (negative): a mapping that leaks the forming week onto Mon-Thu rows changes "
        f"{n_leak_rows} rows and fails the prior-week assertion",
        n_leak_rows >= 500 and leak_caught, negative=True)

    # ---- Squeeze Ultra weekly tier / ideal (multi-squeeze-ultra §3) --------------------------------------------------
    c, h, l = w["close"], w["high"], w["low"]
    ema = c.ewm(span=L_ULTRA, adjust=False).mean(); bb = ema + 2 * c.rolling(L_ULTRA).std(ddof=0)
    pc = c.shift(1); tr = pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)
    sh = tr.ewm(span=L_ULTRA, adjust=False).mean(); sma = c.rolling(L_ULTRA).mean()
    dd = {k: bb - (sma + k * sh) for k in KC_K}
    tier = wf["c5_w_tier"]; ok = tier.notna()
    rec("w_tier_table: tier 3 ⇔ Δ1.0 ≤ 0, tier ≥ 2 ⇔ Δ1.5 ≤ 0, tier ≥ 1 ⇔ Δ2.0 ≤ 0 (weekly bars)",
        ok.sum() > 100 and ((tier == 3) == (dd[1.0] <= 0))[ok].all() and ((tier >= 2) == (dd[1.5] <= 0))[ok].all() and ((tier >= 1) == (dd[2.0] <= 0))[ok].all())
    rec("w_tier_all_tiers_exercised: synthetic weekly bars visit tiers 0, 1, 2 and 3", set(tier.dropna().unique()) == {0.0, 1.0, 2.0, 3.0})
    rec("w_tier_warmup: NaN for the first 20 weekly bars, defined from bar 21", tier.iloc[:L_ULTRA - 1].isna().all() and tier.iloc[L_ULTRA - 1:].notna().all())
    rec("w_tier_negative (negative): a bar with Δ2.0 > 0 must carry tier 0 and no ideal flag",
        ((tier[ok & (dd[2.0] > 0)] == 0).all()) and (wf.loc[ok & (dd[2.0] > 0), "c5_w_ideal_bull"].fillna(0) == 0).all()
        and (wf.loc[ok & (dd[2.0] > 0), "c5_w_ideal_bear"].fillna(0) == 0).all(), negative=True)
    e8, e13, e21 = (c.ewm(span=s, adjust=False).mean() for s in (8, 13, 21)); sma50 = c.rolling(50).mean()
    bull = (e8 > e13) & (e13 > e21) & (e13 > e13.shift(1)) & (e21 > e21.shift(1)) & (dd[1.0] >= 0) & (dd[1.5] <= 0)
    bear = (e8 < e13) & (e13 < e21) & (c <= sma50) & (e13 < e13.shift(1)) & (e21 < e21.shift(1)) & (dd[1.0] >= 0) & (dd[1.5] <= 0)
    ib, ibr = wf["c5_w_ideal_bull"], wf["c5_w_ideal_bear"]
    rec("w_ideal_bull: = isBullish ∧ isSlopingUp ∧ Δ1.0 ≥ 0 ∧ Δ1.5 ≤ 0, and occurs in the synthetic", ib.notna().sum() > 0 and (ib[ib.notna()] == bull[ib.notna()].astype(float)).all() and ib.sum() > 0)
    rec("w_ideal_bear: = isBearish(with close ≤ SMA50) ∧ isSlopingDown ∧ Δ1.0 ≥ 0 ∧ Δ1.5 ≤ 0, and occurs", ibr.notna().sum() > 0 and (ibr[ibr.notna()] == bear[ibr.notna()].astype(float)).all() and ibr.sum() > 0)
    rec("w_ideal_negative (negative): a tier-3 bar with Δ1.0 < 0 is NOT ideal; a stacked-bull bar in tier 0 is NOT ideal",
        (ib[(tier == 3) & (dd[1.0] < 0)].fillna(0) == 0).all() and (ibr[(tier == 3) & (dd[1.0] < 0)].fillna(0) == 0).all()
        and (ib[(tier == 0) & (e8 > e13) & (e13 > e21)].fillna(0) == 0).all() and ((tier == 0) & (e8 > e13) & (e13 > e21)).sum() > 0, negative=True)
    st = wf["c5_w_state"]; oks = st.notna()
    exp_state = np.select([bull, bear, dd[1.0] <= 0, dd[1.5] <= 0, dd[2.0] <= 0], [4, 5, 3, 2, 1], 0)
    rec("w_state_priority: 4 ideal long > 5 ideal short > 3 > 2 > 1 > 0", (st[oks] == exp_state[oks.values]).all() and {4.0, 5.0} <= set(st.dropna().unique()))
    rec("w_state_warmup: state NaN until SMA50 exists (50 weekly bars), tier defined from 21", st.iloc[:49].isna().all() and st.iloc[50:].notna().all() and tier.iloc[21:49].notna().all())

    # ---- histogram states (multi-histogram-ultra §3 L=21; squeeze-rotation §3.1-3.2 L=20) ------------------------
    for n, col, label in [(L_ULTRA, "c5_w_hist_state", "w_hist(L=21)"), (L_ROT, "c5_sr_w_state", "sr_w(L=20)")]:
        dm = (h.rolling(n).max() + l.rolling(n).min()) / 2
        dev = (c - (dm + c.ewm(span=n, adjust=False).mean()) / 2).values
        hist = pd.Series(_polyfit_endpoint(dev, n)); prev = hist.shift(1)
        if col == "c5_w_hist_state":   # multi-histogram-ultra §3 strict form
            exp = np.select([(hist > 0) & (hist > prev), (hist > 0) & (hist < prev), (hist < 0) & (hist < prev)], [3, 2, 1], 0).astype(float)
        else:                          # squeeze-rotation §3.2 form
            exp = np.select([(hist > 0) & (hist > prev), hist > 0, (hist < 0) & (hist < prev)], [3, 2, 1], 0).astype(float)
        exp[hist.isna().values | prev.isna().values] = np.nan
        got = wf[col]
        rec(f"{label}_state_vs_polyfit: state code from an independent np.polyfit end-point", _same(pd.DataFrame({"x": exp}), pd.DataFrame({"x": got.values}), ["x"]))
        rec(f"{label}_negative (negative): >0 & falling is state 2 not 3; <0 & rising is state 0 not 1",
            (got[(hist > 0) & (hist < prev)] == 2).all() and ((hist > 0) & (hist < prev)).sum() > 0
            and (got[(hist < 0) & (hist > prev)] == 0).all() and ((hist < 0) & (hist > prev)).sum() > 0, negative=True)
    _flat = pd.Series([1.0, 2.0, 2.0, -1.0, -1.0])
    rec("w_hist_positive_flat_is_0_not_2 (negative): multi-histogram-ultra §3 strict form vs the rotation form",
        _hist_state_strict(_flat).tolist()[1:] == [3.0, 0.0, 1.0, 0.0] and _hist_state(_flat).tolist()[2] == 2.0, negative=True)
    rec("linreg_endpoint_filter == polyfit end-point (daily, L=20)",
        np.allclose(_linreg_endpoint(g["close"].values, 20)[19:], _polyfit_endpoint(g["close"].values, 20)[19:], atol=1e-8 * g["close"].abs().max()))
    # daily slot of Squeeze Rotation vs independent recomputation
    hd, ld, cdly = g["high"], g["low"], g["close"]
    dmd = (hd.rolling(20).max() + ld.rolling(20).min()) / 2
    hist_d = pd.Series(_polyfit_endpoint((cdly - (dmd + cdly.ewm(span=20, adjust=False).mean()) / 2).values, 20)); prev_d = hist_d.shift(1)
    exp_d = np.select([(hist_d > 0) & (hist_d > prev_d), hist_d > 0, (hist_d < 0) & (hist_d < prev_d)], [3, 2, 1], 0).astype(float)
    exp_d[hist_d.isna().values | prev_d.isna().values] = np.nan
    rec("sr_d_state_vs_polyfit: daily slot state (L=20 fixed, not 21)", _same(pd.DataFrame({"x": exp_d}), pd.DataFrame({"x": full["c5_sr_d_state"].values}), ["x"]))
    hist21 = pd.Series(_polyfit_endpoint((cdly - (((hd.rolling(21).max() + ld.rolling(21).min()) / 2) + cdly.ewm(span=21, adjust=False).mean()) / 2).values, 21))
    rec("sr_d_length_negative (negative): the L=20 rotation histogram differs from the L=21 Squeeze Ultra histogram",
        not np.allclose(hist_d.values[40:], hist21.values[40:]), negative=True)

    # ---- Squeeze Rotation sums (§3.3) ---------------------------------------------------------------------------------
    ds, ws = full["c5_sr_d_state"], full["c5_sr_w_state"]
    both = ds.notna() & ws.notna()
    rec("sr_sums: sumP = #slots∈{3,0}, sumN = −#slots∈{1,2}, sumPF = #state3, sumNF = −#state1, over the two slots",
        both.sum() > 200
        and (full.loc[both, "c5_sr_sumP"] == (ds.isin([3, 0]).astype(int) + ws.isin([3, 0]).astype(int))[both]).all()
        and (full.loc[both, "c5_sr_sumN"] == -(ds.isin([1, 2]).astype(int) + ws.isin([1, 2]).astype(int))[both]).all()
        and (full.loc[both, "c5_sr_sumPF"] == ((ds == 3).astype(int) + (ws == 3).astype(int))[both]).all()
        and (full.loc[both, "c5_sr_sumNF"] == -((ds == 1).astype(int) + (ws == 1).astype(int))[both]).all()
        and (full.loc[both, "c5_sr_sumP"] - full.loc[both, "c5_sr_sumN"] == 2).all())
    rec("sr_sums_negative (negative): both slots falling (state ∈ {1,2}) → sumP = 0, sumN = −2; and sums NaN while a slot is undefined",
        (full.loc[both & ds.isin([1, 2]) & ws.isin([1, 2]), "c5_sr_sumP"] == 0).all() and (both & ds.isin([1, 2]) & ws.isin([1, 2])).sum() > 0
        and (full.loc[both & ds.isin([1, 2]) & ws.isin([1, 2]), "c5_sr_sumN"] == -2).all()
        and full.loc[~both, ["c5_sr_sumP", "c5_sr_sumN", "c5_sr_sumPF", "c5_sr_sumNF"]].isna().all().all(), negative=True)

    # ---- Trend Rotation Reg / SD (§3.1, 3.2, 3.4) ---------------------------------------------------------------------
    v = cdly.ewm(span=3, adjust=False).mean() - cdly.ewm(span=10, adjust=False).mean(); pv = v.shift(1)
    exp_dir = np.where(v > pv, 1.0, np.where(v < pv, -1.0, 0.0)); exp_dir[pv.isna().values] = np.nan
    rec("tr_d_dir: +1 if EMA3−EMA10 rising, −1 falling, 0 flat, NaN on bar 1 (daily slot)", _same(pd.DataFrame({"x": exp_dir}), pd.DataFrame({"x": full["c5_tr_d_dir"].values}), ["x"]))
    # a monotone ramp: the oscillator is positive; a monotone decline: it is negative and its direction is −1 once settled
    ramp = pd.DataFrame({"ticker": "RAMP", "trade_date": pd.bdate_range("2019-01-07", periods=300), "volume": 1.0})
    ramp["close"] = 100 + np.arange(300) * 0.5; ramp["open"] = ramp["close"]; ramp["high"] = ramp["close"] + 0.1; ramp["low"] = ramp["close"] - 0.1
    r_ramp = compute(ramp)
    decl = ramp.copy(); decl["close"] = 300 - np.arange(300) * 0.5; decl["open"] = decl["close"]; decl["high"] = decl["close"] + 0.1; decl["low"] = decl["close"] - 0.1
    r_decl = compute(decl)
    rec("tr_d_dir_ramp: on a rising ramp the Reg oscillator is rising (+1) through its build-up", (r_ramp["c5_tr_d_dir"].iloc[1:40] == 1).all())
    rec("tr_d_dir_negative (negative): on a falling ramp the daily Reg direction is −1, never +1, and sumP is 0 once the weekly slot is defined",
        (r_decl["c5_tr_d_dir"].iloc[1:40] == -1).all() and (r_decl["c5_tr_sumP"].dropna() == 0).all() and r_decl["c5_tr_sumP"].notna().sum() > 0, negative=True)
    vw = c.ewm(span=3, adjust=False).mean() - c.ewm(span=10, adjust=False).mean(); pvw = vw.shift(1)
    exp_wdir = np.where(vw > pvw, 1.0, np.where(vw < pvw, -1.0, 0.0)); exp_wdir[pvw.isna().values] = np.nan
    rec("tr_w_dir_weekly: weekly Reg direction on completed weekly bars", _same(pd.DataFrame({"x": exp_wdir}), pd.DataFrame({"x": wf["c5_tr_w_dir"].values}), ["x"]))
    dd_, wd_ = full["c5_tr_d_dir"], full["c5_tr_w_dir"]; b2 = dd_.notna() & wd_.notna()
    rec("tr_sums: sumP = #rising, sumN = −#falling (flat in neither), NaN if a slot is undefined",
        (full.loc[b2, "c5_tr_sumP"] == ((dd_ == 1).astype(int) + (wd_ == 1).astype(int))[b2]).all()
        and (full.loc[b2, "c5_tr_sumN"] == -((dd_ == -1).astype(int) + (wd_ == -1).astype(int))[b2]).all()
        and full.loc[~b2, ["c5_tr_sumP", "c5_tr_sumN"]].isna().all().all())
    # SD variant: 200-bar z-score, r = +1 if z > z[1] else −1, NaN in warm-up
    sdv = v.rolling(200).std(ddof=0); z = (v - v.rolling(200).mean()) / sdv; pz = z.shift(1)
    exp_r = np.where(z > pz, 1.0, -1.0); exp_r[(z.isna() | pz.isna()).values] = np.nan
    rec("trsd_d_r: z = (V − SMA200(V)) / StDev200(V), r = +1 if z > z[1] else −1; NaN for the first 200 bars",
        _same(pd.DataFrame({"x": exp_r}), pd.DataFrame({"x": full["c5_trsd_d_r"].values}), ["x"]) and full["c5_trsd_d_r"].iloc[:200].isna().all() and full["c5_trsd_d_r"].iloc[200:].notna().all())
    rec("trsd_negative (negative): a bar with z ≤ z[1] (flat or falling) is −1, not +1; and z-rising is never −1",
        (full.loc[(z <= pz).values, "c5_trsd_d_r"] == -1).all() and (z <= pz).sum() > 0 and (full.loc[(z > pz).values, "c5_trsd_d_r"] == 1).all(), negative=True)
    rs_d, rs_w = full["c5_trsd_d_r"], full["c5_trsd_w_r"]; b3 = rs_d.notna() & rs_w.notna()
    rec("trsd_sums: sumP = #r=+1, sumN = −#r=−1, sumP − sumN = 2 on defined rows; weekly SD NaN before 200 completed weeks",
        b3.sum() > 0 and (full.loc[b3, "c5_trsd_sumP"] - full.loc[b3, "c5_trsd_sumN"] == 2).all()
        and (full.loc[b3, "c5_trsd_sumP"] == ((rs_d == 1).astype(int) + (rs_w == 1).astype(int))[b3]).all()
        and wf["c5_trsd_w_r"].iloc[:200].isna().all() and wf["c5_trsd_w_r"].iloc[200:].notna().all())

    # ---- no look-ahead: appending future bars must not change earlier rows ---------------------------------------------
    ok_all = True
    for k in (1, 2, 3, 4, 5, 47, 123, 260):
        cut = g["trade_date"].iloc[-k - 1]
        part = compute(g[g["trade_date"] <= cut])
        ref = full[full["trade_date"] <= cut].reset_index(drop=True)
        ok_all &= len(part) == len(ref) and _same(part, ref, COLUMNS)
    rec("no_look_ahead: compute() on data truncated at 8 cut points (incl. mid-week cuts) reproduces every surviving row exactly", ok_all)
    # explicit weekly look-ahead negative: a partial week must not leak into the rows before its close.
    # Review fix 2026-09-06: the old form cut once after week 120, whose bar equals week 121's in every weekly column, so a leak
    # of the forming week passed it. Now: cut after the 1st, 2nd and 3rd trading rows of the forming week j+1 for each of up
    # to 24 weeks j (spread over the sample) whose successor bar j+1 DIFFERS from bar j; the truncated rows inside the forming
    # week must carry bar j (the prior completed week), must equal the full run on those rows, and must NOT carry bar j+1
    # (which the full run knows completed later).
    succ_disc = [j for j in range(L_ULTRA, len(w) - 1) if not _row_eq(wa[j + 1], wa[j]).all()]
    pick = succ_disc[:: max(1, len(succ_disc) // 24)][:24]
    n_cuts, n_rows_cut, cut_ok, forming_rejected_cut, leak_cut_caught = 0, 0, True, True, False
    for j in pick:
        forming_rows = g["trade_date"][(dates > close_dates[j]) & (dates < close_dates[j + 1])].values
        for k in range(min(3, len(forming_rows))):
            cut = forming_rows[k]
            n_cuts += 1
            part = compute(g[g["trade_date"] <= cut]); ref = full[full["trade_date"] <= cut].reset_index(drop=True)
            cut_ok &= len(part) == len(ref) and _same(part, ref, _WEEKLY_COLS)
            inside = (part["trade_date"].values.astype("datetime64[ns]") > close_dates[j])
            pa = part.loc[inside, _WEEKLY_COLS].values.astype(float)
            n_rows_cut += len(pa)
            cut_ok &= bool(_row_eq(pa, wa[j][None, :]).all())
            forming_rejected_cut &= not bool(_row_eq(pa, wa[j + 1][None, :]).all(axis=1).any())
            # leak self-check: a truncated run that mapped the forming week's completed values onto these rows would differ
            leak_cut_caught |= not bool(_row_eq(wa[j + 1][None, :], pa).all())
    rec(f"no_look_ahead_partial_week (negative): at {n_cuts} cuts inside forming weeks whose completed bar differs from the prior "
        f"bar ({n_rows_cut} rows), the truncated run carries the PRIOR week's bar, matches the full run, and never the forming week's bar",
        n_cuts >= 60 and n_rows_cut >= 120 and cut_ok and forming_rejected_cut, negative=True)
    rec("no_look_ahead_cuts_discriminate (negative): at every selected cut the forming week's completed bar differs from what the "
        "truncated rows carry, so the cut set above can catch a leak of the forming week (a fixed identical pair could not)", n_cuts >= 60 and leak_cut_caught and forming_rejected_cut, negative=True)
    # two tickers: results identical to single-ticker runs (no cross-ticker leakage), row order preserved
    g2 = _synthetic(n=900, seed=11, ticker="OTHER")
    both_df = compute(pd.concat([g2, g], ignore_index=True))
    rec("multi_ticker_isolation: per-ticker results unchanged when tickers are stacked; output sorted by (ticker, trade_date)",
        _same(both_df[both_df["ticker"] == "SYN"].reset_index(drop=True), full, COLUMNS)
        and _same(both_df[both_df["ticker"] == "OTHER"].reset_index(drop=True), compute(g2), COLUMNS)
        and both_df["ticker"].iloc[0] == "OTHER" and both_df["trade_date"].is_monotonic_increasing is False
        and both_df.groupby("ticker")["trade_date"].apply(lambda s: s.is_monotonic_increasing).all())
    rec("output_contract: one row per input row, columns = ['ticker','trade_date'] + COLUMNS, float32, flags ∈ {0,1,NaN}",
        list(full.columns) == ["ticker", "trade_date"] + COLUMNS and all(full[c].dtype == "float32" for c in COLUMNS)
        and full["c5_w_ideal_bull"].dropna().isin([0, 1]).all() and full["c5_w_ideal_bear"].dropna().isin([0, 1]).all())
    return T


def _sample_run(n: int, seed: int = 7) -> None:
    t0 = time.time()
    p = pd.read_parquet(PANEL, columns=["ticker", "trade_date", "open", "high", "low", "close", "volume"])
    rng = np.random.default_rng(seed)
    keep = rng.choice(np.sort(p["ticker"].unique()), size=n, replace=False)
    p = p[p["ticker"].isin(keep)].reset_index(drop=True)
    t1 = time.time()
    out = compute(p)
    dt = time.time() - t1
    print(f"sample: {n} tickers, rows={len(out):,}, compute runtime={dt:.1f}s (load {t1 - t0:.1f}s)")
    print(f"{'column':18s} {'nonmiss':>8s} {'min':>8s} {'median':>8s} {'max':>8s}")
    for c in COLUMNS:
        s = out[c]
        print(f"{c:18s} {s.notna().mean():8.3f} {s.min():8.2f} {s.median():8.2f} {s.max():8.2f}")


if __name__ == "__main__":
    if "--sample" in sys.argv:
        _sample_run(int(sys.argv[sys.argv.index("--sample") + 1]))
    else:
        res = test_spec()
        for r in res:
            print(f"[{'PASS' if r['passed'] else 'FAIL'}]{' (neg)' if r['negative'] else '      '} {r['name']}")
        npass = sum(r["passed"] for r in res); nneg = sum(r["negative"] for r in res)
        print(f"{npass}/{len(res)} passed, {len(res) - npass} failed, {nneg} negative cases -> {'PASS' if npass == len(res) else 'FAIL'}")
        sys.exit(0 if npass == len(res) else 1)
