# Options Flow Secrets Elite — distilled notes

Distilled 2026-08-26. **What the archive actually contains** (3 PDFs + 1 zip of 5 screenshots): John Carter's generic trading plan, John Carter's strategy risk gauge, and a SpotGamma-based TSLA trade write-up by Doug Pless (SpotGamma). **The archive does not contain the class deck.** There is no material on sweeps vs blocks, bid/ask-side classification, open-interest-vs-volume tests, premium/size thresholds for "unusual activity," or any flow-scanner product (no Unusual Whales / FlowAlgo / Cheddar Flow / TOS "Options Time & Sales" screenshots). Every "flow" statement below is HIRO-based dealer-hedging flow, not tape-reading of individual prints. Treat the flow-reading questions as **open (§13)**.

**Sources and tags**
- `[PLAN pN]` = "John's General Trading Plan.pdf", 3 pp (InDesign, created 2020-09-17; identical copy ships with Sandbox / Quick Hits / Triple Squeeze archives).
- `[GAUGE pN]` = "John-Strategy Risk Gauge.pdf", 2 pp (printed "Page | 13–14", an excerpt from a larger workbook).
- `[TSLA pN]` = "Trade Analysis - TSLA - 11-06-2023 (1).pdf", 6 pp, author metadata Doug Pless, created 2023-12-09. Same event as SpotGamma Bootcamp Case Study #4 (see simpler-spotgamma-course-notes.md §B).
- `[IMG n]` = the zip's screenshots: 01 Equity Hub History, 02 Put & Call Impact, 03 HIRO chart, 04 SpotGamma Dashboard alerts, 05 dxFeed Bookmap.

---

## 1. Thesis

- Carter: "Go into looking at the market without a bias – look at what the charts and internals are telling me and then go from there. Trying to impose my will on the market is pointless." `[PLAN p1]` "My trading relies on the Squeeze. I find it's best to only trade when I have a Squeeze forming." `[PLAN p3]`
- Pless: "Market maker hedging flow can have a significant impact on order flow in many stocks and is often a good confirmation of price direction." `[TSLA p2]` The flow that matters is the dealer's forced hedge, read through HIRO, not the customer print itself.
- Combination as taught: overnight positioning (Equity Hub levels, day-over-day changes) sets a bias; real-time HIRO plus order flow at a level triggers the trade `[TSLA p1–4]`.

## 2. Setup definition

**Carter's setups** `[PLAN p2]`: squeezes on any time frame; reversion to the mean in a trending market; fade the gap; high short interest with squeezes. Entry rules: "1. There has to be a Squeeze. A monthly or weekly Squeeze is a bonus. 2. Price above the 34-period moving average. 3. Stacked moving averages on the daily time frame chart. 4. If it's trading within 10% of 52-week or all-time highs, this is an especially good setup." Timeframes: "all time frames, my favorites being the Daily and the 30 minute charts. I also like the 195 minute chart." Markets: "futures, indexes, options, options on futures and indexes, and stocks" `[PLAN p1]`.

**SpotGamma levels as defined in the write-up** `[TSLA p1]`:
- Key Gamma Strike = strike with the largest total gamma; "often acts as support or resistance"; "SpotGamma studies suggest that the movement of the Key Gamma Strike is correlated to stock performance."
- Key Delta Strike = strike with the largest total delta; ITM at expiration "can signal a potential reversal … due to market makers' unwinding large hedges."
- Hedge Wall = "proprietary SpotGamma level where the largest change in gamma is detected … major support or resistance."
- Put Wall = largest net negative gamma; support; "A shift higher is often a bullish signal."
- Call Wall = largest net positive gamma; resistance; "traders' expectations for the upper end of price movement. A shift higher is often a bullish signal. A shift lower can be a bearish signal."
- Composite View = SG Momentum Indicator (rate of change of gamma by price); high = gamma changes rapidly = "higher expected volatility."
- Put & Call Impact = call vs put notional gamma by price; steeper line = faster gamma change.
- HIRO = "the market maker hedging impact of options trades," watched "after the RTH open for the stocks that I plan to trade during the day" `[TSLA p2]`.

**Pless daily routine** `[TSLA p1–2]`: open the Equity Hub watchlist → compare Key Gamma Strike, Key Delta Strike, Hedge Wall, Call Wall, Put Wall with the previous day → read Composite View and Put & Call Impact → form a thesis and directional bias → watch HIRO after the open. Watchlist `[TSLA p6, image]`: AAPL, AMD, AMZN, GOOGL, IWM, META, MSFT, NDX, NFLX, NVDA, QQQ, S&P 500, S&P E-mini, SPX, SPY, TSLA (16 names).

## 3. Entry rules

- Bias: Call Wall shift 220 → 225 overnight = "slightly bullish" `[TSLA p3]`; high rate of change of notional gamma between ~190 and ~240 = expect "higher volatility and a wide trading range" `[TSLA p3]`.
- Trigger (the actual rule set, numbered on the Bookmap image `[IMG 5]`): "1. TSLA reverses lower at the 225 SpotGamma Call Wall. 2. Traders sell calls and buy puts as shown by SpotGamma HIRO. 3. HIRO Flow Alert signals significant options activity. 4. Aggressive sellers move TSLA lower. 5. Primary targets at 220 Key Gamma Strike and 215 Hedge Wall."
- Sequencing: TSLA gapped up, opened 223.98, resistance at 226 "just above the 225 Call Wall"; "Around 9:40 am ET, TSLA reversed lower below the 225 Call Wall"; "A few seconds before the reversal, a HIRO Flow Alert signaled significant options activity" (Dashboard alert stamped Mon Nov 6, 9:39:50 AM `[IMG 4]`); "options traders began taking negative delta positions (selling calls and buying puts) … Market makers were taking the opposite side … they had to sell TSLA stock to hedge their delta exposure" `[TSLA p4]`.
- Entries: "several opportunities to enter short positions … shown on the Bookmap chart with label 4" — retests of ~224.5, ~221.5 and ~220.5 after the rejection `[TSLA p5; IMG 5]`. Instruments: "buying a put, buying a put spread, or selling a call spread" `[TSLA p5]`.
- Rule that falls out of the example: **real-time HIRO overrides the pre-market level bias** (bias was slightly bullish, trade was short).
- Carter's own entry note: "There has to be a Squeeze" `[PLAN p2]` — the TSLA case has no squeeze condition at all.

## 4. Exit rules

- Targets = the next SpotGamma levels below: 220 Key Gamma Strike, then 215 Hedge Wall `[TSLA p5]`. On the HIRO chart TSLA traded from ~226 at 9:40 to the 215 Hedge Wall between ~13:20 and 14:10 `[IMG 3]`.
- Carter: stops "right outside the 2 ATR band on a daily chart"; exits on Fibonacci extensions and "signs from my indicators that the move is weakening" `[PLAN p2]`. No intraday stop rule is stated for the TSLA trade.

## 5. Position sizing & risk

- Carter `[PLAN p2]`: "My default risk for a trade is 5% of my account. I don't let the trade go to max loss, but 5% is what I would be willing to risk going into a trade. I will go bigger as well." Goals: larger account "2.5% to 5% weekly, and wire out 2.5%" `[PLAN p1]`.
- Gauge `[GAUGE p1]`: target "120% gain on his account per year … 2.3% growth per week, adjusting risk and position size each week." New/conservative ≤1–2% per trade; intermediate ≤2.5%; experienced/aggressive ≤5%; "don't have more than 20% of your account at risk at any given time, which means sitting largely in cash"; "not more than about 8 positions at a time." "He does break his own risk parameters from time to time … but he does not recommend that others do that."
- Note the inconsistency: 2.3%/week compounds to (1.023)^52 − 1 ≈ 226%, not 120%; 120%/yr ≈ 1.5%/week compounded or 2.3%/week simple. `[GAUGE p1]`

## 6. Options structure preferences

Risk ladder `[GAUGE p2]` (8 = most risky → 1 = least):
8. Buy OTM calls/puts — "never advocates … with one exception, earnings season" (looking for "a price and IV run").
7. Buy ITM calls — "delta .70 calls … on his highest probability setups."
6. Buy ITM debit spreads (best for small accounts) — for a "good" setup that isn't "great"; "less affected by sideways movement."
5. Sell ATM credit spreads (small accounts) — "the best way to conservatively play a directional setup … theta positive"; coupled with long calls on favourite plays.
4. Sell ATM iron flies — "in the absence of directional signs, coupled with support and resistance zones and open interest."
3. Sell 1 SD OTM credit spreads — occasionally.
2. Sell 2 SD OTM credit spreads — rarely, "income generating plays placed in a sideways market."
1. Buy/sell stock — "from time to time … especially after hours."
TSLA case structures: long put, put debit spread, or short call spread `[TSLA p5]`. No DTE, delta, or IV-condition guidance in the archive.

## 7. Scans / watchlists / checklists

- Pless SpotGamma watchlist (16 tickers) `[TSLA p6]`; Equity Hub History table columns: Trade Date, Previous Close, Key Gamma Strike, Key Delta Strike, Hedge Wall, Call Wall, Put Wall, Call Gamma, Put Gamma, Next Expiry Gamma %, Next Expiry Delta %, Top Gamma Expiry, Top Delta Expiry `[IMG 1]`.
- Carter's plan checklist `[PLAN p2]` (same four entry rules as §2). Daily journal: "notes each day on how the day went, if I made any trading mistakes, went too big on a trade, traded when the setup wasn't ideal" `[PLAN p3]`.
- Carter's "Golden Rules": "Don't be a dick for a tick. When you get the chance, feed the ducks. Don't lose your ass on a Friday." `[PLAN p3]`
- No flow scan, no unusual-activity filter, no sweep/block screen anywhere in the archive.

## 8. Numbers & statistics quoted

| Item | Value | Source |
|---|---|---|
| TSLA levels 11/3 → 11/6/2023 | Key Gamma 220→220; Key Delta 200→200; Hedge Wall 215→215; Call Wall **220→225**; Put Wall 200→200 | `[TSLA p2]` |
| 10-day Equity Hub history | Prev close 11/6 $219.96, 11/3 $218.53, 11/2 $205.74, 11/1 $200.84, 10/31 $197.32; Key Delta Strike 95 through 11/2 then 200; Call Wall alternated 220/225/300 (300 on 10/24 and 10/26); Call Gamma −362M / Put Gamma −298M on 11/6 (−502M / −370M on 11/3); Next-expiry gamma 19.82% (11/6) vs 32.72% (11/3), next-expiry delta 7.83% vs 16.10%; top gamma expiry 11/10/2023, top delta expiry 01/17/2025 | `[IMG 1]` |
| Fast-gamma zone | ~190–240 | `[TSLA p3]` |
| Open / rejection | open 223.98; high ~226; reversal ~9:40 ET; Flow Alert 9:39:50 ET | `[TSLA p4; IMG 4]` |
| HIRO path | ≈ +80M at 9:35 → ≈ −279.4M by ~14:30 (right axis −400M…+400M) | `[IMG 3]` |
| Bookmap tabs | ESZ3, NQZ3 (Rithmic) + AAPL, AMD, AMZN, GOOGL, META, MSFT, NFLX, NVDA, QQQ, SPY, TSLA (dxFeed); order-book +35%, volume +02% | `[IMG 5]` |
| Carter risk | 5% default per trade; 2.5–5%/week goal; wire 2.5% | `[PLAN p1–2]` |
| Gauge | 120%/yr; 2.3%/wk; 1–2% / 2.5% / 5% per trade tiers; ≤20% at risk; ≤8 positions | `[GAUGE p1]` |

All TSLA figures are a single-day anecdote; no hit rate, sample size, or P&L is reported. The "SpotGamma studies suggest" claim about Key Gamma Strike movement is uncited `[TSLA p1]`.

## 9. Worked example — TSLA 2023-11-06

Planning: only the Call Wall changed (220→225) → slightly bullish; Put & Call Impact showed call notional gamma dominant across most strikes and above the 215 Hedge Wall, with fast gamma change 190–240 → expect a wide range `[TSLA p2–3; IMG 2]`. Execution: gap up to 223.98, stall at 226, HIRO Flow Alert 9:39:50, price breaks back under 225 while HIRO turns negative (traders selling calls / buying puts; dealers selling stock) `[TSLA p4]`; shorts on the retests (Bookmap label 4); targets 220 then 215, both reached intraday `[TSLA p5; IMG 3, IMG 5]`. Takeaways: "The 225 Call Wall did its job and acted as resistance as expected. HIRO provided a clear signal … The HIRO Flow Alert provided a timely alert" `[TSLA p6]`. Products: SpotGamma Alpha + HIRO ("available exclusively with an Alpha subscription") `[TSLA p6]`.

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping)

- **SpotGamma is the content.** The direct mapping is: Equity Hub levels → pre-market bias and target ladder; HIRO sign and slope → confirmation of who is forced to hedge; Flow Alert → attention trigger. The "sweep/block" style of flow reading the class title implies would map to HIRO only in aggregate: a large ask-side call sweep shows up as a positive HIRO impulse (dealers short calls buy stock), a bid-side call sale or ask-side put buy as a negative impulse — HIRO nets them, so it cannot tell you *which* print did it. What HIRO adds over a tape scanner is the dealer-side sign; what it loses is size/strike granularity. The SpotGamma dashboard's Flow Data table (Side = ASK/BID/MID, Spread flag per print — see skills/spotgamma/references/methodology-and-critiques.md §4) is the closest thing in the stack to a sweep/block tape and is where a per-print rule set would have to be built.
- **ORATS**: strikes-chain volume and open interest per strike give the OI-vs-volume test the archive lacks (volume > OI at a strike = new positioning); the ORATS summaries' put/call volume and IV-change fields can flag the "price and IV run" Carter wants for earnings OTM buys `[GAUGE p2]`; the risk ladder's 1 SD / 2 SD credit spreads come straight from ORATS expected-move / delta fields.
- **TrendSpider**: Carter's four entry rules (squeeze, >34 MA, stacked 8/21/34/55 on daily, within 10% of 52-week high) are a one-line scan; alerts on price touching a SpotGamma level can be built as horizontal-line alerts refreshed daily from the Equity Hub export; the Bookmap "aggressive sellers" step has no TrendSpider equivalent (needs footprint/CVD data).

## 11. Testable hypotheses

1. **Call Wall rejection**: on days a single stock (TSLA/AAPL/NVDA/AMZN/META) opens within 1% below its Call Wall and trades through it in the first 30 minutes, the close is back below the Call Wall in > 60% of cases (test 2022–2025 with archived SG levels).
2. **HIRO sign at rejection**: conditional on (1), days where HIRO is below zero 15 minutes after the rejection reach the Key Gamma Strike before 12:00 ET more often than days where HIRO stays positive.
3. **Overnight Call Wall shift as bias**: a Call Wall shift higher overnight predicts a positive open-to-close return with probability not distinguishable from 50% (the archive's own case had a bullish bias and a down day; test whether the level shift has any standalone edge).
4. **Flow Alert lead time**: HIRO Flow Alerts precede 1-minute price reversals of ≥ 0.5% within the next 5 minutes at a rate above the base rate of such reversals at random minutes.
5. **Level-to-level targets**: after a confirmed rejection at the Call Wall, the Key Gamma Strike is touched the same day > 70% of the time and the Hedge Wall > 40% (calibrate the target ladder).
6. **Carter rule 4**: squeezes on names within 10% of 52-week highs fire long more often than squeezes elsewhere (S&P 500, daily, 2015–2025).
7. **Risk ladder ordering**: over 12 months of Simpler-style directional signals, realized P&L variance per dollar of premium is monotonic in the gauge ranking 8→1 (checks whether "ITM debit spread is safer than ITM call" holds empirically).

## 12. Contradictions with other Simpler material or textbooks

- Carter's plan says price above the **34**-period MA `[PLAN p2]`; his 2026 "JC Trading Checklist" says above the **55** on p.2 and above the **34** on p.5 (see scanner-watchlist-building.md §12). Taylor Horton's Big 3 keys everything to the 21 EMA.
- Carter: "There has to be a Squeeze" `[PLAN p2]`; the only trade in this archive is a level/flow trade with no squeeze.
- Gauge growth arithmetic (2.3%/week vs 120%/year) does not reconcile `[GAUGE p1]`.
- Gauge says Carter "never advocates buying out of the money options" `[GAUGE p2]`, yet the Big 3 and Ultra classes and Carter's own Quick Hits material trade OTM verticals/butterflies routinely.
- Textbook order-flow reading (Options Time & Sales: trade at/above ask = buyer-initiated; at/below bid = seller-initiated; volume > OI = opening) is absent; HIRO's "traders sell calls and buy puts" is SpotGamma's inference from the same at-ask/at-bid classification applied to every print, then delta-weighted — the write-up never says so.
- Per SpotGamma's support docs (skills/spotgamma/references/methodology-and-critiques.md §4), HIRO signs prints by vendor aggressor metadata (ask = buyer, bid = seller, midpoint = undetermined) and delta-weights them; it does not know whether a print opens or closes a position. The write-up's "traders began taking negative delta positions" therefore assumes opening trades — an inference, not an observation.

## 13. Undisclosed / open questions

- The actual class deck ("Options Flow Secrets") is missing: no definitions of sweep, block, split, multi-leg; no premium/size thresholds; no ask-side/bid-side rule; no OI-vs-volume rule; no repeat-hit or "follow the whale" logic; no scanner named. Need the class recording or slides to answer the brief.
- HIRO internals: lookback/normalisation, whether "All / Next Expiry / Retail" tabs `[IMG 3]` were used, and what triggers a "Flow Alert" (threshold unknown).
- Doug Pless's own position size, stop, and realised P&L for the TSLA trade.
- Whether Carter's 5%-per-trade default is on premium paid or on defined max loss.
- The larger workbook the risk gauge is excerpted from (pages 13–14) — pages 1–12 not in the archive.
