"""S9 cluster C4 — Oscillators: True Momentum (HTF-honest weekly), Ready-Aim-Fire, HiLo Elite.

Clean-room port of section 3 ("Computation") of three Simpler indicator specs, computed on completed
daily bars only (weekly states from completed weeks resampled from the daily bars). No outcome column
is read; every value on a (ticker, trade_date) row uses only rows with trade_date <= that date.

Specs implemented (domains/technical-systems/simpler/indicators/):
  * true-momentum.md    §2 (lookup row "Day": HTF = Week, L1 = 21, L2 = 21), §3.1 oscillator, §3.2 cross/trend state
  * ready-aim-fire.md   §3.1 stochastics, §3.2 Ready/Aim counter, §3.3 Fisher "Fire" line, §4 default scan (RAFLevel 2,
                        MustFire yes, OverboughtOversold 1.2)
  * hilo-elite.md       §2 Daily presets (P1 = 99, P2 = 3, P3 = 3), §3.1 SlowD, §3.3 daily ladders, §3.4 ROC/jump
                        triggers, §3.5 thrust state machine

Conventions (S1b-v2 s1b2_fire.py): EMA = pandas ewm(span=L, adjust=False); per-ticker computation on dates sorted
ascending; booleans as 0/1 floats; NaN where undefined (warm-up).

WEEKLY BARS (rule 2 of the task): weeks are W-FRI periods; a ticker's weekly close is its last daily close inside the
period; the weekly bar is COMPLETE on the calendar's last trading day of that period (calendar = the union of dates in
the input panel), and is treated as complete only if that day is a Friday or a later period exists in the panel. The
weekly value becomes available on that completion day (inclusive) and is carried forward until the next week completes;
before that day the prior completed week's value applies. The partial current week is never used.

OUTPUT COLUMNS (all prefixed c4_):
  c4_tm_level      True Momentum on weekly closes, true-momentum.md §3.1: Δ = C_W − C_W[1]; A1 = EMA_21(Δ); A2 = EMA_21(|Δ|);
                   A3 = A1/A2 (0 if A2 ≤ 0); TM = 50·(1 + A3). Mapped to daily rows HTF-honestly (see WEEKLY BARS).
  c4_tm_sig        Sig = EMA_21(TM) on the weekly series, §3.1; mapped to daily rows the same way.
  c4_tm_trend_dir  trendDir latch, §3.2: 0 before startBar = max(L1, L2) + 25 = 46 chart (daily) bars; +1 on bullSig;
                   −1 on bearSig; else carry previous nonzero; if previous is 0, sign(TM − Sig).
  c4_tm_new_bull   newBull, §3.2: bullSig ∧ trendDir[1] ≠ +1 ∧ bar ≥ startBar, where bullSig = strongBull ∨ confirmedBull,
                   strongBull = crossUp ∧ (TM − Sig ≥ 8), confirmedBull = crossUp[1] ∧ TM > Sig, crossUp = TM crosses
                   above Sig (TM > Sig ∧ TM[1] ≤ Sig[1]) evaluated on the daily (chart) bars of the HTF-honest series.
  c4_tm_new_bear   newBear, §3.2, mirrored (crossDown, Sig − TM ≥ 8, TM < Sig).
  c4_raf_stage     Ready/Aim counter state, ready-aim-fire.md §3.2: SC = +1 Ready Buy (+1), SC ≥ +2 Aim Buy (+2),
                   SC = −1 Ready Sell (−1), SC ≤ −2 Aim Sell (−2), 0 neutral; i.e. sign(SC)·min(|SC|, 2). SC: regime = sign
                   of k2 this bar; k2 > 0: CountChg = −1 on a k1 cross-down through k2 (k1 ≤ k2 now, k1 > k2 prior) with
                   k2[1] > 0, SC = min(0, SC[1]) + CountChg; k2 ≤ 0: CountChg = +1 on a k1 cross-up (k1 ≥ k2 now, k1 < k2
                   prior) with k2[1] ≤ 0, SC = max(0, SC[1]) + CountChg; initial 0. k1/k2/k3 per §3.1: FastK over
                   (5, 8, 17) bars, FullK = EMA_(3, 5, 5)(FastK), k = (clip(FullK, −100, 100) − 50)/50.01.
  c4_raf_fisher    Fire line f, §3.3: f = 0.5·ln((1 + k3)/(1 − k3)) + 0.5·f[1], initial 0 (NaN log → hold f[1]).
  c4_raf_fire      §3.3 events: +1 MajorBuy = sign(f − f[1]) > sign(f[1] − f[2]) (slope turns up); −1 MajorSell =
                   sign(f − f[1]) < sign(f[1] − f[2]); 0 otherwise.
  c4_raf_extreme   OverboughtOversold = 1.2 test of §4 (alerts): +1 if f[1] ≥ +1.2, −1 if f[1] ≤ −1.2, else 0.
  c4_raf_signal    §4 scan plots with defaults (MustFire yes, RAFLevel 2, OB 1.2): +1 RAFBuy = MajorBuy ∧ f[1] < −1.2 ∧
                   SC ≥ 2; −1 RAFSell = MajorSell ∧ f[1] > +1.2 ∧ SC ≤ −2; 0 otherwise.
  c4_hilo_slowd    hilo-elite.md §3.1, Daily preset: FastK = 100·(close − Lowest(low, 99))/(Highest(high, 99) −
                   Lowest(low, 99)); FullK = EMA_3(FastK); SlowD = EMA_3(FullK); zero range → carry forward previous FastK.
  c4_hilo_thrust   §3.5: +1 if anyBuy; else −1 if anySell; else thrust[1]; initial 0. anyBuy = SlowD crosses above any of
                   the 15 Daily OS_k (§3.3) ∨ OBBuy..OBBuy4 ∨ OSBuy, OSBuy2 ∨ DoubleBuy, DoubleBuy2 (§3.4); anySell = SlowD
                   crosses below any of the 15 Daily OB_k ∨ OBSell..3 ∨ OSSell..3 ∨ DoubleSell. crosses above L ⇔
                   SlowD[1] ≤ L < SlowD; crosses below L ⇔ SlowD[1] ≥ L > SlowD (§6).
  c4_hilo_band     SlowD band (§3.5 validZone split, §8.1): −1 if SlowD ≤ 40; +1 if SlowD ≥ 60; 0 if 40 < SlowD < 60.

AMBIGUITY:
  1. true-momentum.md §5 leaves open whether C_H[1] / the EMAs run on HTF bars or chart bars. Chosen: HTF (weekly) bars,
     completed weeks only, mapped to daily rows on the completion day — the "HTF-honest" reading of §6 / §8.1.
  2. §3.2 cross/trend logic "mixes the HTF-derived series with chart bar numbers". Chosen: crossUp/crossDown, the [1]
     confirmation, startBar and the trendDir latch are evaluated on DAILY (chart) bars of the step-function series, so a
     normal cross prints on the daily bar after the week-completion day and a strong cross (gap ≥ 8) on the completion
     day itself; the flag is 1 only on the bar where it prints (not carried through the week). startBar counts daily
     bars from the ticker's first row in the input.
  3. Warm-up of the weekly EMAs: the spec seeds the EMA with the first value (platform behaviour) and gates only the
     arrows (startBar). Chosen: TM/Sig follow the platform (defined from the second completed weekly bar, no extra
     masking), so early values are seeded like the chart; the S1 panel starts 2016-07 so the first ~21 weeks are seeding.
  4. "Fast-stochastic extreme flag": the spec has no extreme test on the 5/3 stochastic; its only extreme test is
     ±OverboughtOversold (1.2) on the Fisher line's prior value f[1] (§3.3/§4). Chosen: c4_raf_extreme implements that
     test with the alert's inclusive ≤/≥; c4_raf_signal uses the scan's strict </> (both per §4).
  5. Ready-Aim-Fire zero-range stochastic (highest = lowest over K bars): spec silent. Chosen: carry forward the previous
     FastK, the behaviour hilo-elite.md §3.1 documents for the same author family's Scan.
  6. Ready-Aim-Fire warm-up: SC and f are recursive from 0; outputs are masked to NaN while the longest stochastic (k3,
     17 bars) is undefined, and are computed platform-style (initial 0) thereafter.
  7. Splits: the panel's bars are UNADJUSTED, so a split week produces a large weekly Δ and a large stochastic range;
     no adjustment is available in the panel and none is applied (the chart on unadjusted data shows the same artefact).
  8. HiLo Elite touches: "crosses" inclusivity is undocumented (§9); chosen SlowD[1] ≤ L < SlowD (§6's first form).
  9. HiLo Elite initial state: thrust = 0 until the first trigger (platform behaviour, §5); masked NaN while SlowD is NaN.
  10. true-momentum.md §3.2 trendDir "if previous is 0, sign(TM − Sig)": when that sign is itself 0 (TM = Sig) or undefined
     (TM NaN) on a gated bar, trendDir stays 0 and the sign is read again on the next bar; once nonzero it is latched and
     carried until the next bullSig/bearSig (not re-read on later signal-less bars). Fixed 2026-09-06: the first port
     re-evaluated sign(TM − Sig) on every signal-less bar before the first signal, which flipped trendDir on the first
     gated cross bar and suppressed the following bar's newBull/newBear (one bar per ticker; AAPL 2016-11-04/07,
     JPM 2017-01-20/23, SPY 2016-12-09/12 verified against a literal §3.2 loop).

NOT COMPUTABLE (from daily OHLCV) / NOT PORTED:
  * true-momentum.md §3.4 ATR light ("modified" trailing stop needs the platform's TR clipping rule — recorded only in
    course notes, not in the spec) and §3.5–3.6 divergence/trap (trap buffers are in ticks: TickSize() is not in the
    panel). Not in the C4 feature list.
  * true-momentum.md §3.3 regime booleans / labels (Momo, Caution, Extreme): computable but not in the C4 feature list;
    not ported.
  * ready-aim-fire.md §3.4 Pro trend filter and ADX thrust: computable but not in the C4 feature list; not ported.
  * hilo-elite.md §3.2 cycle stochastic, strongDirection, slingshot, scan types: computable but not in the C4 feature
    list; not ported.

Usage:
    ~/.venvs/quant-brain-py311/bin/python research/S9-fire-feature-importance/code/ports/c4_oscillators.py
    ~/.venvs/quant-brain-py311/bin/python research/S9-fire-feature-importance/code/ports/c4_oscillators.py --sample 40
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

CLUSTER = "c4"
COLUMNS = [
    "c4_tm_level", "c4_tm_sig", "c4_tm_trend_dir", "c4_tm_new_bull", "c4_tm_new_bear",
    "c4_raf_stage", "c4_raf_fisher", "c4_raf_fire", "c4_raf_extreme", "c4_raf_signal",
    "c4_hilo_slowd", "c4_hilo_thrust", "c4_hilo_band",
]
OHLCV = ["ticker", "trade_date", "open", "high", "low", "close", "volume"]

# ---- true-momentum.md §2, row "Day": HTF = Week, L1 = 21, L2 = 21; §3.2 constants ----
TM_L1, TM_L2 = 21, 21
TM_STRONG_GAP = 8.0
TM_START_BAR = max(TM_L1, TM_L2) + 25          # §3.2 warm-up gate, chart bars

# ---- ready-aim-fire.md §2 fixed stochastics and defaults ----
RAF_STOCH = ((5, 3), (8, 5), (17, 5))          # (K, EMA smoothing) for k1, k2, k3
RAF_NORM = 50.01
RAF_OB = 1.2                                   # OverboughtOversold default
RAF_LEVEL = 2                                  # scan RAFLevel default

# ---- hilo-elite.md §2 Daily presets and §3.3 Daily ladders ----
HILO_P1, HILO_P2, HILO_P3 = 99, 3, 3
HILO_OS_DAILY = [75.8, 74.02, 73.0, 70.02, 68.6, 66.5, 64.45, 63.0, 62.1, 59.26, 55.1, 51.65, 44.75, 41.6, 39.9]
HILO_OB_DAILY = [32.5, 34.0, 37.25, 39.65, 42.4, 45.05, 47.5, 50.4, 57.4, 59.25, 62.0, 64.45, 67.9, 71.4, 73.6]


# ----------------------------------------------------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------------------------------------------------
def _ema(x: pd.Series, span: int) -> pd.Series:
    return x.ewm(span=span, adjust=False).mean()


def _fast_k(h: pd.Series, l: pd.Series, c: pd.Series, k: int) -> pd.Series:
    """FastK = 100·(close − Lowest(low, k)) / (Highest(high, k) − Lowest(low, k)); zero range → carry forward."""
    ll = l.rolling(k, min_periods=k).min()
    hh = h.rolling(k, min_periods=k).max()
    rng = hh - ll
    fk = 100.0 * (c - ll) / rng.where(rng > 0)
    return fk.where(rng.isna() | (rng > 0)).ffill()


def week_calendar(dates: pd.Series) -> pd.Series:
    """Completion date of every W-FRI period present in `dates` (NaT if the period is not complete).

    A period is complete when its last observed date is a Friday or a later period exists in the panel."""
    d = pd.Series(pd.to_datetime(pd.Series(dates).unique())).sort_values()
    per = d.dt.to_period("W-FRI")
    last = d.groupby(per.values).max()
    last.index = pd.PeriodIndex(last.index, freq="W-FRI")
    complete = (last.dt.dayofweek == 4) | (last.index < last.index.max())
    return last.where(complete)


# ----------------------------------------------------------------------------------------------------------------------
# True Momentum — weekly closes, HTF-honest (true-momentum.md §3.1–3.2)
# ----------------------------------------------------------------------------------------------------------------------
def _true_momentum(dates: pd.Series, close: pd.Series, cal: pd.Series) -> pd.DataFrame:
    per = dates.dt.to_period("W-FRI")
    wk = close.groupby(per.values).last()                       # ticker's weekly close = last daily close in the period
    wk.index = pd.PeriodIndex(wk.index, freq="W-FRI")
    avail = cal.reindex(wk.index)                               # completion day from the panel calendar
    ok = avail.notna()
    wk, avail = wk[ok], avail[ok]
    n = len(dates)
    tm_d = np.full(n, np.nan)
    sig_d = np.full(n, np.nan)
    if len(wk) >= 2:
        delta = wk.diff()                                       # Δ = C_H − C_H[1] on weekly bars
        a1 = _ema(delta, TM_L1)
        a2 = _ema(delta.abs(), TM_L1)
        a3 = (a1 / a2).where(a2 > 0, 0.0)
        a3[a1.isna()] = np.nan
        tm_w = 50.0 * (1.0 + a3)
        sig_w = _ema(tm_w, TM_L2)
        # map to daily rows: the latest completed weekly bar whose completion day <= the row's date
        av = avail.values.astype("datetime64[ns]")
        idx = np.searchsorted(av, dates.values.astype("datetime64[ns]"), side="right") - 1
        has = idx >= 0
        tm_d[has] = tm_w.values[idx[has]]
        sig_d[has] = sig_w.values[idx[has]]
    tm = pd.Series(tm_d, index=dates.index)
    sig = pd.Series(sig_d, index=dates.index)
    # §3.2 cross / trend state on daily (chart) bars of the step-function series
    above = tm > sig
    below = tm < sig
    cross_up = above & ~above.shift(1, fill_value=False) & tm.shift(1).notna()
    cross_dn = below & ~below.shift(1, fill_value=False) & tm.shift(1).notna()
    gap = tm - sig
    strong_bull = cross_up & (gap >= TM_STRONG_GAP)
    strong_bear = cross_dn & (-gap >= TM_STRONG_GAP)
    conf_bull = cross_up.shift(1, fill_value=False) & above
    conf_bear = cross_dn.shift(1, fill_value=False) & below
    bull_sig = strong_bull | conf_bull
    bear_sig = strong_bear | conf_bear
    bar = np.arange(n)
    gate = bar >= TM_START_BAR
    # §3.2 latch: 0 before startBar; +1 on bullSig; −1 on bearSig; else carry the previous NONZERO value; only while the
    # previous value is 0 (i.e. before the first nonzero reading after startBar) take sign(TM − Sig). So sign(TM − Sig) is
    # read ONCE, on the first gated bar where it is nonzero, and carried until a signal — it is NOT re-evaluated on every
    # signal-less bar (that would flip trendDir on the cross bar itself and suppress the next bar's newBull/newBear).
    ev = pd.Series(np.where(bull_sig, 1.0, np.where(bear_sig, -1.0, np.nan)), index=dates.index)
    ev[~gate] = np.nan
    latched = ev.ffill()                                        # last signal on or after startBar, carried
    sg = np.sign(gap.values.astype(float))                      # sign(TM − Sig); 0 / NaN → "still 0", read again next bar
    sg[~gate | np.isnan(sg)] = 0.0
    seed = np.zeros(n)
    nz = np.flatnonzero(sg != 0.0)
    if len(nz):
        seed[nz[0]:] = sg[nz[0]]                                # the FIRST nonzero sign after startBar, held constant
    td = latched.where(latched.notna(), pd.Series(seed, index=dates.index))
    td[~gate] = 0.0
    td_prev = td.shift(1).fillna(0.0)
    new_bull = bull_sig & (td_prev != 1.0) & gate
    new_bear = bear_sig & (td_prev != -1.0) & gate
    out = pd.DataFrame({
        "c4_tm_level": tm, "c4_tm_sig": sig, "c4_tm_trend_dir": td,
        "c4_tm_new_bull": new_bull.astype(float), "c4_tm_new_bear": new_bear.astype(float),
    })
    und = tm.isna()
    out.loc[und, ["c4_tm_trend_dir", "c4_tm_new_bull", "c4_tm_new_bear"]] = np.nan
    return out


# ----------------------------------------------------------------------------------------------------------------------
# Ready. Aim. Fire! (ready-aim-fire.md §3.1–3.3, §4 scan defaults)
# ----------------------------------------------------------------------------------------------------------------------
def _fisher(x: np.ndarray) -> np.ndarray:
    """f = x + 0.5·f[1], initial 0; NaN x → hold f[1]."""
    f = np.zeros(len(x))
    prev = 0.0
    for i in range(len(x)):
        v = x[i]
        if not np.isnan(v):
            prev = v + 0.5 * prev
        f[i] = prev
    return f


def _raf(h: pd.Series, l: pd.Series, c: pd.Series) -> pd.DataFrame:
    ks = []
    for K, s in RAF_STOCH:
        full_k = _ema(_fast_k(h, l, c, K), s)
        ks.append((full_k.clip(-100.0, 100.0) - 50.0) / RAF_NORM)
    k1, k2, k3 = ks
    # §3.2 counter SC
    k2pos = k2 > 0                                              # NaN → False → "else" (k2 ≤ 0) branch, as on the platform
    k2pos_prev = k2pos.shift(1, fill_value=False)
    k1p, k2p = k1.shift(1), k2.shift(1)
    cross_dn = (k1 <= k2) & (k1p > k2p)
    cross_up = (k1 >= k2) & (k1p < k2p)
    chg = pd.Series(np.where(k2pos & cross_dn & k2pos_prev, -1.0,
                             np.where(~k2pos & cross_up & ~k2pos_prev, 1.0, 0.0)), index=c.index)
    run = (k2pos != k2pos_prev).cumsum()                        # SC resets to 0 at every k2 sign change (§3.2)
    sc = chg.groupby(run.values).cumsum()
    stage = np.sign(sc) * np.minimum(sc.abs(), 2.0)
    # §3.3 Fisher line
    x = 0.5 * np.log((1.0 + k3) / (1.0 - k3))
    f = pd.Series(_fisher(x.values.astype(float)), index=c.index)
    f1, f2 = f.shift(1), f.shift(2)
    s_now = np.sign(f - f1)
    s_prev = np.sign(f1 - f2)
    buy = s_now > s_prev
    sell = s_now < s_prev
    fire = pd.Series(np.where(buy, 1.0, np.where(sell, -1.0, 0.0)), index=c.index)
    extreme = pd.Series(np.where(f1 >= RAF_OB, 1.0, np.where(f1 <= -RAF_OB, -1.0, 0.0)), index=c.index)
    raf_buy = buy & (f1 < -RAF_OB) & (sc >= RAF_LEVEL)
    raf_sell = sell & (f1 > RAF_OB) & (sc <= -RAF_LEVEL)
    signal = pd.Series(np.where(raf_buy, 1.0, np.where(raf_sell, -1.0, 0.0)), index=c.index)
    out = pd.DataFrame({"c4_raf_stage": stage, "c4_raf_fisher": f, "c4_raf_fire": fire,
                        "c4_raf_extreme": extreme, "c4_raf_signal": signal})
    out[k3.isna()] = np.nan                                     # warm-up: the longest stochastic undefined
    return out


# ----------------------------------------------------------------------------------------------------------------------
# HiLo Elite (hilo-elite.md §3.1, §3.3–3.5, Daily presets)
# ----------------------------------------------------------------------------------------------------------------------
def _hilo(h: pd.Series, l: pd.Series, c: pd.Series) -> pd.DataFrame:
    full_k = _ema(_fast_k(h, l, c, HILO_P1), HILO_P3)
    d = _ema(full_k, HILO_P2)
    dp = d.shift(1)
    delta = d - dp
    any_buy = pd.Series(False, index=c.index)
    any_sell = pd.Series(False, index=c.index)
    for lv in HILO_OS_DAILY:
        any_buy |= (dp <= lv) & (d > lv)
    for lv in HILO_OB_DAILY:
        any_sell |= (dp >= lv) & (d < lv)
    # §3.4 ROC and jump triggers
    any_sell |= (d >= 87.4) & (d <= 91.08) & (delta <= -1.95)           # OBSell
    any_sell |= (d >= 92.38) & (d <= 94.329) & (delta <= -2.11)         # OBSell2
    any_sell |= (d >= 78.6) & (d <= 100) & (delta <= -2.65)             # OBSell3
    any_buy |= (d >= 90.68) & (d <= 93.16) & (delta >= 2.02)            # OBBuy
    any_buy |= (d >= 87) & (d <= 96) & (delta >= 2.5)                   # OBBuy2
    any_buy |= (d >= 93.48) & (d <= 95.43) & (delta >= 1.405)           # OBBuy3
    any_buy |= (d >= 81) & (d <= 100) & (delta >= 3.14)                 # OBBuy4
    any_sell |= (d >= 12.75) & (d <= 24.6) & (delta <= -3.3)            # OSSell
    any_sell |= (d >= 1) & (d <= 76) & (delta <= -4.1)                  # OSSell2
    any_sell |= (d >= 1) & (d <= 100) & (delta <= -6)                   # OSSell3
    any_buy |= (d >= 36) & (d <= 100) & (delta >= 4.45)                 # OSBuy
    any_buy |= (d >= 22.5) & (d <= 100) & (delta >= 5.05)               # OSBuy2
    any_buy |= (d >= 1.42 * dp) & (d >= 10)                             # DoubleBuy
    any_buy |= (d >= 1.57 * dp) & (d >= 7.5) & (d < 10)                 # DoubleBuy2
    any_sell |= (d <= 0.89 * dp) & (d >= 10)                            # DoubleSell
    # §3.5 thrust: +1 if anyBuy; else −1 if anySell; else thrust[1]; initial 0 (buy wins ties)
    ev = pd.Series(np.where(any_buy, 1.0, np.where(any_sell, -1.0, np.nan)), index=c.index)
    thrust = ev.ffill().fillna(0.0)
    band = pd.Series(np.where(d <= 40, -1.0, np.where(d >= 60, 1.0, 0.0)), index=c.index)
    out = pd.DataFrame({"c4_hilo_slowd": d, "c4_hilo_thrust": thrust, "c4_hilo_band": band})
    out[d.isna()] = np.nan
    return out


# ----------------------------------------------------------------------------------------------------------------------
# compute
# ----------------------------------------------------------------------------------------------------------------------
def compute(panel: pd.DataFrame) -> pd.DataFrame:
    df = panel[OHLCV].copy()                                    # OHLCV only — no other panel column is read
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    df = df.sort_values(["ticker", "trade_date"], kind="mergesort").reset_index(drop=True)
    cal = week_calendar(df["trade_date"])
    parts = []
    for _, g in df.groupby("ticker", sort=False):
        h, l, c = g["high"].astype(float), g["low"].astype(float), g["close"].astype(float)
        tm = _true_momentum(g["trade_date"], c, cal)
        raf = _raf(h, l, c)
        hilo = _hilo(h, l, c)
        part = pd.concat([g[["ticker", "trade_date"]], tm, raf, hilo], axis=1)
        parts.append(part)
    out = pd.concat(parts, ignore_index=True)
    out[COLUMNS] = out[COLUMNS].astype(float)
    return out[["ticker", "trade_date"] + COLUMNS]


# ----------------------------------------------------------------------------------------------------------------------
# test-spec — synthetic bars, one negative case per indicator, no-look-ahead check
# ----------------------------------------------------------------------------------------------------------------------
def _bars(close: np.ndarray, start: str = "2020-01-06", ticker: str = "SYN", spread: float = 0.01) -> pd.DataFrame:
    """Daily OHLCV from a close path; business days starting on a Monday so weeks end on Fridays."""
    n = len(close)
    dates = pd.bdate_range(start, periods=n)
    return pd.DataFrame({"ticker": ticker, "trade_date": dates, "open": close, "high": close * (1 + spread),
                         "low": close * (1 - spread), "close": close, "volume": 1e6})


def _ref_tm_weekly(bars: pd.DataFrame) -> pd.DataFrame:
    """Independent weekly TM/Sig via the §3.1 identity 100·EMA(up)/(EMA(up)+EMA(down)); completed Friday weeks only."""
    b = bars.set_index("trade_date")["close"]
    w = b.resample("W-FRI").last().dropna()
    last_day = b.resample("W-FRI").apply(lambda s: s.index.max() if len(s) else pd.NaT).dropna()
    w = w[last_day.dt.dayofweek == 4]
    d = w.diff()
    up, dn = d.clip(lower=0), (-d).clip(lower=0)
    eu, ed = up.ewm(span=TM_L1, adjust=False).mean(), dn.ewm(span=TM_L1, adjust=False).mean()
    tm = (100 * eu / (eu + ed)).where((eu + ed) > 0, 50.0)
    tm[d.isna()] = np.nan
    sig = tm.ewm(span=TM_L2, adjust=False).mean()
    return pd.DataFrame({"tm": tm, "sig": sig, "day": last_day[last_day.dt.dayofweek == 4].values})


def _ref_tm_trend(tm: np.ndarray, sig: np.ndarray, start: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Literal true-momentum.md §3.2 loop on the daily rows of the HTF-honest series: (trendDir, newBull, newBear)."""
    n = len(tm)
    above, below = tm > sig, tm < sig
    cu = np.zeros(n, bool)
    cd = np.zeros(n, bool)
    for i in range(1, n):
        if np.isnan(tm[i - 1]):
            continue
        cu[i] = above[i] and not above[i - 1]
        cd[i] = below[i] and not below[i - 1]
    td, nb, nbr = np.zeros(n), np.zeros(n), np.zeros(n)
    prev = 0.0
    for i in range(n):
        gap = tm[i] - sig[i]
        bull = (cu[i] and gap >= TM_STRONG_GAP) or (i > 0 and cu[i - 1] and above[i])
        bear = (cd[i] and -gap >= TM_STRONG_GAP) or (i > 0 and cd[i - 1] and below[i])
        if i < start:
            td[i], prev = 0.0, 0.0
            continue
        if bull:
            cur = 1.0
        elif bear:
            cur = -1.0
        elif prev != 0.0:
            cur = prev
        else:
            cur = 0.0 if np.isnan(gap) else float(np.sign(gap))
        nb[i] = 1.0 if (bull and prev != 1.0) else 0.0
        nbr[i] = 1.0 if (bear and prev != -1.0) else 0.0
        td[i], prev = cur, cur
    return td, nb, nbr


def _hilo_path_bars(slowd_path: list[float], ticker: str = "HLO") -> pd.DataFrame:
    """Daily bars whose Daily-preset SlowD follows `slowd_path` exactly, after a 99-bar warm-up at SlowD = 50.

    Warm-up bars carry high = 100, low = 0, close = 50, so the 99-bar range is [0, 100] and FastK = close on the path
    bars (which have high = low = close, inside the range). The two EMA_3 (α = 0.5) are inverted: FullK_t = 2·SlowD_t −
    SlowD_{t−1}, FastK_t = 2·FullK_t − FullK_{t−1}, seeded at 50."""
    warm = HILO_P1
    closes, highs, lows = [50.0] * warm, [100.0] * warm, [0.0] * warm
    sd_prev, fk_prev = 50.0, 50.0
    for sd in slowd_path:
        fk = 2.0 * sd - sd_prev
        fast = 2.0 * fk - fk_prev
        assert 0.0 < fast < 100.0, "designed path leaves the [0, 100] range"
        closes.append(fast); highs.append(fast); lows.append(fast)
        sd_prev, fk_prev = sd, fk
    n = len(closes)
    dates = pd.bdate_range("2020-01-06", periods=n)
    return pd.DataFrame({"ticker": ticker, "trade_date": dates, "open": closes, "high": highs, "low": lows,
                         "close": closes, "volume": 1e6})


def _ref_raf_sc(k1: np.ndarray, k2: np.ndarray) -> np.ndarray:
    """Literal §3.2 loop; NaN inputs compare false (no cross, else-branch), as on the platform."""
    n = len(k1)
    sc = np.zeros(n)
    prev = 0.0
    for i in range(n):
        if k2[i] > 0:
            chg = -1.0 if (i > 0 and k1[i] <= k2[i] and k1[i - 1] > k2[i - 1] and k2[i - 1] > 0) else 0.0
            prev = min(0.0, prev) + chg
        else:
            chg = 1.0 if (i > 0 and k1[i] >= k2[i] and k1[i - 1] < k2[i - 1] and not (k2[i - 1] > 0)) else 0.0
            prev = max(0.0, prev) + chg
        sc[i] = prev
    return sc


def _ref_hilo_thrust(d: np.ndarray) -> np.ndarray:
    """Literal §3.3–3.5 loop over SlowD."""
    n = len(d)
    th = np.zeros(n)
    prev = 0.0
    for i in range(n):
        if i == 0 or np.isnan(d[i]) or np.isnan(d[i - 1]):
            th[i] = prev
            continue
        x, xp = d[i], d[i - 1]
        dl = x - xp
        buy = any(xp <= lv < x for lv in HILO_OS_DAILY)
        sell = any(xp >= lv > x for lv in HILO_OB_DAILY)
        buy |= (90.68 <= x <= 93.16 and dl >= 2.02) or (87 <= x <= 96 and dl >= 2.5) or (93.48 <= x <= 95.43 and dl >= 1.405) \
            or (81 <= x <= 100 and dl >= 3.14) or (36 <= x <= 100 and dl >= 4.45) or (22.5 <= x <= 100 and dl >= 5.05) \
            or (x >= 1.42 * xp and x >= 10) or (x >= 1.57 * xp and 7.5 <= x < 10)
        sell |= (87.4 <= x <= 91.08 and dl <= -1.95) or (92.38 <= x <= 94.329 and dl <= -2.11) or (78.6 <= x <= 100 and dl <= -2.65) \
            or (12.75 <= x <= 24.6 and dl <= -3.3) or (1 <= x <= 76 and dl <= -4.1) or (1 <= x <= 100 and dl <= -6) \
            or (x <= 0.89 * xp and x >= 10)
        if buy:
            prev = 1.0
        elif sell:
            prev = -1.0
        th[i] = prev
    return th


def test_spec() -> list[dict]:
    res: list[dict] = []

    def add(name, passed, negative=False):
        res.append({"name": name, "passed": bool(passed), "negative": bool(negative)})

    rng = np.random.default_rng(11)
    n = 1300                                                    # 260 weeks: a full seeding of the 21-week EMAs and beyond
    # regime path: down-trend, up-trend, chop, so weekly TM crosses Sig both ways and the stochastics sweep 0..100
    drift = np.concatenate([np.full(300, -0.004), np.full(300, 0.004), np.full(300, 0.0), np.full(400, 0.003)])
    close = 100 * np.exp(np.cumsum(drift + rng.normal(0, 0.012, n)))
    bars = _bars(close)
    out = compute(bars)
    assert len(out) == n and list(out.columns) == ["ticker", "trade_date"] + COLUMNS

    # ---------------- True Momentum ----------------
    ref = _ref_tm_weekly(bars)
    ref = ref.set_index("day")
    o = out.set_index("trade_date")
    fri = o.index[o.index.dayofweek == 4]
    chk = ref.reindex(fri)
    lvl_ok = np.allclose(o.loc[fri, "c4_tm_level"].values[2:], chk["tm"].values[2:], equal_nan=True, atol=1e-9)
    sig_ok = np.allclose(o.loc[fri, "c4_tm_sig"].values[2:], chk["sig"].values[2:], equal_nan=True, atol=1e-9)
    add("tm: weekly level equals the §3.1 identity on completed Friday weeks", lvl_ok and sig_ok)
    # weekly value is constant Mon..Thu and equals the PRIOR Friday's value (never the partial week)
    wk = o.index.to_period("W-FRI")
    lv = o["c4_tm_level"]
    prior_fri = lv[o.index.dayofweek == 4].shift(1)
    prior_by_week = pd.Series(prior_fri.values, index=wk[o.index.dayofweek == 4])
    mid = o.index.dayofweek < 4
    expect = prior_by_week.reindex(wk[mid]).values
    got = lv[mid].values
    add("tm: Mon-Thu rows carry the prior completed week's value (no partial week)",
        np.allclose(got[10:], expect[10:], equal_nan=True))
    # NEGATIVE: the Thursday before a Friday whose weekly close moves TM must NOT already show the new (Friday) value
    fri_val = lv[o.index.dayofweek == 4]
    thu = o.index[o.index.dayofweek == 3]
    thu_val = lv.reindex(thu)
    next_fri_val = pd.Series(fri_val.values, index=fri_val.index.to_period("W-FRI")).reindex(thu.to_period("W-FRI")).values
    moved = np.abs(next_fri_val - thu_val.values) > 1e-9
    add("tm: negative — a Thursday never carries the value its own week's Friday close will produce",
        moved[10:].all() and not np.allclose(thu_val.values[10:], next_fri_val[10:]), negative=True)
    # first-cross flags: newBull only where bullSig and trendDir[1] != +1; NEGATIVE: TM > Sig with trendDir already +1
    nb = o["c4_tm_new_bull"] == 1
    td = o["c4_tm_trend_dir"]
    tdp = td.shift(1)
    add("tm: newBull exists and every newBull has trendDir[1] != +1 and TM > Sig", nb.any() and (tdp[nb] != 1).all()
        and (o.loc[nb, "c4_tm_level"] > o.loc[nb, "c4_tm_sig"]).all())
    above_already = (o["c4_tm_level"] > o["c4_tm_sig"]) & (tdp == 1) & (td == 1)
    add("tm: negative — bars with TM > Sig and trendDir already +1 carry no newBull",
        above_already.any() and (o.loc[above_already, "c4_tm_new_bull"] == 0).all(), negative=True)
    add("tm: newBear exists and every newBear has trendDir[1] != -1 and TM < Sig",
        (o["c4_tm_new_bear"] == 1).any() and (tdp[o["c4_tm_new_bear"] == 1] != -1).all()
        and (o.loc[o["c4_tm_new_bear"] == 1, "c4_tm_level"] < o.loc[o["c4_tm_new_bear"] == 1, "c4_tm_sig"]).all())
    # a normal cross (gap < 8) prints on the daily bar AFTER the completion day; a strong one on the completion day
    cross_day = (o["c4_tm_level"] > o["c4_tm_sig"]) & ~(o["c4_tm_level"] > o["c4_tm_sig"]).shift(1, fill_value=False)
    normal_cross = cross_day & ((o["c4_tm_level"] - o["c4_tm_sig"]) < TM_STRONG_GAP) & (tdp != 1)
    add("tm: negative — a normal (gap < 8) cross bar itself carries no newBull (one-bar confirmation)",
        normal_cross.any() and (o.loc[normal_cross, "c4_tm_new_bull"] == 0).all(), negative=True)
    add("tm: trendDir is 0 before startBar (46 daily bars)", (o["c4_tm_trend_dir"].iloc[:TM_START_BAR].fillna(0) == 0).all())
    # §3.2 latch against the literal loop, on the random path and on a deterministic path whose FIRST gated cross is a
    # normal (gap < 8) cross: close = 100·exp(0.0005·t + 0.02·sin(2πt/120)) latches −1 at bar 46 and crosses up at bar
    # 114 with gap ≈ +1.5, so the cross bar must keep −1 and bar 115 must print newBull (the 2026-09-06 fix).
    td_ref, nb_ref, nbr_ref = _ref_tm_trend(o["c4_tm_level"].values, o["c4_tm_sig"].values, TM_START_BAR)
    okd = o["c4_tm_level"].notna().values
    add("tm: trendDir / newBull / newBear equal the literal §3.2 loop on the random path",
        (o["c4_tm_trend_dir"].values[okd] == td_ref[okd]).all() and (o["c4_tm_new_bull"].values[okd] == nb_ref[okd]).all()
        and (o["c4_tm_new_bear"].values[okd] == nbr_ref[okd]).all())
    tt = np.arange(500)
    det = _bars(100 * np.exp(0.0005 * tt + 0.02 * np.sin(2 * np.pi * tt / 120)), ticker="TMX")
    od = compute(det)
    tmd, sgd = od["c4_tm_level"].values, od["c4_tm_sig"].values
    abv = tmd > sgd
    crosses = [i for i in range(TM_START_BAR, len(tmd)) if not np.isnan(tmd[i - 1]) and abv[i] != abv[i - 1] and tmd[i] != sgd[i]]
    fc = crosses[0]
    first_is_normal = abs(tmd[fc] - sgd[fc]) < TM_STRONG_GAP and abv[fc] and od["c4_tm_trend_dir"].iloc[TM_START_BAR] == -1
    td_d, nb_d, nbr_d = _ref_tm_trend(tmd, sgd, TM_START_BAR)
    okd2 = ~np.isnan(tmd)
    add("tm: deterministic path — trendDir / newBull / newBear equal the literal §3.2 loop", first_is_normal
        and (od["c4_tm_trend_dir"].values[okd2] == td_d[okd2]).all() and (od["c4_tm_new_bull"].values[okd2] == nb_d[okd2]).all()
        and (od["c4_tm_new_bear"].values[okd2] == nbr_d[okd2]).all())
    add("tm: negative — the first gated normal cross bar keeps the latched sign (trendDir −1, not sign(TM − Sig) = +1)",
        first_is_normal and od["c4_tm_trend_dir"].iloc[fc] == -1 and od["c4_tm_trend_dir"].iloc[fc - 1] == -1
        and (od["c4_tm_trend_dir"].iloc[TM_START_BAR:fc] == -1).all(), negative=True)
    add("tm: the bar after that cross is confirmedBull → trendDir +1 and newBull = 1 (trendDir[1] was −1)",
        first_is_normal and od["c4_tm_trend_dir"].iloc[fc + 1] == 1 and od["c4_tm_new_bull"].iloc[fc + 1] == 1
        and od["c4_tm_new_bull"].iloc[fc] == 0)
    add("tm: negative — a signal-less bar after a latched sign never re-reads sign(TM − Sig)",
        (od["c4_tm_trend_dir"].iloc[TM_START_BAR + 1:fc].values == od["c4_tm_trend_dir"].iloc[TM_START_BAR:fc - 1].values).all()
        and (np.sign(tmd[fc] - sgd[fc]) != od["c4_tm_trend_dir"].iloc[fc]), negative=True)

    # ---------------- Ready-Aim-Fire ----------------
    g = bars
    h, l, c = g["high"], g["low"], g["close"]
    ks = [((_ema(_fast_k(h, l, c, K), s).clip(-100, 100) - 50) / RAF_NORM) for K, s in RAF_STOCH]
    k1, k2, k3 = [k.values for k in ks]
    sc_ref = _ref_raf_sc(k1, k2)                                  # NaN warm-up: comparisons false, no cross (platform)
    stage_ref = np.sign(sc_ref) * np.minimum(np.abs(sc_ref), 2)
    valid = ~np.isnan(k3)
    add("raf: vectorised SC counter equals the literal §3.2 loop", np.allclose(out["c4_raf_stage"].values[valid], stage_ref[valid]))
    st = out["c4_raf_stage"].values
    add("raf: Ready Buy (+1) and Aim Buy (+2) and Ready/Aim Sell both occur", (st == 1).any() and (st == 2).any() and (st == -1).any() and (st == -2).any())
    # NEGATIVE (on compute()'s own output): a k1 cross-up while k2 > 0 must not raise the counter — in the k2 > 0 regime
    # SC = min(0, SC[1]) + CountChg with CountChg ∈ {−1, 0}, so the stage is ≤ 0 on every such bar and never rises
    cu = (k1 >= k2) & (np.roll(k1, 1) < np.roll(k2, 1)); cu[0] = False
    wrong = cu & (k2 > 0) & (np.roll(k2, 1) > 0) & valid
    st_prev = np.roll(st, 1)
    add("raf: negative — a k1 cross-up with k2 > 0 never raises the output stage, which stays ≤ 0 while k2 > 0",
        wrong.any() and (st[wrong] <= st_prev[wrong]).all() and (st[valid & (k2 > 0)] <= 0).all(), negative=True)
    # NEGATIVE (on compute()'s own output): SC resets at a k2 sign change
    flip = (k2 > 0) != (np.roll(k2, 1) > 0); flip[0] = False
    add("raf: negative — the output stage is 0 on every k2 sign-change bar", flip[valid].any() and (st[flip & valid] == 0).all(), negative=True)
    # Fisher and Fire
    x = 0.5 * np.log((1 + k3) / (1 - k3))
    f_ref = _fisher(x)
    add("raf: Fisher line equals f = 0.5·ln((1+k3)/(1−k3)) + 0.5·f[1]", np.allclose(out["c4_raf_fisher"].values[valid], f_ref[valid]))
    fire = out["c4_raf_fire"].values
    s_now = np.sign(np.diff(f_ref, prepend=np.nan)); s_prev = np.roll(s_now, 1)
    up = (s_now > s_prev); dn = (s_now < s_prev)
    add("raf: MajorBuy where the slope turns up, MajorSell where it turns down", (fire[valid][3:] == np.where(up, 1, np.where(dn, -1, 0))[valid][3:]).all()
        and up[valid].any() and dn[valid].any())
    cont = (s_now == s_prev) & valid
    add("raf: negative — a bar whose slope continues carries no Fire event", cont.any() and (fire[cont] == 0).all(), negative=True)
    ext = out["c4_raf_extreme"].values
    f1 = np.roll(f_ref, 1)
    add("raf: extreme flag = sign where |f[1]| >= 1.2, else 0", (ext[valid][2:] == np.where(f1 >= 1.2, 1, np.where(f1 <= -1.2, -1, 0))[valid][2:]).all() and (ext == 1).any() and (ext == -1).any())
    mildf = (np.abs(f1) < 1.2) & valid
    add("raf: negative — |f[1]| < 1.2 bars carry no extreme flag", mildf.any() and (ext[mildf] == 0).all(), negative=True)
    sig = out["c4_raf_signal"].values
    add("raf: default scan signal requires Fire ∧ f[1] beyond ±1.2 ∧ |SC| ≥ 2",
        (sig[sig == 1].size == 0 or ((fire[sig == 1] == 1) & (f1[sig == 1] < -1.2) & (sc_ref[sig == 1] >= 2)).all())
        and (sig[sig == -1].size == 0 or ((fire[sig == -1] == -1) & (f1[sig == -1] > 1.2) & (sc_ref[sig == -1] <= -2)).all()))
    nosig = valid & (fire == 1) & (sc_ref < 2)
    add("raf: negative — MajorBuy with SC < 2 is not a scan Buy", nosig.any() and (sig[nosig] != 1).all(), negative=True)

    # ---------------- HiLo Elite ----------------
    d_ref = _ema(_ema(_fast_k(h, l, c, HILO_P1), HILO_P3), HILO_P2).values
    add("hilo: SlowD = EMA3(EMA3(FastK99))", np.allclose(out["c4_hilo_slowd"].values, d_ref, equal_nan=True))
    th_ref = _ref_hilo_thrust(d_ref)
    dv = ~np.isnan(d_ref)
    add("hilo: vectorised thrust equals the literal §3.3–3.5 loop", np.allclose(out["c4_hilo_thrust"].values[dv], th_ref[dv]))
    th = out["c4_hilo_thrust"].values
    add("hilo: thrust takes both +1 and -1", (th == 1).any() and (th == -1).any())
    # hand-designed SlowD path fed through compute() (bars built by _hilo_path_bars so the Daily-preset SlowD follows it
    # exactly after a 99-bar warm-up at 50). Every assertion below reads compute()'s output, not the reference loop.
    #   step  SlowD[1] → SlowD   what §3.3–3.5 say
    #   1     50   → 47      crosses below OB_7 = 47.5 → anySell → −1 (Δ −3: no ROC)
    #   2     47   → 47.3    no OS rung in (47, 47.3], Δ +0.3 → carries −1                       (negative: rising, no rung)
    #   3     47.3 → 51.7    crosses above OS_12 = 51.65 → +1; Δ 4.4 < 4.45 so the ladder is the ONLY source
    #   4     51.7 → 52.5    no rung, Δ +0.8 → carries +1
    #   5     52.5 → 52.0    no OB rung in [52, 52.5), Δ −0.5, DoubleSell needs ≤ 46.7 → carries +1 (negative: falling, no rung)
    #   6     52   → 50      crosses below OB_8 = 50.4 → −1
    #   7     50   → 45      crosses below OB_7/OB_6 and OSSell2 (Δ −5) → −1 (already)
    #   8     45   → 49      no OS rung in (45, 49], Δ +4 < 4.45 (OSBuy), < 5.05 (OSBuy2), 49 < 1.42·45 → carries −1
    #                                                                                            (negative: ROC below threshold)
    #   9     49   → 45      crosses below OB_7/OB_6 → −1 (already)
    #   10    45   → 50      no OS rung in (45, 50]; OSBuy: 36 ≤ 50 ∧ Δ 5 ≥ 4.45 → +1 by the ROC trigger ALONE
    path = [47.0, 47.3, 51.7, 52.5, 52.0, 50.0, 45.0, 49.0, 45.0, 50.0]
    hb = _hilo_path_bars(path)
    oh = compute(hb)
    sd_p = oh["c4_hilo_slowd"].values[HILO_P1 - 1:]                 # [50 (seed), path...]
    th_p = oh["c4_hilo_thrust"].values[HILO_P1:]                    # thrust on the path bars, steps 1..10
    add("hilo: designed bars reproduce the SlowD path through compute() (|err| < 1e-9) and warm-up rows are NaN",
        np.allclose(sd_p, [50.0] + path, atol=1e-9) and np.isnan(oh["c4_hilo_slowd"].values[:HILO_P1 - 1]).all())
    add("hilo: SlowD crossing below OB_7 = 47.5 flips thrust to −1 (step 1)", th_p[0] == -1)
    add("hilo: negative — a rising bar crossing no rung with no ROC trigger does not flip (step 2 carries −1)", th_p[1] == -1, negative=True)
    add("hilo: SlowD crossing above OS_12 = 51.65 with Δ < 4.45 flips thrust to +1 by the ladder alone (step 3)", th_p[2] == 1)
    add("hilo: negative — a falling bar crossing no OB rung, no ROC, no DoubleSell does not flip (step 5 carries +1)",
        th_p[3] == 1 and th_p[4] == 1, negative=True)
    add("hilo: SlowD crossing below OB_8 = 50.4 flips thrust to −1 (step 6)", th_p[5] == -1 and th_p[6] == -1)
    add("hilo: negative — Δ = +4 at SlowD 49 crosses no rung and is below the OSBuy threshold 4.45 → carries −1 (step 8)",
        th_p[7] == -1 and th_p[8] == -1, negative=True)
    add("hilo: OSBuy ROC trigger alone (36 ≤ SlowD ∧ Δ ≥ 4.45, no rung crossed) flips thrust to +1 (step 10)", th_p[9] == 1)
    add("hilo: designed path — compute() thrust equals the literal §3.3–3.5 loop on the same SlowD",
        np.allclose(th_p, _ref_hilo_thrust(oh["c4_hilo_slowd"].values)[HILO_P1:]))
    band = out["c4_hilo_band"].values
    add("hilo: band −1 for SlowD ≤ 40, 0 inside (40, 60), +1 for ≥ 60",
        (band[dv] == np.where(d_ref[dv] <= 40, -1, np.where(d_ref[dv] >= 60, 1, 0))).all() and (band == -1).any() and (band == 0).any() and (band == 1).any())
    midb = dv & (d_ref > 40) & (d_ref < 60)
    add("hilo: negative — mid-band SlowD carries band 0", midb.any() and (band[midb] == 0).all(), negative=True)

    # ---------------- no look-ahead ----------------
    cut = bars.iloc[:-37]                                        # ends on a Wednesday → last partial week must be ignored
    o_cut = compute(cut).set_index("trade_date")
    full = o.reindex(o_cut.index)
    last_fri = o_cut.index[o_cut.index.dayofweek == 4].max()
    upto = o_cut.index <= last_fri
    same = np.allclose(o_cut.loc[upto, COLUMNS].values, full.loc[upto, COLUMNS].values, equal_nan=True)
    add("no-look-ahead: appending future bars does not change any earlier row (through the last completed week)", same)
    # the partial-week rows of the truncated run must equal the prior Friday's weekly values
    tail = o_cut.index > last_fri
    add("no-look-ahead: rows inside the partial last week carry the prior completed week's TM/Sig",
        np.allclose(o_cut.loc[tail, ["c4_tm_level", "c4_tm_sig"]].values.astype(float), np.tile(o_cut.loc[last_fri, ["c4_tm_level", "c4_tm_sig"]].values.astype(float), (int(tail.sum()), 1))))
    daily_cols = [c_ for c_ in COLUMNS if not c_.startswith("c4_tm")]
    add("no-look-ahead: daily indicators identical on every overlapping row",
        np.allclose(o_cut[daily_cols].values, full[daily_cols].values, equal_nan=True))
    # multi-ticker: a second ticker with missing days does not disturb the first
    two = pd.concat([bars, _bars(close[::-1], ticker="ZZZ").iloc[::3]], ignore_index=True)
    o2 = compute(two)
    o2a = o2[o2["ticker"] == "SYN"].set_index("trade_date")
    add("multi-ticker: adding a second ticker leaves the first ticker's rows unchanged", np.allclose(o2a[COLUMNS].values, o[COLUMNS].values, equal_nan=True))
    return res


def _sample(n_tickers: int) -> None:
    import pyarrow.parquet as pq
    root = Path(__file__).resolve().parents[4]
    path = root / "lake" / "s1_panel_v1" / "panel.parquet"
    tickers = pq.read_table(path, columns=["ticker"]).column("ticker").unique().to_pylist()
    rng = np.random.default_rng(7)
    pick = sorted(rng.choice(np.sort(np.array(tickers)), size=n_tickers, replace=False).tolist())
    panel = pd.read_parquet(path, columns=OHLCV, filters=[("ticker", "in", pick)])
    t0 = time.time()
    out = compute(panel)
    dt = time.time() - t0
    print(f"sample: {n_tickers} tickers, {len(out):,} rows, runtime {dt:.1f}s")
    print(f"{'column':<18}{'nonmiss':>9}{'min':>12}{'median':>12}{'max':>12}")
    for col in COLUMNS:
        s = out[col]
        print(f"{col:<18}{s.notna().mean():>9.3f}{s.min():>12.4f}{s.median():>12.4f}{s.max():>12.4f}")


if __name__ == "__main__":
    if "--sample" in sys.argv:
        _sample(int(sys.argv[sys.argv.index("--sample") + 1]))
    else:
        results = test_spec()
        for r in results:
            print(f"[{'PASS' if r['passed'] else 'FAIL'}]{' (neg)' if r['negative'] else '      '} {r['name']}")
        npass = sum(r["passed"] for r in results)
        print(f"{npass}/{len(results)} passed, {sum(r['negative'] for r in results)} negative cases -> {'PASS' if npass == len(results) else 'FAIL'}")
        sys.exit(0 if npass == len(results) else 1)
