# Big 3 Squeeze (lower study) — clean-room spec
Source: `ST_Big3_SqueezeSTUDY.ts` (Simpler Trading, © 2024-26 — source NOT reproduced; this is a functional specification) · Header: "Revision: 3/12/26 - Taylor Horton" · Spec date 2026-08-26

## 1. Purpose
Lower-pane study for Taylor Horton's "Big 3" method. The Big 3 are **Trend** (slopes of the 21 EMA, 50 SMA, 200 SMA), **Structure** (moving-average stacking and price location relative to the 5/8/21/34 EMAs and 50/200 SMAs, plus an ATR trailing stop) and **Momentum** (a 24/52/9 EMA-MACD histogram). This file draws the MACD histogram line, a single-tier "Big 3 Squeeze" dot (Bollinger 20/2σ inside Keltner 20/1.75), computes a 15-point bull score minus 15-point bear score, and prints A+ arrows (perfect score inside a squeeze), Slingshot arrows (perfect trend/structure inside a squeeze with momentum still negative but turning), and an "ENTRY" label that additionally requires price to be within 1.25 or 1.5 ATRs of the 21 EMA.

## 2. Inputs
| name | default | meaning |
|---|---|---|
| `size` | SMALL | label font |
| `location` | BOTTOM_LEFT | label position |

Hard-wired: Bollinger length 20, 2.0σ (platform default SMA basis); Keltner length 20, factor 1.75 (platform defaults: SMA basis, SMA-smoothed true range); MACD 24/52/9 EMA; ATR trailing stop period 9, factor 2.4, EMA, modified trail; EMA 5/8/21/34 (EMA55 defined, unused), SMA 50/200; proximity ATR = SMA_14(TrueRange); zone limits 1.25 and 1.5 ATR; score threshold 14.

## 3. Computation
All series on the chart aggregation.

**Squeeze:** `sqz` = (BB_up − KC_up) < 0 where `BB_up = SMA_20(close) + 2·StDev_20(close)` and `KC_up = SMA_20(close) + 1.75·SMA_20(TrueRange)`. Strict "<"; one tier only.

**Momentum:** `Diff` = EMA_24(close) − EMA_52(close) − EMA_9(that difference) — the MACD histogram. Colors: blue-cyan (0,102,255) when Diff ≥ 0, blue (0,0,255) when < 0 (the rising/falling sub-colors are defined but set to the same values, so only sign is visible).

**ATR stop:** `ATRBULL` = close > ATRTrailingStop(9, 2.4, EMA, modified); `ATRBEAR` = close < it.

**Slopes:** SMA50 rising/falling vs previous bar; EMA21 rising/falling; SMA200 rising/falling (EMA8 rising defined, unused).

**Stacks (this file's definitions — note they differ from the upper-pane signal files):**
- `SP` (bull stack) = EMA5 > EMA8 > EMA21 > EMA34 and EMA21 > SMA50 **and EMA8 > SMA200 and close > SMA200 and SMA50 rising**
- `SN` (bear stack) = EMA5 < EMA8 < EMA21 < EMA34 and EMA21 < SMA50 (no SMA200/slope extras — asymmetric)

**15 bull conditions (1 point each):**
1. Diff > 0 and Diff > Diff[1]
2. SMA50 rising
3. EMA21 rising
4. SMA200 rising
5. SP
6. close > EMA21
7. close > SMA50
8. close > SMA200
9. EMA8 > EMA21
10. EMA8 > SMA50
11. EMA8 > SMA200
12. EMA21 > SMA50
13. EMA21 > SMA200
14. SMA50 > SMA200
15. ATRBULL

**15 bear conditions:** exact mirrors with "<", falling slopes, SN, and ATRBEAR. `BullScore`, `BearScore` ∈ [0, 15]; **`B3Score = BullScore − BearScore`** ∈ [−15, 15]. Each bull/bear pair is mutually exclusive (strict inequalities; a flat MA or Diff == 0 scores neither), so B3Score = 15 iff all 15 bull conditions hold.

**A+:** `APlusBull` = sqz and B3Score > 14 (i.e., == 15: all fifteen bull conditions true, in a squeeze). `APlusBear` = sqz and B3Score < −14.

**Slingshot:**
- `S1` = SMA50, EMA21, SMA200 all rising; EMA5 > EMA8 > EMA21 > EMA34; close > EMA21, SMA50, SMA200; EMA8 > EMA21, SMA50, SMA200; EMA21 > SMA50, SMA200; SMA50 > SMA200; ATRBULL. (This is bull conditions 2–15 written out; SP's extra terms are implied.)
- `SLINGBULL` = sqz and S1 and Diff < 0 and Diff > Diff[1] — a full uptrend in a squeeze with the MACD histogram negative but ticking up (B3Score is exactly 14 here: everything but condition 1).
- `S2`/`SLINGBEAR` mirrored (Diff > 0 and falling).

**Entry zones:** `atrsFromEMA = (close − EMA21) / SMA_14(TrueRange)`.
- `BUYZONE` = B3Score > 14 and sqz and atrsFromEMA ≤ 1.25; `BUYZONE2` = same with ≤ 1.5. Note the test is one-sided: any bar at or below the 21 EMA also satisfies it (the condition caps extension above the EMA; it does not require proximity).
- `SELLZONE` = B3Score < −14 and sqz and atrsFromEMA ≥ −1.25; `SELLZONE2` with ≥ −1.5.

## 4. Signals / plots / labels / alerts / scan conditions
- `Diff` line (weight 5).
- `Squeeze` dot at 0: blue (0,102,255) when sqz, green otherwise.
- `APlusBull` green up-arrow at 0; `APlusBear` red down-arrow; `SlingshotBull` cyan up-arrow; `SlingshotBear` dark-orange down-arrow. All are levels (drawn every bar the condition holds, not edge-triggered).
- Label " ENTRY ": green if BUYZONE; dark green if BUYZONE2 (1.25 < extension ≤ 1.5); red if SELLZONE; dark red if SELLZONE2; blue (0,102,255) if merely in squeeze; dark gray otherwise.
- No alerts; the arrow plots are usable as scan conditions (non-NaN test).

## 5. Repaint & look-ahead audit
- Single aggregation; `[1]` offsets only; no `HighestAll`, no negative offsets. No look-ahead.
- Every condition uses the forming bar's close/high/low, so the score, squeeze, arrows and label repaint intrabar; the ATR trailing stop is a recursive series whose current value also moves intrabar. All stable at bar close.
- `A+` is a level, so a multi-bar A+ squeeze shows an arrow on each bar; count events by edge (first bar) for statistics.
- Warm-up: 200 bars for SMA200 slope (201), otherwise 52 for the MACD.

## 6. Portability notes
- Python: all standard (SMA/EMA, rolling std, TR SMA, MACD). ATR trailing stop "modified" needs the platform TR-clipping rule (course notes §D). Score is a sum of 15 booleans each side.
- TrendSpider: everything is native (MA stack conditions, MACD histogram with custom lengths, Bollinger vs Keltner comparison, ATR trailing stop — the "modified" variant may not exist; use standard and accept small divergences); the 15-condition score is a scripted count.
- thinkorswim-only: `ATRTrailingStop` built-in, `reference BollingerBands`/`KeltnerChannels` defaults, `AddLabel`.

## 7. Relationship to other Simpler studies
- `big3-aplus-signals.md` and `big3-squeeze-labels.md` recompute the same score on the upper pane but with a **weaker SP** (4-stack + EMA21 > SMA50 only), so their B3Score can exceed this file's by up to 1 point on bars where EMA8 ≤ SMA200, close ≤ SMA200 or SMA50 is flat/falling — A+ can print in the upper study and not here.
- `big3-slingshot-signals.md` is an exact upper-pane copy of the slingshot logic (arrows at the bar low).
- `big3-squeeze-mtf.md` evaluates a reduced 4-test version (close vs SMA50, 4-stack, MACD sign, squeeze) per timeframe.
- `big3-targets-and-ma-lines.md` supplies the 21 EMA ± 3 ATR target lines and level lines used with these signals.
- Squeeze definition is Squeeze Pro-like (SMA basis, length 20) but with a 1.75 factor — between Pro's Mid (1.5) and Low (2.0) tiers; not the Ultra 13/21 EMA hybrid.

## 8. Testable hypotheses
1. **A+ release direction.** Event: first bar where `sqz` turns false after an `APlusBull` bar within the prior 5 bars. Hypothesis: close 10 bars later exceeds the release close in ≥ 60% of cases and the mean move ≥ 1 ATR(14).
2. **Score 14 vs 15.** Compare forward 10-bar returns for in-squeeze bars with B3Score = 14 vs = 15; if indistinguishable, the "all fifteen" requirement is over-strict (Slingshot already exploits the 14 case).
3. **Zone test adds nothing.** Because the BUYZONE test is one-sided (≤ 1.25 ATR above the 21 EMA), compare A+ bars inside vs outside the zone; hypothesis: outside-zone A+ bars (extended > 1.25 ATR) have higher MAE over the next 5 bars, validating the zone as a chase filter rather than an entry trigger.
4. **Slingshot as pullback entry.** Event: first SLINGBULL bar. Hypothesis: forward 10-bar return positive with median ≥ 0.5 ATR, and the histogram crosses above zero within 5 bars in > 50% of cases.
5. **Lower vs upper SP discrepancy.** Fraction of upper-pane A+ bars that are not lower-pane A+ bars; if > 10%, the two studies are materially inconsistent and the trader should pick one.

## 9. Open questions / undisclosed
- Why SP carries three extra tests here but not in the upper-pane files (revision drift between 3/12/26 edits).
- Whether the ENTRY zone was meant to be two-sided (|extension| ≤ 1.25) — the code allows unlimited depth below the EMA for longs.
- The 1.75 Keltner factor's origin (not a Squeeze Pro tier).
- Exit rules are not coded; targets live in `big3-targets-and-ma-lines.md`, stops presumably the ATR trailing stop (9, 2.4).
