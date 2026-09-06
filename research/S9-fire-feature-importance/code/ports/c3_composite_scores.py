"""S9 cluster C3 — Composite scores at the daily Squeeze Ultra fire (clean-room port, features only).

Specs implemented (section 3 'Computation' of each, daily chart parameterisation):
  domains/technical-systems/simpler/indicators/big3-squeeze.md          (15-vs-15 Big 3 score, lower pane, extended SP)
  domains/technical-systems/simpler/indicators/big3-squeeze-labels.md   (Trend / Structure / Momentum pillars and labels)
  domains/technical-systems/simpler/indicators/true-momentum-score.md   (True Momentum Score: MA, ATRv, MACDv, TO, HLP, totals)
Referenced for sub-objects the three specs delegate to:
  domains/technical-systems/simpler/indicators/hg-atr-trailing-stops.md s A3  (the platform ATR trailing stop, 'modified' TR)
  domains/technical-systems/simpler/indicators/true-momentum.md s 3.1        (TM / Sig oscillator; Day -> HTF Week, L1 = L2 = 21)
  domains/technical-systems/simpler/indicators/hilo-elite.md s 6              (cross convention: 'crosses above L' = D[1] <= L < D)
Conventions inherited from S1b-v2 / S9 HYPOTHESIS s2: EMA = ewm(span=L, adjust=False); sigma = population std (ddof=0);
TR = max(high, close[1]) - min(low, close[1]); per-ticker on trade_date ascending. No outcome column is read anywhere here.

WEEKLY RULE (S9 s3: 'weekly states from completed weeks'): weekly bars are built per ticker from its daily rows, weeks
ending Friday (Sat..Fri); the ticker's last row of a week closes the weekly bar; the weekly value becomes available on that
row (inclusive) and is carried forward until the next week closes; before it, the prior completed week's value applies.
The ticker's final week is treated as closed only if its last row is a Friday (otherwise it is the partial current week).

OUTPUT COLUMNS (all rows; NaN where undefined):
  --- Big 3 (big3-squeeze.md s3) ---
  c3_b3_bull          BullScore in [0, 15]: count of the 15 bull conditions (1) Diff > 0 and Diff > Diff[1]; (2) SMA50 rising;
                      (3) EMA21 rising; (4) SMA200 rising; (5) SP; (6) close > EMA21; (7) close > SMA50; (8) close > SMA200;
                      (9) EMA8 > EMA21; (10) EMA8 > SMA50; (11) EMA8 > SMA200; (12) EMA21 > SMA50; (13) EMA21 > SMA200;
                      (14) SMA50 > SMA200; (15) ATRBULL. Diff = EMA24(close) - EMA52(close) - EMA9(EMA24 - EMA52).
                      'rising' = x > x[1]. SP (this file's extended stack) = EMA5 > EMA8 > EMA21 > EMA34 and EMA21 > SMA50 and
                      EMA8 > SMA200 and close > SMA200 and SMA50 rising. ATRBULL = close > ATRTrailingStop(9, 2.4, EMA,
                      modified) (hg-atr-trailing-stops.md s A3). NaN until SMA200[1] and the stop are defined (warm-up 201).
  c3_b3_bear          BearScore in [0, 15]: the exact mirrors ('<', falling, SN, ATRBEAR); SN = EMA5 < EMA8 < EMA21 < EMA34 and
                      EMA21 < SMA50 (asymmetric, as the spec states).
  c3_b3_score         B3Score = BullScore - BearScore in [-15, 15].
  --- Big 3 pillars (big3-squeeze-labels.md s3, simple SP/SN as that file states) ---
  c3_b3_trend         TRENDSCORE = #{SMA50, EMA21, SMA200 rising} - #{falling}, in [-3, 3].
  c3_b3_structure     SSCORE = (11 bull tests: SP_simple; close > EMA21; close > SMA50; close > SMA200; EMA8 > EMA21;
                      EMA8 > SMA50; EMA8 > SMA200; EMA21 > SMA50; EMA21 > SMA200; SMA50 > SMA200; close > ATR stop) minus
                      the 11 bear mirrors, in [-11, 11]. SP_simple = EMA5 > EMA8 > EMA21 > EMA34 and EMA21 > SMA50.
  c3_b3_momentum      Bull1 - Bear1: Bull1 = Diff > 0 and Diff > Diff[1]; Bear1 = Diff < 0 and Diff < Diff[1]; in {-1, 0, 1}.
  c3_b3_trend_lbl     labels s4 ' TREND ': +1 green (TRENDSCORE > 2), -1 red (< -2), 0 blue.
  c3_b3_structure_lbl labels s4 ' STRUCTURE ': +1 green (SSCORE > 6), -1 red (< -6), 0 blue.
  c3_b3_momentum_lbl  labels s4 ' MOMENTUM ' as an ordinal: +2 green (Diff > 0 and rising), +1 dark green (> 0, not rising),
                      -2 red (< 0 and falling), -1 dark red (< 0, not falling), 0 blue (Diff == 0).
  --- True Momentum Score (true-momentum-score.md s3, DAY class) ---
  c3_tms_ma           s3.1 MA in [-35, 35]: weighted bull count (EMA10 > EMA20: 2; EMA10 > SMA50: 3; EMA20 > SMA50: 3;
                      SMA50 > SMA200 if has200: 2), SMA50/SMA200 replaced by the cumulative mean of closes while undefined;
                      mapping with has200: 10->35, >=7->30, >=5->20, >=3->10, >=1->5, 0->0; without has200: >=7->35,
                      >=5->25, >=3->10, else 0; bear mirrored with '<' and negative sign; MA = Bull_MA + Bear_MA.
  c3_tms_atr          s3.2 ATRv: +5 if close > ATRTrailingStop(10, 3.1, EMA, modified), -5 if below, 0 if the stop is undefined.
  c3_tms_macd         s3.3 MACDv (daily lengths 55 / 75 / 55): hist = (EMA55 - EMA75) - EMA55(EMA55 - EMA75); +5 / -5 / 0.
  c3_tms_to           s3.4 TO = TO_A + TO_B + TO_C in [-45, 45] on TM / Sig from true-momentum.md s3.1 computed on COMPLETED
                      WEEKLY closes (Day -> Week, L1 = L2 = 21): delta = C_W - C_W[1]; A1 = EMA21(delta); A2 = EMA21(|delta|);
                      A3 = A1/A2 (0 if A2 <= 0); TM = 50(1 + A3); Sig = EMA21(TM); mapped to daily rows by the WEEKLY RULE.
                      gap = TM - Sig, d = |gap|; ExtremeBull = TM >= 66 and Sig >= 66; ExtremeBear = TM <= 40 and Sig <= 40;
                      DeltaBull = TM >= 60 and Sig >= 59.5; DeltaBear = TM <= 45 and Sig <= 45.
                      TO_A (first match): d >= 1.4 -> +-15 by sign(gap); ExtremeBull & TM > Sig & d >= 0.1 -> +15;
                      ExtremeBear & TM < Sig & d >= 0.1 -> -15; DeltaBull & TM > Sig & d >= 1 -> +15; DeltaBear & TM < Sig
                      & d >= 1 -> -15; else 0.
                      PosBias (first match): EB & d >= 0.25 & TM > Sig -> +20; EBr & d >= 0.25 & TM < Sig -> -20; DB & d >= 2.5
                      & TM > Sig -> +20; DBr & d >= 1.1 & TM < Sig -> -20; both >= 55 & d >= 3.9 & TM > Sig -> +20; both >= 50
                      & d >= 5 & TM > Sig -> +20; both <= 50 & d >= 2 & TM < Sig -> -20; both >= 50 & d >= 3 & TM > Sig -> +10;
                      both <= 50 & d >= 1.5 & TM < Sig -> -10; else 0.
                      OverrideBias: gap >= 10 -> +10; gap <= -10 -> -10; else 0. TO_B = PosBias if != 0 else OverrideBias.
                      TO_C (only if d >= 3.5): TM >= 51 & Sig <= 50 -> +10; TM <= 49.3 & Sig >= 50 -> -10; else 0.
                      NaN until the second completed weekly bar (delta undefined before it).
  c3_tms_hlp          s3.5 HLP in {-20, -5, 0, 5, 20}: SlowD = FullD of StochasticFull(%K 99, %D 3, slowing 3, EMA) =
                      EMA3(EMA3(100 (close - LL99(low)) / (HH99(high) - LL99(low)))); SlowD_X = EMA100(EMA3(%K_raw over 100)).
                      Daily ladder: upD_i = SlowD crosses above U_i (U = 75.8, 74.02, 73, 70.02, 68.6, 66.5, 64.45, 63, 62.1,
                      59.26, 55.1, 51.65, 44.75, 41.6, 39.9); downD_i = crosses below D_i (D = 32.5, 34, 37.25, 39.65, 42.4,
                      45.05, 47.5, 50.4, 57.4, 59.25, 62, 64.45, 67.9, 71.4, 73.6). ROC events on r = SlowD - SlowD[1] and the
                      ratio events exactly as s3.5. anyBuy = any upD_i or buy event; anySell = any downD_i or sell event;
                      thrust latch +1 on anyBuy, -1 on anySell (buy wins), else carry (initial 0). BullCycle = SlowD > SlowD_X;
                      BearCycle = SlowD < SlowD_X. HLP_A = +-5 by thrust (0 if thrust 0); HLP_B = +15 if thrust = +1 and
                      BullCycle, -15 if thrust = -1 and BearCycle, else 0. HLP = HLP_A + HLP_B.
  c3_tms_total        s3.6 total = TO + HLP + MA + ATRv + MACDv + penalty; penalty = 0 (intraday-only term). NaN iff TO is NaN.
  c3_tms_trend_pct    s3.6 Trend% = (MA + ATRv + penalty) * 100 / 40.
  c3_tms_momo_pct     s3.6 Momo% = (TO + HLP + MACDv) * 100 / 60 (may exceed +-100, as the spec notes).

AMBIGUITY (minimal choices, all logged; no invented thresholds):
  1. Bollinger StDev basis for the Big 3 squeeze is not needed here (the squeeze dot, A+, Slingshot and zone flags are
     not C3 features; C1/C2 carry the squeeze and zone states). Nothing in this module uses a standard deviation.
  2. EMA seeding: pandas ewm(adjust=False) seeds every EMA with its first defined value (the platform ExpAverage
     behaves the same way per squeeze-ultra.md s5); MACD histograms are therefore defined from the first bar and are
     provisional over roughly the first 2-3 slow lengths, exactly as on a chart with the same history loaded.
  3. Big 3 warm-up: the specs (big3-squeeze.md s5) give 201 bars; all nine Big 3 columns are NaN until SMA200[1], the
     ATR stop and Diff[1] are all defined, rather than scoring undefined comparisons as false.
  4. ATR trailing stop (hg-atr-trailing-stops.md s A3): 'modified' true range TR_mod = max(min(H - L, 1.5 * SMA_n(H - L)),
     HRef, LRef) is defined once SMA_n(H - L) is; loss = factor * EMA_n(TR_mod) is 'valid' from that bar on; firstTrade =
     long (the study default). The flip test uses the close against the previous bar's trail. History starts at the
     ticker's first panel row, so the stop's early state depends on the loaded history exactly as it does on a chart.
  5. TMS MA warm-up substitute (s3.1) uses the cumulative mean of closes from the ticker's first panel row; has200 =
     SMA200 defined (row index >= 199 within the ticker). Spec-verbatim, so c3_tms_ma is defined from the first bar.
  6. TMS ATRv is 0 (not NaN) while the stop is undefined, as s3.2 states; MACDv is defined from the first bar (item 2).
  7. HLP while SlowD is undefined (first 98 bars): no level or ROC event can fire, the thrust latch stays at its initial
     0 and HLP = 0, as the platform latch would; HLP is therefore 0 rather than NaN during warm-up.
  8. Cross semantics for the 30 ladder levels: 'crosses above L' = SlowD[1] <= L < SlowD; 'crosses below L' =
     SlowD[1] >= L > SlowD (hilo-elite.md s6). Exact touches are measure-zero on continuous data.
  9. Stochastic range zero (HH99 == LL99, a halted or constant name): %K_raw is NaN on that bar (no division by zero is
     invented); the EMAs carry through pandas' NaN handling.
 10. Weekly bar closure at the data edge: a ticker's final week is closed only if its last row is a Friday. A cut that
     lands on the day before a Friday holiday will therefore treat that week as partial in the truncated build and as
     closed in the full build (one day of TO differs); no holiday calendar is used (CLAUDE.md s1: nothing from outside).
 11. The Big 3 score uses the lower-pane extended SP (big3-squeeze.md s3); the three pillars use the simple SP of
     big3-squeeze-labels.md s3, as each file states. Their sums can differ by one point on bars where SP_simple holds and
     SP_extended does not (big3-squeeze.md s7); the pillar sum is not emitted as a second score (S8 s3 one-object rule).
 12. Momentum label colours are encoded as the ordinal +2/+1/0/-1/-2 (green/dark green/blue/dark red/red) so one column
     carries the five-way label; the two three-way labels are +1/0/-1.
 13. 'Rising'/'falling' for MA slopes are strict comparisons with the previous bar; a flat MA scores neither side.

NOT COMPUTABLE from daily OHLCV (and therefore not emitted):
  - true-momentum-score.md s3.6 intraday penalty (-5 below SMA200 on intraday charts) — class DAY, term is 0 by definition.
  - Intraday and above-daily parameterisations (MACD 34/55/55 and 21/55/34; stochastic 50 and 35/50 or 55/55; the two
    other level ladders): no intraday bars in the lake and the chart class is DAY (S9 s0 scope).
  - The platform-study duplicate 'MD' of the MACD histogram (big3-squeeze-labels.md s3) — same object as Diff.
  - The Big 3 squeeze dot, A+, Slingshot arrows and ENTRY zones (big3-squeeze.md s3/s4) are computable but are not C3
    features (S9 s3 row C3 lists the score, pillars and labels; the zone flag belongs to C2 and the squeeze to C1).
  - Candle colours, bubbles and regime-transition bubbles (true-momentum-score.md s4) — display of the total; not s3.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

KEY = "c3_"
COLUMNS = [KEY + c for c in (
    "b3_bull", "b3_bear", "b3_score", "b3_trend", "b3_structure", "b3_momentum",
    "b3_trend_lbl", "b3_structure_lbl", "b3_momentum_lbl",
    "tms_ma", "tms_atr", "tms_macd", "tms_to", "tms_hlp", "tms_total", "tms_trend_pct", "tms_momo_pct")]

PANEL = Path(__file__).resolve().parents[4] / "lake" / "s1_panel_v1" / "panel.parquet"
OHLCV = ["ticker", "trade_date", "open", "high", "low", "close", "volume"]

# true-momentum-score.md s3.5, DAY class ladders (15 up-levels, 15 down-levels)
U_DAY = np.array([75.8, 74.02, 73, 70.02, 68.6, 66.5, 64.45, 63, 62.1, 59.26, 55.1, 51.65, 44.75, 41.6, 39.9])
D_DAY = np.array([32.5, 34, 37.25, 39.65, 42.4, 45.05, 47.5, 50.4, 57.4, 59.25, 62, 64.45, 67.9, 71.4, 73.6])
# true-momentum.md s2: Day chart -> HTF Week, L1 = 21, L2 = 21
TM_L1, TM_L2 = 21, 21
WEEK_REF = pd.Timestamp("2016-07-02")   # a Saturday: (date - WEEK_REF).days // 7 groups Sat..Fri into one week


# ----------------------------------------------------------------------------- primitives
def ema(s: pd.Series, n: int) -> pd.Series:
    return s.ewm(span=n, adjust=False).mean()


def sma(s: pd.Series, n: int) -> pd.Series:
    return s.rolling(n, min_periods=n).mean()


def modified_tr(h: pd.Series, l: pd.Series, c: pd.Series, n: int) -> pd.Series:
    """hg-atr-trailing-stops.md s A3 'modified true range'. NaN until SMA_n(H - L) is defined."""
    hl = h - l
    hilo = np.minimum(hl, 1.5 * sma(hl, n))
    pc, ph, pl = c.shift(1), h.shift(1), l.shift(1)
    href = np.where(l <= ph, h - pc, (h - pc) - 0.5 * (l - ph))
    lref = np.where(h >= pl, pc - l, (pc - l) - 0.5 * (pl - h))
    tr = np.fmax(np.fmax(hilo.values, href), lref)
    tr[np.isnan(hilo.values)] = np.nan
    return pd.Series(tr, index=h.index)


def atr_trailing_stop(h: pd.Series, l: pd.Series, c: pd.Series, n: int, factor: float) -> np.ndarray:
    """hg-atr-trailing-stops.md s A3 state machine: EMA_n of the modified TR, firstTrade long, flip on close vs trail[1]."""
    loss = (factor * ema(modified_tr(h, l, c, n), n)).values
    cv = c.values
    trail = np.full(len(cv), np.nan)
    state = 0
    for i in range(len(cv)):
        li = loss[i]
        if np.isnan(li):
            continue
        ci = cv[i]
        if state == 0:
            state = 1; trail[i] = ci - li
        elif state == 1:
            if ci > trail[i - 1]:
                trail[i] = max(trail[i - 1], ci - li)
            else:
                state = -1; trail[i] = ci + li
        else:
            if ci < trail[i - 1]:
                trail[i] = min(trail[i - 1], ci + li)
            else:
                state = 1; trail[i] = ci - li
    return trail


def macd_hist(c: pd.Series, fast: int, slow: int, sig: int) -> pd.Series:
    m = ema(c, fast) - ema(c, slow)
    return m - ema(m, sig)


def full_stoch_d(h: pd.Series, l: pd.Series, c: pd.Series, k_len: int, d_len: int, slowing: int = 3) -> pd.Series:
    """true-momentum-score.md s6: %K_raw = 100 (C - LL_K)/(HH_K - LL_K); FullK = EMA_slowing(%K_raw); FullD = EMA_D(FullK)."""
    ll = l.rolling(k_len, min_periods=k_len).min()
    hh = h.rolling(k_len, min_periods=k_len).max()
    rng = hh - ll
    raw = 100.0 * (c - ll) / rng.where(rng > 0)      # AMBIGUITY 9: zero range -> NaN
    return ema(ema(raw, slowing), d_len)


def tm_sig_from_closes(cw: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """true-momentum.md s3.1 on a completed-HTF close series (weekly for the daily chart)."""
    s = pd.Series(cw, dtype=float)
    delta = s.diff()
    a1 = ema(delta, TM_L1)
    a2 = ema(delta.abs(), TM_L1)
    a3 = (a1 / a2.where(a2 > 0)).fillna(0.0).where(a1.notna())   # A3 = 0 when A2 <= 0; NaN while A1 undefined
    tm = 50.0 * (1.0 + a3)
    sig = ema(tm, TM_L2)
    return tm.values, sig.values


def to_from_tm_sig(tm: np.ndarray, sig: np.ndarray) -> np.ndarray:
    """true-momentum-score.md s3.4: TO = TO_A + TO_B + TO_C with first-match priority."""
    tm = np.asarray(tm, float); sig = np.asarray(sig, float)
    with np.errstate(invalid="ignore"):
        gap = tm - sig; d = np.abs(gap)
        up = tm > sig; dn = tm < sig
        eb = (tm >= 66) & (sig >= 66); ebr = (tm <= 40) & (sig <= 40)
        db = (tm >= 60) & (sig >= 59.5); dbr = (tm <= 45) & (sig <= 45)
        to_a = np.select([d >= 1.4, eb & up & (d >= 0.1), ebr & dn & (d >= 0.1), db & up & (d >= 1), dbr & dn & (d >= 1)],
                         [np.where(up, 15.0, -15.0), 15.0, -15.0, 15.0, -15.0], 0.0)
        pos = np.select([eb & (d >= 0.25) & up, ebr & (d >= 0.25) & dn, db & (d >= 2.5) & up, dbr & (d >= 1.1) & dn,
                         (tm >= 55) & (sig >= 55) & (d >= 3.9) & up, (tm >= 50) & (sig >= 50) & (d >= 5) & up,
                         (tm <= 50) & (sig <= 50) & (d >= 2) & dn, (tm >= 50) & (sig >= 50) & (d >= 3) & up,
                         (tm <= 50) & (sig <= 50) & (d >= 1.5) & dn],
                        [20.0, -20.0, 20.0, -20.0, 20.0, 20.0, -20.0, 10.0, -10.0], 0.0)
        override = np.select([gap >= 10, gap <= -10], [10.0, -10.0], 0.0)
        to_b = np.where(pos != 0, pos, override)
        to_c = np.where(d >= 3.5, np.select([(tm >= 51) & (sig <= 50), (tm <= 49.3) & (sig >= 50)], [10.0, -10.0], 0.0), 0.0)
    out = to_a + to_b + to_c
    out[np.isnan(tm) | np.isnan(sig)] = np.nan
    return out


def hlp_from_slowd(slowd: np.ndarray, slowd_x: np.ndarray) -> np.ndarray:
    """true-momentum-score.md s3.5 (DAY ladders): level crosses, ROC and ratio events, thrust latch, cycle, HLP."""
    s = np.asarray(slowd, float); sx = np.asarray(slowd_x, float)
    sp = np.concatenate([[np.nan], s[:-1]])
    with np.errstate(invalid="ignore"):
        r = s - sp
        up_lvl = ((sp[:, None] <= U_DAY[None, :]) & (s[:, None] > U_DAY[None, :])).any(axis=1)   # AMBIGUITY 8
        dn_lvl = ((sp[:, None] >= D_DAY[None, :]) & (s[:, None] < D_DAY[None, :])).any(axis=1)
        sell_ob = ((s >= 87.4) & (s <= 91.08) & (r <= -1.95)) | ((s >= 92.38) & (s <= 94.329) & (r <= -2.11)) | \
                  ((s >= 78.6) & (s <= 100) & (r <= -2.65))
        buy_ob = ((s >= 90.68) & (s <= 93.16) & (r >= 2.02)) | ((s >= 87) & (s <= 96) & (r >= 2.5)) | \
                 ((s >= 93.48) & (s <= 95.43) & (r >= 1.405)) | ((s >= 81) & (s <= 100) & (r >= 3.14))
        sell_os = ((s >= 12.75) & (s <= 24.6) & (r <= -3.3)) | ((s >= 1) & (s <= 76) & (r <= -4.1)) | \
                  ((s >= 1) & (s <= 100) & (r <= -6))
        buy_os = ((s >= 36) & (s <= 100) & (r >= 4.45)) | ((s >= 22.5) & (s <= 100) & (r >= 5.05))
        ratio_buy = ((s >= 1.42 * sp) & (s >= 10)) | ((s >= 1.57 * sp) & (s >= 7.5) & (s < 10))
        ratio_sell = (s <= 0.89 * sp) & (s >= 10)
        any_buy = up_lvl | buy_ob | buy_os | ratio_buy
        any_sell = dn_lvl | sell_ob | sell_os | ratio_sell
        thrust = pd.Series(np.where(any_buy, 1.0, np.where(any_sell, -1.0, np.nan))).ffill().fillna(0.0).values
        bull_cycle = s > sx; bear_cycle = s < sx
    hlp_a = 5.0 * thrust
    hlp_b = np.where((thrust == 1) & bull_cycle, 15.0, np.where((thrust == -1) & bear_cycle, -15.0, 0.0))
    return hlp_a + hlp_b


def weekly_close_flag(dates: pd.Series) -> np.ndarray:
    """WEEKLY RULE: True on the ticker's last row of each Sat..Fri week; the final week only if that row is a Friday."""
    wk = ((dates - WEEK_REF).dt.days // 7).values
    last = np.ones(len(wk), dtype=bool)
    last[:-1] = wk[:-1] != wk[1:]
    if len(wk):
        last[-1] = dates.iloc[-1].dayofweek == 4      # AMBIGUITY 10
    return last


# ----------------------------------------------------------------------------- per-ticker
def _ma_points(cnt: np.ndarray, has200: np.ndarray) -> np.ndarray:
    with_200 = np.select([cnt >= 10, cnt >= 7, cnt >= 5, cnt >= 3, cnt >= 1], [35.0, 30.0, 20.0, 10.0, 5.0], 0.0)
    without = np.select([cnt >= 7, cnt >= 5, cnt >= 3], [35.0, 25.0, 10.0], 0.0)
    return np.where(has200, with_200, without)


def _per_ticker(g: pd.DataFrame) -> pd.DataFrame:
    c, h, l = g["close"].astype(float), g["high"].astype(float), g["low"].astype(float)
    out = pd.DataFrame({"ticker": g["ticker"].values, "trade_date": g["trade_date"].values})
    n = len(g)

    # ================= Big 3 (big3-squeeze.md s3; big3-squeeze-labels.md s3/s4) =================
    e5, e8, e21, e34 = ema(c, 5), ema(c, 8), ema(c, 21), ema(c, 34)
    s50, s200 = sma(c, 50), sma(c, 200)
    diff = macd_hist(c, 24, 52, 9)
    d1 = diff.shift(1)
    trail_b3 = pd.Series(atr_trailing_stop(h, l, c, 9, 2.4), index=g.index)
    atrbull, atrbear = c > trail_b3, c < trail_b3
    s50_up, s50_dn = s50 > s50.shift(1), s50 < s50.shift(1)
    e21_up, e21_dn = e21 > e21.shift(1), e21 < e21.shift(1)
    s200_up, s200_dn = s200 > s200.shift(1), s200 < s200.shift(1)
    stack4_up = (e5 > e8) & (e8 > e21) & (e21 > e34)
    stack4_dn = (e5 < e8) & (e8 < e21) & (e21 < e34)
    sp_simple = stack4_up & (e21 > s50)
    sn = stack4_dn & (e21 < s50)
    sp_ext = sp_simple & (e8 > s200) & (c > s200) & s50_up
    mom_bull = (diff > 0) & (diff > d1)
    mom_bear = (diff < 0) & (diff < d1)
    struct_bull_tests = [c > e21, c > s50, c > s200, e8 > e21, e8 > s50, e8 > s200, e21 > s50, e21 > s200, s50 > s200, atrbull]
    struct_bear_tests = [c < e21, c < s50, c < s200, e8 < e21, e8 < s50, e8 < s200, e21 < s50, e21 < s200, s50 < s200, atrbear]
    trend_bull = s50_up.astype(int) + e21_up.astype(int) + s200_up.astype(int)
    trend_bear = s50_dn.astype(int) + e21_dn.astype(int) + s200_dn.astype(int)
    struct_bull_common = sum(t.astype(int) for t in struct_bull_tests)
    struct_bear_common = sum(t.astype(int) for t in struct_bear_tests)
    bull15 = mom_bull.astype(int) + trend_bull + sp_ext.astype(int) + struct_bull_common
    bear15 = mom_bear.astype(int) + trend_bear + sn.astype(int) + struct_bear_common
    sscore = (sp_simple.astype(int) + struct_bull_common) - (sn.astype(int) + struct_bear_common)
    tscore = trend_bull - trend_bear
    mscore = mom_bull.astype(int) - mom_bear.astype(int)
    defined = s200.shift(1).notna() & trail_b3.notna() & d1.notna()   # AMBIGUITY 3
    nanmask = ~defined.values
    mom_lbl = np.select([mom_bull.values, (diff > 0).values, mom_bear.values, (diff < 0).values], [2.0, 1.0, -2.0, -1.0], 0.0)
    for name, v in (("b3_bull", bull15), ("b3_bear", bear15), ("b3_score", bull15 - bear15),
                    ("b3_trend", tscore), ("b3_structure", sscore), ("b3_momentum", mscore)):
        a = v.values.astype(float); a[nanmask] = np.nan; out[KEY + name] = a
    t_lbl = np.select([tscore.values > 2, tscore.values < -2], [1.0, -1.0], 0.0)
    s_lbl = np.select([sscore.values > 6, sscore.values < -6], [1.0, -1.0], 0.0)
    for name, a in (("b3_trend_lbl", t_lbl), ("b3_structure_lbl", s_lbl), ("b3_momentum_lbl", mom_lbl)):
        a = a.astype(float); a[nanmask] = np.nan; out[KEY + name] = a

    # ================= True Momentum Score (true-momentum-score.md s3, DAY class) =================
    # s3.1 MA
    e10, e20 = ema(c, 10), ema(c, 20)
    cum = c.expanding().mean()
    s50f = s50.where(s50.notna(), cum)
    s200f = s200.where(s200.notna(), cum)
    has200 = s200.notna().values
    bull_cnt = (2 * (e10 > e20).astype(int) + 3 * (e10 > s50f).astype(int) + 3 * (e20 > s50f).astype(int)
                + 2 * ((s50f > s200f) & s200.notna()).astype(int)).values
    bear_cnt = (2 * (e10 < e20).astype(int) + 3 * (e10 < s50f).astype(int) + 3 * (e20 < s50f).astype(int)
                + 2 * ((s50f < s200f) & s200.notna()).astype(int)).values
    ma = _ma_points(bull_cnt, has200) - _ma_points(bear_cnt, has200)
    # s3.2 ATRv
    trail_tm = atr_trailing_stop(h, l, c, 10, 3.1)
    with np.errstate(invalid="ignore"):
        atrv = np.select([c.values > trail_tm, c.values < trail_tm], [5.0, -5.0], 0.0)   # AMBIGUITY 6
    # s3.3 MACDv (daily 55 / 75 / 55)
    hist = macd_hist(c, 55, 75, 55).values
    macdv = np.select([hist > 0, hist < 0], [5.0, -5.0], 0.0)
    # s3.4 TO on completed weekly closes (WEEKLY RULE)
    wflag = weekly_close_flag(g["trade_date"])
    to = np.full(n, np.nan)
    if wflag.any():
        tm_w, sig_w = tm_sig_from_closes(c.values[wflag])
        to_w = to_from_tm_sig(tm_w, sig_w)
        tmp = np.full(n, np.nan); tmp[wflag] = to_w
        to = pd.Series(tmp).ffill().values
    # s3.5 HLP (daily: primary 99/3/3 EMA, secondary 100/100 slowing 3 EMA)
    slowd = full_stoch_d(h, l, c, 99, 3).values
    slowd_x = full_stoch_d(h, l, c, 100, 100).values
    hlp = hlp_from_slowd(slowd, slowd_x)
    # s3.6 totals (penalty = 0 on the daily class)
    total = to + hlp + ma + atrv + macdv
    out[KEY + "tms_ma"] = ma
    out[KEY + "tms_atr"] = atrv
    out[KEY + "tms_macd"] = macdv
    out[KEY + "tms_to"] = to
    out[KEY + "tms_hlp"] = hlp
    out[KEY + "tms_total"] = total
    out[KEY + "tms_trend_pct"] = (ma + atrv) * 100.0 / 40.0
    out[KEY + "tms_momo_pct"] = (to + hlp + macdv) * 100.0 / 60.0
    return out


def compute(panel: pd.DataFrame) -> pd.DataFrame:
    """Return ['ticker','trade_date'] + COLUMNS for every input row, sorted by (ticker, trade_date). Features only."""
    df = panel[["ticker", "trade_date", "high", "low", "close"]].copy()
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    df = df.sort_values(["ticker", "trade_date"], kind="mergesort").reset_index(drop=True)
    parts = [_per_ticker(g) for _, g in df.groupby("ticker", sort=False)]
    out = pd.concat(parts, ignore_index=True)
    out[COLUMNS] = out[COLUMNS].astype("float32")
    return out[["ticker", "trade_date"] + COLUMNS]


# ----------------------------------------------------------------------------- tests
def _bars(closes: np.ndarray, ticker: str = "SYN", start: str = "2020-01-06", rng_frac: float = 0.005) -> pd.DataFrame:
    n = len(closes)
    return pd.DataFrame({"ticker": ticker, "trade_date": pd.bdate_range(start, periods=n), "open": closes,
                         "high": closes * (1 + rng_frac), "low": closes * (1 - rng_frac), "close": closes, "volume": 1e6})


def _eq(a: pd.DataFrame, b: pd.DataFrame) -> bool:
    for col in COLUMNS:
        x, y = a[col].values.astype(float), b[col].values.astype(float)
        if not (np.array_equal(np.isnan(x), np.isnan(y)) and np.allclose(x[~np.isnan(x)], y[~np.isnan(y)], atol=1e-5)):
            return False
    return True


def test_spec() -> list[dict]:
    T: list[dict] = []

    def add(name, passed, negative=False):
        T.append({"name": name, "passed": bool(passed), "negative": bool(negative)})

    t = np.arange(320)
    up = compute(_bars(100 * np.exp(0.003 * t)))
    dn = compute(_bars(300.0 - 0.001 * t ** 2))            # accelerating decline: histogram < 0 and falling (a decaying
                                                             # exponential decline has a POSITIVE histogram, so it is not the mirror)
    lu, ld = up.iloc[-1], dn.iloc[-1]

    # ---- Big 3 score and pillars (big3-squeeze.md s3, labels s3/s4)
    add("b3_uptrend_all_15_bull_conditions", lu["c3_b3_bull"] == 15 and lu["c3_b3_score"] == 15)
    add("b3_uptrend_no_bear_condition_scores (neg)", lu["c3_b3_bear"] == 0, negative=True)
    add("b3_downtrend_all_15_bear_conditions", ld["c3_b3_bear"] == 15 and ld["c3_b3_score"] == -15)
    add("b3_downtrend_no_bull_condition_scores (neg)", ld["c3_b3_bull"] == 0, negative=True)
    add("b3_pillars_uptrend_3_11_1", (lu["c3_b3_trend"], lu["c3_b3_structure"], lu["c3_b3_momentum"]) == (3, 11, 1))
    add("b3_pillars_downtrend_-3_-11_-1", (ld["c3_b3_trend"], ld["c3_b3_structure"], ld["c3_b3_momentum"]) == (-3, -11, -1))
    add("b3_labels_uptrend_green_green_green", (lu["c3_b3_trend_lbl"], lu["c3_b3_structure_lbl"], lu["c3_b3_momentum_lbl"]) == (1, 1, 2))
    add("b3_labels_downtrend_red_red_red", (ld["c3_b3_trend_lbl"], ld["c3_b3_structure_lbl"], ld["c3_b3_momentum_lbl"]) == (-1, -1, -2))
    # linear ramp: MACD histogram converges to 0 from above -> Diff > 0 and NOT rising -> dark green, momentum pillar 0
    ramp = compute(_bars(100.0 + 0.5 * np.arange(300))).iloc[-1]
    add("b3_momentum_lbl_dark_green_when_positive_not_rising (neg)", ramp["c3_b3_momentum_lbl"] == 1 and ramp["c3_b3_momentum"] == 0
        and ramp["c3_b3_bull"] == 14, negative=True)
    add("b3_warmup_nan_until_bar_201", up["c3_b3_score"].iloc[:200].isna().all() and up["c3_b3_score"].iloc[200:].notna().all())
    # random walk: bull/bear pairs exclusive (sum <= 15), score vs pillar sum differs only by the SP variant (0 or -1)
    rng = np.random.default_rng(3)
    rw = compute(_bars(100 * np.exp(np.cumsum(rng.normal(0, 0.02, 700)))))
    ok = rw.dropna(subset=["c3_b3_score"])
    dsum = ok["c3_b3_score"] - (ok["c3_b3_trend"] + ok["c3_b3_structure"] + ok["c3_b3_momentum"])
    add("b3_random_walk_pairs_exclusive_and_pillar_sum_within_one", ((ok["c3_b3_bull"] + ok["c3_b3_bear"]) <= 15).all()
        and dsum.isin([0, -1]).all() and ok["c3_b3_trend"].between(-3, 3).all() and ok["c3_b3_structure"].between(-11, 11).all())
    add("b3_labels_follow_thresholds_on_random_walk", ((ok["c3_b3_trend_lbl"] == np.select([ok["c3_b3_trend"] > 2, ok["c3_b3_trend"] < -2], [1, -1], 0)).all()
        and (ok["c3_b3_structure_lbl"] == np.select([ok["c3_b3_structure"] > 6, ok["c3_b3_structure"] < -6], [1, -1], 0)).all()))

    # ---- ATR trailing stop (hg-atr-trailing-stops.md s A3) as used by both scores
    cc = 100.0 + np.arange(60.0)                        # +1/bar, H-L = 2 -> TR_mod = 2, loss = 2.4*2 = 4.8 exactly
    hh, ll = cc + 1, cc - 1
    cc2 = cc.copy(); cc2[40:] = cc[40] - 10              # crash of 10 > loss at bar 40, then flat: stays short
    hh2, ll2 = cc2 + 1, cc2 - 1
    tr_a = atr_trailing_stop(pd.Series(hh), pd.Series(ll), pd.Series(cc), 9, 2.4)
    tr_b = atr_trailing_stop(pd.Series(hh2), pd.Series(ll2), pd.Series(cc2), 9, 2.4)
    add("atrstop_long_trail_is_close_minus_loss_and_ratchets_up", np.allclose(tr_a[20:], cc[20:] - 4.8) and (np.diff(tr_a[9:]) >= 0).all())
    add("atrstop_flips_short_when_close_breaks_trail", tr_b[40] > cc2[40] and tr_b[39] < cc2[39] and (tr_b[40:] > cc2[40:]).all())
    cc3 = cc.copy(); cc3[40] -= 3                        # dip of 3 < 4.8: no flip, trail holds (neg)
    tr_c = atr_trailing_stop(pd.Series(cc3 + 1), pd.Series(cc3 - 1), pd.Series(cc3), 9, 2.4)
    add("atrstop_small_dip_does_not_flip (neg)", tr_c[40] == tr_c[39] and cc3[40] > tr_c[40] and tr_c[41] > tr_c[40], negative=True)
    hh4, ll4 = hh.copy(), ll.copy(); hh4[30] = cc[30] + 10; ll4[30] = cc[30] - 10
    mtr = modified_tr(pd.Series(hh4), pd.Series(ll4), pd.Series(cc), 9)
    # bar 30: H - L = 20 but HiLo = min(20, 1.5 * (8*2 + 20)/9) = 6; HRef = H - C[1] = 11; LRef = C[1] - L = 9 -> TR_mod = 11 (not 20)
    add("atrstop_modified_tr_clips_wide_bar_to_gap_terms", np.isclose(mtr.iloc[30], 11.0) and np.isclose(mtr.iloc[29], 2.0) and mtr.iloc[:8].isna().all())

    # ---- TMS MA (s3.1)
    add("tms_ma_uptrend_+35_with_has200", lu["c3_tms_ma"] == 35)
    add("tms_ma_downtrend_-35_bull_part_zero (neg)", ld["c3_tms_ma"] == -35, negative=True)
    add("tms_ma_without_has200_max_count_8_maps_to_35", up["c3_tms_ma"].iloc[150] == 35 and up["c3_tms_ma"].iloc[0] == 0)
    # ---- TMS ATRv (s3.2)
    add("tms_atr_+5_uptrend_-5_downtrend_0_undefined", lu["c3_tms_atr"] == 5 and ld["c3_tms_atr"] == -5 and up["c3_tms_atr"].iloc[0] == 0)
    add("tms_atr_never_+5_in_downtrend_tail (neg)", (dn["c3_tms_atr"].iloc[-100:] == -5).all(), negative=True)
    # ---- TMS MACDv (s3.3)
    add("tms_macd_+5_uptrend_-5_downtrend", lu["c3_tms_macd"] == 5 and ld["c3_tms_macd"] == -5)
    add("tms_macd_not_+5_in_downtrend_tail (neg)", (dn["c3_tms_macd"].iloc[-100:] == -5).all(), negative=True)

    # ---- TMS TO (s3.4) truth table on hand-set (TM, Sig)
    cases = [((70, 68), 35), ((30, 32), -35), ((56, 50), 45), ((44, 50), -45), ((66.5, 66.3), 15), ((75, 60), 35),
             ((65, 50), 45), ((63, 49), 35), ((50, 50), 0), ((60, 59.4), 0), ((66, 65.9), 0), ((np.nan, 50), np.nan)]
    got = to_from_tm_sig(np.array([c_[0][0] for c_ in cases]), np.array([c_[0][1] for c_ in cases]))
    exp = np.array([c_[1] for c_ in cases], float)
    add("tms_to_truth_table_priority_and_override", np.array_equal(np.isnan(got), np.isnan(exp)) and np.allclose(got[~np.isnan(exp)], exp[~np.isnan(exp)]))
    add("tms_to_zero_below_every_gap_threshold (neg)", got[9] == 0 and got[10] == 0, negative=True)
    # ---- TM/Sig oscillator (true-momentum.md s3.1) on weekly closes
    tm_up, _ = tm_sig_from_closes(np.arange(1, 30, dtype=float))
    tm_dn, _ = tm_sig_from_closes(np.arange(30, 1, -1, dtype=float))
    add("tm_100_on_rising_weekly_closes_0_on_falling", np.isnan(tm_up[0]) and np.allclose(tm_up[1:], 100) and np.allclose(tm_dn[1:], 0))

    # ---- HTF honesty (WEEKLY RULE): 12 full weeks Mon-Fri on a random walk (weekly TO must actually move; a smooth
    # exponential gives TM = Sig = 100 and TO == 0 everywhere, which made these tests vacuous — fixed 2026-09-06),
    # then a partial Mon-Wed whose closes crash so that closing the partial week WOULD change TO if the rule were broken.
    wrng = np.random.default_rng(11)
    cl60 = 100 * np.exp(np.cumsum(wrng.normal(0, 0.03, 60)))
    wk = compute(_bars(cl60, start="2020-01-06"))                                    # 2020-01-06 is a Monday
    dow = wk["trade_date"].dt.dayofweek.values
    to_ = wk["c3_tms_to"].values
    fri = np.where(dow == 4)[0]
    add("tms_to_nan_before_second_completed_week_defined_from_it", np.isnan(to_[:fri[1]]).all() and not np.isnan(to_[fri[1]]))
    # Friday rows must carry exactly the TO of the weekly-close series (true-momentum.md s3.1 on Friday closes)
    tm_f, sig_f = tm_sig_from_closes(cl60[fri])
    to_f = to_from_tm_sig(tm_f, sig_f)
    add("tms_to_friday_rows_equal_direct_weekly_close_series", np.isnan(to_f[0]) and np.allclose(to_[fri][1:], to_f[1:])
        and len(np.unique(to_f[1:])) >= 2)                                            # non-degenerate: TO takes >= 2 values
    honest = all(np.array_equal(to_[f + 1:f + 5], np.repeat(to_[f], 4), equal_nan=True) for f in fri[1:-1])
    changes = np.where(~np.isclose(to_[1:], to_[:-1], equal_nan=True))[0] + 1
    add("tms_to_constant_mon_thu_equals_prior_friday_changes_only_on_friday", honest and len(changes) >= 2 and set(dow[changes]) <= {4})
    # negative: any change of TO on a Mon..Thu row would be a broken weekly rule; assert there are Mon..Thu rows AFTER a
    # Friday whose weekly TO differs from the previous Friday's, and that none of them changed (a mutant that closed the
    # week on every row would print the day's provisional TO on some of them)
    mon_thu = np.where((dow != 4) & (np.arange(len(dow)) > fri[1]))[0]
    add("tms_to_never_changes_on_a_mon_thu_row (neg)", len(mon_thu) >= 40 and not np.isin(mon_thu, changes).any(), negative=True)
    tail = cl60[-1] * np.array([0.6, 0.55, 0.5])                                     # + Mon..Wed of week 13 (a crash)
    cl63 = np.concatenate([cl60, tail])
    part = compute(_bars(cl63, start="2020-01-06"))
    # precondition (self-certifying): if the partial week were closed on each of its rows, TO would differ from Friday's
    would_change = all(to_from_tm_sig(*tm_sig_from_closes(np.append(cl60[fri], cl63[k])))[-1] != to_[59] for k in (60, 61, 62))
    add("tms_to_partial_week_uses_prior_friday (neg)", would_change and np.allclose(part["c3_tms_to"].values[60:], to_[59])
        and _eq(part.iloc[:60], wk), negative=True)
    # the weekly close flag itself: one close per full week, on the Friday; a Mon..Wed tail is NOT a closed week
    dates63 = pd.Series(pd.bdate_range("2020-01-06", periods=63))
    flag63 = weekly_close_flag(dates63)
    flag60 = weekly_close_flag(dates63.iloc[:60].reset_index(drop=True))
    add("weekly_close_flag_fridays_only_and_partial_tail_open (neg)", flag63.sum() == 12 and set(dates63.dt.dayofweek.values[flag63]) == {4}
        and not flag63[60:].any() and flag60.sum() == 12 and flag60[-1], negative=True)

    # ---- HLP (s3.5) on hand-set SlowD paths
    s = np.array([50, 50, 56, 57, 58, 49, 49.5])           # 56 crosses U11 = 55.1 (buy); 49 has r = -9 (sell in oversold, r <= -6)
    h1 = hlp_from_slowd(s, np.full(7, 40.0))                # BullCycle true, BearCycle false
    add("hlp_thrust_latch_buy_then_sell_with_bull_cycle", np.array_equal(h1, [0, 0, 20, 20, 20, -5, -5]))
    h2 = hlp_from_slowd(s, np.full(7, 60.0))                # BullCycle false, BearCycle true
    add("hlp_cycle_term_needs_slowd_vs_slowd_x", np.array_equal(h2, [0, 0, 5, 5, 5, -20, -20]))
    add("hlp_no_event_bar_carries_thrust_and_initial_zero (neg)", h1[1] == 0 and h1[4] == h1[3] and h1[6] == h1[5], negative=True)
    h3 = hlp_from_slowd(np.array([8.0, 13.0, 13.5]), np.full(3, 5.0))   # ratio buy: 13 >= 1.42*8 and >= 10, no level/ROC event
    add("hlp_ratio_double_event_is_a_buy", np.array_equal(h3, [0, 20, 20]))
    h4 = hlp_from_slowd(np.array([8.0, 10.5, 10.6]), np.full(3, 5.0))   # 10.5 < 1.42*8 = 11.36: not a ratio buy (neg)
    add("hlp_below_ratio_threshold_is_not_an_event (neg)", np.array_equal(h4, [0, 0, 0]), negative=True)
    # ladder end-to-end needs SlowD to travel through the levels: a V (decline, then rise) ends at +20, an inverted V at -20
    v = np.concatenate([100 * np.exp(-0.003 * np.arange(160)), 100 * np.exp(-0.48) * np.exp(0.003 * np.arange(1, 161))])
    hv = compute(_bars(v)).iloc[-1]; hiv = compute(_bars(200.0 - v)).iloc[-1]
    add("hlp_+20_after_V_recovery_-20_after_inverted_V", hv["c3_tms_hlp"] == 20 and hiv["c3_tms_hlp"] == -20)
    # ---- totals (s3.6)
    for fr in (up, dn, rw):
        v = fr.dropna(subset=["c3_tms_total"])
        ident = np.allclose(v["c3_tms_total"], v["c3_tms_to"] + v["c3_tms_hlp"] + v["c3_tms_ma"] + v["c3_tms_atr"] + v["c3_tms_macd"], atol=1e-4) \
            and np.allclose(v["c3_tms_trend_pct"], (v["c3_tms_ma"] + v["c3_tms_atr"]) * 2.5, atol=1e-3) \
            and np.allclose(v["c3_tms_momo_pct"], (v["c3_tms_to"] + v["c3_tms_hlp"] + v["c3_tms_macd"]) / 0.6, atol=1e-3)
        if not ident:
            break
    add("tms_totals_identities_hold", ident)
    add("tms_total_ranges_within_spec_bounds", rw["c3_tms_total"].abs().max() <= 110 and rw["c3_tms_to"].abs().max() <= 45
        and rw["c3_tms_hlp"].isin([-20, -5, 0, 5, 20]).all() and rw["c3_tms_ma"].abs().max() <= 35)

    # ---- multi-ticker isolation and no-look-ahead (truncation mid-week)
    a = _bars(100 * np.exp(np.cumsum(rng.normal(0, 0.02, 500))), ticker="AAA")
    b = _bars(100 * np.exp(np.cumsum(rng.normal(0, 0.02, 450))), ticker="BBB")
    both = compute(pd.concat([b, a], ignore_index=True))
    add("multi_ticker_equals_single_ticker", _eq(both[both["ticker"] == "AAA"].reset_index(drop=True), compute(a))
        and _eq(both[both["ticker"] == "BBB"].reset_index(drop=True), compute(b)))
    cut_dates = np.sort(pd.concat([a, b])["trade_date"].unique())
    cut = cut_dates[-63]                                       # 63 bdays back from a Friday-ending range lands on a Wednesday
    trunc = compute(pd.concat([b[b["trade_date"] <= cut], a[a["trade_date"] <= cut]], ignore_index=True))
    full_cut = both[both["trade_date"] <= cut].reset_index(drop=True)
    add("no_look_ahead_truncated_rows_identical", pd.Timestamp(cut).dayofweek == 2 and len(trunc) == len(full_cut) and _eq(trunc, full_cut))
    return T


def _sample(n: int, seed: int = 7) -> None:
    panel = pd.read_parquet(PANEL, columns=OHLCV)          # OHLCV only: no outcome column is ever loaded
    rng = np.random.default_rng(seed)
    keep = rng.choice(np.sort(panel["ticker"].unique()), size=n, replace=False)
    panel = panel[panel["ticker"].isin(keep)].reset_index(drop=True)
    t0 = time.time()
    out = compute(panel)
    dt = time.time() - t0
    print(f"sample: {n} tickers, rows={len(out):,}, runtime={dt:.1f}s ({dt / len(out) * 4_528_291 / 60:.1f} min projected for the full panel)")
    print(f"{'column':24s} {'nonmiss':>8s} {'min':>10s} {'median':>10s} {'max':>10s}")
    for col in COLUMNS:
        v = out[col].astype(float)
        print(f"{col:24s} {v.notna().mean():8.3f} {v.min():10.3f} {v.median():10.3f} {v.max():10.3f}")


if __name__ == "__main__":
    if "--sample" in sys.argv:
        _sample(int(sys.argv[sys.argv.index("--sample") + 1]))
    else:
        res = test_spec()
        for r in res:
            print(f"[{'PASS' if r['passed'] else 'FAIL'}] {r['name']}{'  (negative)' if r['negative'] else ''}")
        npass = sum(r["passed"] for r in res)
        print(f"{npass}/{len(res)} passed, {len(res) - npass} failed, {sum(r['negative'] for r in res)} negative cases -> "
              f"{'PASS' if npass == len(res) else 'FAIL'}")
        sys.exit(0 if npass == len(res) else 1)
