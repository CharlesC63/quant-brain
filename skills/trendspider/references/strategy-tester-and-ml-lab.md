# Strategy Tester, Group Strategy Tester, Strategy Bots, and ML Quant Lab

All claims sourced; `[observed 2026-08-25]` = user's logged-in account
(quant-brain/sources/research/orats-trendspider-browser-findings-2026-08-25.md). Fetched 2026-08-25.

Contents: 1 Strategy Tester setup · 2 Fill & execution model · 3 Exit types · 4 Metrics · 5 Limits & plan
depth · 6 Group Strategy Tester · 7 Strategy Bots & webhooks · 8 ML Quant Lab step-by-step · 9 ML quality
assessment rules · 10 ML formula language · 11 Suggested research protocol for this trader

## 1. Strategy Tester setup
KB: https://help.trendspider.com/kb/strategy-tester/accessing-and-using-the-strategy-tester ·
https://help.trendspider.com/kb/strategy-tester/what-is-the-strategy-tester ·
product page https://trendspider.com/product/strategy-development-and-backtesting-tools/
- Open from the bottom dock ("Strategy Tester") `[observed]`; strategies can be described in natural language
  (AI button on the Script box) or built in the Visual Script editor; saved examples on the user's account:
  "Meta 1hrly Squeeze Test", "NFLX Squeeze Breakout on Volume…", samples "AAPL 8/21 EMA Cross", "RSI+BB Vol" `[observed]`.
- Settings: single timeframe (1 min…Yearly; minimum by plan), depth as number of candles or date range (capped by
  plan), chart type / price source (candles, Heikin Ashi, Raindrop, line), extended hours on/off, direction **long or
  short** (never both in one strategy), trade cost % per trade.
- Entry: Visual Script (indicators incl. custom-indicator lines and `register_signal` outputs, candlestick/chart
  patterns, fundamentals, AI models) or "List of Signals" (explicit timestamps). One entry per position — "You can not
  scale into a position or have multiple entries in a row."
- Exit: Script · Take Profit · Stop Loss · Trailing Stop · Entry Invalidated · # Candles Passed (optionally gated by
  P/L thresholds) · List of Signals. "Any exit will exit 100% of the position."
- Always click Save between iterations; "Launch as Strategy Bot" after a run.

## 2. Fill & execution model
KB: https://help.trendspider.com/kb/strategy-tester/understanding-strategy-tester-from-trendspider
- "The Strategy Tester checks conditions at the close, and if conditions are found to be true, then it will execute on
  the open of the following candle." Execution price is the "Trade By Next" setting (default open; open/high/low/close/
  averages available).
- "Backtesting assumes perfect execution and zero slippage… perfect liquidity" and "$0 broker fees" unless Trade Cost is set.
- "Our back tester assumes that you always can afford an entry, never mind what kind of losses you have had" — no
  position sizing, no margin, effectively 100% of equity per trade; equity compounds.
- Heikin Ashi / Raindrop: conditions use the synthetic bars, fills use raw OHLC.
- Cannot backtest indices or options (stocks, ETFs, futures, crypto, forex, OTC OK).
- Single timeframe per test; multi-timeframe logic needs a custom indicator that lands HTF data onto the test TF.
- Depth caveat from the KB: 7,000 1-minute candles ≈ 5 trading days; 7,000 daily candles ≈ 39.5 years.
- Philosophy quoted by TrendSpider: a backtest "can't ever tell you 'You must take this strategy for a ride now', but
  it can easily tell 'Never use this strategy'".

## 3. Exit types in detail
Same KB. TP/SL/Trailing can be expressed as
1. percent: `entry_price * (100 + take_profit_percent) / 100`
2. price units: `entry_price + take_profit_value`
3. ATR(7) multiples: `entry_price + take_profit_value * ATR(7)`
Reference point: entry price, or open/high/low/close/HL2/OC2/HLC3/OHLC4 of the entry candle or prior candles.
Trigger mode: "immediately at the given level" (intrabar touch fills at the level — ignores gaps through the level) or
"after candle close" ("simulates market orders post-close… matching Strategy Bot behavior"). Choose "after candle close"
when the strategy will be run as a bot, because bots never fire stops intrabar (§7).
Entry Invalidated = exit when the entry script is no longer true. Candles Passed = time stop, optionally only if P/L
beyond thresholds. Conflicting entry and exit on the same candle: bots mute both (§7); the tester "does not allow
entering at the same candle right after exiting" per the JS strategy template (strategies.md).

## 4. Metrics (definitions)
KB: https://help.trendspider.com/kb/strategy-tester/understanding-charts-in-strategy-tester
| Metric | Definition (quoted/paraphrased) |
|---|---|
| Net Perf (all / last 1M…5Y) | compounded equity-curve return; "+10% then +10% yields 121%" |
| Asset Performance | buy & hold overlay (dashed line) |
| Win Rate | % and count of winners; flagged when below the breakeven needed for the R:R used |
| Profit Factor | avg winning trade ÷ avg losing trade magnitude (note: TrendSpider's definition uses averages, not gross sums) |
| Expectancy | `(rrRatio * winRatio) − lossRatio` |
| Max Drawdown | biggest % pullback of the equity curve |
| Sharpe / Sortino | trailing 90-day (30 for intraday) risk-adjusted return, annualized |
| Realized Volatility | trailing annualized vol of the equity curve (30/90) |
| Avg Win / Avg Loss, Trades per day/month, Avg Trade Length (candles) | |
| Correlation | Pearson of per-candle % change vs Buy & Hold |
| Exposure | % of time in position |
| Position Contribution / Return Distribution | outlier dependence; red/green scatter of every trade |
Interpretation cautions: Sharpe on a 90-day trailing window is not comparable to annual Sharpe from other tools;
Profit Factor here is an average ratio, not gross-profit/gross-loss; compounding at 100% allocation inflates both
returns and drawdowns relative to fixed-fraction sizing. Cross-check any candidate in an external engine before
trusting it.

## 5. Limits & plan depth (https://trendspider.com/pricing/, fetched 2026-08-25)
| | Standard | Premium | Enhanced | Advanced |
|---|---|---|---|---|
| Backtest depth (candles) | 2K | 10K | 20K | 30K |
| Min backtest/scan TF | 2h | 5m | 1m | 1m |
| Group-test symbols/combos | 50 (53 per blog) | 150 | 250 | 510 |
| Workspaces / bots / alerts | 5 / 5 / 10 | 10 / 10 / 50 | 15 / 50 / 100 | 20 / 100 / 400 |
Depth add-on $39/mo ("10,000 candles are the maximum depth by default; additional backtest range expansion is available
as an upgrade" per KB). The user's account reports a 6-workspace allowance (has 7) `[observed]` → legacy plan; treat the
table as indicative and read limits off the account.

## 6. Group Strategy Tester
Blog: https://trendspider.com/blog/group-strategy-tester/ — runs "one or more strategies, across one or more timeframes
and backtest depths, against as many symbols as you want" (watchlists, sectors, indexes, holdings). Output is a
heat-mapped table, one row per (strategy × timeframe × symbol) with Net Perf, Max DD, Sharpe etc., plus bubble/column
charts and export. It "runs an independent backtest on each symbol and ranks the results side by side" — NOT a
portfolio simulation (no capital sharing, no concurrent-position constraint). Combos per run: 53/150/250/510. S&P 500
needs Advanced or slicing by sector. `[observed]`: the dock lists "test on single symbol / list / multiple strategies".

## 7. Strategy Bots & webhooks
KB: https://help.trendspider.com/kb/trading-bots/trading-bots · https://help.trendspider.com/kb/alerts/webhooks ·
product: https://trendspider.com/product/trade-timing-and-execution-tools/
- Create from Strategy Tester ("Launch as Strategy Bot"), Alerts&Bots menu, or Bot widget. One strategy × one symbol
  × one timeframe (5 min … Daily) per bot.
- "Bots check their conditions as soon as the corresponding candle closes, in 40 to 60 seconds." "Stop-losses,
  take-profits, and trailing stops will only be fired 'as soon as the corresponding candle closes'—never intrabar."
- Starting mid-position: "Generate the first entry after the next exit" or "Generate the entry signal immediately"
  (SL/TP computed from the historical entry).
- Notifications: SMS, email, webhook (entry URL + exit URL + body template; 0–5 retries, 3 s apart; 5 s timeout;
  source IP 3.12.143.24). Placeholders: `%bot_name% %bot_symbol% %bot_timeframe% %bot_status% (in_position|not_in_position) %last_price%`.
  Alert webhooks: `%alert_name% %alert_symbol% %alert_note% %price_action_event% (touch|break_through|bounce|script_returned_true) %last_price%`.
  Body is sent as JSON if it parses as JSON, else text/plain; headers `X-requester: trendspider`, `X-reason: alert-webhook`.
- Broker routing via SignalStack (https://help.trendspider.com/kb/webhooks-56eab0912c4ac1ec/direct-connection-with-signalstack-using-webhook)
  or TradersPost (https://help.trendspider.com/kb/webhooks-56eab0912c4ac1ec/direct-connection-with-traderspost-using-webhook).
- Safety: bots auto-stop if backtest signals shift between consecutive runs (repainting inputs); extended hours are
  disabled at creation; same-candle entry+exit conflicts are muted; "Run it as a bot, but don't attach it with any broker
  webhooks: enable verbose control notifications and wait for a couple of days" = paper trading.
- Alerts (Multi-Factor): evaluated on candle close, min TF 5 min, expirations in calendar days, "Happened Within" window
  2–29 candles, ext-hours optional. https://help.trendspider.com/kb/faq/alerts-faq-markdown-html

## 8. ML Quant Lab step-by-step (a.k.a. AI Strategy Lab / ML Quant Strategies)
KB hub: https://help.trendspider.com/kb/ai-strategies · product: https://trendspider.com/product/machine-learning-quant-trading-strategy-lab/ ·
launch blog: https://trendspider.com/blog/introducing-trendspiders-ai-strategy-lab/ · walkthrough: https://blog.traderspost.io/article/ai-strategy-trading-with-trendspider
Account: workspace "ML Quant Lab" at `/ai_studio`, labelled beta; blurb: "leverage classic Machine Learning for
discovering tradable signals with a fixed Reward-to-Risk ratio"; models output win% at confidence thresholds and the
UI says "you should backtest it" `[observed]`.
1. **Learning data set** (https://help.trendspider.com/kb/ai-strategies/creating-an-ai-strategy-data-set): one symbol +
   timeframe + date range (the KB workflow says "Focus on one market").
2. **Prediction target** (https://help.trendspider.com/kb/ai-strategies/creating-an-ai-strategy-2-what-you-want-to-predict):
   a candle is a positive label when "over the course of the next {HORIZON} candles the price hits your TP and never ever
   hits your SL" (Conservative) or "hits your TP and either never hits your SL, or hits it after the TP" (Aggressive).
   TP/SL define a fixed R:R; "There is an infinite set of combinations of TP/SL which yield the same RR" — choose ones that
   occur "often enough" but not so often the model can't discriminate. Yellow candles preview the labels; dark green =
   Open+TP, translucent green = Open+2×TP. "Short horizons might be easier to predict but… imply smaller TP/SL."
3. **Model type** (https://help.trendspider.com/kb/ai-strategies/creating-an-ai-strategy-3-type-of-the-model): Random
   Forest (non-linear), KNN (pattern similarity), Naive Bayes (independent inputs), Logistic Regression (linear log-odds).
4. **Inputs / features** (https://help.trendspider.com/kb/ai-strategies/creating-an-ai-strategy-4-model-inputs-features):
   indicators, custom-indicator outputs (so the Squeeze Pro port's momentum/state can be features), fundamentals, alt
   data, and formula-language expressions (§10); LLM prompt box can propose features. KB tip: for each indicator "try a few
   different lengths… Also try the first and second derivatives of it."
5. **Train** — wait for convergence.
6. **Assess** (§9) → discard bad models.
7. **Crossbreed** (https://help.trendspider.com/kb/ai-strategies/creating-an-ai-strategy-6-crossbreed-good-models): pick the
   3 best per model type, crossbreed, add 1–2 fresh models per generation.
8. **Deploy** → model appears in Strategy Tester (as entry condition with a confidence threshold), Scanner, Alerts, Bots,
   and can be painted on charts. Backtests "return the same performance signals you get for rules-based strategies".
Compliance: "Certain asset classes cannot be used for training models due to compliance restrictions."

## 9. ML quality-assessment rules (https://help.trendspider.com/kb/ai-strategies/creating-an-ai-strategy-5-assessing-quality-of-models,
https://help.trendspider.com/kb/ai-strategies/workflow-for-experimenting-with-ai-models)
- Confidence-vs-Win% chart on TEST data. Confidence = model conviction (e.g., % of RF trees voting yes). "It's very
  important not to misinterpret 'being confident' for 'being right'."
- Zones: red = win% below the R:R breakeven (`breakeven = 1 / (1 + RR)`; e.g., RR 2 → 33.3%), orange = within 5 points
  above, green = more than 5 points above. Only green thresholds are worth backtesting.
- Two gray vertical lines = win% at 50% confidence when the test set is the first 20% vs the last 20% of data; far apart
  ⇒ the model "captured noise". Dotted area = random-signal baseline; dots inside it ⇒ "the chart is looking nice because
  of the overall direction of a market".
- "Feature importance has no relation to quality of signals"; not comparable across model types.
- "If you're seeing a damn awesome Confidence vs Win% chart, double check whether any of your inputs happen to be
  unbound" (raw price/volume levels) — normalize to returns, distances, ratios, z-scores.
- Data hygiene: train/test split is internal, but because model selection uses test metrics, "backtesting on completely
  unseen data is mandatory before deployment" — reserve "~2,000 candles" of the most recent data; if training was
  Jun-2020…Jun-2024, backtest before Jun-2020 or after Jun-2024.
- Suggested loop: 5 KNN + 5 RF → assess → crossbreed top 3 of each → repeat with fresh models → OOS backtest → paper bot.
- Additional caveats not stated by TrendSpider but implied by the design: labels overlap (a positive at bar t and t+1
  share the same future path) so effective sample size is far below the candle count; fixed TP/SL in % ignores vol
  regime (prefer ATR-scaled features); the confidence threshold is itself a tuned parameter — pick it on the train/test
  chart, then judge only on the held-out backtest.

## 10. ML formula language (https://help.trendspider.com/kb/ai-strategies/formula-language-reference)
Variables `O H L C V`; lookback `C[1]` = close one candle ago; operators `+ - * /`, `&& ||`, ternary `? :`; reference other
inputs by their ID letter (e.g., `100 * (C - B) / (A - B)` for %B when A/B are the band inputs). Functions: `log`, `log10`,
`log2`, `abs`, `sqrt`, `ma(series, n)` (SMA), `max(series, n)`, `min(series, n)`, `sum(series, n)`, `stdev(series, n)`.
Constraint: "Functions can't take expressions containing mathematical operators as 'series'" — build intermediate inputs.
Examples: `(C - C[1]) / C[1]`, `C - ma(C, 20)`, `(H - L) / C`.

## 11. Suggested research protocol for this trader (squeeze / EMA systems)
1. Port the study (SKILL.md) → register signals (`Squeeze Fired`, `Fired Long`, `Bull Stack`, …).
2. Scanner: universe = user's watchlist; condition "SqzPro Squeeze Fired Signal emerged (1 candle ago)" on the
   trade TF + "Bull Stack Signal active" on a higher TF (max 3 TFs). Save; schedule daily.
3. Strategy Tester: long only; entry = the same Visual Script; exits = ATR(7)-based SL/TP with "after candle close";
   trade cost ≈ realistic commission+slippage in %; depth = full plan depth; check Exposure, Position Contribution
   (outlier dependence) and win rate vs R:R breakeven.
4. Group Strategy Tester across the watchlist and 2–3 TFs; look for consistency, not the best cell (multiple-testing).
5. ML Quant Lab: features = normalized squeeze state, momentum, momentum slope, EMA distances in ATR units, RSI,
   relative volume; target R:R and horizon matching the manual rules; OOS backtest on ~2,000 held-out candles; only
   then a verbose-notification bot with no broker webhook.
6. Cross-validate any survivor outside TrendSpider (the OptionsRR/ORATS engines in this repo) before real capital.
