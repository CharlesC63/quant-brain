# Simpler Trading Systems Atlas

Synthesized 2026-08-26 from 27 clean-room indicator specs (`indicators/`), 18 course-note files (`courses/`), `../simpler-spotgamma-course-notes.md` (cited `[SG-notes §x]`), `sources/squeeze-intel/analysis/REPORT.md` (`[SI-REPORT §x]`) and `sources/orats/DASHBOARD_INDICATOR_CATALOG.md` (`[ORATS-CAT §x]`). Every row carries its pointer. Tone is deliberately skeptical: nothing here has been validated out of sample by the vendor; §5 flags every number, §8 is the plan to test them.

---

## 1. Map of the ecosystem

| System | Instructor (coder) | Core indicator(s) | Timeframes | Asset | Options structure taught | Claims to detect | Src |
|---|---|---|---|---|---|---|---|
| Squeeze Ultra | John Carter (Lorna St. George) | ST_SqueezeUltra: BB(EMA,2σ) vs KC(SMA basis, EMA-TR) ×1.0/1.5/2.0, L=13 intraday/21 daily+; TTM histogram; "ideal" gate; Multi-Squeeze/Histogram Ultra strips; Stats Ultra; Sushi 8/13/21 zone | D, 1h, 2h, 78m, W (195m never appears) | SPX/NDX, mega-caps | ≥30-DTE slightly-ITM delta-70 calls; delta-40/20 CDS; ATM PCS 30 DTE | Mid-tier compression with rising 8/13/21 stack ("ideal") precedes clean expansion; 1–2 ideals/yr/name | [indicators/squeeze-ultra.md §1,3] [SG-notes §A] |
| Big 3 (2022 Signals → 2024 B3 Squeeze) | Taylor Horton | BB(20,2σ) inside KC(20, ×1.75); MACD 24/52/9; EMA 5/8/21/34 + SMA 50/200; ATR stop 9×2.4; 15-vs-15 score; ±3 ATR target lines | W/3D/2D/D/4h swing; 1h/30m/15m/5m day | US equities/ETFs/index options | delta-70 calls; ATM PCS/CCS; call flies; DTE by TF | A+ = all 15 conditions in a squeeze → fire direction "70%+" | [indicators/big3-squeeze.md §1–3] [courses/big3-signals-and-squeeze-masterclass.md §1–2,6] |
| True Momentum Pro | Sam Shames | TM oscillator = EMA-RSI of next-higher-TF close + signal EMA; TM Score (±110); HiLo Elite; Sam Cloud (EMA20/SMA50); IV percentile; ATR stop 10×3.1 | 16-row TF→HTF map; "most powerful 5m/15m/60m/4h/D/W" | SPY/SPX, QQQ, 46 stocks, 30 sectors, bonds, commodities | delta-70 calls 45 or 21 DTE; debit D50–70/D30–20; credit spreads/flies when neutral | HTF momentum engaged/fresh/exhausted; score ≥75 pullback buys | [indicators/true-momentum.md §1–3] [indicators/true-momentum-score.md §3] [courses/true-momentum-pro.md §2,6] |
| HiLo Elite | Sam Shames | Full stochastic K=50/99/50, EMA 3/3 vs 15 up-rungs + 15 down-rungs + 15 ROC/jump triggers; cycle stoch 55/100/35 | same as TM | same | same | "Thrust" state flips in ranges; Strong (≥2 triggers), Slingshot, Confirmed | [indicators/hilo-elite.md §1,3] [courses/true-momentum-pro.md §2g] |
| Triple Squeeze Pro | Carter (Eric Purdy) | 10-symbol Squeeze Pro board (SMA20/2σ vs SMA-TR KC 1.0/1.5/2.0); HTF Keltner 5-EMA ×1.5 DAY; Layup Channels 8/3/34 | W, D, 30m, 10m | stock + sector ETF + index | ATM PCS + OTM CDS combo, 1–8 DTE; flies at levels | Stock+sector+index squeezing together = institutional support | [indicators/triple-squeeze-pro.md §1,3] [courses/triple-squeeze-pro.md §2,6] |
| Squeeze Rotation / Trend Rotation Reg & SD | Eric Purdy | Six-TF TTM histogram (L=20) / EMA3−EMA10 / 200-bar z-score; cross + turn arrows; price bars coloured by 4-5-6/6 agreement | 1/2/3/4/5/10m; 5–60m; 30m–2D | SPX, ES, NQ | 0DTE SPX verticals | Momentum turning first on fast TFs then "rotating" up | [indicators/squeeze-rotation.md §1,3] [indicators/trend-rotation.md §1,3] [courses/quick-hits.md §2] |
| Quick Hits / Sandbox / QuantPivots | Carter (Purdy) | HTF EMAs (5×D, 8×15m, 21×30m, 50×60m) with 0.75%/1% bands; rotations; QuantPivots H1/H2/L1/L2 (30-period mean excursion ±1 SD, asymmetric) | 1m/5m/30m; QP W/M/D/2h/4h | SPX 0DTE/1DTE, NDX ICs, ES/NQ | ATM/ITM $10–25-wide credit spreads; ICs at H2/L2 or EM; last-hour flies | Snap-back to key MAs at 0.75–1% extension; fade the crowd at H2/L2 with a QH turn | [indicators/darvas-quantpivots-multicross.md §B] [courses/quick-hits.md §2–3] [courses/sandbox-strategy.md §2–3] |
| Voodoo Lines (classic / Micro / Alt) | David Starr (Carter, Gambell) | Hard-coded per-symbol swing → φ ladder p1..p6, 0.382/0.618 "treelines", snow/sky subdivisions; 28 symbols | "degrees", not TFs; micros ≤15m | SPX/NDX/ES/NQ/RUT + ~21 stocks | 0DTE SPX PCS, flies/unbalanced flies at lines, delta-70 ITM | Price "finds" fixed levels; fire > tree > snow > sky | [indicators/voodoo-lines.md §0,3] [courses/voodoo-lines.md A1–A2] |
| Monster Momo | Carter (Purdy) | Momentum Continuation (BB20 upper touch ≤5 bars + vol > SMA50 + MACD12/26/9 hist ≥0); Momentum Reversal (first close above high of 21-bar-low bar) | D→30m swing; 15m/2m/1m day | optionable stocks ≥$20, ≥1M shares/day, ≥$1B cap (JC prefers <10M shares/day); SPX/ES 0DTE | ATM calls 1–5 wks, roll after a double; 0DTE credit spreads in the fib pocket | Momentum regime that "ignores the lines"; exhaustion arrow | [indicators/momentum-continuation-reversal.md §1,3] [courses/monster-momentum.md §2,7] |
| RAF Pro / Top Hat / Darvas | Starr / Purdy | RAF: stochs 5/3, 8/5, 17/5 (EMA), Fisher of 17/5, TEMA28 ±½ATR10, ADX turn; Top Hat: KC(EMA20, SMA-TR ×2.5) pierced on D+W+M; Darvas 2+2 boxes | D (RAF); D with W/M (Top Hat) | stocks/ETFs | context only | Staged reversal (Ready/Aim/Fire); multi-TF exhaustion; box breaks | [indicators/ready-aim-fire.md §1,3] [indicators/top-hat.md §1,3] [indicators/darvas-quantpivots-multicross.md §A] |
| Volume Breakout / Strike Zone | Joe Rokop | Tick-bar VWAP, EMA 10/50, CCI ±200/225/250, HVA nodes, Market Delta/$TICK, Golden Key point tables | 377/754/1594-trade bars | CL, ES, NQ, YM, GC, ZB, RTY | none (futures) | VWAP-magnet rebound; runaway breakout 2 pts beyond HOD/LOD | [courses/volume-breakout-system.md §2–3] [courses/small-account-futures.md §2–4] |
| Weekly Wires | Carter | QuantPivots W/M/Q + 21 EMA trend; 5% trailing NLV stop; weekly wire-out | D/2h chart of W levels | indexes, AAPL/NVDA/TSLA | ATM PCS/CCS 15–30 DTE at L1/H1; ICs; quarterly flies | 2.5%/wk income selling ATM verticals at "machine" levels | [courses/weekly-wires.md §0,2–5] |
| Layup (2015) / Layup Channels | Carter | Channel% = Donchian position over 21d & 252d (78m: 21/105 bars); intraday vol % by time-of-day | D + 78m | single stocks | ITM delta ~0.77 calls 20–40 DTE | Breakouts at ≥90% of channel on >100% volume pace | [courses/layup-strategies.md §2–3] [indicators/htf-helpers-layup.md §D–E] |
| VScore / VWAP suite | Raghee Horner (Purdy, St. George) | VScore = z of close vs anchored mean weighted by V() (a 34-bar range-weighted price, **not volume**); VWAPMax (real VWAP + EMA3 cross); "Institutional Sweep"; volume-pace labels | intraday (05:00/07:00 ET anchors); daily from fixed dates | SPX/NDX/futures | none | Pre-market VScore extreme breaches; sweeps; "Trendalorian" | [indicators/vscore-volume-suite.md §0,A–I] |
| SpotGamma-as-taught | Henry Gambell / Doug Pless | Call/Put/Hedge Wall, Vol Trigger, Key Gamma Strike, HIRO; ATR stop 9×2.9 on 2m; key-time markers | 1m/2m/3m/5m ES; daily levels | SPX/ES, mega-caps | 0DTE SPX verticals (deep-ITM PCS), unbalanced flies for credit | Dealer-hedging S/R; real-time HIRO overrides overnight level bias | [SG-notes §B,D] [courses/options-flow-secrets.md §2–3] |
| Squeeze Intel | Carter's agent stack ("Pug") | Nightly scan: daily squeeze compression + walls/GEX + flow + IV/HV + earnings + RS → grade A+…F | D (+195m display rows) | 117 tickers over 21 issues | long calls (default); call debit spreads (deep dives); ≤$2,500 budget | Graded squeeze picks with a "dealer map" | [SI-REPORT §0–3] [SG-notes §C] |

---

## 2. Shared primitives — exact parameter sets per system

**2a. Moving-average stacks**

| System | Stack / gate | Src |
|---|---|---|
| Squeeze Ultra ideal | EMA8>13>21 and EMA13, EMA21 rising; bear side adds close ≤ SMA50 (asymmetric) | [indicators/squeeze-ultra.md §3] |
| Sushi zone | 8/13/21 EMAs ("purple wall o' death / green wall o' cash") | [courses/scanner-watchlist-building.md §3] |
| Big 3 code | EMA 5/8/21/34 (55 defined, unused) + SMA 50/200; lower-pane SP adds EMA8>SMA200, close>SMA200, SMA50 rising; upper-pane SP omits them (score can differ by 1) | [indicators/big3-squeeze.md §3,7] [indicators/big3-aplus-signals.md §3] |
| Big 3 2022 class | 5>8>21>34>55>89 + ADX>20/DMI | [courses/big3-signals-and-squeeze-masterclass.md §2a] |
| Carter generic | 8/21/34/55/89 (+144/200); checklist stack 8>21>34>55; gate "> 55 MA" on p.2 vs "> 34" on p.5 ⚠ | [courses/scanner-watchlist-building.md §2,12] |
| True Momentum Score | EMA10>EMA20 (2 pts), EMA10>SMA50 (3), EMA20>SMA50 (3), SMA50>SMA200 (2) | [indicators/true-momentum-score.md §3.1] |
| Rokop | EMA 10/50 on tick bars (60-min chartbook uses 8/34) | [courses/small-account-futures.md §2b,12] |
| Quick Hits HTF imports | 8@15m, 21@30m, 50@60m, 5@Daily | [courses/quick-hits.md §2] |
| MultiCross | EMA 5/21 on a higher aggregation | [indicators/darvas-quantpivots-multicross.md §C] |
| Shames TWIM / Neil Yeager | 21/50/200 EMA; 9 EMA + VWAP | [courses/austin-mentorship-q4-2022.md §2d–e] |

**2b. Bollinger vs Keltner (squeeze definitions and envelopes)**

| Where | Bollinger | Keltner | Test / role | Src |
|---|---|---|---|---|
| TTM / Squeeze Pro (Triple Squeeze Pro code; classic `TTM_Squeeze(20,1.5,2.0,1.0)`) | SMA20, 2σ | SMA20 + SMA20(TR) × 1.0/1.5/2.0 | BB_up − KC_up ≤ 0 → tier 3/2/1 | [indicators/triple-squeeze-pro.md §3] [courses/triple-squeeze-pro.md §2a] |
| Squeeze Ultra (single + multi) | EMA_L, 2σ, L=13/21 | SMA_L + EMA_L(TR) × 1.0/1.5/2.0 | Δ_k ≤ 0; ideal needs tier exactly 2 | [indicators/squeeze-ultra.md §3] [indicators/multi-squeeze-ultra.md §3] |
| Stats Ultra | (a) built-in TTM_Squeeze(L, nK, 2.0) for selected tier; (b) EMA-BB vs SMA-KC with **SMA**(TR) for Low/High rows | three definitions coexist | [indicators/squeeze-stats-ultra.md §3] |
| Big 3 | SMA20, 2σ | SMA20 + SMA20(TR) × **1.75** | strict `<` (MTF strip uses `≤`) | [indicators/big3-squeeze.md §3] [indicators/big3-squeeze-mtf.md §3] |
| Momentum Continuation | SMA20, 2σ (touch within 5 bars) | none | | [indicators/momentum-continuation-reversal.md §3] |
| Taylor 2022 envelope | — | len 21, EMA basis, TR SIMPLE, ×1.0 = entry zone, ×2.0 = target; 2024 ×3.0 target | | [courses/big3-signals-and-squeeze-masterclass.md §2a,2c] |
| Big 3 Targets code | — | EMA21 ± 3.0 × ATR(14, Wilder); zone test uses SMA14(TR) (two ATRs in one family) | | [indicators/big3-targets-and-ma-lines.md §3] |
| Ultra "normal range" | — | KC(1.5, 21, EMA) = ±1.5 ATR; 2.5 ATR "stretch" | | [SG-notes §A] |
| Triple Squeeze HTF Keltner | — | class: 5 EMA × 1.5 (EMA-smoothed TR) DAY; bonus file: EMA21 + SMA21(TR) × 1.5 HOUR ⚠ | | [courses/triple-squeeze-pro.md §2b,12] [indicators/htf-helpers-layup.md §B] |
| Top Hat | — | EMA20 + SMA20(TR) × 2.5 on D, W, M all pierced | | [indicators/top-hat.md §3] |
| Quick Hits / Sandbox | — | hourly ×3.0 on 21 EMA; daily ×3.0 if VIX>25 else ×2.0; Sandbox ×2.0 | | [courses/quick-hits.md §2,12] [courses/sandbox-strategy.md §2] |
| JC checklist | — | "2 or 3 standard deviation Keltner channels" (misnomer: ATR multiples) | | [courses/scanner-watchlist-building.md §12] |
| Small Lot exits | — | exit at 1 and 2 ATR from daily 21 EMA | | [courses/small-account-growth.md §4] |

**2c. TTM momentum histogram.** `hist = LinReg_L(close − ½·[½·(Highest_L(high)+Lowest_L(low)) + EMA_L(close)])`, L=13/21 (Ultra), 20 (Rotation, Pro). Colours cyan/blue/yellow/red by sign × slope; "flat" buckets as falling (Ultra) or yellow (Multi-Histogram) ⚠. [indicators/multi-histogram-ultra.md §3] [indicators/squeeze-rotation.md §3.1–3.2]

**2d. MACD variants**

| Lengths | Used by | Src |
|---|---|---|
| 12/26/9 EMA | Momentum Continuation gate; JC chart default | [indicators/momentum-continuation-reversal.md §3] [courses/monster-momentum.md §2.1] |
| 24/52/9 EMA | Big 3 momentum (sign + slope) | [indicators/big3-squeeze.md §3] |
| 3/10 EMA line (no signal); SD = 200-bar z-score of it | Trend Rotation Reg/SD; class calls it "3/10/16" ⚠; small-lot chart MACDTwoLines 3/16/9 | [indicators/trend-rotation.md §3] [courses/quick-hits.md §2] [courses/small-account-growth.md §2c] |
| 34/55/55 intraday; 55/75/55 daily; 21/55/34 above-daily | True Momentum Score (±5 pts); class shows only 55/75/55 | [indicators/true-momentum-score.md §3.3] [courses/true-momentum-pro.md §2h] |

**2e. Stochastic ladders.** HiLo primary: K=50 intraday and weekly+, 99 daily; slowing 3; D 3 (EMA); cycle line K/D = 55/55, 100/100, 35/50; 15 cross-above rungs (41–76) and 15 cross-below rungs (25–74) per regime plus 15 ROC/jump triggers with constants like 94.329 and 1.405 — full tables in the spec, reproduced verbatim in TM Score. RAF: 5/3, 8/5, 17/5 EMA-smoothed, normalised to ±1, Fisher-transformed 17/5. [indicators/hilo-elite.md §2–3] [indicators/true-momentum-score.md §3.5] [indicators/ready-aim-fire.md §3]

**2f. ATR trailing stops (all "modified" trail, EMA average)**

| Period × factor | Owner / use | Src |
|---|---|---|
| 9 × 2.9 | Gambell primary (2m; 1m early warning, 3m confirm); MTTU; Triple Squeeze bonus file; credited to Chris Brecher | [SG-notes §D] [courses/triple-squeeze-pro.md §2d] [courses/voodoo-lines.md A2.3] |
| 9 × 3.4 / 9 × 2.4 | Gambell lenient (5m, 2m alt) / aggressive (1m) | [courses/voodoo-lines.md A2.3] |
| 9 × 2.4 | Big 3 code (condition 15 and stack) | [indicators/big3-squeeze.md §2] |
| 10 × 3.1 | True Momentum / TM Score ATR light (±5 pts) | [indicators/true-momentum.md §3.4] |
| 5 × 3.5 | Allison 15-min setup chart | [courses/small-account-growth.md §2d] |
| Modified TR | `HiLo = min(H−L, 1.5×SMA_n(H−L))`; `HRef/LRef` gap terms halved; `TR_mod = max(HiLo, HRef, LRef)`; stop = EMA_n(TR_mod)×k; ratchets, **flips on the close** vs the prior bar's stop; alerts one bar late. Taught sets: 9×2.9 (Gambell, 2m ES/SPX), 9×2.4 (Big 3), 10×3.1 (True Momentum) — one algorithm | [indicators/hg-atr-trailing-stops.md §A] [SG-notes §D] |

**2g. QuantPivots.** up_p = 100·(H_{p−1} − O_{p−1})/C_{p−1}, down_p likewise; aveUp = SMA_N(up), SD_N; H1 = O_p(1+aveUp/100), H2 = O_p(1+(aveUp+SD)/100); L1/L2 mirrored; N = 30 (10 for ≥ quarter — code default and JC's p43 dialog agree); levels fixed for the period. [indicators/darvas-quantpivots-multicross.md §B2–B3] [courses/sandbox-strategy.md §2]

**2h. Volume pace.** IntradayVolAvg: cumulative volume since 09:30 vs the mean at the same time-of-day over all loaded days (8-hour chain; breaks with extended hours) [indicators/vscore-volume-suite.md §H]; 2015 Layup version 15-day, alert at 100% [courses/layup-strategies.md §2]; Momo gate volume > SMA50 [indicators/momentum-continuation-reversal.md §3]; RH labels 30-day avg, ≥200% "unusual" [indicators/vscore-volume-suite.md §I].

**2i. HTF aggregation.** Every `close(period=HTF)` series shows the *completed* HTF bar's value on all its sub-bars historically and repaints intrabar on the forming bar; honest replicas shift by one HTF bar (`atBarClose` in Multi MA is the only study that does this natively). True Momentum's 16-row TF→HTF map and Multi-Squeeze's six slots depend on it. [indicators/multi-squeeze-ultra.md §3,5] [indicators/sam-cloud-multi-ma.md §3] [indicators/true-momentum.md §2,5]

---

## 3. The Squeeze, precisely

| Variant | Bands (basis, len, σ / TR, mult) | "On" test | Direction source | Premium state | Fire | Exit (taught) | Src |
|---|---|---|---|---|---|---|---|
| TTM / Squeeze Pro | SMA20 2σ / SMA20(TR) ×1.0 (High, orange), 1.5 (Mid, red), 2.0 (Low, black/gray) | BB_up − KC_up ≤ 0 per tier | histogram sign at fire | none; "3–5 red dots before positioning" | first bar out of any tier | 8–10 bars (rule of thumb) | [indicators/triple-squeeze-pro.md §3] [courses/quick-hits.md §3] [courses/true-momentum-pro.md §2d] |
| Squeeze Ultra | EMA_L 2σ / EMA_L(TR) on SMA_L midline, L=13/21, ×1.0/1.5/2.0 | Δ_k ≤ 0, tightest tier wins | histogram + EMA stack | **Ideal** = tier == 2 (Δ_1.5 ≤ 0 **and** Δ_1.0 > 0) and EMA8>13>21 with 13/21 rising (bear: <, both falling, close ≤ SMA50); tier 3 is *not* ideal | "High/Mid Squeeze Fired" alerts fire on any tier change (incl. tightening); only "Low fired" is a true release; `isSqueezeOver` = tier 0 | scale ⅓ at 1.5 ATR, ⅓ at 2.5 ATR or 1.618 ext, rest on Early In/Out; final exit after 2 bars of histogram colour change | [indicators/squeeze-ultra.md §3–4] [SG-notes §A] |
| Big 3 | SMA20 2σ / SMA20(TR) ×1.75 (single tier) | BB_up − KC_up < 0 | MACD 24/52/9 sign+slope | **A+** = sqz and B3Score = ±15 (class: "±12" ⚠); **ENTRY** = A+ and (close−EMA21)/SMA14(TR) ≤ 1.25 or 1.5 (one-sided); **Slingshot** = sqz, all 14 trend/structure tests, MACD hist on wrong side but turning | sqz → false | +3 ATR line (2024) / +2 ATR (2022); stop = lose white dot and close below 21 EMA | [indicators/big3-squeeze.md §3] [indicators/big3-slingshot-signals.md §3] [courses/big3-signals-and-squeeze-masterclass.md §2c,4,13] |
| Triple Squeeze | Pro bands per symbol × 10 rows | each row's tier | none (no histogram) | "triple" = stock + sector ETF + index rows red; "triple +" undefined | per row | 5-EMA + 1.5 ATR daily band first target | [indicators/triple-squeeze-pro.md §3,9] [courses/triple-squeeze-pro.md §2a,4] |
| Squeeze Rotation | none — histogram only (L=20 per slot) | n/a | zero-cross and turn (trough at [1], threshold on current value) | "rotation" = 4/5/6 of 6 slots rising | n/a | opposing arrow / 40–60% of credit | [indicators/squeeze-rotation.md §3] [courses/quick-hits.md §4] |
| Stats Ultra (measurement) | mixed (see §2b) | built-in alert plot | HistAboveBelowZero or HistRisingFalling at fire bar | — | `fired` = ¬in ∧ in[1]; run ends at first histogram inflection; move = |close[1]−last in-squeeze close| | — | [indicators/squeeze-stats-ultra.md §3] |

**Three unrelated "slingshots."** Big 3 = pullback inside a squeeze with MACD turning [indicators/big3-slingshot-signals.md §1]; HiLo = a thrust flip within 2 bars of the opposite trigger while SlowD is outside 40–60 [indicators/hilo-elite.md §3.5]; Shames TWIM = an untriggered squeeze that rolls over and fires the other way [courses/austin-mentorship-q4-2022.md §7a].

**Mapping to Squeeze Intel fields** [SI-REPORT §0–2]: `sqz_d.compression` is 2 on all 274 scanner rows → the engine publishes only mid-tier daily squeezes (consistent with Ultra "ideal" or Pro Mid); `compress` is the continuous BB/KC ratio (lower = deeper; +0.3–0.5 pts per 0.1 after controls); `sqz_w`, `sqz_m` are weekly/monthly tier levels (monthly −0.4 pt/level, weekly ≈ 0); grade bands A+ 14, A 9–12, B+ 5–8, B 1–4, C −2..0, D −4..−3, F = override (earnings ≤ 2 days → F 17/17). The score's dominant driver is `pc_vol` (put/call volume, ρ −0.48), not compression; a hidden relative-strength input remains. `source="195m"` rows exist although 195m appears nowhere in the Ultra deck [SG-notes §F].

---

## 4. Decision rules as taught (⚠ = contradiction)

**Entry anchor**

| Rule | Owner | Src |
|---|---|---|
| Buy the 21 EMA "launching pad"; no entry ≥ 2 ATR above it; entries "as close to the DAILY 21 EMA as possible" | Horton | [courses/big3-signals-and-squeeze-masterclass.md §3] [courses/austin-mentorship-q4-2022.md §2b] |
| Buy pullbacks into the 8/13/21 zone with GTC ladders; "best candidates never reach the 21" ⚠ | Carter (Ultra) | [SG-notes §A] |
| Accumulate at the daily 5 EMA — "very rare that we get a chance to enter at the 21" ⚠ | Carter (Triple Squeeze) | [courses/triple-squeeze-pro.md §2b,3] |
| Score ≥ 95 → 10 EMA ± 0.33 ATR; 75–94 → 20 EMA ± 0.45 ATR (ATR length unstated) | Shames | [indicators/true-momentum-score.md §4] [courses/true-momentum-pro.md §3] |
| QP level (L1/H1/L2/H2) + QH turn on the 20-min rotation; "fading, never chasing" on 5m | Carter (Sandbox) | [courses/sandbox-strategy.md §3] |
| Snap: ≥ 0.75–1% from 8×15m / 21×30m EMA + 1m dots + 5m arrow; rollover at the 21×30m | Carter (Quick Hits) | [courses/quick-hits.md §3] |
| GBTS: grey bars on 30m into 8/21 EMA or 50–61.8% pocket while daily is in MOMO; "early to MOMO" (1–2 bars) | Carter (Momo) | [courses/monster-momentum.md §3.1] |
| Channel% ≥ 90 (21d & 252d) + intraday vol > 100% pace; squeeze optional | Carter 2015 | [courses/layup-strategies.md §3] |
| VWAP rebound: EMA10>50, both > VWAP, CCI < −200, limit at VWAP; runaway: stop 2 pts beyond HOD/LOD, range < 30 ES pts | Rokop | [courses/small-account-futures.md §3] |
| Level first, then 1m→2m→3m ATR(9,2.9) shifts; against the line at a key time | Gambell / Starr | [courses/voodoo-lines.md A3] |
| Real-time HIRO overrides the overnight wall bias | Pless / Gambell | [SG-notes §B] |

**Exit / target ladder**

| Rule | Owner | Src |
|---|---|---|
| ⚠ Keltner target ×2.0 (2022) → "+2–3 ATR" → ×3.0 lines (2024) | Horton | [courses/big3-signals-and-squeeze-masterclass.md §12] |
| ⚠ 1.5 ATR then 2.5 ATR / 1.618 ext (Ultra) vs 1 & 2 ATR (Small Lot) vs Carter's *stop* "outside the 2 ATR band" — Taylor's target is Carter's stop | Carter | [SG-notes §A] [courses/small-account-growth.md §4] [courses/sandbox-strategy.md §5] |
| ⚠ Credit-spread buy-back: 60% of credit (QH Sep-22, worded "40% target") → 30% before 10 CT / 50% OTM (Jan-23) → 40% default (Sandbox) → 80% of max profit (Weekly Wires slides, Horton) vs 70% (WW workbook) vs half at ~50% (Gambell) vs 70–80% (Ashmore) | Carter / Horton / Gambell | [courses/quick-hits.md §4,12] [courses/sandbox-strategy.md §4] [courses/weekly-wires.md §4,12] [courses/austin-mentorship-q4-2022.md §4] |
| ⚠ Iron condor: 80% of credit (noon-to-noon) vs 50% (Sandbox, Jan-23) vs "40%" (EOD IC) | Carter | [courses/quick-hits.md §3–4,12] [courses/sandbox-strategy.md §4] |
| ⚠ Debit spread: 70% of width (WW, Voodoo) vs 50% of width (Small Lot) vs journal ×1.4 | Carter | [courses/weekly-wires.md §4] [courses/voodoo-lines.md A4] [courses/small-account-growth.md §4] |
| Momentum exits: 2 bars of histogram colour change (Ultra); red arrow + grey bars + 8 EMA flattening (Momo); opposing rotation arrow / DBAD 20X cross (QH); EMA cross or 3 pts behind EMA50 (Rokop) | various | [SG-notes §A] [courses/monster-momentum.md §4] [courses/quick-hits.md §4] [courses/small-account-futures.md §4] |
| Time stops: Wednesday of expiry week / 3 DTE (WW); not profitable 25% into option life → cut; $2 adverse on a $10-wide → 30-min timer; 25-min $TICK fade | Carter | [courses/weekly-wires.md §4] [courses/quick-hits.md §4] [courses/austin-mentorship-q4-2022.md §4] |
| Trailing portfolio stop: 5% of Monday NLV, recomputed daily (WW) ⚠ vs 15% from peak (Small Lot) | Carter | [courses/weekly-wires.md §5] [courses/small-account-growth.md §4] |

**Sizing**

| Rule | Owner | Src |
|---|---|---|
| ⚠ Default 5% per trade "and bigger"; 15–20% on exceptional setups; ≤ 20% at risk; ≤ 8 positions | Carter plan / Austin | [courses/options-flow-secrets.md §5] [courses/austin-mentorship-q4-2022.md §5] |
| ⚠ Start 2%, work up to 5% by adding | Carter checklist 2026 | [courses/scanner-watchlist-building.md §2] |
| ⚠ "Don't risk more than 2%" | MTTU | [SG-notes §D] |
| 2–5% NLV; 1 unit = NLV/100; scaled bets on A+ | Shames | [courses/true-momentum-pro.md §5] |
| ⚠ 1 contract per $10K (QH/Sandbox) vs 1 per $20K (Austin); $10 wide small / $25 wide large | Carter | [courses/quick-hits.md §5] [courses/austin-mentorship-q4-2022.md §5] |
| 1%/25%…25% tiers with no mapping; 5–15% "aggressive" | Horton | [courses/big3-signals-and-squeeze-masterclass.md §5] [courses/austin-mentorship-q4-2022.md §5] |
| Purdy math: 5% is ruin-free only above ~63% win at 1:1; Kelly (40% at W=60%, R=2) ruins 25/25 | Purdy | [courses/austin-mentorship-q4-2022.md §5] |
| $500–800 avg, ≤ $1,500, ≤ 10% of a $10K account on day 1 | Rokop | [courses/small-account-futures.md §5] |

**Options structure and DTE**

| Rule | Owner | Src |
|---|---|---|
| Daily 30+ DTE; 4h 10–15+; 2h–15m 5–10+; 5m 2–5 DTE; delta ~70 singles; ATM short strike for credits; no IV condition | Horton | [courses/big3-signals-and-squeeze-masterclass.md §6] |
| Daily squeeze: ≥ 30 days out slightly-ITM calls ("gift of time… ok to go out to 60 days"); OTM CDS Δ40/Δ20 and ATM PCS 30 days out, "no need to go further"; 2018 "old way" was Δ70 15 days out; 30-min chart spreads "a few days to expiration"; QP-level condors 2h/4h → 0DTE, daily → next day, weekly → end of week | Carter | [VERIFIED_CLAIMS.md VC-1] [courses/quick-hits.md §4] [courses/sandbox-strategy.md §3] |
| ≥ 30 DTE ITM calls (to 60); CDS delta 40/20; ATM PCS 30 DTE; no naked directionals without a squeeze | Carter (Ultra) | [SG-notes §A] |
| delta-70 at 45 or 21 DTE; credit D50 short / D10–20 long; debit D60–70 / D20–30, 10–28 DTE; credit spreads "best house edge" when vol falling | Shames | [courses/true-momentum-pro.md §6] [courses/austin-mentorship-q4-2022.md §6] |
| ATM PCS + OTM CDS combo, "3 ATM PCS ≈ 1 ATM call"; 1–8 DTE | Carter (Triple) | [courses/triple-squeeze-pro.md §6] |
| Ratio → capped fly, ~50 DTE, always net credit, never > 3 shorts per long, never in a rising-IV series | Gambell | [courses/henry-butterfly.md §2] |
| ATM credit 15–30 DTE at L1/H1; quarterly-expiry flies ~0.5% risk | Carter (WW) | [courses/weekly-wires.md §3,6] |
| Pay 20–30% of width for debit spreads; reject 2-SD condors ("risk 20 to make 1") ⚠ vs risk gauge rungs 2–3 (1-SD/2-SD credits) | Carter | [courses/small-account-growth.md §6] [courses/options-flow-secrets.md §6] |
| IV filter: IV percentile > 69 red / < 29 green (252-day) — the only coded IV rule; "IV%" label elsewhere is IV *rank* ⚠ | Shames / MTTU | [indicators/iv-percentile.md §3,7] [indicators/key-time-markers-ivpercent.md §B] |

**Time of day (CT)**

| Rule | Owner | Src |
|---|---|---|
| ⚠ Key times 8:45, 9:20, 9:40, 10:30, 2:20, 2:40, close (Carter/Purdy study; PDF shows 15:59 vs 16:00) vs Gambell's 9:00, 9:30, 10:30, 12:00, 12:30, 2:00, 2:30 — only 10:30 shared | Carter / Gambell | [indicators/key-time-markers-ivpercent.md §A] [courses/voodoo-lines.md A12] |
| ⚠ QH windows: three versions (Sep-22: ATM credits 8:30–10:30; Jan-23: 8:30–9:30 pure directional, 9:30–1:30 spreads; J24 checklist) | Carter | [courses/quick-hits.md §3] |
| First 2 hours + last 90 minutes; 0DTE calls only 8:30–10:30, 1DTE after | Carter | [courses/austin-mentorship-q4-2022.md §3] [courses/voodoo-lines.md A3] |
| Reduce 50% at 11:15–13:00, rarely new trades; ~85% closed by EOD | Rokop | [courses/volume-breakout-system.md §4] |
| SPX premium-selling zone 10:00–13:00; London fix 10:00 / Euro close 10:30 reversal | Carter (Momo) | [courses/monster-momentum.md §3.2] |
| Skip CPI/PPI/Fed days for overnight ICs; witching weeks defensive | Carter / Shames | [courses/quick-hits.md §3] [courses/true-momentum-pro.md §5] |

**Other structural contradictions.** ADX < 20 required for *sells* in the 2022 cheat sheet vs ADX > 20 = "strong trend" either way [courses/big3-signals-and-squeeze-masterclass.md §12]; 2022 Big 3 requires the timeframe above, 2024 is single-TF [ibid.]; Layup 2015 buys channel highs and calls mid-channel squeezes fizzles, Sandbox 2023 sells calls at H2 and says squeezes between H1/L1 are good [courses/layup-strategies.md §12] [courses/sandbox-strategy.md §12]; Momo holds through 3-ATR extension while Ultra scales out at 2.5 [courses/monster-momentum.md §12]; Ultra excludes the tightest tier while Lorna says "a squeeze is still a squeeze" and an attendee says high compression fires counter-trend [courses/scanner-watchlist-building.md §12].

---

## 5. Claimed statistics

Flags: **U** self-reported/unverifiable · **T** in-sample tool output (reproducible only with the tool) · **A** arithmetic/internal inconsistency · **I** implausible as a steady state · **P** partially reconciled by independent analysis · **D** definitional.

| Claim | Value | Source | Flag |
|---|---|---|---|
| Markets chop 80% / trend 20% | 80/20 | [courses/big3-signals-and-squeeze-masterclass.md §8] [courses/weekly-wires.md §8] [SG-notes §A] | U ("chop" undefined) |
| Win rate "with the right criteria" | "70%+ … very achievable" | [courses/big3-signals-and-squeeze-masterclass.md §1] | U |
| Master-class record | 33 A+ trades, 27W/6L (82%), avg +60% / −33% | [courses/big3-signals-and-squeeze-masterclass.md §8] | U, I (implied +43%/trade) |
| Account growth | +75% ($24K on $32K) in 10–12 weeks | [ibid. §5] | U |
| Compounding sheet | 5%/wk → $198.3M in 5 yrs | [ibid. §5] | I |
| Squeeze duration rule | "8–10 bars on any timeframe" | [ibid. §4] [courses/true-momentum-pro.md §2d] [courses/quick-hits.md §8] | contradicted by T below |
| Stats Ultra, SPX daily 10-yr, Mid | count 37, long 27, short 10, avg length 5, avg run 7, longest 17, avg move 2.02%, biggest 11.4% | [SG-notes §A] [indicators/squeeze-stats-ultra.md §7] | T (history-length dependent, unsigned move) |
| Stats, SPX daily Sep-22 | Low 57/38/5 bars/1.54%; Mid 38/16/6/1.9% | [courses/quick-hits.md §8] | T |
| Stats, VRT / TSLA | 41 sq, 19L/22S, run 5, 5.35%/26.21%; 32 sq, 19L/13S, 12.53%/57.86% | [courses/small-account-growth.md §8] | T |
| Ideal scarcity | TSLA 1 in 8 months; MSFT 1/yr | [SG-notes §A] | U, testable — S1b-v2 F3 (`ideal_in_run`) gives 19,849 events on ≈ 1,100 liquid names over 5.5 years after a 20-bar lockout ≈ 3 per name-year; the per-name count is readable from `s1b2_events` (2026-09-04) |
| QP containment SPX weekly (1,084 wks) | Close>H2 9.8%, <L2 7.5%, inside H2/L2 82.7% | [courses/sandbox-strategy.md §8] | T |
| QP SPX daily (1,299) / monthly (281) / quarterly (87) / yearly (22) | inside H2/L2 81.2% / 89% / 85.1% / 59.1% | [ibid.] | T (windows undated) |
| "7% chance of being right"; L2 holds 93%, H1 76.3% (AAPL) | 7% / 93% / 76.3% | [courses/weekly-wires.md §8] | T, rhetorical |
| Weekly Wires "real world" month | +4.1, −1.5, +3.55, +3.9% = 10.98%/mo | [courses/weekly-wires.md §8] | U (n=4) |
| Growth targets | 120%/yr = "2.3%/wk" | [courses/options-flow-secrets.md §5] | A ((1.023)^52 ≈ 226%) |
| "1% a day = 1200% a year" | vs own sheet 1,103% | [courses/quick-hits.md §12] | A |
| Rokop alert book | $10K → $312,292 (3,023%) in 166 days; 99 up/67 down; avg +$4,583/−$2,240; second slide $290,648 | [courses/small-account-futures.md §8] | U, A (two totals; on margin) |
| Rokop win plan | 65% planned; YM example "+$4,500" computes to $1,125 | [courses/volume-breakout-system.md §8] | U, A |
| Voodoo Masters | ">60% win rate", 1–5% risk | [courses/voodoo-lines.md B5] | U |
| Million-dollar screenshots | TSLA 2014 $1,017,923; SPX 1/24/22 $1,362,220; GOOGL $1,362,200 | [courses/monster-momentum.md §8] [courses/weekly-wires.md §8] [courses/austin-mentorship-q4-2022.md §8] | U |
| Expected-move containment | 70% inside; > 2×EM ≈ 6% | [courses/quick-hits.md §8] | plausible, testable |
| "So goes the index, so goes 85% of stocks" | 85% | [courses/quick-hits.md §8] | U |
| Allison 15-min ORB | "profitable over four years"; one trade 302% on risk | [courses/small-account-growth.md §8] | U |
| Purdy zero-RoR sizing table | e.g. 60% win / 2R → 2.0% | [courses/austin-mentorship-q4-2022.md §5] | 25 simulations, ±0.5% noise |
| Squeeze accuracy | "approximately 70%+" (attendee) | [courses/scanner-watchlist-building.md §8] | U |
| Squeeze Intel stock legs | 24 legs, 75% win, mean +3.31%, median +2.0%; A 64.7% vs B+ 100% | [SI-REPORT §3] | P (count/wins reconcile; fills are next-day limits 3.8% below close) |
| Squeeze Intel option legs | 64 legs, 53.1% win, +7.0%, PF 1.93; long calls 55.6% vs CDS 40%; Jul −$6.6K | [SI-REPORT §3] | P (look-ahead: conditions on pullback fill) |
| Squeeze Intel level validation | 3/274 walls broken at publication; cwall/pwall = SpotGamma Equity Hub | [SI-REPORT §4] | P |

---

## 6. Repaint & look-ahead register

| Indicator | Class | Detail | Honest backtest must | Src |
|---|---|---|---|---|
| Squeeze Ultra (single) | clean | `[1]` offsets only; intrabar drift of tier/histogram/label; warm-up 50 | evaluate at bar close; count first-bar edges | [indicators/squeeze-ultra.md §5] |
| Multi-Squeeze Ultra / Multi-Histogram Ultra / Big 3 MTF / MultiCross / HTF EMA-Keltner-% label | HTF leakage | completed-HTF values painted on sub-bars; forming bar flickers; no plots (labels only) | shift each slot by one HTF bar; ignore intrabar 🔼 | [indicators/multi-squeeze-ultra.md §5] [indicators/multi-histogram-ultra.md §5] [indicators/big3-squeeze-mtf.md §5] [indicators/darvas-quantpivots-multicross.md §C5] [indicators/htf-helpers-layup.md §A5] |
| Squeeze Stats Ultra | whole-chart aggregates | TotalSum/HighestAll = look-ahead when read historically; latches path-dependent; $ at current close | recompute running stats as-of each bar; pick one squeeze definition | [indicators/squeeze-stats-ultra.md §5] |
| Triple Squeeze Pro | clean | cross-symbol NaN misalignment ($DJT hours) | align sessions | [indicators/triple-squeeze-pro.md §5] |
| Big 3 Squeeze / A+ / Slingshot / Labels | clean | intrabar; arrows are levels; ATR stop recursive | count edges; 200-bar warm-up | [indicators/big3-squeeze.md §5] [indicators/big3-aplus-signals.md §5] |
| Big 3 Targets / MA Lines; Multi MA right-edge line | display-only future refs | `[-n]`, HighestAll broadcast last value | use EMA21 ± 3·ATR14 per bar; Multi MA `atBarClose` only | [indicators/big3-targets-and-ma-lines.md §5] [indicators/sam-cloud-multi-ma.md §5] |
| True Momentum / TM Score | HTF leakage + path dependence | TM/Sig are HTF-bar series (up to 45 score pts move until HTF close); `trendDir`, trap, divergence latches; startBar gate; divergence 5 bars late; class admits "repainting scenarios" | resample HTF, shift 1 bar; ≥ 500-bar warm-up; verify HTF-vs-chart semantics against the Scan | [indicators/true-momentum.md §5] [indicators/true-momentum-score.md §5] [courses/true-momentum-pro.md §3] |
| True Momentum Scan | clean on own aggregation | partial HTF bar if run intraday; duplicate strong+confirmed signals | run at HTF close; de-duplicate | [indicators/true-momentum-scan.md §5] |
| HiLo Elite | clean, path-dependent | thrust/strong/sticky latches from bar 1; SlowD_X needs hundreds of bars; labels not backtestable, scan "Strong" ≠ chart "Strong" | use Scan events; long warm-up | [indicators/hilo-elite.md §4–5] |
| Momentum Continuation / Reversal | clean (single-TF); MTF labels leak | first ≤ 5 bars spuriously satisfy window; MR true one-shot; MTF has no plots | drop warm-up; MTF via resample+shift | [indicators/momentum-continuation-reversal.md §5] |
| RAF Pro | clean | SC/f recursive with ~10-bar memory; MajorBuy one bar after extreme | none beyond bar-close | [indicators/ready-aim-fire.md §5] |
| Squeeze / Trend Rotation Signals | HTF leakage (worst case) | arrows gated to first sub-bar of the HTF bar are drawn up to (HTF/chart − 1) bars *before* the HTF close that produced them; Alert branch omits gate; SD warm-up NaN = "falling" | delay arrows to HTF close; measure P&L delta (spec H3) | [indicators/squeeze-rotation.md §5] [indicators/trend-rotation.md §5] |
| Top Hat | HTF leakage | W/M channels use final-period ATR/EMA; scan is single-TF | closed prior periods only | [indicators/top-hat.md §5] |
| Darvas | explicit future reference | backward extensions read the *next* breakout via forward fold; fractal arrows need 7 forward bars | ignore extensions; confirm arrows +7 | [indicators/darvas-quantpivots-multicross.md §A5] |
| QuantPivots | clean (levels knowable at period open; stats lagged) | projections use in-progress period; engine grid semantics unverified; StDev pop/sample | verify on-platform; treat SD as population | [indicators/darvas-quantpivots-multicross.md §B5,B9] |
| Layup Channels / Channel% | clean | prior-bar Donchian; % > 100 possible | none | [indicators/htf-helpers-layup.md §D5,E4] |
| Voodoo Lines | republication repaint | every Data Revision replaces the hand-entered table for all history; window flips 1 bar late; tick-size dependent | version tables by revision date; test post-revision bars only | [indicators/voodoo-lines.md §5] [courses/voodoo-lines.md A12] |
| VScore EOD / Bands | loaded-history dependent | anchor silently = first bar if start date not loaded; exact-date anchor can never fire | load past anchor; use ≥ match | [indicators/vscore-volume-suite.md §B5,D4] |
| VSCORE Signals | clean | rising-edge on live close (intrabar appear/vanish) | bar close | [indicators/vscore-volume-suite.md §C5] |
| Institutional Sweep | explicit future ref when `confirmation_bars=2` | reads `[-1]` | keep conf = 1 | [indicators/vscore-volume-suite.md §E5] |
| VWAPMax | clean condition; cosmetic future arrows | arrow y uses 7 forward bars; `[-1]` blank | ignore arrow price | [indicators/vscore-volume-suite.md §G5] |
| VProfile | developing values | not reproducible exactly from OHLCV | use own volume-at-price | [indicators/vscore-volume-suite.md §F4–F5] |
| IntradayVolAvg / RH labels / IV labels / Key Time Markers | clean | breaks with extended hours; vendor IV restatement; 251/252 divisor | RTH only; vendor-stable IV | [indicators/vscore-volume-suite.md §H5] [indicators/iv-percentile.md §5] [indicators/key-time-markers-ivpercent.md §A5,B5] |
| Squeeze Intel picks | selection look-ahead | published results condition on a next-session limit fill 3.8% below close and drop runners; 2 restatements | fill-rate model; forward returns from publication close | [SI-REPORT §3] |

---

## 7. Reproducibility matrix

| Indicator | Python from spec | TrendSpider | ORATS-expressible | Needs SpotGamma | Note |
|---|---|---|---|---|---|
| Squeeze Ultra + Multi | yes | yes (Keltner ATR smoothing = EMA) | no band fields; nearest `orHv5d/orHv90d` low or `clsHvXern20d_ratioTo50dAvg` | no | verify StDev pop/sample; built-in TTM histogram replaced by explicit formula [indicators/squeeze-ultra.md §6] [ORATS-CAT §1,4] |
| Squeeze Stats Ultra | partial | no cumulative primitive (use Strategy Tester) | — | no | headline definition rests on undisclosed built-in bands [indicators/squeeze-stats-ultra.md §6,9] |
| Triple Squeeze Pro | yes | multi-symbol scanner only | — | no | add breadth count [indicators/triple-squeeze-pro.md §6] |
| Big 3 family | yes | yes (modified ATR stop approximated) | DTE/delta via strikes chain; expected move vs ±3 ATR | walls as partial-profit points (writer's mapping) | [indicators/big3-squeeze.md §6] [courses/big3-signals-and-squeeze-masterclass.md §10] |
| True Momentum / Score / Scan | yes — **needs the full ladder** (90 stochastic constants + 15 ROC thresholds + TO thresholds) | custom script (EMA-smoothed stoch, HTF reference) | `ivPct1y/ivRank1y` replace IV label; delta-70 at 45/21 DTE from strikes | walls as "Level" in L.M.T. | class thresholds (65/35, override 10) differ from chart study (69/31, 8) ⚠ [indicators/true-momentum-score.md §6] [courses/true-momentum-pro.md §10,12] |
| HiLo Elite | yes — full ladder required; choose scan zero-range rule | custom script | — | no | chart vs scan "Strong" differ [indicators/hilo-elite.md §6] |
| Momentum Continuation / Reversal | yes | yes (HOLB reclaim scripted) | earnings/IV-crush flags; expected move for 10–1 CT window | HIRO as volume proxy on indexes | proxy for the undisclosed Momo internals [indicators/momentum-continuation-reversal.md §6] [courses/monster-momentum.md §10] |
| RAF Pro | yes | custom (Fisher, SC counter) | — | no | [indicators/ready-aim-fire.md §6] |
| Squeeze / Trend Rotation | yes | yes with alignment caveat | — | no | [indicators/squeeze-rotation.md §6] |
| QuantPivots | partial (engine semantics unverified) | yes | asymmetric levels vs `impliedEarningsMove`/straddle EM | walls confluence | [indicators/darvas-quantpivots-multicross.md §B6] [courses/sandbox-strategy.md §10] |
| Darvas / MultiCross / HTF helpers / Layup Channels | yes | yes | — | no | [indicators/darvas-quantpivots-multicross.md §A6] [indicators/htf-helpers-layup.md §F] |
| Top Hat | yes | yes | — | no | [indicators/top-hat.md §6] |
| Voodoo Lines | ladder yes; **anchors no** — hand-anchored tables per revision, 28 symbols; editorial swing selection ("nothing systematic") | levels only | — | no | [indicators/voodoo-lines.md §6] [courses/voodoo-lines.md A13] |
| VScore suite | yes (V() trivial); VProfile no | anchored VWAP is volume-weighted, not V() | — | no | [indicators/vscore-volume-suite.md §J] |
| Sam Cloud / Multi MA / IV labels / Key Times | yes | yes (IV: no) | IV rank & percentile as separate fields | no | [indicators/sam-cloud-multi-ma.md §6] [indicators/iv-percentile.md §6] |
| Rokop VWAP system | yes with tick-aggregated data | partial (no tick bars/delta) | — | HIRO ≈ Market Delta on ES only | [courses/small-account-futures.md §10] |
| Squeeze Intel engine | no (score partly reverse-engineered, R² 0.74; hidden RS input) | — | `pc_vol`, `iv_hv`, `wksNextErn`, `slope` all native | walls, GEX, gamma_flip = SpotGamma | [SI-REPORT §2,6] [ORATS-CAT §1] |
| ATR flip stop (Gambell 9×2.9) / chandelier label | yes | script (TrendSpider's ATR stop is the chandelier, not the flip) | — | no | close-flip vs stop-order fill is a declared S3 convention [indicators/hg-atr-trailing-stops.md §A5] |
| PDH/PDL/PDC · SwingLevelsPRO · 2Y−FFR label | yes / yes with a 100-bar confirmation lag / FRED | native / script / no | — | no | SwingLevelsPRO stamps the pivot 100 bars before it is knowable [indicators/levels-and-macro-labels.md §B5] |
| Cumulative / Comparative $TICK | **no** — needs exchange tick and A/D series (ToS-only); lake proxy = per-minute up-minus-down count | chart only | — | no | proxy must be labelled as such [indicators/cumulative-tick.md §A6] |
| GRaB candles (34-EMA wave) · FibQueen 8/34 trigger | yes | native | — | no | wave state {above, inside, below} is a 3-state trend label for S4 [indicators/grab-candles-fibqueen-ema.md §A7] |
| SpotGamma-as-taught | no (proprietary levels) | alerts on imported levels | OI/volume per strike for the missing sweep/block test | yes | [courses/options-flow-secrets.md §10] |

---

## 8. Research agenda — 25 falsifiable hypotheses (ranked by value × ease; tier 1 first)

| # | Hypothesis / event | Data | Vendor claim tested | Tier |
|---|---|---|---|---|
| 1 | First `idealBull` bar → max close over 10 bars in ATR14 units vs first non-ideal tier-2 bar, same symbol/TF | OHLCV | Ultra "ideal is the ONLY question" [indicators/squeeze-ultra.md §8.1] | 1 |
| 2 | Tier-3 bars with the ideal stack have forward returns ≥ ideal bars → Mid-only gate is a quirk | OHLCV | Ultra tier exclusion [indicators/squeeze-ultra.md §8.2] [SG-notes §F] | 1 |
| 3 | Median bars from release to first histogram inflection on D/1h/W ∈ [8,10] | OHLCV | "8–10 bars" vs Stats avg 5/7 [courses/big3-signals-and-squeeze-masterclass.md §11.1] | 1 |
| 4 | Fire direction = histogram sign at fire ≥ 65% for index ETFs (SPX 27/37) | OHLCV | Stats Ultra base rate [indicators/squeeze-stats-ultra.md §8.1] | 1 |
| 5 | Daily squeezes meeting all Big 3 criteria on D **and** W fire long ≥ 70% vs ≤ 55% unconditioned | OHLCV | "70%+ achievable" [courses/big3-signals-and-squeeze-masterclass.md §11.2] | 1 |
| 6 | In-squeeze bars with B3Score 14 vs 15: forward 10-bar returns indistinguishable | OHLCV | "A+ or nothing" [indicators/big3-squeeze.md §8.2] | 1 |
| 7 | After A+ release, EMA21 + 3·ATR14 touched before the ATR stop in 25–40%; compare 2-ATR | OHLCV | target drift 2.0 → 3.0 [indicators/big3-targets-and-ma-lines.md §8.1] | 1 |
| 8 | Squeeze Intel grade predicts 5/10/20-day return and MFE/MAE from publication close; does `pc_vol` alone do as well? | OHLCV + SI JSON | grade validity [SI-REPORT §6] | 1 |
| 9 | Next-open fill rate of SI limits (3.8% below close) and return conditional on fill vs no fill | OHLCV + SI | published 75%/53% win rates [SI-REPORT §3] | 1 |
| 10 | Weekly SPX close > H2 ≈ 9–10%, < L2 ≈ 7–8% out of sample 2022–25 with rebuilt QP | OHLCV | containment tables [courses/weekly-wires.md §11.2] | 1 |
| 11 | IC at QP H2/L2 vs at ± straddle-implied move, same expiry: realized win rate and P&L | OHLCV + ORATS straddle/`impliedEarningsMove` | "asymmetry is the edge" [courses/sandbox-strategy.md §11.2] | 1 |
| 12 | Rotation arrows acted on at thinkorswim history vs delayed to HTF close: win-rate drop ≥ 5 pts | OHLCV (1m) | repaint materiality [indicators/squeeze-rotation.md §8.3] | 1 |
| 13 | Daily squeezes with sector ETF and SPY also squeezing in prior 5 bars: larger 10-bar fire return | OHLCV | triple-squeeze "institutional support" [courses/triple-squeeze-pro.md §11.1] | 2 |
| 14 | SPX ≥ 0.75% below 8×15m and 21×30m EMA → touch 21×30m within 2h above unconditional | OHLCV intraday | Quick Hits snap [courses/quick-hits.md §11.1] | 2 |
| 15 | Squeeze in Sushi zone vs > 1 ATR above 21 EMA; ≥ 80% of 52-week range vs < 50% | OHLCV | scanner presets [courses/scanner-watchlist-building.md §11.1–2] | 2 |
| 16 | HiLo `thrust` agrees with sign(ΔSlowD) > 85% for 25 < D < 76 → ladder is a slope proxy | OHLCV | 90-constant ladder [indicators/hilo-elite.md §8.5] | 2 |
| 17 | TM Score bucket monotonicity; ablate HLP (±20) and TO (±45) | OHLCV | score composition [indicators/true-momentum-score.md §8.1,8.3] | 2 |
| 18 | Ideal fires with IV percentile < 29 have larger realized/implied ratio than > 69 | OHLCV + ORATS `ivPct1y`, `orHv20d`, `iv30d` | debit vs credit choice [indicators/iv-percentile.md §8.1] | 2 |
| 19 | Voodoo line touches (≤ 0.1 ATR) reverse more than randomly-offset ladders; fire > tree > snow > sky | OHLCV + versioned tables | level reactivity [indicators/voodoo-lines.md §8.1–2] | 2 |
| 20 | Reaction stats on bars after each Data Revision ≥ before it | same | anchor overfitting [indicators/voodoo-lines.md §8.3] | 2 |
| 21 | Sign(09:30–10:20 move) vs sign(10:20–11:30) agreement < 45%; 14:20–15:00 |ret| top quartile | ES 5m | key times [indicators/key-time-markers-ivpercent.md §A8] | 2 |
| 22 | First daily MOMO-proxy bar → 5/10-day excess return, hit > 55%; runs ≥ 6 bars underperform | OHLCV | Momo continuation / "long in the tooth" [courses/monster-momentum.md §11.1–2] | 2 |
| 23 | Top Hat with closed-period channels: 10-day return < 0, MAE > 1 ATR in > 60%; count vs plotted version | OHLCV | exhaustion + leakage size [indicators/top-hat.md §8.1–2] | 3 |
| 24 | VScore with V() vs unit weights: corr > 0.995 → "V" carries nothing | 5m OHLCV | VScore branding [indicators/vscore-volume-suite.md §L1] | 3 |
| 25 | 0DTE ATM SPX credit spread exits at 40/50/60/80% of credit with $2 stop, by entry window | SPX intraday + option marks (ORATS EOD insufficient) | profit-target ladder [courses/quick-hits.md §11.3] | 3 |

### 8a. Status against the results — appended 2026-09-04 (audit lens D; the table above is unchanged)

Evidence files: `research/S1-surface-compression/RESULTS.md` (S1), `research/S1b-v2-squeeze-fire-taught/RESULTS.md` (S1b-v2), `research/S2-gex-proxy-regime/RESULTS.md` (S2), `research/S4-regime-classifier/RESULTS.md` (S4). "Void" = the port or system the hypothesis was a build item for has been retired (`docs/PROGRAM_REVIEW_2026-09-04.md` §5); the question can still be registered on its own merits.

| # | Status | Evidence |
|---|---|---|
| 1 | **Answered — no** (daily bars, directional) | S1b-v2: ideal arm F3 P(+1.5 ATR first) 0.357 / 0.335 vs F1 0.352 / 0.350 vs control 0.352 / 0.349; adjusted 10-day +2.0 / −2.3 bp. MFE by arm (outcome d) was computed but not tabulated — publishable from `s1b2_events` at zero trials |
| 2 | **Answered — no tier-depth effect** | S1b-v2 §3 priors by tightest tier reached: black-only −0.2 bp (P 0.355), red −6.1 bp (0.349), orange +5.3 bp (0.351); `tier_from` ρ −0.001, `tier_max` ρ +0.003 |
| 3 | Open | bars-to-inflection not measured in any S-file; only the Stats-tool numbers in §5 |
| 4 | Mostly answered — no edge on the universe; index-ETF slice not reported on the correct event | S1b-v2 F1 = control in both blocks; S1b's ETF slice (507 fires, P(target) 0.34) was on the downgrade bar — re-cut from `s1b2_events`, zero trials |
| 5, 6, 7 | Open; **void as build items** (Big 3 port retired) | — |
| 8, 9 | Open; archive n = 26 issues (< the n ≥ 60 threshold in PROGRAM_REVIEW §2 family C) | `sources/INVENTORY.md` |
| 10, 11 | Open; adjacent evidence: S4 row 6 (positive gamma, flat stack, ADX < 20, VIX < 20) IC/PREMIUM +0.02 n.s., LONG −0.32 — the quiet-range IC edge is nil at the index level | S4 RESULTS row 6 |
| 12 | **Void** — Rotation port retired | — |
| 13 | Partially answered — same-day breadth of fires adds nothing (S1b-v2 `breadth` ρ −0.003; S1b "index-squeeze days" +2 vs +4 bp); the sector-ETF conjunction itself is untested | S1b-v2 §3; S1b RESULTS |
| 14, 21, 25 | Open; intraday — run only inside the narrowed S6, last, against the horizon verdict | `docs/HORIZON_AND_FEASIBILITY.md` §5a |
| 15 | Open | — |
| 16, 17 | **Void as build items** (HiLo / True Momentum ports retired); open as questions | — |
| 18 | Partially answered — IV percentile has no *directional* effect on the fire (`iv_pctile_1y` ρ −0.023); the realized/implied version is PROGRAM_REVIEW §2 queue item 5 (the fire as a vol event), one arm | S1b-v2 §3 |
| 19, 20 | Open | — |
| 22 | Partially answered — momentum-following +6.4 bp / −7.3 bp adjusted 10-day by gamma regime (9/9 years), not the Momo bar itself | S2 exploratory (ledger #3) |
| 23, 24 | Open, low priority | — |

Count: 2 answered, 1 mostly, 4 partially, 6 void as build items (5, 6, 7, 12, 16, 17), the rest open. The same numbering is used by `docs/QUANT_DESK_PROGRAM.md` §3 (H1, H3, H4, H6, H8, H9, H12).

---

## 9. Glossary

| Term | Meaning | Src |
|---|---|---|
| Sushi zone | Price between the 8/13/21 EMAs (Lorna's Sushi Scalper cloud); the Ultra buy zone | [courses/scanner-watchlist-building.md §3] |
| Ideal squeeze / Super Clean | Ultra tier-2 compression with rising 8/13/21 stack; white arrow | [indicators/squeeze-ultra.md §3] [SG-notes §A] |
| White dot / A+ | Big 3 perfect score (±15 in code, "±12" in class) inside a squeeze | [indicators/big3-squeeze.md §3] [courses/big3-signals-and-squeeze-masterclass.md §2c] |
| Slingshot | (Big 3) squeeze + full trend/structure, MACD wrong side but turning; (HiLo) flip within 2 bars of the opposite trigger outside 40–60; (Shames) untriggered squeeze rolling over | [indicators/big3-slingshot-signals.md §1] [indicators/hilo-elite.md §3.5] [courses/austin-mentorship-q4-2022.md §7a] |
| Layup / slam dunk | Quick "easy" move up/down, 1–3 days, first profits in 3–6 h; later: convergence of the 34-bar, 3-day, 8-day channel edges | [courses/layup-strategies.md §1] [courses/triple-squeeze-pro.md §2c] |
| Honey badger | The one uncorrelated stock position in a ≤5-position book | [courses/weekly-wires.md §5] |
| Uncle point | Price at which a losing spread is cut (e.g., $10 on a $5 credit on a walk day); ~6 ES pts without retrace is most traders' pain point | [courses/sandbox-strategy.md §4] [courses/austin-mentorship-q4-2022.md §4] |
| GBTS | "Grey Bars To Support": Momo pullback (no colour) into 8/21 EMA or fib pocket while the higher TF stays in MOMO | [courses/monster-momentum.md §2.3] |
| Fireline / treeline / snowline / skyline / moguls | Voodoo degrees: φ-ladder majors (red) / 0.382–0.618 S-lines (green) / 6-per-gap (white) / 18-per-gap (violet) / a fifth, finer 2021 degree | [indicators/voodoo-lines.md §3] [courses/voodoo-lines.md A1,B1] |
| The void / air kiss | Gap between classic lines too wide for day trading; near-touch that "counts" | [courses/voodoo-lines.md A1,B2] |
| 10x bars | ADX/DMI bar-colouring study (green aligned, yellow neutral, red bearish) | [courses/big3-signals-and-squeeze-masterclass.md §2a] [courses/small-account-growth.md §2c] |
| Walk-up / walk-down | > 1% trend day with gap that doesn't fill and persistent internals; "DEATH to QP/QH" | [courses/voodoo-lines.md A2.4] [courses/sandbox-strategy.md §4] |
| Key times | 8:45, 9:20, 9:40, 10:30, 2:20, 2:40 CT (+close) — Gambell uses a different list | [indicators/key-time-markers-ivpercent.md §A2] [courses/voodoo-lines.md A2.5] |
| Sandbox | 0.75–1% band around a key HTF EMA; later the QP+QH strategy name | [courses/quick-hits.md §2] [courses/sandbox-strategy.md §1] |
| Snap / rollover trade | Counter-trend credit spread at the band; continuation credit spread at the 21×30m EMA | [courses/quick-hits.md §3] |
| DBAD / 20X | "Don't Be A Dumb Ass": 20-min rotation zero-cross label; exit against it | [courses/quick-hits.md §2] [courses/sandbox-strategy.md §3] |
| Noon-to-noon IC | Next-day IC outside hourly 3-ATR Keltners placed after noon, closed by noon | [courses/quick-hits.md §3] |
| Weekly wires / VIG | Automatic Friday wire-out of profits (1–2.5%) | [courses/weekly-wires.md §0] |
| TPS | Trailing portfolio stop, 5% below Monday NLV | [courses/weekly-wires.md §5] |
| Plateau method | Withdraw 50% at each +150% account milestone | [courses/trade-psychology.md §5] |
| Porsche setup | The one trade a week/month where everything lines up | [courses/trade-psychology.md §2] |
| Four Seasons trigger / high-five sell | Euphoria → trailing 2-pt stop for double size; close when the room celebrates | [courses/austin-mentorship-q4-2022.md §4] |
| Feed the ducks / dick for a tick / Friday | Take profits at levels; don't haggle; lighten up before weekends | [courses/triple-squeeze-pro.md §5] |
| LHF | Low-hanging-fruit GTC sell placed immediately after entry | [courses/layup-strategies.md §4] |
| OPS | "Other people's stops" — the best entry | [courses/monster-momentum.md §3.1] |
| Fib pocket | 50–61.8% retracement zone for grey-bar credit spreads | [courses/monster-momentum.md §3.2] |
| HOLB / LOHB / HOLP / CAHOLD | Close above the high of the low bar (buy) / below the low of the high bar (sell); "Reversal Arrows" | [courses/triple-squeeze-pro.md §2d] [courses/small-account-growth.md §2b] |
| One-time-framing | Close below the high bar on a 3-min = wrong on the bounce | [courses/voodoo-lines.md A4] |
| Box of bees / arrow monkey | Alternating HiLo arrows = indecision; blindly trading arrows | [courses/true-momentum-pro.md §2g] |
| Momo / Momo Elevated / Extreme / Caution / redlining | TM label states: fast > 70 or < 30; both lines beyond 69/31; signal beyond band while oscillator not; slow line hitting 70/30 | [courses/true-momentum-pro.md §2f] [indicators/true-momentum.md §3.3] |
| Thrust / Strong / Confirmed | HiLo state flip; ≥ 2 simultaneous triggers; thrust agrees with cycle line | [indicators/hilo-elite.md §4] |
| L.M.T. / fuselage-wings-engine | Level, Momentum, Trigger gate; S/R, MAs, momentum metaphor | [courses/true-momentum-pro.md §1,3] |
| Kickback | Rally into falling MAs/levels in a downtrend (sell) | [courses/true-momentum-pro.md §2f] |
| Big 3 / B3 score | Trend (3) + Structure (11) + Momentum (1) = ±15 | [indicators/big3-squeeze-labels.md §3] |
| Triple + | More than stock+sector+index squeezing (undefined count) | [courses/triple-squeeze-pro.md §2a] |
| Normal range | 21 EMA ± 1.5 ATR(14) (SPX ±120 pts on 2/27/26) | [SG-notes §A] |
| Early In & Out | ST_EarlyInNOutPRO(7,9) bar recolouring 1–3 bars before histogram inflection | [SG-notes §A] |
| Phase Shift Arrow / Radar Screen / big daddy voodoo | Scanner field; JC's curated list; 30m Voodoo tree/fire condition | [courses/scanner-watchlist-building.md §1,7] |
| 195m | Half-RTH bar; named as a favourite but absent from the Ultra deck; present as Squeeze Intel display rows | [SG-notes §F] [SI-REPORT §0] |
| Top Hat / Bottom Hat | High above (low below) the 2.5-ATR Keltner on D, W and M at once | [indicators/top-hat.md §1] |
| Ready / Aim / Fire | 1st and 2nd fast-vs-medium stochastic cross in a regime; Fisher-line slope turn | [indicators/ready-aim-fire.md §1] |
| Golden Key / Strike Zone / Rebound / Runaway | Rokop stop-target point tables by 21-day range regime; his room; VWAP pullback and HOD/LOD breakout signals | [courses/small-account-futures.md §2b,3] |
| HVA thick/thin; Market Delta | Volume-at-price nodes (flatten vs scale); cumulative per-bar delta ±200/400/1000 | [courses/volume-breakout-system.md §2.4–2.5] |
| The Recycle | 4–5 pm CT margin/P&L reset used to hold TF3 on day-trade margin | [courses/small-account-futures.md §2a] |
| Profit recycling | Add short legs after a favourable move so the spread is a net credit | [courses/small-account-growth.md §2d] |
| Trendalorian / Institutional Sweep / VScore | EMA3 × VWAP cross; wick through prior 20-bar extreme closing back inside; z-score vs V()-weighted anchored mean | [indicators/vscore-volume-suite.md §C,E,G] |
| Channel % | (close − lowest)/(highest − lowest) over prior N bars, whole-percent | [indicators/htf-helpers-layup.md §D3] |
| Dealer map / Squeeze Master Table | Squeeze Intel's GEX/wall block; its nightly squeeze roster | [SG-notes §C] |
| PPP / max pain / pinning | Psychological price points ($100/$500/$1000); expiry gravity | [courses/voodoo-lines.md B7] |
| Trend Spark | Starr's premium trigger tool (undocumented) | [courses/voodoo-lines.md A13] |
| Pug | Carter's production orchestrator agent behind Squeeze Intel | [courses/ai-bonus-workshops.md §0] |
