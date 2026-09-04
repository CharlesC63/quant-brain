# ORATS University — 300 (Backtesting) and 400 (Implementation) series

*Distilled 2026-09-04 from 15 ORATS-owned pages (12 University lessons + 1 blog FAQ + 2 product pages), all fetched with WebFetch. Companion to `sources/research/orats-research-notes.md` (which covers the 100/200 series, the SMV surface, orFcst and the Data API). Every claim is tagged with the page slug it came from, e.g. `[301]`. Vendor statistics that no one on the desk has audited are tagged **[claimed]**. Desk-doctrine citations use the keys of `docs/TEXTBOOK_DOCTRINE.md` §1 (P = Pardo, A1/A2 = AFML, R1–R3 = Aronson, D/H = DSR & Harvey-Liu-Zhu, M = MLAM, C = Chan 2013, CQ = Chan QT 2021, CM = Chan* Machine Trading*).*

---

## 0. What this covers

ORATS University 300 is the vendor's own description of how its backtest engine works; 400 is how the results are meant to be turned into orders. This file exists for one reason: **the desk may lean on ORATS backtests, and a vendor backtest is graded against the same bar as one the desk runs itself.** §1–§4 record what ORATS says, exactly. §5 is the audit against `docs/TEXTBOOK_DOCTRINE.md` §2e and `templates/HYPOTHESIS_TEMPLATE.md` §8 — that section is the point of the job. §6 says what the library is still good for after the audit. §7 lists internal contradictions. §8 registers testable hypotheses.

Two facts frame everything below. First, ORATS's *fill model is unusually honest for a vendor* — real bid/ask from a real snapshot, an explicit slippage formula, an explicit leg-count schedule. Second, ORATS's *selection model is the single largest uncounted multiplicity the desk is likely to touch* — a library of ~300 million precomputed backtests **[claimed]**, ranked and surfaced top-first, with no trial count, no deflation and no out-of-sample split anywhere in the product. The engine is better than the doctrine's median expectation; the search around it is worse.

---

## 1. Source table

| # | URL | Title / lesson | Fetched? |
|---|---|---|---|
| 1 | https://orats.com/university | ORATS University index (curriculum + link targets) | yes |
| 2 | https://orats.com/university/backtesting-methodology | 301 — Backtesting methodology | yes |
| 3 | https://orats.com/university/input-parameters | 302 — Input parameters | yes |
| 4 | https://orats.com/university/measuring-performance | 303 — Measuring performance | yes |
| 5 | https://orats.com/university/custom-backtesting | 304 — Custom backtesting | yes |
| 6 | https://orats.com/university/optimizing-your-strategy-305 | 305 — Optimizing your strategy | yes |
| 7 | https://orats.com/university/stock-scanning | 401 — Stock scanning | yes |
| 8 | https://orats.com/university/option-scanning | 402 — Option scanning | yes |
| 9 | https://orats.com/university/trade-ideas-and-signals | 403 — Trade ideas and signals | yes |
| 10 | https://orats.com/university/charting-and-analysis | 404 — Charting and trade analysis | yes |
| 11 | https://orats.com/university/placing-orders | 405 — Placing orders | yes |
| 12 | https://orats.com/university/review | 406 — Review | yes |
| 13 | https://orats.com/blog/answers-to-common-questions-backtesting | Answers To Common Questions: Backtesting | yes |
| 14 | https://orats.com/backtester | EOD Options Backtester (product page) | yes |
| 15 | https://orats.com/intraday-backtester | Intraday Backtester (product page) | yes |

Slug note: 304 is `custom-backtesting` and 305 is `optimizing-your-strategy-305` (not `optimizing`); 404 is `charting-and-analysis`. The curriculum index also carries a 100 series (`option-pricing-models`, `the-true-price-of-an-option`) and a 200 series (`volatility-surface`, `volatility-around-earnings`, `predictive-indicators`, `historical-data`) already distilled in `sources/research/orats-research-notes.md` §2.

Throughout, page tags are the slug stem: `[301] [302] [303] [304] [305] [401] [402] [403] [404] [405] [406] [FAQ] [backtester] [intraday]`.

---

## 2. Lesson by lesson

### 301 — Backtesting methodology

- **Quote snapshot.** All EOD history uses quotes taken **14 minutes before the close** (= 3:46 PM ET), described as "the closest you can get without experiencing deterioration in the quality of the quote" `[301]`. The blog states the reason plainly: "Backtesting on closing markets does not have representative quotes as market makers will often widen out" `[FAQ]`.
- **Trade cadence.** The engine enters **one trade per day, every day it meets the entry criteria**; "you can have 10 trades on at the same time, all entered one day after the previous one." ORATS asserts this "eliminates any statistical bias" `[301]`. (Contested — §5 row 3.)
- **Slippage.** Percentage of bid-ask width: **75% of bid-ask width** for single legs, **53%** for four-leg spreads, scaling in between `[301]`.
- **Returns.** Two bases are reported. *Notional return* — worked example: a $5 call on a $100 stock controls 100 shares, so notional value is $10,000 while only $500 is required to open `[301]`. *Margin return* — relative to capital actually required. ORATS says it shows margin returns but has "more data on notional returns because they are more conservative and consistent" `[301]`.
- **Margin caveat, verbatim scope.** "you have to be careful with margin returns, as sometimes they are not the most accurate reflection of a real-world trading environment," because a "brokerage firm's margin do not always present the actual risk" `[301]`.
- **Library size.** "over 100 symbols, 15 strategies, and more than 300 million backtests" **[claimed]** `[301]`.
- **Data range.** Since **2007** (near-end-of-day); since **Aug. 2020** (1-minute intraday) `[301]`.
- **Risk statement.** "Historical performance is not an indicator of future performance" `[301]`.
- **Silent on:** commissions, position sizing per trade, rolling, survivorship or symbol-selection criteria, any minimum backtest duration or trade count `[301]`.

### 302 — Input parameters

Two sections only: entry criteria and exit criteria. These are the axes of the **precomputed** library, and the breakpoints are discrete.

**Entry (4 categories)** `[302]`:
1. **DTE** — "as little as 2 days to over 300 days"; min/max filterable per leg.
2. **Strike deltas** — ITM and OTM strikes; multi-leg (verticals, iron condors); min/max per leg.
3. **Spread yield** — "Price paid for spread divided by stock price," bucketed **low / moderate / high** *relative to comparable DTE and delta combinations*.
4. **Technical indicators (5)** with hard breakpoints:
   - **VIX**: `<15` calm · `15–20` normal · `>20` uncertain
   - **SMA**: above or below the **50-day** or **200-day** SMA
   - **14-day RSI**: `<40` oversold · `40–60` moderate · `>60` overbought
   - **IV Percentile 1Y**: `<33` low · `33–66` moderate · `>66` high
   - **Slope Percentile 1Y**: `<33` low · `33–66` moderate · `>66` high
   - The current environment's bucket is marked with an orange "C".

**Exit (2 types)** `[302]`:
- **Stop losses**: **−25%, −50%, −75%**
- **Profit targets**: **+25%, +50%, +75%**, and **+100% / +150% / +300%** (the last three debit trades only)

302 states no defaults and says nothing about rolling, commissions, slippage settings, sizing, date range or symbol universe `[302]`.

### 303 — Measuring performance

- **37 different performance metrics** are reported `[303]`, `[backtester]`.
- **Named metrics** `[303]`: annual returns (overall, 1-year, 5-year, bearish-market, bullish-market); annual margin return; best/worst monthly and annual returns; Sharpe ratio; Sortino ratio; annual volatility; max drawdown %; drawdown days; reward-to-risk average; average P&L % per day; best/worst trade P&L ($ and %); average P&L per trade and per day; total strategy P&L; % of time in market; strategy win rate; average days in trade; total strategy trades; credit/debit per trade average; margin per trade average; margin-to-stock %.
- **Sharpe** is defined only in words — it "gauges how much excess return a strategy provides relative to the risk taken, using standard deviation as a proxy for risk." **Sortino** "only considers downside volatility." **No formula, no risk-free rate, and no annualization convention is disclosed for any metric on the page** `[303]`.
- **Notional vs margin, verbatim scope:** "Notional return helps standardize performance when comparing across different symbols and strategies, while margin return helps you identify how efficiently your capital was used" `[303]`.
- **Sample-size caveat.** The page's one statistical warning is by example: a strategy in the market "for only 30 days" "might show an impressive return for its short time," but "its performance metrics might be unreliable due to the small sample size." The remedy offered is a filter: "By setting a minimum filter, you can focus on backtests with a statistically sound number of market days" `[303]`.
- **No mention** of p-values, benchmarks, buy-and-hold comparison, detrending, or a null hypothesis anywhere on 303 `[303]`.

### 304 — Custom backtesting

Two data modes `[304]`.

**End-of-day mode**
- Daily data **2007-01-03 → present**.
- Universe: "any US-optionable stock, ETF, or index"; single symbol **or CSV upload of multiple weighted symbols**.
- **45 strategies total: 17 bullish, 13 bearish, 15 neutral.**
- Expirations: choose **all, weekly, or monthly**.
- "over 15 different parameters" for entry, including spread yield; a ratio-weighted delta filter computed as **`leg1ratio * leg1delta + leg2ratio * leg2delta`**; strike-difference %; implied-volatility band (example: **15 to 80**); option-price band (example: **min 0.05 to max 0.25**); "hundreds of our proprietary indicators" plus MACD, RSI, SMA.
- Exit criteria of similar scope: delta, DTE, profit/loss targets, hold days, indicator triggers.
- Leg relationships: DTE difference, delta totals, strike-width comparisons.

**Intraday mode**
- **1-minute data from August 2020 to present**, with "weekly options coverage begins around October 2020."
- Universe: fixed dropdown of the backtest-finder universe, **~140 symbols**, SPX default.
- **16 strategies.**
- **DTE 1 (0DTE) to 30.**
- Minute-level entry and exit times; **default entry 9:34 AM**.
- Exits percent-based: **stop loss default 200%**, optional profit target, max hold days.
- **Slippage = percentage of bid-ask width by leg count: 75 / 66 / 55 / 53** (1/2/3/4 legs). **Default commission $0.65 per contract.**

No cap on the number of custom backtests is stated on 304; the product page says **2,000 per month** are included with a subscription `[backtester]`.

### 305 — Optimizing your strategy

- Inventory: **98 Proprietary ORATS Indicators** plus technical indicators with pre-built presets, combinable with **AND logic, OR logic, mixed logic**, and **wait periods** ("Set minimum bars between entry/exit to avoid whipsaws") `[305]`.
- Results are judged on: return improvement, Sharpe ratio, max drawdown, win rate, and **P-value validation**. No primary objective function or hierarchy is named `[305]`.
- **Statistical machinery, verbatim scope.** "A P-value below 0.05 means there's less than a 5% chance the improvement is random"; the engine "Runs **3,000 modified Monte Carlo simulations** to validate that your performance improvements are statistically significant, not random." The page does not say what is permuted `[305]`.
- **Overfitting warnings, verbatim scope.** "The most dangerous pitfall in optimization is over-fitting - creating rules so specific to historical data that they fail in real trading." And: "Many traders fall into the trap of over-optimizing their strategies based on gut feelings or random parameter adjustments. This often leads to curve-fitting" `[305]`.
- **Parsimony advice.** "Start with one or two indicators and add gradually"; "More indicators don't always mean better performance"; focus on indicators with **P-values < 0.05** `[305]`.
- **Absent entirely from 305: out-of-sample testing, hold-out sets, walk-forward analysis, cross-validation** — none of the four terms appears `[305]`.

### 401 — Stock scanning

- Scans "over 5,000 tickers in a few seconds" over "700+ proprietary option indicators" **[claimed]** `[401]`.
- Moving-average periods available: **3, 5, 10, 20, 50 days** `[401]`.
- Core scannable indicators: slope (30-day constant-maturity IV skew steepness), deriv, ex-earnings IV, earnings effect, IV30d, put-call parity discrepancies; plus fundamentals (P/E, market cap, profit margin, balance-sheet metrics) `[401]`.
- **Eight preset scans**, described qualitatively with no numeric thresholds published: unusual call volume (call volume ratio vs 20-day average; IV > 3-day average), unusual put volume (same shape), put-call skew cheap (slope below recent levels, low slope percentile), put-call skew rich (mirror), earnings this week, high IV30d (vs 5/20/50-day averages and sector), low IV30d (mirror), hard-to-borrow (put-call parity discrepancies) `[401]`.
- **35 sector-ETF composite symbols** carry a `_C` suffix for relative comparison `[401]`.

### 402 — Option scanning

- Scope: "over 5,000 stocks," narrowable via stock scanning first; "over 25 different commonly known strategies, ranging from one to four legs," classified bullish/bearish/neutral; advanced users vary ratios and sides `[402]`.
- **Three theoretical-edge metrics** `[402]`:
  - **D% (Distribution edge)** — uses "15+ years of historical data" to build a stock-price probability distribution over **21 price observations, or buckets**, with returns normalized by implied volatility. Formula as given: *(sum of bucket probabilities × terminal trade value) ÷ (trade price **or** minimum margin, whichever is greater)*. Positive D% means "ORATS is forecasting a greater likelihood of the trade expiring 'in-the-money' than the market."
  - **F% (Forecast edge)** — from historical volatility and the forecasts for slope, deriv and earnings effects; positive when ORATS theoretical value exceeds market price.
  - **S% (Smoothed edge)** — from the proprietary Smoothed Market Values (SMV), accounting for interest-rate, dividend and liquidity assumptions.
- **Minimum margin** used as the D% denominator floor: **$0.375 × number of legs** → 1 leg $0.375; vertical $0.75; three-leg $1.125; four-leg $1.50 `[402]`.
- **Rank weighting** is user-set across six columns: D%, F%, S%, delta cost, reward-to-risk, probability of profit `[402]`.
- **Column definitions of note** `[402]`: **Price** = "net mid point of the bid-ask quotes. Negative prices are credits." **Reward:Risk** = "maximum gain from terminal value minus price over three standard deviations divided by maximum loss." **POP%** = "area under the distribution sum of probabilities that result in positive profit." **Max gain / max loss** use a **three-standard-deviation** truncation when the true value is unbounded. **Breakeven(s)** are found "across three standard deviation range." **IV** = contract-ratio-weighted average implied volatility. 20+ filter columns in total.

### 403 — Trade ideas and signals

- **Backtest Finder** — "browses over **300 million** pre-compiled backtests across **100+ symbols and 15 strategies**" **[claimed]**, matched on VIX level, IV percentile, technical indicators (SMA, RSI) and slope percentile, "ranking them by probability of profit and risk/reward." No numeric thresholds published `[403]`.
- **Curated Strategies** — "top-performing backtests from our database of over 300 million backtests," selected by "Balancing for optimal average profit per day while maintaining low p-values for statistical significance." No target values given `[403]`.
- **My Strategies** — continuous option scans on your parameters with real-time theoretical edge, POP% and Greeks, updated through the day `[403]`.
- **Time and Sales** — raw order flow per stock, including "Relative position size (contracts / avg. option volume 20d)" `[403]`.
- **Happenings** — unusual volume relative to the 20-day average `[403]`.
- Standard risk disclaimer; **no win rates or historical performance percentages are quantified on 403** `[403]`.

### 404 — Charting and trade analysis

- **Trade Builder** plots one ticker's price on a window extending into the future, with option legs placed on the chart (green long / red short) and draggable strike and expiration controls `[404]`.
- **Overlays**: auto-drawn support/resistance trendlines; breakeven line(s); earnings markers; **Value Vol** — "a fair-value cone projected forward from the volatility surface"; **68% IV Range** and **95% IV Range** (1σ and 2σ implied-move cones); per-strike open-interest or volume bars at future expirations; insider-trade markers `[404]`.
- **Always visible**: price panel; a sub-chart of **30-day IV, 20-day historical volatility and forward volatility**; vertical expiration lines; one custom secondary indicator `[404]`.
- **Per-trade sidebar**: Distribution, Forecast and Smoothed edge; POP; breakeven(s); reward-to-risk; max gain and max loss; net debit or credit. **Per-leg table**: price, ORATS theoretical value (SMV), implied volatility, delta `[404]`.
- **Options chain graph**: ATM IV line, smoothed IV skew curve, call and put mid-IV points, switchable volume/OI bars. Default table columns Bid, Mid, Ask, SMV; forecast value, Greeks, IV, volume and OI are addable `[404]`.
- **Outlook tab**: directional scoring over **3, 5, 10 or 20 trading days** across six cards — Stock Price and IV, IV vs Similar, IV Term Structure, Contango, Expiration IV Skew, Slope vs Similar `[404]`.
- **Risk Profile**: payoff diagram with POP, max gain, max loss, reward-to-risk; "What if?" controls for implied volatility and days to expiration; **portfolio mode** maps positions using "historical three-day price distributions" scaled from **−3σ to +3σ**, showing net Profit, Delta and Theta for the whole book `[404]`.

### 405 — Placing orders

- **Brokers: Tradier, TradeStation, Interactive Brokers.** ORATS calls itself "broker-agnostic" and frames this as "level the playing field" `[405]`.
- **IB caveat, verbatim scope:** "The Interactive Brokers integration relies on their API, which has known issues" — users should "review and confirm your trades carefully" `[405]`.
- **Limit-price selection.** Simple approach: use **S% edge** as the theoretical basis, setting a price "often somewhere between the bid and ask." Advanced: "smart execution" that changes "the limit price of your order as it spends more time in the market," "traversing the bid-ask spread." ORATS concedes this is "really difficult to get right" and says they are "working on some really neat tools" `[405]`.
- **Paper trading**: "a feature-complete paper trading platform" `[405]`.
- **No statement anywhere on 405 connects live fills back to the backtester's fill assumptions** `[405]`. This is a live gap the desk must close itself (§5 row 1, §6 item 3).

### 406 — Review

- **Automated journaling**: an automated process "after market close each weekday" captures executed trades; multi-leg strategies (iron condors, credit spreads) are recognized automatically; open positions "update every 15 seconds with real-time pricing" `[406]`.
- **IB path**: accepts CSV exports from TWS or Client Portal, "automatically validates the format, maintains chronological order for accurate P&L" `[406]`.
- **Metrics**: Starting P&L, Highest P&L, Lowest P&L, End P&L over the selected window; a P&L distribution chart by symbol; presets from **7D to All-time** plus custom ranges `[406]`.
- **Per-trade rows**: strategy classification, strikes/expiration, entry/exit prices, current mark for open positions, P&L in dollars and percent, duration held `[406]`.
- **Backtest-vs-reality reconciliation — the one place in the whole curriculum where ORATS asks for it:** "If your backtests showed consistent profits but your journal reveals break-even results, you've identified a critical disconnect." The procedure is to filter the journal by strategy type and compare expected against actual returns `[406]`.
- **Behavioral analysis**: closing winners early, letting losers run, performance by underlying, morning-vs-afternoon timing `[406]`.
- Portfolio-level Greeks aggregation is *not* covered here; it sits in Risk Profile `[404]`, `[406]`.

---

## 3. The ORATS backtest contract

This is the engine's behaviour stated as a specification, with the source for each line and a note on whether the user can change it.

### 3a. Entry

| Element | Specification | Source | Adjustable? |
|---|---|---|---|
| Signal timestamp (EOD) | Daily quote snapshot **3:46 PM ET** (14 min before close). Rationale: closing quotes are widened by market makers | `[301] [FAQ]` | **Fixed** |
| Fill timestamp (EOD) | **The same 3:46 PM snapshot** — signal and fill share one bar | `[301] [FAQ]` | **Fixed** |
| Signal/fill timestamp (intraday) | Any minute from **9:34 AM ET** to the close; default entry **9:34 AM** | `[304]` | Adjustable (minute) |
| Trade cadence | **One entry per day**, every day criteria are met → many concurrent overlapping positions ("10 trades on at the same time") | `[301]` | **Fixed** |
| Leg selection | Nearest match to a **target** DTE and a **target** delta inside a declared acceptable range. Worked example: target 40 DTE (range 30–50), target 0.65 delta (range 0.55–0.75); "the backtest will pick the closest target value" | `[FAQ]` | Adjustable |
| Additional leg filters (custom) | Ratio-weighted net delta `leg1ratio*leg1delta + leg2ratio*leg2delta`; strike-difference %; IV band (e.g. 15–80); option-price band (e.g. 0.05–0.25); spread yield = spread price ÷ stock price, bucketed vs comparable DTE-delta cells; leg-relationship constraints (DTE difference, delta totals, strike widths) | `[302] [304]` | Adjustable |
| Entry triggers | VIX, SMA(50/200), 14-day RSI, IV Percentile 1Y, Slope Percentile 1Y at fixed breakpoints (§2/302); custom mode adds **98 ORATS indicators** + MACD/RSI/SMA with AND/OR/mixed logic and wait periods | `[302] [304] [305]` | Adjustable in custom; **fixed breakpoints** in the precomputed library |

### 3b. Fills and slippage

**The formulas, exactly as ORATS states them** `[FAQ]`:

```
Buy  fill = Bid + (Ask − Bid) × slippage%
Sell fill = Ask − (Ask − Bid) × slippage%
```

- **Default single-leg slippage: 75%** `[301] [FAQ] [304]`.
- **Leg-count schedule (custom/intraday): 75 / 66 / 55 / 53** for 1 / 2 / 3 / 4 legs `[304]`.
- 301 gives the four-leg figure as **53%**; the FAQ gives **56%** for the same stated 75%-single-leg convention `[301] [FAQ]`. See §7.1.
- **Intraday slippage** is expressed as "a percentage of the bid-ask width **per side**" `[intraday]`.
- **Adjustable**: the slippage percentage is a user setting in custom/intraday mode `[304] [intraday]`. **Fixed**: the functional form — slippage is always linear in the quoted width and always applied to the 3:46 (or minute) quote, never to a theoretical value.

Interpretation for the desk: at 75%, a buy pays three-quarters of the way from bid to ask. That is **worse than mid (50%) but better than a full cross (100%)**. `templates/HYPOTHESIS_TEMPLATE.md` (k) already names this the *optimistic* bound of the cost bracket, with the full bid-ask cross as the conservative one; at four legs (53–56%) the ORATS fill is barely worse than mid, which is optimistic even by that framing.

### 3c. Mark-to-market

Marked at the **mid** of the daily snapshot `[301]`, `sources/research/orats-research-notes.md` §1. **Fixed.**

### 3d. Exits, stops, targets

| Element | Specification | Source | Adjustable? |
|---|---|---|---|
| Evaluation frequency (EOD) | **Once per day, at the 3:46 snapshot.** Intrabar path is invisible | `[301] [FAQ]` | **Fixed** |
| Evaluation frequency (intraday) | Stop and target "checked on every minute bar" | `[intraday]` | **Fixed** |
| Stop-loss levels (precomputed) | **−25%, −50%, −75%** | `[302]` | Fixed set |
| Profit targets (precomputed) | **+25%, +50%, +75%**; **+100%, +150%, +300%** debit only | `[302]` | Fixed set |
| Other exits | Delta reached; DTE reached; hold days; "a percent of the max spread profit attained"; indicator triggers | `[FAQ] [304]` | Adjustable in custom |
| Intraday defaults | **Stop loss 200%**; optional profit target; max hold days; DTE 1–30 | `[304]` | Adjustable |

### 3e. Rolls

**Not described anywhere in 301–305 or the FAQ.** The custom engine exposes hold-days and DTE-based exits, which can only approximate a roll by exiting and letting the next day's entry re-establish the position — and that next entry is subject to the same entry criteria. Treat "ORATS can backtest a roll" as **unsupported** until a roll parameter is found in the product itself.

### 3f. Commissions

- **EOD engine: absent.** 301 discusses slippage and never mentions commissions; the FAQ likewise gives no commission figure `[301] [FAQ]`. 303 refers to "standard slippage and commission assumptions" without quantifying them `[303]`.
- **Intraday engine: $0.65 per contract, default** `[304] [intraday]`.

An EOD four-leg iron condor backtest therefore carries four legs of ~53% slippage and **zero** commission. On Pardo's arithmetic — an active system at 200 trades/yr turned a $10,000 result into −$8,000 once $90/trade of cost was charged [P p.52–53] — this omission is not cosmetic for high-turnover cells.

### 3g. Capital, sizing, and the return denominator

- **Per-trade return** `[FAQ]`: `option profit / opening stock price`; with a stock leg, `(option profit + stock profit) / opening stock price`.
- **Aggregation**: "arithmetic interest" by default; geometric only if the user selects compound returns `[FAQ]`.
- **Stated reason**: "We use arithmetic returns to avoid path dependency and to avoid issues if more than 100% of a strategy returns are lost" `[FAQ]`.
- **Sizing in the equity graphs**: a **constant $100,000 per day** is assumed `[FAQ]`.
- **Two reporting bases**: notional (denominator = full notional of the underlying: a $5 call on a $100 stock = $10,000 notional against $500 outlay) and margin (denominator = capital required) `[301]`.

**What this actually is.** The reported series is not the equity curve of one account. It is the **arithmetic average return of a constant-notional daily ladder** — one new position opened every qualifying day, held to its exit, many overlapping. That object *is* tradeable if you actually run the ladder at constant size, and it is a reasonable estimator of that specific portfolio. It is **not** the return of anyone who takes one trade at a time, and every path statistic derived from it (Max Drawdown %, Drawdown Days, Sharpe, Sortino) inherits the ladder's diversification across entry dates. A single-position trader will experience a materially rougher path than the reported one (§8 H-OR3).

### 3h. Universe and date range

| Product | Symbols | Strategies | History |
|---|---|---|---|
| Precomputed library (Backtest Finder) | **100+** `[301] [403]` | **15** `[301] [403]` | 2007 → present |
| Custom EOD | "any US-optionable stock, ETF, or index"; **5,000+** `[304] [backtester]`; CSV upload of multiple weighted symbols | **45** (17 bullish / 13 bearish / 15 neutral) `[304]`; expirations all / weekly / monthly | **2007-01-03 → present** `[304]` |
| Custom intraday | **~140** (the backtest-finder universe), SPX default `[304] [intraday]` | **16** `[304] [intraday]` | 1-minute from **Aug 2020**; weeklies from **~Oct 2020** `[304]` |

- Intraday session window: **9:34 AM ET to the close**; DTE 1 (labelled 0DTE) to 30 `[intraday]`.
- Intraday **wide-quote filter**: excludes options whose bid-ask spread exceeds **5% of strike** (default) or **15% of mid** (default) `[intraday]`.
- Intraday **CSV signal upload**: "Upload a CSV of entry and exit timestamps and the engine trades your signal on real minute-level options prices" `[intraday]`.
- Quota: **2,000 custom backtests per month** with a subscription `[backtester]`.

### 3i. Fixed vs adjustable — summary

**Adjustable** (custom mode): symbols and CSV weights; date range within 2007→; strategy (45 EOD / 16 intraday); expiration class; all leg targets and acceptable ranges; >15 entry parameters; entry indicators with AND/OR/mixed logic and wait periods; exit rules; slippage percentage; commission (intraday); stop and target; hold days; entry/exit minute (intraday); data mode.

**Fixed** (no user control, per the lessons): the 3:46 PM snapshot itself; same-bar signal-and-fill; the linear-in-width fill formula; mid marking; one-entry-per-day path construction; arithmetic-return aggregation and the `/ opening stock price` denominator; the definitions behind the 37 metrics; the absence of commissions in the EOD engine; and — decisively — **the absence of any train/test split, walk-forward geometry, purge, embargo, or trial ledger anywhere in the product**.

**Fixed in the precomputed library specifically**: only the 302 breakpoints exist. The "300 million" is that discrete grid — symbols × strategies × DTE bucket × delta bucket × spread-yield bucket × {VIX, SMA, RSI, IVP, slope-percentile} buckets × {3 stops} × {6 targets} — enumerated in advance.

---

## 4. Their performance measures, and how "optimizing" searches

### 4a. The 37 metrics

303 names **37 performance metrics** and lists roughly two dozen of them (§2/303). **For not one of them does ORATS publish a formula.** The page discloses no risk-free rate, no annualization convention, and no benchmark `[303]`. The desk therefore cannot reproduce a single ORATS statistic from the trade log without guessing conventions — which means any ORATS number quoted in a research file must carry the tag **[claimed]** and, where it matters, be recomputed from the exported trades.

Definitions that *are* given, in words only `[303]`:
- **Sharpe ratio** — "gauges how much excess return a strategy provides relative to the risk taken, using standard deviation as a proxy for risk." (Excess over *what* is unstated.)
- **Sortino ratio** — same shape but "only considers downside volatility."
- **Notional return** — standardizes performance across symbols and strategies.
- **Margin return** — identifies "how efficiently your capital was used," with the 301 warning that broker margin "do not always present the actual risk."

The only sample-size control is a **minimum-market-days filter**, motivated by the 30-day example whose "performance metrics might be unreliable due to the small sample size" `[303]`. There is no minimum trade count, no degrees-of-freedom rule, no minimum number of years.

### 4b. The three ranking algorithms — the only formulas ORATS publishes

These are the objective functions that decide what the Backtest Finder and Curated Strategies surface. They are the most important numbers on 303 `[303]`:

**Best Overall Performance** (weights ≈ ⅓, ⅙, ⅓, ⅙):
| Component | Weight |
|---|---|
| Annual Return (Overall) | **33.3%** |
| P&L % Per Day Avg. | **16.6%** |
| Sharpe Ratio | **33.3%** |
| Sortino Ratio | **16.6%** |

**Best Conservative Winner** (weights are 2/11 and 1/11: three components at 18.2%, five at 9%):
| Component | Weight |
|---|---|
| Annual Return (Overall) | **18.2%** |
| P&L % Per Day Avg. | **18.2%** |
| Annual Sortino | **18.2%** |
| Max Drawdown % | **9%** |
| Strategy Win Rate | **9%** |
| Worst Annual Return | **9%** |
| Worst Monthly Return | **9%** |
| Sharpe Ratio | **9%** |

**Best Return on Risk**, stated as a formula:
```
P&L % Per Day Avg. / ( −1 × Average( Worst Monthly Return, Worst Annual Return, Max Drawdown % ) )
```

Also: "Sometimes it's good to filter the table based on p&l percent per day, as that can be a good baseline for an effective strategy" `[303]`.

**Desk reading.** "Best Overall Performance" is two-thirds raw return and Sharpe with **no drawdown term, no trade count, no deflation, and no cost sensitivity**. Pardo's warning applies verbatim — "Be careful what you ask for, because you may get it"; net profit alone "can come 60% from one trade," "can mask a losing second half," "ignores distribution, ignores risk," and "an unsound evaluation type can actually, and unwittingly, promote overfitting" [P p.83–84]. Pardo's own recommended objective is **PROM** (wins reduced by √#wins, losses inflated by √#losses) or PROM-minus-biggest-win, none of which ORATS offers. "Best Conservative Winner" is closer to doctrine — it puts 36% of its weight on worst-case terms (Max DD, worst month, worst year) — but still ranks the maximum of ~300 million candidates on an undeflated composite.

### 4c. How 305 searches — and what it says about overfitting

**What is scanned.** 305 describes *adding* indicators from a menu of **98 ORATS indicators** plus technical presets, combined with AND / OR / mixed logic and wait periods `[305]`. It does **not** publish the parameter grid, the ranges, or the number of combinations evaluated. The precomputed grid's discrete breakpoints are in 302; the optimizer's own search space is undisclosed.

**How results are judged.** Return improvement, Sharpe ratio, max drawdown, win rate, and a p-value — no hierarchy or single objective named `[305]`.

**What it says about overfitting — the good part.** 305 is the *only* page in the curriculum that engages the problem at all, and it does so directly: "The most dangerous pitfall in optimization is over-fitting - creating rules so specific to historical data that they fail in real trading," and traders "over-optimizing … based on gut feelings or random parameter adjustments … often leads to curve-fitting" `[305]`. The remedies offered:
1. **A p-value**, with the interpretation "A P-value below 0.05 means there's less than a 5% chance the improvement is random," and the instruction to prefer indicators with p < 0.05.
2. **Permutation testing**: "Runs **3,000 modified Monte Carlo simulations** to validate that your performance improvements are statistically significant, not random." What is permuted is not stated.
3. **Parsimony**: "Start with one or two indicators and add gradually"; "More indicators don't always mean better performance."

**What it says about out-of-sample — nothing.** The words out-of-sample, hold-out, walk-forward and cross-validation do not appear on 305 `[305]`. Nor anywhere else in the 300 series.

**Desk reading.** A 3,000-draw Monte Carlo permutation is structurally the *right family of test* — it is Masters' Monte Carlo permutation / White's Reality Check machinery [R2 p.341–344], and running it at all puts ORATS ahead of most vendor backtesters. But it is applied at the **wrong scope**. Aronson's requirement is that the resampling be shared across **every rule in the batch**, with the **maximum per draw** compared to the observed maximum; ORATS validates a *single indicator addition* against chance. And the stated p-value interpretation ("less than a 5% chance the improvement is random") is the classic inversion — p is P(evidence | null), not P(null | evidence) [R1 p.185–186]. Finally, a per-addition α = 0.05 with no familywise correction is exactly the regime in which, by construction, ~5% of null additions "pass": with M candidate additions the desk's own hurdle is BHY with c(M) = Σ1/j, or a **t ≥ 3.0 floor** [H p.15–17, 33 (37)].

---

## 5. Audit against the desk's doctrine

The bar is `docs/TEXTBOOK_DOCTRINE.md` §2e and `templates/HYPOTHESIS_TEMPLATE.md` §8 (a)–(n). Verdicts: **satisfies / partly / ignores**.

| # | Doctrine requirement | What the doctrine demands | What ORATS does | Verdict |
|---|---|---|---|---|
| 1 | **Execution realism / next-open fill** | Close-based signal fills at the **next** bar's open; a stop inside a bar's range is filled at the stop (worst case); costs reported at **both** bounds and no edge accepted that lives between them [R1 p.45–46; P p.52–55; template (k)] | Signal and fill share **one 3:46 PM snapshot** — same-bar, no lag `[301] [FAQ]`. Fills use **real bid/ask**, not theoretical values, with an explicit formula and 75% default `[FAQ]`. EOD stops are checked **once a day**, so the intrabar path Pardo's worst-case rule addresses is unobservable `[301]`. Intraday checks "every minute bar" `[intraday]`. Only the optimistic bound is produced | **Partly** |
| 2 | **Trial counting and DSR** | "Every backtest result must be reported in conjunction with all the trials involved in its production" [A2 p.232]; DSR ≥ 0.95 against E[max_N]; N̂ by ONC clusters; "the counter of trials cannot be turned back" [D p.10 fn 1; M p.120–121] | The product **is** the maximum of ~300 million precomputed backtests **[claimed]**, surfaced top-first by an undeflated composite score `[301] [403] [303]`. **No trial count is attached to any displayed result. No DSR, no PSR, no familywise correction, no effective-N.** The Curated Strategies tab explicitly selects "top-performing backtests from our database of over 300 million" `[403]` | **Ignores** |
| 3 | **Purged + embargoed CV** | Purge every training label overlapping the test period; embargo h ≈ 0.01T after it; "whenever we produce a train/test split" [A1 p.133–136]; overlapping labels require uniqueness weighting [A1 Ch. 4] | **No cross-validation of any kind, no train/test split.** Every backtest is one full-sample pass 2007→present. Worse, the engine's core design creates maximal label overlap on purpose — one entry per day, 10+ concurrent positions — and asserts this "eliminates any statistical bias" `[301]`, the exact inverse of the AFML position that overlapping labels inflate the effective sample and break the IID assumption every t-statistic rests on | **Ignores** |
| 4 | **Walk-forward, WFE ≥ 0.5** | Declare (E, T, S) with T ≈ 0.10–0.20·E, ≥ 10 rolls, WFE = annualized OOS ÷ annualized IS ≥ 50%, ≥ 50% of windows profitable, OOS DD ≤ 1.5× avg IS DD, no window > 50% of profit, re-optimize every T [P p.34, 67, 120–124, 151, 156] | 305 mentions **none** of walk-forward, out-of-sample, hold-out or cross-validation `[305]`. There is **no re-optimization cadence** and no OOS number anywhere in the product. Partial credit only: 303's metric set does report **1-year and 5-year returns and bullish- vs bearish-market returns** `[303]`, which serves Pardo's Ch. 8 *distribution-of-profit* inspection ("no one time period … disproportionately responsible" [P p.139]) — but that is a within-sample segmentation, not his Ch. 7 WFA | **Ignores** (period segmentation is a partial credit against a *different* Pardo rule) |
| 5 | **Plateau, not peak** | Select the plateau; reject a cell whose ±1-step neighbours fall >5–10%; score (P₍k−1₎+P₍k₎+P₍k+1₎)/3; batch mean − 1 SD > 0; ≥20–30% of cells above the floor; **no post-hoc finer scan around a winner** [P p.88–93, 110–114, 152–154] | The Finder and Curated Strategies **rank and surface the peak**; neither 303 nor 305 asks for neighbourhood stability, batch mean, batch SD, or percent-of-cells-profitable `[303] [403] [305]`. **However** — the precomputed grid is *dense and enumerable* along DTE, delta, spread yield, stop and target `[302]`, so the user can compute the plateau by hand from the same library. 305's "start with one or two indicators … more indicators don't always mean better performance" `[305]` is a qualitative echo of Pardo's "filter per day" warning [P p.48], with no df formula behind it | **Partly** — the data supports a plateau read; every default surfaces the peak |
| 6 | **Minimum backtest length / sample rules** | ≥ 30 trades per cell (50 adequate); ≥ 5 years containing a bull, a bear and a sideways market; df = signals − rules ≥ 10 × (rules + conditions) [P p.59, 65–66, 103, 111, 150]. MinBTL ≈ [E[max_N]/SR_target]² years [A2 Ch. 12 derived] | **Genuine strengths:** the history is **2007-01-03 → present ≈ 19.7 years** `[304]` and contains 2008, 2020 and 2022 bears plus long sideways stretches — Pardo's market-type coverage is comfortably met, and the metric set exposes bull/bear splits `[303]`. **Genuine gaps:** no minimum trade count, no df rule, no minimum years. The only control is a market-days filter `[303]`. And the MinBTL arithmetic fails at the library's own N — see §5a | **Partly** |
| 7 | **Survivorship** | Not to be assumed away; the universe must be as-of, not as-selected | **Silent.** No page in 301–305 mentions survivorship or publishes the symbol-selection criteria for the 100+ precomputed names or the ~140 intraday names `[301] [304]`. The intraday universe is explicitly "most-traded" `[intraday]` — most-traded *as of now*. A 2007-start backtest on a set chosen in 2026 embeds 19 years of hindsight about which names survived and stayed liquid. Custom mode on "any US-optionable stock, ETF, or index" `[304]` is structurally better, but ORATS never states whether delisted tickers are retained | **Ignores** (silent; structurally likely present in the precomputed and intraday universes — **unverified**) |
| 8 | **Costs** | Report at both bounds — ORATS 75%→53% optimistic, full bid-ask cross conservative — and accept no edge that lives between them [template (k)]; cost = commission + slippage [P p.52–53]; at market fills "most options strategies won't be profitable" [CM p.150 (134)] | **The best-audited part of the product.** An explicit formula (`Bid + (Ask−Bid)×s` / `Ask − (Ask−Bid)×s`), an explicit default (75%), an explicit leg-count schedule (75/66/55/53), applied to real quotes `[FAQ] [304]`. **But:** it produces only the optimistic bound; at four legs 53–56% is barely worse than mid; **EOD commissions are absent entirely** `[301] [FAQ]` (intraday charges $0.65/contract `[304]`); and assignment/exercise fees, early-assignment risk and pin risk are modelled nowhere | **Partly** |
| 9 | **Detrended / same-bias benchmark** (template (a)) | Score on detrended returns — subtract the window's mean daily log return — which equals benchmarking against a random rule with the same position bias; raw P&L on a long-biased entry over a drifting index "is not evidence" [R1 p.39–44, 491–492] | **No benchmark, no buy-and-hold comparison, no detrending anywhere in 303** `[303]`. Bull/bear-market return splits are a coarse regime segmentation, not a detrend. A long-delta options strategy on SPY 2007→2026 rides a very large drift | **Ignores** |
| 10 | **Best-of-batch null** (template (h)) | White's Reality Check or Masters' Monte Carlo permutation: resample the **same dates across every rule**, keep the **max per draw**, compare to the observed max; needs every trial's return vector [R2 p.341–344] | 305 runs **3,000 modified Monte Carlo simulations** and reports a p-value `[305]` — the right family of test, and more than most vendors do. But it validates **one indicator addition**, not the maximum over the batch; what is permuted is undisclosed; and the stated interpretation inverts p [R1 p.185–186]. No familywise correction across additions | **Partly** — right family, wrong scope, undisclosed mechanism |
| 11 | **Look-ahead truncation test** (template (l)) | Truncate the last 60 trading days of input, rebuild, require earlier rows identical [CQ p.70–71] | Not offered, not mentioned. **Open risk to verify:** 302's spread yield is bucketed "relative to comparable DTE and delta combinations" `[302]` — if "comparable" is computed over the full history rather than as-of, that is a look-ahead in an entry criterion. **Unverified**; the desk cannot resolve it from published pages | **Ignores** |
| 12 | **A real equity path** (template (b), (f); doctrine §2c) | Drawdown, TuW, HHI, Kelly and CPPI all require an actual account path [A2 p.223–229; C p.198–200] | ORATS deliberately produces an **arithmetic average of overlapping one-per-day entries** and says so: "We use arithmetic returns to avoid path dependency" `[FAQ]`. The reported Max Drawdown %, Sharpe and Sortino are statistics of that synthetic ladder — a real object if you trade the ladder at constant notional, but **not** the path of a trader taking one position at a time | **Partly** — valid for the ladder, mislabelled as "the strategy's" risk |

### 5a. The MinBTL arithmetic — the number that decides the whole question

Using the doctrine's own formula, E[max_N] ≈ (1−γ)·Z⁻¹[1 − 1/N] + γ·Z⁻¹[1 − 1/(N·e)] with γ = 0.5772 [A1 p.193; M p.117], and MinBTL ≈ [E[max_N] / SR_target]² years [A2 Ch. 12 derived]:

| Assumed independent trials N | E[max_N] (trial-SDs) | MinBTL at SR_target = 1 | Minimum in-sample SR for 19.7 yr to suffice |
|---|---|---|---|
| 1,000 (library collapses hard under ONC) | **3.26** | **10.6 years** | **SR ≥ 0.73** |
| 3 × 10⁸ (every precomputed cell counts) | **≈ 5.9** | **≈ 35 years** | **SR ≥ 1.33** |

Available history: **2007-01-03 → 2026-09-04 ≈ 19.7 years** `[304]`, so √T ≈ 4.44.

**Reading.** Selecting the single best backtest out of the ORATS library and treating its Sharpe as evidence requires that Sharpe to clear **0.73 at the most charitable independent-trial count and 1.33 at the literal one**, *before* any of the doctrine's other hurdles bite. Anything below that is not merely weak — 19.7 years of history is arithmetically **too short for the claim to be admissible at all** at that trial count, and the study "cannot pass and says so up front" [template (j)]. The library's own headline example — the intraday QQQ iron condor at "1,156 trades, 81% winners, a 0.64 Sharpe" **[claimed]** `[intraday]` — sits **below even the charitable floor**, and is drawn from a 6-year intraday window, not 19.7 years.

For calibration, Aronson's benchmark: the best of **6,402** useless daily S&P rules centres near **+11%/yr**, and a 10.25% result with naive p ≈ 0.0005 has White's Reality Check p = 0.82 [R3 p.457–459]. ORATS's search space is roughly **47,000 times larger** than that one.

### 5b. Where the audit lands

- **The engine is above the desk's median expectation for a vendor backtester.** Real quotes at a deliberately chosen snapshot, a published fill formula, a leg-count slippage schedule, 19.7 years covering three market types, minute-level stop evaluation intraday, a wide-quote filter, an explicit commission in the intraday product, and a curriculum that names curve-fitting as the central danger and ships a permutation test. Nothing here is fraudulent or hidden.
- **The search around the engine is below the bar in the way that matters most.** Rows 2, 3, 4, 9 and 11 are all "ignores," and they are the rows that decide whether a number is evidence. The product's core value proposition — instant access to the maximum of a ~10⁸-cell search — is precisely the operation the doctrine says must be deflated, and it is not deflated at any point.
- **The single sentence to carry forward:** *an ORATS backtest is a well-executed simulation of a specific constant-notional ladder, priced optimistically, selected from an enormous uncounted search, over a history too short for that search.* Every clause is separately actionable in §6.

---

## 6. How to use it anyway

The library is not evidence. It is an extremely fast, well-priced **hypothesis generator** with an unusually good execution model bolted to an unusually bad selection model. Six safe uses, in descending value.

**1. Every result is one ledger trial — log it when the query runs, not when it is reported.** A Backtest Finder query, a Curated Strategies glance, a custom run: each is a trial with a date, a return vector and a Sharpe [A2 p.232; D p.10 fn 1]. If the desk *ranks* the library to pick a candidate, the trial count for that candidate is not 1 — it is the size of the slice ranked, and the §5a floor applies. "Backtesting while researching is like drinking and driving" [A2 p.181] describes the Finder's intended workflow exactly; the discipline is to pre-specify before querying.

**2. Read the grid as a Pardo surface, not as a ranking — this inverts the library's chief liability into its chief asset.** Because the precomputed grid is dense and enumerable along DTE × delta × spread-yield × stop × target `[302]`, pull the **whole slice** for one (symbol, strategy) rather than the top row, and compute what ORATS does not: percent of cells profitable, batch mean, batch SD, **mean − 1 SD > 0**, and the neighbour-smoothed score (P₍k−1₎+P₍k₎+P₍k+1₎)/3 across each axis. Reject any cell whose ±1-step neighbours fall more than 5–10% [P p.88–93, 112–113]. Pardo's own illustration is the template: a 6-day peak at $12,500 with neighbours −$500 and $3,000 loses to a 13-day plateau at $7,000 with $6,500 and $5,000 beside it. Doing this by hand costs a few hundred rows of export and converts a top-1-of-300-million number into a legitimate plateau selection.

**3. Always bracket the cost.** ORATS is the optimistic bound by construction (75%→53% of width, no EOD commission). Re-run the same structure at **100% of width plus $0.65/contract/leg**, and require the sign to survive both. This is the desk's standing rule [template (k)] and Chan's three-way bid/mid/ask re-run [CM p.152–153 (136–137)]. Chan's EIA result is the cautionary base rate: the same straddle that earned at midprice **lost $27,110 per straddle per year** once exits crossed [CM p.149–150 (133–134)]. Note also the direction of the live/backtest gap: 402 prices at "net mid point of the bid-ask quotes" and 405 sets limits near S% edge "between the bid and ask" `[402] [405]` — the **live guidance is more optimistic than the backtest fill**, and neither models the trades you *don't* get filled on.

**4. Take the trade log, not the headline.** The exported per-trade list is the only ORATS output the desk can independently verify and extend. With the return vector you can compute what ORATS omits: PSR and DSR with the correct skew and kurtosis, HHI, 95% DD/TuW, block bootstrap CIs, PROM and PROM-minus-biggest-win as a Pardo objective, and the loss distribution the doctrine demands in place of a win rate [A2 p.223–233; P p.85–87; doctrine §2d "Report the loss distribution, never the hit rate"]. Recompute Sharpe yourself — 303 discloses neither the risk-free rate nor the annualization `[303]`.

**5. The intraday CSV signal upload is the one near-compliant path in the whole product.** Upload a **pre-registered, externally generated** event list (e.g. squeeze-fire timestamps from the desk's own ThinkScript, per `sources/research/orats-research-notes.md` §5.3) and let ORATS price it on real 1-minute quotes with stops checked every minute and $0.65/contract charged `[intraday] [304]`. Because the signal is generated outside ORATS, **the multiplicity is the desk's own and is small (N = 1 if pre-registered)** — which is exactly the condition §5a needs. Constraints: Oct 2020 → present only (~6 years, weeklies), ~140 names, 16 strategies, DTE ≤ 30. Still short of the 10.6-year MinBTL at N = 1,000, so keep the trial count genuinely at 1.

**6. Use 406 as the deployment monitor, with Pardo's seven-element profile.** 406 is the only page that asks for backtest-vs-live reconciliation, and asks well: "If your backtests showed consistent profits but your journal reveals break-even results, you've identified a critical disconnect" `[406]`. Attach Pardo's Step 6 profile — frequency/duration of trading, max drawdown, max run-up, average losing trade size and length, average losing run count/duration/$, average winning trade — and his rule that **any deviation must be explained or trading stops**, including profits above expectation [P p.36 (26)]. Post-deployment drawdown above **150% of the backtest drawdown** is the alarm [P p.128].

**Never use as evidence:** a Backtest Finder ranking; the Curated Strategies tab; the "Best Overall Performance" composite as an objective function (⅓ return + ⅓ Sharpe, no drawdown, no trade count, no deflation — Pardo's "be careful what you ask for" [P p.83]); or a 305 p-value < 0.05 on a single indicator addition as a pass on a batch.

**One structural use, cheap in trials.** Natenberg's family test — every volatility spread is a backspread, ratio vertical, long time spread or short time spread, and implied-below-forecast means positive vega [N2 p.170, 176] — is a **4-to-8-trial question**, not a 300-million-trial one. Asking the library whether the sign of a *family's* P&L flips with the IV-percentile bucket is a low-multiplicity question the library answers cheaply and legitimately. That is the shape of question to bring to it.

---

## 7. Contradictions

**Internal to ORATS:**

1. **Four-leg slippage: three numbers for one convention.** 301 says the 75% single-leg default corresponds to **53%** at four legs; the FAQ says the same 75% "translates to **56%** for four-leg spreads"; 304 publishes the schedule **75 / 66 / 55 / 53** `[301] [FAQ] [304]`. Use 53% as the documented default and treat 56% as stale; either way the four-leg fill is close to mid and should be re-run at a full cross.
2. **Intraday data start.** Aug 2020 `[301] [304]` vs **October 2020** `[backtester] [intraday]`. 304 partially reconciles: 1-minute data from August 2020, "weekly options coverage begins around October 2020" `[304]`. For any weekly/0DTE study the usable start is **October 2020**.
3. **Default intraday entry time.** 304 states a default entry of **9:34 AM**; the product page's worked example uses **9:45 AM** `[304] [intraday]`. The session itself opens at 9:34.
4. **Proprietary indicator count.** **98** on 305; **"700+ proprietary option indicators"** on 401; "hundreds" on 304 and the product page `[305] [401] [304] [backtester]`. Most likely two different objects — backtest-usable indicators vs scannable data fields — but ORATS never says so.
5. **Library size vs custom scope.** The 300-million figure attaches to the **100+ symbol × 15 strategy** precomputed library `[301] [403]`, not to the 5,000-symbol × 45-strategy custom engine `[304] [backtester]`. Quoting "300 million backtests across 5,000 symbols" would be wrong.
6. **Commissions exist in one engine and not the other.** Absent from the EOD engine `[301] [FAQ]`; **$0.65/contract** default intraday `[304] [intraday]`. The same iron condor is therefore costed differently depending on which product ran it.
7. **The overfitting warning contradicts the flagship feature.** 305 warns against curve-fitting and offers a p-value `[305]`, while 403's Curated Strategies tab is *by definition* the maximum of 300 million backtests, selected on profit-per-day with "low p-values" and no familywise correction `[403]`. The lesson and the product point in opposite directions.
8. **Which return basis feeds the rankings is unstated.** 301 prefers notional as "more conservative and consistent"; 303 says margin shows capital efficiency `[301] [303]`; the ranking algorithms specify "Annual Return (Overall)" without saying which basis `[303]`.

**ORATS vs the desk's library:**

9. **Overlapping entries as bias-elimination.** ORATS: entering one trade per day "eliminates any statistical bias" `[301]`. AFML: overlapping labels are the *source* of the bias, requiring uniqueness weighting, purging and embargoes [A1 p.133–136; Ch. 4]. This is the sharpest doctrinal conflict in the file, and the desk's position wins — ORATS's design produces a diversified ladder (a real and useful object) while destroying the independence every reported t-statistic assumes.
10. **Arithmetic averaging to "avoid path dependency."** ORATS treats path dependency as a nuisance to be averaged away `[FAQ]`. Chan and Natenberg treat it as the phenomenon: a gamma scalp's "profit is path-dependent" [CM p.154 (138)]; the P&L of an unhedged short spread is path-dependent and no distribution is given for it [N1 Open questions]. Averaging it away deletes the loss distribution the doctrine requires in place of a win rate.
11. **The p-value interpretation.** "A P-value below 0.05 means there's less than a 5% chance the improvement is random" `[305]` inverts the conditional — p is P(evidence | null), not P(null | evidence) [R1 p.185–186].
12. **Same-bar fill vs next-open.** ORATS's 3:46 snapshot serves signal and fill `[301]`; Aronson requires the next open [R1 p.45–46]. Partially defensible — 3:46 is 14 minutes before the close and ORATS gives a real market-microstructure reason for it — but it is still zero lag between observing an indicator and transacting.
13. **Live pricing vs backtest pricing.** 402 marks trades at the mid `[402]` and 405 sets limits near S% edge between bid and ask `[405]`, while the backtester fills at 75% of width `[FAQ]`. The live workflow assumes *better* fills than the backtest and neither accounts for unfilled orders — Chan's warning that mid-price execution "manually and expertly … is often an art rather than science" [CM p.172 (156)].

---

## 8. Testable hypotheses

Event-defined per `templates/HYPOTHESIS_TEMPLATE.md` §2 (bar, condition, universe, timeframe, code-level, data available at bar close only). All are pre-registration stubs; each needs a full template file before any run.

**H-OR1 — The peak decays, the plateau does not.**
*Event:* for each (symbol, strategy) in the precomputed library with ≥ 30 trades per cell, at the 3:46 ET bar of 2022-12-30, enumerate the full DTE × delta × spread-yield × stop × target slice.
*Claim:* the cell that the "Best Overall Performance" ranker places first on 2007–2022 data underperforms, on 2023-01-01 → present, the cell selected by Pardo's neighbour-smoothed score (P₍k−1₎+P₍k₎+P₍k+1₎)/3 with the ±1-step ≤10%-decay filter.
*Kills it:* the ranker's top cell also wins forward in ≥ 60% of slices; or fewer than 20 slices have ≥ 30 trades per cell.
*Hurdle:* sign test across slices at BHY, not per-slice t.

**H-OR2 — Sign survival at a full cross.**
*Event:* every entry generated by a pre-registered custom EOD backtest (one symbol, one strategy, one parameter set declared before running).
*Claim:* re-priced at **100% of bid-ask width plus $0.65/contract/leg**, fewer than 25% of the library cells with positive Sharpe at the 75/66/55/53 default retain a positive Sharpe.
*Kills it:* ≥ 50% retain it — in which case the ORATS default is close enough to the conservative bound to quote directly.
*Note:* this is the single cheapest test in the list and it re-prices every other ORATS number the desk holds.

**H-OR3 — The reported drawdown is the ladder's, not the trader's.**
*Event:* the same entry rule run twice — (a) ORATS's one-entry-per-day overlapping ladder, (b) a single-position variant that takes no new entry until flat.
*Claim:* the single-position path's max drawdown exceeds ORATS's reported Max Drawdown % by ≥ 1.5×, and its Sharpe falls by ≥ 30%.
*Kills it:* the two paths agree within 20% — in which case ORATS's path statistics can be quoted for one-at-a-time trading.
*Why it matters:* Kelly, CPPI and the system stop-loss are all computed from the drawdown [C p.198–200; P p.159–161]; using the ladder's number would size the book wrong.

**H-OR4 — Detrended, the long-delta edge is mostly drift.**
*Event:* any ORATS strategy whose average position delta over its holding period is > +0.15, on SPY/SPX 2007→present.
*Claim:* after subtracting the window's mean daily log return of the underlying scaled by realized average delta [R1 p.43–44, 491–492], the annualized return falls by more than half.
*Kills it:* the detrended return retains ≥ 75% of the raw figure.
*Note:* ORATS publishes no benchmark at all `[303]`, so this must be computed from the exported trade log.

**H-OR5 — The 305 p-value does not survive a batch correction.**
*Event:* add each of M ≥ 20 pre-declared indicators from the 98 to one fixed base strategy, one at a time, recording every p-value and every return vector.
*Claim:* the number with p < 0.05 is consistent with the null (≈ 0.05·M), and **no** addition survives BHY at α = 5% with c(M) = Σ_{j=1}^{M} 1/j, nor clears the t ≥ 3.0 floor [H p.15–17, 33 (37)].
*Kills it:* ≥ 2 additions clear BHY — which would make the 305 optimizer a legitimate screen worth wiring into the S-program.

**H-OR6 — The CSV upload path is the only one that can pass.**
*Event:* pre-registered squeeze-fire timestamps on the ~140-name intraday universe, Oct 2020 → present, with one structure and one exit corridor declared before the upload.
*Claim:* the uploaded-signal backtest (N = 1 trial, real minute quotes, minute-checked stops, $0.65/contract) clears DSR ≥ 0.95, while the best-matching structure *discovered by ranking* the EOD library on the same names does not, at either N in §5a.
*Kills it:* the uploaded signal fails DSR too (the signal has no edge — a clean negative result), or the ranked library cell also clears at N = 3×10⁸ (very unlikely; would require SR > 1.33 on 19.7 years).
*Constraint:* ~6 years of weeklies is below the 10.6-year MinBTL at N = 1,000, so the trial count must genuinely stay at 1.

**H-OR7 — Survivorship in the 100-symbol library.**
*Event:* the 100+ precomputed symbols as listed today, vs a universe reconstructed as-of 2007-01-03 by option liquidity, both run on the same strategy and parameters 2007→present.
*Claim:* median annualized return on the current-100 exceeds that on the as-of-2007 universe by ≥ 200 bp.
*Kills it:* the gap is under 50 bp, or ORATS confirms delisted tickers are retained.
*Blocker:* requires the precomputed symbol list, which ORATS does not publish `[301]` — the desk must enumerate it from the product or ask ORATS directly.

---

## 9. Open questions the pages do not answer

1. What is permuted in the "3,000 modified Monte Carlo simulations" `[305]`? Returns, entry dates, the indicator series, or the label? Without this the p-value cannot be interpreted.
2. Is the spread-yield bucket ("relative to comparable DTE and delta combinations" `[302]`) computed as-of each bar, or over the full history? The latter is a look-ahead in an entry criterion (§5 row 11).
3. Which return basis (notional or margin) feeds the three ranking algorithms `[303]`?
4. What is the risk-free rate and the annualization convention behind the reported Sharpe and Sortino `[303]`?
5. What are the 100+ precomputed symbols, and how were they selected `[301] [403]`?
6. Does the EOD engine charge any commission at all, or is 303's "standard … commission assumptions" `[303]` a reference to the intraday $0.65 only?
7. Is there any roll parameter in the product, given that 301–305 and the FAQ describe none (§3e)?
8. Does the custom engine allow slippage above 100% of width (for a stress bound), or is 100% the ceiling?

Items 1, 2, 4 and 6 are answerable by a single support email and would each move a §5 verdict; item 5 unblocks H-OR7.
