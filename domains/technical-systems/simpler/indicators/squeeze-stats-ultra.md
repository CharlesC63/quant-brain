# Squeeze Ultra Stats — clean-room spec
Source: `ST_SqueezeStatsUltraSTUDY.ts` and `ST_SqueezeStatsUltraSTUDY(1).ts` (Simpler Trading, © 2026 — source NOT reproduced; this is a functional specification) · Header: "Revision 01/19/26" (no author line) · Spec date 2026-08-26

**Revision check:** the two files are byte-identical; nothing to diff.

## 1. Purpose
Label-only study that accumulates, over every bar loaded on the chart, descriptive statistics of squeeze behaviour for one compression tier (Low / Mid / High) or a compact summary of all three: how many squeezes occurred, how many released ("fired") with bullish vs bearish momentum, how long squeezes last, how long the histogram's rising and falling legs last, and how far and how long price ran after a release before momentum first inflected. It is the "expected move from a squeeze" tool used in the Squeeze Ultra class to size targets (e.g. "average post-squeeze move 2.02% = $138.77 on SPX daily").

## 2. Inputs
| name | default | meaning | affects |
|---|---|---|---|
| `SqueezeType` | Mid (Low, High, All) | which Keltner factor defines "in squeeze": Low 2.0, Mid 1.5, High 1.0; All = three one-line summaries | which statistic set is displayed |
| `LongShortDefinition` | HistAboveBelowZero (or HistRisingFalling) | how a release is classed long vs short | Fired Long/Short counts |
| `size`, `location` | SMALL, TOP_LEFT | label cosmetics | |
| (hard-wired) `nBB` | 2.0 | Bollinger σ multiplier | |
| (hard-wired) `Length` | 13 if chart aggregation < DAY else 21 | lookback | everything |
| Global colors | Stats WHITE, Current-squeeze YELLOW, Rising-hist CYAN, Falling-hist RED, Post-squeeze ORANGE; tier tags Low LIGHT_GRAY, Mid PINK, High ORANGE | | |

## 3. Computation
All on the chart's aggregation with `L` as above. Three *different* squeeze definitions coexist in this file — this matters when reconciling the numbers with the Squeeze Ultra dots:

**(a) Selected-tier squeeze (used for the single-tier display, and for the "Mid" row of the All display):** `inSqueeze` = the platform's built-in TTM Squeeze study, called with `length = L`, `nK = selected factor`, `nBB = 2.0`, reports its squeeze-alert plot as 0 (squeeze on). The built-in's internal band construction (basis MA type, true-range smoothing) is not disclosed by the platform and is **not** the Squeeze Ultra hybrid (EMA-basis Bollinger vs SMA-basis Keltner with EMA-smoothed TR). A commented-out alternative in the file would have used definition (b) instead.

**(b) Explicit deltas (used only for the Low and High rows of the All display):** `Δ_k = BB_up − KC_up(k)` where `BB_up` = platform Bollinger upper band with EMA basis, 2σ, length L, and `KC_up(k)` = platform Keltner upper band with factor k, length L, and the platform defaults of SMA basis and **SMA-smoothed** true range. In-squeeze = `Δ_k ≤ 0`. This differs from Squeeze Ultra's own tiers only in TR smoothing (SMA here vs EMA there) — small but nonzero boundary differences.

**(c) Histogram:** the built-in TTM Squeeze histogram with `length = L` (formula in `multi-histogram-ultra.md`). For the Low row the file references the study without naming a plot, i.e. its default plot — presumed to be the histogram; verify.

For each tier being measured, the following state machine runs on every bar (identical code repeated for Mid/selected, Low, High):

**Histogram inflections**
- `upStart` = hist > hist[1] and hist[1] ≤ hist[2] (first bar of a rising leg)
- `downStart` = hist < hist[1] and hist[1] ≥ hist[2] (first bar of a falling leg)
- `upLen` = 1 on upStart; on any other bar without a downStart it increments; on downStart it resets to 0. (Because it keeps incrementing after the reset, it is only meaningful when sampled at a downStart.) `completedUpLen` = value of `upLen` on the bar before a downStart, else 0. Symmetric `downLen` / `completedDownLen`.
- `upCycles` = cumulative count of upStart bars; `downCycles` likewise.
- **Ave Rising Hist** = round(Σ completedUpLen / upCycles); **Ave Falling Hist** = round(Σ completedDownLen / downCycles). Units: bars per leg. Denominator includes the currently open leg, so the average is biased slightly low.

**Squeeze duration**
- `sqLen` = consecutive bars with inSqueeze true (0 otherwise).
- `fired` = not inSqueeze this bar and inSqueeze on the previous bar (first bar out).
- `completedSqLen` = `sqLen[1]` on a fired bar. **Squeeze Count** = Σ fired. **Ave Squeeze Length** = round(Σ completedSqLen / Squeeze Count). **Current Squeeze** = `sqLen` (label shown only while in squeeze).
- (Latent bug: for the Low and High rows the average squeeze length divides by the *current* squeeze length instead of the count; those values are never displayed, so no visible effect.)

**Fire direction**
- HistAboveBelowZero: `firedLong` = fired and hist > 0; `firedShort` = fired and hist ≤ 0.
- HistRisingFalling: `firedLong` = fired and hist > hist[1]; `firedShort` = fired and hist < hist[1] (a flat histogram counts as neither).
- **Fired Long / Fired Short** = cumulative counts.

**Post-squeeze run**
- `run` latch: set to 1 on a fired bar; cleared to 0 whenever inSqueeze, upStart or downStart is true; otherwise carried. So a run lasts from the release until the histogram's slope first changes direction (either way) or a new squeeze begins.
- `runLen` = increments while `run` is 1 and no inflection occurs on the bar; otherwise 0. (If the fire bar itself is an inflection bar the count starts one bar late.)
- `completedRun` = `runLen[1]` on the bar where `run` goes 1 → 0; else 0.
- **Ave Post Squeeze Run** = round(Σ completedRun / Σ fired) in bars. **Longest Post Squeeze Run** = max over the whole chart of completedRun.
- `priceFired` = close of the bar *before* the fire bar (the last in-squeeze close), held until the next fire.
- `completedMove%` = on the bar the run ends: |close[1] − priceFired| / priceFired × 100 — the close of the last run bar relative to the last in-squeeze close, unsigned.
- **Ave Post Squeeze Move** = Σ completedMove% / Σ fired, shown as % and as dollars (% × current close / 100). **Biggest Post Squeeze Move** = chart-wide max of completedMove%, also converted to dollars at the *current* close.

All sums are cumulative from the first loaded bar; the numbers therefore depend entirely on how much history the chart loads (the class examples use 10 years of daily bars).

## 4. Signals / plots / labels / alerts / scan conditions
No plots, alerts or scan outputs. Labels:

Single-tier mode (`SqueezeType ≠ All`): tier tag ("MID"/"LOW"/"HIGH"), "Squeeze Count", "Fired Long", "Fired Short", "Ave Squeeze Length", "Current Squeeze" (only while in squeeze, yellow), "Ave Rising Hist" (cyan), "Ave Falling Hist" (red), "Ave Post Squeeze Run", "Longest Post Squeeze Run", "Ave Post Squeeze Move: x% = $y", "Biggest Post Squeeze Move: x% = $y" (orange).

All mode: three lines "**Low**", "**Mid**", "**High**", each: Long n / Short n / Ave Run n / Ave Move x% = $y. The Mid line uses definition (a) with factor 1.5; Low/High use definition (b).

## 5. Repaint & look-ahead audit
- **Chart-wide aggregates (`TotalSum`, `HighestAll`) are look-ahead by construction when read on a historical bar:** the label on the last bar is honest (sum to date), but the "Longest"/"Biggest" values shown are whole-chart maxima, and any attempt to replay the labels historically would leak the future. For backtests, recompute the running statistics as of each bar.
- `fired`, inflections and run bookkeeping use `[1]`/`[2]` offsets only — no negative offsets.
- The current bar's histogram (regression end-point) and squeeze state repaint intrabar; a run can "end" intrabar and un-end at close. Run/move statistics for the current run are therefore unstable until bar close.
- Recursive latches (`run`, `priceFired`, lengths) are path-dependent: statistics differ if the chart's first loaded bar changes.
- The dollar conversions use the *current* close, so historical percentage moves are re-expressed at today's price — a presentation choice, not a measurement.

## 6. Portability notes
- Python: implement the bar-by-bar state machine (inflection detection, latch, counters) as a loop or with `groupby` on run IDs; requires a squeeze boolean per tier (choose one definition explicitly — recommend the Squeeze Ultra hybrid so the stats match the dots) and the TTM histogram (linear-regression formula). Rolling (as-of) statistics rather than whole-sample sums to avoid look-ahead.
- TrendSpider: no cumulative-statistic primitive in indicator scripting; use the Strategy Tester (squeeze release as entry, histogram inflection as exit) to reproduce "run length" and "move %" distributions instead.
- thinkorswim-only: `TTM_Squeeze` built-in, `TotalSum`, `HighestAll`, `AddLabel`, secondary-plot references by name.

## 7. Relationship to other Simpler studies
- Companion to `squeeze-ultra.md` and `multi-squeeze-ultra.md` in the Squeeze Ultra package; shares lengths (13/21) and factors (1.0/1.5/2.0) but **not** the band construction (see §3) — stats and dots can disagree near tier boundaries.
- Histogram legs and inflections are the same concept `multi-histogram-ultra.md` colors (rising/falling); "run ends at first inflection" corresponds to "first color change", one bar earlier than the course's "two bars of color change" exit.
- Course notes (`../../simpler-spotgamma-course-notes.md` §A) record a worked SPX daily reading (count 37, long 27, short 10, avg length 5, avg run 7, longest 17, avg move 2.02%, biggest 11.4%).

## 8. Testable hypotheses
1. **Fire-direction base rate.** Event: `fired` under definition (a), Mid tier, daily bars. Hypothesis: hist > 0 at the fire bar on ≥ 65% of fires for index ETFs (course figure 27/37 = 73% on SPX); test across 50 liquid names.
2. **Run length is roughly geometric.** If bars-until-first-inflection after a fire follow a memoryless distribution, the median run ≈ 0.69 × mean; the course's mean 7 / longest 17 is consistent. Falsify by KS test against a geometric fit; a heavy right tail argues for trailing rather than fixed-bar exits.
3. **Move % scales with squeeze length.** Event: fired bars; regress completedMove% on completedSqLen. Hypothesis: positive slope (longer compression → larger release), R² > 0.05.
4. **Definition sensitivity.** Recompute Squeeze Count under definitions (a), (b) and the Squeeze Ultra hybrid on the same data; if counts differ by > 15%, the stats tool is not measuring the dots the trader sees.
5. **First-inflection exit vs 2-bar exit.** Compare captured move at first inflection (this tool's run end) vs exiting two bars after the first histogram color change; hypothesis: the 2-bar rule gives back > 30% of the run on average but avoids > 50% of one-bar whipsaws.

## 9. Open questions / undisclosed
- Internal band definition of the platform's TTM Squeeze study (basis MA, TR smoothing) — the tool's headline squeeze definition rests on it.
- Which plot the Low-row histogram reference resolves to (default plot).
- Whether the unsigned move (|Δ|) is intended — a fire long followed by a drop counts as a "move" of equal merit.
- How many bars the class charts load (statistics are sample-size dependent) — course examples cite 10 years daily.
- The Low/High average-squeeze-length divisor bug (undisplayed).
