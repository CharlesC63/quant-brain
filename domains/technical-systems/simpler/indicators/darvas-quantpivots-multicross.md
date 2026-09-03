# Darvas Signals · QuantPivots · MultiCross V3 — clean-room specs
Sources: `ST_Darvas_SignalsSTUDY.ts` (By Eric Purdy, Revision 09/20/17, latest 5/26/21 "LSG", © 2017/2021 Simpler Trading), `ST_QuantPivotsSTUDY.ts` (By Eric Purdy, Last Update 03/28/22, © 2022), `ST_MultiCross060518V3STUDY.ts` (By Eric Purdy, Last Revision 06/05/18, © 2018) — source NOT reproduced; these are functional specifications · Spec date 2026-08-26

---
# A. ST_Darvas_Signals

## A1. Purpose
Builds Darvas-style consolidation boxes with a 6-state machine (box top must survive two bars, then a candidate bottom must survive two bars), draws the confirmed box until it breaks, optionally back-extends each *completed* box across its whole formation period, and prints 8-bar fractal pivot arrows ("minor high / minor low").

## A2. Inputs
| name | default | meaning |
|---|---|---|
| `plotBackwardsExtensions` | yes | draw the final box levels backward over the box's formation bars (uses future data, see A5) |
| `plotDarvasBox` | yes | draw the confirmed box (state five) |
| `plotDarvasArrows` | yes | fractal pivot arrows |
| `arrowLookbacklength` | 8 | fractal width: the bar's high must exceed the previous 7 bars and not be exceeded by the next 7 |

## A3. Computation — box state machine
State is read from the **previous bar**; `boxHigh`/`boxLow` are the running box bounds; `highFirst` (top found first) / `lowFirst` mirror each other. Description for highFirst (lowFirst swaps high↔low, >↔<):
* `init` (first bar): box = this bar's H/L; highFirst = yes; → `one`.
* `one` (top extension): if high > boxHigh → boxHigh = high, stay `one`; else → `two` (box unchanged).
* `two`: new high → `one`; else → `three` **and boxLow is set to this bar's low** (the low of the first non-extension bar is *not* considered).
* `three` (bottom search): new high → `one`; else if low < boxLow → boxLow = low, stay `three`; else → `four`.
* `four`: new high → `one`; low < boxLow → `three` with boxLow = low; else → `five`.
* `five` (confirmed box): if high > boxHigh or low < boxLow → breakout: `breakoutLong` = high > boxHigh, `breakoutShort` = low < boxLow, box restarts at this bar's H/L, highFirst = breakoutLong, lowFirst = breakoutShort (an outside bar sets both; the highFirst branch then takes precedence), → `one`. Else stay `five`.
* Minimum formation: top bar T, two bars not exceeding T (T+1, T+2; box low seeded at T+2's low), two bars not undercutting (T+3, T+4) → box plots from T+4.
* `boxNum` = cumulative count of breakout bars (used to identify box membership).

## A4. Signals / plots
* `boxHighPlot` / `boxLowPlot` (horizontal, weight 3): the box bounds while in `five`; on a breakout bar the *previous* box's bounds are plotted once more. Color yellow for high-first boxes, plum for low-first.
* `boxHighExtension` / `boxLowExtension` (weight 2): for every non-breakout bar, the box bounds as they stand on the bar immediately before the **next** breakout, i.e., the eventual box drawn back across all bars from the box's first bar. NaN for the still-open box (no future breakout exists yet).
* `minorHigh` (down-arrow, magenta): high > max(high of previous 7 bars) **and** high equals the maximum high of the 8-bar window ending `arrowOffset` bars ahead, where arrowOffset = min(7, bars remaining to the last bar). `minorLow` mirrored (green up-arrow).
* No alerts; `breakoutLong`/`breakoutShort` are internal (not plotted, not scannable as written).

## A5. Repaint & look-ahead audit
* **Backward extensions are explicitly look-ahead**: they use a forward `fold` to find the next breakout bar and read the box levels there. They only ever appear for boxes that have already broken out, so they are decoration, but any backtest that reads the extension plots would see the box before it existed.
* **Fractal arrows repaint at the right edge**: the forward window shrinks to `lastBar − bar` near the end of data, so an arrow can print with 0–6 bars of forward confirmation and vanish later when a higher high arrives. Fully confirmed only 7 bars after the pivot.
* The box machine itself (states, `boxHighPlot`) uses only past state and the current bar's H/L → no look-ahead; the box appears 4 bars after the top with no later revision except by breakout.
* Path dependence: the machine starts from the first loaded bar; box identities differ with the amount of history loaded until the first breakout re-syncs it.

## A6. Portability notes
* Python: implement the six-state machine literally (per-bar loop). Fractal arrows = `high[t] > max(high[t−7:t]) and high[t] >= max(high[t+1:t+8])`. Extensions: after the fact, for each box, fill its levels from its first bar to the bar before its breakout.
* TrendSpider: native "Williams fractal"-type pivots approximate the arrows (width 7/7); the box machine needs scripting.

## A7. Relationship
* The fractal-arrow block (lookback 8, `arrowOffset` = min(len−1, lastBar−bar)) is reused verbatim in `ST_VWAPMax` for arrow *placement* (`vscore-volume-suite.md`).
* Different from the classic Darvas rule (box bottom = lowest low after the top, each confirmed by 3 bars); here confirmation counts are 2 and 2, and the first post-top bar's low is ignored.

**Alias (2026-09-03):** `ST_DarvasBoxSTUDY.ts` (By Eric Purdy, Revision 09/20/17, © 2017; from `SimplerX/Day Trading Futures Strategy plus Live Trading/Darvas Box Indicator/`, Rokop's futures class) is the same six-state box machine, breakout arrows and backward extensions without the fractal pivot arrows and without the `plotDarvasBox`/`plotDarvasArrows` toggles — the 2017 base that the 2021 "LSG" Signals version extends. Same look-ahead in the backward extension (A5). No separate spec.

## A8. Testable hypotheses
1. Event: `breakoutLong` bar (close above a confirmed box top). Hypothesis: 10-bar forward return > unconditional; falsified if not significant.
2. Boxes whose height < 1·ATR(14) at confirmation break out with larger 10-bar follow-through than boxes > 2·ATR; falsified if no monotone relation.
3. The ignored-low quirk matters: compare box bottoms with the "true" lowest low since the top; if > 25% of boxes have a bottom above the true low by > 0.25·ATR, downside breakouts are systematically early.

## A9. Open questions
* Intended timeframe (daily per the Darvas tradition; nothing timeframe-specific in code).
* Whether 2+2 confirmation (vs Darvas's 3+3) is deliberate.

---
# B. ST_QuantPivots

## B1. Purpose
Statistical "expected range" levels for a higher-timeframe period (default weekly): from the period's **open**, project the average prior-period excursion above the open (H1) and below the open (L1), and one standard deviation further (H2/L2), all in percent terms. Tracks how often past periods touched/closed beyond each level and labels the frequencies; optionally projects the next period's levels into the expansion area.

## B2. Inputs
| name | default | meaning |
|---|---|---|
| `analysisPeriod` | WEEK | period whose open anchors the levels |
| `averagingPeriod` | 30 | number of prior periods averaged (for periods < QUARTER) |
| `year_quarter_averagingPeriod` | 10 | used instead when analysisPeriod ≥ QUARTER |
| `H2L2_StandardDeviations` | 1.0 | SD multiplier for H2/L2 |
| `showNextPeriodProjections` | no | dashed projected levels in the expansion area |
| `showStatistics` | yes | frequency labels |
| `showAllPeriods` | yes | draw levels on all periods (else only the current one) |
| `showErrors` | yes | insufficient-data / error labels |

## B3. Computation
Let O_p, H_p, L_p, C_p be the analysis-period OHLC, N = 30 (or 10). All quantities are computed on the analysis-period bar sequence and mapped to chart bars.
* up_p = 100·(H_{p−1} − O_{p−1}) / C_{p−1}  (previous period's rally above its open, as % of its close)
* down_p = 100·|O_{p−1} − L_{p−1}| / C_{p−1}
* aveUp = SMA_N(up); upSD = StDev_N(up)·k; aveDown, downSD likewise (k = 1.0).
* H1 = O_p·(1 + aveUp/100); H2 = O_p·(1 + (aveUp + upSD)/100); L1 = O_p·(1 − aveDown/100); L2 = O_p·(1 − (aveDown + downSD)/100). `periodOpen` = O_p.
* `periodCount` increments on each chart bar where the period close differs from the previous chart bar's (proxy for "new period"); `currentPeriod` = last count.
* Statistics (incremented once per period change, using the previous period's flags): counts of periods with C_p > H1, C_p > H2, C_p < L1, C_p < L2, H_p > H1, H_p > H2, L_p < L1, L_p < L2; "inside" counts = periodCount − above − below. Labels show count and count/periodCount %.
* Projections (expansion bars only, if enabled): open estimate = last known period close; levels use the *current* period's own up/down (no lag) averaged over N, held constant into the expansion.
* Error/insufficient-data labels: `chartError` if periodCount or a stat is NaN; `insufficientData` if periodCount < N.

## B4. Signals / plots / alerts / scan
* Plots: periodOpen (white), H1/H2 (red; H2 weight 2), L1/L2 (green; L2 weight 2), horizontal. Hidden scan plots `ScanH1` = close > H1, `ScanH2`, `ScanL1`, `ScanL2` (booleans), and a hidden orange marker at high/low when close is beyond H2/L2. Alerts (silent) each bar close > H1/H2 or < L1/L2. Projection plots (dashes) in the expansion area.

## B5. Repaint & look-ahead audit
* **Levels are knowable at the period open**: H1..L2 depend only on O_p (known on the period's first bar) and on *prior* periods' H/L/O/C (lagged by one period on the analysis timeframe). No look-ahead in the levels when the chart timeframe ≤ analysis period. The level for the current period does not move during the period.
* **Statistics use completed periods only** (flags lagged one period at the period change) → clean.
* **Projections** use the in-progress period's H/L (they move intrabar/intraperiod) and are only drawn in the expansion → informational.
* **Period counting** relies on consecutive period closes differing; two identical consecutive period closes would merge periods (rare, cosmetic).
* Historical display caveat: `periodClose` shown on all chart bars of a past period is the completed close, but nothing that drives the levels reads it without a one-period lag.
* `once_per_bar`; no `[−1]` offsets except `close[−1]` used purely to detect expansion bars.

## B6. Portability notes
* Python: resample to the analysis period, shift H/L/O/C by one period, compute the % excursions, rolling mean/SD over N periods (thinkorswim `StDev` — treat as population SD and verify against a chart), then broadcast to chart bars by period. Native in TrendSpider via multi-timeframe OHLC + rolling stats.

## B7. Relationship
* Same author's HTF idiom (`close(period=…)`) as MultiCross, HTF_EMA, Layup. No shared code with the Squeeze/Big-3 studies. Conceptually similar to "expected move" from options IV but uses realized prior-period excursions instead.

## B8. Testable hypotheses
1. Calibration: with k = 1, the fraction of periods whose high touches above H2 should be ≈ 16% if excursions were normal; measure the empirical "Touch > H2" rate on SPY weekly 2010–2025 and falsify normality if outside 10–25%.
2. H1 as a fade level: event = first chart-bar close above H1 within the period; hypothesis: remainder-of-period return from that close is ≤ 0 on average.
3. Asymmetry: aveDown > aveUp for equity indices (down excursions larger); falsified if the 30-period means do not differ in sign as expected in > 60% of rolling windows.

## B9. Open questions
* Intended chart/analysis pairing (daily chart + weekly levels is implied by "Intraday" warnings and `once_per_bar`).
* Whether StDev is sample or population in thinkorswim (affects H2/L2 by ~1.7% of the SD term at N = 30).
* The clean-audit verdict in B5 assumes thinkscript's documented behavior that an expression built only from `period=`-aggregated series (`up`, `down`, their rolling mean/SD) is evaluated on the analysis-period grid, so `[1]` = previous *period* and the N-bar average spans N *periods* on a lower-timeframe chart. Verify on-platform (compare a daily chart + WEEK setting against a weekly chart) before trusting historical H1/L2 prints; if the engine instead averaged over N chart bars, the levels would embed the in-progress period's values.

---
# C. ST_MultiCross V3

## C1. Purpose
A label-only higher-timeframe EMA-cross monitor: shows "5/21xD"-style text colored by the state of a fast/slow EMA pair on a chosen higher aggregation. Meant to be stacked several times (one per timeframe).

## C2. Inputs
| name | default | meaning |
|---|---|---|
| `period` | DAY | higher aggregation (must be ≥ chart aggregation, else the label is suppressed) |
| `ema1` | 5 | fast EMA length |
| `ema2` | 21 | slow EMA length |
| `showEMAInLabel` | yes | prefix "5/21" in the label |

## C3. Computation
E1 = EMA_5(close_P), E2 = EMA_21(close_P) on the higher aggregation P. State s = +1 if E1 > E2 and E1_prev ≤ E2_prev (bullish cross this period); −1 for the bearish cross; +2 if E1 > E2 (aligned bullish, no cross); −2 if E1 < E2; 0 if equal. If P < chart aggregation, s = NaN and no label.

## C4. Signals / labels
Label text = (optional "5/21") + "x" + timeframe code (M, W, 4D, 3D, 2D, D, 4H, 2H, 60m, 30m, 20m, 15m, 10m, 5m, 4m, 3m, 2m, 1m). Color: dark green (+2), lime (+1), red (−1), dark red (−2), gray (0). No plots, alerts or scan outputs.

## C5. Repaint & look-ahead audit
* Uses HTF close: the current period's EMAs update intrabar; on historical bars every chart bar in a period shows the completed-period state (the completed-bar leakage described in `top-hat.md`). As a label it has no history anyway; the only practical effect is that the "cross" color can appear and disappear within the live period.

## C6. Portability
Trivial: two EMAs on resampled closes; state enumeration as above.

## C7. Relationship
Same EMA-pair semantics as the Big-3/Multi-MA studies' "5/21" language; no shared code. Companion to `ST_HTF_EMA` (single HTF EMA line) in `htf-helpers-layup.md`.

## C8. Testable hypotheses
1. Event: daily 5/21 bullish cross (s = +1 on the first chart bar of the period). Hypothesis: 21-day forward return > 0 with win rate > 55% on large-cap ETFs; falsified otherwise.
2. Alignment persistence: median duration of s = +2 regimes exceeds that of s = −2 regimes on equity indices (bull persistence); falsified if not.
3. Whipsaw: fraction of crosses reversed within 5 periods > 30% → the label alone is not an entry trigger.

## C9. Open questions
None material; the study is fully specified by its inputs.
