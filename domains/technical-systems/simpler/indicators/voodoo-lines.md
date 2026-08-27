# Micro Voodoo Lines (main + Alternate) — clean-room spec
Source: `ST_Micro_Voodoo_LinesSTUDY(1).ts`, `ST_Micro_Voodoo_Lines_AlternateSTUDY(1).ts` (Simpler Trading / David H. Starr, © 2010–2026 — source NOT reproduced; this is a functional specification) · Header: "Micro Voodoo Lines Version 1.0a", Software Revision March 25 2023, Data Revision August 17 2026, "licensed for individual use only" · Spec date 2026-08-26

> **Headline finding.** The lines are **not derived from any swing on the chart**. Each study ships a hard-coded table of one 16-digit packed integer per symbol (28 symbols). That integer encodes two hand-picked prices (a swing "begin" and "end", stored in *ticks*) plus two mode digits. Everything on screen is a golden-ratio ladder built from those two prices. The "anchor selection" is therefore editorial: the author picks the swing offline and republishes the study (the header's "Data Revision" date). The two variants differ only in the data table (which swing is encoded per symbol), one constant at the 7th decimal, and line style.

## 1. Purpose
Draws a fixed grid of horizontal price levels intended as support/resistance targets: six "major" levels forming a φ-expansion ladder off a hand-chosen price swing, 0.382/0.618 subdivisions between adjacent majors, and — only inside the three majors that currently bracket price — two finer sets of subdivisions ("snowlines", 6 per gap; "skylines", 18 per gap). A small state machine chooses which three majors are "active" from the current close and re-selects when price migrates out of that band. The "Micro" label and the shipped data show recent, short-amplitude swings (main variant) versus large-degree 2022–2023 swings (Alternate variant).

## 2. Inputs
| name | default | meaning | affects |
|---|---|---|---|
| `Show_Label` | "SPY Only" (None / SPY Only / All) | show a corner label with the data-revision date | label only |
| `Hide_Skylines` | no | hide the 36 fine "q" lines | q-plots |
| `Hide_Snowlines` | no | hide the 12 "t" lines **and** (because the skyline offset inherits the snowline offset) the 36 "q" lines | t- and q-plots |
| (no user input) | — | per-symbol packed constant table; `TickSize()` of the symbol; φ = 1.61803 (truncated); retracement constants below | all levels |

Symbol matching: equities/indices by exact symbol (`SPX`, `SPY`, `$DJI`, `DIA`, `NDX`, `QQQ`, `RUT`, `IWM`, `AAPL`, `AMD`, `AMZN`, `GOOGL`, `GS`, `JPM`, `META`, `MSFT`, `NFLX`, `NVDA`, `TSLA`, `UNH`, `WFC`); futures by root+exchange part 1 (`/ES:XCME`, `/YM:XCBT`, `/NQ:XCME`, `/RTY:XCME`, `/GC:XCEC`, `/CL:XNYM`, `/ZB:XCBT`), so any contract month matches. Any other symbol → constant is NaN → nothing plots.

## 3. Computation

### 3.1 Decoding the packed constant `cp` (16 decimal digits, D1 = most significant)
```
cc  = floor(cp / 1e15)                       # D1      : ladder mode (0 = arithmetic, ≠0 = geometric)
pj  = floor((cp − cc·1e15) / 1e14)           # D2      : projection mode (0, 2, other)
End = floor(rem / 1e7) · TickSize            # D3–D9   : second anchor price, in ticks (7 digits)
bg  = (rem mod 1e7) · TickSize               # D10–D16 : first anchor price, in ticks (7 digits)
     where rem = cp − cc·1e15 − pj·1e14
```
`TickSize` is the symbol's minimum tick (0.01 equities/cash indices, 0.25 /ES /NQ, 1.0 /YM, 0.10 /RTY /GC, 1/32 /ZB). Because the price is stored in ticks, /ZB's `bg`=4302 ticks → 134.4375.

### 3.2 Anchor pair (bi, ei) from projection mode `pj`, with L = End − bg
| pj | bi | ei | reading |
|---|---|---|---|
| 0 | bg | End | the raw swing itself (all 55 of the 56 shipped rows) |
| 2 | bg + 0.61803·L (Alt: 0.6180399·L) | bi + L = bg + 1.61803·L | swing shifted up by a 0.618 retracement; one row uses it (TSLA, Alternate) |
| other | End | End + L | measured-move projection from the swing end (no shipped row uses it) |

### 3.3 Major ladder p1..p6 from `cc`
* `cc = 0` (all shipped rows): p1 = bi; p2 = ei; p_n = bi + φ^(n−2)·(ei − bi) for n = 3..6, with φ = 1.61803 → multipliers 1.61803, 2.61802, 4.23605, 6.85404 of the swing length, all measured from bi.
* `cc ≠ 0` (dead in shipped data): p1 = bi; p2 = ei; p_n = ei·φ^(n−2). (Note: not a geometric extension of the swing ratio; it simply multiplies `ei` by powers of φ.)
* The ladder direction follows the swing: if End < bg (e.g. /CL 130.50 → 93.53, /ZB, NFLX, TSLA-main, UNH) the ladder extends *downward* and can go negative (/CL p5 = −26.11, p6 = −122.89 — plotted but meaningless).
* A duplicated branch in the ladder function (two identical `Num == 1` tests) is dead code; the n = 2 case falls through to bi + φ⁰·(ei − bi) = ei, so results are unaffected.

### 3.4 Static subdivisions (always drawn, whole ladder)
S-lines (10, green): for each adjacent pair (p_k, p_{k+1}), k = 1..5: p_k + 0.38197·(p_{k+1} − p_k) and p_k + 0.61803·(p_{k+1} − p_k).

### 3.5 Active window (z1, z2, z3) — the state machine
Let `level` = close (forward-filled through NaN bars), d = sign(ei − bi), and midpoints m23 = (p2+p3)/2, m34 = (p3+p4)/2, m45 = (p4+p5)/2. Three states: `init` → `reset` → `run`, evaluated from the **previous bar's** state.

* `init` (bars 1–2, then once more on bar 3): decode cp, build p1..p6, set z = NaN, band = (−∞, +∞); leave init once bar number > 2.
* `reset`: pick the window by comparing d·level with the d·midpoints, in order:
  | test (in swing direction) | window | band (ll, hh) for d>0 | band for d<0 |
  |---|---|---|---|
  | d·level < d·m23 | (p1,p2,p3) | (−∞, m23] | [m23, +∞) |
  | else d·level < d·m34 | (p2,p3,p4) | [m23, m34] | [m34, m23] |
  | else d·level < d·m45 | (p3,p4,p5) | [m34, m45] | [m45, m34] |
  | else | (p4,p5,p6) | [m45, +∞) | (−∞, m45] |
  then state → `run`. Note m12 and m56 are never used: below p1 (or beyond p6) the outer windows remain selected.
* `run`: carry everything forward; if `level` is inside [ll, hh] (inclusive) stay `run`, else state → `reset`. Because the switch reads the previous bar's state, **re-selection happens one bar after the exit is detected**, using that later bar's close. Band edges are shared midpoints with no extra hysteresis, so a close oscillating across a midpoint flips windows every two bars.

### 3.6 Window-relative subdivisions (drawn only inside the active window)
For each of the two gaps g ∈ {(z1,z2), (z2,z3)}, level = start + ratio·(end − start):
* **Snowlines** (t1..t12, 6 per gap): 0.145901, 0.236069, 0.472138, 0.527862, 0.763931, 0.854099 (symmetric about 0.5: φ⁻⁴, φ⁻³, 2φ⁻³, 1−2φ⁻³, 1−φ⁻³, 1−φ⁻⁴).
* **Skylines** (q1..q36, 18 per gap): 0.055729836, 0.090171245, 0.18034249, 0.20162751, 0.291798755, 0.326240164, 0.416411409, 0.437696429, 0.493422858, 0.506577142, 0.562303571, 0.583588591, 0.673759836, 0.708201245, 0.79837249, 0.81965751, 0.909828755, 0.944270164 (symmetric about 0.5; the small ones are φ⁻⁶ = 0.05573, φ⁻⁵ = 0.09017, 2φ⁻⁵, φ⁻⁴+φ⁻⁶, φ⁻³+φ⁻⁶, φ⁻³+φ⁻⁵, … i.e. sums of inverse-φ powers).
* Both sets are NaN whenever z is NaN (before bar 4) or hidden by the inputs.

### 3.7 Decoded data tables (as shipped, Data Revision 8/17/2026)
Main variant — (bg → End), then p1..p6:
| symbol | bg → End | p1 | p2 | p3 | p4 | p5 | p6 |
|---|---|---|---|---|---|---|---|
| SPX | 6316.91 → 6609.67 | 6316.91 | 6609.67 | 6790.60 | 7083.36 | 7557.05 | 8323.50 |
| /ES | 6359.50 → 6653.75 | 6359.50 | 6653.75 | 6835.61 | 7129.85 | 7605.95 | 8376.30 |
| SPY | 629.28 → 658.52 | 629.28 | 658.52 | 676.59 | 705.83 | 753.14 | 829.69 |
| $DJI | 45063.30 → 46803.40 | 45063.30 | 46803.40 | 47878.83 | 49618.92 | 52434.43 | 56990.01 |
| /YM | 45272 → 47050 | 45272 | 47050 | 48148.9 | 49926.8 | 52803.7 | 57458.5 |
| DIA | 450.44 → 467.90 | 450.44 | 467.90 | 478.69 | 496.15 | 524.40 | 570.11 |
| NDX | 22841.42 → 24162.68 | 22841.42 | 24162.68 | 24979.26 | 26300.51 | 28438.33 | 31897.38 |
| /NQ | 23024.50 → 24348.25 | 23024.50 | 24348.25 | 25166.37 | 26490.11 | 28631.95 | 32097.53 |
| QQQ | 555.60 → 587.74 | 555.60 | 587.74 | 607.60 | 639.74 | 691.75 | 775.89 |
| RUT | 2404.99 → 2549.59 | 2404.99 | 2549.59 | 2638.96 | 2783.56 | 3017.52 | 3396.08 |
| /RTY | 2418.8 → 2557.0 | 2418.8 | 2557.0 | 2642.4 | 2780.6 | 3004.2 | 3366.0 |
| IWM | 238.69 → 252.44 | 238.69 | 252.44 | 260.94 | 274.69 | 296.94 | 332.93 |
| /GC | 1823.5 → 2337.2 | 1823.5 | 2337.2 | 2654.7 | 3168.4 | 3999.6 | 5344.4 |
| /CL | 130.50 → 93.53 (down) | 130.50 | 93.53 | 70.68 | 33.71 | −26.11 | −122.89 |
| /ZB | 134.4375 → 129.125 (down) | 134.44 | 129.13 | 125.84 | 120.53 | 111.93 | 98.03 |
| AAPL | 124.17 → 157.38 | 124.17 | 157.38 | 177.90 | 211.11 | 264.85 | 351.79 |
| AMD | 76.48 → 150.97 | 76.48 | 150.97 | 197.01 | 271.50 | 392.02 | 587.04 |
| AMZN | 161.38 → 183.41 | 161.38 | 183.41 | 197.03 | 219.06 | 254.70 | 312.37 |
| GOOGL | 140.53 → 181.11 | 140.53 | 181.11 | 206.19 | 246.77 | 312.43 | 418.67 |
| GS | 439.38 → 571.85 | 439.38 | 571.85 | 653.72 | 786.19 | 1000.53 | 1347.33 |
| JPM | 202.16 → 239.78 | 202.16 | 239.78 | 263.03 | 300.65 | 361.52 | 460.01 |
| META | 168.29 → 298.07 | 168.29 | 298.07 | 378.28 | 508.06 | 718.04 | 1057.81 |
| MSFT | 344.81 → 387.19 | 344.81 | 387.19 | 413.38 | 455.76 | 524.33 | 635.28 |
| NFLX | 134.12 → 114.47 (down) | 134.12 | 114.47 | 102.33 | 82.68 | 50.88 | −0.56 |
| NVDA | 86.62 → 111.10 | 86.62 | 111.10 | 126.23 | 150.71 | 190.32 | 254.41 |
| TSLA | 488.54 → 417.64 (down) | 488.54 | 417.64 | 373.82 | 302.92 | 188.21 | 2.59 |
| UNH | 630.73 → 543.24 (down) | 630.73 | 543.24 | 489.17 | 401.68 | 260.12 | 31.07 |
| WFC | 58.42 → 64.34 | 58.42 | 64.34 | 68.00 | 73.92 | 83.50 | 99.00 |

Alternate variant — rows that differ from main (identical rows: /CL, AAPL, AMD, GOOGL, GS, JPM, UNH):
| symbol | bg → End | p1 | p2 | p3 | p4 | p5 | p6 |
|---|---|---|---|---|---|---|---|
| SPX | 3491.58 → 4477.58 | 3491.58 | 4477.58 | 5086.96 | 6072.95 | 7668.31 | 10249.66 |
| /ES | 3502.00 → 4498.00 | 3502.00 | 4498.00 | 5113.56 | 6109.55 | 7721.09 | 10328.62 |
| SPY | 348.11 → 449.04 | 348.11 | 449.04 | 511.42 | 612.35 | 775.65 | 1039.89 |
| $DJI | 28660.94 → 34712.28 | 28660.94 | 34712.28 | 38452.19 | 44503.48 | 54294.64 | 70137.03 |
| /YM | 28635 → 35228 | 28635 | 35228 | 39302.7 | 45895.6 | 56563.2 | 73823.7 |
| DIA | 286.62 → 348.22 | 286.62 | 348.22 | 386.29 | 447.89 | 547.56 | 708.83 |
| NDX | 10671.19 → 14246.91 | 10671.19 | 14246.91 | 16456.81 | 20032.50 | 25818.07 | 35179.30 |
| /NQ | 10751.00 → 14308.75 | 10751.00 | 14308.75 | 16507.55 | 20065.26 | 25821.76 | 35135.94 |
| QQQ | 259.73 → 347.02 | 259.73 | 347.02 | 400.97 | 488.26 | 629.49 | 858.02 |
| RUT | 1633.67 → 1855.19 | 1633.67 | 1855.19 | 1992.10 | 2213.61 | 2572.04 | 3151.98 |
| /RTY | 1638.8 → 1866.6 | 1638.8 | 1866.6 | 2007.4 | 2235.2 | 2603.8 | 3200.2 |
| IWM | 161.67 → 184.29 | 161.67 | 184.29 | 198.27 | 220.89 | 257.49 | 316.71 |
| /GC | 3263.9 → 3701.1 | 3263.9 | 3701.1 | 3971.3 | 4408.5 | 5115.9 | 6260.5 |
| /ZB | 107.125 → 110.50 | 107.13 | 110.50 | 112.59 | 115.96 | 121.42 | 130.26 |
| AMZN | 151.61 → 182.38 | 151.61 | 182.38 | 201.40 | 232.17 | 281.95 | 362.51 |
| META | 479.80 → 535.34 | 479.80 | 535.34 | 569.67 | 625.20 | 715.07 | 860.47 |
| MSFT | 213.43 → 290.61 | 213.43 | 290.61 | 338.31 | 415.49 | 540.37 | 742.42 |
| NFLX | 16.27 → 48.34 | 16.27 | 48.34 | 68.16 | 100.23 | 152.12 | 236.08 |
| NVDA | 10.81 → 44.63 | 10.81 | 44.63 | 65.53 | 99.35 | 154.07 | 242.61 |
| TSLA | 101.81 → 217.65, **pj = 2** | 173.40 | 289.24 | 360.84 | 476.67 | 664.11 | 967.37 |
| WFC | 38.38 → 44.84 | 38.38 | 44.84 | 48.83 | 55.29 | 65.74 | 82.66 |

Anchor identity (inference, not stated in the source): the Alternate index rows start at the well-known Oct-13-2022 intraday lows (SPX 3491.58, $DJI 28660.94) and TSLA-Alt uses the Jan-6-2023 low 101.81 / Feb-16-2023 high 217.65 — i.e. the Alternate is the *large-degree* (bear-market low → subsequent high) swing, while the main variant encodes a much shorter, recent swing (SPX 6316.91 → 6609.67, ≈4.6%). The main-variant equity rows (AAPL 124.17→157.38, META 168.29→298.07, NVDA 86.62→111.10 …) are stale relative to the index rows, i.e. the author does not refresh all rows on each revision.

### 3.8 Differences between the two variants
1. Data table (above). 2. pj = 2 retracement constant 0.61803 (main) vs 0.6180399 (Alt). 3. Line style: short-dash (main) vs points (Alt). 4. Label text ("Micro Voodoo" vs "Micro Voodoo Alt" + date). Logic, ratios, colors and state machine are byte-for-byte the same otherwise.

## 4. Signals / plots / labels / alerts / scan conditions
* Plots: p1..p6 (red, weight 2), S1..S10 (green, weight 2), t1..t12 (color index 9), q1..q36 (violet); all horizontal painting strategy. No arrows, no alerts, no scan outputs.
* Label: text "Micro Voodoo <date>" / "Micro Voodoo Alt <date>" when `Show_Label` permits (default only on symbol `SPY`).
* No boolean signal exists; usage is discretionary (price reaction at lines).

## 5. Repaint & look-ahead audit
* **Bar logic: no look-ahead.** Window selection uses the current bar's close and only past state; no negative offsets, no `HighestAll`, no HTF references. A historical bar's active window is reproducible from prior closes.
* **Exogenous repaint by republication.** Every level is a function of a hand-entered constant. Each "Data Revision" replaces the table, so *all* historical lines change when the user installs the new file. There is no in-study history of prior anchors; a backtest must version the (bg, End, pj) table by revision date and use the table that was live at each date.
* **Intrabar**: `level` is the live close, so the window can flip intrabar on the current bar (state is `once_per_bar`, so it settles at bar close); the lines themselves do not move.
* **Initialization**: the first three bars are in `init`/first `reset`, so z-lines are NaN until bar 4; window selection depends on which bar happens to be bar 4 of the loaded history (path dependence is short: the machine re-syncs at the first band exit).
* **Tick-size dependence**: decoded prices scale with `TickSize()`; if the platform reports a different tick (e.g. a symbol quoted in a different tick regime, or a custom-tick chart), every level shifts proportionally.

## 6. Portability notes
* Python/TrendSpider: trivial — store `{symbol: (bg, End, pj, cc)}`, compute (bi, ei), the six-level φ ladder (φ = 1.61803 to match), the 0.38197/0.61803 S-lines, the two ratio lists, and the 3-state window machine with the one-bar lag. No thinkorswim-only function is needed except `TickSize()` (replace with a per-symbol tick table) and `GetSymbolPart(1)` for futures root matching.
* Keep the truncated φ (1.61803, not 1.6180339887) to reproduce plotted values to the cent; error at φ⁴ is 6.85404 vs 6.85410 (≈0.001% of the swing length).

## 7. Relationship to other Simpler studies
* Standalone; consumed visually alongside Big-3 / Squeeze / RAF studies (same author, David Starr, as `ST_Ready_Aim_Fire_Pro`). No shared code blocks with other studies in this batch.
* The `t`/`q` "snow/sky" concept and φ-ladder are unique to the Voodoo family; the "Alternate" study is meant to be stacked with the main one to show two swing degrees simultaneously.

## 8. Testable hypotheses
1. **Level reactivity vs. placebo.** Event: chart-TF bar whose high/low comes within 0.1·ATR(14) of any p- or S-line. Measure the 5-bar forward excursion away from the line versus the same statistic for randomly shifted ladders (same spacing, random offset). Falsified if the real ladder's reversal frequency is not > placebo at p < 0.05.
2. **Major vs. minor lines.** Among touches, p-lines (majors) should show larger mean absolute 10-bar reaction than S-lines, which in turn beat t/q lines. Falsified if the ordering is not monotone.
3. **Revision decay.** Reaction statistics computed on bars *after* a Data Revision date (out-of-sample for that table) should not be materially worse than on bars before it. If they are, the lines' apparent efficacy is a selection artifact of fitting the anchors to already-seen price.
4. **Window flip as regime marker.** Event: `reset` bar (window change). Hypothesis: realized 20-bar volatility after a window flip is higher than the unconditional. Falsifiable directly.

## 9. Open questions / undisclosed
* How the author chooses each swing (bg, End) and when rows are refreshed; the main-variant equity rows are visibly older than the index rows.
* Whether the `cc ≠ 0` geometric ladder and the `pj ∈ {1,3..9}` measured-move mode are ever shipped, and what price data would trigger them.
* The exact rationale for the skyline ratio set (the constants are sums of inverse-φ powers, but the selection rule is not stated).
* The Alternate SPX end value 4477.58 does not match an obvious 2022–2023 swing extreme; it may be a projected level rather than a printed high.
