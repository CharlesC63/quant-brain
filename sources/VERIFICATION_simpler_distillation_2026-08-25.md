# Verification of the Simpler Trading distillation (spec + course notes) — 2026-08-26

Scope: skeptical sample of 29 specific numeric/logical claims (16 from `domains/technical-systems/simpler/indicators/*.md`, 13 from `domains/technical-systems/simpler/courses/*.md` and `domains/technical-systems/simpler-spotgamma-course-notes.md`) checked against the primary sources in `/tmp/sx/ts/*.ts` and `/tmp/sx/courses/**` (PDF text via `pdftotext -layout`; image-only pages rendered with `pdftoppm` and read). Line numbers are 1-based lines of the `.ts` file; page numbers are PDF page numbers.

Verdicts: CONFIRMED = source says exactly this; PARTIAL = value correct but presentation/attribution misleading; CONTRADICTED = wrong value; NOT FOUND = could not locate.

## A. Indicator-spec claims

| # | Spec file · claim | Source location | Quote (≤15 words) | Verdict |
|---|---|---|---|---|
| A1 | `big3-squeeze.md` — Keltner factor 1.75, squeeze = BB_up − KC_up **strictly < 0**, single tier | `ST_Big3_SqueezeSTUDY.ts` L12–14 | `def nK_Mid1 = 1.75;` … `def sqz = BIG3SQUEEZE < 0;` | CONFIRMED |
| A2 | `big3-squeeze.md` — MACD 24/52/9 EMA; ATR stop (9, 2.4, EXPONENTIAL); zones ≤1.25 / ≤1.5 ATR(14); SP includes EMA8>SMA200, close>SMA200, SMA50 rising; SN lacks them | L15–24, L33, L41, L82–89, L103–105 | `ATRTrailingStop("atr period" = 9, "atr factor" = 2.4 …` / `SP = … EMA8 > SMA200 and close > SMA200 and isSlopingHigher` | CONFIRMED |
| A3 | `squeeze-ultra.md` — Length 13 intraday / 21 daily+; Bollinger **EMA** basis 2σ; Keltner SMA midline + EMA-smoothed TR × 1.0/1.5/2.0; tier test `<= 0` | `ST_SqueezeUltraSTUDY(1).ts` L27, L43–54 | `Length = if aP < AggregationPeriod.DAY then 13 else 21` / `UpperBand = MovingAverage(AverageType.EXPONENTIAL …` | CONFIRMED |
| A4 | `squeeze-ultra.md` — bear ideal adds `close <= SMA50`, bull ideal has no SMA50 test | L114–121 | `isBearish = EMA8 < EMA13 and EMA13 < EMA21 and close <= SMA50` | CONFIRMED |
| A5 | `true-momentum-score.md` — weights MA ±35 (10→35, ≥7→30, ≥5→20, ≥3→10, ≥1→5; no-200: ≥7→35, ≥5→25, ≥3→10), ATR ±5 (10, 3.1, EMA), MACD ±5, TO ±45 (=15+20+10), HLP ±20 (5+15); label bands ≥100 "Max Bull", ≥75 "Bull" | `ST_TrueMomentumScoreSTUDY.ts` L41–66, L73–74, L203–237, L545–547, L556–558, L567–580 | `if bullCount == 10 then 35` / `HLP_A … 5 … HLP_B … 15` / `totalScore >= 100 then "Max Bull: "` | CONFIRMED |
| A6 | `true-momentum-score.md` — MACD lengths intraday 34/55/55, daily 55/75/55, above-daily 21/55/34 | L79–98 | `fastLength_D = 55; slowLength_D = 75; macdLength_D = 55` | CONFIRMED |
| A7 | `hilo-elite.md` — primary K = 50 (intraday) / 99 (daily) / 50 (weekly+), D 3, slowing 3; cycle K/D = 55/55, 100/100, 35/50; ladder samples OS1 76.25 / OB1 29 (W), OS8 63 / OB8 50.4 (D), OS15 41 / OB15 74 (I) | `ST_HiLoEliteSTUDY.ts` L25–36, L75–188, L191–192, L576–580 | `P1 = 99;` (DAY block) / `KPeriod_XW = 35; DPeriod_XW = 50` / `OS1 = 76.25` | CONFIRMED |
| A8 | `ready-aim-fire.md` — stochastics (5,3), (8,5), (17,5) EMA-smoothed; /50.01 normalisation; OB/OS ±1.2; ProLength 28, ADX/TEMA displacement 14; dead-band 0.5·ATR(10) | `ST_Ready_Aim_Fire_ProSTUDY.ts` L12–13, L20–27 | `StochasticFull(KPeriod = 17, slowing_period = 5, averageType=averageType.EXPONENTIAL))) - 50) / 50.01` | CONFIRMED |
| A9 | `voodoo-lines.md` — φ = 1.61803 truncated; ladder p_n = bi + φ^(n−2)(ei−bi); pj=2 uses 0.61803; SPX anchor 6316.91 → 6609.67 | `ST_Micro_Voodoo_LinesSTUDY(1).ts` L25, L29–37 (decoder), L35, L74 | `if getSymbol() == "SPX" then 0006609670631691` → End = 660967·0.01, bg = 631691·0.01 | CONFIRMED (decoded by hand: cc=0, pj=0, End 6609.67, bg 6316.91; p3 = 6790.60 matches table) |
| A10 | `darvas-quantpivots-multicross.md` — QuantPivots averagingPeriod 30, year/quarter 10, H2/L2 = ±1.0 SD, default analysisPeriod WEEK | `ST_QuantPivotsSTUDY.ts` L8–11, L17, L32–34 | `input averagingPeriod = 30;` `input H2L2_StandardDeviations = 1.0;` | CONFIRMED |
| A11 | `trend-rotation.md` — "Reg" = EMA3 − EMA10 of HTF close (six slots, default 10m…1m); "SD" = (Value − SMA200(Value)) / StDev200(Value) | `ST_Trend_Rotation_RegSTUDY.ts` L9–11, L16–21, L35; `ST_Trend_Rotation_SDSTUDY.ts` L9–11, L40–44, L69 | `input standardDeviationLength = 200;` / `ZValue = (value - valueAve)/ValueSD` | CONFIRMED |
| A12 | `momentum-continuation-reversal.md` — BB(20, 2σ, SMA) touch within `signalWindow` = 5 bars, `volume > SMA50(volume)`, MACD(12,26,9) hist ≥ 0 (≤ 0 for sell); volume filter auto-off when `VWAP()` is NaN | `ST_MomentumContinuationSTUDY(1).ts` L15, L20–34 | `buy = PH <= signalWindow and (if useVolumeFixed then volume > VA else yes) and Diff >= 0` | CONFIRMED |
| A13 | `vscore-volume-suite.md` — VScore/Bands EOD anchor `startDateYyyyMmDd = 20200323`; helper `V()` is a 34-bar range-weighted close, **not volume** | `ST_VScore_EndOfDaySTUDY.ts` L13, L16; `ST_VScoreBands_EndOfDaySTUDY.ts` L9 | `SCRIPT V{INPUT S=CLOSE;INPUT LE=34;DEF PV=MAX(HIGH-LOW,ABSVALUE(CLOSE-CLOSE[1]))…` | CONFIRMED |
| A14 | `true-momentum.md` — full L1/L2/HTF preset table (17 rows) and the Scan's 30m/5m L2 transposition (chart 45/40 vs scan 40/45) | `ST_TrueMomentumSTUDY.ts` L21–88; `ST_TrueMomentum_ScanSTUDY.ts` L45–46, L54–55 | chart: `L1 = 33; L2 = 45;` (30m) — scan: `L1 = 33; L2 = 40;` | CONFIRMED |
| A15 | `htf-helpers-layup.md` / `key-time-markers-ivpercent.md` — HTF Keltner Length 21, factor 1.5, HOUR, EMA mid + SMA(TR); KeyTimeMarkers 0945 EST labelled "8:45" … 1600 "Close" | `ST_HTF_KeltnerChannels_090822STUDY.ts` L8–13; `ST_KeyTimeMarkersSTUDY.ts` L7–26 | `input ATRMultiplier1 = 1.5;` / `input time_EST_01 = 0945; input label_01 = "8:45";` | CONFIRMED |
| A16 | `squeeze-stats-ultra.md` / `squeeze-ultra.md` §7 — Stats Ultra uses the built-in `TTM_Squeeze(...).SqueezeAlert == 0` for the selected tier and EMA-basis Bollinger vs default Keltner for explicit deltas; Multi-Squeeze Ultra ideal uses `>= 0`/`<= 0` boundary form | `ST_SqueezeStatsUltraSTUDY(1).ts` L31–38; `ST_MultiSqueezeUltraSTUDY(1).ts` L76–80 | `inSqueeze = TTM_Squeeze(…).SqueezeAlert == 0;` / `isIdealBull = … BolKelDeltaH >= 0 and BolKelDeltaM <= 0` | CONFIRMED |

## B. Course-note claims

| # | Note file · claim | Source location | Quote (≤15 words) | Verdict |
|---|---|---|---|---|
| B1 | `simpler-spotgamma-course-notes.md` §A — index exit checklist: ⅓ at 1.5 ATR, ⅓ at 2.5 ATR **or** 1.618 fib (first), hold last third | "Sat Feb 28 2026 Squeeze Ultra-2.pdf" p67 (cited p57–67) | "Exit 1/3 at 1.5 ATR … Exit 1/3 at 2.5 ATR or 1.618 Fib extension whichever comes first." | CONFIRMED |
| B2 | same — SPX daily 10-yr MID stats 2/27/26: count 37, long 27, short 10, avg length 5, current 20, rising 6, run 7, longest 17, move 2.02% = $138.77, biggest 11.4% = $784.14 | Ultra deck p68 (image, rendered) | "Squeeze Count: 37 Fired Long: 27 Fired Short: 10 … Ave Post Squeeze Move: 2.02% = $138.77" | CONFIRMED |
| B3 | `big3-signals-and-squeeze-masterclass.md` — 33 A+ trades, 27 W / 6 L, 82%, avg win +60%, avg loss −33% | "Big 3 Squeeze Master Class 1.pdf" p3–4 | "33 'A+' Trades - 27 wins - 6 losses - 82% win rate - Avg win = +60% - Avg loss = -33%" | CONFIRMED |
| B4 | `weekly-wires.md` — GTC buy-back at 80% of max profit, "2.00 x .20 = .40" | "JC Weekly Wires - March 2022 - Class Slides.pdf" p125 | "immediately place a GTC order to buy it back at 80% of max profit … 2.00 x .20 = .40" | CONFIRMED |
| B5 | `weekly-wires.md` — 5% trailing NLV stop: 100K → 95K Monday; 109K → $103,550 | same deck p59–60 | "Your 5% stop on Monday is 95K" / "109K x .05% = $5450 or $103,550" | CONFIRMED (source has a ".05%" typo; note added to the distillation) |
| B6 | `small-account-growth.md` — 15% from-peak NLV kill-switch, $20,000 → $17,000, go flat 24 h | "Feb 8 2025 Small Lot.pdf" p56 (image) | "I trail a 15% 'from peak' stop loss … down to $17,000. No questions asked. Go flat and wait 24 hours." | CONFIRMED |
| B7 | `sandbox-strategy.md` — SPX weekly, 1,084 periods: Close>H2 9.8%, Close<L2 7.5%, inside H1/L1 58.2%, inside H2/L2 82.7%, Close>H1 24.6%, Close<L1 17.2% (+ raw counts 416/267/176/106/395/186/156/81/631/897) | "Sandbox Strategy Class Slides.pdf" p40 (image) | "Weekly Periods Analyzed: 1,084 … Close > H2: 106 : 9.8% … Total Closes Inside H2/L2: 897 : 82.7%" | CONFIRMED |
| B8 | `sandbox-strategy.md` — default credit-spread target 40% of credit ($4.00 → buy back $2.40); live 3.25 credit → 1.95 exit | slides p81; chat log line 870 (9/23/2023 4:28 PM JC) | "Default target for credit spreads is 40% of the credit received. Sell it at $4.00 … $2.40" | CONFIRMED |
| B9 | `volume-breakout-system.md` — tick sizes CL/GC/YM 377, NQ 377/754, GC 754, ES 1594, ZB 754/1594 (slides: 1594) | "…VOLUME BREAKOUT SYSTEM - Joe Rokop v2.pdf" p28; "Volume Breakout System - Slides.pdf" p26 | "CL = 377 … NQ = 377 / 754 … ES = 1594 … ZB = 754 / 1594" | CONFIRMED |
| B10 | `volume-breakout-system.md` §2.5 — control thresholds table pairing 377/754/1594-tick rows with $TICK ±600/±800/±1000 | FLOOR p47 | Market Delta: "For a 377 Tick Chart … +/- 200 … 754 … +/- 400 … 1594 … +/- 1000"; $TICK: "+/- 600 = Moderate … +/- 800 = Higher … +/- 1000 = Strong" (no chart-size pairing) | PARTIAL — values right, but the row layout implied $TICK thresholds scale with tick-chart size; source lists them as an independent ladder. Corrected. |
| B11 | `henry-butterfly.md` — 495/500/510 call fly for ~$0.38 credit, max loss $462, max profit $5.38 | "Bonus Butterflies - July 2022.pdf" p26 (image, order ticket) | "buy the $495 call instead of the $490 call … Max loss … $462. Max profit … $5.38"; ticket "-.38 … CREDIT" | CONFIRMED |
| B12 | `austin-mentorship-q4-2022.md` — Kelly = 0.6 − 0.4/2 = 40% "!!"; Monte Carlo 40% → 25/25 ruined at ~4 trades; 8% → 19/25 ruined at trade 34; 1% → 0/25, +118%, streak 8 | "Mathematics of Position Sizing.pdf" p8 (text), p9, p10, p6 (images) | "K % = 0.6 - [1-0.6]/2 = 0.4 - 40% account risk/trade !!" / "Ruined 25 of 25 Iterations … Ave Trades at Ruin: 4.0" | CONFIRMED |
| B13 | `quick-hits.md` — Sept 2022 exit at 60% of credit (4.50 × .6 = 2.70) `[QHS p45, p120]`; p181 "40%" = profit fraction; noon-to-noon IC target 80% of credit `[p190]`; `simpler-spotgamma-course-notes.md` §D ATR stop modified/9/2.9/long/EXPONENTIAL `[SGB p32]`, 2m alt factor 3.4 `[p38]` | "Quick Hits Strategy Class .pdf" p45, p120, p181, p190; "Spot Gamma - Bootcamp.pdf" p32, p38 | "take your credit received and multiply by .6 (4.50 x .6 = 2.70)" / "Standard target is 80% of the credit received." / dialog "modified · 9 · 2.9 · long · EXPONENTIAL" | CONFIRMED |

## C. Tally and accuracy

- 29 claims sampled: **28 CONFIRMED, 1 PARTIAL (B10), 0 CONTRADICTED, 0 NOT FOUND.**
- Numeric accuracy: 29/29 values match the source (100%). Presentation/attribution accuracy: 28/29 (96.6%).
- Page citations checked (Ultra p67/68, MC p3–4, WW p59–60/p125, SAG p56, Sandbox p40/p81, FLOOR p28/p47, BF p26, MPS p6/8/9/10, QHS p45/120/181/190, SGB p32/38) all resolve to the claimed page. Note: naive `pdftotext | awk '/\f/'` page counting drifts on decks with image-only pages; direct `-f/-l` extraction was used to confirm.
- Second-order claims spot-checked and found correct: TrueMomentum Scan L2 transposition (A14); Squeeze Ultra vs Big 3 boundary form (`<= 0` vs `< 0`); VScore "no volume" headline (A13); Alternate-vs-main Voodoo swing degrees (decoded SPX row).

## D. Systemic checks

**(a) Verbatim thinkscript in the specs (license).** `grep -nE '^\s*(plot|def|rec|input|declare) \w+\s*=|AddLabel\(|AddCloud\(|DefineGlobalColor\(|SetPaintingStrategy\(|AssignValueColor\('` over `indicators/*.md`, `courses/*.md` and `simpler-spotgamma-course-notes.md` returns **zero** statement-level matches. Only one fenced code block exists (`voodoo-lines.md` §3.1) and it is pseudo-code for the packed-constant decoder (Python-style, not thinkscript). The lone quoted statement is `plot c = close;` in `courses/triple-squeeze-pro.md` §2d describing a blank placeholder file — trivial, not proprietary logic. All other mentions of `plot`/`AddLabel` are prose about platform functions. **No corrective action needed.**

**(b) Formulas without source attribution.** Every one of the 27 spec files carries a `Source:`/`Sources` header in its first four lines naming the exact `.ts` file(s), header revision and author; multi-file specs (`darvas-quantpivots-multicross.md`, `htf-helpers-layup.md`, `vscore-volume-suite.md`, `trend-rotation.md`, `squeeze-rotation.md`, `momentum-continuation-reversal.md`) are sectioned per file. **No spec cites source line numbers** — attribution is at file granularity throughout. Given that the specs deliberately avoid reproducing code, file-level attribution plus the clean-room caveat is acceptable; the tables in §A above supply line anchors for the sampled claims should a reviewer want them. Course notes use bracketed page/time cites (`[ULTRA p67]`, `[CHAT 4:28 PM]`) consistently; all sampled cites resolved.

## E. Corrections applied

| file | old text | new text |
|---|---|---|
| `domains/technical-systems/simpler/courses/volume-breakout-system.md` §2.5 | 3-column table `Chart | Sierra Market Delta | TOS $TICK` with rows `377-tick … ±600 moderate`, `754-tick … ±800 higher`, `1594-tick … ±1000 strong` | Split into two tables: Market Delta thresholds by chart (377 → ±200, 754 → ±400, 1594 → ±1000) and an independent $TICK ladder (±600 moderate, ±800 higher, ±1000 strong), with a sentence stating the $TICK ladder is not keyed to chart size |
| `domains/technical-systems/simpler/courses/weekly-wires.md` §5 | `Trail: Thursday NLV 109K → stop 109K × 0.95 = $103,550; if hit Friday` | same plus `(slide literally reads "109K x .05% = $5450 or $103,550" — a source typo for 5%)` — records the silent normalisation |

No CONTRADICTED claims were found, so no numeric values were changed.

## F. Residual caveats for the reader (not errors)

- `darvas-quantpivots-multicross.md` §B9 already flags that `Average(up, 30)`/`StDev(up, 30)` may evaluate on chart bars rather than analysis-period bars; unverifiable without the platform. Left as an open question.
- Squeeze Ultra deck page cites in `simpler-spotgamma-course-notes.md` use ranges (`p57–67`); the exit checklist is on p67 exactly.
- The Sandbox chat log is named `…10132023.txt` but 1,402 of 1,422 lines are from 2023-09-23; the note's header documents this, so `[CHAT 4:28 PM]` is unambiguous.
