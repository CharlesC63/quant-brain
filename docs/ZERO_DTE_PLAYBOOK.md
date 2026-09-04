# 0DTE Playbook — discretionary SPX / SPY / QQQ same-day options on thinkorswim with the Simpler intraday library, SpotGamma Alpha, ORATS Dashboard, and the trader's own ToS studies

*2026-08-27, revision 3. Replaces `docs/REGIME_PLAYBOOK.md` §7 ("0DTE — parked"). The spine is the knowledge base the trader already owns: the Simpler intraday systems (`domains/technical-systems/simpler/`), the SpotGamma and ORATS skills, the textbook library (`sources/INVENTORY.md`), and the ToS study suite (`sources/tos-suite/`). External research (Cboe, SSRN, ORATS) supplies the base rates in §0. The OptionsRR 0DTE track (Jun 2026) was reviewed and **not adopted by operator judgment**; what is worth keeping from it is in Appendix A. Times are **Central** unless marked ET (Simpler teaches in CT; Cboe and SpotGamma use ET).*

**Tag conventions.** ⟨synthesis⟩ = the writer joined pieces no source joined; [claimed] = a vendor or instructor number nobody has audited; [observed 2026-08-25] = seen on the user's own dashboard; ⚠ = two sources disagree, both values shown. Pointers: `[RP §x]` REGIME_PLAYBOOK; `[SG-notes §x]` simpler-spotgamma-course-notes; `[QH §x]` quick-hits; `[VOO Ax/Bx]` voodoo-lines; `[SBX §x]` sandbox; `[AUS §x]` austin-mentorship; `[SAF §x]` small-account-futures; `[SAG]` small-account-growth; `[MOMO §x]` monster-momentum; `[B3 §x]` big3-signals-and-squeeze-masterclass; `[IND/name §x]` an indicator spec in `simpler/indicators/`; `[SG-skill §x]`, `[SG-levels]`, `[SG-meth]` the SpotGamma skill; `[ORATS skill]`, `[ORATS catalog]`, `[PLATFORM_MAP]`; `[EM.ts]`, `[VWAP.ts]`, `[MAG7.ts]`, `[AUDIT]`, `[TFA]` the tos-suite; `[M&T]` docs/discretionary/MEAN_AND_TIMEFRAME.md; `[INV]` sources/INVENTORY.md; `[ORR/…]` sources/optionsrr-zero-dte (Appendix A only). External sources are listed in §10.

---

## 0. Verdict first

**Who makes money in 0DTE, per the evidence that exists.**

| Claim | Number | Source |
|---|---|---|
| Retail 0DTE traders lose in aggregate; the loss is on the **buy** side, the **sell** side is positive | −$241K per average day Feb-2021→Sep-2023 (−$350K/day after daily expirations began May-2022), > $125M cumulative; debit orders −$364K/day after costs, credit orders **+$122K/day**; per-trade median −$35 | [BBG 2023] Tables 2–3 |
| Defined-risk multi-leg beats single-leg | margin-adjusted median: put spread +3.0%, call spread +3.3%, iron condor **+5.5%**; single-leg put −0.7%, call −0.8% (means −5.6% / −9.4%) | [BBG 2023] Table 4 |
| Time of day does not rescue buyers | net retail P&L negative in every entry hour: −$0.46M (9:30 ET) … −$0.22M (12:00 ET) | [BBG 2023] Table 2E |
| ⚠ The loss is not a bid-ask story — **contradicted reading recorded 2026-09-04:** `docs/HORIZON_AND_FEASIBILITY.md` [RQT §"Who Owns Each Horizon"] reads the same study as "transaction costs explain roughly 60% of the loss"; both cannot be right about the same paper — unresolved (HORIZON §7 Q1) | retail effective spreads 6.0% calls / 5.0% puts vs 12.5% / 9.6% non-retail; SEC: "not losing it to transaction costs but rather to the usual effect of high demand on supply" ⚠ vs "≈ 60% of the loss is costs" | [BBG 2023] [SEC DERA 2025] ⚠ [RQT via HORIZON §5] |
| Market makers are not one-sidedly short 0DTE gamma | net MM 0DTE gamma $170–670mm = 0.04–0.17% of ES daily liquidity; IQR at 3:30 ET −$1.1B…+$2.4B; customer flow "extremely balanced"; > 95% of 0DTE trades defined-risk, 4% naked | [Cboe Xu 2023-09-08] [Cboe Xu 2025-05-02] |
| MM 0DTE net gamma is on average **positive** → lower intraday vol, stronger reversals; negative → momentum | [DEV 2025]; [ADEFOV 2026]: SPX vol −60 bps annualized on 0DTE-present days, 1 bp more contra-hedging ↔ −4 bps RV, dissipates in ~1 h | [DEV 2025] [ADEFOV 2026] |
| ⚠ 0DTE raises vol (+9.1% per SD of volume, "speculative retail") / no change (2.7-pt intraday-vs-close spread = 10-yr avg) | [BHW 2026] / [Cboe Xu 2023-09-08] |
| The one strike-agnostic intraday edge with a published Sharpe is a **gamma-regime** statement about the last 30 minutes | rest-of-day return predicts last-30-min return: β 6.63 (t 4.78, R² 3.6%) on **negative** net-gamma days vs β 0.82 (t 1.03, R² 0.05%) on positive; Sharpe 1.73 equities, hit 53–56% | [Baltussen 2021] |
| First half-hour predicts last half-hour (SPY) | R² 2% (4.3% in crisis); stronger on volatile / macro-news days | [GHLZ 2018] |
| Expected-move containment | SG Implied 1-Day Move: closes inside ~76%, intraday ~65% [claimed]; JC ATM-straddle EM ~70%, 2×EM ~6% [claimed] ⚠ normal-theory 68% (1σ) / 58% (straddle band ≈ 0.8σ) | [SG-levels] [QH §2, §8] |
| VIX1D methodology | built from 0DTE + 1DTE SPXW quotes in **business time** (405 min/day, 102,060/yr) → √252 is the methodology-consistent de-annualization; near-term leg frozen below 60 business minutes (~3:00 pm ET); the index "rises during trading hours and falls overnight" as the 1DTE leg (which carries the overnight) gains weight | [Cboe VIX1D methodology] [Albers–Kestner 2024] |
| 0DTE share of SPX volume | 5% (2016) → 50% (Aug-23) → 56% (Feb-25) → 57% (Q3-25: 2.15M of 3.8M ADV) → 62% (Cboe, 2025) → SG "50–63%"; retail 50–60% | [Cboe Xu 2023/2025] [Cboe Q3-2025] [Cboe Schwartz 2025] [SG 0DTE] |
| Day-trading census base rate | Brazil: 97% of persistent day traders lost; Taiwan: < 1% predictably profitable net of fees | [TFA §1] |
| No instructor publishes a 0DTE win rate | JC: none `[QH §13]`; Voodoo: none `[VOO A13]`; Gambell: none `[SG-notes §F]`; SpotGamma: no level hold rates `[SG-meth]` | — |
| The 1994 statement of the same asymmetry: index option buyers "are consistently overpaying" because the index derivative market is structurally one-sided | OEX 30-day HV vs the OEX implied-vol index 1989–1992: "implied volatility is almost always greater than the historical volatility"; cause = long-only portfolio managers who hedge only by buying puts / selling calls / selling futures → "constant selling pressure on calls and constant buying pressure on puts"; the synthetic "tends to trade at less than theoretical value"; rational for the hedger (insurance) — descriptive, one index, pre-1994 microstructure (uptick rule, American OEX) | [Natenberg p.335–338 (326–329) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md] |

**What it means.** The only participants with a measured positive expectancy are *sellers of defined-risk 0DTE premium* and the market makers (who earn under a cent per contract and never carry the tail). Buyers lose in every hour. The academic dealer-gamma result is a regime statement — momentum on negative-gamma days, none on positive — not a statement that any wall holds. The Simpler library's own author moved from long options to spreads because "long calls/puts died when turns took too long" `[QH §1]`, which is the same finding stated as a trading rule.

**What this playbook claims and does not claim.** It claims that the Simpler intraday systems can be sorted by a morning day-type built on the REGIME_PLAYBOOK axes so that premium is sold only where the evidence says sellers win (positive 0DTE gamma, contained overnight range, no event) and directional risk is taken only where trends persist (negative gamma, one-signed internals, the last half-hour); that SpotGamma levels and VIX1D multiples give every structure a strike rule; and that every threshold is a starting value to be measured in §7 on the lake. It does **not** claim a win rate, a P&L, or an edge for any indicator; "descriptive rankings vanish out of sample" is the standing lesson from the one prior attempt (Appendix A).

---

## 1. Mechanics

| Product | Expirations | Settlement | Exercise | Notional (S&P 6,500) | Tax | Notes |
|---|---|---|---|---|---|---|
| **SPX standard (3rd Friday)** | monthly | **AM-settled** on the SET opening print; last trade **Thursday 5:00 pm ET** | European, cash | ≈ $650,000 | §1256 60/40 | not a 0DTE — the Friday 0DTE is the **SPXW** PM 3rd-Friday series |
| **SPXW (weeklys / dailies)** | **Mon–Fri**, 3rd Fri, month-end | **PM-settled** 4:00 pm ET; trading ceases 4:00 pm ET | European, cash — "eliminating risk of early assignment" | $100 × index | §1256 60/40 | the default; RTH 9:30–4:15 ET, GTH 8:15 pm–9:25 am ET |
| **XSP** | as SPXW | PM cash | 1/10 SPX ≈ $65,000 | §1256 | SPY-size with cash settlement |
| **SPY / QQQ** | daily | physical; trade to 4:00 pm ET | **American**; OCC auto-exercise ≥ $0.01 ITM; ~1.5 h post-close exercise window → after-hours moves can assign a closed-OTM short | ≈ $65,000 | ordinary | partial-ITM spread → unhedged shares overnight |
| **ES / NQ options, NDX** | — | ES/NQ deliver a futures position; NDX PM cash | — | NDX ≈ 2× SPX | §1256 | JC: NDX "illiquid — you have to be right" `[QH §2]` ⚠ Sandbox "I focus on SPX and NDX" `[SBX §2]` |

Sources: [Cboe SPX specs] [Cboe SPX fact sheet] [Nasdaq auto-exercise] [Option Alpha]; §1256 preference and the SPY/QQQ/IWM/DIA exclusion taught `[SBX §5]` `[WW]`. **Margin:** max loss = width − credit; a $10-wide SPX PCS ≈ $2,500 margin at the credits JC quotes (4.00–4.55 on $10 wide at SPX 3,700–4,000) `[QH §5]` `[SBX §5]`. **Width scales with the index:** $10 at SPX 3,900 was 0.26% of spot; at 6,500 that is ≈ $17 — use $15/$20/$25 wides ⟨synthesis⟩. **Why SPXW is the default:** no assignment path, settled on the close, 60/40, one contract carries JC's size (1 per $10–20K); the cost is that $SPX has no volume for a VWAP — run [VWAP.ts] on SPY/ES.

**Textbook basis for the product choice (Natenberg, cited 2026-08-27).** (i) *Pin risk*: "cash-settled options (stock indices, Eurodollars) have no pin risk" because no underlying position results; ATM options *do* get exercised at the bell because exercise is cheaper than trading the underlying, and guessing from the last day's tone can leave a seller "naked long or short … several hundred underlying contracts" — the SPY/QQQ last-15-minutes assignment path [Natenberg p.233–235 (224–226) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. (ii) *Cash settlement and the settlement print*: an index option's exercise value is the index at the close regardless of when the notice is submitted; some exchanges settle on the **opening** print because simultaneous liquidation of index arbitrage creates order imbalances — the AM-settlement rationale behind the standard SPX SET print and why the Friday 0DTE is the PM-settled SPXW [Natenberg p.323–324 (314–315) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md]. (iii) *The phantom variable*: with American index options (OEX) the index is fixed at the close but options trade on; news that implies a lower open makes ITM calls worth "at least parity" or an immediate arbitrage exists, and an assigned seller's deltas "disappear overnight" — "could find himself with severe losses before he ever has a chance to take any defensive action"; European cash-settled SPX/SPXW removes both, and a same-index, same-expiry future is "a perfect substitute for the basket" so CBOE SPX traders use the CME future as the underlying (the ES/MES hedge) [Natenberg p.325–329, 332 (316–320, 323) → …natenberg-part4-ch15-18-app.md]. (iv) *Early exercise on the American products*: only carrying cost — deep-ITM SPY/QQQ short **puts** at Δ > 95 trading at parity are exercise candidates at today's rates (most likely the day after ex-dividend); deep-ITM short **calls** only the day before ex-dividend, which for SPY/QQQ is OPEX Thursday in Mar/Jun/Sep/Dec [Natenberg p.252–256 (243–247) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md]. (v) *Basis*: ES − SPX ≈ I·(r − d)·t (≈ 14 pts at SPX 6,500, r − d ≈ 2.7%, 30 days — consistent with the "+16 observed" in §2.1 row 14); a basis materially below fair is the structural "downward pressure" of §0, not a free trade [Natenberg p.315–318, 336 (306–309, 327) → …natenberg-part4-ch15-18-app.md].

---

## 2. The 0DTE day classifier ⟨synthesis⟩ — the REGIME_PLAYBOOK axes read intraday

The five axes of `[RP §1]` (direction, vol, dealer gamma, phase, calendar) applied to one session. Fill in order; the first rule that fires in §2.2 labels the day; re-score at 9:00 and 10:30 CT.

### 2.1 Inputs

| # | Axis | Input | Where | Threshold | Source |
|---|---|---|---|---|---|
| 1 | Calendar | FOMC / CPI / PPI / NFP today; OPEX 3rd Fri; witching; VIX-exp Wed | forexfactory, Cboe | any → Event overlay | `[QH §3]` `[AUS §7a]` `[RP §1e]` |
| 2 | Vol | **VIX1D** level (first print ≈ 8:32 CT; a Cboe index read in ToS — not an ORATS field) | ToS `VIX1D`; [EM.ts] label | < 12 quiet / 12–20 normal / > 20 stressed (study inputs [claimed]); > 30 no-trade | [EM.ts] [Cboe VIX1D launch] |
| 3 | Vol | VIX1D vs VIX (event premium); VIX vs 20/25/30 | ToS | VIX1D > VIX → today priced hotter than the month → event/stress; VIX > 25 → Keltner ×3.0, stop = full first-bar range | `[QH §2]` `[SAG]` `[RP §1b]` |
| 4 | Vol | **EM rails** = open ± VIX1D/100/√252 (×1, ×2) | [EM.ts] | √252 for VIX1D (business time), √365 for VXN; 1.204× apart (SPX 6,500 / VIX1D 14 → 57 vs 48 pts); anchor at the open; SG Implied 1-Day Move is close-anchored — the gap between the two is the overnight already spent | [AUDIT M1] [Cboe VIX1D methodology] [SG-levels] |
| 5 | Vol (backdrop) | ORATS `iv30d/orFcst20d` (> 1.15 rich, < 0.85 cheap) and `contango` sign, VIX/VIX3M | ORATS EOD cores (prior close) | `contango` < 0 or VIX/VIX3M > 1.05 → backwardation veto on credit | `[ORATS skill]` `[RP §1b]` |
| 6 | Gamma | **SpotGamma 0DTE net GEX sign** (TRACE 0DTE toggle; Founder's AM note) | SpotGamma | + = pin-prone; − = expansion, "dealers chase into the close"; 0DTE ≈ 57–62% of SPX volume is invisible to prior-night OI | [SG-skill §1, §4] |
| 7 | Gamma | spot vs **Vol Trigger** and **Zero Gamma**; overnight shifts of Call Wall / Put Wall / VT / Key Gamma | Index Levels Copy All | above both → positive branch; below both → negative; between → undecided (half size until 9:00 CT); VT stat 5-day RV 13% above / 18% below [claimed] | [SG-skill §1–2] [SG-levels] `[RP §11.2]` |
| 8 | Gamma / flow | **HIRO** at 8:45 CT and its next-expiry (green) line; ASK/BID/MID side tags | HIRO panel | ≥ +5B no shorts, ≤ −5B no longs (Gambell); green dominating = 0DTE-driven, unstable; MID prints undetermined — ignore; real-time HIRO overrides the overnight level shift | `[SG-notes §B]` [SG-skill §1] |
| 9 | Direction | **first-30-min $TICK** (8:30–9:00 CT), 5-SMA of 5-min $TICK, $ADD, VIX direction | ToS internals chart | all > 0 → walk-up; all < 0 → walk-down; mixed → range; 5-SMA ±300 steady / ±500 strong; raw ±500 low conviction, 800–1000+ high (Rokop ±600/800/1000) | `[VOO A2.4, A8]` `[SAF §2]` |
| 10 | Direction | **MAG7 pressure** (±1σ / ±2σ; net tick ±5 / ±7) + $TIKND; S&P / NASDAQ aggregate TICK | [MAG7.ts] (RTH-only) | MAG7 strong with TIKND weak = narrow mega-cap push → not a walk day | [MAG7.ts] [AUDIT M4] |
| 11 | Direction | 30m EMA stack: 8 EMA-15m vs 21 EMA-30m; daily 5/8/21 stacked on the 30M chart; 20-min Trend Rotation sign (DBAD 20X) | QH chart grid | 8×15m > 21×30m → long bias; crossed → "mixed" → condors | `[QH §2]` `[SBX §3]` |
| 12 | Direction (HTF) | Big 3 on 78m / 195m: 21 EMA launching pad, 8/21 stack, ADX/DMI; Big 3 MTF labels down to 5m | `[B3 §2]` `[IND/big3-squeeze-mtf]` | A+ or nothing; "as goes the market, goes the stocks" | `[B3 §1, §7]` |
| 13 | Phase | 5m / 15m / 30m **Squeeze Ultra** state (Length 13 intraday), tier, ideal arrow; 30M squeeze fired? | Multi-Squeeze labels | 30M fired → "never fight the squeeze"; those days close beyond the 2H/4H H2/L2 | `[IND/squeeze-ultra §2–3]` `[SBX §3]` |
| 14 | Phase | overnight range vs EM; gap filled by 10:30 CT? | ES overnight → SPX (basis ≈ +16 observed; fair basis F − I = I·(r − d)·t ≈ 14 pts at SPX 6,500, r − d ≈ 2.7%, 30 days [Natenberg p.315–318 (306–309) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md]) | ON range ≥ 0.75 EM or gap ≥ 0.5 EM → gap flag; gap that does not fill = walk day; on index futures the opening gap is *momentum* (FSTX: 0.1 × 90-day sd beyond the prior high/low, hold to close, cascading stops) while stocks gap-revert — so the "fade" in type E needs the positive-gamma condition [Chan p.174–175 (156–157) → domains/strategy-design/books/chan-2013-algorithmic-trading.md] | `[VOO A2.4]` [SG-skill §1] ⟨synthesis⟩ |

### 2.2 Six day types (first match wins)

| Label | Rule | What the sources say happens | Posture |
|---|---|---|---|
| **F — No-trade** | backwardation (row 5); VIX1D > 30; HIRO and price disagree at a wall at 9:00 CT; undecided gamma still unresolved at 9:30 CT with mixed internals; after a max-loss day `[QH §4]` | "being flat is a position" `[QH §5]`; Starr: "I don't feel compelled to catch something every day" `[VOO A3]` | flat |
| **D — Event** | FOMC / CPI / PPI / NFP today, or VIX1D ≥ 1.25 × its 5-day median with a scheduled release | no overnight ICs through CPI/PPI/Fed; Fed week day-trade only Mon–Thu `[QH §3]` `[AUS §7a]`; 0DTE volume spikes "around 2pm" ET on FOMC days [BFR 2024]; the IC is unfavourable on Fed days [Cboe Schwartz 2025]; vanna/IV-crush bid after the event [SG-skill §1] | no premium before the release; §3.4 after |
| **C — Negative-gamma expansion** | 0DTE GEX negative (row 6) **and** spot below VT (row 7); or negative Founder's GEX with ON range ≥ 0.75 EM | intraday momentum on negative-NGE days (β 6.63, last-30-min Sharpe 1.73) [Baltussen 2021]; "dealers chase into the close" [SG-skill §1]; RP row 2: debit structures only, walls are speed bumps `[RP §11.3]` | directional debit / futures with the trend; no credit inside ±1 EM |
| **B — Walk (trend)** | one-signed first-30-min $TICK (row 9) **and** gap not filling (row 14) **and** MAG7/TIKND agree; gamma may be positive | walk-up: "no real pullbacks to major micro voodoo lines"; walk-down "more relentless"; "DEATH to the QP/QH strategy"; "extreme up internals? don't waste your life force trying to short" `[VOO A2.4]` `[SBX §4]` | with-trend credits re-set at new levels; debit spreads toward the next wall; no fades |
| **E — Gap-and-fade** | gap ≥ 0.5 EM (row 14) **and** positive gamma **and** internals mixed or fading by 9:00 CT **and** the gap lands at/inside a wall or Combo | "gap up/down → back to the 8 EMA-15m is a favourite morning trade" `[QH §2]`; Neil's opening $TICK gap fade `[AUS §3]`; positive-gamma reversals [DEV 2025] | fade toward VWAP / 8 EMA-15m before 10:30 CT, then → A |
| **A — Pinned range** | 0DTE GEX positive, spot above VT and Zero Gamma, ON range < 0.75 EM, mixed internals, no event | range day: "fade key voodoo lines at 8:45 and 9:20, dead after 10:30, perks up ~2:00" `[VOO A2.4]`; SG 2:00–3:30 ET pin at the biggest 0DTE strike [SG-skill §1]; QP levels hold "on average or low volume" `[SBX §3]` | sell defined-risk premium at EM/wall bounds; iron fly at the pin after 10:30 CT |

---

## 3. Structures by day type — Simpler rules, SpotGamma levels, VIX1D multiples

**The taught constants, once:** credit-spread target 40% of credit ATM (30% before ~10:00 CT), 50% OTM and ICs, Gambell half at ~50% ⚠ "60% of credit" (Sept-22) is the same buy-back level `[QH §4, §12]` `[SBX §4]` `[VOO A4]`; noon-to-noon and swing ICs 80% `[QH §3]` `[WW]`; debit spreads 70% of width ⚠ 50% small account `[VOO A4]` `[RP §9]`; stop ≈ $2 against on a $10-wide (4.50 → 6.50), 3× credit for Δ20/10 $50-wides, −$2 starts a 30-min timer `[QH §4]`; DBAD 20X cross against = out `[QH §3]`; 0DTE long calls/puts **only 8:30–10:30 CT**, 1DTE after `[VOO A3]`; ATM spreads best 8:30–10:30 (Sept-22) ⚠ 9:30–13:30 (Jan-23) `[QH §3]`; no ICs/flies before 10:30 CT, "better after noon" `[QH §3]`; iron fly 10:30 CT → back 13:30–14:00 `[SBX §3]`; SPX premium-selling zone 10:00–13:00 CT `[MOMO §4]`; 2–3 trades, done by 10:30 CT `[VOO A3]` ⚠ "first 2 h then the last 90 min" `[AUS §3]`; 1 per $10K `[QH §5]` ⚠ 1 per $20K `[AUS §5]` → **1/$20K at ≤ 2% max loss** `[RP §0, §9]`; credit minimum 25% of width `[SBX §3]`.

**Goal arithmetic ⚠.** $10-wide PCS at 4.00, 40% target (+1.60), $2 stop (−2.00): breakeven win rate 2.00/3.60 = **55.6%**; at 1 per $10K on $100K a win is +1.6% NLV, a loss −2.0%, so "1%/day" `[VOO A5]` needs a sustained > 56% hit with no max-loss days. Nobody has published that hit rate. Goal = ceiling.

**Delta labels are not probabilities (Natenberg).** Every Δ-named strike in this section (Δ40/20, 16Δ/5Δ, "Δ30 if not projectable") is an *implied* delta computed at the option's own IV; |Δ| ≈ P(finishing ITM) is "only an approximation," and the label itself moves with the vol input (raise the vol assumption and a 25-delta short becomes 35–40) — a 30-delta strike at VIX1D 42 and at VIX1D 14 are the same distance only in SD-adjusted terms *if the vol assumption is right*. Win frequency ≠ expectancy: the 10-delta seller who wins 9 of 10 but loses more than nine premiums on the tenth has "a negative expected return," which is why §7 reports loss distributions, never hit rates [Natenberg p.113–114, 121, 131 (102–103, 110, 120) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md]. Sizing follows the same book: the *inner* size is set by margin for error (the structure's break-even IV minus the day's forecast, in vol points — 1½ pts → 5×10, 10 pts → 50×100), the 1/$20K rule is only the outer cap; and delta is repaired with MES/ES, never by adding short options [Natenberg p.197–198, 203–205 (187–188, 193–195) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md] `[RP §0, §8]`.

### 3.1 Type A — pinned range

| Item | Rule | Source |
|---|---|---|
| Structures | **IC** with shorts at/just outside ±1 EM₂₅₂ (wings $10–25; 1DTE version outside tomorrow's EM); **PCS** with the short at the Put Wall / Combo / Large Gamma below, or the **Gambell deep-ITM** version (short strike above spot at a Combo/Key Gamma, e.g. 4750/4725 @ 18.00 with SPX ≈ 4725, max loss 7 vs 18 gain) only with HIRO ≥ +5B; **CCS** at the Call Wall / Combo above; **iron fly** 25/50 wide ATM at 10:30 CT → 13:30–14:00; **BWB for credit** centred on the biggest 0DTE strike from ~12:30 CT (Henry); fib-pocket (50–61.8%) credit spread when the 15M Momo bars are grey | `[QH §3, §6]` `[SBX §3]` `[SG-notes §B]` `[AUS §3]` `[MOMO §4]` `[VOO B6]` |
| Strike rule | credit short = max(EM rail, nearest wall/Combo outside it) — a wall inside ±1 EM is a pin, outside is a fence ("a wall beyond ±2σ rarely trades to" [EM.ts] [claimed]); IC wings beyond the walls; fly body = Key Gamma / largest 0DTE strike; QP: at H1 sell the CCS at H2, at H2 sell ATM `[SBX §3]` | [SG-skill §2] `[RP §11.3 rows 6, 12]` ⟨synthesis⟩ |
| Entry | fades of the 8:45 / 9:20 CT key times at Micro Voodoo lines or QP levels with a turn signal (10-min QH/MACD zero-cross; Henry's 1m→2m→3m ATR(9, 2.9) shift; HOLB); ATM/ITM credits 9:30–11:30 CT; ICs after 10:30 CT; iron fly 10:30 CT; BWB 12:30 CT; SG windows 10:00–12:00 and 2:00–3:30 ET | `[VOO A2.5, A3]` `[QH §3]` `[SBX §3]` [SG 0DTE] |
| Confirmation | 1m dots → 5m arrow (QH); HIRO reversing at the wall, not the touch; TRACE 0DTE gamma blue at the strike | `[QH §3]` [SG-skill §2 step 4] |
| Exits | 40% / 50%; iron fly 8.00 → 6.00; $2 + 30-min timer; opposing 5m arrow; 2m ATR shift (Gambell typical exit); half at ~50% of credit | `[QH §4]` `[SBX §4]` `[VOO A4]` |
| Invalidates | $TICK one-signed 30 min (→ B); 0DTE GEX flips negative; a 5m close outside ±1 EM with HIRO in that direction; 30M squeeze fires | `[VOO A2.4]` `[SBX §3]` [SG-skill §1] |

### 3.2 Type B — walk day

| Item | Rule | Source |
|---|---|---|
| Structures | with-trend **PCS / CCS** ATM-to-slightly-ITM in the first two hours, re-set closer after each 40% take ("keep selling PCS at new levels, take them off at old levels — my best $$$$ days"); **call/put debit spread** buy ~Δ40 / sell ~Δ20 toward the next wall, never away (4020/4025 ≈ 1.50 same day); **ITM Δ70 call/put** only 8:30–10:30 CT; SPY/QQQ shares (James); futures with the ATR trail | `[QH §3, §6]` `[VOO A2.4, A3, A6]` `[RP §3.2]` |
| Strike rule | credit short at the last held level (VWAP, 8 EMA-15m, micro treeline, Large Gamma); debit target = next wall/Combo inside +1 EM; walk = > 1%, sometimes > 2% | `[VOO A2.4]` `[QH §6]` |
| Entry | 8:30–10:30 CT with the drive; continuation at the 21 EMA-30m pullback; Momo "GBTS": 5M grey bars to support while the 30M stays blue = BTFD; Rokop Runaway: buy stop 2 pts above HOD with fast > slow EMA > VWAP and CCI < +250 | `[QH §3]` `[MOMO §3]` `[SAF §3]` |
| Exits | debit 70% of width; PCS 40% then roll up; long option at the 8 EMA-15m or the rotation signal; 2m ATR(9, 2.9) shift; Rokop T1 after 1–2× risk, trail behind the slow EMA | `[VOO A4]` `[QH §4]` `[SAF §4]` |
| Invalidates | 5-SMA $TICK crosses zero for 3 bars; gap fills by 10:30 CT; HIRO reverses at a wall; MAG7 loses ±1σ with TIKND diverging | `[VOO A2.4]` [MAG7.ts] |

### 3.3 Type C — negative-gamma expansion

| Item | Rule | Source |
|---|---|---|
| Structures | **debit spreads Δ40/20 or ITM Δ70 singles** with the day's direction; futures with the ATR trail; **no credit inside ±1 EM** ("no naked premium selling below VT"); far-OTM credit beyond ±2 EM only as a hedge; last-30-min with-trend position on the rest-of-day sign | [SG-skill §1–2] `[RP §11.3 row 2]` [Baltussen 2021] |
| Strike rule | walls are speed bumps ("melted like buttah" `[MOMO §4]`); target the next Large Gamma *beyond* the wall; long strike near the money | `[RP §11.3]` |
| Entry | 8:30–10:30 CT with the fire; 14:00–15:00 CT (2:00–3:30 ET) for the pop; never initiate short ATM premium after 14:30 CT | `[VOO A3]` [SG-skill §1] |
| Exits / size | 70% of width; 2m ATR trail; half unit (RV 18% vs 13% regime [claimed]); VIX > 25 stop = full first-bar range | `[VOO A4]` [SG-levels] `[SAG]` |
| Invalidates | 0DTE GEX flips positive; HIRO ≥ +5B against a short; histogram colour changes 2 bars | [SG-skill §1] `[SG-notes §A]` |

### 3.4 Type D — event day

CPI/PPI/NFP print at 7:30 CT: the session is post-event by the open; classify at 9:00 CT as B or E; Schwartz's post-CPI IC at 12:49 pm ET ($10 wide, ~$1.00 per side, 9:1) is the late version — only after the first hour's range and after VIX1D has fallen from its open [Cboe Schwartz 2025]. FOMC 13:00 CT: nothing new 12:30–13:45 CT; after 14:00 CT treat as a C-type last hour — debit or futures with the ATR trail, or Allison's 10/5 BWB lotto into the close, cash-settled `[AUS §3]` [BFR 2024]. OPEX/witching: Henry's EOD iron fly / 1-3-2 at the pin from ~12:30 CT; Key Delta ITM at expiry = post-OPEX reversal risk `[AUS §6]` [SG-skill §1]. VIX expiration Wednesday: silent in the library — AM caution only `[RP §1e]`.

### 3.5 Type E — gap-and-fade

Gap-up: CCS ATM/slightly ITM on the 1m arrow after the 8:45 CT fade at a line, target the VWAP / 8 EMA-15m fill (40%), or a put debit spread toward the fill; gap-down mirror `[QH §2–3, §9]`. Short strike at the gap extreme if it coincides with a Combo/Large Gamma, else at the 1% band from the 21 EMA-30m `[QH §3]`. Window 8:30–10:30 CT; if the gap has not filled by 10:30 CT it is a walk day (→ B) `[VOO A2.4]`; once filled, re-score (usually A).

### 3.6 Long lottos

Only 8:30–10:30 CT, ITM Δ70 or ATM-to-Δ35, only with a 30M turn or 30M squeeze; sized as a lotto (max risk = premium; ≤ 15% of trades) `[VOO A3]` `[QH §3]` `[SAG]`. Allison's 10/5 BWB into the close is a debit fly sized the same way `[AUS §3]`. Base rate: buyers lose in every hour [BBG 2023].

---

## 3A. Simpler intraday setups → 0DTE structure map

What each system detects intraday, its taught window and exit (from the specs and courses), and the 0DTE structure and level that expresses it ⟨synthesis in the last two columns⟩. One system per chart per question — JC's own rule: "It's not about every arrow. It's about the arrows when markets get too far away from" the MAs `[QH §3]`.

| System | What it detects intraday (spec / course) | Taught window & exit | Day types | 0DTE structure ⟨synthesis⟩ | Strike / target level ⟨synthesis⟩ |
|---|---|---|---|---|---|
| **Quick Hits** (Squeeze Rotation / Trend Rotation 3-10-16 on 1m: 1,2,3,4,5,10; 5m: 5,10,15,20,30,60; HTF EMAs 8×15m / 21×30m / 50×60m / 5×D; DBAD 20X) | snap-back when price is 0.75–1% from the 8 EMA-15m / 21 EMA-30m and the multi-TF oscillators turn (dots = heads-up, arrows = confirm); rollover/continuation at the 21 EMA-30m | ATM/ITM credit 8:30–10:30 CT (Sept-22) ⚠ 9:30–13:30 (Jan-23); 40% (30% before 10 CT), $2 stop, 30-min timer, opposing 5m arrow, DBAD | A, E (snap); B (continuation) | ATM PCS/CCS $15–25 wide; IC at the EM when "in the middle" ("signals between the band and the MA are CRAP") | 1% band ∩ SG Combo / Large Gamma; IC shorts at ±1 EM |
| **QuantPivots** (H1/L1 = avg prior-period excursion from the period open; H2/L2 = +1 SD; 2H/4H periods → 0DTE, daily → next day) | expected-range levels knowable at the period open; touches on average/low volume "very high probability to fail" | level + QH signal, never one alone; 40% credits, 50% ICs; last-10-minute IC at tomorrow's daily H2/L2; "$10 wide I want at least $2.50 credit" | A, E; suspended on B ("DEATH") | at H2 sell ATM CCS; at H1 sell the CCS at H2; IC at 2H/4H H2/L2; iron fly 10:30 CT | QP H2/L2 ∩ SG Call/Put Wall; wings beyond the EM rail |
| **Squeeze Ultra 5m / 15m / 30m** (Length 13 intraday, 21 daily+; tiers KC 1.0/1.5/2.0; ideal = 8>13>21 EMA, 13 & 21 rising, BB between KC 1.0 and 1.5; alerts per tier; **no alert for ideal**) | compression → expansion; direction = histogram sign at release; "High Squeeze Fired" also fires on loosening to tier 2/1 (misleading) | 30M squeeze fired → go with it or wait, "typically takes us to a 2H/4H L2/H2"; 5M squeeze forming mid-trade = scale-out cue; ⚠ the 13/21 length switch has no documented Carter source `[TFA §2]` | phase input; C when it fires with negative gamma; veto on A/E fades | debit spread Δ40/20 or Δ70 single in the fire direction (8:30–10:30 CT); never a credit into a fresh fire | next SG Large Gamma / Combo beyond the fire; 2H/4H H2/L2 |
| **Big 3 on 78m / 195m** (21 EMA launching pad, 8/21 stack, ADX/DMI, squeeze; A+ or nothing; MTF labels W…5m) | the higher-TF bias; "if no squeeze on daily, lower time frames such as the 195-minute will suffice" | confirmed on the TF above; ±3 ATR targets; white dot = A+ | sets the with/against label for B and C | PCS at the 21 EMA-195m pullback in a bull stack; CCS mirror | 21 EMA-195m ∩ Put Wall / Hedge Wall |
| **HiLo Elite** (50-bar intraday slow stochastic thrust state machine; 15-level ladders; arrows on state flips; Strong = ≥ 2 triggers; Slingshot; Confirmed/Extreme labels) | thrust flips; pinned 80/20 = trending, ping-pong 20↔80 = chop `[RP §1d]` | Shames: slow chart + falling vol → credit; fast chart + rising vol → debit `[RP §1b]` | A (ping-pong) vs B (pinned) | ping-pong → IC / fly; pinned → with-trend PCS/CCS | EM rails; QP H1/L1 |
| **Ready Aim Fire Pro** (three normalized stochastics; Ready/Aim counter; Fire = Fisher slope turn from beyond ±1.2; ADX trend filter) | exhaustion turns from an extreme with an Aim count ≥ 2 | scan default = Fire from beyond ±1.2 with Aim ≥ 2; timeframe not specified in code | A, E (turn at a level) | ATM credit spread against the turn; long ITM option only 8:30–10:30 CT | Micro Voodoo line / SG wall at the turn |
| **Momentum Continuation / Reversal + 10x bars** (MC = band touch ≤ 5 bars + volume > SMA50 + MACD hist ≥ 0, a *condition*; MR = first close above the high of the 21-bar-low bar, one-shot; 10x bars = recommended add-on, internals undisclosed) | MC: momentum with participation; MR: reclaim after an extreme; "30M is the key time frame"; 2M for "initial bursts"; grey bars = no momo | GBTS: 5M grey to support while 30M blue = BTFD; fib-pocket CCS when the 15M is grey; "6 daily momo bars = long in the tooth"; SPX premium 10:00–13:00 CT; power-hour put butterfly | B (MC), E/A (MR at a level) | MC: debit spread / Δ70 with the 30M; MR: ATM PCS at the reclaim; fib-pocket credit spread | 30M 8/21 EMA ∩ SG Combo; 50–61.8% retrace of the drive |
| **Trend Rotation / Squeeze Rotation** (six-TF EMA3−EMA10 spread, Reg or 200-bar z "SD"; six-TF TTM histogram; bars coloured by 4/5/6-of-6 agreement; arrows on zero-cross / turn) | "SD is fastest, reg is medium, squeeze is slowest"; "SD is for more volatile days"; forming HTF bars repaint | 20-min rotation = DBAD; 3D rotation above zero → "much safer to buy the dip" | the confirm layer for A/E fades and B continuation | none of its own — it times the QH/QP structures | — |
| **Micro Voodoo lines** (φ-ladder majors, 0.382/0.618, snow/sky subdivisions inside the active bracket; micros on ≤ 15-min charts; revised ~every 2 weeks) | magnets and resting points; walk days "never any real pullbacks to major micro voodoo lines" | levels first, then a turn (10-min QH cross, ATR shift, HOLB); fade at 8:45 / 9:20 CT; target the next magnet; debit spreads and flies "AROUND tree and fire lines"; 70% of width | A, E | ATM credit against the line; BWB/debit fly centred on the next magnet | fire/tree line ∩ SG wall (Henry's 4120 "strike" was an options level) |
| **Layup channels** (Donchian of the *prior* 21 bars on intraday / daily / 252-day; % position labels) | where the close sits in the channel; "layup" = entry near an edge with room to the other edge | 2015 caveat: mid-channel squeezes fizzle `[RP §9]` | A (edge fade), B (breakout with room) | edge fade → credit at the edge; breakout → debit toward the far edge | channel edge ∩ EM rail |
| **VScore / VWAP suite** (VScore = z-score of close vs a price-weighted running mean — **not volume**; runs on $SPX; `ST_VSCORE_Signals` records the 05:00–09:00 ET pre-market extreme and flags breaches; `ST_VWAPMax` = true volume VWAP anchored 07:00 ET with ±3 SD and the EMA3 "Trendalorian" cross) | stretch from the session mean; pre-market extreme breach | breach of the pre-market VScore high = fade candidate (study's arrow colouring) | A, E | credit at ±2/±3 SD toward the mean; on B days band touches are continuation | VWAP ±σ ∩ EM rail |
| **Key Time Markers** (8:45 / 9:20 / 9:40 / 10:30 / 2:20 / 2:40 CT; inputs are ET) | "times when bigger hedge funds do their trades" ⚠ Henry's list 9:00 / 9:30 / 10:30 / 12:00 / 12:30 / 2:00 / 2:30 CT; only 10:30 shared; Momo: London fix 10:00 CT, euro close 10:30 CT | 8:45 and 9:20 most emphasized; "if the 3-min ATR doesn't confirm, the bounce is a bust until the next key time of day" | all | none — timing only | — |
| **JC first-30-min $TICK read** | walk-up / walk-down / range | walk-up: exit PCS at 40% on consolidation, re-set closer, buy OTM debit spreads/flies at overhead lines; walk-down: puts / put debit spreads / flies to fire lines below; range: fade lines 8:45 & 9:20, stop at 10:30 | the day-type switch (§2) | — | — |
| **Gambell SPX 0DTE** (deep-ITM PCS at Key Gamma / Combo with HIRO; 1m → 2m → 3m ATR(9, 2.9); time-of-day list) | "risk a little to make a lot", low POP; 4/13/23: 5-lot 4130/4100 PCS @ 12.05 at 10:25 CT, scaled 6.00 / 2.00 / 1.20 / 0.80 / 0.80; 4/5/23: 10-lot 4080/4050 @ 7.25/7.40 at 10:06, closed 5.40/6.05 after the 10:30 CT flip | full position at once; half at ~50%; "covering the final half with 60 min left"; 2m ATR shift = typical exit, 1m HOLB = conservative; check internals 9:30 CT, euro close 10:30, lunch 12:30 | A (HIRO ≥ +5B), B | deep-ITM PCS (short strike above spot at the level) or ATM PCS; never against HIRO | SG Key Gamma / Combo / Call Wall as the strike the pin drifts to |
| **Small Account Futures** (1594-tick ES with EMA 10/50, CCI 14 bands 200/225/250, VWAP anchored at the Globex open; Rebound / Runaway / Middle-Out / Day-Reversal) | Rebound = pullback to VWAP with fast EMA grazing it and CCI < −200 in a trend; Runaway = buy stop 2 pts above HOD with fast > slow > VWAP; range filter ES < 30 pts at signal | hours 8:30–10:30 & 13:30–15:00 CT; 11:15–13:00 CT reduce 50%, no new trades; Golden Key stops/targets by 21-day range regime; ≤ 3 retries; 1–2 lots; T1 after 1–2× risk, T3 trail 2 ES pts behind the slow EMA | B (Runaway), A/E (Rebound) | delta-1 (MES/ES) instead of the option when the ATM spread is wide | VWAP; prior day H/L; HVAs |

---

## 4. Tools — the three studies, SpotGamma, ORATS, the screen

### 4.1 `Expected_Move_VIX1D.ts` — the strike ruler

Open ± 1σ/2σ where 1σ = open × VIX1D/100 × √(1/`tradingDaysPerYear`), VIX1D captured on the day's first bar and held [EM.ts]. **Keep 252 for VIX1D** (Cboe annualizes in business time), **365 for VXN** on QQQ/NDX; the fences differ 1.204× [AUDIT M1] [Cboe VIX1D methodology]. Anchor at the open (RTH-only horizon; the overnight already happened); SG's Implied 1-Day Move is close-anchored — plot both, the gap is the budget already spent ⟨synthesis⟩. Do not re-anchor at 13:00 CT: VIX1D rises intraday as the 1DTE leg gains weight [Albers–Kestner 2024]. Containment to expect: 68% (1σ) before the variance premium; SG's 76% [claimed] is consistent with that, not evidence of edge [SG-meth]; JC's straddle 70% ⚠ 58% normal — §7(a). The `lowVol 12 / highVol 20` labels are the author's inputs [claimed]. **VIX1D is a Cboe index read in ToS; ORATS has no 1-day field — its nearest is EOD `iv10d`.**

**Textbook arithmetic behind the rail (Natenberg, cited 2026-08-27).** (i) Volatility "is proportional to the square root of time": ≈ 256 trading days, √256 = 16, so daily 1 SD ≈ annual vol ÷ 16 (20% vol, futures 100 → 1.25 points: inside it two days in three, inside 2.50 nineteen days in twenty); weekly ≈ ÷ 7.2. The study's √252 differs from his ÷16 by √(256/252) = 0.8% — immaterial; the 1.204× gap between √252 and √365 is not [Natenberg p.69, 77–78 (57, 65–66) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md]. (ii) The 68.3 / 95.4 / 99.7% coverage at ±1/2/3 SD is a statement about **settlement-to-settlement (close-to-close)** changes; the RTH band here is open-anchored and excludes the overnight, so §7(a) must tabulate open→close and close→close separately and should expect < 68% inside the RTH-only band because part of the day's variance is the gap [Natenberg p.69, 77–78 (57, 65–66) → …natenberg-part1-ch01-06.md]. (iii) The 68% baseline assumes normal returns; S&P 500 daily % changes 1989–1993 (1,265 days) have skewness **−.352** and excess kurtosis **+4.343** — "more small moves, more large moves, fewer intermediate moves than normal" — so a 1σ band will contain *more* than 68% of ordinary days and fail worse on the tail days; report both counts [Natenberg p.408–412 (400–404) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md]. (iv) Under lognormality a 1-SD up move is larger than a 1-SD down move (+12.75% vs −11.31% at 12%/yr); over one day the asymmetry is ≈ σ²/2 and negligible, so JC's "same number up or down" is approximately right for a daily EM while the marketplace's asymmetry is priced through the skew, not the band [Natenberg p.74–76 (62–64) → …natenberg-part1-ch01-06.md]. (v) His realized-vs-assumed check is the intraday sanity test: if the day's 5-minute moves never exceed the VIX1D-implied 1-SD when 1–2 of 5 should, the vol input is too high for the tape (and vice versa) — five observations is "a very small sample" [Natenberg p.79–80 (67–68) → …natenberg-part1-ch01-06.md].

### 4.2 `VWAP_Sigma_Bands.ts` — the intraday mean

Session VWAP on hlc3 with volume-weighted ±1/2/3σ; RTH-only chart or it anchors at 4:00 am; needs real volume → SPY/QQQ/ES, never $SPX [VWAP.ts] [AUDIT]. Below ~15 min the mean is VWAP, not an EMA; sub-5-min variation is substantially microstructure noise; 30m is the only clean equity aggregation (13 bars) [TFA §1, §3] [M&T]. Type A/E: fade ±1σ/±2σ toward VWAP with a rotation arrow and HIRO not against; a ±2σ touch on an EM rail at a wall is the IC short strike. Type B/C: band touches are continuation — enter on the pullback to VWAP or +1σ. The Simpler VScore family is price-weighted and runs on $SPX — do not mix the two [VSC].

### 4.3 `MAG7_Pressure.ts` and the aggregate TICK studies — participation

±1σ participating, ±2σ extreme (fade on A, continuation on B/C — the gamma sign decides); net tick ±5 strong, ±7 unanimous; $TIKND divergence = narrow push; RTH-only (overnight forward-fill inflates the first ~50 bars' z); composite σ ≤ 1 so ±2σ dots are conservative [MAG7.ts] [AUDIT M3–M4]. JC: raw $TICK ±500 low conviction, 800–1000+ high; fade > ±1000 with a 25-min time stop `[VOO A2.4]` `[AUS §4]`; Rokop ±600/800/1000 `[SAF §2]`.

### 4.4 SpotGamma for 0DTE

| Panel | Use | Source |
|---|---|---|
| TRACE, **0DTE GEX toggle**, charm heatmap | the only intraday view of 0DTE positioning; blue at a strike = MM long gamma = pin candidate, red = pop; charm: price gravitates to where +/− charm meet at EOD | [SG-skill §1] [SG-meth §5] |
| HIRO + Next-Expiry line; ASK/BID/MID | ±5B gate; reversal-at-wall trigger; green-line share = 0DTE fuel; MID = undetermined (ignore); multi-leg spread prints are usually MID → HIRO under-counts the flow this playbook trades | [SG-skill §1] [SG-meth §4] |
| Index Levels Copy All | Zero Gamma, VT, Call/Put Wall, Large Gamma 1–4, Combo 1–4, Key Gamma → paste into the ToS study daily (re-download each day per SG policy) | [SG-skill §3] |
| Implied 1-Day Move; Concentration table | close-anchored 1σ; % of gamma expiring today (put-heavy → bottom, call-heavy → top; CS1's 30% put-dominated expiry thesis) | [SG-levels] `[SG-notes §B]` |
| 2:00–3:30 ET pin-vs-pop | net positive 0DTE gamma at the biggest strike → pin; negative → pop, dealers chase into the close | [SG-skill §1] |

### 4.5 ORATS for a 0DTE day (and what it is not)

| Contribution | Field / product | Use | Source |
|---|---|---|---|
| Vol backdrop (prior close) | `iv30d / orFcst20d` (> 1.15 rich → credit; < 0.85 cheap → debit); `contango` (< 0 backwardation veto; collapse vs its 10-day MA = warning); `iv30d / orHv20d` (VRP). Match the HV window to the life: for 0DTE the comparison is VIX1D vs `orHv5d`/`orHv10d`, not `iv30d` vs `orHv20d` (Natenberg's reading 5); and "the volatility of the underlying contract … will eventually overwhelm any changes in implied volatility" — a 0DTE credit is a bet on the day's realized range, not on IV, and short-horizon realized is dominated by one move, which is why the ±1 EM fences plus walls outrank IV-rank rules here [Natenberg p.291, 303–304, 308 (282, 294–295, 299) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md] | the pricing gate for credit vs debit on type A/B; the veto on F | `[ORATS skill]` `[RP §1b]` |
| Calendar veto (single names / ETF components) | `wksNextErn` + `nextErnTod` (`nextErn` is null), `impliedEarningsMove`, `impliedMove` (term-structure implied move) | no QQQ/SPY 0DTE through a mega-cap report; `impliedMove` vs SG 1-Day Move | `[ORATS skill]` |
| Intraday surface (only with the Live-Intraday API plan, $399) | `hist-intraday-summaries`, `-monies-implied` (1-min, Aug 2020+; `dte`/`dtePct` exposed), `strikes-chain` (minute-only) | rebuild the 0DTE ATM IV path by minute for §7; the EOD sub cannot price 0DTE intraday | `[ORATS skill]` `[PLATFORM_MAP]` |
| Test bed | Dashboard **Custom Backtester → Intraday**: 1-min Oct-2020+, entry from 9:34 ET at clock times (UI note: "best entry times 09:34 / 09:40 then 5-minute marks"), exits per minute, slippage 75/66/55/53% of width by leg count, stop default 200%, **Upload signal CSV**; example prompts seen: SPX 0DTE IC 16Δ/5Δ exit 50%/200%; QQQ PCS 0DTE 30/10Δ enter 9:45 exit 3:30; NDX iron fly; SPX PCS sell 30Δ buy 30 pts lower exit 50% with 60% slippage; DIA 0DTE CDS 40/20 AM-settled | §7 | [observed 2026-08-25] [ORATS intraday] [ORATS university] |
| Not ORATS | VIX1D (Cboe); $TICK/$TIKND (ToS); dealer gamma (SpotGamma, or rebuilt from ORATS OI as `orats_gex_real` — §7) | — | — |

### 4.6 Textbooks — what is attributable now, and what to ingest for 0DTE

Distilled titles are cited by PDF page (printed page in parentheses) to their notes file under `domains/*/books/`; no page content is quoted from the titles still OCR-pending (Carter) `[INV]`.

| Book (status) | Attributable now | Why it matters for 0DTE |
|---|---|---|
| Natenberg, *Option Volatility & Pricing* (**distilled 2026-08-27**, four parts: `domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md`, `-part2-ch07-11.md`, `-part3-ch12-14.md`, `-part4-ch15-18-app.md`) | √time scaling, 256 days / ÷16, close-to-close coverage [part1 p.69, 77–78 (57, 65–66)]; re-hedging changes variance not expectancy; implied at the trade price = break-even realized vol; implied can re-rate against you while realized moves for you [part1 p.99–101 (88–90)]; \|Δ\| ≈ P(ITM) only approximately, the 10-delta seller's negative expectancy [part1 p.113–121 (102–110)]; ATM gamma and theta rise into expiration "sometimes dramatically," ATM theta → ∞ at the moment of expiration, OTM/ITM gamma and theta *fall* as time shortens [part1 p.117, 122, 130 (106, 111, 119)]; vega dies with time [part1 p.126 (115)]; pin risk and cash settlement [part2 p.233–235 (224–226)]; AM/PM settlement, the phantom variable, ES as the basket substitute [part4 p.323–329, 332 (314–320, 323)]; index biases and IV > HV on OEX [part4 p.335–338 (326–329)]; basis F − I = I·(r − d)·t [part4 p.315–318 (306–309)]; the 1-day 100 straddle .84 → 5.00 (+495%) on a 5% gap, gamma 38.1 vs 2.2 [part4 p.404 (396)]; "No risk manager will appreciate even experienced traders being short large numbers of at-the-money options as expiration approaches" [part4 p.406 (398)]; the model *undervalues* ATM near expiry and the experienced trader buys the expiration straddle below model [part4 p.406–407 (398–399)]; S&P 500 daily skew −.352, excess kurtosis +4.343 [part4 p.409 (401)] | §1 product choice; §3 delta labels and sizing; §4.1 rail arithmetic; §5 last-hour gamma, re-hedging and the time stop; §9 the ATM-into-expiry contradiction; §7(a) containment split and tail counts |
| Chan, *Algorithmic Trading* (2013, **distilled**: `domains/strategy-design/books/chan-2013-algorithmic-trading.md`) | mean reversion and momentum are distinct, regime-dependent strategies with their own tests (ADF/half-life, Hurst, variance ratio, lag-correlation grids) and opposite risk rules; opening gaps on index futures are *momentum* (FSTX 0.1-σ rule, open→close), stocks gap-*revert*; prior-day VIX > 35 helps a MR entry and kills gap momentum; the last-15-minute leveraged-ETF rebalancing flow [Chan p.60–66, 111, 174–175, 181–182, 200–202 (42–48, 93, 156–157, 163–164, 182–184)] | the A/E (mean-revert) vs B/C (momentum) split is the same distinction; type E and §7(b) must test gap continuation as well as fade on SPX/ES; §5 14:00–15:30 CT window |
| Aronson, *Evidence-Based Technical Analysis* (**distilled**: `domains/backtesting-and-validation/books/aronson-part1-ch01-04.md`, `-part2-ch04-06.md`, `-part3-ch07-09.md`) | data-mining bias; a rule found by search must be discounted for the number of rules searched; subjective chart reading is untestable and its felt validity is manufactured by illusory correlation (only cell A of the 2×2 is counted), hindsight and sample-size neglect [Aronson p.22–23, 88–96, 112–116 (6–7, 72–80, 96–100)] | every §3A row and every §7 grid; day-type labels are representativeness judgments until base rates exist |
| López de Prado, *AFML* (**distilled**: `domains/backtesting-and-validation/books/afml-part1-ch01-10.md`, `-part2-ch11-22.md`) | triple-barrier labels (ch. 3), purged/embargoed CV (ch. 7), backtest statistics and the Deflated Sharpe (ch. 14) | the §7 discipline; the target/stop/time-stop triple is a triple-barrier label |
| Pardo, *Design, Testing, and Optimization of Trading Systems* (1992 1st ed., **distilled**: `domains/backtesting-and-validation/books/pardo-evaluation-optimization.md`) | walk-forward analysis as the robustness test for optimized parameters: pass = walk-forward efficiency ≥ 50 %, ≥ 50 % of walk-forward windows profitable, no single win/run/period > 50 % of net profit; test window 10–20 % of the optimization window [Pardo p.34 (24) → domains/backtesting-and-validation/books/pardo-evaluation-optimization.md] | any threshold in §2 that gets tuned; §7(j) walk-forward of the Appendix A cells |
| Carter, *Mastering the Trade* (OCR pending) | the source of the $TICK / squeeze / time-of-day material the courses teach — not verifiable until OCR | §2 rows 9, 13; §3A |
| Kaufman, *TSaM* (text, by chapter) | intraday-pattern and volatility-measure chapters | replacing the 12/20 VIX1D labels with measured buckets |
| Tsay, *Analysis of Financial Time Series* (text) | GARCH / regime-switching volatility models | replacing fixed vol thresholds `[RP §11.5]` |

**Chapters to ingest for 0DTE:** ~~Natenberg — gamma/theta near expiration, pin risk, early exercise~~ (done: part1 Ch.6, part2 Ch.11, part3 Ch.12, part4 Ch.15/18); Carter — the intraday chapters ($TICK, squeeze, time of day); Kaufman — intraday breakout and volatility chapters; ~~AFML ch. 3, 7, 14~~ (done); ~~Pardo — walk-forward~~ (done); ~~Chan 2013 — the mean-reversion tests (ADF/Hurst) and momentum chapters~~ (done); ~~Aronson — the data-mining-bias chapters~~ (done). Still open: Carter, Kaufman, Tsay. What Natenberg does **not** settle for 0DTE, per his own notes: the ATM straddle ≈ 0.8σ relation, open-to-close vs close-to-close containment, theta's intraday path on expiration day (his figures are in days — "infinite at the moment of expiration" is the only guide to the last hour), the size of the delta ≈ P(ITM) error under skew, and whether expiration straddles are +EV net of costs [natenberg-part1-ch01-06.md "Open questions"; natenberg-part4-ch15-18-app.md "Open questions"] — all §7 items.

### 4.7 Screen layout ⟨synthesis⟩

| Pane | Symbol / TF | Studies |
|---|---|---|
| 1 thesis | SPX 30m RTH, 10 days | 21 EMA-30m + 8 EMA-15m import; daily 5 EMA; Squeeze Ultra (13); Trend Rotation 30/1H/2H/4H/D; Big 3 MTF labels; SpotGamma levels study; EM rails |
| 2 execution | SPY (or ES) 5m RTH | VWAP σ bands; EM rails ÷10; SpotGamma levels ÷10; Key Time Markers; Squeeze Rotation 5/10/15/20/30/60; QuantPivots 2H/4H; Micro Voodoo; ATR trail (9, 2.9) |
| 3 trigger | ES 1m/2m | ATR trail 2m (9, 2.9) primary, 1m early, 3m confirm; HOLB; Quick Hits 1m rotation |
| 4 internals | 5m RTH | $TICK + 5-SMA, $ADD, VIX1D overlay; MAG7 Pressure; S&P aggregate TICK; $TIKND label |
| browser | SpotGamma | TRACE (0DTE, charm), HIRO (Next Expiry on), Index Levels, Founder's note |
| browser | ORATS | Trade Builder for the credit/width check; Intraday backtester for §7 |

---

## 5. Management

| Situation | Rule | Source |
|---|---|---|
| Partials | credit: half at ~50% (Gambell), rest on the 2m ATR shift or the level; JC: whole at 40% then re-set | `[SG-notes §B]` `[VOO A4]` `[QH §4]` |
| Roll | not taught as repair; JC "ROLL UP to a NEW ITM PCS" after the target — a new trade; take the $2 stop | `[QH §4]` |
| Adds | half size first, add on the 5m arrow ("another bullet in the gun"); never widen a loser | `[SBX §3]` |
| 13:30–14:00 CT | iron fly bought back; "cheap trades only" 13:30–15:00; ATM credits after 13:30 use **next-day** expiry — "all of the 0DTE activity is creating weird closes" | `[SBX §3]` `[QH §3]` |
| 2:00–3:30 ET pin-vs-pop | TRACE 0DTE at the biggest strike positive → hold the fly/credit; negative → close every short ATM strike before 14:30 CT; Baltussen's last-30-min momentum lives here on negative days | [SG-skill §1] [Baltussen 2021] |
| 3:00–4:00 ET charm | OTM decay → dealers buy back hedges; price gravitates to the charm-meet zone; VIX1D near-term leg freezes ≈ 3:00 pm ET | [SG-skill §1] [Cboe VIX1D methodology] |
| Expire vs close | cash-settled SPX > 1.5 EM from the short strike with < 30 min: let it settle (Schwartz's 10-cent bid; JC "let it cash-settle"); within 1 EM of a short strike: close — "up 150 five minutes before close and one small move leaves you down 400–500" | [Cboe Schwartz 2025] `[QH §3]` |
| Last-hour gamma | never hold a short ATM strike into the close on a negative-0DTE-gamma day; on positive days hold only what is outside ±1 EM and beyond a wall; Henry: "you probably shouldn't hold trades into the final minutes of expiration." Textbook: "the gamma of an at-the-money option can increase dramatically as expiration approaches"; "as expiration approaches, the gamma of an at-the-money option becomes increasingly large. The same is also true of the theta … If the option is exactly at-the-money, its theta at the moment of expiration becomes infinitely large"; OTM/ITM gamma and theta *fall* as time shortens — so a far-OTM short's risk is the single-lump gamma of a strike coming back ATM, not "accelerating decay," and distance rules (EM multiples) matter more than time rules for those legs [Natenberg p.117, 122, 130 (106, 111, 119) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md]. Vega has died by 0 DTE ("a four-month option will have a greater vega … than a one-month option"; all vegas fall as time shortens), so intraday VIX1D changes hit a 0DTE spread through gamma/theta, not as a vega P&L [Natenberg p.126, 130 (115, 119) → …natenberg-part1-ch01-06.md]. The gap arithmetic: short 100 straddle, IV 20%, underlying gaps 100 → 105 — with 9 months the straddle goes 13.18 → 14.04 (+7%), with **one day .84 → 5.00 (+495%)**; gamma 2.2 vs **38.1**; "the very high gamma, combined with an inability to make any adjustment, is what makes the gap so devastating" [Natenberg p.404 (396) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md]; "No risk manager will appreciate even experienced traders being short large numbers of at-the-money options as expiration approaches"; floor traders "discard their sheets" one or two days before expiry [Natenberg p.406 (398) → …natenberg-part4-ch15-18-app.md]. ATM gamma concentrates at the short strike as time passes — the formal reason for "close within 1 EM of a short strike" above [Natenberg p.363, 366 (355, 358) → …natenberg-part4-ch15-18-app.md] | [SG-skill §1] `[VOO B4]` [Natenberg part1 p.117–130; part4 p.404–406] |
| Re-hedging, partials and the time stop (textbook rationale) | "The adjustment process is simply a way of smoothing out the winning and losing hedges by forcing the trader to make more bets" — re-hedging (and, for an unhedged credit, taking partials / re-setting at new levels) changes the *variance* of the day's P&L, not its expectancy; the retail seller who does not hedge has the professional's expectancy and more variance, so few-trade samples are not evidence [Natenberg p.99 (88) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md]. The credit is fully earned only if realized ≤ implied at entry over the hold; an early 40–50% take needs implied to re-rate or realized to stay quiet, re-rating "usually occur[s] gradually" and "there is no guarantee"; and implied can move *against* you (14.6% → 13.5%, paper loss) while realized moves for you — which is why a 0DTE credit needs a **time stop** (the $2 / 30-min timer, "not profitable 25% into the life → cut") as well as a price target: "how much time can pass before the spread's theoretical edge disappears" is the theta-risk question [Natenberg p.100–101 (89–90) → …natenberg-part1-ch01-06.md] [Natenberg p.189, 192 (179, 182) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. Delta repair is done with MES/ES, never by adding short options [Natenberg p.203–205 (193–195) → …natenberg-part2-ch07-11.md] | `[QH §4]` `[RP §8]` [Natenberg part1 p.99–101; part2 p.189–205] |
| SPY / QQQ | close every short leg by 14:45 CT (OCC auto-exercise ≥ $0.01; ~1.5 h post-close window) | [Option Alpha] [Nasdaq] |
| Daily discipline | hit the goal → stop; "never go from up on the day to down on the day"; after a big day the next day off; 5% weekly NLV stop → flat for the week; 25-trade blocks, grade adherence not P&L | `[QH §4]` `[WW]` `[RP §0]` |

---

## 6. Do-not-trade list

| Condition | Rule | Source |
|---|---|---|
| FOMC / CPI / PPI / NFP | no short premium before the release; Fed week day-trade only Mon–Thu | `[QH §3]` `[AUS §7a]` [Cboe Schwartz 2025] |
| Backwardation (VIX/VIX3M > 1.05 or `contango` < 0) | no credit structures | `[RP §1b]` |
| Negative 0DTE gamma + ON range ≥ 0.75 EM | no credit inside ±1 EM | [SG-skill §1–2] ⟨synthesis⟩ |
| First 5 minutes | no orders — VIX1D prints ≈ 9:32 ET, VWAP σ undefined, HIRO thin; JC waits 30–45 min for spreads | [AUDIT M1] `[QH §3]` |
| After 14:30 CT (3:30 ET) | no new risk; SG "exit by 3:30 ET"; JC 1DTE for anything late; textbook: short ATM into the last hour is the maximal-gamma cell (1-day straddle +495% on a 5% gap, gamma 38.1) — "No risk manager will appreciate … short large numbers of at-the-money options as expiration approaches" | [SG 0DTE] `[QH §3]` [Natenberg p.404, 406 (396, 398) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md] |
| HIRO and price disagree at a wall | no trade until one turns; "no HIRO confirmation → no trade on a bare level touch" | [SG-skill §2] |
| 30M squeeze fired against a fade | "never fight the squeeze" | `[SBX §3]` |
| Lunch 11:15–13:00 CT | Rokop: reduce 50%, rarely new; JC: 12:30–13:30 break | `[SAF §2]` `[QH §3]` |
| VIX1D > 30 | rails wider than any taught width; Cboe's own 0DTE-unfavourable days (Apr 9 / Aug 4 2025) | [Cboe Schwartz 2025] ⟨threshold synthesis⟩ |
| Standard AM-settled SPX on 3rd Friday | stopped trading Thursday | [Cboe SPX specs] |
| SPY/QQQ short legs in the last 15 min | assignment path | [Option Alpha] |
| Personal | after a max-loss day; after the daily goal; more than 3 trades | `[QH §4–5]` `[VOO A3]` |

---

## 7. Testing plan — S6 on the lake

> **2026-09-04 status.** S6 is narrowed per `docs/HORIZON_AND_FEASIBILITY.md` §5a (credit-side defined-risk arms plus counter-arm (d)), runs **last** in the re-sequenced program (`docs/PROGRAM_REVIEW_2026-09-04.md` §2 item 6) and explicitly against an external horizon verdict of "closed", so a null reads as confirmation. The data freeze (QDP §7) means no new intraday or chain data; `orats_gex_real` below is superseded by the S2 re-priced gamma profile for the regime sign. The table is kept as the registered hypothesis list.

**Test bed (the operator wants the tests run here).** I:SPX 1m / 5m 2024-06-03 → 2026-06-03 (195,606 / 39,362 bars, RTH) and SPY 1m / 5m (422,159 / 94,864, resumable to ≥ 5 y) under `data/cache/intraday_massive/`; ORATS EOD SPX 0DTE/1DTE chains and smiles (2007+) driving the frozen-prior-EOD-smile BSM pricer for any 0DTE leg/vertical/fly/condor at any minute (error band ±5.98 pts, ±7.57 ATM — real 0DTE IV moves intraday, so every option result carries the band); the 30-min capture store from 2026-06-04 (spot, ±5% chain, GEX by strike, tide, dark pool, EOD candles); `s3://optionsrr-703-research-569016464204/historical/{SPY,VIX}/` with `orats_gex_real` (real OI-weighted GEX per trade date 2010→: `gex_total, gex_call, gex_put, spot_gamma_strike` — **the S2 dealer-gamma proxy, already built**) and `vix_slope` `[ORR/DATA_FOUNDATION]` `[ORR/historical_backfill]`. Not in the lake: VIX1D history (Cboe download; index launched 2023-04-24 with backfill), SpotGamma levels (hand log daily), $TICK/$TIKND (ToS export), HIRO (no export). Cross-engine: the ORATS Dashboard intraday backtester with the same signal CSV [observed 2026-08-25]. Discipline: `docs/SIGNAL_RESEARCH.md` §5 (trial ledger, BH-FDR, DSR, grouped/embargoed CV, one untouched holdout); Aronson's data-mining-bias discount; Pardo's walk-forward once OCR'd.

| # | Hypothesis (Simpler / SpotGamma / ORATS rule under test) | Store | Method | What kills it |
|---|---|---|---|---|
| (a) | P(SPX close inside the VIX1D EM) by dealer-gamma regime and day type — JC's 70% / SG's 76% vs 68% | Cboe VIX1D daily + I:SPX 1m (open, close) + `orats_gex_real` sign + SG 0DTE GEX hand log | containment inside open ± EM₂₅₂ / EM₃₆₅ and inside SG's close band; split by `gex_total` sign, `spot_gamma_strike` vs spot, day type A–E; 2023-04 →; **tabulate open→close (RTH band) and close→close separately** — the 68.3% baseline is a close-to-close statement and the RTH band omits the overnight variance [Natenberg p.77–78 (65–66) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md]; report skewness and excess kurtosis of the daily and open-to-close return series against the 1989–93 S&P base rate (−.352 / +4.343) so that "more than 68% inside" is not mistaken for edge when it is leptokurtosis [Natenberg p.409 (401) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md] | not ≥ 8 pts higher on positive-gamma / type-A days than negative with n ≥ 150 per cell → the regime adds nothing; if √365 matches 68% better, flip the study input |
| (b) | The four taught structures gated by day type beat the same ungated: IC at ±1 EM (≈ 16Δ/5Δ) 50%/200%; ATM PCS 40%/$2; iron fly 10:30 → 13:45 CT; CDS 40/20Δ 70% of width | I:SPX 1m + pricer; entry CSV from the QH snap/QP-touch/first-30-min rules; ORATS dashboard cross-check | P&L, hit, PCR, max-loss frequency on type-A vs all vs type-C days; slippage at ORATS defaults | gated subset does not raise expectancy ≥ 25% and cut max-loss frequency → the classifier is decoration; CDS on B/C days negative at 70% → drop the debit rows |
| (c) | Time-of-day grid for the PCS at the Put Wall — JC's 8:30–10:30 CT vs "later is better" [vocsong] vs SG 10:00–12:00 ET | put wall from the capture GEX partition (2026-06 →) and `spot_gamma_strike` (2010 →); I:SPX 1m + pricer; entries 9:34 / 9:45 / 10:30 / 13:00 ET | PCR and loss frequency by entry time | 13:00 ET dominates on both → JC's window is wrong for credits; put-wall strike no better than a same-distance round strike → the level is not the edge |
| (d) | Gambell deep-ITM PCS vs OTM PCS on the same days with HIRO ≥ +5B | I:SPX 1m + pricer at 11:00 CT; hand HIRO log | (i) short 25 pts ITM at a Combo, long 25 lower; (ii) short 30Δ, long 20–30 lower; realized POP, expectancy, drawdown | ITM POP × payoff < OTM expectancy after slippage → retire to "HIRO ≥ +5B and a Combo within 0.5 EM" or entirely |
| (e) | MAG7 pressure ±2σ at 10:30 CT predicts the afternoon; JC's first-30-min $TICK sign predicts the close (≥ 60% vs ≈ 50% mixed) `[VOO A11]` | Massive 5m bars for the 7 names + I:SPX; ToS $TICK export | sign agreement of the 10:30 → 15:00 CT return with the composite / $TICK sign; by `orats_gex_real` sign; vs first-half-hour [GHLZ 2018] and rest-of-day [Baltussen 2021] predictors | < 55% at ±2σ or no better than the plain SPX sign → display, not signal |
| (f) | Key Time Markers: the 10:30 ET bar's range is not special; the 9:20 CT reversal has < 45% sign agreement; 14:20–14:40 CT in the top quartile of 40-min windows | I:SPX 1m | KTM's own three hypotheses `[IND/key-time-markers A8]` | any that fails stays a line on the chart, not a rule |
| (g) | Squeeze Ultra 5m/15m/30m fire direction follows the histogram sign > 60% at 5 bars; ideal fires reach the next SG Large Gamma more often than non-ideal `[IND/squeeze-ultra §8]` | I:SPX 5m/15m/30m; SG level log; `orats_gex_real` | replica of the tier logic (13 intraday); split by gamma sign | ≤ 50% → the squeeze is a phase input only, never an entry intraday |
| (h) | QuantPivots 2H/4H H2/L2 fades with a 20-min rotation filter beat unfiltered touches; touches on ≤ average volume fail more `[SBX §11]` | I:SPX 5m + SPY volume | QP replica (avg prior-period excursion ± 1 SD); reversal ≥ 0.25 × (H2 − open) within 4 bars | filtered ≤ unfiltered → the QH filter is decoration; no volume effect → drop the rule |
| (i) | HIRO ±5B gate: days with opening HIRO > +5B close green and never flip the 2m ATR(9, 2.9) before noon CT at > 55% `[SG-notes E13]` | hand HIRO log | as stated | < 55% at n ≥ 60 → tie-break only |
| (j) | Re-test of the prior OptionsRR measurements (Appendix A table) as *hypotheses*, not rules | I:SPX 5m, same window and a fresh out-of-window slice | same cell definitions; walk-forward | any row that does not hold out-of-window is dead, as #113 predicts |

---

## 8. Daily 0DTE card and decision tree

### 8.1 Card (fill 8:00–9:05 CT; re-score 10:30 CT)

```
DATE ____  Product: SPXW / XSP / QQQ / MES   Event: FOMC CPI PPI NFP VIXexp OPEX ___   ORATS (prior close): iv30d/orFcst20d ____  contango ____  VIX/VIX3M ____
VOL     VIX1D 8:32 ____  VIX ____  VIX1D/VIX ____  VIX1D vs 5-day median ____   bucket <12 / 12–20 / 20–30 / >30
EM      open ____  EM252 = open×VIX1D/100/15.87 = ± ____ (EM365 ± ____)   SG 1-Day Move ± ____ around close ____   gap ____ (= ____ × SG move)   ON range ____ (= ____ × EM)
        rails: +2 ____ +1 ____ open ____ −1 ____ −2 ____
GAMMA   0DTE GEX (TRACE) + / −   spot vs VT ____ vs Zero Gamma ____   Founder GEX ____   % gamma expiring ____   shifts: CW __ PW __ VT __ KG __
LEVELS  CW ____ C1 ____ C2 ____ KG ____ LG1–4 ____ PW ____   walls inside ±1 EM (pins) ____   first wall outside up ____ dn ____ (fences)
        QP 2H H2 ____ H1 ____ open ____ L1 ____ L2 ____   Micro Voodoo fire/tree/snow/sky ____   VWAP (SPY) ____ ±1σ ____ ±2σ ____
HIRO    8:45 ____ B  next-expiry share ____   9:45 ____ B   gate: ≥+5B no shorts / ≤−5B no longs / 0DTE-driven? __
TICK    8:30–9:00: all>0 / all<0 / mixed   5-SMA ____   $ADD ____   MAG7 ____σ  TIKND ____   net tick ____/7
PHASE   30M squeeze? fired? ____   5m/15m tier ____ ideal? __   8×15m vs 21×30m ____   20-min rotation ____   Big 3 195m ____   HiLo pinned / ping-pong ____
DAY TYPE (first match): F / D / C / B walk-__ / E / A          re-score 10:30 CT: ____
PLAN    system (§3A row) ________  structure ________  short strike(s) ____ (rule: EM / wall / QP / VWAPσ)  width ____  credit/debit ____  target ____  stop $____ / level ____  time stop ____
        size ____ (1 per $20K; ½ first)   max loss $____ = __% NLV (≤ 2%)   daily goal $____   trades left ____ (≤ 3)   out by ____
```

### 8.2 Decision tree

```
08:00  event today? ── yes ─→ D: no premium before the release; after it re-enter at 09:00 with §3.4 limits
       backwardation / VIX1D > 30 / HIRO-price conflict at a wall? ── yes ─→ F: flat
08:32  VIX1D prints → EM rails; SG move around the close; gap and ON range; ORATS backdrop noted
       0DTE GEX sign and spot vs VT / Zero Gamma
         ├─ negative or below VT ─────────────────────────→ C: debit / futures with the trend; no credit inside ±1 EM; last-30-min momentum only if still negative at 14:00 CT
         └─ positive and above VT (undecided → half size, re-score 09:00)
09:00  $TICK one-signed AND gap not filling AND MAG7/TIKND agree? ── yes ─→ B: with-trend PCS/CCS re-set at new levels; debit toward the next wall; no fades
       gap ≥ 0.5 EM at a wall with mixed internals? ── yes ─→ E: fade to VWAP / 8 EMA-15m before 10:30 CT (QH snap + 5m arrow), then → A
       → A: 8:45 / 9:20 CT fades at lines with a turn; ATM credits 9:30–11:30 CT at max(EM rail, wall); IC after 10:30 CT; iron fly 10:30 → 13:45 CT; BWB at the pin from 12:30 CT
10:30  re-score: ran to ±1 EM with one-signed internals → B; back through VWAP with HIRO reversal → A/E; GEX flipped → C or A; 30M squeeze fired → suspend fades
11:15–13:00 CT  lunch: reduce, no new (Rokop); JC break 12:30–13:30
13:00–14:30 CT (2:00–3:30 ET)  pin-vs-pop at the biggest 0DTE strike: positive → hold outside-the-rail credits, let far spreads settle; negative → close every short ATM strike by 14:30 CT
after 14:30 CT  no new risk; SPY/QQQ shorts closed by 14:45 CT
```

---

## 9. Contradictions and open questions

| Topic | Values → default |
|---|---|
| Structure for a directional read at the open | JC ATM credit / Gambell deep-ITM PCS / long options only 8:30–10:30 CT / retail buyers lose in every hour [BBG 2023] → **ATM credit on A/E; debit or Δ70 on B/C in the window; deep-ITM only with HIRO ≥ +5B at a Combo — (d) decides** |
| Credit-spread target | 60% of credit (Sept-22) = 40% profit (same trade); 30% before 10 CT; 50% OTM/IC; 80% noon-to-noon/swing → **40 / 50; 80% only overnight** |
| Stop | $2 on $10 wide / 3× credit for Δ20/10 $50 wide / ORATS default 200% → **$2-equivalent scaled to width; 200% only in backtests** |
| Windows | 8:30–10:30 CT ATM (Sept-22) / 9:30–13:30 (Jan-23) / 10:00–13:00 (Momo 2025) / SG 10:00–12:00 & 2:00–3:30 ET / "later is better" [vocsong] → **9:30–11:30 CT for ATM; ICs after 10:30 CT; (c) decides** |
| Key times | JC 8:45/9:20/9:40/10:30/2:20/2:40 / Henry 9:00/9:30/10:30/12:00/12:30/2:00/2:30 / Momo London fix 10:00 & euro close 10:30 → **10:30 CT is the only consensus; (f) tests the rest** |
| Trades per day | 2–3 by 10:30 CT / first 2 h + last 90 min / Henry 12:30 CT flies / Neil 12:30 CT ES long → **≤ 3; credits in the morning, only flies/pins after** |
| Contracts per capital | 1/$10K / 1/$20K → **1/$20K at ≤ 2% max loss** |
| Daily goal vs risk | 1%/day, 2–5%/day (JC) / 2% per trade cap (MTTU) / 55.6% breakeven → **goal is a ceiling** |
| Squeeze length intraday | 13 (Ultra code) / 20–21 canon (`[TFA §2]`) → **13, and (g) tests it** |
| Does 0DTE raise or lower vol? | +9.1% per SD [BHW 2026] / −60 bps [ADEFOV 2026] / no change [Cboe 2023] → **regime-conditional (sign of MM gamma)** |
| VIX1D de-annualization | √252 (business-time methodology) / √365 (calendar) → **252 for VIX1D, 365 for VXN** |
| EM containment | 76% SG / 70% JC / 68% normal → **measure (a)** |
| ITM vs OTM credit | Gambell deep-ITM / JC after 9/18/23 "slightly OTM — ITM needs price movement" → **OTM/ATM default** |
| NDX | "you have to be right" / routine NDX ICs → **SPX first; QQQ for the NDX read** |
| Width today | $10 at SPX 3,700–4,000 → **$15–25 at 6,500** ⟨synthesis⟩ |
| Confirmation stacking | dots→arrows, 1m→2m→3m ATR (Simpler) / stacking votes added nothing in the one measured test (Appendix A) → **one confirm per chart; the ATR sequence is the exit tool** |
| **ATM premium into expiration — Simpler vs Natenberg** (added 2026-08-27) | Simpler sells ATM/ITM credit spreads 8:30–11:30 CT and ATM iron flies at 10:30 CT, Henry's flies target the pin, Gambell's deep-ITM PCS sits at the Combo `[QH §3]` `[SBX §3]` `[AUS §3]` `[SG-notes §B]` / Natenberg: the diffusion model "does not know about the possibility of a gap," so it *undervalues* ATM options as expiration approaches; "the risk is often greater than the reward … An experienced trader will therefore tend to do the opposite of conventional wisdom" — buy the ATM straddle near expiry when it trades below model (3 days out, model .50, market .45), do **not** adjust (deltas are unreliable too), expect to lose most of the time (roulette 1-in-38) and size to what you can lose [Natenberg p.406–407 (398–399) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md]. Partial reconciliation: Simpler's structures are defined-risk (the wing caps the "devastating" case) and are opened intraday after the overnight gap has resolved; and the same book's Ch.15 says index option buyers structurally overpay (IV > HV) [Natenberg p.338 (329) → …natenberg-part4-ch15-18-app.md] — so the ATM near-expiry option is *under*-priced by the model and *over*-priced on average by the market, and which dominates on which day type is empirical → **S6 must answer it with loss distributions per day type, not win rates**: an unhedged short spread has the hedged professional's expectancy with the customer's variance, its P&L is path-dependent and the book gives no distribution for it, and a 9-of-10 hit rate can be negative expectancy [Natenberg p.99–101, 113–114 (88–90, 102–103) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md]. Testable S6 variant: buy the ATM SPXW straddle when its price is below the BS value at VIX1D on event / negative-0DTE-gamma days; low hit rate, fat-tailed P&L, no delta adjustment |
| Gap direction on type E | Simpler "gap up/down → back to the 8 EMA-15m" `[QH §2]` / Chan: index-futures opening gaps continue (FSTX, cascading stops), stock gaps revert [Chan p.174–175 (156–157) → domains/strategy-design/books/chan-2013-algorithmic-trading.md] → **fade only with positive 0DTE gamma at a wall; §7(b) tests both signs** |

**Open questions.** No instructor publishes a 0DTE win rate; SpotGamma publishes no hold/breach rates and no method for VT / Hedge Wall / the 1-Day Move [SG-meth]; HIRO under-counts MID/multi-leg prints; the identity of "10x bars" and Big 3's ADX/DMI period are undisclosed `[B3 §13]` `[QH §2]`; whether Adams et al.'s "0DTE dampens vol" survives the 2024–26 regime; the variance share of the first and last 30 minutes (§7 f); whether JC's 70%/6% straddle numbers are closes or intraday touches `[QH §8]`; VIX expiration handling (silent); the Carter chapters are OCR-pending (Natenberg is distilled — §4.6 — and leaves open the 0.8σ straddle relation, theta's intraday path on expiration day, and whether expiration straddles are +EV net of costs [natenberg-part1-ch01-06.md, natenberg-part4-ch15-18-app.md "Open questions"]); VIX1D history is not in the lake; the ORATS example prompts are UI hints, not studies.

---

## 10. External sources (fetched for revision 1, retained)

| Tag | Source |
|---|---|
| [Cboe VIX1D methodology] | https://cdn.cboe.com/api/global/us_indices/governance/Volatility_Index_Methodology_Cboe_1-Day_Volatility_Index.pdf |
| [Cboe VIX1D launch] | https://ir.cboe.com/news/news-details/2023/Cboe-Global-Markets-Launches-1-Day-Volatility-Index-Designed-to-Measure-Volatility-Over-Current-Trading-Day-04-24-2023/default.aspx |
| [Albers–Kestner 2024] | Finance Research Letters 62 — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4650419 |
| [Cboe Xu 2023-09-08] | https://www.cboe.com/insights/posts/volatility-insights-evaluating-the-market-impact-of-spx-0-dte-options |
| [Cboe Xu 2025-03-03] | https://www.cboe.com/insights/posts/spx-0-dte-options-jumped-to-record-56-share-in-feb/ |
| [Cboe Xu 2025-05-02] | https://www.cboe.com/insights/posts/0-dt-es-decoded-positioning-trends-and-market-impact |
| [Cboe Q3-2025] | https://www.cboe.com/insights/posts/the-state-of-the-options-industry-quarter-three-2025/ |
| [Cboe Schwartz 2025] | https://www.cboe.com/insights/posts/henry-schwartzs-zero-day-spx-iron-condor-strategy-a-deep-dive |
| [Cboe SPX specs] / [Cboe SPX fact sheet] | https://www.cboe.com/tradable_products/sp_500/spx_options/specifications/ ; https://cdn.cboe.com/resources/spx/spx-fact-sheet.pdf |
| [BBG 2023] | Beckmeyer, Branger, Gayda — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4404704 ; https://wp.lancs.ac.uk/fofi2024/files/2024/04/FoFI-2024-146-Leander-Gayda.pdf |
| [DEV 2025] | Dim, Eraker, Vilkov — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4692190 |
| [ADEFOV 2026] | Adams, Dim, Eraker, Fontaine, Ornthanalai, Vilkov — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5641974 ; https://quantpedia.com/do-sp500-0dtes-options-increase-market-volatility/ |
| [BFR 2024] | Bandi, Fusari, Renò — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4503344 ; https://portal.northernfinanceassociation.org/viewp.php?n=2240145012 |
| [BHW 2026] | Brogaard, Han, Won — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4426358 |
| [SEC DERA 2025] | https://www.sec.gov/files/dera-hope-reasonable-prc-2503.pdf |
| [Baltussen 2021] | https://academicweb.nd.edu/~zda/intramom.pdf |
| [GHLZ 2018] | https://alphaarchitect.com/attention-prop-traders-the-first-half-hour-of-trading-predicts-the-last-half-hour/ |
| [ORATS intraday] / [ORATS university] | https://orats.com/intraday-backtester ; https://orats.com/university/custom-backtesting |
| [vocsong] | https://www.vocsong.com/0-dte-backtest/ |
| [SG 0DTE] | https://spotgamma.com/0dte/ |
| [Option Alpha] / [Nasdaq] | https://optionalpha.com/learn/0dte-partial-in-the-money-assignment ; https://www.nasdaq.com/article/automatic-exercise-afterhours-risk-and-other-options-expiration-issues-cm45720 |

---

## Appendix A — Prior attempt (OptionsRR 0DTE track, Jun 2026): NOT ADOPTED by operator judgment

**What it tried** `[ORR/OPTIONSRR_0DTE_PLAYBOOK_COMPLETE]` `[ORR/DISCRETIONARY_PLAYBOOK]`. A three-layer system (MarketState regime header with vol terciles LOW ≤ 0.077 < MID ≤ 0.123 < HIGH on trailing-5-day I:SPX realized vol; a gamma-dashboard gate with DAMPENING / AMPLIFYING / TRANSITION and flow CONFIRMING / DIVERGING / FLAT labels; a 5m execution chart with generated KDE support/resistance levels), one validated entry (KDE-support touch, long, 09:30–10:15 ET: hit 73.3%, path-IC 0.0455, p ≈ 1.5e-10, n = 180 at the 60-min hold), regime pages scaling a +10-point target (+7 LOW / +10 MID / +15–20 HIGH) with an entry-bar-low stop and a 60-min hard max, a frozen-smile structure table (long call captures ≈ 5.5 of a +10 move crossed; a crossed debit vertical +0.07…+0.32 with a 7–9.5-pt breakeven; credit spreads +0.18…+0.23 theta over 60 min), and a 29,450-cell scoreboard of 21 indicators on 2024-06→2026-06 data. The operator's judgment: the track is not the basis for this playbook.

**Lessons that still apply** (they are about method, not about that system):

1. **Descriptive rankings vanish out of sample.** #113: MomentumContinuation delta-1 went from 61.6% hit / +2.11 Sharpe on the discovery window to 50.4% / −0.64 on 7.4 unseen years. Every §3A row and every §7 grid in this document is presumed to fold until it is measured out-of-window.
2. **Stacking simultaneous indicator votes added nothing** (#112: 0 of 320 cells). Hence one confirm per chart (§3A, §9).
3. **The option expression can kill a real underlying edge.** #110 Stage-B: the validated KDE direction, expressed as crossed 0DTE verticals, went net Sharpe −4…−18 at N = 844 (≈ 0.15-pt ATM half-spread × 4 crossings + theta). Hence the fill rules in §3 and the delta-1 fallback in §3A.
4. **A forward paper log is the only validator**: N ≥ 30 logged setups with skips, kill on hit < 55% or cumulative net < 0 `[ORR/…COMPLETE §9]` ⚠ its later LOCK-027 form: judge one-shot at N = 50 and 100 on the Wilson 80% upper bound < 0.55 (the N ≥ 30 rule had a 28.6% false-kill on a true 60% edge) `[ORR/DISCRETIONARY §5]`. Either is stricter than anything in the Simpler material; adopt the Wilson form for §7.
5. **Data hygiene it left behind is reusable**: the I:SPX minute lake, the frozen-smile pricer with its stated error band, the capture store, and `orats_gex_real` (§7).

**Prior measurements to re-test, not rules** (`[ORR/INDICATOR_SCOREBOARD]`; SPY-timed signals, I:SPX points, 60-min hold unless noted; "hit" = direction-right, "reach" = MFE ≥ +10 within the hold; NOT validated):

| Indicator | Chart | Dir | Window | Regime | n | Hit | Reach | MFE med | MAE med | Δ1 Sharpe |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| KdeSupportResistance | 5m | long | OPEN | ALL | 177 | 76% | 75% | +20.4 | −9.1 | +3.52 |
| DailyPivots | 5m | long | OPEN | MID | 50 | 76% | 82% | +17.4 | −7.7 | +5.64 |
| DailyPivots | 15m | long | OPEN | MID | 41 | 78% | 78% | +20.2 | −6.5 | +8.47 |
| KdeSupportResistance | 5m | long | OPEN | LOW | 75 | 79% | 79% | +20.6 | −8.7 | +3.31 |
| DailyPivots | 3m | long | CHARM | MID | 32 | 78% | 72% | +14.7 | −6.5 | +5.14 |
| QuantPivots | 3m | short | MIDDAY | MID | 33 | 67% | 85% | +19.0 | −10.3 | +1.36 |
| HiLoElite | 15m | long | OPEN | MID | 44 | 75% | 70% | +15.6 | −7.6 | +4.29 |
| TenXBars | 15m | long | OPEN | MID | 47 | 74% | 66% | +14.1 | −6.6 | +4.82 |
| TrueMomentumScore | 5m | long | OPEN | MID | 54 | 67% | 67% | +16.1 | −9.3 | +2.45 |
| SamCloud | 5m | long | OPEN | MID | 38 | 68% | 68% | +13.9 | −7.7 | +2.02 |

Negative prior measurements worth remembering before spending a test slot: SqueezeUltra 15m short 43–49% hit; SqueezeUltra 3m/5m in the CHARM and POWER windows reach ≤ 22–34% at 60 min and hit 30–47%; the daily-21 squeeze length was not better than 13 (44–53%); Turtle / Chande-Donchian shorts in LOW vol were 51–53% at n = 231–344 `[ORR/INDICATOR_SCOREBOARD]`. These are §7(j).

*Everything above the §7 line is a hypothesis until one of those runs; the desk trades the §3 defaults at ≤ 2% per trade, type-A/B credits only, while the research engine measures them `[RP §9]` `[QDP §3]`.*
