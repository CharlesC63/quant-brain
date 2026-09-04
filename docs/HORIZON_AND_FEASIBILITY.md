# Horizon and Feasibility — what this desk can compete at, and what the sister project's failure teaches

*2026-09-04. Synthesis of three new operator inputs against the knowledge base. Tags: **[RQT]** = the operator's research doc "Retail-Feasible Timeframes for an Automated Quant Platform" (`/tmp/sx2/loose/retail-quant-timeframe.md`), section named; **[OTTO]** = the operator's transcript with ORATS's own AI agent (`/tmp/sx2/loose/OratsOttoChat.txt`); **[AUDIT-Fnn]** / **[AUDIT-rank-n]** = the OptionsRR SESSION-31 "Why No Strategy" verified audit, 2026-09-02. Desk material carries its KB path. `[claimed]` = vendor or unaudited. ⟨synthesis⟩ = a join no source made. Nothing here is a gate value, threshold, or trading decision.*

---

## 0. Why this document exists and what it decides

Three inputs landed together. A literature review of **which holding periods a retail automated options platform can survive at** [RQT]. A full research loop run with the data vendor's own agent, in which **the operator rejected the agent's top-ranked trade on arithmetic the agent had skipped** [OTTO]. And the sister project's post-mortem: OptionsRR, ten weeks, 28 pre-registered trials, zero passing strategies [AUDIT].

Together they answer one question: *before this desk spends another trial, what is already known to be impossible, what is merely hard, and which of its own documents are wrong?*

Five decisions follow, and nothing else here is a decision.

1. **A hard floor on holding period**, derived rather than asserted, and what it does to the 0DTE line (§1, §5).
2. **How costs are reported** — three fill rungs, the Carver one-third budget, a Sharpe haircut — as a precondition of allocation (§1, §5).
3. **Event-rate fidelity as a first-class pre-registration field**: declared rate, realized rate, ratio, read before any outcome (§4, §5). The largest finding of the sister audit; the desk has no equivalent check.
4. **Composite scores are not triggers.** A weighted sum with partial credit is a different object from a checklist, and it fires 10–100× more often (§4).
5. **Expectancy arithmetic before consideration**, for every structure, ahead of any vendor ranking (§3).

---

## 1. The horizon map and the cost arithmetic

### 1a. Who owns each horizon

[RQT §"Who Owns Each Horizon"] Each horizon has a dominant incumbent whose advantage is structural, and measured retail outcomes track that incumbent's strength.

Microsecond scale: LSE latency-arbitrage races last a mean of **78.65 µs (median 45.6)**, run about **537 times/day** in the average FTSE 100 stock, and the top three firms win roughly **55%**, the top six **82%** (Aquilina, Budish & O'Neill). No retail configuration participates.

Intraday and sub-week options are a different failure mode: the retail order is not competing with wholesalers, it is *sold* to them. Rule 606 disclosures for 2020–2021 show **$4.11bn** of options PFOF — **Citadel 42.1%, Susquehanna 28.3%, Wolverine 14.4%** (Bryzgalova, Pavlova & Sikorskaya); by Q4 2025, **Citadel 34%, IMC 25%, Jane Street 13%** [claimed]. The same study measures retail equity/ETF options P&L at a net loss of ~**$2.0bn** over five-day horizons, with per-dollar profitability of **−40 bp intraday, −28 to −32 bp at 1–5 days, −47 to −62 bp sub-one-week**, where quoted spreads average **12.6% of premium (6.6% effective)**; indirect spread costs of ~**$6.4bn** ran roughly **seven times** the **$0.9bn** of commissions. In SPX 0DTE, retail-flagged trades Feb 2021 – Sep 2023 lost **more than $125m net, with transaction costs explaining roughly 60% of the loss**; debit trades lost ~**$364,000/day**, credit trades made ~**$122,000/day** (Beckmeyer, Branger & Gayda). Retail losses around earnings run **5–14% of position value** (MIT Sloan).

At weeks-to-months the incumbents thin out — Chan's capacity argument (a fund deploying $10m cannot touch a stock with $100,000 of daily dollar volume). The cost of that niche: anomalies decay ~**35%** post-publication (McLean & Pontiff), net expected anomaly returns run ~**8 bp/month** after realistic costs (Chen & Velikov), and new factor claims need **t > 3** (Harvey, Liu & Zhu).

| Horizon | Dominant participants | Retail outcome evidence | Verdict |
|---|---|---|---|
| Microseconds–seconds | Citadel, Jane Street, IMC, SIG, Optiver, Virtu | Races avg 78.65 µs; top 3 win ~55% (Aquilina et al.) | Closed |
| Intraday / 0DTE | Wholesalers as paid counterparty | SPX 0DTE retail −$125M+, ~60% costs (Beckmeyer et al.) | Closed |
| 1–5 days | Prop desks, market-maker inventory | −28 to −32 bp per dollar (BPS) | Net negative |
| 1–3 weeks | Vol and event funds | Pre-earnings straddles +3.00% (t=26) (Gao, Xing & Zhang) | Feasible |
| 3 weeks–3 months | Monthly-rebalance managers | Delta-hedged anomalies 1.6–5.0%/mo, 9 of 10 survive full spread (Cao, Han, Tong & Zhan) | Sweet spot |
| 3 months–1 year | Trend followers, factor funds | Playable "even for retail punters with expensive trading costs" (Carver) | Feasible, low SR per line |

Carver's practitioner map: **3 months–1 year is playable for retail regardless of costs; 3 weeks–3 months is where trend Sharpe peaks; several days–3 weeks needs "exemplary execution"; hours-to-days is "avoid."**

### 1b. The cost math that sets the minimum holding period

[RQT §"The Cost Math That Sets the Minimum Holding Period"] Carver's rule: transaction costs should consume **no more than one-third of pre-cost Sharpe**, and a small trader should assume paying **about half the quoted spread** on market orders. With round-trip cost *c* (fraction of premium), daily P&L volatility *σ_d* (also a fraction of premium), and a per-trade edge of *k* standard deviations, annualized net Sharpe as a function of holding period *h* in trading days is

> **SR_net(h) = ( k − c / (σ_d · √h) ) · √(252 / h)**

and the Carver floor, where costs equal one-third of gross edge, is

> **h\* = 9c² / (k² σ_d²)**

**Sensitivity is quadratic**: halving cost cuts h\* fourfold; if realized effective spreads are twice the backtest assumption, every h\* quadruples.

Inputs are measured. A July 2026 full-day OPRA scan found median quoted spreads of **81 bp of premium for SPY, 124 bp QQQ, 310 bp TSLA, 787 bp GLD** (Strasmore) [claimed]. For non-S&P 500 single names the average **quoted half-spread is 12.8% of option price, effective half-spread 9.7%; OTM contracts carry 16.6% quoted half-spreads** (Muravyev & Pearson). Multi-leg structures compound spread per leg while shrinking premium at risk — which is why a four-leg condor on a small credit has the worst cost-to-volatility ratio of any common structure.

| Structure | c (round trip, % premium) | σ_d (% premium/day) | h* at k=0.20 | Net SR peak |
|---|---|---|---|---|
| SPY/QQQ single leg, 30–45 DTE | 1.0 | 25 | ≈0.4 day | Costs not binding |
| SPX $50-wide vertical | 2.5 | 18 | ≈4.3 days | ≈1.1 near 2–3 days |
| SPY $5-wide vertical | 3.0 | 18 | ≈6.2 days | 0.95 at 3 days, 0.74 at 10 |
| SPY iron condor | 13 | 15 | ≈169 days | Never above ≈0.18 |
| Single-name single leg | 16 | 30 | ≈64 days | ≈0.2 |
| Single-name vertical | 17 | 20 | ≈163 days | ≈0.2 |

Three conclusions. **First**, liquid index single legs are never cost-constrained at daily horizons; the binding constraint is signal quality and the one-day lag between an EOD signal and a fill. **Second**, index verticals clear the Carver floor at **roughly one week**. **Third**, four-leg condors and single names at k = 0.20 need **multi-month holds**; bringing a condor's h\* down to six weeks requires **k = 0.40**.

The fill assumption is the single most consequential parameter. ORATS fills at **75%, 66%, 56% and 53% of bid-ask width for one-, two-, three- and four-leg structures on a 15:46 ET snapshot, plus $1/contract**. One SPY variance-risk-premium trade list swung **from −5% to +62%** purely by moving the fill rung from touch toward mid (FlashAlpha). A 2024 survey of 24 option anomalies found **17 significant gross, none profitable after realistic costs, only 7 surviving with aggressive cost mitigation**. **No Rule 605 execution-quality reporting exists for options**, so there is no public benchmark of broker delivery; paper environments do not substitute (IBKR paper does not model penny fills; Alpaca paper ignores available liquidity).

Direct costs: IBKR **$0.65/contract, $1 min**; tastytrade **$1 open / $0 close, $10 per-leg cap**; Alpaca **$0 + ~$0.05 pass-through**; Tradier **$0.35 or $0 Pro**. Cboe ORF moved **$0.0023 → $0.01248 per contract side on 1 July 2026**; SEC Section 31 rose **$0 → $20.60 per million from 4 April 2026**. Infrastructure sets a soft floor: a single AWS EC2 instance carries a **99.5% SLA**, residential broadband ~**two nines**, Massive flat files land ~**11 AM ET next day** — irrelevant at weekly holds, fatal at intraday ones.

⟨synthesis⟩ The floor is **five trading days**, and it arrives from two independent directions: the point where index verticals clear Carver's one-third rule at k = 0.20, and the boundary of the band where measured retail per-dollar returns are −28 to −62 bp.

---

## 2. What survives retail costs, by strategy class

[RQT §"Strategy Classes That Survive Retail Costs"] The evidence base is narrow but consistent, and **every survivor sits in the 5-day to 3-month band**.

| Strategy class | Horizon | Gross evidence | After costs | Source |
|---|---|---|---|---|
| Cross-sectional options anomalies (IV−HV, term structure, IVOL, profitability) | Monthly | HV−IV straddles 22.5%/mo | 7.5%/mo at full quoted spread | Goyal & Saretto |
| Delta-hedged predictor spreads | Monthly | 1.6–5.0%/mo | 9 of 10 survive full spread | Cao, Han, Tong & Zhan |
| IV term-structure straddles | Monthly | 16.5%/mo (t=10), 85% positive months | Shrinks materially but positive | Alpha Architect |
| ML ensemble on 273 characteristics | Monthly / weekly | Monthly Sharpe 1.28 | 0.78 at 25% spread, 0.50 at 50%, 0.245 at 100%, ~0.11 with margin | Bali, Beckmeyer, Moerke & Weigert |
| Option momentum (1–12 month) | Monthly | 3.64%/mo, Sharpe 1.53 | Reported robust to reasonable costs | Alpha Architect |
| Pre-earnings long straddle (4–10 DTE) | 3–5 days | +3.00% per event (t=26) | 1.64%/day at 50% spread (t=5.1); 21–50 DTE negative | Gao, Xing & Zhang |
| Index put-writing (PUT/BXM) | Monthly | PUT Sharpe 0.46 since 2007, MDD −32.7% | Passive benchmark, low turnover | Cboe PUT factsheet |
| Iron condor index (CNDR) | Monthly | MDD ≈ −19% | Passive benchmark | Cboe |
| Time-series momentum (futures/ETF) | Weeks–months | Backtest Sharpe 1.31 | Carver live 0.70 over 8 years | Quantpedia; Carver |

The ML ensemble is the cleanest natural experiment on cost sensitivity: **1.28 gross → 0.78 at 25% effective spread → 0.50 at 50% → ~0.11 with margin costs**, predictability concentrated in options under 90 DTE on high-friction stocks. More than half of delta-hedged anomaly returns accrue in the **expiration-rollover window**, making the rebalance date itself a design parameter. Pre-earnings straddles are the one short-horizon survivor, and only at **4–10 DTE**; the 21–50 DTE version is negative after costs. Index VRP is real but shrinking: PUT gross Sharpe ~**0.52** over 2006–2015 (Bondarenko); a 2025 Chicago Fed paper reports traded SPX puts' information ratio moving from **−0.60 before May 2012 to +0.09 after**, with put returns flat March 2009 – December 2022. **Index premium selling is ballast, not a profit centre.**

Two cautions apply to the whole table. Across **888 Quantopian strategies the out-of-sample R² on backtest Sharpe was below 0.025**, and Carver does not trust any backtested Sharpe above 2. Verification is slow: a true Sharpe of 1.0 needs ~**5.1 years** to be distinguished from zero at 95% confidence under normality, and ~**9.8 years with skew −1 and kurtosis 6** — which describes most option-selling.

[RQT §"Recommendations"], as the operator wrote them: **a hard floor of five trading days**; **delete the 3–7 DTE sleeve** (its edge would need to be roughly twice as strong as anything documented, and EOD data cannot support its hypotheses anyway); **reorganize by strategy class rather than by DTE**; **model fills at no better than 50% of quoted spread and report every result on three rungs (mid, 50%, touch)** — *"a strategy that is only positive at mid is not a strategy"*; apply a **40–50% haircut** to any backtested Sharpe before allocation; require **t > 3** on new signals; **count every candidate the LLM research loop proposes as a trial** in DSR and PBO, *"since the swarm is otherwise a data-snooping engine by construction"*; target **net Sharpe per sleeve of 0.5–0.9**, treating 1.4 as an upper bound to verify; budget a **one-to-three-year half-life per sleeve**. Iron condors are gated behind **k ≥ 0.40** or dropped.

[RQT §"Limitations and Open Questions"] Its own limits: **k = 0.20 is an assumption** calibrated to make the SPY vertical case match an audited Sharpe, not a measurement; spread inputs are **medians from a single-day OPRA scan and academic samples ending in 2021**; the Chan material rests on excerpts and reader notes (four heuristics flagged — §6); and the anomaly literature is **almost entirely US single-name equity options at monthly rebalance**, so whether the same signals survive at 7–14 DTE with weekly expirations is unsettled by any published paper.

---

## 3. The ORATS operating manual

[OTTO] The vendor's own agent teaching its own product. Three things to keep: the workflow, the traps, and one episode worth more than the rest.

### 3a. The seven stages

**Stage 0 — units, before a single number is read.** The largest source of bad conclusions. **`cores` and `ivrank` are percentage points** (`iv30d = 25.36` means 25.36%); **`summaries`, `monies`, `intraday` are decimals** (`0.2536` means the same thing) — 100× apart. Non-scaling on both: `slope`, `deriv`, `contango`, dollar amounts, ratios, `impliedIee`. ORATS computes IV on a **calendar day-count** (T = calendar days − 1 + percent of trading day left), so `iv30d` will not match a broker using business days. And **`strikes.dte = (expirDate − tradeDate) + 1`** — same-day expiry reads dte 1, not 0.

**Stage 1 — Stock Scanner.** 700+ proprietary option indicators plus 22 fundamentals across 5,000+ names. **Not a technical scanner** — no RSI, Bollinger, Keltner, ATR, no support/resistance or breakout screens. Its power is **ratio indicators** and the **`_C` component tickers** (30–35 symbols: `SPY_C`, `QQQ_C`, `XLK_C`, `SPX_C`), each the weighted average of an ETF's components, so ticker ÷ composite is an implied-correlation read. Caveats: composite weights update only every **3–6 months**; the composite `stockPrice` will not match the ETF. Known gap: earnings screening is **whole weeks only**.

**Stage 2 — read the vol.** `iv30d / orFcst20d` above **1.15** = rich, below **0.85** = cheap; require `orFcst20d > 0` and `avgOptVolu20d > 5000`. **Prefer IV percentile to IV rank** (rank is range-sensitive; one spike distorts it). `contango` is positive on **~72% of days since 2007**; negative = backwardation = stress. `slope` = IV change per 10 call-delta points, judged three ways (`etfSlopeRatio > 1` = steep; vs `slopeFcst`; vs `slopepctile`). `fbfwd` below 1.0 bearish, below 0.95 notable. **Cross-ticker comparisons use `exErnIv30d`, never raw `iv30d`.**

**Stage 3 — Option Scanner.** 25+ strategies, 1–4 legs, up to 25 symbols. Three edges — **D%** (distribution across 21 price buckets from 15+ years of returns), **F%** (forecast surface vs market), **S%** (SMV smoothed value vs market) — all "positive = market price undervalued", all divided by **max(trade price, minimum margin = $0.375 per option leg)**, a floor that stops cheap options showing fake edges. An S% filter of −1 to +1 surfaces fillable options. **Treat a 100% POP as a mispricing flag, not a gift.** No diagonals or PMCCs, no conversions, no % OTM filter; leg relationships only between adjacent legs.

**Stage 4 — Backtester.** Finder: 300M+ pre-run backtests [claimed] with **bucketed** environment triggers (VIX <15 / 15-20 / >20; price above/below the 50- or 200-day SMA; 14d RSI <40 / 40-60 / >60; IV percentile 1y and slope percentile 1y each <33 / 33-66 / >66, current bucket flagged orange "C") and fixed exits (stops −25/−50/−75%, targets +25/+50/+75%, +100/150/300% on debits). **The library is stale** — re-run twice a year; some no-entry-condition tests stop updating around early 2024. Custom EOD: 2007→present, 45 strategies (17 bullish, 13 bearish, 15 neutral). Intraday: Aug 2020→present, 1-minute, ~140 symbols, 16 strategies, DTE 1–30.

**Trigger inventory.** EOD entry: **9 technicals — RSI, SMA, EMA, CCI, ATR, MACD, SAR, BBANDS, ADOSC — plus roughly 794 ORATS data-field indicators**, a ratio of any two, and date/earnings/dividend/split triggers. Exits: **Exit Profit/Loss %** (min = stop, max = target), Exit Hold Days, Exit DTE Days (N days before expiration, or "expire"), exit spread delta/price, exit date. First condition to hit closes the trade; **profit/stop exits fire end-of-day (3:46 pm ET), not intraday.**

**The traps, by how often they bite.** (1) **EOD exit fields are decimals, not percents**: 0.25 = +25% target, −0.5 = −50% stop, 2.0 = +200% — intraday flips to positive integers (200 = 200%). (2) **Moving averages must be ratios**: "price above the 200-day" = numerator period 200, denominator period 1, minimum ratio 1; a combined crossover often returns zero trades; ORATS SMAs use dividend-adjusted closes. (3) **DTE is calendar days** — a 9-DTE target landing on a Saturday returns nothing; min = max = target is nearly unmatchable. (4) **Delta bands must bracket the target.** (5) Multi-leg and calendar tests need a non-zero DTE Diff. (6) No day-of-week entry; entry days = 2 means every other day.

**Mechanics that make the results honest.** Prices are the **mid gathered 14 minutes before the close (3:46 PM ET)**, option and stock. **Slippage = bid + (ask − bid) × slippage%, defaulting to 75% single / 66% vertical / 56% butterfly / 53% condor. Commissions $1.00/contract, $0.01/share.** One trade per day whenever criteria are met, up to ~10 overlapping, to remove start-date bias. **Risk-free rate is assumed zero and cannot be changed** (affects Sharpe). **Annual returns use averaging, not compounding.** Output: 37 metrics in four categories; Annual Margin % is the only margin-based one, the rest notional; **compare on Annual Return**, never Total Strategy P&L %.

**Stage 5 — Strategy Optimizer.** **~79 selectable indicators (61 base + 18 predefined ratios)** plus custom ratios across vol forecasts, ex-earnings IV, contango, slope/curvature, HV, market width and ETF-relative vol, with SMA/Bollinger/RSI/CCI presets under AND/OR logic and wait periods. Each reports **Average %/day, correlation to the equity curve, and a p-value from 3,000 modified Monte Carlo permutation simulations**; p < 0.05 = under a 5% chance the improvement is random; slippage and commissions are modeled, so the lift is net. **The guardrail, from the vendor's own agent: "No significant indicators" is the normal, expected result — options markets are highly efficient, and the backtester works perfectly well without the Optimizer.** Overfitting defences: **"find similar"** (wide variance across near-identical inputs means you fit noise) and a **% time in market** filter (a strategy trading 8% of days rarely survives live). The agent volunteers the multiplicity warning itself: *"scanning 79 indicators and keeping the winner invites multiple-comparisons bias, so confirm any winner out-of-sample."*

**Stage 6 — execute.** Routing to IBKR, TradeStation or Tradier is **dashboard-only; there is no execution API**. Exit alerts come in five types and **only notify — they never place a closing order**; there are no entry alerts. **Stage 7 — Trade Journal**: ORATS paper accounts auto-sync after the close each weekday with intraday updates every 15 seconds; IBKR via CSV import.

### 3b. The episode that matters: EV is not POP

[OTTO] The agent ran its loop on SPY end to end. Its Step 1 vol read said absolute vol was low — 20-day ex-earnings IV **12.83** (percentage points) against a forecast of **13.41**, at the **19th percentile** of its 1-year range — and concluded *"this is not a big premium-selling regime,"* with the tradable observation being steep downside skew vs the `SPY_C` composite (slope 5.82 at the 9.9th percentile, but 8.23 against a 5.00 composite average).

It then scanned 133 short-put-spread candidates **sorted by POP**, and its own weighted score put rank 1 on:

> **Sell SPY Oct 2 732 put / buy 723 put. Credit $0.90 (bid −$0.87, ask −$0.93). POP 88.48%. Breakeven $731.10 (−4.6% from spot). Max gain $90, max loss −$810. Delta +3.34, theta +0.30, vega −6.06. F% = +33.6%, S% = −7.78.**

The operator: *"but thats a terrible trade risking $810 for $90 in profit."* The agent conceded and did the arithmetic it had skipped:

> *"You're right, and I should have flagged it in the first place instead of leading with POP… **Negative.** Reward:risk of 0.111 needs a **90.0% win rate** to break even and the distribution only gives you **88.5%**. That's not a rounding error, that's a structurally losing bet at these vol levels. The +33.6% forecast edge was real — the market is paying above ORATS' forecast value for that spread — but a third of a very small credit doesn't rescue a 9:1 payoff ratio."*

**The desk lesson.** ⟨synthesis⟩ Three separate ranking mechanisms — the POP sort, the scanner's own weighted score, and the F% forecast edge — all put a **negative-expectancy** trade at rank 1 of 133, on a name whose own vol read had argued against selling premium. **POP-ranked and forecast-edge-ranked scanner output is not expectancy.** The rule: *every structure gets its own EV arithmetic — reward:risk, the implied breakeven win rate from the payout algebra, and the model's own probability — computed and written down **before** the structure is considered, never after a ranking surfaces it.* `docs/TEXTBOOK_DOCTRINE.md` §2d already states this doctrine from Natenberg and AFML ("Report the loss distribution, never the hit rate"; "state the required win rate from the payout algebra before any base rate"). [OTTO] is the live worked example of what happens when it is skipped, and is worth carrying for that alone.

---

## 4. What the sister project's audit teaches this desk

[AUDIT] SESSION-31, 2026-09-02: ten weeks, **28 trials**, zero passing strategies. Ten findings re-verified by **30 independent skeptics** (three lenses each — reproduce the numbers, attack the code mechanism, attack the population and statistics; a finding survives only at 2 of 3 not refuted) and a **three-seat judge panel** (head of research / operator-advocate ThinkOrSwim trader / statistician red-team) whose synthesizer re-verified every load-bearing number at HEAD `608b38d`.

### 4.0 The plain answer

> *"The backtester is honest. The bars are right, the costs are fair (the one real paper fill slipped less than the model assumed), the fill plumbing works end to end, and the anti-overfit gate has never once thrown away a strategy that was making money — every strategy it failed was already losing before the gate looked at it. 'I don't want overfit' and 'we can't get one strategy' are not in conflict. But 'the computer imagines my ThinkOrSwim setup and trades it' is only half true. **It runs your indicators faithfully. It does not run your setups.**"*

Three of the operator's own candidate explanations were **[REFUTED]** outright: that the anti-overfit machinery was rejecting good strategies; that the cost model was too harsh (post-B4 sims fill every leg at ORATS mid and charge a flat ~$23/spread, **lighter** than ORATS's own 66% two-leg convention; the one real paper fill's TCA net slippage was **$1.50/spread vs $2 modeled**; live friction outside the tight names is *understated*); and that the bars were wrong.

> **Rule for quant-brain.** ⟨synthesis⟩ When a research programme produces nothing, the first hypotheses to test are **not** "the gate is too strict" or "the costs are too pessimistic." Test **what population was actually adjudicated** and **whether the pass branch was reachable**. Both were DECISIVE here; both intuitive explanations were refuted.

### 4.1 [AUDIT-F01] The encoded trigger fires ~2% as often as the taught one

The EDGE-13 release term (`features.py:83`: `fired = (squeeze_type == 0) & (prev >= 2) & (histogram > 0)`, with `_RELEASE_FROM_TYPE = 2` at `:61`) requires `squeeze_type` to drop from ≥2 to 0 **in one day**. That wording came from the LLM pre-registration prompt (`PR-SYS-SQUEEZE-043_Lead_prompt.md:29`), **not from the operator's ThinkScript**, whose own alerts fire on **any** exit from type 2 or 3 (`ORIGINALS_thinkscript.md:60-61`).

Over the 1,110-ticker universe 2018–2026 the encoded term fires **469 times (0.05 per name-year, median one-day |move| 6.8%)** against **24,470 taught-semantics fires (2.7 per name-year)** — **~2%** — and never on the four index ETFs of the pilot, which is why that pilot's score ceiling was **69.4 (<70)** and why a 2026-06-12 amendment lowered the grid **on a mistaken diagnosis**. It is a gap-day detector, not a squeeze-release detector.

The buried cell-50 FAIL (**−$18.83 / −$10.04 per spread, n = 10,748 / 4,786**) therefore adjudicates a population in which **98.4% of trigger rows carry no release credit, ~30% had no squeeze at all, and ~42% were entered during an active squeeze before any fire.** The strict-release slices are small and sign-unstable (any release credit: disc n=133 **+46.25** SE 38; OOS n=90 **−54.30** SE 20; score ≥70: disc n=24 **+80.97** SE 84, OOS n=15 **+8.33** SE 35). The incidental taught-shaped subset — within 10 days of a taught release with a fully aligned stack, **disc n=1,527 / OOS n=738** — reads **−10.76 (cluster SE 14.9) / −15.03 (cluster SE 21.1)**: underpowered after clustering, not positive. The honest verdict class is **"inconclusive/underpowered, incidental taught-shaped subset negative-to-flat"** — neither a powered FAIL nor untested. A faithful re-encode would have **5,560 discovery / 2,853 OOS** taught fires available.

> **Rule for quant-brain.** Every encoded event definition carries, in HYPOTHESIS §2, a **fire-rate comparison against the taught source**: N fires under the encoding, N under the source's own semantics, and the ratio. A ratio outside [0.5, 2.0] is a **pre-registration defect**, not a finding, and is fixed before any outcome is computed. Where the source is a ThinkScript, the ThinkScript's own alert condition is the reference — never a prose paraphrase, and never a restatement authored by an LLM in the pre-registration prompt.

### 4.2 [AUDIT-F06] Continuous weighted composites are not checklists

The three system primaries are continuous weighted sums — **100 × (w₁c₁ + w₂c₂ + w₃c₃)**, weights **0.40/0.30/0.30**, **0.30/0.45/0.25**, **0.50/0.30/0.20** — awarding **partial credit the decks' binary checklists never teach**. The `squeeze_ultra` sleeve reads `squeeze_type` and `histogram` but **never the `is_ideal` flag its own indicator layer computes** (`indicators/tos/squeeze_ultra.py:210-211`) and the operator's dashboard displays.

The **[50, 55, 60, 65, 70]** grid was defined to span "half-credit on all components" to "the original 70" and copied verbatim to the other two systems. With no BH survivor the gate reads the **most-sampled cell** (`best_sampled`, ties to the larger threshold), which under nested ">" trigger sets is always the **lowest** — so both artifacts read **thr-50**. Reachability CI pins engineered fixtures only: the release term passes CI while firing on **1.56% of real signal-days**.

In event rates: **realized rates ran 58–187× the declared bands**, of which **12–48× on the deck's own 22 names** (SPY weekly_wires **62/yr** for a "first test of an untested weekly level" system — every four sessions). `raf_full` fires on **16.6–18.6% of ALL ticker-days** at cell 50 against **~1.4%** for the deck's same-day conjunction, with a modal score of 20 from `no_squeeze` alone (weight 0.20, granted on **61.5%** of days); 7.4% at cell 70; ~2% at the textbook ≥95. And **`expected_events_per_year` has no gate consumer** — nothing at dispatch checks the band.

Critically, [AUDIT-rank-13] marks the *causal* reading **[REFUTED]**: for EDGE-15, where the deck-faithful slice **was** constructible and powered, it **lost more** (**−45.6 ± 12.6 disc / −67.0 ± 17.1 OOS** at score ≥86.5, against −34.09/−40.62 at cell 50). Fidelity hid no winner. What it hid was **what the verdict was a verdict about**.

> **Rule for quant-brain.** A weighted composite score is **never** the trigger of record. Any hypothesis whose event is a sum of graded components must declare, and report beside every outcome, the **strict conjunction slice** — every component at its taught threshold — with its own n and outcome. If that slice is too small to read, the study says so up front rather than reading the loosest cell. **Declared events/year** goes in §2, checked against the realized rate before §4 outcomes are opened.

### 4.3 [AUDIT-F09] The pass branch was structurally unreachable

`minBTL` is a **pure calendar-span test**: `gates.py:321-338` sets `events_per_year = n / span` and `gates.py:825-827` multiplies `minBTL_years(N)` by it, so **n cancels** and "n < minBTL_events" is exactly "span_years < minBTL_years(N)". At the local grid **N = 5** that is **1.4223 years**; both managed reads' OOS entry spans were **0.9966 years** (2024-07-02 … 2025-07-01). The confirmatory delta-1 leg was therefore **UNDERPOWERED on every executed read** (EDGE-15 18,859 < 26,915; EDGE-13 4,786 < 6,830) and **masked as FAIL** by `gate.py:87-92`. The ladder: **N=1 → 0.0, N=3 → 0.7273, N=4 → 1.107, N=5 → 1.4223, N=6 → 1.6904, N=13 → 2.9013, N=14 → 3.0222 years**; `max_configurations(364d) = 3, (549d) = 5, (1095d) = 13`. The only genuine sample-size floor in the gate is **STAGE_A_MIN_EVENTS = 30 events and 30 trade dates**.

Sharper still: the BH selection stage is a **one-sided win-rate test against p₀ = 0.5** (`campaign_runner.py:2625-2643`) that a **30–36%-win debit vertical can never survive regardless of expectancy** — which *guarantees* the no-survivor → `best_sampled` routing for every asymmetric-payoff structure.

The bar's height, for calibration: the HAC-DSR leg is a **~1.65 annualized Sharpe bar at n_trials=1 and one year**, ~1.64 at the 1095d window with a 5-cell grid, ~1.93 at N=13; a **true Sharpe of 1.5 clears it with roughly 40% power**. No candidate came close — EDGE-15/13 discovery HAC Sharpe **−1.14 / −0.92**, OOS **−1.38 / −0.63**.

> **Rule for quant-brain.** Before registration, compute the **MinBTL at the ledger's trial count against the available history** and state in §5 whether the study **can** pass. `templates/HYPOTHESIS_TEMPLATE.md` §8(j) already requires this and `research/S6-zero-dte/HYPOTHESIS.md` §5 already does it correctly — that is the model. Second: **a win-rate test is not an expectancy test**; any hurdle stated as a hit rate is paired with the payoff ratio and the implied breakeven win rate, or an asymmetric structure is disqualified by arithmetic rather than by evidence. Third: **an underpowered read is reported UNDERPOWERED, never folded into a FAIL.**

### 4.4 [AUDIT-F02] Outcome-correlated censoring biases magnitudes, not signs

The managed-exit engine censors an event when an exit rule fires on a day with no honest mark and no marked day follows before expiry (`managed_exit.py:524` T-rule fires unconditionally at `last_hold_date`; `:551-555` defers; `:559-563` censors), and those events are **dropped from the gate-consumed series** while the artifact's `unmanaged` block keeps them. Censoring removes **10.6–13.6%** of priced events for EDGE-15 and **5.7–13.8%** for EDGE-13 — **6–14% overall** — and **the dropped cohort is systematically the OTM-at-expiry-week outcome**: **winners** for the put credit vertical (**89%** positive unmanaged P&L; median 21-day underlying rally **+3.2% vs −0.4%** kept) and **losers** for the call debit vertical (**93–96%** negative; median 30-day underlying move **−4.7% vs +0.1%** kept).

The driver is **not** the chain pivot's `dropna` (0/392,242 strike keys lack a C row; 0/448,789 C rows have NaN delta) but `sim_helpers.py:362-365` **refusing any leg with bid ≤ 0** — the far-OTM leg sits at a **$0.00 bid in expiry week (79% of |delta| < 0.1 puts at DTE ≤ 2)**, making the whole structure unmarkable. The 80% profit-target rule **structurally cannot fire once the long leg is zero-bid**, i.e. on the best outcomes.

Imputing censored events at their unmanaged P&L: EDGE-15 becomes **−$21.65 disc / −$19.79 OOS** (reported −$34.09/−$40.62: **1.6× / 2.1× overstated**); EDGE-13 becomes **−$34.3 disc / −$25.4 OOS** (reported −$18.83/−$10.04: **0.55× / 0.40× understated**). Hit rates move **0.497/0.487 → 0.539/0.543** and **→ 0.2911/0.3319**. Both FAIL verdicts stand at point estimate; the correction is **an imputation bound, not a repricing**. Disclosure was counts plus an "EXCLUDED" footnote; **the outcome correlation was never measured until this audit.**

> **Rule for quant-brain.** Any event dropped between the raw event table and the scored series is **outcome-correlated until proven otherwise**. Every RESULTS.md reports, beside the headline: **the dropped count, the dropped cohort's outcome distribution under the fallback measure, and its win rate.** Counts alone are not a disclosure. Where the desk prices option structures, the **zero-bid leg convention is an explicit written rule** (mark at 0 / mark at ask with the cost disclosed / settle at intrinsic with a flag / drop-and-report), not an implicit consequence of a guard clause.

### 4.5 [AUDIT-rank-5] Nominal power is illusory

Same-day entries across ~1,100 names share the market factor and 15–30-day holds overlap across weeks, so **entry-date-clustered SEs are 2–5× iid and week/month clusters 7–9×. Under any unit above "day" no leg of either campaign clears |t| > 2.** Reproduced: EDGE-15 disc n=52,104 iid SE **1.99**, entry-date cluster **9.30** (G=542, t −3.67), week **16.3** (t −2.09), month **17.9** (G=28, t −1.90); OOS n=18,859 day **10.37** (t −3.92), week **18.8**, month **29.0** (G=13, t −1.40). EDGE-13 disc day **5.98** (t −3.15), week **10.7**, month **14.6** (t −1.29); OOS day **7.93** (t −1.27), week **12.1**, month **19.2** (t −0.52). The burial record's "full-power" language, the kill-criterion count and minBTL itself all rest on **iid event counts** — and minBTL carries no sample-size information at all. The audit is explicit that **the correct dependence structure has no ground truth**, so the cluster unit is a modelling choice for the operator, not a default.

> **Rule for quant-brain.** Any panel study on a cross-section of names reports **three standard errors side by side — entry-date, ISO-week and month clustered — with iid shown only as a diagnostic**. No claim of "significant" or "powered" is made under one unit alone. S1, S1b, S2 and S4 all sit on exactly this panel shape (`liquid_chain`, ~1,100–1,975 names, overlapping 10–20-day horizons) and are exposed to exactly this error.

### 4.6 [AUDIT-F10] No chart-output parity has ever run

**No bar-by-bar parity check against ThinkOrSwim output has ever run for any indicator**, and no ToS-output check of *any* kind has touched the clean-room `tos`-layer indicators feeding the campaigns (SqueezeUltra, EmaFibStack, ReadyAimFire, QuantPivots, TenXBars, HolbLohb, HiLoElite). The only contact in the repo is a **spot-level golden for one of fifteen** tos-layer indicators (TrueMomentum, NVDA+INTC, one date 2026-06-02, tolerance ±6.5%/±0.6) — **and that single contact caught a ~5× EMA-cadence transcription bug.** A **1-for-1 defect rate on ToS-output contact.** The seven `TestParityVsTOS` scaffolds have been skipped since the repo's first commit (`3735d65`, 2026-05-16); their fixtures were never committed and they target the deprecated *legacy* layer the sleeves do not use, so feeding them CSVs would validate code the fill path never runs. The 23 output pins are **self-generated on a synthetic RNG frame** and guard drift only.

Where readouts exist, four of five match: on the completed 2026-06-03 bar the tos layer reproduces the operator's screen to **4 dp** for True Momentum, HiLo Elite SlowD, RAF Major and Swing Levels. **Only the Squeeze Ultra histogram does not**, matching neither reading under the repo's reconstruction or six alternatives (**NVDA 80.46 is impossible in price units** for May-2026 closes of 196–236, so transcription is the first suspect; **INTC −0.42 vs −2.78** is unexplained).

> **Rule for quant-brain.** No indicator enters a hypothesis's event definition until **at least one output value has been compared against the charting platform that taught it**, on a named completed bar, with the comparison recorded in the indicator spec. A self-generated regression pin is a drift guard, not a correctness check. `docs/QUANT_DESK_PROGRAM.md` §3 already specifies "fixture test vs thinkorswim screenshots on 3 symbols" — the sister project had the same instruction and never executed it. **The instruction is not the control; the recorded comparison is.**

### 4.7 The ranked explanations, with grades

Carried verbatim as the checklist for any future "why is nothing working" investigation here:

| # | Explanation | Grade |
|---|---|---|
| 1 | What the machine adjudicated is not what the operator trades (partial-credit composites read at the loosest cell) | **DECISIVE** |
| 2 | The gate's PASS branch was structurally unreachable, so the 0-pass record carries no information about passability | **DECISIVE** |
| 3 | Where a setup *was* testable, the option expression loses at mid before friction and the trigger adds no lift over the tape | **STRONG** |
| 4 | Outcome-correlated managed-exit censoring distorts every magnitude and hit rate (not the signs) | **STRONG** |
| 5 | Nominal power is illusory; clustered SEs are 2–5× (day) to 7–9× (week/month) iid | **STRONG** |
| 6 | Forward hazard: the next queued campaign would repeat the wrong-population class at powered scale | **STRONG** |
| 7 | Regime, window and tail shape (one bear in discovery; tail-month-concentrated losses) | **MODERATE** |
| 8 | Indicator transcription infidelity at the chart layer | **MODERATE** |
| 9 | Universe mismatch as the *cause* of the failures | **WEAK** |
| 10 | Entry timing (t+1 EOD vs at-the-level intraday) | **WEAK** |
| 11 | Neutral short-premium baselines lose on this lake regardless of signal | **WEAK** |
| 12 | Data-readiness / vacated generated batch | **WEAK** |
| 13 | Population dilution as the *cause* — a working strategy hiding at deck fidelity | **REFUTED** |
| 14 | The anti-overfit machinery is rejecting good strategies | **REFUTED** |
| 15 | Friction pessimism / the cost model is too harsh | **REFUTED** |
| 16 | The bars are wrong | **REFUTED** |

⟨synthesis⟩ Note the shape: **both DECISIVE items are about the experiment's construction, not its statistics or its economics.** The desk's entire validation apparatus — `templates/HYPOTHESIS_TEMPLATE.md` §8 (a)–(n), fourteen items — addresses inference. **Not one asks whether the encoded event is the taught event, or whether the pass branch is reachable on the available span at the registered trial count.** §8(j) MinBTL is the closest, and it is precisely the item the sister project's gate implemented as a span test whose semantics nobody read.

---

## 5. Consequences for this repo, file by file

| File | What amends it | The amendment | Already satisfied? |
|---|---|---|---|
| `research/S6-zero-dte/HYPOTHESIS.md` | [RQT §"Who Owns Each Horizon"], §"Recommendations" | **The horizon evidence is a serious challenge to the whole line** — see §5a. | **No — operator decision required.** |
| `docs/ZERO_DTE_PLAYBOOK.md` §0 | [RQT §"Who Owns Each Horizon"] | A live contradiction on the *cause* of the retail 0DTE loss. [RQT] reads Beckmeyer et al. as "**transaction costs explain roughly 60% of the loss**"; §0 cites the same study for "the loss is **not** a bid-ask story" (retail effective spreads **6.0% calls / 5.0% puts** vs 12.5%/9.6% non-retail) and quotes SEC DERA 2025: *"not losing it to transaction costs but rather to the usual effect of high demand on supply."* Both cannot be right about the same paper. Record it in the §0 table with both readings shown, under the playbook's own ⚠ convention. | **Recorded 2026-09-04** in §0 under ⚠ with both readings (audit lens D); unresolved. |
| `docs/QUANT_DESK_PROGRAM.md` §5 (proof standard) | [AUDIT-F09], [AUDIT-rank-5], [AUDIT-F10] | Strong on *monitoring* already. Three additions: (a) the reconciliation kill switch gains a **pass-branch reachability check** — before a rung is entered, confirm the hurdle is attainable on the available span and trial count, or the rung reports UNDERPOWERED rather than FAIL; (b) the 15-statistic profile band uses **clustered** SEs where the profile is a panel; (c) §3's "fixture test vs thinkorswim screenshots" becomes a **hard precondition** of an indicator entering §5, on [AUDIT-F10]'s 1-for-1 defect rate. | **Partly.** Reconciliation-before-P&L and the Bailey minimum (174 obs at SR ≥ 2, 681 at SR 1) already there; the three are new. |
| `docs/QUANT_DESK_PROGRAM.md` §7 (2026-09-03 data freeze) | [RQT §"Recommendations"], [AUDIT-rank-2] | **Strengthened, not challenged**: the "proves it works" definition (holdout clears hurdle at WFE ≥ 0.5 and DSR ≥ 0.95 → clean paper reconciliation → small-live to the Bailey minimum) is exactly the sequence the sister project never completed. (a) Add **"and its pass branch was reachable on the span used"** to condition (1) — the sister project's failure mode verbatim. (b) Note the freeze **removes the forward route to [RQT]'s central open question** (do monthly anomaly signals survive at 7–14 DTE on weeklies): the lake edge stays at **2026-06-24** strikes/IV and **2026-07-03** Massive bars, so it is answerable only inside existing history. | **Partly (re-checked 2026-09-04).** Reachability clause added to §7 condition (1) on 2026-09-04 (audit lens D); the scope note on [RQT]'s open question remains to add. |
| `templates/HYPOTHESIS_TEMPLATE.md` §8 | [AUDIT-F01], [F06], [F02], [rank-5], [RQT §"Recommendations"] | **Four new items — the largest change this file forces. (o) Event-rate fidelity:** taught/expected events per year vs realized; a ratio outside [0.5, 2.0] is a pre-registration defect fixed before outcomes. **(p) Composite-vs-conjunction:** a graded-sum trigger reports the strict conjunction slice beside it with its own n; the loosest cell is never the verdict cell by default. **(q) Clustered inference:** entry-date, week and month SEs side by side, iid as diagnostic only. **(r) Censoring disclosure:** dropped count, cohort outcome distribution under the fallback measure, cohort win rate, beside every headline. Plus **upgrade §8(k)** from "both bounds" to **three named rungs (mid / 50% of quoted spread / touch)** with the sign required to survive all three, and add Carver's one-third budget with the **40–50% haircut** before allocation. | **Partly (updated 2026-09-04).** (o) added 2026-09-04; (q) folded into §8(i) and the (k) three-rung upgrade applied 2026-09-04 (audit lens D); **(p) composite-vs-conjunction and (r) censoring disclosure still open**; Carver's one-third budget and the 40–50% haircut not yet in the template. |
| `docs/REGIME_PLAYBOOK.md` §8 | [RQT §"The Cost Math…"], §"Recommendations" | Well-grounded on sizing (half-Kelly + worst-loss cap + capital rules, CPPI, margin-for-error) and has **no cost row**. Add: (a) **Carver's one-third rule** as a *structure-admissibility* test beside the margin-for-error row, with h\* = 9c²/(k²σ_d²) as its arithmetic; (b) the **40–50% Sharpe haircut** before any measured edge feeds a Kelly f — the existing rows compute f from the system's own return series, exactly where an un-haircut backtest Sharpe would over-lever; (c) the §3 structure references inherit the gate: the **iron condor needs k ≥ 0.40** or is not a retail structure, and the "1 contract per $10K spreads" rows are silent on which spreads clear the cost floor at all. | **No (re-checked 2026-09-04).** Still no cost or haircut row in §8; the Kelly rows are exposed to un-haircut Sharpe input. Open item, operator's numbers required. |
| `research/S1b-squeeze-fire/` | [AUDIT-F01] | **A question for the operator, not an assumption.** S1b §2 encodes fire as *"first bar with `bbkc ≥ 1` after `sqz_len ≥ 3`"*, `bbkc = (2·2σ₂₀)/(2·1.5·ATR₂₀)`, squeeze-on ⇔ `bbkc < 1` — a **binary on/off at the single 1.5×ATR (mid) tier**. The sister project's strict encoding required a **multi-tier** `squeeze_type` drop from ≥2 to 0 in one day (469 fires); its ThinkScript fires on **any exit from type 2 or 3** (24,470 fires). **Open: is S1b's single-tier exit the taught semantics, or does Squeeze Ultra treat an exit from a higher tier into a lower-but-still-active tier as a fire?** If the latter, S1b's event set is a strict variant and its null does not adjudicate the taught system — the same error, same direction, here. **Do not assume; route to the operator.** S1b's null was strong on its own terms (adjusted 10-day return **−5 bp / +3 bp** train/valid; P(+1.5 ATR before −1 ATR) **0.36–0.38 vs 0.36–0.38 unconditional**; the "ideal" stack filter added nothing) — so the question is **what was falsified**, not the arithmetic. **RESOLVED 2026-09-04, twice — the first resolution was wrong.** A first amendment (now struck) took the audit's phrase "exit from type 2 or 3" as the taught semantics and concluded S1b was a 100%-contained subset. The operator then ruled that the low-compression **black dot is in squeeze** — as `indicators/squeeze-ultra.md` §3 had said all along — and under that rule S1b's `bbkc ≥ 1` fired on the **red→black downgrade**: 97.3% of its 77,143 events were the squeeze loosening with the dot still on; it captured **1.67%** of true fires. **The F01 defect is present here at the same magnitude (1.92%).** S1b's claim is withdrawn as untested; `research/S1b-v2-squeeze-fire-taught/` re-tests the taught event with spec-verbatim band math, a spec unit test, a truncation test and a chart gate (run as a precision check of the code's 44 fire dates with scope — the registered operator count was not performed as written; see that study's gate file) — and finds the same null (P(target first) 0.35 = control, both blocks). Template item (o) now requires spec conformance and an event-rate gate before any outcome is read. | **Resolved — same defect, same magnitude; the taught event is now tested (S1b-v2) and is also null.** |
| `research/S1-surface-compression/` | [AUDIT-F06], [AUDIT-rank-5] | S1's event is **already a strict conjunction** (coil bottom-quintile **and** cheap top-quintile, with coil-only and cheap-only controls run separately) — the right pattern, the opposite of the composite trap. (a) Quintile edges on the training block only is correct, but **the realized event rate against any taught rate is not stated** — add under the new §8(o). (b) S1's outcomes are cross-sectional on ~1,100 names/day at 10-day horizons, **exactly the panel shape [AUDIT-rank-5] shows is 2–5× over-powered under iid SEs**: the **+5–8% over coil-only / +1–4% over cheap-only** result against a 10% hurdle should be re-read with clustered SEs before being cited as settled. | **Partly.** Conjunction discipline satisfied; event-rate and clustering are new. |
| `docs/TEXTBOOK_DOCTRINE.md` §2 | [OTTO], [AUDIT-F06], [AUDIT-F09] | §2e already carries trial-counting and deflation, detrending, purge/embargo, plateau-not-peak and the "one pipeline" summary — the strongest section in the repo, and it **needs no correction**. Two additions: (a) under §2e an **admissibility** clause *before* inference — *the encoded event must be shown to be the taught event, and the hurdle shown reachable on the available span* — since [AUDIT] rates both DECISIVE while rating every inference-side explanation STRONG or lower; (b) under §2d, [OTTO]'s EV-vs-POP episode as the worked example beside the Natenberg delta-10 seller and the AFML implied-precision material. §2d already states the doctrine; [OTTO] is the case where a vendor's own agent violated it at rank 1 of 133. | **Partly.** The doctrine is right; admissibility clause and worked example are new. |
| `sources/orats/UNIVERSITY_300_400.md` | [OTTO] | **Cross-reference, do not repeat.** That file already holds the engine contract (3:46 PM ET snapshot for signal *and* fill; `Buy = Bid + (Ask−Bid) × slippage%`; the leg schedule; one entry/day with ~10 overlapping; risk-free rate zero; averaged not compounded), the 12-row doctrine audit (rows 2, 3, 4, 9, 11 = **Ignores**), and the MinBTL arithmetic that decides the question (**10.6 years at N = 1,000; ≈35 years at the literal 3×10⁸** against **19.7 years** of history, so a selected Sharpe must clear **0.73** charitably or **1.33** literally). [OTTO] **adds four things it lacks**: the **Stage-0 units trap**, the **`_C` component tickers** as the implied-correlation instrument, the **Optimizer's ~79 indicators / 3,000 permutations** with the vendor's own "no significant indicators is normal" guardrail and its own multiple-comparisons warning, and the **EV-vs-POP episode**. Add as a short §10 pointing back at §3 and §5. | **Mostly satisfied.** Contract, audit and MinBTL arithmetic already there and better stated; only those four are new. |

### 5a. S6 — what the retail-0DTE evidence means, plainly

S6 pre-registers ten trials plus the Natenberg counter-arm (d). [RQT §"Who Owns Each Horizon"] puts three numbers against the line (all in §1a): the **>$125m net retail SPX 0DTE loss with ~60% attributed to costs**; **−40 bp intraday and −47 to −62 bp sub-one-week per dollar** against **12.6%-of-premium** quoted spreads; and the fact that every structure in arm (b) — Quick Hits ladder, iron fly at EM bounds, deep-ITM PCS, 40/20Δ debit spreads — sits at a horizon [RQT §"Recommendations"] classifies as *"delete the sleeve; its edge would have to be roughly twice as strong as anything documented."*

**Said plainly: on [RQT]'s evidence, S6 tests a horizon its own literature review calls Closed.** That is not a reason to delete the file, but it is a reason to state the survival condition before another trial is spent.

⟨synthesis⟩ **What would have to be true for S6 to survive.** Four things; the desk already holds evidence on three.

1. **Credit-side and defined-risk only.** The same study shows **debit trades losing ~$364,000/day while credit trades made ~$122,000/day**, and `docs/ZERO_DTE_PLAYBOOK.md` §0 adds the margin-adjusted median by structure: **put spread +3.0%, call spread +3.3%, iron condor +5.5%; single-leg put −0.7%, call −0.8% (means −5.6% / −9.4%)**. The aggregate retail loss is **a statement about buyers**. Arm (b) contains both sides; the buyer structures inherit the closed verdict.
2. **The cost claim must be resolved.** If the desk's §0 row is right (retail effective spreads **6.0%/5.0%**, roughly half non-retail; SEC DERA: not a cost story), S6's structures face a materially lower cost floor than [RQT]'s horizon verdict assumes. **The highest-value thing to resolve before S6 proceeds**, and resolvable from the papers at zero data cost.
3. **Counter-arm (d) runs as pre-registered.** Buying the ATM SPXW straddle below model value near expiry with no delta adjustment is a *debit* structure — the side the aggregate evidence says loses. That is not a reason to drop it; it is why it was pre-registered *before* (b) could fail, and its hurdle is a loss-distribution hurdle, not a win rate.
4. **The MinBTL problem is honoured.** S6 §5 already states it against itself: at **N = 24 cells, E[max] ≈ 1.98 → ≈ 3.9 years at SR_target = 1**, **longer than the I:SPX 1-min history (2024-06 →)**, so *"on SPX alone no cell can clear the length requirement at the raw N."* Exactly the check [AUDIT-F09] shows the sister project's gate performing as an unread span test. **S6 §5 is the model the rest of the repo should copy.**

**The recommendation, for the operator to accept or reject:** narrow S6 to the credit-side, defined-risk arms plus counter-arm (d); resolve the cost-attribution contradiction first; and record explicitly that the line runs **against** an external horizon verdict of Closed, so a null is read as confirmation rather than surprise. Nothing here closes the line.

---

## 6. The reconciliation the research doc could not do

[RQT §"Ernest Chan's Quantitative Trading, Chapter by Chapter"] flags four heuristics as resting on **a single reader account rather than a publisher excerpt**, reported faithfully but *"unverified against the printed page."* The desk now holds the full book distilled from Perlego with page cites at **`domains/strategy-design/books/chan-quantitative-trading.md`** (ingested 2026-09-03; Ch. 3–8 verified against raw text per `INDEX.md`).

**(1) The ">10% or ≥4 months" drawdown flag → CORRECTED.**
[RQT] renders it as *"deep (over 10%) or long (four or more months) drawdowns make a high Sharpe unlikely"* — a **diagnostic flag on a candidate strategy**. The Ch. 2 screening rules at **p.23–24** contain no such flag. They contain **drawdown vocabulary** (current, maximum, duration; high-water mark), one non-obvious observation — **"the deepest drawdown and the longest usually do not coincide"** — and an instruction to **decide your tolerance in advance**, illustrated with two example tolerance pairs: **"20%/3 months vs 10%/1 month."** The 10% and the months are the operator's *pre-commitment*, not a property of the strategy that predicts its Sharpe. ⟨synthesis⟩ `docs/QUANT_DESK_PROGRAM.md` §5 already implements the book's real position — Pardo's written test profile and system stop-loss "defined before the first trade" — and would have implemented something weaker had it taken the reader-note version.

**(2) The ">2 monthly / >3 daily" Sharpe mapping → CONFIRMED.**
Verbatim at **p.23**: **"Sharpe < 1 is not a stand-alone strategy; profitable almost every month ⇒ Sharpe > 2; almost every day ⇒ > 3."** [RQT] reports it accurately. Two pieces of surrounding context the reader note omits change how the desk should use it: the same page pairs it with the **SAC anecdote** — "higher return beats Sharpe" is wrong **because leverage converts Sharpe into return** — and **p.25–26** gives the cost example where a 5-minute Bollinger mean-reversion on ES has **Sharpe ≈ 3 before and ≈ −3 after 1 bp of costs**. It is a *consistency* heuristic, not a target.

**(3) The "$100,000 initial capital" figure → CORRECTED.**
[RQT] renders it as *"roughly $100,000 of initial capital is suggested"* for the part-time retail quant. The book at **p.15–16** states a **floor of $50,000** — "capital not below $50k" — and uses **$100k as the retail/prop dividing line**, with two conditions attached to that number specifically: **portfolio margin at ≈20% overnight on a hedged large-cap book requires NAV ≥ ~$100k**, and **dollar-neutral portfolios need twice the capital of directional ones**. The other $100k is autobiographical (**p.8**: his first independent strategy went live on **$100k** and was profitable in month one). So the figure exists but is **a threshold marker for two specific facilities, not a suggested starting capital** — and the actual floor is half what [RQT] reports. [RQT]'s own §"Capital, sizing and track record" recommendation, targeting "$50,000–$100,000," is closer to the book than its Ch. 2 summary.

**(4) A "one-third out-of-sample" rule → NOT FOUND.**
No fractional train/test split appears anywhere in the notes. The book's OOS discipline at **p.61–62** is procedural: **train first, test on the later block, never tune on the test set**; a model that fails the test set "has snooping built in and the cure is to *simplify*"; **moving (rolling) optimization** removes fixed-parameter snooping; **"paper trading is the ultimate out-of-sample test"**; and a published strategy's post-publication window is a genuine OOS window if untouched. The book's *quantitative* rules are absolute counts, not fractions: **≤ 5 free parameters** (**p.59–60**) and the **minimum-length table** (**p.61**) — **681 observations (2.71 years) at backtest Sharpe 1** and **174 observations (0.69 years) at Sharpe ≥ 2** for 95% confidence that true Sharpe ≥ 0; **2,739 observations (10.87 years)** at backtest Sharpe ≥ 1.5 for true Sharpe ≥ 1 — with the explicit extension that *"these results not only apply to backtest, but also to out-of-sample (paper trading) length."* The **only split ratio in the book is an 80/20** in the Ch. 7 Conditional Parameter Optimization example (**p.140–142**), a worked example of a different technique, not a rule. ⟨synthesis⟩ **Verdict: NOT FOUND, and the desk should not adopt it** — the book replaces the fractional split with an absolute-observation-count floor, which is strictly more useful and is already operative in `QUANT_DESK_PROGRAM.md` §5/§7 and `HYPOTHESIS_TEMPLATE.md` §8(m).

**Net:** one of four confirmed as written; two corrected in ways that change what the number means; one not in the book at all. [RQT]'s caution was warranted, and its Chan-derived *recommendations* survive the check better than its chapter summary does.

---

## 7. Open questions

1. **The cost-attribution contradiction on retail 0DTE.** ~60% of the loss being costs [RQT] vs "not a bid-ask story" (`ZERO_DTE_PLAYBOOK` §0 + SEC DERA 2025). Resolvable from the papers at zero data cost, and it gates §5a.
2. ~~**Is S1b's fire encoding the taught semantics or a strict variant?**~~ **ANSWERED 2026-09-04 by operator ruling: a strict variant** — black dot is in squeeze; S1b fired on the red→black downgrade and captured 1.67% of fires (S1b HYPOTHESIS Amendment 2). The taught event is tested in S1b-v2 (null; chart gate passed as a precision check of the code's 44 fire dates, recall only inside the screenshot windows, registered operator count not performed). The tier question is closed.
3. **Does k = 0.20 describe anything this desk trades?** [RQT] states plainly that it is calibrated, not measured, and every h\* is quadratic in it. Estimating a per-trade edge from the desk's own S-file event tables would convert §1b from an argument into a measurement.
4. **Do monthly-rebalance anomaly signals survive at 7–14 DTE with weekly expirations?** [RQT]'s central open question; the data freeze removes the forward route, so it is answerable only inside history to 2026-06-24.
5. **What cluster unit does this desk report on?** [AUDIT-rank-5] moves t from −3.7 to −1.4 on identical data and states there is **no ground truth**. An operator setting; S1b §5 defaulted to a day-block bootstrap alone; S1b-v2 §5 (2026-09-04) reports day-, week- and month-cluster CIs side by side and template §8(i) now requires it — the unit is still an operator setting, and S1, S2 and S4 have not been re-read under it.
6. **Does the desk's own indicator library have a chart-parity record?** [AUDIT-F10]'s 1-for-1 defect rate is the strongest argument in the audit for a cheap control. `QUANT_DESK_PROGRAM.md` §3 specifies it; whether any port shipped with it is unverified here.
7. **Should the desk carry a `_C`-composite implied-correlation signal at all?** [OTTO] presents it as ORATS's distinctive instrument and S1/S2 do not use it. Weights update only every 3–6 months and the composite `stockPrice` does not match the ETF — a research object with known staleness, not a clean feature.
8. **What is the desk's zero-bid-leg mark convention?** [AUDIT-F02] makes it a live decision with a 6–14% event impact and a sign-dependent bias direction. The desk prices no option structures today, so the question is open rather than wrong — but it must be answered before it prices one.

---

*Ends. Nothing in this file sets a threshold, a size, a risk limit, or a gate value. Every decision named here is the operator's.*
