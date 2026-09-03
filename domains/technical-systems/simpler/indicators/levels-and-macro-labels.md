# Level helpers — PreviousDayHLC · ST_SwingLevelsPRO · HikeOrCut (2Y − FFR label) — clean-room specs
Sources: `PreviousDayHLCSTUDY.ts` (no header; operator/community study), `ST_SwingLevelsPROSTUDY-2.ts` (header "ST_SwingLevelsPRO, Last Revision 01/31/24, By Eric Purdy"), `HikeOrCutSTUDY.ts` (header "2-Year Yield Minus Fed Funds Rate"; no author) — source NOT reproduced; these are functional specifications · exported from thinkorswim by the operator 2026-09-03 · Spec date 2026-09-03

---
# A. PreviousDayHLC

## A1. Purpose
Draws yesterday's daily high, low and close as three horizontal white lines over the last few bars of an intraday chart with "PDH/PDL/PDC" bubbles — the reference levels used in the 0DTE playbook's opening-range and gap-fill rules.

## A2. Inputs
`showLabels` (yes), `lineWeight` (5), `plotBarsBack` (3), `labelOffset` (3); line colour = global white.

## A3. Computation
`pdHigh/pdLow/pdClose` = the DAY-aggregation high/low/close **shifted one period** (`[1]`) — i.e. the previous completed session on any intraday chart. Each plot = `HighestAll(value on the last bar)` restricted to bars ≥ `lastBar − plotBarsBack`, so the three lines are the *latest* bar's previous-day values drawn as short horizontal stubs at the right edge.

## A4. Plots
Three horizontal lines (weight 5, approximation enabled), three bubbles at `lastBar − plotBarsBack + labelOffset`.

## A5. Repaint & look-ahead audit
* `HighestAll(... IsNaN(close[-1]) and !IsNaN(close) ...)` picks the value on the **last bar of the chart** and paints it everywhere — by design the study only draws the current day's reference; historical bars do not show *their* previous-day levels. Not usable for backtesting as written (a per-bar version is just `high(DAY)[1]` etc.).
* On a chart that includes extended hours the DAY aggregation is the ToS daily bar (RTH-only setting controls whether the daily H/L include pre/post) — say which when quoting a PDH.

## A6. Portability
`bars` in the 703 lake: previous session's H/L/C per ticker — one shift. Massive minute bars carry extended-hours prints; use the RTH daily bar for the taught levels.

## A7–A9
Relationship: `docs/ZERO_DTE_PLAYBOOK.md` §3 (gap fill by 10:30 CT, opening TICK gap fade) and the Initial Balance material now in SimplerX. Hypothesis H-PD1: P(touch PDH or PDL by 10:30 CT) by gap size and S2 regime — a base-rate table, not a signal. Open: none.

---
# B. ST_SwingLevelsPRO — confirmed swing highs/lows (100/100)

## B1. Purpose
Marks the most recent *confirmed* swing high and swing low as horizontal white lines: a bar is a swing low if its low is below the lowest low of the next `lookForward` bars **and** ≤ the lowest low of the previous `lookBackward` bars (mirror for highs). With 100/100 defaults these are major structure levels (≈ 5 months on a daily chart).

## B2. Inputs
`lookForward` (100), `lookBackward` (100).

## B3. Computation
* `fLow = Lowest(low, lookForward)[−lookForward]` — the lowest low of the **next** 100 bars (future offset); `bLow = Lowest(low, lookBackward)[1]` — the prior 100 bars.
* `sLow = low < fLow and low ≤ bLow` (strict against the future, non-strict against the past); `sHigh` symmetric.
* `priorSL` holds the last confirmed swing low; it is only updated when the future window is fully available (`!IsNaN(close[−lookForward])`), otherwise it carries the previous value — so within the last 100 bars the lines show the *last fully confirmed* swing.
* Plots: the two held levels as horizontal lines, weight 5, white.

## B4. Signals
None (levels only).

## B5. Repaint & look-ahead audit — **look-ahead by construction**
* The confirmation window is 100 bars *into the future*; a swing is stamped on the pivot bar itself, 100 bars before a live trader could know it. Historical charts therefore show levels that were unknowable at the time. For research the level becomes usable only at pivot + 100 bars (label it with that timestamp), which is what the `priorSL` hold does for the *current* bar — but the plotted line over history is retroactive.
* Equal lows (`≤` on the past side) allow a retest to re-stamp the swing.

## B6. Portability
Python: rolling min/max with a forward shift; store `(pivot_bar, confirm_bar = pivot + lookForward, level)` and only expose the level from `confirm_bar` on. TrendSpider: its "swing" pivots use a symmetric strength; set both to 100.

## B7–B9
Relationship: the structure levels Carter refers to as "the last major swing" for Voodoo/QuantPivot confluence [ATLAS §4]; a 100-bar swing on a daily chart is close to a 21-week Donchian extreme. H-SL1: P(a confirmed 100/100 swing low is revisited within 250 bars) — if ≈ 50 % the "level" carries no information beyond a random price. Open: whether the operator uses it on daily or 2-hour charts (the defaults only make sense ≥ 2h).

---
# C. HikeOrCut — 2-year yield minus fed funds

## C1. Purpose
A single upper-chart label: `2Y − FFR spread` from FRED series (`DGS2:FRED` 2-year constant-maturity yield; `DFF:FRED` effective fed funds), with **HIKE** (red) when the spread > 0, **CUT** (green) when < 0, NEUTRAL when exactly 0. The market-implied direction of the next Fed move, as the bond market prices it.

## C2. Inputs
The two FRED symbols (overridable).

## C3. Computation
Each series is forward-filled over NaN prints (FRED updates daily/weekly; ToS shows NaN on non-update days); `spread = 2Y − FFR`, rounded to 2 dp for the label; sign → the label.

## C4–C6
Labels only; no plots or alerts. Repaint: the FRED series can revise (DFF is final; DGS2 is a daily fix) — a label seen live can differ from the same date on a later chart by the revision; also the ToS FRED feed arrives with a one-day lag. Portability: FRED API (`DGS2`, `DFF`) — no Massive/ORATS equivalent; store the daily spread as a macro column beside the CBOE mirror in the lake if a macro axis is added to S4.

## C7–C9
Relationship: `REGIME_PLAYBOOK` has no rates axis; Chan lists inflation/recession regimes as a common regime family [chan-quantitative-trading.md Ch. 7b]; the label is a candidate macro feature for S4 run 2 (sign and level of the spread), pre-registered before use. H-HC1: the 2Y−FFR sign has no incremental value for 10-day SPY direction once VIX and the S2 regime are known (null to beat). Open: which chart the operator keeps it on (any — it is symbol-independent).
