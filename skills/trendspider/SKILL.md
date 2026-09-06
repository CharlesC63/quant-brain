---
name: trendspider
description: TrendSpider platform domain knowledge for a thinkorswim trader — the JavaScript Custom Indicator Editor API (describe_indicator/paint/for_every/register_signal, MTF via request.history), a verified thinkscript→TrendSpider mapping with a working TTM Squeeze Pro port, Strategy Tester fill/metric caveats, Market Scanner, Alerts & Strategy Bots (webhooks), ML Quant Lab workflow and overfitting rules, SpotGamma Levels setup, plan limits and gotchas. Use this skill whenever the user mentions TrendSpider, a TrendSpider script/custom indicator/JS indicator, porting thinkscript / TOS studies / Pine to TrendSpider (TTM Squeeze, Squeeze Pro, EMA 8/13/21, Simpler Trading studies, Ready Aim Fire), Strategy Tester or Group Strategy Tester backtests, Market Scanner scans, ML Quant Lab / AI Strategy Lab models, Sidekick, raindrop charts, MTFA, Visual Scripts, TrendSpider alerts/bots/webhooks, or SpotGamma levels inside TrendSpider — even if they only say "my charting platform" and you know it is TrendSpider.
---

# TrendSpider

Sources: every claim carries a URL or `[observed 2026-08-25]` (user's logged-in account, see
`quant-brain/sources/research/orats-trendspider-browser-findings-2026-08-25.md`). `[UNVERIFIED]`
marks things the docs do not state — say so to the user rather than guessing.
Docs root: https://charts.trendspider.com/scripting/docs/ (pages `#/api`, `#/painting`, `#/signals`,
`#/strategies`, `#/common_mistakes`, `#/limitations`, `#/migrating_from_other_platforms`, `#/examples`).
TS type defs (canonical function list): https://charts.trendspider.com/scripting/docs/files/index.d.ts

## Mental model (read first — this is where TOS habits break)

1. **Whole-array execution.** A script runs ONCE over the entire candle set; `close` is an array
   (`close[0]` oldest, `close[close.length-1]` newest). No per-bar state, no `rec`, no `[1]` history
   operator — use `shift(series, 1)` (series) or `x[i-1]` (inside a loop). Negative shift = future
   data = repainting. https://charts.trendspider.com/scripting/docs/#/scripting_language
2. **Same script everywhere.** A custom indicator's painted lines and `register_signal()` outputs
   become conditions in Scanner, Multi-Factor Alerts, Strategy Tester and Bots via Visual Scripts.
   https://charts.trendspider.com/scripting/docs/#/signals
3. **Metadata is captured at Save.** Every `paint()`/`register_signal()`/`fill()`/`paint_overlay()`
   must execute on every run with a FIXED name; conditional or dynamically-named paints are silently
   dropped later. Paint `series_of(null)` instead of skipping. https://charts.trendspider.com/scripting/docs/#/common_mistakes
4. **Backtest ≠ bot.** Strategy Tester enters at next candle open with perfect fills; Bots fire
   SL/TP only on candle close (never intrabar). Pick "after candle close" TP/SL in the tester to match.
   https://help.trendspider.com/kb/strategy-tester/understanding-strategy-tester-from-trendspider ·
   https://help.trendspider.com/kb/trading-bots/trading-bots

## Scripting API quick reference (verified in api.md + index.d.ts)

| Need | Call |
|---|---|
| Declare | `describe_indicator(name, 'price'|'lower', { decimals, shortName, warmup })` — lower OR price, never both |
| Inputs | `input.number(t, def, {min,max})`, `input.select(t, def, [opts])`, `input.boolean`, `input.color`, `input.text`, `input.symbol`, `input(t, def, opts)`; reserved name `offset` shifts all lines forward |
| Price | `open high low close volume time hl2 oc2 hlc3 ohlc4 wclose body_top body_bottom`; dynamic: `market[input('Price','close',constants.price_source_options)]` |
| MAs | `sma ema wma wildma(=RMA/Wilders) hullma vwma alma kama linreg custwma indicators.tema`; dynamic: `indicators[type](s, n)` with `constants.ma_types` |
| Stats/range | `stdev variance absdev highest lowest sum momentum roc correlation atr(n) / atr(h,l,c,n) compute_band(line,'St.Dev.'|'ATR'|'Percentage'|'Constant',mult,len)` |
| Oscillators | `rsi stochastic stochastic_rsi cci mfi cmo tsi will_r bop psar supertrend vortex indicators.adx twap vwap(fromIdx)` |
| Pivots | `fractal_high/low(s,len)`, `pivot_high/low(s,left,right)`, `zigzag_points()` — all REPAINT (use offsets in backtests) |
| Series math | `add sub mult div max_of min_of shift(s,n) cut_series series_of(v) horizontal_line(v) line(i1,p1,i2,p2)` |
| Per-bar logic | `for_every(s1, s2, ..., (v1, v2, ..., prevResult, index) => ...)`; `sliding_window_function(s, n, values => ...)`; plain `for` loops + `series_of(null)` |
| Paint | `paint(series, {name,color,style,thickness,hidden,invisibleByDefault,hideInLegend,ignoreWhenScaling})` styles: `line column stacked_column dotted ladder labels_above labels_below area arearange columnrange candles boxplot bubble` (`histogram` also accepted in examples); `color` may be a per-bar series of CSS colors |
| Fills/candles | `color_cloud(s1,s2,c1,c2)`, `fill(paintRef1, paintRef2, color, opacity)`, `color_candles(colorSeries)`, `paint_label_at_line(ref, idx, text)`, `paint_overlay(name,{position},{rows:[{cells:[{text}]}]})`, `paint_projection` |
| Signals | `register_signal(booleanSeries, 'Name')` → UI operators: Signal emerged / active / disappeared / not active |
| MTF/other data | `await request.history(ticker, 'D'|'W'|60|..., {ext_session, chart_type})` → `{time,open,high,low,close,volume}`; then `land_points_onto_series(src.time, values, time, 'eq'|'ge'|'le')` + `interpolate_sparse_series(s, 'constant')`; limits 16 calls on-chart / 6 in scanner+backtest |
| Alt data | `request.earnings/news/unusual_options/dark_pool/short_volume/fred_series/fundamental/market_breadth/options_data_for_expiration/http(url)` (http max 6/script) |
| Context | `current.ticker current.resolution ('5','60','D') current.chart_type current.session current.assetType current.is_ext_hours`; `time_of(ts)` → `{hours,minutes,dayOfWeek,...}`; timestamps are Unix **seconds** |
| Libs | `library('jstat'|'lodash'|'tinycolor2'|'moment-timezone'|'fft-js'|'papaparse'|'fast-xml-parser'|'binary-search-bounds')` only |
| Guard | `assert(cond, msg)`, `throw Error('...')` → message shows in Chart Key |

Legacy aliases seen in official examples/community code but not in index.d.ts: `prices[...]` (= `market`),
`constants.ticker`/`constants.resolution` (= `current.*`), `session_of()` (docs use `bar_at()`), `input.string`
(= `input.text`). Prefer the canonical names. Full reference with URLs: `references/scripting-api.md`.

### Minimal correct indicator
```js
describe_indicator('EMA 8/13/21 Stack');                       // price pane
const e8 = ema(close, input.number('Fast', 8, { min: 1 }));
const e13 = ema(close, input.number('Mid', 13, { min: 1 }));
const e21 = ema(close, input.number('Slow', 21, { min: 1 }));
paint(e8,  { name: 'EMA 8',  color: '#00c853' });              // fixed names, always painted
paint(e13, { name: 'EMA 13', color: '#ffab00' });
paint(e21, { name: 'EMA 21', color: '#d50000' });
color_cloud(e8, e21, '#00c85333', '#d5000033');
const bull = for_every(e8, e13, e21, (a, b, c) => a > b && b > c);
const bear = for_every(e8, e13, e21, (a, b, c) => a < b && b < c);
register_signal(bull, 'Bull Stack');                            // scannable / backtestable
register_signal(bear, 'Bear Stack');
```

## thinkscript → TrendSpider mapping (essentials; full table + pitfalls in `references/thinkscript-porting.md`)

| thinkscript | TrendSpider JS | Note |
|---|---|---|
| `declare lower;` / `declare upper;` | `describe_indicator(name,'lower')` / `'price'` | one pane per script |
| `input n = 20;` / `input price = close;` | `input.number('n', 20)` / `market[input('Price','close',constants.price_source_options)]` | |
| `input mode = {default A, B};` | `input.select('Mode','A',['A','B'])` | returns string |
| `Average(x,n)` / `ExpAverage` / `WildersAverage` / `WMA` / `HullMovingAvg` | `sma` / `ema` / `wildma` / `wma` / `hullma` | `MovingAverage(type,…)` → `indicators[type]` |
| `StDev(x,n)` | `stdev(x,n)` | population vs sample not documented — compare vs built-in BB `[UNVERIFIED]` |
| `TrueRange(h,c,l)` / `ATR(n)` | manual TR loop then `sma`/`wildma`; or `atr(n)` | `atr()` smoothing method not documented `[UNVERIFIED]` |
| `Inertia(x,n)` (LSMA endpoint) | `linreg(x,n)` or explicit `lsma()` below | `linreg` endpoint semantics assumed `[UNVERIFIED]` — the explicit version is exact |
| `Highest/Lowest(x,n)`, `Sum` | `highest/lowest(x,n)`, `sum` | |
| `x[1]` / `x[-1]` | `shift(x,1)` / `shift(x,-1)` (or `x[i-1]` in loops) | `[-1]` = lookahead → repaint |
| `rec v = v[1] + …` / `CompoundValue` | `for` loop over `series_of(null)` or `for_every(..., (…, prev, i) => …)` | `prev` is undefined on bar 0 — guard |
| `plot p = …;` `SetPaintingStrategy(HISTOGRAM/POINTS/ARROW_UP)` | `paint(s,{style:'histogram'})` / `{style:'dotted'}` / `{style:'labels_below'}` with `'▲'` | |
| `AssignValueColor(if … then Color.X …)` | `paint(s,{ color: for_every(…, ()=>'css') })` | per-bar color series |
| `AssignPriceColor` | `color_candles(colorSeries)` | disables MTFA secondary TF |
| `AddCloud(a,b,up,down)` | `color_cloud(a,b,up,down)` | |
| `AddLabel(yes, text)` | `paint_overlay('Label',{position:'top_right'},{rows:[{cells:[{text}]}]})` | table, not per-bar |
| `AddChartBubble` | `paint(sparseTextSeries,{style:'labels_above'})` | |
| `Alert(cond,…)` | `register_signal(cond,'Name')` → build Multi-Factor Alert on it | |
| `close(period=AggregationPeriod.DAY)` | `request.history(current.ticker,'D')` → `shift(daily,1)` → land → `interpolate_sparse_series(…,'constant')` | shift by 1 for backtest-safe (TOS uses the forming HTF bar) |
| `Double.NaN` / `IsNaN` | `null` / `v === null` | JS `null + 1 === 1` — never do math on unguarded nulls |
| `BarNumber()`, `GetSymbol()`, `GetAggregationPeriod()` | loop index, `current.ticker`, `current.resolution` | |
| `SecondsFromTime(930)` | `time_of(time[i]).hours*60+minutes` | exchange TZ |
| `fold` | JS loop / `sliding_window_function` | |

## Complete port: TTM Squeeze Pro (BB 2σ vs KC 2.0/1.5/1.0 × avg TR; momentum = LSMA(price − avg(Donchian mid, EMA20)))
```js
describe_indicator('TTM Squeeze Pro (port)', 'lower', { shortName: 'SqzPro', decimals: 3 });

const length = input.number('Length', 20, { min: 2 });
const bbMult = input.number('BB StDev Mult', 2.0, { min: 0.1 });
const kcLow  = input.number('KC Mult low compression', 2.0, { min: 0.1 });
const kcMid  = input.number('KC Mult mid compression', 1.5, { min: 0.1 });
const kcHigh = input.number('KC Mult high compression', 1.0, { min: 0.1 });
const price  = market[input('Price', 'close', constants.price_source_options)];

// thinkscript: Average(TrueRange(high, close, low), length)  (SMA of TR, not Wilder)
const trueRange = series_of(null);
trueRange[0] = high[0] - low[0];
for (let i = 1; i < close.length; i += 1) {
  trueRange[i] = Math.max(high[i] - low[i], Math.abs(high[i] - close[i - 1]), Math.abs(low[i] - close[i - 1]));
}
const kcUnit = sma(trueRange, length);                  // swap to wildma(trueRange, length) for Wilder ATR
const bbHalf = mult(stdev(price, length), bbMult);      // thinkscript compares half-widths, not band prices

// 3 = high compression, 2 = mid, 1 = low, 0 = no squeeze / fired
const sqzState = for_every(bbHalf, kcUnit, (bb, tr) => {
  if (bb === null || tr === null) return null;
  if (bb < tr * kcHigh) return 3;
  if (bb < tr * kcMid)  return 2;
  if (bb < tr * kcLow)  return 1;
  return 0;
});

// thinkscript Inertia() = least-squares regression value at the last bar of the window (exact re-implementation)
function lsma(series, n) {
  const sumX = n * (n - 1) / 2, sumXX = (n - 1) * n * (2 * n - 1) / 6;
  return sliding_window_function(series, n, values => {
    if (values.length < n || values.some(v => v === null || v === undefined || Number.isNaN(v))) return null;
    let sumY = 0, sumXY = 0;
    for (let x = 0; x < n; x += 1) { sumY += values[x]; sumXY += x * values[x]; }
    const slope = (n * sumXY - sumX * sumY) / (n * sumXX - sumX * sumX);
    return (sumY - slope * sumX) / n + slope * (n - 1);
  });
}
const donchianMid = div(add(highest(high, length), lowest(low, length)), 2);
const basis = div(add(donchianMid, ema(close, length)), 2);
const momentum = lsma(sub(price, basis), length);       // or linreg(sub(price, basis), length) [UNVERIFIED equal]

const momColor = for_every(momentum, shift(momentum, 1), (m, p) => {
  if (m === null || p === null) return null;
  if (m >= 0) return m > p ? '#00e5ff' : '#1e40ff';     // cyan rising / blue falling
  return m < p ? '#ff1744' : '#ffd600';                 // red falling / yellow rising
});
paint(momentum, { name: 'Momentum', style: 'histogram', color: momColor });

const DOT = { 3: '#ff9100', 2: '#ff1744', 1: '#000000', 0: '#00c853' };
paint(sqzState.map(s => (s === null ? null : 0)),
      { name: 'Squeeze', style: 'dotted', thickness: 3, color: sqzState.map(s => (s === null ? null : DOT[s])) });
paint(horizontal_line(0), { name: 'Zero', color: 'gray', thickness: 1, hideInLegend: true });

const inSqueeze = sqzState.map(s => s !== null && s > 0);
const fired = for_every(sqzState, shift(sqzState, 1), (s, p) => s === 0 && p !== null && p > 0);
register_signal(inSqueeze, 'In Squeeze');
register_signal(sqzState.map(s => s === 3), 'High Compression');
register_signal(sqzState.map(s => s === 2), 'Mid Compression');
register_signal(fired, 'Squeeze Fired');
register_signal(for_every(fired, momentum, (f, m) => f && m > 0), 'Fired Long');
register_signal(for_every(fired, momentum, (f, m) => f && m < 0), 'Fired Short');
```
Validation: overlay TrendSpider's built-in "BB/KC Squeeze" (their TTM name; scanner exposes
"BB/KC Squeeze, Squeeze" and "…, Signal" — https://trendspider.com/blog/how-to-trade-ttm-squeeze-indicator/)
and compare dot timing; then compare momentum sign/turns against the TOS chart for a few dates before trusting
the port. The user's saved indicators already include ST_ ports and "Simpler Trading Squeeze Pro" shows
"Indicator not supported" on a PLTR 5-min chart `[observed 2026-08-25]` — the own port avoids that entitlement.

Porting workflow: paste the thinkscript into the editor's free AI assistant (Ctrl+K, "translate this
thinkscript into a TrendSpider custom indicator" — https://help.trendspider.com/kb/indicators/custom-indicators-js-scripting),
then audit the output against the mapping table (the assistant does not know TOS `Inertia`/`StDev`/aggregation
lookahead semantics). Debug with `console.log()` in the browser worker; local dev server pulls
`http://localhost:8000/trendspider_indicator.js` (https://charts.trendspider.com/scripting/docs/#/writing_ang_debugging).

## Strategy Tester (details + metric definitions: `references/strategy-tester-and-ml-lab.md`)
Workflow: bottom dock → Strategy Tester → New (or AI-describe) → Settings (timeframe, depth in candles or date range,
chart type, ext hours, direction long **or** short, trade cost %) → Entry (Visual Script or List of Signals) →
Exit (Script / Take Profit / Stop Loss / Trailing Stop / Entry Invalidated / # Candles Passed / List of signals) →
Run → Save → "Launch as Strategy Bot". https://help.trendspider.com/kb/strategy-tester/accessing-and-using-the-strategy-tester
- Conditions checked at candle close, fill at **next candle open** ("Trade By Next", default open); zero
  slippage, perfect liquidity, $0 fees unless Trade Cost set; capital always sufficient; 100% in/out (no
  scaling, no pyramiding, one direction per strategy); indices and options cannot be backtested; Heikin Ashi /
  Raindrop conditions execute on raw OHLC. https://help.trendspider.com/kb/strategy-tester/understanding-strategy-tester-from-trendspider
- TP/SL/Trailing: %, price units, or ATR(7) multiples; "immediately at level" fills at the level (gap-optimistic)
  vs "after candle close" (matches bots). Same source.
- Metrics: Net Perf (compounded equity), Buy&Hold overlay, Win Rate (flagged if below R:R breakeven), Profit
  Factor, Expectancy `(rr*win) − loss`, Max DD, Sharpe/Sortino (90-day trailing; 30 for intraday), Realized Vol,
  Avg Win/Loss, Avg Trade Length (candles), Exposure, Correlation to B&H, Position Contribution + Return Distribution.
  https://help.trendspider.com/kb/strategy-tester/understanding-charts-in-strategy-tester
- Depth by plan 2K/10K/20K/30K candles (Standard/Premium/Enhanced/Advanced; +$39/mo upgrade);
  Group Strategy Tester = independent per-symbol runs ranked in a heat-mapped table, NOT a portfolio sim;
  combos per run 53/150/250/510. https://trendspider.com/blog/group-strategy-tester/ · https://trendspider.com/pricing/
- Repainting inputs (fractals, pivots, zigzag, `interpolate_sparse_series(...,'linear')`, negative `shift`)
  inflate results; offset by their stabilization lag. https://help.trendspider.com/kb/indicators/repainting-indicators-and-offsets
- Coding a strategy in JS: only when Visual Scripts can't express it; emit `Entry`/`Exit` signals and let the
  tester stay position-aware. https://charts.trendspider.com/scripting/docs/#/strategies

## Market Scanner
Universe (index lists / watchlists / sector) → chart type + ext hours → conditions via the same Visual Script
builder (indicators, custom-indicator lines/signals, candle & chart patterns, AI models, fundamentals, news,
earnings/dividends/splits, relative performance) → up to 3 timeframes per scan, per-condition timeframe and
"X candles ago" offsets, "happened within N candles" blocks → Scan → Save → Smart Watchlist / Share / Schedule
(1 scan/day, add-on for more). "Current Candle" checkbox evaluates the forming bar (live use, not backtest-consistent).
Indices and OTC not scannable; min timeframe by plan 2h/5m/1m/1m; results capped by plan.
https://help.trendspider.com/kb/scanner/market-scanner · https://help.trendspider.com/kb/scanner/multiple-timeframes-and-the-current-candle ·
https://help.trendspider.com/kb/scripts/scripts-scripts-everywhere-scan-backtest-create-alerts

## Alerts & Strategy Bots
- Multi-Factor Alert: Alerts&Bots ⋮ → Multi-Factor Alert → chart type → expiry (days / #fires) → conditions
  (Any/All/None groups, "Happened" vs "Happened Within 1–30 candles") → email/SMS/push/webhook; evaluated on
  candle close, min TF 5 min; alert notes in JSON become the webhook body (`%alert_symbol%`, `%last_price%`,
  `%alert_name%`, `%price_action_event%`). https://help.trendspider.com/kb/alerts/create-a-new-multi-factor-alert-from-scratch ·
  https://help.trendspider.com/kb/alerts/webhooks · https://help.trendspider.com/kb/faq/alerts-faq-markdown-html
- Strategy Bot: one strategy × one symbol × one timeframe; checks 40–60 s after candle close; SL/TP/trailing
  fire only at candle close; entry/exit webhooks (`%bot_symbol% %bot_status% %bot_timeframe% %last_price%`),
  0–5 retries; conflicting same-candle entry/exit muted; auto-stops if signals repaint between runs. Paper-trade
  by running with verbose notifications and no broker webhook. Brokers via SignalStack/TradersPost webhooks.
  https://help.trendspider.com/kb/trading-bots/trading-bots

## ML Quant Lab (beta, `/ai_studio`) — workflow + caveats (detail: `references/strategy-tester-and-ml-lab.md`)
1. Dataset: one symbol + timeframe + date range. 2. Target: TP and SL (fixed R:R) hit within HORIZON candles;
   Conservative (TP before ever touching SL) vs Aggressive (SL after TP allowed); yellow candles = positive labels.
3. Model: Random Forest, KNN, Naive Bayes, Logistic Regression. 4. Inputs: indicators, custom-indicator outputs,
   formula language (`O H L C V`, `C[1]`, `ma/max/min/sum/stdev/log/abs/sqrt`, other inputs by ID; functions
   can't take arithmetic expressions). 5. Train. 6. Assess: Confidence-vs-Win% chart (red = below R:R breakeven
   win% `1/(1+RR)`, orange = within 5 pts, green = >5 pts above), two gray lines (first-20% vs last-20% splits —
   far apart = noise), dotted random baseline (dots inside it = market drift, not skill). 7. Crossbreed top 3 per
   type; deploy → Strategy Tester / Scanner / Alerts / Bot.
   https://help.trendspider.com/kb/ai-strategies (sub-articles) · https://blog.traderspost.io/article/ai-strategy-trading-with-trendspider
Rules: confidence ≠ correctness; feature importance ≠ signal quality; unbounded inputs (raw price, volume) →
great in-sample chart, bad OOS — normalize (`(C−C[1])/C[1]`, `C − ma(C,20)`); hold back ~2,000 recent candles
and backtest on data outside train+test; start with 5 KNN + 5 RF; some asset classes blocked for compliance.
The platform's own text: models output win% at confidence thresholds and "you should backtest it" `[observed 2026-08-25]`.

## SpotGamma Levels in TrendSpider
SpotGamma → Market Overview → "Index Levels" (premarket daily) → copy → TrendSpider indicator "SpotGamma Levels"
(Tools Store, https://trendspider.com/trading-tools-store/indicators/spotgamma-levels/) → paste into **Input Data**.
Plots Call Wall, Put Wall, Volatility Trigger, Absolute Gamma Strike, Implied 1-Day Move, Large Gamma Strikes 1–4,
Combo Strikes 1–4 for SPX, SPY, ES1, QQQ, NQ1, IWM, RTY1. Alerts on those lines are valid for that session only.
https://trendspider.com/blog/spotgamma-levels-indicator-added-to-trendspider/ · https://spotgamma.com/trendspider-integration/
Integration exists on the user's account `[observed 2026-08-25]`. Pair with the `spotgamma` skill for level semantics.

## Plans & limits (https://trendspider.com/pricing/, fetched 2026-08-25; verify before quoting)
Standard / Premium / Enhanced / Advanced: workspaces 5/10/15/20 · bots 5/10/50/100 · alerts 10/50/100/400 ·
backtest depth 2K/10K/20K/30K · min TF (scan & backtest) 2h/5m/1m/1m · group-test symbols 50/150/250/510 ·
25 Sidekick messages/mo on all plans (packages 100/300/1,000). Add-ons: futures RT $7.50, OPRA $9.50, pro
equities $29, backtest depth $39. **User's plan allows 6 workspaces and has 7 (over limit)** `[observed]` —
a legacy tier; expect one workspace to be read-only/blocked until trimmed.

## Gotchas (top 12)
1. Paint/signal calls must be unconditional with static names; ≤70 output series; one pane per script.
2. `null` warm-up values: `null + 1 === 1`, `null > 0 === false` — guard explicitly.
3. Timestamps are seconds; `time_of()` uses the exchange timezone.
4. `for_every` `prev` argument is undefined on the first bar; `sliding_window_function` window size on early bars is undocumented — check `values.length`.
5. HTF data lands at the HTF bar's timestamp → the whole HTF bar (incl. its close) is visible from the first intraday bar of that period = lookahead. `shift(htf, 1)` before landing for backtest-safe; use `'constant'` interpolation only.
6. `request.history` for a LOWER timeframe returns only ~300 candles; 16 calls on chart, 6 elsewhere.
7. `color_candles()` disables the indicator on the MTFA secondary timeframe.
8. Chart type changes inputs: on Heikin Ashi/Raindrop, `open/close` are synthetic; tester executes on raw OHLC.
9. Each Apply/Save runs the script (charts+1) times — logs repeat.
10. Bots: no intrabar stops; ext-hours off at creation; repainting strategy → bot auto-stops.
11. Scanner "Current Candle" and `interpolate_sparse_series(...,'linear')` are live-only conveniences, not backtestable.
12. Sidekick agentic builds cost credits; the in-editor assistant is free — use it for translation, Sidekick for multi-step builds. https://trendspider.com/blog/sidekick-agentic-coding/

## References
- `references/scripting-api.md` — full verified function reference with URLs, paint styles, request.* list, constants.
- `references/thinkscript-porting.md` — complete mapping table, semantic pitfalls (repainting, MTF lookahead, series vs scalar, null math), porting checklist, extra ports (EMA 8/13/21 pullback, Ready-Aim-Fire-style signals).
- `references/strategy-tester-and-ml-lab.md` — tester settings/metrics/limits, Group tester, bots, ML Quant Lab step-by-step with formula language and quality-assessment rules.
- `references/squeeze-ultra-port.js` — **Squeeze Ultra** (the operator's ToS indicator, not TTM Squeeze Pro) ported clean-room from `domains/technical-systems/simpler/indicators/squeeze-ultra.md` §3 on 2026-09-06: EMA-basis Bollinger, SMA-basis Keltner with EMA true range, four tiers, LinReg momentum, ideal states, and the fire as tier → 0 after ≥ 3 in-squeeze bars. Used for the S9/S10 chart-conformance gate (MASTERPLAN T14) and the 78m/195m exploration; validate dot colour and fire dates against the ToS chart on ≥ 20 bars across 5 names before trusting it.
