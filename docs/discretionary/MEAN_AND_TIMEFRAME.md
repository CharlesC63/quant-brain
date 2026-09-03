# Discretionary note — the operative mean and the timeframe question (2026-08-27)

Source: user's Cowork transcript from another machine (Operative Mean Detector v1, Timeframe Addendum v2, Squeeze Timeframe Selector v1.1, EMA matrix; not yet in this repo — see "to add") plus this session's synthesis. Discretionary use only; thresholds are provisional until S5 runs.

## The mean is a velocity readout, not a level
- Ladder: 8/10 EMA (power trend) → 21 EMA (normal trend) → 50 SMA (position trend) → none (chop). Which rung price rides tells you trend velocity; it does not predict bounces (Grimes: no MA length is statistically special).
- Test: pullback depth in ATR and bars since last 21-EMA touch. Power-trend trigger: 10 straight bars with lows above the 21 (IBD). Normal trend: pullbacks ≈ 2 ATR to the 21. Power trend: ≤ 1 ATR to the 8/10.
- Implication 1: the shift to the fast mean is late-cycle — strongest trend, most extended. Entries get shallower and smaller (Momo "long in the tooth" after 6 bars; Big 3 pullback-to-21 entries don't occur).
- Implication 2: exits move with the mean — first close below the 10 (Qullamaggie) or the 2-minute ATR(9×2.9) trail intraday; not "2 closes below the 21," which returns the run.
- Two EMA structures with different jobs: 8/21/50 = operative-mean ladder; 8/13/21 = Squeeze Ultra ideal filter. Do not conflate.

## Timeframe = job, not preference
| Job | Timeframe | Rule |
|---|---|---|
| Thesis | weekly filter, daily owns it | trend persistence evidence is strongest at multi-week horizons |
| Entry timing | 1–2 rungs below thesis: 195m (not 4h — uneven equity bars), 30m (only clean equity intraday aggregation) | RTH-only charts below daily |
| Execution | < 15m | mean = VWAP / anchored VWAP, not an EMA |
| Hold | ≈ 7–10 bars of the squeeze's timeframe | daily → 1–3 weeks; 195m → 2–4 days; 30m → intraday (0DTE, parked) |
| Options DTE | ≥ 3 × expected hold | **as taught (verified 2026-09-02, `domains/technical-systems/simpler/VERIFIED_CLAIMS.md` VC-1):** daily squeeze → JC: ≥ 30 days (long calls may go 60; debit/credit spreads 30 "no need to go further"), Horton: 30+ DTE; 4h → Horton 10–15+ DTE; 2h/1h/30m/15m → Horton 5–10+ DTE (JC on the 30m: "a few days to expiration"); 5m → 2–5+ DTE; QuantPivot-level index condors → JC: 2h/4h levels 0DTE, daily next-day, weekly end-of-week. Time stops: not profitable 25% into the option's life → cut; credit spreads out by Wednesday of expiry week / 3 DTE |

## Structure by timeframe
- Directional (long calls / debit spreads / shares): on the timeframe where the coil is; bet on expansion.
- Credit spreads / condors: strike from higher-timeframe structure (Put Wall, QP L2, weekly 21 EMA — > 1 expected move away); entry timed on the lower timeframe (sell into a lower-TF pullback or HIRO reversal); bet on containment.
- Fades: one timeframe below the thesis, only in positive gamma / chop; never in negative gamma.

## Velocity gauge (provisional)
`orHv5d/orHv20d` (ORATS) or ATR(5)/ATR(50) daily, plus bars since last 21 touch. High velocity → thesis up one timeframe, entries down one, mean = 8/10, smaller size. Low velocity → premium on the higher timeframe; scalps/fades only below.

## Textbook check (added 2026-08-27; cited by PDF page, printed page in parentheses)
- **The "mean" has a quantitative horizon, but only for mean-reverting series (Chan).** Regress Δy on y(t−1) for the deviation series (close − EMA21, or the histogram input) and read half-life = −log 2 / λ; λ ≥ 0 → the series is not reverting to that mean at that timeframe, do not fade it; λ ≈ 0 → too few round trips; a look-back "equal to a small multiple of the half-life is close to optimal" and removes a free parameter — so the 8/21/50 rung and the 20/21-bar squeeze length should be *set from* the measured half-life per name × timeframe, not assumed. The "≈ 7–10 bars" hold above is a claim the half-life tests directly. The same series is mean-reverting at one horizon and trending at another (TU: MR at 25/1, momentum at 250/25 while H = 0.44 and the variance ratio is silent), so the (look-back, hold) correlation grid on non-overlapping windows — not one Hurst — is what "timeframe = job" means numerically [Chan p.64–66, 154–155 (46–48, 136–137) → domains/strategy-design/books/chan-2013-algorithmic-trading.md]. Momentum (fires) and MR (fades) then take opposite risk rules: time/signal exits and no profit caps for the first, mean-capped profit and a stop beyond the in-sample worst drawdown for the second [Chan p.171, 200–202 (153, 182–184) → …chan-2013-algorithmic-trading.md].
- **Reading the ladder by eye is subjective TA (Aronson).** "Which rung price rides" and "pullback depth" are objective once written as a program; the *pattern reading* around them (power trend, "long in the tooth", sushi zone) is not, and belief in it is manufactured by the bias set — only cell A of the 2×2 (pattern present *and* bounce) gets counted, hindsight relabels the misses, and random sequences streak more than intuition expects (clustering illusion), so "a valid trend is a streak of sufficient length that it would be rare in a random process." Every rule here needs an endpoint (horizon, adverse move, or X-before-Y) to be falsifiable, and the mind handles at most three variables configurally — the velocity gauge below must be scored, not felt [Aronson p.58–61, 74, 82, 88–96, 98–101, 115–116 (42–45, 58, 66, 72–80, 82–85, 99–100) → domains/backtesting-and-validation/books/aronson-part1-ch01-04.md].
- **Realized vs implied is the velocity gauge's complement (Natenberg).** `orHv5d/orHv20d` (already listed) is his HV-trend reading; the missing half is `iv30d` (or VIX1D intraday) against the forecast for the hold's horizon — options are cheap or dear only *relative to the realized vol you forecast*, and the family follows: high velocity with implied still below forecast → long premium on the fast mean (backspread family); low velocity with implied above forecast → short premium on the slow mean (ratio-vertical family); coil into a catalyst with IV low but rising → calendar. Match the HV window to the hold (intraday → `orHv5d`/`orHv10d`; daily swing → `orHv20d`/`orFcst20d`; position → `orHv60d`+), and remember implied moves *less* than historical and lags it [Natenberg p.163, 176, 178 (153, 166, 168) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md] [Natenberg p.291, 299 (282, 290) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md]. His realized-vs-assumed check (count the bars that exceed the implied 1-SD; expect 1 in 3) is the intraday version of the gauge [Natenberg p.79–80 (67–68) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md].

## To add to the repo (from the other session's outputs)
`OptionsUltra_v10_2_RegimeDetector.ts`, `OperativeMeanDetector_v1.ts`, `SqueezeTimeframeSelector_v1_1.ts`, `Expected_Move_VIX1D.ts`, `VWAP_Sigma_Bands.ts`, `MAG7_Pressure.ts`, `SP/NASDAQ_Aggregate_TICK.ts`, `Manual_Gamma_Levels.ts`, `PriorDay_Overnight_Levels.ts`, `SectorMomentum_3_10_v4.ts`, the handoff/audit/addendum/matrix `.md` files → `sources/tos-suite/`. Note the Selector's corrected compensated lengths (1h 24 & 15/24/39; 2h 42 & 26/42/68; 4h 84 & 52/84/136 — 7/4/2 bars per RTH day).

## What S5 will settle
Pullback-depth thresholds for the 8↔21 switch; bars-to-target distribution by timeframe × velocity bucket; whether 195m/30m fires inside a daily power trend have higher hit rates than in a normal trend.
