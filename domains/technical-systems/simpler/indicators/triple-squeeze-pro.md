# Triple Squeeze Pro (10-symbol squeeze board) — clean-room spec
Source: `ST_TripleSqueezeProSTUDY.ts` (Simpler Trading, © 2024 — source NOT reproduced; this is a functional specification) · Header: "By Eric Purdy · Last Update 01/31/24" · Spec date 2026-08-26

## 1. Purpose
Lower-pane "board" that draws ten horizontal rows of dots, one per user-chosen symbol (default: SPY, QQQ, IWM, $DJT, XLF, XLK, XLP, XLE, XLV, IBB), each dot colored by that symbol's Squeeze Pro compression tier on the chart's timeframe. It is a market-breadth view of compression: are the indexes and sectors squeezing together (a "triple" = orange/red/black tier stack across the board) ahead of a market-wide expansion. Despite the "Ultra" grouping this file uses the **Squeeze Pro** band definition (length 20, SMA basis), not Ultra's 13/21 EMA hybrid.

## 2. Inputs
| name | default | meaning | affects |
|---|---|---|---|
| `symbol1..symbol10` | IBB, XLV, XLE, XLP, XLK, XLF, $DJT, IWM, QQQ, SPY (row 1 is the bottom row; symbol10 = SPY is the top) | symbols evaluated | one row each |
| `showLabels` | yes | symbol-name bubbles at the right edge | cosmetics |
| Plot colors | Low DARK_GRAY, Mid RED, High ORANGE, No-squeeze GREEN (separate dot/label color slots) | | |

No length/multiplier inputs (hard-wired below).

## 3. Computation
Per symbol, using that symbol's close/high/low on the chart's aggregation and `L = 20`:
- `BB_up = SMA_L(C) + 2.0 · StDev_L(C)` (SMA basis)
- `shift = SMA_L(TrueRange)` (SMA-smoothed true range)
- `KC_up(k) = SMA_L(C) + k · shift`, k ∈ {2.0 Low, 1.5 Mid, 1.0 High}
- Tier = 3 if `BB_up − KC_up(1.0) ≤ 0`, else 2 if `BB_up − KC_up(1.5) ≤ 0`, else 1 if `BB_up − KC_up(2.0) ≤ 0`, else 0.

This is the standard Squeeze Pro tiering (John Carter's three-level squeeze), and coincides with TTM Squeeze's classic 20/2.0/1.5 for the Mid tier when the platform's built-in uses SMA basis.

No momentum histogram, no ideal condition, no aggregation across symbols — each row is independent.

## 4. Signals / plots / labels / alerts / scan conditions
- Rows: plot `symbN` = constant N (1..10) drawn as weight-5 points where both the chart symbol and symbol N have data; colored by tier. Gray spacer lines at 0.5, 1.5, … 9.5 separate rows.
- Bubbles: "N: SYMBOL" printed just past the last bar — odd rows one bar past the last bar, even rows five bars past (staggered to avoid overlap), colored by the row's tier on the last real bar.
- No alerts, no scan plots, no aggregate ("how many rows are squeezing") value.

## 5. Repaint & look-ahead audit
- Each row is computed from another symbol's data at the chart aggregation; `[1]`/`[5]` offsets are used only to fetch the last real bar's tier for the bubbles placed in the expansion area. No future data enters historical dots.
- Current-bar dots repaint intrabar with each symbol's forming bar.
- If a symbol has no bar at a given chart timestamp (different session hours, e.g. `$DJT`), that row is NaN for that bar; comparisons across rows on such bars are unreliable.
- No latches; no `HighestAll`.

## 6. Portability notes
- Python: compute Squeeze Pro tiers per symbol (SMA 20, 2σ, SMA-TR Keltner 1.0/1.5/2.0) and stack into a DataFrame; a breadth count (rows in tier ≥ 2) is a trivial and useful addition the study lacks.
- TrendSpider: per-symbol indicator rows are not a single-chart feature; use a multi-symbol scanner with the three Keltner comparisons, or one chart per symbol.
- thinkorswim-only: `close(symbol)` cross-symbol references, `AddChartBubble` in the expansion area, `IsNaN(close)` edge detection.

## 7. Relationship to other Simpler studies
- Squeeze Pro lineage (length 20, SMA/SMA). Distinct from the Ultra family's 13/21 EMA-hybrid tiers (`squeeze-ultra.md`) — the same bar can be tier 2 on one and tier 0 on the other.
- Same three-tier color convention (orange/red/black-gray/green) as every other Simpler squeeze tool.
- Conceptually the sector-breadth complement to `multi-squeeze-ultra.md` (which spans timeframes rather than symbols).

## 8. Testable hypotheses
1. **Breadth of compression predicts index range expansion.** Event: ≥ 6 of the 10 default rows in tier ≥ 2 at a daily close. Hypothesis: SPY's realized 10-day range is ≥ 1.25× its trailing-60-day median after such events.
2. **Sector squeeze fires lead the index.** Event: a sector row releases (tier ≥ 1 → 0) while SPY's row is still ≥ 2. Hypothesis: SPY releases within 5 bars more often than its unconditional release hazard.
3. **Tier ordering is informative.** Event: rows in tier 3 vs tier 1 at release; compare 10-day absolute return. If not different, the three-tier distinction adds nothing over the binary squeeze for breadth purposes.

## 9. Open questions / undisclosed
- Why this file sits in the Ultra package with Pro parameters; whether an Ultra-parameter version exists.
- No direction information (histogram) — the board says "compressed", never "which way".
- `$DJT` (Dow Transports index) has index hours; row alignment on intraday charts is not guaranteed.
