# S5 — Timeframe × velocity: which timeframe carries the directional edge, and where the mean sits
Status: PRE-REGISTERED — **parked 2026-09-04:** needs the minute lake the data freeze does not fund (QDP §7); the daily/weekly arm's entry (ideal-squeeze fires) has no measured directional edge (S1b-v2), so claim (A) would compare zeros; `iv30d/orFcst20d` in §3 is not in the lake · Registered: 2026-08-27 · Owner: operator · Trial budget: the TF × velocity grid is ONE trial

## 1. Claim
(A) For ideal-squeeze fires, expectancy per trade (in ATR of the fire timeframe) rises monotonically with timeframe (30m < 195m < daily < weekly) after costs. (B) In "power-trend" days (10 straight daily lows above the 21 EMA), pullbacks end at the 8/10 EMA (median depth ≤ 1 ATR-14) and lower-timeframe fires in trend direction have a higher hit rate than in normal-trend days. (C) Bars-to-target (1.5 ATR) on the fire timeframe has a median in [5, 10] bars regardless of timeframe.

## 2. Event definition
Fires per `indicators/squeeze-ultra.md` on 30m (RTH-only), 195m, daily, weekly; universe as S1; earnings excluded. Velocity label per day: ATR(5)/ATR(50) tercile and power-trend flag (IBD rule). Mean-rung label: 8 / 21 / 50 / none from pullback depth.

## 3. Features frozen
Timeframe, velocity tercile, power flag, mean rung, direction vs daily EMA stack, S2 gamma regime, `iv30d/orFcst20d`.

## 4. Outcomes
Expectancy and hit rate to 1.5/2.5 ATR with −1 ATR stop; bars-to-target; pullback depth distribution by mean rung; all with bootstrap CIs.

## 5. Hurdle
(A) monotone ordering with non-overlapping CIs between adjacent timeframes at least once; (B) median pullback ≤ 1.0 ATR in power days vs ≥ 1.5 in normal days, CI-separated; (C) median bars-to-target inside [5,10] for ≥ 3 of 4 timeframes. Placeholders — operator sets.

## 6. Data & code
Massive 1-min (aggregate to 30m/195m RTH) and daily/weekly, 2020→ for intraday, 2010→ daily; `squeeze_ultra.py` with the compensated-length caveat from the Selector (7/4/2 bars per RTH day).

## 7. What would kill it
195m aggregation mismatch with ToS bars (validate against ToS screenshots); intraday results driven by 2020–2021; power-trend flag too rare (< 5% of days) to estimate.

## 8. Holdout
Intraday 2020–2023 train / 2024 validate / 2025→ once; daily/weekly 2010–2021 / 2022–2024 / 2025→.
Added 2026-08-27: folds purged by date on the stacked event table (the label span is the fire timeframe's 1.5-ATR-or-stop horizon; multi-timeframe fires on the same name in the same week are near-duplicates, not independent observations) and embargoed ≥ 1 label horizon per timeframe; the expectancy ordering in (A) and the hit-rate contrast in (B) are scored on detrended returns of the traded series (the 30m/195m/daily/weekly fires are all long-biased on a drifting index, and the drift term scales with the holding period — which alone would produce the claimed monotone ordering) [AFML p.87–90 (60–63), p.131–136 (104–109) → domains/backtesting-and-validation/books/afml-part1-ch01-10.md; Aronson p.39–44 (23–28) → domains/backtesting-and-validation/books/aronson-part1-ch01-04.md]. Chan's non-overlapping (look-back, hold) correlation grid per timeframe is the cheap pre-test for (A): the positive cells say where the edge sits before any fire is scored [Chan 2013 p.152–155 (134–137) → domains/strategy-design/books/chan-2013-algorithmic-trading.md].
