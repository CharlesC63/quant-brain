# tos-suite — studies and research from the other Cowork session (received 2026-08-27)

Files: `OptionsUltra_v10_2_RegimeDetector.ts`, `OperativeMeanDetector_v1.ts`, `SqueezeTimeframeSelector_v1.ts` / `_v1_1.ts` (use v1_1 — corrected 7/4/2 bars-per-RTH-day lengths), `Expected_Move_VIX1D.ts`, `VWAP_Sigma_Bands.ts`, `MAG7_Pressure.ts`; research: `Operative_Mean_Research_and_Design_Plan.md`, `Operative_Mean_Timeframes_Addendum.md`, `Timeframe_Selection_Addendum_v2.md`, `Squeeze_Timeframe_Selector_Design_Plan.md`, `EMA_Matrix_and_Audit.md`, `ThinkScript_Audit_Report.md`, audit scripts. Not received: SP/NASDAQ Aggregate TICK, Manual Gamma Levels, PriorDay/Overnight Levels, SectorMomentum v2–v4.

## Why Regime Detector v10.2 is not the regime engine (operator: "not great")
What it is: a SPY-only, daily-chart, 5-state classifier — BULL QUIET / BULL VOLATILE / NEUTRAL-CHOP / BEAR / CRISIS — from (i) trend = SPY vs 200-SMA plus a 10-bar Kaufman efficiency ratio ≥ 0.30 and KAMA slope ±0.20%, (ii) vol = VIX 252-day percentile with absolute floors (19 elevated / 27 crisis) and hysteresis, (iii) VIX/VIX3M > 1.05 backwardation → crisis, (iv) a VRP label; 3-bar confirmation.
Structural gaps versus what the playbook needs (`docs/REGIME_PLAYBOOK.md §1, §11`):
1. **No dealer-gamma axis** — the single most decision-relevant regime input (spot vs Zero Gamma / Vol Trigger, 0DTE GEX sign) is absent, so it cannot distinguish a pinned range from a trending one at the same VIX.
2. **Index-only** — nothing per stock (Hedge Wall, stock squeeze state, IV/HV), so it can't route single-name trades.
3. **No phase axis** — squeeze-on vs fired vs chop is the axis that selects between Simpler systems; v10.2 has "chop" only as the absence of trend.
4. **No calendar** — earnings, OPEX, FOMC/CPI, VIX expiration vetoes are missing.
5. **Trend measure is noisy and slow** — a 10-bar efficiency ratio flickers; the 3-bar confirm lags; 200-SMA is a 9-month object for a swing/0DTE trader.
6. **Five states cannot route 23 systems** — the playbook needs 13 environments; v10.2's "NEUTRAL" collapses positive-gamma range, post-crush, pre-earnings and OPEX into one bucket.
7. **Backwardation → crisis** is right but binary; VIX 27 + 90th percentile is a rare gate, so "BULL VOLATILE" will absorb most stress days.
What survives: the VIX-floor-plus-percentile idea, the VIX/VIX3M ratio, the VRP label, the KAMA seeding fix and the daily-chart guard — reused as inputs in `REGIME_PLAYBOOK §11.1` rather than as the classifier. Replacement path: `REGIME_PLAYBOOK §11` (v0, ⟨synthesis⟩) → S4 validation → textbook regime methods (Tsay Markov-switching on realized vol; AFML CUSUM/structural breaks; Kaufman trend/vol chapters) once ingested.

## 0DTE tool layer
`Expected_Move_VIX1D.ts`: EM = day-open × VIX1D/100 × √(1/252); VIX1D is built in business time so √252 is methodology-consistent (√365 rails would be 1.204× narrower); anchor at the open, never re-anchor. `VWAP_Sigma_Bands.ts`: running variance identity, day/week/month; the sub-15m mean. `MAG7_Pressure.ts`: z-scored 10-bar ROC composite (equal or cap-weighted) or synthetic tick −7..+7, EMA-5 smoothed, $TIKND label. Usage and thresholds: `docs/ZERO_DTE_PLAYBOOK.md §4`.
