"""S9 cluster C7 — Volume. Clean-room port of the daily-computable volume states.

Specs implemented (functional specs only; no Simpler source is stored or read):
  MC  = domains/technical-systems/simpler/indicators/momentum-continuation-reversal.md  (section 3)
  VS  = domains/technical-systems/simpler/indicators/vscore-volume-suite.md            (sections A2, G3, I3)
  SQ  = domains/technical-systems/simpler/indicators/squeeze-ultra.md                   (section 3, L = 21; fallback only,
        used to rebuild the in-squeeze run when the caller does not pass `sqz_len` or `tier`)

Conventions (S1b-v2, research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py): EMA = pandas ewm(span=L, adjust=False);
sigma = population std (ddof=0); TR = max(high, close[1]) - min(low, close[1]); per-ticker computation on dates sorted
ascending. Every value on a (ticker, trade_date) row uses only rows with trade_date <= that date. No weekly bars are
needed by this cluster (every spec element here is a daily-bar quantity). Booleans are 0/1 floats, NaN where undefined.

OUTPUT COLUMNS (prefix c7_) — exact formulas
  c7_relvol50              volume / VA, VA = SMA(volume, 50) inclusive of the current bar          [MC s3.3 "VA = SMA(volume, 50)"]
                           NaN while VA is undefined (first 49 bars) or VA <= 0.
  c7_vol_above_50          1 if volume > VA else 0 (strict, the MC volume condition)               [MC s3.3 "volume > VA if useVolume"]
                           NaN while VA is undefined.
  c7_relvol50_sqz_mean     mean of c7_relvol50 over the current in-squeeze run. In squeeze (sqz_len_t >= 1): the sqz_len_t
                           bars t-sqz_len_t+1 .. t inclusive. On the release bar (sqz_len_t = 0, sqz_len_{t-1} >= 1, which
                           includes every S1b-v2 fire bar): the sqz_len_{t-1} bars ending at t-1 — i.e. the completed
                           squeeze only. NaN on every other bar. The run bound is the events table's `sqz_len` when the
                           input carries it; else the counter of consecutive bars with `tier` >= 1 (operator ruling
                           2026-09-04: the black dot is in squeeze) from an input `tier`; else the tier is rebuilt from
                           OHLC per SQ s3 (BB_up = EMA_21(close) + 2*StDev_21(close); KC_up(k) = SMA_21(close) +
                           k*EMA_21(TR), k in {1.0, 1.5, 2.0}; tier 3/2/1 = first of Delta_1.0/1.5/2.0 <= 0, else 0).
  c7_mc_buy                PH <= 5 and volume > VA and Diff >= 0                                     [MC s3.3 "buy"]
  c7_mc_sell               PL <= 5 and volume > VA and Diff <= 0                                     [MC s3.3 "sell"]
                           where mid = SMA(close,20), sd = StDev(close,20), upper = mid + 2 sd, lower = mid - 2 sd [MC s3.1];
                           PH = 1 if high >= upper else PH[1] + 1; PL = 1 if low <= lower else PL[1] + 1 [MC s3.2];
                           Diff = (EMA12(close) - EMA26(close)) - EMA9(EMA12(close) - EMA26(close)) [MC s3.3];
                           signalWindow = 5 (default), useVolume = yes (equities have volume; the VWAP()-NaN fallback
                           is not triggered). NaN while the band or VA is undefined.
  c7_mr_buy                (cntA == 1 and cntA[1] == 0) and PL <= 5                                  [MC s3.4 "ReversalBuy"]
                           lowBar = low == Lowest(low, 21) (inclusive); HOLB = high of the most recent lowBar;
                           cntA = 0 on a lowBar, else cntA[1] + 1 if close > HOLB else cntA[1].
  c7_mr_sell               (cntB == 1 and cntB[1] == 0) and PH <= 5                                  [MC s3.4 "ReversalSell"]
                           highBar = high == Highest(high, 21); LOHB = low of the most recent highBar;
                           cntB = 0 on a highBar, else cntB[1] + 1 if close < LOHB else cntB[1].
                           MR flags NaN while the 21-bar extreme or the band is undefined (first 20 bars).
  c7_rh_pct30              round(100 * volume / avg30), avg30 = mean of the previous 30 daily bars' volume, excluding today
                                                                                                    [VS I3 "pct30"]
  c7_rh_state30            2 if pct30 >= 200 ("unusual"), 1 if pct30 >= 100 ("elevated"), else 0    [VS I3 colour rule]
  c7_rh_pct21              round(100 * volume / avgN), avgN = mean of the previous 21 bars' volume, excluding the current
                                                                                                    [VS I3 "pctBar", averageLastNumberofBars = 21]
  c7_rh_state21            2 / 1 / 0 by the same >= 200 / >= 100 rule applied to pct21               [VS I3 colour rule]
                           NaN while the trailing average is undefined (first 30 / 21 bars) or equals 0.
  c7_vwapmax_z             (close - VWAP) / SD, VWAP = sum(hlc3 * volume) / sum(volume) over bars with date >= 2022-01-01
                           (the daily+ branch, startDateYyyyMmDd = 20220101), SD = sqrt(S_sq / S_v) with
                           S_sq = sum((hlc3_t - VWAP_t)^2 * volume_t) accumulated with the VWAP as of each bar
                                                                                                    [VS G3 daily+; SD and z per VS A2]
                           NaN before the anchor date and while SD = 0 (the anchor bar itself).
  c7_vwapmax_ema3_above    1 if MA1 > VWAP else 0, MA1 = EMA_3(close)                               [VS G3 "MA1 = EMA_3(close)"]
  c7_vwapmax_cross         +1 on tcUP (MA1 crosses above VWAP: MA1[1] <= VWAP[1] and MA1 > VWAP), -1 on tcDown (mirror),
                           0 otherwise; NaN when VWAP is undefined on this or the prior bar         [VS G3 "tcUP / tcDown"]

AMBIGUITY (minimal choices, recorded — nothing here is stated by the spec):
  1. MC s6 says the thinkorswim StDev divisor is undocumented: population sigma (ddof=0) is used, the S1b-v2 convention.
  2. MC s3.2: PH/PL are path-dependent from the first loaded bar (first bar = 1). Replicated: before the first band touch
     PH/PL = bars since the start of the ticker's history + 1. Flags are NaN during the band warm-up (first 19 bars) and
     the VA warm-up (first 49 bars), which removes the spurious "first <= 5 bars satisfy the window" bars the spec warns of.
  3. MC s3.2: the touch tests high >= upper / low <= lower are False where the band is NaN (warm-up).
  4. MC s3.3: `useVolume` is taken as on for every ticker (the panel is equities with volume); no VWAP()-NaN test exists here.
  5. c7_relvol50_sqz_mean: the mean is over the run's bars with a defined relvol (bars inside the SMA-50 warm-up are
     skipped); NaN if none is defined. A run's bound comes from `sqz_len` if given, else `tier`, else the SQ s3 rebuild.
  6. VS I3 `round`: implemented as floor(x + 0.5) (half away from zero for the non-negative ratio); the thinkorswim
     rounding rule is not stated in the spec.
  7. VS G3: the anchor "date >= 2022-01-01" is applied per ticker on its own bars; 2022-01-01 is a Saturday, so the first
     anchored bar is the first trading day on/after it. Bands (VWAP +/- 3 SD, +/- half range) are display-only and off by
     default, so no band-breach state is emitted; the A2 z-score is emitted as the continuous position instead.
  8. VS G3: the daily branch's SD is accumulated on hlc3 (the branch's VWAP price, "SD likewise") while z uses close (A2).
  9. Volume is the panel's raw daily volume (unadjusted, like the bars) — around a split the trailing averages straddle
     the share-count change exactly as an unadjusted chart would; nothing is corrected.
 10. RH pct30 / pct21 are NaN where the trailing average is 0 (all-zero volume window) rather than inf.
 11. VS G3/A2: on the anchor bar the running SD is exactly zero in theory but a ~1e-13 floating-point residue in practice
     (z of order 1e13 on real bars); SD <= 1e-9 * |VWAP| is treated as zero -> z NaN. Bars after the anchor keep the
     spec's own early-window instability (VS B5: 'early-window z-scores unstable'); nothing else is damped.

NOT COMPUTABLE from daily OHLCV (listed, not approximated):
  - VS C (VSCORE_Signals): intraday only — 05:00 ET anchor, 05:00–09:00 pre-market window, HOP/LOP breach/near flags.
  - VS E (VScoreBands_Intraday + Institutional Sweep): intraday only (05:00 ET anchor); declared intraday by the spec.
  - VS F (VProfile EOD/Intraday): needs a volume-at-price histogram; thinkorswim's distribution rule is undisclosed (F5).
  - VS G intraday branch (07:00 ET anchor, session HOP/LOP half-range band): intraday bars.
  - VS H (IntradayVolAvg / VolumePercent column): same-time-of-day cumulative volume pace; needs 1–15 minute bars.
  - VS B and D (VScore EOD / VScoreBands EOD): computable from daily close but contain NO volume — the spec's headline
    finding is that V() is a range-weighted price average — so they are outside the volume cluster and are not emitted.
  - VS I "today" partial-session behaviour: on daily bars the day is complete; only the closed-bar value exists.
  - MC s3.5 MTF state codes (six slots 2–60 min) and the ZeroVolume variant: intraday aggregations / volumeless symbols.

HARD RULE: no outcome column (mfe_up, mae_up, tb, ret5, ret10, ret20, umed5, umed10, umed20) is ever selected; compute()
projects the input onto the seven bar columns plus the optional `sqz_len` / `tier` before doing anything.

    ~/.venvs/quant-brain-py311/bin/python research/S9-fire-feature-importance/code/ports/c7_volume.py
    ~/.venvs/quant-brain-py311/bin/python research/S9-fire-feature-importance/code/ports/c7_volume.py --sample 40
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

CLUSTER = "c7"
COLUMNS = [
    "c7_relvol50", "c7_vol_above_50", "c7_relvol50_sqz_mean",
    "c7_mc_buy", "c7_mc_sell", "c7_mr_buy", "c7_mr_sell",
    "c7_rh_pct30", "c7_rh_state30", "c7_rh_pct21", "c7_rh_state21",
    "c7_vwapmax_z", "c7_vwapmax_ema3_above", "c7_vwapmax_cross",
]
BAR_COLS = ["ticker", "trade_date", "open", "high", "low", "close", "volume"]
OPT_COLS = ["sqz_len", "tier"]
OUTCOME_COLS = {"mfe_up", "mae_up", "tb", "ret5", "ret10", "ret20", "umed5", "umed10", "umed20"}

VA_LEN = 50            # MC s3.3
BB_LEN, BB_MULT = 20, 2.0   # MC s3.1
SIGNAL_WINDOW = 5      # MC s2 default
EXT_LEN = 21           # MC s3.4 Lowest/Highest length
RH_DAILY, RH_BARS = 30, 21   # VS I3
RH_UNUSUAL, RH_ELEVATED = 200.0, 100.0
VWAPMAX_START = pd.Timestamp("2022-01-01")   # VS G2 startDateYyyyMmDd
SQ_L, SQ_K = 21, (1.0, 1.5, 2.0)             # SQ s3 daily
SD_REL_EPS = 1e-9                            # VWAPMax running SD below this fraction of VWAP counts as zero (ambiguity 11)

PANEL = Path(__file__).resolve().parents[4] / "lake" / "s1_panel_v1" / "panel.parquet"
EVENTS = Path(__file__).resolve().parents[4] / "lake" / "s1_panel_v1" / "s1b2_events.parquet"


# --------------------------------------------------------------------------------------------- helpers
def _round_half_up(x: pd.Series) -> pd.Series:
    return np.floor(x + 0.5)


def _squeeze_tier(c: pd.Series, h: pd.Series, l: pd.Series) -> pd.Series:
    """SQ s3, L = 21: tier 3/2/1/0; -1 during warm-up. Fallback only (identical construction to S1b-v2)."""
    pc = c.shift(1)
    tr = pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)
    ema = c.ewm(span=SQ_L, adjust=False).mean()
    bb_up = ema + 2.0 * c.rolling(SQ_L).std(ddof=0)
    shift = tr.ewm(span=SQ_L, adjust=False).mean()
    sma = c.rolling(SQ_L).mean()
    d = [bb_up - (sma + k * shift) for k in SQ_K]
    tier = pd.Series(np.select([d[0] <= 0, d[1] <= 0, d[2] <= 0], [3, 2, 1], default=0), index=c.index).astype("int8")
    tier[bb_up.isna() | shift.isna() | sma.isna()] = -1
    return tier


def _run_len_from_on(on: pd.Series) -> pd.Series:
    grp = (~on).cumsum()
    return on.astype(int).groupby(grp).cumsum().where(on, 0)


def _bars_since(touch: np.ndarray) -> np.ndarray:
    """MC s3.2 counter: 1 on a touch bar, else prior + 1; before any touch = bars since the start of data + 1."""
    idx = np.arange(len(touch))
    last = np.where(touch, idx, -1).astype(float)
    last = pd.Series(last).cummax().values          # index of the most recent touch (or -1)
    return idx - last + 1


def _reclaim_oneshot(extreme_bar: pd.Series, level: pd.Series, price: pd.Series, above: bool) -> pd.Series:
    """MC s3.4: cnt = 0 on an extreme bar, else cnt[1] + (price beyond level); one-shot = cnt == 1 and cnt[1] == 0."""
    beyond = (price > level) if above else (price < level)
    inc = (beyond & ~extreme_bar).astype(int)
    seg = extreme_bar.astype(int).cumsum()
    cnt = inc.groupby(seg).cumsum()
    return (cnt == 1) & (cnt.shift(1).fillna(0) == 0)


def _per_ticker(g: pd.DataFrame) -> pd.DataFrame:
    n = len(g)
    idx = g.index
    c, h, l, v = g["close"].astype(float), g["high"].astype(float), g["low"].astype(float), g["volume"].astype(float)
    out = pd.DataFrame({"ticker": g["ticker"].values, "trade_date": g["trade_date"].values}, index=idx)

    # ---- relative volume, MC s3.3 VA ----
    va = v.rolling(VA_LEN, min_periods=VA_LEN).mean()
    relvol = (v / va).where(va > 0)
    out["c7_relvol50"] = relvol
    out["c7_vol_above_50"] = (v > va).astype(float).where(va.notna() & v.notna())

    # ---- mean relvol over the in-squeeze run ----
    if "sqz_len" in g.columns:
        sl = g["sqz_len"].fillna(0).astype(float).values
    else:
        tier = g["tier"] if "tier" in g.columns else _squeeze_tier(c, h, l)
        sl = _run_len_from_on(tier.astype(float).fillna(-1) >= 1).astype(float).values
    sl = np.clip(np.nan_to_num(sl, nan=0.0), 0, None).astype(np.int64)
    prev_sl = np.concatenate([[0], sl[:-1]])
    rv = relvol.values
    ok = ~np.isnan(rv)
    cs = np.concatenate([[0.0], np.cumsum(np.where(ok, rv, 0.0))])
    cn = np.concatenate([[0], np.cumsum(ok)])
    pos = np.arange(n)
    length = sl.copy()
    end = pos + 1                                    # exclusive end: run covers rows end-length .. end-1
    release = (sl == 0) & (prev_sl >= 1)
    length[release] = prev_sl[release]
    end[release] = pos[release]
    length = np.minimum(length, end)
    valid = length >= 1
    lo = np.where(valid, end - length, 0)
    s = cs[end] - cs[lo]
    k = cn[end] - cn[lo]
    sqz_mean = np.where(valid & (k > 0), s / np.where(k > 0, k, 1), np.nan)
    out["c7_relvol50_sqz_mean"] = sqz_mean

    # ---- Bollinger(20, 2) touches and bars-since counters, MC s3.1-3.2 ----
    mid = c.rolling(BB_LEN, min_periods=BB_LEN).mean()
    sd = c.rolling(BB_LEN, min_periods=BB_LEN).std(ddof=0)
    upper, lower = mid + BB_MULT * sd, mid - BB_MULT * sd
    touch_up = (h >= upper).fillna(False).values
    touch_dn = (l <= lower).fillna(False).values
    ph = pd.Series(_bars_since(touch_up), index=idx)
    pl = pd.Series(_bars_since(touch_dn), index=idx)
    band_ok = upper.notna()

    # ---- MACD(12,26,9) histogram, MC s3.3 ----
    macd = c.ewm(span=12, adjust=False).mean() - c.ewm(span=26, adjust=False).mean()
    diff = macd - macd.ewm(span=9, adjust=False).mean()
    vol_ok = v > va
    mc_ok = band_ok & va.notna() & v.notna()
    out["c7_mc_buy"] = ((ph <= SIGNAL_WINDOW) & vol_ok & (diff >= 0)).astype(float).where(mc_ok)
    out["c7_mc_sell"] = ((pl <= SIGNAL_WINDOW) & vol_ok & (diff <= 0)).astype(float).where(mc_ok)

    # ---- Momentum Reversal, MC s3.4 ----
    low21 = l.rolling(EXT_LEN, min_periods=EXT_LEN).min()
    high21 = h.rolling(EXT_LEN, min_periods=EXT_LEN).max()
    low_bar = (l == low21).fillna(False)
    high_bar = (h == high21).fillna(False)
    holb = h.where(low_bar).ffill()
    lohb = l.where(high_bar).ffill()
    buy_a = _reclaim_oneshot(low_bar, holb, c, above=True)
    sell_b = _reclaim_oneshot(high_bar, lohb, c, above=False)
    mr_ok = band_ok & low21.notna()
    out["c7_mr_buy"] = (buy_a & (pl <= SIGNAL_WINDOW)).astype(float).where(mr_ok)
    out["c7_mr_sell"] = (sell_b & (ph <= SIGNAL_WINDOW)).astype(float).where(mr_ok)

    # ---- RH volume labels, VS I3 ----
    for tag, ln in (("30", RH_DAILY), ("21", RH_BARS)):
        avg = v.shift(1).rolling(ln, min_periods=ln).mean()
        pct = _round_half_up(100.0 * v / avg).where(avg > 0)
        state = pd.Series(np.select([pct >= RH_UNUSUAL, pct >= RH_ELEVATED], [2.0, 1.0], default=0.0), index=idx).where(pct.notna())
        out[f"c7_rh_pct{tag}"] = pct
        out[f"c7_rh_state{tag}"] = state

    # ---- VWAPMax daily+ branch, VS G3 (VWAP, running SD per A2, EMA-3 cross) ----
    hlc3 = (h + l + c) / 3.0
    m = (g["trade_date"] >= VWAPMAX_START).values
    vv = np.where(m, np.nan_to_num(v.values, nan=0.0), 0.0)
    pv = np.where(m, np.nan_to_num(hlc3.values, nan=0.0) * vv, 0.0)
    s_v = np.cumsum(vv)
    s_pv = np.cumsum(pv)
    with np.errstate(invalid="ignore", divide="ignore"):
        vwap = np.where(m & (s_v > 0), s_pv / np.where(s_v > 0, s_v, 1.0), np.nan)
        s_sq = np.cumsum(np.where(m & ~np.isnan(vwap), (hlc3.values - vwap) ** 2 * vv, 0.0))
        sdv = np.sqrt(np.where(s_v > 0, s_sq / np.where(s_v > 0, s_v, 1.0), np.nan))
        sd_ok = ~np.isnan(vwap) & (sdv > SD_REL_EPS * np.abs(vwap))   # ambiguity 11: float residue on the anchor bar
        z = np.where(sd_ok, (c.values - vwap) / np.where(sd_ok, sdv, 1.0), np.nan)
    vwap_s = pd.Series(vwap, index=idx)
    ma1 = c.ewm(span=3, adjust=False).mean()
    above = ma1 > vwap_s
    below = ma1 < vwap_s
    defined = vwap_s.notna() & ma1.notna()
    prev_def = defined.shift(1, fill_value=False)
    tc_up = above & (ma1.shift(1) <= vwap_s.shift(1))
    tc_dn = below & (ma1.shift(1) >= vwap_s.shift(1))
    out["c7_vwapmax_z"] = z
    out["c7_vwapmax_ema3_above"] = above.astype(float).where(defined)
    out["c7_vwapmax_cross"] = pd.Series(np.select([tc_up, tc_dn], [1.0, -1.0], default=0.0), index=idx).where(defined & prev_def)
    return out


def compute(panel: pd.DataFrame) -> pd.DataFrame:
    """Return ['ticker','trade_date'] + COLUMNS for every input row, sorted by (ticker, trade_date). Features only."""
    cols = BAR_COLS + [c for c in OPT_COLS if c in panel.columns]
    assert not (set(cols) & OUTCOME_COLS), "outcome column requested — forbidden"
    df = panel.loc[:, cols].copy()
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    df = df.sort_values(["ticker", "trade_date"], kind="mergesort").reset_index(drop=True)
    parts = [_per_ticker(g) for _, g in df.groupby("ticker", sort=False)]
    out = pd.concat(parts).sort_index()
    for col in COLUMNS:
        out[col] = out[col].astype("float64")
    return out[["ticker", "trade_date"] + COLUMNS].reset_index(drop=True)


# --------------------------------------------------------------------------------------------- spec tests
def _frame(close, high=None, low=None, volume=None, start="2020-01-01", ticker="T", extra=None) -> pd.DataFrame:
    close = np.asarray(close, float)
    n = len(close)
    high = close + 0.02 if high is None else np.asarray(high, float)
    low = close - 0.02 if low is None else np.asarray(low, float)
    volume = np.full(n, 100.0) if volume is None else np.asarray(volume, float)
    df = pd.DataFrame({"ticker": ticker, "trade_date": pd.bdate_range(start, periods=n), "open": close, "high": high,
                       "low": low, "close": close, "volume": volume})
    if extra:
        for k, val in extra.items():
            df[k] = val
    return df


def _base_close(n: int) -> np.ndarray:
    return 100.0 + 0.3 * np.sin(np.arange(n) / 2.0)


def _eq(a, b, tol=1e-9) -> bool:
    a, b = np.asarray(a, float), np.asarray(b, float)
    both_nan = np.isnan(a) & np.isnan(b)
    return bool(np.all(both_nan | (np.abs(a - b) <= tol)))


def _mc_ref(fr: pd.DataFrame):
    """Independent MC s3.1-3.3 internals (band, PH/PL as an explicit loop, VA, Diff) used only to certify that a test
    fixture isolates ONE term of the buy/sell conjunction; the module's own vectorised path is what is under test."""
    c, h, l, v = (fr[k].to_numpy(float) for k in ("close", "high", "low", "volume"))
    cs = pd.Series(c)
    mid, sd = cs.rolling(BB_LEN).mean().to_numpy(), cs.rolling(BB_LEN).std(ddof=0).to_numpy()
    up, lo_ = mid + BB_MULT * sd, mid - BB_MULT * sd
    n = len(c); ph = np.zeros(n); pl = np.zeros(n)
    for i in range(n):
        ph[i] = 1 if (not np.isnan(up[i]) and h[i] >= up[i]) else (ph[i - 1] + 1 if i else 1)
        pl[i] = 1 if (not np.isnan(lo_[i]) and l[i] <= lo_[i]) else (pl[i - 1] + 1 if i else 1)
    va = pd.Series(v).rolling(VA_LEN).mean().to_numpy()
    macd = cs.ewm(span=12, adjust=False).mean() - cs.ewm(span=26, adjust=False).mean()
    diff = (macd - macd.ewm(span=9, adjust=False).mean()).to_numpy()
    return ph, pl, va, diff


def test_spec() -> list[dict]:
    T: list[dict] = []

    def add(name, passed, negative=False):
        T.append({"name": name, "passed": bool(passed), "negative": bool(negative)})

    # ---------- relvol50 / vol_above_50 / RH labels: constant volume 100, spike 300 at bar 80, 150 at bar 40 ----------
    n = 130
    vol = np.full(n, 100.0); vol[80] = 300.0; vol[125] = 150.0      # 125 is outside bar 80's 50-bar window
    r = compute(_frame(_base_close(n), volume=vol))
    va80 = (49 * 100 + 300) / 50
    add("relvol50: spike bar = 300/SMA50", _eq(r.loc[80, "c7_relvol50"], 300 / va80))
    add("relvol50: bar 79 (no spike in window) = 1.0", _eq(r.loc[79, "c7_relvol50"], 1.0))
    add("relvol50: bar 48 warm-up NaN, bar 49 defined", np.isnan(r.loc[48, "c7_relvol50"]) and not np.isnan(r.loc[49, "c7_relvol50"]))
    add("vol_above_50: spike bar = 1", r.loc[80, "c7_vol_above_50"] == 1.0)
    add("vol_above_50: volume == SMA50 is NOT above (strict >)", r.loc[79, "c7_vol_above_50"] == 0.0, negative=True)
    add("vol_above_50: bar after spike (100 < 104) = 0", r.loc[81, "c7_vol_above_50"] == 0.0, negative=True)
    add("rh_pct30: spike bar 300 -> state 2 (unusual)", r.loc[80, "c7_rh_pct30"] == 300.0 and r.loc[80, "c7_rh_state30"] == 2.0)
    add("rh_pct30: 150 -> 150, state 1 (elevated)", r.loc[125, "c7_rh_pct30"] == 150.0 and r.loc[125, "c7_rh_state30"] == 1.0)
    add("rh_pct30: day after spike = round(100*100/106.67) = 94, state 0", r.loc[81, "c7_rh_pct30"] == 94.0 and r.loc[81, "c7_rh_state30"] == 0.0, negative=True)
    add("rh_pct30: avg excludes today (bar 79 = 100 exactly)", r.loc[79, "c7_rh_pct30"] == 100.0)
    add("rh_pct30: bar 29 NaN (needs 30 prior bars), bar 30 defined", np.isnan(r.loc[29, "c7_rh_pct30"]) and r.loc[30, "c7_rh_pct30"] == 100.0)
    add("rh_pct21: spike 300 -> state 2; next day round(100/109.52)=91 -> 0",
        r.loc[80, "c7_rh_pct21"] == 300.0 and r.loc[80, "c7_rh_state21"] == 2.0 and r.loc[81, "c7_rh_pct21"] == 91.0 and r.loc[81, "c7_rh_state21"] == 0.0)
    add("rh_pct21: bar 20 NaN, bar 21 defined", np.isnan(r.loc[20, "c7_rh_pct21"]) and r.loc[21, "c7_rh_pct21"] == 100.0, negative=True)

    # ---------- squeeze-run mean with sqz_len provided ----------
    sl = np.zeros(n); sl[70:75] = [1, 2, 3, 4, 5]
    vol2 = np.full(n, 100.0); vol2[72] = 300.0
    r = compute(_frame(_base_close(n), volume=vol2, extra={"sqz_len": sl}))
    rv = r["c7_relvol50"].values
    add("sqz_mean: last in-run bar = mean over the 5 run bars (inclusive)", _eq(r.loc[74, "c7_relvol50_sqz_mean"], np.mean(rv[70:75])))
    add("sqz_mean: release bar (sqz_len 0 after run) = mean over the completed run only", _eq(r.loc[75, "c7_relvol50_sqz_mean"], np.mean(rv[70:75])))
    add("sqz_mean: mid-run bar 72 = mean of bars 70..72", _eq(r.loc[72, "c7_relvol50_sqz_mean"], np.mean(rv[70:73])))
    add("sqz_mean: bar 76 (two bars after release) NaN", np.isnan(r.loc[76, "c7_relvol50_sqz_mean"]), negative=True)
    add("sqz_mean: bar 69 (before run) NaN", np.isnan(r.loc[69, "c7_relvol50_sqz_mean"]), negative=True)
    tier = np.zeros(n); tier[70:75] = [1, 2, 2, 3, 1]
    r2 = compute(_frame(_base_close(n), volume=vol2, extra={"tier": tier}))
    add("sqz_mean: tier path (tier>=1 = in squeeze) equals sqz_len path", _eq(r2["c7_relvol50_sqz_mean"], r["c7_relvol50_sqz_mean"]))
    # fallback: rebuild the tier from OHLC on a quiet/noisy regime series; check placement against an independent tier
    rng = np.random.default_rng(0); m = 400
    volr = np.where((np.arange(m) // 60) % 2 == 0, 0.002, 0.03)
    cr = 100 * np.exp(np.cumsum(rng.normal(0, volr)))
    fr = _frame(cr, high=cr * (1 + volr), low=cr * (1 - volr), volume=rng.integers(80, 120, m).astype(float))
    r3 = compute(fr)
    t_ind = _squeeze_tier(fr["close"], fr["high"], fr["low"])
    on = (t_ind >= 1)
    rel = (~on) & on.shift(1, fill_value=False)
    where_def = r3["c7_relvol50_sqz_mean"].notna()
    expect = (on | rel) & r3["c7_relvol50"].notna()
    add("sqz_mean: OHLC-rebuild path defined exactly on in-squeeze and release bars", bool((where_def == expect).all()) and expect.sum() > 20)
    add("sqz_mean: OHLC-rebuild path NaN off-squeeze (non-release) bars", bool(r3.loc[~(on | rel), "c7_relvol50_sqz_mean"].isna().all()), negative=True)

    # ---------- Momentum Continuation, MC s3.3: buy = PH <= 5 and volume > VA and Diff >= 0 (sell mirrored) ----------
    # Each negative case below isolates ONE term of the conjunction: the other two are certified true by _mc_ref (an
    # independent computation of PH/PL, VA and Diff), so the flag can be 0 only through the term under test.
    # Fixtures: an accelerating uptrend (Diff > 0 on every bar after warm-up; the band is never touched by the bar body)
    # and its mirror downtrend (Diff < 0). Band touches are injected as WICKS (high/low only), so the close path and hence
    # Diff are unchanged by the touch. Volume 300 on bars 70..76 (50 on bar 72), wick at bar 70 -> PH (or PL) = 1..7
    # on bars 70..76; a second wick at bar 140 sits in an all-100 volume window so that volume == VA exactly there.
    n = 160
    t = np.arange(n, dtype=float)
    up_close = 100.0 + 0.1 * t + 0.001 * t ** 2
    dn_close = 100.0 - 0.1 * t - 0.001 * t ** 2
    vol = np.full(n, 100.0); vol[70:77] = 300.0; vol[72] = 50.0

    hi = up_close + 0.02; lo = up_close - 0.02; hi[70] = up_close[70] + 8.0; hi[140] = up_close[140] + 8.0
    fr = _frame(up_close, hi, lo, vol); r = compute(fr); ph, pl, va, diff = _mc_ref(fr)
    buy = r["c7_mc_buy"]

    def buy_pre(b, w):      # the two non-window terms hold and PH == w
        return ph[b] == w and vol[b] > va[b] and diff[b] >= 0

    add("mc_buy: upper-band wick (PH=1), volume > VA, Diff >= 0 -> 1", buy_pre(70, 1) and buy[70] == 1.0)
    add("mc_buy: PH=5 (last bar inside signalWindow), volume > VA, Diff >= 0 -> 1", buy_pre(74, 5) and buy[74] == 1.0)
    add("mc_buy: PH=6 (first bar outside signalWindow), volume > VA, Diff >= 0 -> 0 (window is the only failing term)",
        buy_pre(75, 6) and buy[75] == 0.0, negative=True)
    add("mc_buy: PH=3, Diff >= 0, volume 50 < VA -> 0 (volume is the only failing term)",
        ph[72] == 3 and vol[72] < va[72] and diff[72] >= 0 and buy[72] == 0.0, negative=True)
    add("mc_buy: PH=1, Diff >= 0, volume == VA exactly -> 0 (strict >, volume is the only failing term)",
        ph[140] == 1 and vol[140] == va[140] and diff[140] >= 0 and buy[140] == 0.0, negative=True)
    add("mc_sell: no lower-band touch (PL > 5) on the buy bar -> 0", pl[70] > SIGNAL_WINDOW and r.loc[70, "c7_mc_sell"] == 0.0, negative=True)
    add("mc flags: NaN during VA warm-up (bar 48), defined at bar 49", np.isnan(buy[48]) and not np.isnan(buy[49]))
    add("mc_buy: quiet bar (no touch, volume == VA) = 0", buy[60] == 0.0, negative=True)
    # Diff is the only failing term for mc_sell: lower-band wick in the uptrend (PL=1, volume > VA, Diff > 0)
    hi = up_close + 0.02; lo = up_close - 0.02; lo[70] = up_close[70] - 8.0
    fr = _frame(up_close, hi, lo, vol); r = compute(fr); ph, pl, va, diff = _mc_ref(fr)
    add("mc_sell: PL=1, volume > VA but Diff > 0 (uptrend) -> 0 (Diff <= 0 is the only failing term)",
        pl[70] == 1 and vol[70] > va[70] and diff[70] > 0 and r.loc[70, "c7_mc_sell"] == 0.0, negative=True)

    # ---- sell mirror on the downtrend ----
    hi = dn_close + 0.02; lo = dn_close - 0.02; lo[70] = dn_close[70] - 8.0; lo[140] = dn_close[140] - 8.0
    fr = _frame(dn_close, hi, lo, vol); r = compute(fr); ph, pl, va, diff = _mc_ref(fr)
    sell = r["c7_mc_sell"]

    def sell_pre(b, w):
        return pl[b] == w and vol[b] > va[b] and diff[b] <= 0

    add("mc_sell: lower-band wick (PL=1), volume > VA, Diff <= 0 -> 1", sell_pre(70, 1) and sell[70] == 1.0)
    add("mc_sell: PL=5 (last bar inside signalWindow), volume > VA, Diff <= 0 -> 1", sell_pre(74, 5) and sell[74] == 1.0)
    add("mc_sell: PL=6 (first bar outside signalWindow), volume > VA, Diff <= 0 -> 0 (window is the only failing term)",
        sell_pre(75, 6) and sell[75] == 0.0, negative=True)
    add("mc_sell: PL=3, Diff <= 0, volume 50 < VA -> 0 (volume is the only failing term)",
        pl[72] == 3 and vol[72] < va[72] and diff[72] <= 0 and sell[72] == 0.0, negative=True)
    add("mc_sell: PL=1, Diff <= 0, volume == VA exactly -> 0 (strict >, volume is the only failing term)",
        pl[140] == 1 and vol[140] == va[140] and diff[140] <= 0 and sell[140] == 0.0, negative=True)
    add("mc_buy: no upper-band touch (PH > 5) on the sell bar -> 0", ph[70] > SIGNAL_WINDOW and r.loc[70, "c7_mc_buy"] == 0.0, negative=True)
    # Diff is the only failing term for mc_buy: upper-band wick in the downtrend (PH=1, volume > VA, Diff < 0)
    hi = dn_close + 0.02; lo = dn_close - 0.02; hi[70] = dn_close[70] + 8.0
    fr = _frame(dn_close, hi, lo, vol); r = compute(fr); ph, pl, va, diff = _mc_ref(fr)
    add("mc_buy: PH=1, volume > VA but Diff < 0 (downtrend) -> 0 (Diff >= 0 is the only failing term)",
        ph[70] == 1 and vol[70] > va[70] and diff[70] < 0 and r.loc[70, "c7_mc_buy"] == 0.0, negative=True)

    # ---------- Momentum Reversal (buy): big red bar (high 100, low 89.9, close 90) then reclaim of its high ----------
    cl = _base_close(n); hi = cl + 0.02; lo = cl - 0.02
    cl[63] = 90.0; hi[63] = 100.0; lo[63] = 89.9            # 21-bar low bar, low <= lower band; HOLB = 100
    cl[64] = 95.0; hi[64] = 95.1; lo[64] = 94.9             # below HOLB, no new low
    cl[65] = 100.5; hi[65] = 100.6; lo[65] = 100.4          # first close > HOLB, PL = 3 -> reversal buy
    cl[66] = 101.0; hi[66] = 101.1; lo[66] = 100.9          # second close above -> one-shot, no signal
    cl[93] = 90.0; hi[93] = 100.0; lo[93] = 89.9            # second episode: reclaim only after 7 bars -> outside window
    for j in range(94, 100):
        cl[j] = 95.0; hi[j] = 95.1; lo[j] = 94.9
    cl[100] = 100.5; hi[100] = 100.6; lo[100] = 100.4
    r = compute(_frame(cl, hi, lo))
    add("mr_buy: first close above the 21-bar-low bar's high within 5 bars of a lower-band touch -> 1", r.loc[65, "c7_mr_buy"] == 1.0)
    add("mr_buy: bar still below HOLB -> 0", r.loc[64, "c7_mr_buy"] == 0.0, negative=True)
    add("mr_buy: second close above HOLB -> 0 (one-shot)", r.loc[66, "c7_mr_buy"] == 0.0, negative=True)
    add("mr_buy: the low bar itself -> 0", r.loc[63, "c7_mr_buy"] == 0.0, negative=True)
    add("mr_buy: reclaim 7 bars after the touch (PL=8 > 5) -> 0", r.loc[100, "c7_mr_buy"] == 0.0 and (r.loc[94:99, "c7_mr_buy"] == 0.0).all(), negative=True)
    add("mr_buy: exactly one signal in the whole series", r["c7_mr_buy"].sum() == 1.0)
    add("mr flags: NaN for the first 20 bars, defined at bar 20", r.loc[:19, "c7_mr_buy"].isna().all() and not np.isnan(r.loc[20, "c7_mr_buy"]))
    # ---------- Momentum Reversal (sell), mirror ----------
    cl = _base_close(n); hi = cl + 0.02; lo = cl - 0.02
    cl[63] = 110.0; hi[63] = 110.1; lo[63] = 100.0           # 21-bar high bar; LOHB = 100
    cl[64] = 105.0; hi[64] = 105.1; lo[64] = 104.9
    cl[65] = 99.5; hi[65] = 99.6; lo[65] = 99.4              # first close < LOHB, PH = 3
    cl[66] = 99.0; hi[66] = 99.1; lo[66] = 98.9
    r = compute(_frame(cl, hi, lo))
    add("mr_sell: first close below the 21-bar-high bar's low within 5 bars of an upper-band touch -> 1", r.loc[65, "c7_mr_sell"] == 1.0)
    add("mr_sell: bar still above LOHB -> 0", r.loc[64, "c7_mr_sell"] == 0.0, negative=True)
    add("mr_sell: second close below -> 0 (one-shot)", r.loc[66, "c7_mr_sell"] == 0.0, negative=True)
    add("mr_buy: 0 throughout the sell scenario", (r["c7_mr_buy"].fillna(0) == 0).all(), negative=True)

    # ---------- VWAPMax daily branch: anchor 2022-01-01 ----------
    n = 120
    cl = 100.0 + 0.3 * np.sin(np.arange(n) / 2.0)
    fr = _frame(cl, volume=np.linspace(100, 200, n), start="2021-11-01")
    a = int((fr["trade_date"] >= VWAPMAX_START).values.argmax())
    add("vwapmax: anchor is the first trading day on/after 2022-01-01 (2022-01-03)", fr.loc[a, "trade_date"] == pd.Timestamp("2022-01-03"))
    cl2 = cl.copy(); cl2[a + 10:a + 20] = 95.0; cl2[a + 20:] = 105.0
    fr = _frame(cl2, volume=np.linspace(100, 200, n), start="2021-11-01")
    r = compute(fr)
    hlc3 = ((fr["high"] + fr["low"] + fr["close"]) / 3).values; vv = fr["volume"].values
    k = a + 15
    vwap_k = np.sum(hlc3[a:k + 1] * vv[a:k + 1]) / np.sum(vv[a:k + 1])
    # running SD per A2 with the as-of-bar mean
    means = np.cumsum(hlc3[a:k + 1] * vv[a:k + 1]) / np.cumsum(vv[a:k + 1])
    sd_k = np.sqrt(np.sum((hlc3[a:k + 1] - means) ** 2 * vv[a:k + 1]) / np.sum(vv[a:k + 1]))
    add("vwapmax_z: (close - VWAP)/running SD matches an independent cumulative computation", _eq(r.loc[k, "c7_vwapmax_z"], (fr.loc[k, "close"] - vwap_k) / sd_k, 1e-9))
    add("vwapmax: NaN before the anchor date", r.loc[:a - 1, ["c7_vwapmax_z", "c7_vwapmax_ema3_above", "c7_vwapmax_cross"]].isna().all().all(), negative=True)
    add("vwapmax_z: NaN on the anchor bar (SD = 0), above defined, cross NaN (no prior VWAP)",
        np.isnan(r.loc[a, "c7_vwapmax_z"]) and not np.isnan(r.loc[a, "c7_vwapmax_ema3_above"]) and np.isnan(r.loc[a, "c7_vwapmax_cross"]))
    ab = r["c7_vwapmax_ema3_above"]
    cross = r["c7_vwapmax_cross"]
    legs = cross.loc[a + 10:]                                  # the oscillating first leg crosses many times by design
    up_bars = legs[legs == 1.0].index.tolist(); dn_bars = legs[legs == -1.0].index.tolist()
    add("vwapmax_cross: one down-cross in the 95 leg, one up-cross in the 105 leg", len(dn_bars) == 1 and len(up_bars) == 1 and a + 10 <= dn_bars[0] < a + 20 and up_bars[0] >= a + 20)
    ok_edges = all(ab[b] == 1.0 and ab[b - 1] == 0.0 for b in up_bars) and all(ab[b] == 0.0 and ab[b - 1] == 1.0 for b in dn_bars)
    add("vwapmax_cross: a cross bar is exactly an above/below transition", ok_edges)
    add("vwapmax_cross: the bar after the up-cross is 0 (no repeat)", cross[up_bars[0] + 1] == 0.0 if up_bars else False, negative=True)
    add("vwapmax_ema3_above: the bar before the up-cross is 0", ab[up_bars[0] - 1] == 0.0 if up_bars else False, negative=True)

    # ---------- no look-ahead: appending future bars must not change earlier rows ----------
    n = 130
    cl = _base_close(n); hi = cl + 0.02; lo = cl - 0.02; vol = np.full(n, 100.0)
    cl[63] = 90.0; hi[63] = 100.0; lo[63] = 89.9; cl[64] = 95.0; hi[64] = 95.1; lo[64] = 94.9
    cl[65] = 100.5; hi[65] = 100.6; lo[65] = 100.4; cl[70] = 108.0; hi[70] = 108.2; lo[70] = 107.8; vol[70] = 300.0
    sl = np.zeros(n); sl[55:62] = np.arange(1, 8)
    fr = _frame(cl, hi, lo, vol, start="2021-11-01", extra={"sqz_len": sl})
    full = compute(fr); cut = compute(fr.iloc[:90])
    same = all(_eq(full.loc[:89, col].values, cut[col].values) for col in COLUMNS)
    add("no look-ahead: first 90 rows identical with and without 40 future bars (all columns)", same)
    # a future volume spike / price shock changes nothing before it
    fr2 = fr.copy(); fr2.loc[95, "volume"] = 1e6; fr2.loc[95, "close"] = 50.0; fr2.loc[95, "low"] = 49.0
    r2 = compute(fr2)
    add("no look-ahead: a shock at bar 95 leaves rows 0..94 unchanged", all(_eq(full.loc[:94, col].values, r2.loc[:94, col].values) for col in COLUMNS), negative=True)
    # cross-ticker isolation: two tickers concatenated == each alone
    frB = _frame(cl[::-1].copy(), hi[::-1].copy(), lo[::-1].copy(), vol[::-1].copy(), start="2021-11-01", ticker="B", extra={"sqz_len": sl})
    both = compute(pd.concat([frB, fr], ignore_index=True))
    aloneA, aloneB = compute(fr), compute(frB)
    bothA = both[both["ticker"] == "T"].reset_index(drop=True); bothB = both[both["ticker"] == "B"].reset_index(drop=True)
    add("cross-ticker isolation: concatenated tickers reproduce the single-ticker results",
        all(_eq(bothA[c_].values, aloneA[c_].values) and _eq(bothB[c_].values, aloneB[c_].values) for c_ in COLUMNS))
    # row contract: every input row returned, output sorted by (ticker, trade_date)
    add("contract: one output row per input row, sorted by (ticker, trade_date)",
        len(both) == len(fr) + len(frB) and both["ticker"].is_monotonic_increasing and (both.groupby("ticker")["trade_date"].apply(lambda s: s.is_monotonic_increasing)).all())
    return T


# --------------------------------------------------------------------------------------------- CLI
def _sample(n_tickers: int, seed: int = 7) -> None:
    panel = pd.read_parquet(PANEL, columns=BAR_COLS)          # bar columns only; no outcome columns exist in the panel
    rng = np.random.default_rng(seed)
    keep = rng.choice(np.sort(panel["ticker"].unique()), size=n_tickers, replace=False)
    panel = panel[panel["ticker"].isin(keep)].reset_index(drop=True)
    if EVENTS.exists():                                       # the run bound only: `sqz_len` column, nothing else is read
        ev = pd.read_parquet(EVENTS, columns=["ticker", "trade_date", "sqz_len"], filters=[("ticker", "in", list(keep))])
        ev["trade_date"] = pd.to_datetime(ev["trade_date"])
        panel["trade_date"] = pd.to_datetime(panel["trade_date"])
        panel = panel.merge(ev, on=["ticker", "trade_date"], how="left")
        print(f"events sqz_len merged: {panel['sqz_len'].notna().mean():.4f} of rows")
    t0 = time.time()
    out = compute(panel)
    dt = time.time() - t0
    print(f"sample: tickers={n_tickers} rows={len(out):,} runtime={dt:.1f}s ({dt / n_tickers * 1975 / 60:.1f} min projected for 1,975 tickers)")
    print(f"{'column':26s} {'nonmiss':>8s} {'min':>12s} {'median':>12s} {'max':>12s}")
    for col in COLUMNS:
        s = out[col]
        print(f"{col:26s} {s.notna().mean():8.4f} {s.min():12.4f} {s.median():12.4f} {s.max():12.4f}")
    if "sqz_len" in panel.columns:
        alt = compute(panel.drop(columns=["sqz_len"]))       # OHLC-rebuild path vs the events-table bound (same-day logic)
        a_, b_ = out["c7_relvol50_sqz_mean"].values, alt["c7_relvol50_sqz_mean"].values
        agree = np.mean((np.isnan(a_) & np.isnan(b_)) | (np.abs(a_ - b_) <= 1e-6))
        print(f"sqz_mean agreement, events sqz_len vs OHLC rebuild: {agree:.6f} of rows")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--sample":
        _sample(int(sys.argv[2]))
    else:
        res = test_spec()
        for t in res:
            print(f"[{'PASS' if t['passed'] else 'FAIL'}] {'(neg) ' if t['negative'] else '      '}{t['name']}")
        npass = sum(t["passed"] for t in res); nfail = len(res) - npass; nneg = sum(t["negative"] for t in res)
        print(f"{'PASS' if nfail == 0 else 'FAIL'}: {npass} passed, {nfail} failed, {nneg} negative cases")
        sys.exit(0 if nfail == 0 else 1)
