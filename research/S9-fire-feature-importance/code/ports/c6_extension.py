"""S9 cluster C6 -- Extension and exhaustion. Clean-room port of two Simpler specs, features only.

Specs implemented (section 3 'Computation' of each, verbatim lengths and bases):
  * domains/technical-systems/simpler/indicators/top-hat.md            (Top Hat / Bottom Hat, MTF and scan)
  * domains/technical-systems/simpler/indicators/big3-targets-and-ma-lines.md (Big 3 3-ATR target envelope)
Plus the 52-week high/low distance named in S9 HYPOTHESIS.md section 3, row C6 (no Simpler spec; convention recorded below).

Conventions (S9 / S1b-v2 house rules): EMA = pandas ewm(span=L, adjust=False), seeded at the first bar, no
min_periods unless stated; TR = max(H-L, |H-C[1]|, |L-C[1]|) (= max(H, C[1]) - min(L, C[1])), first bar TR = H-L
(as s1b2_fire._tr); atr14 = 14-bar simple mean of TR (the study's ATR unit); per-ticker computation on dates sorted
ascending. Bars are UNADJUSTED (split days produce a one-bar TR/EMA shock; not corrected -- recorded, not fixed).

Higher-timeframe bars (weekly, monthly) are built per ticker from the daily bars: week = calendar week ending Friday
('W-FRI' period; the ticker's last trading row in that period closes the bar), month = calendar month. HTF open =
first, high = max, low = min, close = last. A HTF channel value becomes available on the period's last trading day
(inclusive) and stays constant until the next period closes; before that the prior completed period's value applies.
The partial current period is never used (top-hat.md section 5 / section 6: 'using only closed periods').

OUTPUT COLUMNS (every input row; NaN where undefined; flags are 0/1 floats):
  c6_top_hat        top-hat.md s3-s4: for A in {D, W, M}: mid_A = EMA_20(close_A), atr_A = SMA_20(TR_A),
                    upper_A = mid_A + 2.5*atr_A. Flag = 1 if daily high > upper_D and high > upper_W and
                    high > upper_M (W and M from closed prior periods, s5). NaN if any of the three channels is NaN.
  c6_bottom_hat     top-hat.md s3-s4: lower_A = mid_A - 2.5*atr_A; flag = 1 if daily low < lower_D and < lower_W
                    and < lower_M.
  c6_top_hat_d      top-hat.md s3 'Scan version' / s4 'Scan plots': TopHat = high > upper_D (single timeframe).
  c6_bottom_hat_d   top-hat.md s3 'Scan version' / s4: BottomHat = low < lower_D.
  c6_dist_52w_high_atr   S9 HYPOTHESIS s3 C6: (max(high) over the trailing 252 bars incl. today - close) / atr14.
  c6_dist_52w_low_atr    S9 HYPOTHESIS s3 C6: (close - min(low) over the trailing 252 bars incl. today) / atr14.
  c6_big3_ub_dist_atr    big3-targets-and-ma-lines.md s3: UB = EMA_21(close) + 3.0*ATR_14 with ATR_14 = Wilder-
                    smoothed TR (platform ATR default). Feature = (UB - close) / atr14.
  c6_big3_lb_dist_atr    big3-targets-and-ma-lines.md s3: LB = EMA_21(close) - 3.0*ATR_14 (Wilder). Feature =
                    (close - LB) / atr14.

AMBIGUITY (minimal choices, none from outside the repository):
  1. Big 3 envelope ATR: the spec (s3) says Wilder ATR(14) -> the band uses tr.ewm(alpha=1/14, adjust=False), the
     thinkorswim WildersAverage recursion seeded at the first TR. The DISTANCE is expressed in the study's ATR unit
     (atr14 = SMA_14 of TR) so the whole cluster shares one unit; the band's Wilder ATR is not the normaliser.
  2. Warm-up masking: EMA_21 (Big 3) is NaN for the first 20 bars and Wilder ATR for the first 13, so the envelope
     is defined from bar 21; the Top Hat channel EMA_20 is unmasked (spec: EMA prints from bar 1) but the channel is
     NaN until SMA_20(TR) has 20 bars, so the channel is defined from bar 20 on each timeframe (20 closed weeks,
     20 closed months). thinkorswim would print the Top Hat earlier on a burning-in EMA; that is not reproduced.
  3. Trailing partial period at the data edge: the last row of a ticker's series closes its week only if it is a
     Friday, and its month only if it is the calendar month end; otherwise the period is treated as still open
     (never used). A last trading day before a Friday (or month-end) holiday at the very edge of the data is
     therefore treated as open until a later row arrives -- the only way to honour 'never the partial period'
     without a holiday calendar, which the repository does not hold.
  4. Weekly/monthly bars are built per ticker from the rows that ticker actually has (a missing daily row shortens
     that HTF bar); no panel-wide trading calendar is imposed.
  5. On the period's last trading day the just-closed period's channel is used (S9 rule: 'available on that last
     trading day (inclusive)'); a strict one-period shift would use the prior period on that one day too.
  6. 52-week high/low: max of high / min of low over exactly 252 rows including the current bar (not 365 calendar
     days), measured from the close, in atr14 units. Undefined before the 252nd row.
  7. Strict inequalities (high > upper, low < lower) as the spec writes them; equality is not a hat.
  8. Division by a zero atr14 (a flat-line stock) gives NaN, not inf.

NOT COMPUTABLE from daily OHLCV:
  * The intraday chart variant of the Top Hat (top-hat.md s9: 65-min chart with D/W/M overlays) -- no intraday
    equity bars in the lake.
  * The live in-progress HTF channel that 'moves intrabar' (top-hat.md s5) -- requires the partial-period recompute
    at each chart bar with intraday data; the closed-period convention above is the spec's own recommended
    substitute (s5, s6).
  * Big 3 MA Lines (big3-targets-and-ma-lines.md s1, s3 'MA Lines'): pure right-edge display of EMA21/SMA50/SMA200
    with negative offsets, no signal; the plain averages belong to cluster C2 and are not duplicated here (S8 s3
    rule). Likewise the Targets' right-margin broadcast/`plotBarsBack` shift is display-only look-ahead (s5) and
    is replaced by the per-bar EMA21 +/- 3*ATR14 the spec names as 'the honest equivalent'.
  * Alerts, wedges, colours (top-hat.md s4) -- rendering only.

Usage:
    ~/.venvs/quant-brain-py311/bin/python research/S9-fire-feature-importance/code/ports/c6_extension.py
    ~/.venvs/quant-brain-py311/bin/python research/S9-fire-feature-importance/code/ports/c6_extension.py --sample 40
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

KEY = "c6"
COLUMNS: list[str] = [
    f"{KEY}_top_hat",
    f"{KEY}_bottom_hat",
    f"{KEY}_top_hat_d",
    f"{KEY}_bottom_hat_d",
    f"{KEY}_dist_52w_high_atr",
    f"{KEY}_dist_52w_low_atr",
    f"{KEY}_big3_ub_dist_atr",
    f"{KEY}_big3_lb_dist_atr",
]

HAT_LEN, HAT_K = 20, 2.5          # top-hat.md s2: fixed length 20, ATRFactor 2.5
ATR_LEN = 14                      # study ATR unit; also the Big 3 Wilder ATR length
W52 = 252                         # 52-week window in bars
BIG3_EMA, BIG3_M = 21, 3.0        # big3-targets-and-ma-lines.md s2-s3
PANEL = Path(__file__).resolve().parents[4] / "lake" / "s1_panel_v1" / "panel.parquet"
NEEDED = ["ticker", "trade_date", "high", "low", "close"]


# ----------------------------------------------------------------------------------------------------------------
# building blocks
# ----------------------------------------------------------------------------------------------------------------
def _tr(h: pd.Series, l: pd.Series, c: pd.Series) -> pd.Series:
    """True range, first bar = H-L (identical to s1b2_fire._tr)."""
    pc = c.shift(1)
    return pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)


def _period_end(dates: pd.Series, freq: str) -> tuple[pd.Series, pd.Series]:
    """Period label per row and a mask of the rows that CLOSE a period (AMBIGUITY 3, 4)."""
    per = dates.dt.to_period(freq)
    nxt = per.shift(-1)
    is_end = (per != nxt) & nxt.notna()
    edge = dates.dt.weekday.eq(4) if freq == "W-FRI" else dates.dt.is_month_end
    is_end = is_end.copy()
    is_end.iloc[-1] = bool(edge.iloc[-1])
    return per, is_end


def _htf_channel(g: pd.DataFrame, freq: str) -> tuple[pd.Series, pd.Series]:
    """top-hat.md s3 on the higher timeframe, mapped onto daily rows using closed periods only (s5, s6)."""
    per, is_end = _period_end(g["trade_date"], freq)
    bars = g.groupby(per, sort=True).agg(high=("high", "max"), low=("low", "min"), close=("close", "last"))
    mid = bars["close"].ewm(span=HAT_LEN, adjust=False).mean()
    atr = _tr(bars["high"], bars["low"], bars["close"]).rolling(HAT_LEN, min_periods=HAT_LEN).mean()
    up, lo = mid + HAT_K * atr, mid - HAT_K * atr
    up_d = per.map(up).astype(float).where(is_end).ffill()
    lo_d = per.map(lo).astype(float).where(is_end).ffill()
    return up_d, lo_d


def _flag(cond: pd.Series, *deps: pd.Series) -> pd.Series:
    """0/1 float, NaN wherever any dependency is NaN."""
    nan = pd.concat(deps, axis=1).isna().any(axis=1)
    return cond.astype(float).where(~nan)


def _per_ticker(g: pd.DataFrame) -> pd.DataFrame:
    h, l, c = g["high"], g["low"], g["close"]
    tr = _tr(h, l, c)
    atr14 = tr.rolling(ATR_LEN, min_periods=ATR_LEN).mean()
    # --- Top Hat channels: daily leg (chart's own timeframe, no leakage), weekly and monthly legs (closed prior) ---
    mid_d = c.ewm(span=HAT_LEN, adjust=False).mean()
    atr_d = tr.rolling(HAT_LEN, min_periods=HAT_LEN).mean()
    up_d, lo_d = mid_d + HAT_K * atr_d, mid_d - HAT_K * atr_d
    up_w, lo_w = _htf_channel(g, "W-FRI")
    up_m, lo_m = _htf_channel(g, "M")
    out = pd.DataFrame(index=g.index)
    out[f"{KEY}_top_hat"] = _flag((h > up_d) & (h > up_w) & (h > up_m), h, up_d, up_w, up_m)
    out[f"{KEY}_bottom_hat"] = _flag((l < lo_d) & (l < lo_w) & (l < lo_m), l, lo_d, lo_w, lo_m)
    out[f"{KEY}_top_hat_d"] = _flag(h > up_d, h, up_d)
    out[f"{KEY}_bottom_hat_d"] = _flag(l < lo_d, l, lo_d)
    # --- 52-week high / low distance in atr14 units ---
    hi52 = h.rolling(W52, min_periods=W52).max()
    lo52 = l.rolling(W52, min_periods=W52).min()
    out[f"{KEY}_dist_52w_high_atr"] = (hi52 - c) / atr14
    out[f"{KEY}_dist_52w_low_atr"] = (c - lo52) / atr14
    # --- Big 3 targets: EMA_21 +/- 3.0 * Wilder ATR_14 (spec s3); distance in atr14 units (AMBIGUITY 1) ---
    ema21 = c.ewm(span=BIG3_EMA, adjust=False, min_periods=BIG3_EMA).mean()
    atr_wilder = tr.ewm(alpha=1.0 / ATR_LEN, adjust=False, min_periods=ATR_LEN).mean()
    ub, lb = ema21 + BIG3_M * atr_wilder, ema21 - BIG3_M * atr_wilder
    out[f"{KEY}_big3_ub_dist_atr"] = (ub - c) / atr14
    out[f"{KEY}_big3_lb_dist_atr"] = (c - lb) / atr14
    return out.replace([np.inf, -np.inf], np.nan)


def compute(panel: pd.DataFrame) -> pd.DataFrame:
    """['ticker','trade_date'] + COLUMNS for every input row, sorted by (ticker, trade_date). Features only."""
    df = panel[NEEDED].copy()
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    df = df.sort_values(["ticker", "trade_date"], kind="mergesort").reset_index(drop=True)
    parts = [_per_ticker(g) for _, g in df.groupby("ticker", sort=False)]
    feats = pd.concat(parts).reindex(df.index) if parts else pd.DataFrame(columns=COLUMNS, index=df.index)
    out = pd.concat([df[["ticker", "trade_date"]], feats[COLUMNS].astype(float)], axis=1)
    return out


# ----------------------------------------------------------------------------------------------------------------
# spec tests on synthetic bars (item (o)); no outcome column exists in the synthetic frame
# ----------------------------------------------------------------------------------------------------------------
def _first_weekday_at_or_after(dates: pd.DatetimeIndex, pos: int, weekday: int = 2) -> int:
    while dates[pos].weekday() != weekday:
        pos += 1
    return pos


def _synthetic() -> tuple[pd.DataFrame, dict]:
    """Phase A: 500 wide bars (H105/L95/C100). Phase B: tight bars (H100.5/L99.5/C100) with three event bars:
    e1 (Wed) pierces the daily channel only; e2 (Wed) is a huge up-spike (Top Hat on D, W, M);
    e3 (Wed) a huge down-spike (Bottom Hat on D, W, M). 900 bars in all."""
    n = 900
    dates = pd.bdate_range("2016-01-04", periods=n)
    high = np.full(n, 100.5); low = np.full(n, 99.5); close = np.full(n, 100.0)
    high[:500], low[:500] = 105.0, 95.0
    e1 = _first_weekday_at_or_after(dates, 525)
    e2 = _first_weekday_at_or_after(dates, e1 + 25)
    e3 = _first_weekday_at_or_after(dates, e2 + 60)
    high[e1], low[e1], close[e1] = 104.0, 99.5, 100.5     # daily pierce only
    high[e2], low[e2], close[e2] = 200.0, 100.0, 150.0    # MTF top hat
    high[e3], low[e3], close[e3] = 100.0, 20.0, 60.0      # MTF bottom hat
    df = pd.DataFrame({"ticker": "SYN", "trade_date": dates, "open": close, "high": high, "low": low,
                       "close": close, "volume": 1_000_000.0})
    return df, {"e1": e1, "e2": e2, "e3": e3, "n": n}


def test_spec() -> list[dict]:
    res: list[dict] = []

    def add(name, passed, negative=False):
        res.append({"name": name, "passed": bool(passed), "negative": bool(negative)})

    df, ev = _synthetic()
    e1, e2, e3, n = ev["e1"], ev["e2"], ev["e3"], ev["n"]
    out = compute(df)
    f = {k: out[f"{KEY}_{k}"].to_numpy() for k in
         ["top_hat", "bottom_hat", "top_hat_d", "bottom_hat_d", "dist_52w_high_atr", "dist_52w_low_atr",
          "big3_ub_dist_atr", "big3_lb_dist_atr"]}
    h, l, c = df["high"].to_numpy(), df["low"].to_numpy(), df["close"].to_numpy()
    tr = np.empty(n); tr[0] = h[0] - l[0]
    tr[1:] = np.maximum(h[1:], c[:-1]) - np.minimum(l[1:], c[:-1])

    # ---- contract ----
    add("contract: columns and row count", list(out.columns) == ["ticker", "trade_date"] + COLUMNS and len(out) == n)
    add("contract: warm-up rows are NaN (bar 5)", all(np.isnan(f[k][5]) for k in f))

    # ---- Top Hat (MTF) ----
    add("top_hat: e2 up-spike pierces D, W and M closed channels", f["top_hat"][e2] == 1.0)
    add("top_hat: e1 pierces daily only -> MTF flag is 0 (negative)", f["top_hat"][e1] == 0.0, negative=True)
    add("top_hat: ordinary tight bar before e1 is 0 (negative)", f["top_hat"][e1 - 1] == 0.0, negative=True)
    add("top_hat: wide phase-A bar (480) is 0 (negative)", f["top_hat"][480] == 0.0, negative=True)
    add("top_hat: monthly leg undefined before 20 closed months (bar 300 NaN, negative)",
        np.isnan(f["top_hat"][300]), negative=True)
    add("top_hat: down-spike e3 is not a top hat (negative)", f["top_hat"][e3] == 0.0, negative=True)
    # ---- Bottom Hat (MTF) ----
    add("bottom_hat: e3 down-spike pierces D, W and M closed channels", f["bottom_hat"][e3] == 1.0)
    add("bottom_hat: e2 up-spike is not a bottom hat (negative)", f["bottom_hat"][e2] == 0.0, negative=True)
    add("bottom_hat: tight bar after e3 is 0 (negative)", f["bottom_hat"][e3 + 1] == 0.0, negative=True)
    # ---- single-timeframe scan flags ----
    add("top_hat_d: e1 high 104 > upper_D 102.5", f["top_hat_d"][e1] == 1.0)
    add("top_hat_d: e2 spike", f["top_hat_d"][e2] == 1.0)
    add("top_hat_d: tight bar e1-1 is 0 (negative)", f["top_hat_d"][e1 - 1] == 0.0, negative=True)
    add("top_hat_d: defined from bar 20 (bar 19 defined, bar 18 NaN)",
        not np.isnan(f["top_hat_d"][19]) and np.isnan(f["top_hat_d"][18]))
    add("bottom_hat_d: e3 spike", f["bottom_hat_d"][e3] == 1.0)
    add("bottom_hat_d: e1 (low 99.5 inside) is 0 (negative)", f["bottom_hat_d"][e1] == 0.0, negative=True)

    # ---- HTF channel mapping: closed periods only, constant within a period ----
    g = df.copy(); g["trade_date"] = pd.to_datetime(g["trade_date"])
    for freq, lbl in (("W-FRI", "weekly"), ("M", "monthly")):
        up, _ = _htf_channel(g, freq)
        per, is_end = _period_end(g["trade_date"], freq)
        upv = up.to_numpy(); endv = is_end.to_numpy()
        changes = np.flatnonzero(~np.isclose(upv[1:], upv[:-1], equal_nan=True)) + 1
        add(f"htf {lbl}: channel changes only on rows that close a period", bool(np.all(endv[changes])))
        # e2 is a Wednesday. The plotted-period leakage of top-hat.md s5 would give every row of e2's period the
        # period-FINAL channel (spike included). The reference row must therefore lie in the PRIOR closed period:
        # prev_end = the last row that closes a period before e2 (for the weekly leg, the Friday before e2's
        # Monday; for the monthly leg, the prior month's last row). A leaking mapping puts the post-spike value on
        # e2+1, which differs from upv[prev_end] by far more than tolerance -- so this case fails under leakage.
        nxt_end = int(np.flatnonzero(endv[e2:])[0] + e2)
        prev_end = int(np.flatnonzero(endv[:e2])[-1])
        add(f"htf {lbl}: reference row {prev_end} closes the prior period and precedes e2's period",
            endv[prev_end] and per.iloc[prev_end] < per.iloc[e2] and per.iloc[prev_end + 1] == per.iloc[e2])
        add(f"htf {lbl}: spike at e2 does not move the channel until the period closes (negative)",
            np.isclose(upv[e2 + 1], upv[prev_end]) and (e2 + 1 < nxt_end)
            and not np.isclose(upv[e2 + 1], upv[nxt_end]), negative=True)
        # Mutant: the leaking mapping (per.map(final) with no closing-row gate) must be rejected by the same rows.
        bars = g.groupby(per, sort=True).agg(high=("high", "max"), low=("low", "min"), close=("close", "last"))
        leak_up = (bars["close"].ewm(span=HAT_LEN, adjust=False).mean()
                   + HAT_K * _tr(bars["high"], bars["low"], bars["close"]).rolling(HAT_LEN, min_periods=HAT_LEN).mean())
        leak = per.map(leak_up).astype(float).to_numpy()
        add(f"htf {lbl}: plotted-period (leaking) mapping differs from the closed-period channel on e2+1 (negative)",
            (leak[e2 + 1] > upv[e2 + 1] + 1.0) and np.isclose(leak[e2 + 1], upv[nxt_end])
            and not np.isclose(leak[e2 + 1], upv[prev_end]), negative=True)
        add(f"htf {lbl}: channel incorporates the spike on the period's closing row",
            upv[nxt_end] > upv[nxt_end - 1] + 1.0)
        first_def = int(np.flatnonzero(~np.isnan(upv))[0])
        add(f"htf {lbl}: first defined row closes the 20th period", endv[first_def] and int(endv[:first_def].sum()) == 19)
    # trailing partial period at the data edge is not closed unless a calendar period end
    tail = df.iloc[:e2 + 1].copy()          # ends on a Wednesday
    per_t, end_t = _period_end(pd.to_datetime(tail["trade_date"]), "W-FRI")
    add("htf weekly: series ending mid-week leaves the last week open (negative)", not end_t.iloc[-1], negative=True)
    fri = _first_weekday_at_or_after(pd.DatetimeIndex(df["trade_date"]), e2, 4)
    _, end_f = _period_end(pd.to_datetime(df.iloc[:fri + 1]["trade_date"]), "W-FRI")
    add("htf weekly: series ending on a Friday closes that week", bool(end_f.iloc[-1]))

    # ---- 52-week distances ----
    atr14 = pd.Series(tr).rolling(14, min_periods=14).mean().to_numpy()
    add("52w: undefined at bar 250, defined at bar 251 (252 bars inclusive)",
        np.isnan(f["dist_52w_high_atr"][250]) and not np.isnan(f["dist_52w_high_atr"][251]))
    add("52w high: phase A (105-100)/10 = 0.5", np.isclose(f["dist_52w_high_atr"][400], 0.5))
    add("52w low: phase A (100-95)/10 = 0.5", np.isclose(f["dist_52w_low_atr"][400], 0.5))
    exp_hi = (h[e2 - 251:e2 + 1].max() - c[e2]) / atr14[e2]
    add("52w high: e2 spike bar matches explicit window / atr14", np.isclose(f["dist_52w_high_atr"][e2], exp_hi))
    add("52w high: spike still in window 251 bars later", np.isclose(
        f["dist_52w_high_atr"][e2 + 251], (200.0 - c[e2 + 251]) / atr14[e2 + 251]))
    add("52w high: spike out of window 252 bars later (negative)",
        f["dist_52w_high_atr"][e2 + 252] < 1.0 and f["dist_52w_high_atr"][e2 + 251] > 10.0, negative=True)
    add("52w low: e3 spike bar", np.isclose(f["dist_52w_low_atr"][e3], (c[e3] - 20.0) / atr14[e3]))
    add("52w low: spike out of window 252 bars later (negative)",
        f["dist_52w_low_atr"][e3 + 252] < 1.0 and f["dist_52w_low_atr"][e3 + 251] > 10.0, negative=True)

    # ---- Big 3 envelope: Wilder ATR recursion, explicit loop as the independent reference ----
    wil = np.empty(n); wil[0] = tr[0]
    for i in range(1, n):
        wil[i] = wil[i - 1] + (tr[i] - wil[i - 1]) / 14.0
    ema = np.empty(n); ema[0] = c[0]
    a = 2.0 / (BIG3_EMA + 1)
    for i in range(1, n):
        ema[i] = ema[i - 1] + a * (c[i] - ema[i - 1])
    sma14 = atr14
    add("big3: undefined at bar 19, defined at bar 20 (EMA21 warm-up)",
        np.isnan(f["big3_ub_dist_atr"][19]) and not np.isnan(f["big3_ub_dist_atr"][20]))
    add("big3: phase-A steady state UB dist = 3.0, LB dist = 3.0",
        np.isclose(f["big3_ub_dist_atr"][400], 3.0) and np.isclose(f["big3_lb_dist_atr"][400], 3.0))
    i = e2 + 2
    exp_ub = (ema[i] + 3.0 * wil[i] - c[i]) / sma14[i]
    sma_ub = (ema[i] + 3.0 * sma14[i] - c[i]) / sma14[i]
    add("big3: two bars after the spike matches the Wilder recursion", np.isclose(f["big3_ub_dist_atr"][i], exp_ub))
    add("big3: ... and does NOT match an SMA-14 ATR band (negative)",
        not np.isclose(f["big3_ub_dist_atr"][i], sma_ub) and abs(exp_ub - sma_ub) > 0.05, negative=True)
    add("big3: spike close above UB gives a negative upper distance", f["big3_ub_dist_atr"][e2] < 0.0)
    add("big3: LB distance at e3 matches recursion",
        np.isclose(f["big3_lb_dist_atr"][e3], (c[e3] - (ema[e3] - 3.0 * wil[e3])) / sma14[e3]))

    # ---- no look-ahead: appending future bars must not change earlier rows ----
    for cut_lbl, cut in (("mid-week/mid-month", _first_weekday_at_or_after(pd.DatetimeIndex(df["trade_date"]), 700, 2) + 1),
                         ("Friday", _first_weekday_at_or_after(pd.DatetimeIndex(df["trade_date"]), 760, 4) + 1)):
        a_ = compute(df.iloc[:cut])
        b_ = out.iloc[:cut]
        same = all(np.allclose(a_[k].to_numpy(), b_[k].to_numpy(), equal_nan=True) for k in COLUMNS)
        add(f"no-look-ahead: prefix ending {cut_lbl} identical to full run on the first {cut} rows", same)

    # ---- multi-ticker order / independence ----
    df2 = df.copy(); df2["ticker"] = "AAA"
    both = compute(pd.concat([df, df2]).sample(frac=1.0, random_state=1))
    add("multi-ticker: shuffled input returns (ticker, trade_date)-sorted rows, per-ticker values identical",
        both["ticker"].is_monotonic_increasing
        and both["trade_date"].iloc[:n].is_monotonic_increasing
        and all(np.allclose(both.loc[both["ticker"] == "AAA", k].to_numpy(), out[k].to_numpy(), equal_nan=True) for k in COLUMNS))
    return res


# ----------------------------------------------------------------------------------------------------------------
def _sample(n_tickers: int, seed: int = 7) -> None:
    import pyarrow.parquet as pq
    t0 = time.time()
    tickers = pq.read_table(PANEL, columns=["ticker"]).column("ticker").unique().to_pylist()
    rng = np.random.default_rng(seed)
    pick = sorted(rng.choice(sorted(tickers), size=min(n_tickers, len(tickers)), replace=False).tolist())
    panel = pq.read_table(PANEL, columns=NEEDED, filters=[("ticker", "in", pick)]).to_pandas()
    t1 = time.time()
    out = compute(panel)
    t2 = time.time()
    print(f"sample: {len(pick)} tickers, {len(out):,} rows; load {t1 - t0:.1f}s, compute {t2 - t1:.1f}s "
          f"({(t2 - t1) / max(len(out), 1) * 4_528_291 / 60:.1f} min projected for the full panel)")
    print(f"{'column':26s} {'nonmiss':>8s} {'mean':>10s} {'min':>10s} {'median':>10s} {'max':>10s}")
    for k in COLUMNS:
        s = out[k]
        print(f"{k:26s} {s.notna().mean():8.4f} {s.mean():10.4f} {s.min():10.4f} {s.median():10.4f} {s.max():10.4f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int, default=0)
    ns = ap.parse_args()
    if ns.sample:
        _sample(ns.sample)
        sys.exit(0)
    tests = test_spec()
    for t in tests:
        print(f"[{'PASS' if t['passed'] else 'FAIL'}] {'(neg) ' if t['negative'] else ''}{t['name']}")
    npass = sum(t["passed"] for t in tests); nneg = sum(t["negative"] for t in tests)
    print(f"{npass}/{len(tests)} passed, {len(tests) - npass} failed, {nneg} negative cases")
    sys.exit(0 if npass == len(tests) else 1)
