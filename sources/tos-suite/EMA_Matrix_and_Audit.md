# EMA Matrix — Every Timeframe, Audited

**Date:** 2026-07-07 · Consolidates the Operative Mean research, Timeframe Addendum v2, Squeeze Ultra, and the Squeeze Timeframe Selector into one reference, with every number arithmetic-checked.

## 0. The two stacks (don't conflate them)

You run **two different EMA structures with two different jobs**:

| Stack | Lengths | Job | Where it lives |
|---|---|---|---|
| **Operative-mean ladder** | 8 / 21 / 50 | *Which line is "the mean"* — trend-velocity regime (POWER/TREND/POSITION), trailing stops, pullback zones | Operative Mean Detector |
| **Squeeze trend stack** | 8 / 13 / 21 | *Trend-quality filter* for squeeze entries (Carter convention: stacked + sloping = ideal) | Squeeze Ultra, Timeframe Selector |

Both are correct; the 13 is a filter midpoint, not a candidate mean. Everything below covers both.

## 1. The matrix

All lengths are **native bars of that chart**. "Span" = clock time covered (RTH equity session, 6.5h/day).

| Timeframe | Ladder (mean) & spans | Squeeze stack 8/13/21 | Watched convention there | Session / chart | OMD settings | Notes |
|---|---|---|---|---|---|---|
| **Weekly** | 8w ≈ 2mo · 21w ≈ 5mo · 50w ≈ 1yr | native | 10-wk & 30-wk (Weinstein); weekly 10/30/40 ≈ daily 50/150/200 | Official bars; act on completed (Friday) bars | powerBars 6 · pctLookback 13 · confirm 2 · buffer 0.50 | Best-evidenced trend horizon; regime shifts here are position-sizing events |
| **Daily** | 8d ≈ 1.6wk · 21d ≈ 1mo · 50d ≈ 10wk | native | 8/9/10-EMA, 21-EMA (IBD), 50-SMA — the most-watched lengths in existence | Official bars, 2+ yrs loaded | All defaults | **The thesis owner.** Ladder & stack both native here |
| **4h** | 8 ≈ 4d · 21 ≈ 2.1wk · 50 ≈ 5wk | native (13-len squeeze) | Nothing canonical — 4h equity bars are a ToS artifact (240m + 150m stub); Carter uses **195m** instead | **RTH only**; prefer 195m custom TF | buffer 0.75 | 2 bars/day → a "4h EMA-8" is really a 4-day EMA in disguise |
| **2h** | 8 ≈ 2d · 21 ≈ 1.1wk · 50 ≈ 2.5wk | native | None canonical; stacked-squeeze middle layer | **RTH only** (last bar = 30min stub) | buffer 0.75 | 4 bars/day |
| **1h** | 8 ≈ 1.1d · 21 ≈ 3d · 50 ≈ 1.4wk | native | Common day-trade filter TF | **RTH only** (7 bars/day, stub last) | buffer 0.75 · confirm 4–5 | Elder pair: D filter → 1h trade → 15m trigger |
| **30m** | 8 ≈ 4h · 21 ≈ 1.6d · 50 ≈ 3.8d | native | **9/20 EMA** day-trading convention (≈ your 8/21 — statistically indistinguishable per Grimes) | **RTH only, mandatory**; 13 clean bars/day — the best intraday equity aggregation | buffer 0.75 | First 30–60min distorted (U-shape); VWAP becomes co-primary |
| **15m** | 8 ≈ 2h · 21 ≈ 5.2h · 50 ≈ 1.9d | native | 9/20 EMA | **RTH only** (26 bars/day) | buffer 0.75 | Same caveats, more noise |
| **5m** | 8 ≈ 40min · 21 ≈ 1.8h · 50 ≈ 4.2h | timing only | 9/20 EMA as *entry timing*; **VWAP/AVWAP is the operative mean** | RTH only | Don't run OMD here | Execution layer — microstructure noise floor; use VWAP Sigma Bands + gamma levels |

**Key insight the spans column reveals:** "the 21 EMA" is not one thing — it's 5 months of price on a weekly chart and 100 minutes on a 5-minute chart. When a stock "respects the 21 EMA on the daily but rides the 8," switching to the 65-min chart doesn't show you a different truth — the daily-8 *is* approximately the 1h-52 (see equivalence table). Timeframes are magnifications of the same ladder, which is why the regime question (which rung) matters more than the timeframe question (which zoom).

## 2. Cross-timeframe equivalence (30m RTH chart bars)

| Daily EMA | = 30m chart bars | = 1h chart bars |
|---|---|---|
| 8-day | 104 | 56 |
| 13-day | 169 | 91 |
| 21-day | 273 | 147 |
| 50-day | 650 | 350 |

This is exactly how the Selector's Daily row is built (104/169/273 on the 30m chart ✓).

## 3. Selector compensated lengths — audited (30m RTH chart)

Compensation must use **session-bar ratios** (13 bars/day), not clock ratios, because the 390-min session doesn't divide evenly into 1h/2h/4h bars:

| TF | Bars/day | True ratio | Squeeze len (base×ratio) | EMA stack | Fired window | v1 shipped | Verdict |
|---|---|---|---|---|---|---|---|
| 30m | 13 | 1 | 13 | 8/13/21 | 5 | 13, 8/13/21, 5 | ✅ correct |
| 1h | 7 | 1.857 | **24** | **15/24/39** | **9** | 26, 16/26/42, 10 | ⚠️ was +8% long |
| 2h | 4 | 3.25 | **42** | **26/42/68** | **16** | 52, 32/52/84, 20 | ⚠️ was +23% long |
| 4h | 2 | 6.5 | **84** | **52/84/136** | **32** | 104, 64/104/168, 40 | ⚠️ was +23% long |
| D | 1 | 13 | 273 | 104/169/273 | 65 | same | ✅ correct |
| W | 0.2 | 65 | 1365 | 520/845/1365 | 325 | same | ✅ correct |

**Fix applied:** `SqueezeTimeframeSelector_v1_1.ts` ships the corrected bold values as defaults (v1's clock-ratio values made the 1h/2h/4h squeeze windows and EMA stacks 8–23% too long → tiers slightly stickier and trend flips slightly slower than native charts would show). On a **15m chart**, double everything (Daily → 546; Weekly → 2730, impractical — set `useWeekly = no` there).

## 4. Audit findings (full list)

1. **[FIXED] Selector v1 intraday compensation used clock ratios.** 1h/2h/4h rows +8%/+23%/+23% too long vs RTH session arithmetic. Corrected in v1.1; Daily/Weekly rows were already right.
2. **[Inherent, documented] Stub bars make any single ratio approximate.** The 1h row's "7 bars/day" includes a 30-min stub (15:30–16:00), 4h includes a 150-min second bar — so even corrected ratios are session averages. Expect residual 1-bar drift vs native charts; this is on top of the stepwise-series StDev approximation already documented.
3. **[Intentional] Two EMA structures coexist.** 8/21/50 (mean ladder) vs 8/13/21 (squeeze trend stack) — different jobs (§0). No action.
4. **[Intentional] 8/21 vs the 9/20 intraday convention.** Neighboring lengths are statistically indistinguishable (Grimes); keeping your 8/13/21 everywhere buys consistency at zero evidential cost.
5. **[Verified] All clock-span arithmetic** in the matrix computed programmatically (RTH 6.5h day, 5d week) — table values are exact to rounding.
6. **[Verified] Cross-doc consistency.** OMD suggested settings (weekly 6/13/2, intraday buffer 0.75), Addendum v2 chart specs, and Selector defaults now agree; the only prior disagreement was finding #1.
7. **[Boundary] Weekly rows on intraday charts are data-limited.** 1365-bar windows need ~105 RTH days of 30m bars — works only with max (180-day) charts; the Selector's warm-up masking handles the failure mode honestly (row shows "...").
8. **[Reminder] None of these lengths are optimized** — they're watched conventions (Schelling points), which is their actual value. Don't tune 21→23 chasing backtest ghosts; the regime logic and session hygiene matter more than the exact length.
