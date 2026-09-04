# Butterfly series (operator notes, 2026) + Gambell × SpotGamma webinar (2024-11-21) — distilled notes

Distilled 2026-09-04. Two unrelated artefacts filed together: (a) the operator's own notes from a **three-part Simpler butterfly series**, (b) an OCR of a **36-page Henry Gambell × SpotGamma webinar deck**. **The webinar contains no butterfly** — every trade in it is a vertical or a naked long call. The only overlap is the *level* a fly would be centred on.

**Sources and tags**
- `[INTRO]` = "Intro to Flys.txt" — "Intro To Butterflys", session 1 of 3, no date, instructor not named.
- `[INTER]` = "intermediate fly notes.txt" — session 2 ("Be sure to watch the intro session recorded last week first").
- `[ADV]` = "Advanced Flys 3.25.26.txt" — session 3, **2026-03-25**; ends with a "Full class recap" selection table.
- `[SGW pN]` = "11_21_24_HG_SG_Webinar.txt", OCR of 36 slides, "Using Spot Gamma **With Henry Gambell of Simpler Trading**", captures 2024-11-19 → 11-21. Slides are screenshots; numeric tables OCR'd partially, flagged where so.
- Cross-refs: `[BF p.N]` = `courses/henry-butterfly.md`; `[SG-notes §N]` = `domains/technical-systems/simpler-spotgamma-course-notes.md`; `[ZDP]` = `docs/ZERO_DTE_PLAYBOOK.md`; `[RP]` = `docs/REGIME_PLAYBOOK.md`; `[NAT p.N]` = `domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md`.

Attribution warning: `[INTRO/INTER/ADV]` are **the operator's paraphrase**, not a transcript. No instructor is named; `[ADV]` twice cites "**Squeeze Ultra**" (John Carter's indicator, `[ATLAS row 11]`), so the series is not necessarily Gambell's — §13.

---

## 1. Thesis

"Flys are a strategy where we BOTH BUY and SELL a spread. Think of it as a debit spread + a credit spread joined together" `[INTRO]`. Purpose: "construct a trade where we think there is limited up OR downside, which allows us to pay a **lower debit** (compared to a call or a single debit vertical) and often times, allows us to BENEFIT/PROFIT from the passage of time (Theta)". Framing: "this is NOT a classroom. This is NOT theory … execute exactly the plan you want to execute."

The gap with prior art is there from the first line: this series is a **debit** strategy buying cheap directional exposure; `[BF p.23]` is a **credit** strategy ("Regardless of how small it is, start the trade with a credit") — §12.

## 2. Setup definition (exact conditions)

Four screens, repeated verbatim in `[INTRO]` and `[ADV]`:
1. **High liquidity** — "instead of a call/put or even vertical (2 options) … the fly will have (4 options) so if you're looking at something that's illiquid now its illiquid × 4 (suboptimal)".
2. **Higher than normal IV** — "it makes SELLING THE CENTER STRIKE JUICIER … higher IV results in higher credit for the center strike that was sold".
3. **Psychological round numbers (100, 500, 50)** — wanted because they attract (4).
4. **High open interest** — "this allows us to approximate where to place the center strike".

`[INTER]` adds: "Good setup, high liquidity, high/moderate IV, high open interest, technical support/resistance, expected move, psychological levels."

**Body placement:** "Try to place the center strike of your flys where you see confluences of support or resistance. This purely technical. Also, use the **expected move** … Also use **OPEN INTEREST**" `[INTRO]`.

**Greeks:** "Flys will usually have POSITIVE THETA, NEGATIVE VEGA … we benefit/profit from … the passage of time, and volatility down" `[INTRO]` — matches `[NAT p.169–171]` exactly.

**Regime condition (not in `[BF]`):** "higher IV will be better for INITIATING BUTTERFLYS … the best will be if you can INITIATE the fly with HIGH IV, anticipating a DROP in IV … what you typically don't want to do is put on a standard fly when you EXPECT HIGHER IV … this means that **BULLISH markets are more conducive to proper flys** … Because IV usually drops in bullish markets, and RISES in bearish markets" `[INTER]`.

**Earnings veto:** "DOING FLYS INTO EARNINGS IS SUBOPTIMAL … Because IV WILL RISE into the report … hitting your Vega input" `[INTRO]` — same rule as `[BF p.11]`.

## 3. Entry rules (strike selection and construction)

- **Order of operations:** "Start by finding the center strike and work backwards… Once you have the center strike isolated, typically I will do **delta 50 CALL/PUT as the long**, and then **equidistance on the wing**" `[INTRO]`. Two inputs (body from technical/OI/EM; long at ATM) fix the whole structure — wing width is *derived*, not chosen.
- **Width:** "**WIDER IS BETTER** … as wide as you can within your risk tolerance and budget…. I would rather have **LESS CONTRACTS and WIDER WINGS** than narrow" `[INTRO]`; "the higher the IV the wider the wings usually" `[INTER]`.
- **DTE:** "The sweet spot for flys (in most cases) is around **14-21 days** … That is when THETA DECAY will hit the CENTER the hardest" `[INTRO]`; "**decay 21 days good rule of thumb** — 21 days is where IV starts to really decay" `[INTER]`.
- **Debit target:** none. The only pricing rule in the three files is for the unbalanced fly — "**credit in / credit out** as a general rule of thumb is a good way to start" `[ADV]`.
- **Risk/reward:** "The risk to reward on a basic butterfly is the width of the wings minus the debit paid" `[INTRO]`. ⟨As written this is wrong: width − debit is *max profit*, risk is the debit, R:R = (width − debit)/debit.⟩

### 3a. The five structures and when to use each `[ADV, "Full class recap"]`

| Structure | Legs | Use when (verbatim) |
|---|---|---|
| **Standard** | 1/2/1 equidistant, e.g. 90/100/110 | "the setup is a bit slower and the center strike has more confluences of S/R (technical S/R, psychological levels, high OI)" |
| **Broken wing (BWF)** | upper wing narrowed, e.g. 90/100/**105** | "the setup is faster, works better as a directional trade, can be used as a good proxy for calls, call debits, put credits … with directional trades and **Squeeze Ultra**" |
| **OTM standard & BW** | body away from spot | "the setup is very fast, very strong… great proxy for calls, call debits, when combined with the **Squeeze Ultra + additional signals** … a good conservative strategy that will act as a proxy for more aggressive directional things like calls/cds" |
| **Broken wing on the risk side** | wing broken on the *other* side | "when the center strike is **The Great Wall of China**. These allow lots of theta and movement UNDER the center strike, but the risk is on the other side, be careful with this strategy unless you have a very strong center strike to use as a barrier" |
| **Unbalanced fly** | **+1 / −3 / +2**, calls or puts | "when trying to **PIN a key level** … gives additional ways to win at the center strike; credit in/credit out" |

Trade-offs stated:
- Standard fails when you are "too right": on 90/100/110, "if price were to close at 120, that trade would lose 100% of its value… so you got the direction right, but lost the trade" `[INTER]`.
- BWF "removes the problem of being 'too right' and can still make money even if price closes **above the UPPER WING** much less the body." Cost: "**HIGHER DEBIT — LOWER THETA**" `[INTER]`.
- Standard-vs-BWF: "Standard if you do not expect a large move and/or do not need insurance above your level… broken wing if you think it can really directionally go. If something is **high beta** (moves a bunch), **high IV** and has an **IDEAL SQZ** … err on the side of breaking the wing. The stronger and more directional the setup … **ERR on the side of BWF**" `[INTER]`.
- Unbalanced (+1/−3/+2): "CREDIT RECEIVED instead of a DEBIT PAID … multiple ways to win, even beyond just simply KEEPING THE INITIAL CREDIT. What's the catch? … you can lose disproportionately … **not uncommon to see something like a $1 credit for the fly, $5 risk**" `[ADV]` [claimed].
- BW on the risk side: "**CHEAPER** than STANDARD FLYS… **MORE THETA BURN** … **Higher Buying power requirements**… need a bigger account AND … **risk beyond the debit paid**" `[ADV]`.

## 4. Exit rules

**None in the material.** No target %, stop, time stop, roll or adjustment rule in any of the three files. `[INTER]` raises the question and leaves it open — "What happens if you get there too early? Effect on Greeks, p/l, what to do how to adjust?" — and `[INTRO]` lists "What if it goes through the center strike? (Most asked question)" followed only by the word "**Answered**".

Same hole as `[BF §4]`: the desk has **zero recorded exit rule for a swing butterfly**. The only fly exits in the library are 0DTE — iron fly 8.00 → 6.00 bought back 13:30–14:00 CT, BWB at the pin from ~12:30 CT `[ZDP §3.1, §5]` — plus Gambell's Sep-2022 SPX BWB held to settlement `[BF §4]`.

## 5. Position sizing & risk

Nothing quantitative: "as wide as you can within your risk tolerance and budget", prefer "LESS CONTRACTS and WIDER WINGS" `[INTRO]`, and the risk-side BWF "need[s] a bigger account" `[ADV]`. No % of account, contracts-per-capital or max-loss cap, so desk defaults apply unchanged — 2% per trade / 1 spread per $20K as the *outer* cap, inner size by margin for error (break-even IV − `orFcst20d`, in vol points) `[RP §8]`. "Wider, fewer contracts" is `[NAT p.158]`'s instinct: "A trader should never confuse size and risk. Risk often depends on the characteristics of the strategy, not on the size in which the strategy is executed."

## 6. Options structure preferences (summary)

Body at a technical/OI/psychological level ∩ expected move; lower long at **Δ50**; wings equidistant, as wide as budget allows, wider when IV is high; **14–21 DTE**; open in high IV expecting an IV drop; never through earnings; five structures chosen by setup speed and directional conviction (§3a). Calls or puts — the unbalanced variant is "EITHER CALLS or PUTS" `[ADV]`.

## 7. Scans / checklists

None in the fly notes. The webinar shows SpotGamma screens instead:
- **Squeeze Scanner**, verbatim: "highlights stocks that have potential for an explosive upside move based on **short interest, gamma levels, options volume, and a proprietary SpotGamma formula**" `[SGW p25, p29]`. Columns: Current Price, Stock Volume, Earnings Date, Key Gamma Strike, Key Delta Strike, Hedge Wall, Call Wall, Put Wall, Next Expiry Gamma %, Next Expiry Delta %, Top Gamma / Top Delta Expiry. Cells largely OCR-lost; Next-Expiry-Gamma % ran 25.1–41.1% on all 15 rows.
- **Equity Hub history** (unlabelled name, ≈$225–229, 2024-11-12 → 11-21): Key Gamma Strike **230** every day; Call Wall 230 → 250 (11/18) → 235; Put Wall **220** every day; Next Expiry Gamma % 32.6/31.9/32.3/**37.2%** before the 11/15 OPEX then 9.5/13.7/15.2/16.0% after, Top Gamma Expiry rolling to 2024-12-20; Call Gamma −737M → −948M `[SGW p24]`. ⟨The gamma-% collapse across OPEX is the deck's cleanest quantitative object: a fly's pin thesis is only as strong as the share of gamma expiring in its own series.⟩
- Squeeze Candidates / VRP panel: RDDT, ASTS, SHOP, UPST, all 2024-11-22 `[SGW p9]`. TTM Squeeze settings: BB (CLOSE, 20, 2.0, SIMPLE) vs KC (0, 1.5, 20, CLOSE, SIMPLE, SIMPLE), Momentum (12, CLOSE, no) `[SGW p27]`.

## 8. Numbers & statistics quoted

Fly notes: 90/100/110 and 90/100/105 (illustrative), close at 120 = −100%, +1/−3/+2, "$1 credit for the fly, $5 risk" [claimed], 14–21 DTE, 21 days, Δ50, round numbers 100/500/50. **No win rate, no sample size, no P&L, no backtest anywhere in the three files.**

**Webinar level panel** (ToS, 2024-11-20 07:52) — /ES then SPX `[SGW p13]`: Reference Price $5,917.49 / $5,893; **SG Gamma Index™ −0.078**; **SG Implied 1-Day Move 0.62%**, 5-Day **1.95%**; **Volatility Trigger™ $5,919.49 / $5,895**; **Absolute Gamma Strike $6,024.49 / $6,000**; **Call Wall** same values; **Put Wall $5,824.49 / $5,800**; **Zero Gamma $5,859** (SPX). Implied 1-Day High/Low shown as "InPMnote". Elsewhere: SG implied 1d Move Low 5,902.71 (5,880.00 / 5,860.00 beneath) `[SGW p9]`; NFLX 2024-11-18 price $902.81, **Key Gamma Strike 900**, HIRO **122M**, 30-day HIRO range **−354M : 321M** `[SGW p30]`; /ES 1-minute **ATR 3.2** `[SGW p18, p20]`; VIX 16.65 / 16.71 `[SGW p14, p29]`. Slide 15's result banner is OCR-destroyed ("…AS7o in less than an Nour") — some percentage "in less than an hour"; **do not quote a number**. SpotGamma Alpha (Annual) purchases 2022-06-22, 2022-12-06, 2023-12-06 `[SGW p7]`.

## 9. Worked examples

**Fly notes:** three examples named, none developed — "XOM example", "QQQ bwf example" `[INTER]`, "Real world example" `[INTRO]`. No entries, prices or outcomes were written down.

**Webinar, SPX 0DTE 2024-11-20 — the only complete blotter, 12 fills** `[SGW p19, p32]` (all 20-Nov-24 weeklies, ET):
- 09:21:44 open −5 **5865P** / +5 **5845P** @ **7.25 credit** (20-wide) → 10:46:07 closed @ **2.25 debit** = **+5.00 × 5**.
- 09:32:03 open +3 **5895C** @ **5.50** → scaled out 09:58:44 @ 8.20, 10:51:22 @ 10.80, 10:59:37 @ **11.80**.
- 12:26:44 open +1 5895C @ 4.80 → 14:00:10 out @ **1.20** (−3.60, the day's only loser); 13:33:55 open +1 **5885C** @ 3.20 → 13:43:11 out @ **7.40**.
- 14:11:48 open −1 **5900P** / +1 **5890P** @ **3.52 credit** (10-wide) → 14:31:02 closed @ **2.20 debit** = +1.32.

Structures: put credit spreads and outright 0DTE calls, scaled out in thirds. **No butterfly, no ratio, no unbalanced fly appears anywhere in the deck.**

**SPX 2024-11-21 order tickets (partially OCR'd)** `[SGW p23]`: four verticals, two legible — `#352668359` −10 Nov21 **5915** / +10 **5885**, `#352663198` +5 Nov21 **5925** / +5 **5870**; annotations "40 contracts 30 wide / good for 2.20 per" and "5 contracts 55 wide / good for 0.00 per" (5885→5915 = 30 wide; 5870→5925 = 55 wide). ⟨The two nest, which is condor/fly-shaped arithmetic — but the OCR gives neither signs nor option type for every leg; do not record this as a fly.⟩

**Rules given around those trades:**
- Founder's Notes: 11-20 "a pop in vol, with the VIX at 16.65 … lack of put protection … would in turn generate negative dealer gamma … **we are now flipping to risk-off on a break <5,850 (vs 5,800)**" `[p14]`; 11-21 "gamma shows as **mildly positive**, with **5,900 as the key support/resistance 'pivot'**. We look to remain **long of equities if/when SPX > 5,900**, with no major resistance to 6,000" `[p23]`; chart annotation "**Gamma Resistance – Long Above ($5900)**" `[p16]`.
- Level taxonomy: "the first thing to note is that this is the **Vol Trigger**, and it's going to act **different than a typical gamma strike, or something like a Zero Gamma level**" `[p16]`.
- Filtering which levels hold → the **ATR Trailing Stop** (`http://tos.mx/3XJPY3K`): "SPX continues to sell off, and does hold the Zero Gamma level, but **how do we filter out which levels will work and which ones won't?** … I'd like to introduce you to the ATR Trailing Stop" `[p16, p22]`; "/ES 1m shifts to a sale, might give it the 2m or into the European close" `[p18]`; "Vol Trigger / Targets are then promptly met"; "European Close triggers another bullish ATR shift" `[p21]`.
- HIRO/TRACE: "HIRO really perking up while SPX trades sideways usually has me thinking that **SPX needs to catch up**"; "negative gamma up to [59]95 should help price move up to that" `[p31]`; "**Two negative gamma strikes were resting between current price and [59]45**, so I thought we might be able to have a sharp move up into that strike" `[p33]`; "Since this is all **short term Flow**, I'm more inclined to **play the most immediate contract**" `[p30]`. Kochuba's convention: "**Assume I'm talking spx cash unless I specify otherwise**" `[p8]`.

## 10. Where SpotGamma / ORATS / TrendSpider plug in ⟨notes-writer's mapping⟩

- **SpotGamma → body placement.** `[INTRO]`'s three body inputs — "confluences of S/R", "expected move", "OPEN INTEREST" — map onto Key/Absolute Gamma Strike (largest total gamma, S/R), the SG Implied 1-/5-Day Move, and the Call/Put Wall `[SG-notes §35]`. So "high-OI round number" = **Key Gamma Strike**; "expected move" = SG's close-anchored Implied Move *or* the desk's open-anchored VIX1D rail `[ZDP §4.1]` — different objects, plot both.
- **The webinar constrains that mapping:** Vol Trigger "is going to act different than a typical gamma strike" `[SGW p16]`. A fly body belongs on a *pin* level (Key/Absolute Gamma, a wall inside the EM), never on the gamma-flip level, which is a regime boundary — as `[ZDP §3.1]` already says ("a wall inside ±1 EM is a pin, outside is a fence").
- **ORATS → everything else.** `hist-eod-strikes` per (tradeDate, expirDate, strike): `{call,put}{BidPrice,AskPrice}` (debit at mid *and* natural), `{call,put}MidIv` + `smvVol` (the IV gate), `delta` (Δ50 rule directly executable), `gamma`, `theta`, `vega`, `{call,put}OpenInterest` (OI gate). Entry-IV gate → `iv30d/orFcst20d > 1.15` `[RP §1b]`; earnings veto → `wksNextErn`/`nextErnTod`.
- **The desk's dealer-gamma proxy** (`data/s2_gamma_regime.parquet`, 8 tickers 2007→2026-06; `s2_gex_strikes`) supplies both the regime label `[INTER]`'s bullish-market rule needs and a Key-Gamma analogue back to 2007 — SpotGamma has no backfill `[S2 RESULTS]`. TrendSpider is not needed; "IDEAL SQZ" is the Squeeze Ultra tier-2 definition `[ATLAS row 102]`.

## 11. Testable hypotheses (event-defined; lake = ORATS strikes 2007→2026-06-24 + S2 gamma regime)

Universe: SPX/SPXW complex, SPY, QQQ, NDX, IWM. Prices = ORATS `{call,put}{BidPrice,AskPrice}` mid, with a natural-price rerun. P&L as **return-on-debit at expiry**, reported as a distribution, never a hit rate `[ZDP §3]`.

1. **Key-Gamma pin.** Event: each (name, t) where the S2 profile's max-|gamma| strike is K. Open a 1/2/1, body K, wings ±W ∈ {1%, 2%, 3%} of spot, expiry nearest 21 DTE. Outcome: P(settlement ∈ K ± W) and return-on-debit, by regime bucket. **Null:** P equals that of the same fly at the strike nearest spot, and of a random strike matched on |delta| — Key Gamma carries no pin information beyond moneyness.
2. **14–21 vs 50 DTE** (`[INTRO]` vs `[BF p.11]`, head-on). Same body, DTE ∈ {7, 14, 21, 35, 50, 78}. Outcomes: (a) return-on-debit; (b) the literal claim — mean daily |Δ mid fly value| for a body at fixed moneyness, per DTE bucket. **Null:** (b) is flat over 10–60 DTE ("theta hits the center hardest at 14–21 days" is folklore) and (a) shows no bucket dominating once body distance is matched in EM units.
3. **Wider is better, at fixed risk.** Budget B: N₁ contracts at width W₁ vs N₂ at 2W₁, N·debit ≈ B. **Null:** equal mean return-on-budget *and* equal 5th percentile — report P(total loss) separately, since the claim is about distribution shape.
4. **IV-entry gate.** Bucket opens by `iv30d/orFcst20d` quintile and by `smvVol` percentile at the body. **Null:** no monotone relation to return-on-debit. Decompose P&L into the `vega` term to separate "IV dropped as predicted" from "entry was cheaper".
5. **Gamma-regime gate** — the operational form of "bullish markets are more conducive to proper flys". Positive vs negative days by `s2_gamma_regime`. **Null:** equal mean return-on-debit and equal P(max loss). Measured desk prior: 5-day realized/implied **0.70 positive vs 0.92 negative**, P(|1-day return| > 1%) **12.9% vs 42.5%** `[S2 RESULTS A′]` — so this tests whether the notes are right *for the right reason*.
6. **Standard vs BWF on a directional fire.** Event: Squeeze Ultra ideal bull fires (S1b F1 set, no earnings within 10 bars). Open (a) standard 1/2/1, body at +1 ATR, (b) BWF with the upper wing at half-width. **Null:** equal mean return-on-debit — BWF's higher debit and lower theta exactly offset its upper-tail survival. Secondary: P(close above the upper wing), the "too right" failure the series is built around.
7. **Credit-in on the +1/−3/+2.** Every (name, t, K = Key Gamma proxy, DTE ≈ 21); net at mid and natural. **Null:** it opens for a credit on ≤ 5% of days — "credit in / credit out" `[ADV]` is not a rule the market supplies; same test covers Gambell's claim for a *capped* fly `[BF p.23]`. Report the credit distribution and realised loss beyond the upper long (the "$1 credit, $5 risk" claim).
8. **Δ50-long rule.** Body at Key Gamma, lower long at |delta| nearest 0.50 vs 0.65 / 0.35. **Null:** no difference — Δ50 is a convention and the implied wing width is the real variable.

Caveats for every result: report the four-leg liquidity tax (natural − mid)/debit alongside — the "illiquid × 4" warning is a cost hypothesis in its own right; the strikes lake ends **2026-06-24**; Key Gamma is the **S2 proxy**, not SpotGamma's level (part-(A) agreement parked `[S2 RESULTS]`); all EOD, so no intraday-entry variant without the Live-Intraday plan `[ZDP §4.5]`.

## 12. Contradictions

1. **DTE: 14–21 vs ~50.** `[INTRO]` "the sweet spot … is around 14-21 days"; `[BF p.11]` calls ~50 DTE "Goldilocks" and reserves 15 DTE for "aggressive traders". Both asserted, neither measured — §11.2.
2. **Debit vs credit at open.** This series prices a fly as a debit throughout; `[BF p.23]` — "Regardless of how small it is, **start the trade with a credit**" — and `[SG-notes §Henry]` (unbalanced flies "99% of the time … for a credit") make the credit the whole point. The series recovers it only for the +1/−3/+2 `[ADV]`. Textbook backs the credit case at the extreme: "If a trader can initiate a long butterfly for a credit, he should do it as many times as the law will allow; he can't lose" `[NAT p.157]`.
3. **Wing width: wider vs narrower.** `[INTRO]` "WIDER IS BETTER … LESS CONTRACTS and WIDER WINGS". `[BF pp.25–27]`'s primary lever to force a credit is to **narrow the debit wing** (490 → 495); width there is a credit/theta dial, not a virtue. Irreconcilable as stated — §11.3.
4. **Ratio limits.** `[ADV]` teaches +1/−3/+2 with no stated cap on shorts-per-long; `[BF p.8]` sets a hard one — **never more than 3 shorts per long**, "beyond that the trade is more like selling naked options." The structure sits exactly at that limit, and `[ADV]`'s "you can lose more than you put in" is the risk `[BF p.30]` flags.
5. **Directional proxy vs theta pin.** `[ADV]` sells BWF/OTM flies as "a good proxy for calls, call debits, put credits" on "very fast, very strong" setups. `[NAT p.157, p.211]`: the long fly is a ratio-vertical relative that "wants the market to sit at the body" (negative gamma), and a bull fly turns bearish once price is above the body. "Conservative proxy for a long call" survives only because *risk* is capped — the *delta inverts*. Same clash the ATLAS registers between Bruce Marshall's "duct tape … for vehicles that don't move much" and Gambell's directional use `[BF §12]`. Relatedly `[NAT p.175 fn]`: a 1×2×1 "can become unbalanced if the exercise prices are far away from the current underlying price" — a Δ50 long with an OTM body is exactly that, so §1's "limited up OR downside" understates the delta carried.
6. **Sizing.** `[INTRO]` sizes by "risk tolerance and budget"; `[RP §8]` / `[NAT p.197–198]` size by margin for error (break-even IV − forecast, in vol points), which the notes never compute — nothing in them can be sized as taught.
7. **The webinar has no fly in it.** A Gambell/SpotGamma deck on OPEX-adjacent days with a "mildly positive gamma / 5,900 pivot" note — pin-friendly conditions — trades **verticals and naked calls only**. Against `[SG-notes §Henry]` ("SPX via vertical spreads 95% of the time selling them, and unbalanced butterflies 99% of the time buying them for a credit") and `[ZDP §3.1]` (BWB at the pin from 12:30 CT), the fly reads as his swing/OPEX structure and the vertical as his intraday one.

## 13. Undisclosed / open questions

- **Who taught the series.** No instructor is named in any of the three files; `[ADV]` cites "Squeeze Ultra" twice (John Carter's indicator `[ATLAS row 11]`) and the style differs from `[BF]` (debit-first, no Voodoo Lines, no ratio ladder). Do not attribute to Gambell without the recordings.
- **The two answers that were not written down:** "What if it goes through the center strike?" — marked only "Answered" `[INTRO]` — and "get there too early … what to do how to adjust?" `[INTER]`. Together, the entire adjustment-and-exit doctrine.
- No debit/credit target for the standard fly, no max-loss cap, no % target, stop, time stop, roll rule or sizing. "High/moderate IV" is never thresholded (IV rank? vs forecast? term structure?). "Expected move" is never defined (straddle price? SG Implied Move? VIX band?). "High beta" in the BWF gate is undefined.
- The XOM, QQQ BWF and "Real world" examples exist only as headings — the recordings hold the numbers.
- Webinar OCR losses: slide 15's result percentage; the p24 Equity Hub ticker (unlabelled, $224.92 → $229.00 over 2024-11-12 → 11-21); most scanner cells; the p23 order tickets — so whether the "40 contracts 30 wide / 5 contracts 55 wide" pair was one nested structure or two independent verticals is unresolvable here. Slides 12, 17, 28 are chart screenshots with no legible text.
