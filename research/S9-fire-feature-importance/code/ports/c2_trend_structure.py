"""S9 cluster C2 — Trend structure, read on the daily bar from completed bars only.

Specs implemented (section 3 "Computation" of each, verbatim; all on the chart aggregation = daily):
  SU  = domains/technical-systems/simpler/indicators/squeeze-ultra.md          ("Trend structure" block of s3)
  SC  = domains/technical-systems/simpler/indicators/sam-cloud-multi-ma.md    (Sam Cloud, s3)
  B3  = domains/technical-systems/simpler/indicators/big3-squeeze.md          (Slopes / Stacks / conditions 6-14 / Entry zones, s3)
  ATR = domains/technical-systems/simpler/indicators/hg-atr-trailing-stops.md (study A, s A3, default inputs)

Conventions (S1b-v2 `s1b2_fire.py`, inherited): EMA_n = pandas ewm(span=n, adjust=False) seeded on the first close;
SMA_n = rolling(n).mean() with min_periods = n; TrueRange = max(high, close[1]) - min(low, close[1]);
ATR14 = 14-bar simple mean of TrueRange (= B3's `SMA_14(TrueRange)`); everything per ticker on trade_date ascending.
"Rising"/"falling" is strict versus the previous bar; equality is neither (B3 s3: "a flat MA ... scores neither").
Every value on a (ticker, trade_date) row uses only rows with trade_date <= that date. No outcome column is read.
No weekly bar is needed: every C2 element is defined by its spec on the chart aggregation.

OUTPUT COLUMNS (booleans are 0/1 floats; three-way signs are -1/0/+1 floats; NaN where any input is in warm-up)
  c2_stack_bull       = 1 if EMA8 > EMA13 > EMA21                                          [SU s3 `isBullish`]
  c2_stack_bear       = 1 if EMA8 < EMA13 < EMA21 and close <= SMA50                       [SU s3 `isBearish`; the SMA50 test is bear-side only]
  c2_sloping_up       = 1 if EMA13 > EMA13[1] and EMA21 > EMA21[1]                         [SU s3 `isSlopingUp`]
  c2_sloping_down     = 1 if EMA13 < EMA13[1] and EMA21 < EMA21[1]                         [SU s3 `isSlopingDown`]
  c2_cloud_green      = 1 if EMA20 > SMA50 (Fast EXPONENTIAL 20 vs Slow SIMPLE 50; no hysteresis)  [SC s2-s3]
  c2_ema21_slope      = sign(EMA21 - EMA21[1])   (+1 rising, -1 falling, 0 flat)           [B3 s3 "Slopes"; Trend pillar]
  c2_sma50_slope      = sign(SMA50 - SMA50[1])                                              [B3 s3 "Slopes"]
  c2_sma200_slope     = sign(SMA200 - SMA200[1])                                            [B3 s3 "Slopes"]
  c2_b3_stack4        = +1 if EMA5 > EMA8 > EMA21 > EMA34; -1 if EMA5 < EMA8 < EMA21 < EMA34; else 0   [B3 s3 "Stacks", the 4-stack term of SP / SN]
  c2_b3_sp            = 1 if EMA5 > EMA8 > EMA21 > EMA34 and EMA21 > SMA50 and EMA8 > SMA200 and close > SMA200 and SMA50 rising   [B3 s3 `SP`]
  c2_b3_sn            = 1 if EMA5 < EMA8 < EMA21 < EMA34 and EMA21 < SMA50                 [B3 s3 `SN` (asymmetric: no SMA200 / slope extras)]
  c2_close_vs_ema21   = sign(close - EMA21)    (+1 = bull condition 6, -1 = bear mirror)    [B3 s3 conditions 6 / bear 6]
  c2_close_vs_sma50   = sign(close - SMA50)                                                 [B3 s3 condition 7]
  c2_close_vs_sma200  = sign(close - SMA200)                                                [B3 s3 condition 8]
  c2_ema8_vs_ema21    = sign(EMA8 - EMA21)                                                  [B3 s3 condition 9]
  c2_ema8_vs_sma50    = sign(EMA8 - SMA50)                                                  [B3 s3 condition 10]
  c2_ema8_vs_sma200   = sign(EMA8 - SMA200)                                                 [B3 s3 condition 11]
  c2_ema21_vs_sma50   = sign(EMA21 - SMA50)                                                 [B3 s3 condition 12]
  c2_ema21_vs_sma200  = sign(EMA21 - SMA200)                                                [B3 s3 condition 13]
  c2_sma50_vs_sma200  = sign(SMA50 - SMA200)                                                [B3 s3 condition 14]
  c2_atrs_from_ema21  = (close - EMA21) / SMA_14(TrueRange)                                 [B3 s3 "Entry zones" `atrsFromEMA`]
  c2_zone_buy_125     = 1 if atrsFromEMA <= 1.25   (one-sided, as the spec: any bar at or below the EMA qualifies)   [B3 s3 `BUYZONE` zone term]
  c2_zone_sell_125    = 1 if atrsFromEMA >= -1.25                                           [B3 s3 `SELLZONE` zone term]
  c2_atr_stop_side    = +1 long / -1 short state of the ATRTrailingStop(trailType=modified, ATRPeriod=9, ATRFactor=2.9,
                        firstTrade=long, averageType=EXPONENTIAL) after the bar's close; NaN before the first valid `loss`   [ATR s A2-A3]
      TR_mod = max(HiLo, HRef, LRef), HiLo = min(H-L, 1.5*SMA_9(H-L)),
      HRef = H-C[1] if L <= H[1] else (H-C[1]) - 0.5*(L-H[1]),  LRef = C[1]-L if H >= L[1] else (C[1]-L) - 0.5*(L[1]-H);
      loss = 2.9 * EMA_9(TR_mod);  init -> long, trail = C - loss;
      long:  C > trail[1] -> long,  trail = max(trail[1], C - loss); else short, trail = C + loss;
      short: C < trail[1] -> short, trail = min(trail[1], C + loss); else long,  trail = C - loss.

AMBIGUITY (minimal choices, none of them in the spec text):
  1. EMA warm-up: the specs are silent on when an EMA is "valid" (SU s5 says only "at least ... L bars"). Choice: an EMA_n and every
     column that uses it are NaN for the first n-1 bars of a ticker (the EMA needs n observations, like an SMA_n); the ewm seed
     (first close) still influences early values after that. Slopes need one more bar. SMA_n uses min_periods = n (NaN before).
  2. B3 "price location relative to the 5/8/21/34 EMAs and 50/200 SMAs": s3 states close vs EMA21 / SMA50 / SMA200 only
     (conditions 6-8); close vs EMA5 / EMA8 / EMA34 appears nowhere in s3, so it is not emitted. Structure is carried by SP, SN,
     the 4-stack sign, and conditions 6-14 as signed comparisons (each bull/bear pair is a mirror, so one sign column carries both).
  3. B3 `BUYZONE` = B3Score > 14 and sqz and atrsFromEMA <= 1.25. The score and the squeeze dot are C3 objects (HYPOTHESIS s3);
     C2 carries the zone term alone (`c2_zone_buy_125`, and its mirror `c2_zone_sell_125`). The full label is the AND with C3's
     score and squeeze columns. Only the 1.25 limit is emitted (the task lists 1.25; 1.5 is BUYZONE2).
  4. The trailing stop uses the HG study's defaults (9 x 2.9, modified, EMA, firstTrade long) as instructed. B3's own ATRBULL /
     ATRBEAR use 9 x 2.4 (same algorithm) and belong to the C3 score; they are not emitted here.
  5. Modified TR: SMA_9(H-L) uses min_periods = 9, so TR_mod is NaN on the first 8 bars (and bar 0, no prior close). `loss` is
     taken as valid from the first bar where EMA_9(TR_mod) has 9 observations (ambiguity 1 applied to that EMA); the state
     machine initialises there. The side emitted on bar t is the state after bar t's close (the plot colour of bar t).
  6. Flip on equality: "C > trail[1] -> stay long, else short" is taken literally (C == trail[1] flips), symmetric on the short side.
  7. A NaN close inside a ticker (none in the panel) would carry the previous trail and state and emit NaN for that bar's side.
  8. Bars are unadjusted; a split appears as a jump. Nothing is adjusted here (the specs compute on the chart's bars as given).
  9. `atrsFromEMA` when SMA_14(TrueRange) = 0 (a halted or frozen name: 14 identical bars with zero range, e.g. RSX 2022-03) is
     undefined; it and both zone flags are NaN there rather than +/-inf. Near-zero ATRs on flat tapes (money-market ETFs) give
     legitimately large |atrsFromEMA|; they are left as computed.

NOT COMPUTABLE from daily OHLCV: nothing in this cluster. (The Multi MA half of SC and the B3 lower-pane display items — arrows,
labels, colours — are drawing, not state, and carry no feature.)

Usage:
    ~/.venvs/quant-brain-py311/bin/python research/S9-fire-feature-importance/code/ports/c2_trend_structure.py               # test_spec
    ~/.venvs/quant-brain-py311/bin/python research/S9-fire-feature-importance/code/ports/c2_trend_structure.py --sample 40   # panel sample
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

KEY = "c2_"
COLUMNS = [
    "c2_stack_bull", "c2_stack_bear", "c2_sloping_up", "c2_sloping_down",
    "c2_cloud_green",
    "c2_ema21_slope", "c2_sma50_slope", "c2_sma200_slope",
    "c2_b3_stack4", "c2_b3_sp", "c2_b3_sn",
    "c2_close_vs_ema21", "c2_close_vs_sma50", "c2_close_vs_sma200",
    "c2_ema8_vs_ema21", "c2_ema8_vs_sma50", "c2_ema8_vs_sma200",
    "c2_ema21_vs_sma50", "c2_ema21_vs_sma200", "c2_sma50_vs_sma200",
    "c2_atrs_from_ema21", "c2_zone_buy_125", "c2_zone_sell_125",
    "c2_atr_stop_side",
]
ZONE = 1.25                     # B3 s3 BUYZONE / SELLZONE limit
ATR_PERIOD, ATR_FACTOR = 9, 2.9  # ATR s A2 defaults (trailType modified, averageType EXPONENTIAL, firstTrade long)
HILO_CAP = 1.5                  # ATR s A3 HiLo cap
PANEL = Path(__file__).resolve().parents[4] / "lake" / "s1_panel_v1" / "panel.parquet"


# ----------------------------------------------------------------------------------------------------------------------
# per-ticker primitives (all past-only)
# ----------------------------------------------------------------------------------------------------------------------
def _ema(x: pd.Series, n: int) -> pd.Series:
    """EMA_n, ewm(span=n, adjust=False); NaN for the first n-1 bars (AMBIGUITY 1)."""
    e = x.ewm(span=n, adjust=False).mean()
    e.iloc[: n - 1] = np.nan
    return e


def _sma(x: pd.Series, n: int) -> pd.Series:
    return x.rolling(n, min_periods=n).mean()


def _true_range(h: pd.Series, l: pd.Series, c: pd.Series) -> pd.Series:
    pc = c.shift(1)
    return pd.concat([h, pc], axis=1).max(axis=1) - pd.concat([l, pc], axis=1).min(axis=1)


def _modified_tr(h: pd.Series, l: pd.Series, c: pd.Series, n: int = ATR_PERIOD) -> pd.Series:
    """ATR s A3 modified true range."""
    h1, l1, c1 = h.shift(1), l.shift(1), c.shift(1)
    hilo = np.minimum(h - l, HILO_CAP * _sma(h - l, n))
    href = np.where(l <= h1, h - c1, (h - c1) - 0.5 * (l - h1))
    lref = np.where(h >= l1, c1 - l, (c1 - l) - 0.5 * (l1 - h))
    out = pd.concat([hilo, pd.Series(href, index=h.index), pd.Series(lref, index=h.index)], axis=1).max(axis=1, skipna=False)
    return out


def _atr_stop(close: np.ndarray, loss: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """ATR s A3 state machine. Returns (side, trail): side +1 long / -1 short after the bar's close, NaN before init."""
    n = len(close)
    side = np.full(n, np.nan)
    trail = np.full(n, np.nan)
    state = 0
    prev_trail = np.nan
    for i in range(n):
        c, ls = close[i], loss[i]
        if state == 0:
            if not (np.isnan(ls) or np.isnan(c)):
                state = 1
                prev_trail = c - ls
                trail[i] = prev_trail
                side[i] = 1.0
            continue
        if np.isnan(c) or np.isnan(ls):        # AMBIGUITY 7: carry, emit NaN
            trail[i] = prev_trail
            continue
        if state == 1:
            if c > prev_trail:
                prev_trail = max(prev_trail, c - ls)
            else:
                state = -1
                prev_trail = c + ls
        else:
            if c < prev_trail:
                prev_trail = min(prev_trail, c + ls)
            else:
                state = 1
                prev_trail = c - ls
        trail[i] = prev_trail
        side[i] = float(state)
    return side, trail


def _sign(a: pd.Series, b: pd.Series) -> pd.Series:
    d = a - b
    return pd.Series(np.sign(d.values), index=a.index).where(d.notna())


def _flag(cond: pd.Series, *inputs: pd.Series) -> pd.Series:
    """0/1 float, NaN where any input is NaN."""
    ok = pd.concat(inputs, axis=1).notna().all(axis=1)
    return cond.astype(float).where(ok)


def indicators(g: pd.DataFrame) -> pd.DataFrame:
    """All intermediate series for ONE ticker sorted by trade_date (used by compute and by test_spec)."""
    c, h, l = g["close"], g["high"], g["low"]
    out = pd.DataFrame(index=g.index)
    for n in (5, 8, 13, 20, 21, 34):
        out[f"ema{n}"] = _ema(c, n)
    for n in (50, 200):
        out[f"sma{n}"] = _sma(c, n)
    out["atr14"] = _sma(_true_range(h, l, c), 14)
    out["tr_mod"] = _modified_tr(h, l, c)
    out["loss"] = ATR_FACTOR * _ema(out["tr_mod"].where(out["tr_mod"].notna()), ATR_PERIOD)
    # _ema masks the first n-1 *rows*; for tr_mod the count must start at its first valid bar (AMBIGUITY 5)
    first_valid = out["tr_mod"].first_valid_index()
    if first_valid is not None:
        pos = out.index.get_loc(first_valid)
        e = out["tr_mod"].ewm(span=ATR_PERIOD, adjust=False).mean()
        e.iloc[: pos + ATR_PERIOD - 1] = np.nan
        out["loss"] = ATR_FACTOR * e
    side, trail = _atr_stop(c.values.astype(float), out["loss"].values.astype(float))
    out["atr_side"], out["atr_trail"] = side, trail
    return out


def _features(g: pd.DataFrame) -> pd.DataFrame:
    ind = indicators(g)
    c = g["close"]
    e5, e8, e13, e20, e21, e34 = (ind[f"ema{n}"] for n in (5, 8, 13, 20, 21, 34))
    s50, s200, atr14 = ind["sma50"], ind["sma200"], ind["atr14"]
    e13p, e21p, s50p, s200p = e13.shift(1), e21.shift(1), s50.shift(1), s200.shift(1)
    f = pd.DataFrame(index=g.index)
    # --- SU s3 trend structure
    f["c2_stack_bull"] = _flag((e8 > e13) & (e13 > e21), e8, e13, e21)
    f["c2_stack_bear"] = _flag((e8 < e13) & (e13 < e21) & (c <= s50), e8, e13, e21, s50)
    f["c2_sloping_up"] = _flag((e13 > e13p) & (e21 > e21p), e13p, e21p)
    f["c2_sloping_down"] = _flag((e13 < e13p) & (e21 < e21p), e13p, e21p)
    # --- SC s3
    f["c2_cloud_green"] = _flag(e20 > s50, e20, s50)
    # --- B3 s3 slopes (Trend pillar)
    f["c2_ema21_slope"] = _sign(e21, e21p)
    f["c2_sma50_slope"] = _sign(s50, s50p)
    f["c2_sma200_slope"] = _sign(s200, s200p)
    # --- B3 s3 stacks (Structure pillar)
    bull4 = (e5 > e8) & (e8 > e21) & (e21 > e34)
    bear4 = (e5 < e8) & (e8 < e21) & (e21 < e34)
    f["c2_b3_stack4"] = _flag(bull4, e5, e8, e21, e34) - _flag(bear4, e5, e8, e21, e34)
    f["c2_b3_sp"] = _flag(bull4 & (e21 > s50) & (e8 > s200) & (c > s200) & (s50 > s50p), e5, e8, e21, e34, s50, s200, s50p)
    f["c2_b3_sn"] = _flag(bear4 & (e21 < s50), e5, e8, e21, e34, s50)
    # --- B3 s3 conditions 6-14 as signed comparisons
    f["c2_close_vs_ema21"] = _sign(c, e21)
    f["c2_close_vs_sma50"] = _sign(c, s50)
    f["c2_close_vs_sma200"] = _sign(c, s200)
    f["c2_ema8_vs_ema21"] = _sign(e8, e21)
    f["c2_ema8_vs_sma50"] = _sign(e8, s50)
    f["c2_ema8_vs_sma200"] = _sign(e8, s200)
    f["c2_ema21_vs_sma50"] = _sign(e21, s50)
    f["c2_ema21_vs_sma200"] = _sign(e21, s200)
    f["c2_sma50_vs_sma200"] = _sign(s50, s200)
    # --- B3 s3 entry zones
    atrs = ((c - e21) / atr14).where(atr14 > 0)     # AMBIGUITY 9: undefined (NaN) when the 14-bar TR average is zero
    f["c2_atrs_from_ema21"] = atrs
    f["c2_zone_buy_125"] = _flag(atrs <= ZONE, atrs)
    f["c2_zone_sell_125"] = _flag(atrs >= -ZONE, atrs)
    # --- ATR s A3
    f["c2_atr_stop_side"] = ind["atr_side"]
    return f[COLUMNS]


# ----------------------------------------------------------------------------------------------------------------------
def compute(panel: pd.DataFrame) -> pd.DataFrame:
    """['ticker','trade_date'] + COLUMNS for every input row, ordered by (ticker, trade_date). Reads only OHLC."""
    df = panel[["ticker", "trade_date", "open", "high", "low", "close", "volume"]].copy()
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    df = df.sort_values(["ticker", "trade_date"], kind="mergesort").reset_index(drop=True)
    parts = []
    for _, g in df.groupby("ticker", sort=False):
        parts.append(_features(g))
    feats = pd.concat(parts).reindex(df.index)
    out = pd.concat([df[["ticker", "trade_date"]], feats.astype("float64")], axis=1)
    return out


# ----------------------------------------------------------------------------------------------------------------------
# test_spec — synthetic bars; every indicator gets its defining condition, a negative case, and a no-look-ahead check
# ----------------------------------------------------------------------------------------------------------------------
def _bars(close: np.ndarray, rng_seed: int = 0, spread: float = 0.01, start="2020-01-01") -> pd.DataFrame:
    n = len(close)
    rng = np.random.default_rng(rng_seed)
    hi = close * (1 + spread * (0.5 + rng.random(n)))
    lo = close * (1 - spread * (0.5 + rng.random(n)))
    return pd.DataFrame({"ticker": "T", "trade_date": pd.date_range(start, periods=n, freq="B"),
                         "open": close, "high": hi, "low": lo, "close": close, "volume": 1e6})


def _bars_hl(close, high, low, start="2020-01-01") -> pd.DataFrame:
    n = len(close)
    return pd.DataFrame({"ticker": "T", "trade_date": pd.date_range(start, periods=n, freq="B"),
                         "open": close, "high": high, "low": low, "close": close, "volume": 1e6})


def test_spec() -> list[dict]:
    T: list[dict] = []

    def rec(name, passed, negative=False):
        T.append({"name": name, "passed": bool(passed), "negative": bool(negative)})

    n = 320
    up = 100.0 * (1.003 ** np.arange(n))                # steady uptrend
    dn = 200.0 * (0.997 ** np.arange(n))                # steady downtrend
    flat = np.full(n, 100.0)
    fu, fd, ff = compute(_bars(up)), compute(_bars(dn)), compute(_bars(flat))
    last = -1

    # SU stack + slopes
    rec("SU isBullish: uptrend -> stack_bull=1", fu["c2_stack_bull"].iloc[last] == 1)
    rec("SU isBullish: downtrend -> stack_bull=0", fu is not None and fd["c2_stack_bull"].iloc[last] == 0, negative=True)
    rec("SU isBearish: downtrend (close<=SMA50) -> stack_bear=1", fd["c2_stack_bear"].iloc[last] == 1)
    rec("SU isBearish: uptrend -> stack_bear=0", fu["c2_stack_bear"].iloc[last] == 0, negative=True)
    # bear-side SMA50 test: bearish EMA order but close > SMA50 must NOT be stack_bear (data-driven construction)
    v = np.concatenate([dn[:300], dn[300] * np.array([1.08])])   # one-bar jump ~8% off a long decline: above SMA50, EMAs still bearish
    gb = _bars(v); ind = indicators(gb.sort_values("trade_date")); fb = compute(gb)
    i = len(v) - 1
    pre = (ind["ema8"].iloc[i] < ind["ema13"].iloc[i] < ind["ema21"].iloc[i]) and (v[i] > ind["sma50"].iloc[i])
    rec("SU isBearish: EMA8<EMA13<EMA21 but close>SMA50 -> stack_bear=0 (precondition holds)", pre and fb["c2_stack_bear"].iloc[i] == 0, negative=True)
    rec("SU isSlopingUp: uptrend -> 1; downtrend -> 0", fu["c2_sloping_up"].iloc[last] == 1 and fd["c2_sloping_up"].iloc[last] == 0)
    rec("SU isSlopingUp: flat EMAs -> 0", ff["c2_sloping_up"].iloc[last] == 0, negative=True)
    rec("SU isSlopingDown: downtrend -> 1; uptrend -> 0", fd["c2_sloping_down"].iloc[last] == 1 and fu["c2_sloping_down"].iloc[last] == 0)
    rec("SU isSlopingDown: flat EMAs -> 0", ff["c2_sloping_down"].iloc[last] == 0, negative=True)
    # a single up-bar after a decline: EMA13 up-tick but EMA21 still falling? (spec requires BOTH rising) -> construct and verify
    v2 = np.concatenate([dn[:300], dn[300] * np.array([1.03])])
    ind2 = indicators(_bars(v2)); f2 = compute(_bars(v2)); j = len(v2) - 1
    pre2 = (ind2["ema13"].iloc[j] > ind2["ema13"].iloc[j - 1]) and (ind2["ema21"].iloc[j] < ind2["ema21"].iloc[j - 1])
    rec("SU isSlopingUp: EMA13 rising but EMA21 falling -> 0 (precondition holds)", pre2 and f2["c2_sloping_up"].iloc[j] == 0, negative=True)

    # Sam Cloud
    rec("SC cloud: EMA20>SMA50 in uptrend -> 1", fu["c2_cloud_green"].iloc[last] == 1)
    rec("SC cloud: downtrend -> 0", fd["c2_cloud_green"].iloc[last] == 0, negative=True)
    rec("SC cloud: equal (flat) -> 0 (strict >)", ff["c2_cloud_green"].iloc[last] == 0, negative=True)

    # B3 slopes
    for col in ("c2_ema21_slope", "c2_sma50_slope", "c2_sma200_slope"):
        rec(f"B3 slope {col}: up -> +1, down -> -1", fu[col].iloc[last] == 1 and fd[col].iloc[last] == -1)
        rec(f"B3 slope {col}: flat -> 0 (neither rising nor falling)", ff[col].iloc[last] == 0, negative=True)

    # B3 stacks
    rec("B3 SP: full uptrend -> sp=1, stack4=+1", fu["c2_b3_sp"].iloc[last] == 1 and fu["c2_b3_stack4"].iloc[last] == 1)
    rec("B3 SP: downtrend -> sp=0", fd["c2_b3_sp"].iloc[last] == 0, negative=True)
    rec("B3 SN: full downtrend -> sn=1, stack4=-1", fd["c2_b3_sn"].iloc[last] == 1 and fd["c2_b3_stack4"].iloc[last] == -1)
    rec("B3 SN: uptrend -> sn=0", fu["c2_b3_sn"].iloc[last] == 0, negative=True)
    rec("B3 stack4: flat -> 0", ff["c2_b3_stack4"].iloc[last] == 0, negative=True)
    # V-shape: after a 300-bar decline, a 40-bar rally gives a bull 4-stack while SMA50 still falls / EMA8 <= SMA200 -> SP must be 0
    vv = np.concatenate([dn[:300], dn[299] * (1.01 ** np.arange(1, 41))])
    indv = indicators(_bars(vv)); fv = compute(_bars(vv))
    cand = fv.index[(fv["c2_b3_stack4"] == 1) & ((fv["c2_sma50_slope"] < 0) | (fv["c2_ema8_vs_sma200"] < 0) | (fv["c2_close_vs_sma200"] < 0) | (fv["c2_ema21_vs_sma50"] < 0))]
    rec("B3 SP: bull 4-stack with an SP extra term failing -> sp=0 (found >=1 such bar)", len(cand) > 0 and (fv.loc[cand, "c2_b3_sp"] == 0).all(), negative=True)
    # spike-and-collapse on a flat base: after a 10-bar +20% spike returns to base, the faster EMAs fall back first (bear 4-stack)
    # while EMA21 is still lifted above SMA50 -> SN must be 0 on those bars
    iv = np.concatenate([np.full(300, 100.0), np.full(10, 120.0), np.full(40, 100.0)])
    fi = compute(_bars(iv))
    cand2 = fi.index[(fi["c2_b3_stack4"] == -1) & (fi["c2_ema21_vs_sma50"] > 0)]
    rec("B3 SN: bear 4-stack with EMA21>SMA50 -> sn=0 (found >=1 such bar)", len(cand2) > 0 and (fi.loc[cand2, "c2_b3_sn"] == 0).all(), negative=True)

    # B3 conditions 6-14 signs
    pos_cols = ["c2_close_vs_ema21", "c2_close_vs_sma50", "c2_close_vs_sma200", "c2_ema8_vs_ema21", "c2_ema8_vs_sma50",
                "c2_ema8_vs_sma200", "c2_ema21_vs_sma50", "c2_ema21_vs_sma200", "c2_sma50_vs_sma200"]
    rec("B3 conditions 6-14: uptrend -> all +1", all(fu[c].iloc[last] == 1 for c in pos_cols))
    rec("B3 conditions 6-14: downtrend -> all -1", all(fd[c].iloc[last] == -1 for c in pos_cols), negative=True)
    rec("B3 conditions 6-14: flat -> all 0 (strict inequalities score neither)", all(ff[c].iloc[last] == 0 for c in pos_cols), negative=True)

    # B3 entry zone: independent recomputation + one-sided behaviour
    rng = np.random.default_rng(3)
    rw = 100 * np.exp(np.cumsum(rng.normal(0, 0.02, n)))
    gr = _bars(rw, rng_seed=5); fr = compute(gr)
    s = gr.sort_values("trade_date")
    e21 = s["close"].ewm(span=21, adjust=False).mean()
    pc = s["close"].shift(1)
    tr = pd.concat([s["high"] - s["low"], (s["high"] - pc).abs(), (s["low"] - pc).abs()], axis=1).max(axis=1)
    atr = tr.rolling(14).mean()
    ref = ((s["close"] - e21) / atr).values
    m = ~np.isnan(ref) & ~np.isnan(fr["c2_atrs_from_ema21"].values)
    rec("B3 atrsFromEMA = (close-EMA21)/SMA14(TR): matches independent recomputation", m.sum() > 200 and np.allclose(ref[m], fr["c2_atrs_from_ema21"].values[m]))
    rec("B3 zone flags agree with atrsFromEMA on every defined bar",
        ((fr["c2_zone_buy_125"] == (fr["c2_atrs_from_ema21"] <= ZONE)) | fr["c2_atrs_from_ema21"].isna()).all()
        and ((fr["c2_zone_sell_125"] == (fr["c2_atrs_from_ema21"] >= -ZONE)) | fr["c2_atrs_from_ema21"].isna()).all())
    spike = np.concatenate([flat[:100], [100 * 1.20]])         # +20% bar on a flat tape: far above 1.25 ATR
    fs = compute(_bars(spike, spread=0.01)); k = len(spike) - 1
    rec("B3 BUYZONE term: bar extended > 1.25 ATR above EMA21 -> zone_buy=0 (sell term still 1)",
        fs["c2_atrs_from_ema21"].iloc[k] > ZONE and fs["c2_zone_buy_125"].iloc[k] == 0 and fs["c2_zone_sell_125"].iloc[k] == 1, negative=True)
    dip = np.concatenate([flat[:100], [100 * 0.80]])
    fdp = compute(_bars(dip, spread=0.01))
    rec("B3 BUYZONE term one-sided: bar far BELOW EMA21 -> zone_buy=1, zone_sell=0",
        fdp["c2_atrs_from_ema21"].iloc[k] < -ZONE and fdp["c2_zone_buy_125"].iloc[k] == 1 and fdp["c2_zone_sell_125"].iloc[k] == 0)
    rec("B3 zone: flat tape at the EMA -> buy=1 and sell=1", fs["c2_zone_buy_125"].iloc[50] == 1 and fs["c2_zone_sell_125"].iloc[50] == 1)
    frozen = np.concatenate([up[:40], np.full(60, 100.0)])       # a trend, then 60 bars frozen at 100 with zero range (halted name)
    fz = compute(_bars_hl(frozen, frozen, frozen))                 # EMA21 != 100 exactly while SMA14(TR) = 0 -> would be +/-inf
    rec("B3 atrsFromEMA: SMA14(TR)=0 -> NaN (not inf), zone flags NaN",
        np.isnan(fz["c2_atrs_from_ema21"].iloc[99]) and np.isnan(fz["c2_zone_buy_125"].iloc[99]) and np.isnan(fz["c2_zone_sell_125"].iloc[99])
        and not np.isinf(fz["c2_atrs_from_ema21"]).any() and np.isfinite(fz["c2_atrs_from_ema21"].iloc[45]), negative=True)

    # ATR trailing stop
    # (a) modified TR arithmetic on hand-built bars
    hb = pd.DataFrame({"high": [10.0] * 12, "low": [9.0] * 12, "close": [9.5] * 12})
    hb.loc[10, ["high", "low", "close"]] = [13.0, 12.0, 12.5]   # gap up: L(12) > H[1](10)
    hb.loc[11, ["high", "low", "close"]] = [16.0, 11.0, 12.0]   # wide bar: H-L = 5 > 1.5 * SMA9(H-L)
    tm = _modified_tr(hb["high"], hb["low"], hb["close"])
    # bar 10: HiLo=min(1, 1.5*1)=1; HRef = (13-9.5) - 0.5*(12-10) = 2.5; LRef = 9.5-12 = -2.5 (H>=L[1]) -> 2.5
    # bar 11: SMA9(H-L) over bars 3..11 = (8*1+1+... ) -> bars 3..9 =1 (7 bars), bar10 =1, bar11 =5 -> 13/9; HiLo=min(5, 1.5*13/9=2.1667)
    #         HRef = 16-12.5 = 3.5 (L=11 <= H[1]=13); LRef = 12.5-11 = 1.5 (H>=L[1]) -> max = 3.5
    rec("ATR modified TR: gap-up bar halves the gap (HRef) -> 2.5", np.isclose(tm.iloc[10], 2.5))
    rec("ATR modified TR: wide bar capped HiLo=1.5*SMA9(H-L), HRef wins -> 3.5", np.isclose(tm.iloc[11], 3.5))
    rec("ATR modified TR: plain bar = H-L when inside prior range -> 1.0", np.isclose(tm.iloc[9], 1.0))
    rec("ATR modified TR: NaN before SMA9(H-L) is defined (bar 7)", np.isnan(tm.iloc[7]), negative=True)
    # (b) state machine: uptrend then crash -> long, then short; ratchet monotone in state; flips exactly at close <= prior trail
    cr = np.concatenate([up[:200], up[199] * (0.97 ** np.arange(1, 31)), up[199] * 0.97 ** 30 * (1.03 ** np.arange(1, 31))])
    gc = _bars(cr, spread=0.004); ic = indicators(gc.sort_values("trade_date")); fc = compute(gc)
    side, trail, close, loss = ic["atr_side"].values, ic["atr_trail"].values, cr, ic["loss"].values
    valid = ~np.isnan(side)
    first = np.argmax(valid)
    rec("ATR stop: firstTrade=long -> first valid bar is long with trail = C - loss", side[first] == 1 and np.isclose(trail[first], close[first] - loss[first]))
    rec("ATR stop: long through the uptrend at bar 199", side[199] == 1)
    rec("ATR stop: short after the 30-bar crash", side[229] == -1)
    rec("ATR stop: long again after the recovery", side[-1] == 1)
    ok_flip = True; ok_ratchet = True; ok_neg = True
    for i in range(first + 1, len(cr)):
        if side[i - 1] == 1:
            should_short = not (close[i] > trail[i - 1])
            if (side[i] == -1) != should_short: ok_flip = False
            if should_short:
                if not np.isclose(trail[i], close[i] + loss[i]): ok_flip = False
            else:
                if not (trail[i] >= trail[i - 1] - 1e-12 and np.isclose(trail[i], max(trail[i - 1], close[i] - loss[i]))): ok_ratchet = False
                if side[i] != 1: ok_neg = False
        else:
            should_long = not (close[i] < trail[i - 1])
            if (side[i] == 1) != should_long: ok_flip = False
            if should_long:
                if not np.isclose(trail[i], close[i] - loss[i]): ok_flip = False
            else:
                if not (trail[i] <= trail[i - 1] + 1e-12 and np.isclose(trail[i], min(trail[i - 1], close[i] + loss[i]))): ok_ratchet = False
                if side[i] != -1: ok_neg = False
    rec("ATR stop: flip iff close fails the strict test vs the PREVIOUS bar's trail; re-seed at C -/+ loss", ok_flip)
    rec("ATR stop: trail ratchets monotonically within a state", ok_ratchet)
    rec("ATR stop: a bar with close > trail[1] in long state is NOT short (and mirror)", ok_neg, negative=True)
    rec("ATR stop: emitted side equals the state-machine side", np.array_equal(np.nan_to_num(fc["c2_atr_stop_side"].values, nan=0), np.nan_to_num(side, nan=0)))
    rec("ATR stop: side NaN before the first valid loss", np.isnan(fc["c2_atr_stop_side"].iloc[:first]).all() and first > 0, negative=True)
    # equality flips (AMBIGUITY 6)
    sd, tl = _atr_stop(np.array([10.0, 10.0, 8.0, 8.0, 9.0]), np.array([1.0, 1.0, 1.0, 1.0, 1.0]))
    # bar0 init long trail 9; bar1 10>9 long trail max(9,9)=9; bar2 8<=9 -> short trail 9; bar3 8<9 short trail min(9,9)=9; bar4 9 == 9 -> not < -> long trail 8
    rec("ATR stop: close == prior trail flips (strict comparison taken literally)", list(sd) == [1, 1, -1, -1, 1] and list(tl) == [9, 9, 9, 9, 8])

    # warm-up NaN
    rec("warm-up: SMA200-based columns NaN on the first 200 bars", fu["c2_sma200_slope"].iloc[:200].isna().all() and fu["c2_close_vs_sma200"].iloc[:199].isna().all(), negative=True)
    rec("warm-up: stack_bull NaN on the first 20 bars (EMA21), defined at bar 20", fu["c2_stack_bull"].iloc[:20].isna().all() and not np.isnan(fu["c2_stack_bull"].iloc[20]))
    rec("warm-up: atrs_from_ema21 NaN on the first 20 bars (EMA21 / ATR14)", fu["c2_atrs_from_ema21"].iloc[:20].isna().all())

    # no look-ahead: append 60 future bars (a violent reversal) and require every earlier row unchanged, all columns
    base = _bars(rw, rng_seed=5)
    fut = rw[-1] * (1.05 ** np.arange(1, 61))
    extra = _bars(fut, rng_seed=9, start=base["trade_date"].iloc[-1] + pd.offsets.BDay(1))
    full = pd.concat([base, extra], ignore_index=True)          # the same base rows, 60 future bars appended
    a = compute(base); b = compute(full).iloc[: len(base)]
    same = all(np.array_equal(a[c].values, b[c].values, equal_nan=True) for c in COLUMNS)
    rec("no look-ahead: appending 60 future bars changes no earlier row (all columns)", same)
    # truncation the other way: dropping the last 60 bars leaves the surviving rows identical
    c2 = compute(base.iloc[:-60]); same2 = all(np.array_equal(a[c].values[:-60], c2[c].values, equal_nan=True) for c in COLUMNS)
    rec("no look-ahead: dropping the last 60 bars leaves surviving rows identical", same2)

    # contract: every row returned, order (ticker, trade_date), multi-ticker independence
    two = pd.concat([_bars(up).assign(ticker="B"), _bars(dn).assign(ticker="A")]).sample(frac=1, random_state=1)
    ft = compute(two)
    rec("contract: all rows returned, sorted by (ticker, trade_date), columns = COLUMNS",
        len(ft) == len(two) and ft["ticker"].iloc[0] == "A" and ft["trade_date"].is_monotonic_increasing is False
        and ft.groupby("ticker")["trade_date"].apply(lambda s: s.is_monotonic_increasing).all() and list(ft.columns) == ["ticker", "trade_date"] + COLUMNS)
    rec("contract: tickers computed independently (shuffled two-ticker frame reproduces single-ticker results)",
        np.array_equal(ft[ft["ticker"] == "B"]["c2_stack_bull"].values, fu["c2_stack_bull"].values, equal_nan=True)
        and np.array_equal(ft[ft["ticker"] == "A"]["c2_atr_stop_side"].values, fd["c2_atr_stop_side"].values, equal_nan=True))
    return T


def _sample(n_tickers: int, seed: int = 7) -> None:
    t0 = time.time()
    panel = pd.read_parquet(PANEL, columns=["ticker", "trade_date", "open", "high", "low", "close", "volume"])
    rng = np.random.default_rng(seed)
    keep = rng.choice(np.sort(panel["ticker"].unique()), size=n_tickers, replace=False)
    panel = panel[panel["ticker"].isin(keep)]
    t1 = time.time()
    out = compute(panel)
    t2 = time.time()
    print(f"sample: {n_tickers} tickers (seed {seed}), rows={len(out):,}, load {t1 - t0:.1f}s, compute {t2 - t1:.1f}s")
    print(f"{'column':22s} {'nonmiss':>8s} {'min':>10s} {'median':>10s} {'max':>10s}")
    for c in COLUMNS:
        s = out[c]
        print(f"{c:22s} {s.notna().mean():8.4f} {s.min():10.4f} {s.median():10.4f} {s.max():10.4f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int, default=0)
    ns = ap.parse_args()
    if ns.sample:
        _sample(ns.sample)
        sys.exit(0)
    res = test_spec()
    for r in res:
        print(f"{'PASS' if r['passed'] else 'FAIL'}  {'[neg] ' if r['negative'] else '      '}{r['name']}")
    npass = sum(r["passed"] for r in res); nneg = sum(r["negative"] for r in res)
    print(f"{'PASS' if npass == len(res) else 'FAIL'}: {npass}/{len(res)} tests passed, {nneg} negative cases")
    sys.exit(0 if npass == len(res) else 1)
