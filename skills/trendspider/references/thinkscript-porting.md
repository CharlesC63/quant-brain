# Porting thinkscript (thinkorswim) to TrendSpider JavaScript

Sources: official comparison page https://charts.trendspider.com/scripting/docs/#/migrating_from_other_platforms
(Pine-focused; the thinkscript column below is derived from it plus the API reference
https://charts.trendspider.com/scripting/docs/#/api), repainting KB
https://help.trendspider.com/kb/indicators/repainting-indicators-and-offsets, common mistakes
https://charts.trendspider.com/scripting/docs/#/common_mistakes. TrendSpider publishes no official thinkscript
migration guide (https://trendspider.com/developers/code-conversion/ only points to Sidekick/AI assistant). Marked
`[UNVERIFIED]` = TrendSpider does not document the numeric semantics; validate on a chart against TOS.

Contents: 1 Paradigm shift · 2 Full mapping table · 3 Semantic pitfalls · 4 Helper snippets · 5 Porting
checklist · 6 Extra ports (EMA 8/13/21 pullback, Ready-Aim-Fire-style momentum signals)

## 1. Paradigm shift
thinkscript runs your study once per bar with implicit history (`x[1]`), implicit recursion (`rec`, `CompoundValue`),
and implicit "current value" semantics. TrendSpider runs the script once for all bars: every price variable is a
full array, "current bar" is just an index, and history is `array[i-1]`. Anything thinkscript does implicitly you do
explicitly with a loop, `for_every`, `shift`, or `sliding_window_function`. There is no `plot`-time evaluation; you
build the entire output series then `paint()` it.

## 2. Full mapping table
| thinkscript | TrendSpider JavaScript | Notes / caveats |
|---|---|---|
| `declare lower;` | `describe_indicator('Name', 'lower')` | `'price'` (default) for overlays; cannot mix panes |
| `declare upper;` / none | `describe_indicator('Name')` or `describe_indicator('Name','price',{decimals, shortName, warmup})` | |
| `input length = 20;` | `const length = input.number('Length', 20, {min: 1});` | |
| `input price = close;` | `const price = market[input('Price','close',constants.price_source_options)];` | |
| `input mode = {default "A", "B"};` | `const mode = input.select('Mode','A',['A','B']);` | string compare |
| `input flag = yes;` | `const flag = input.boolean('Flag', true);` | |
| `input color = Color.RED;` / `DefineGlobalColor` | `input.color('Name','red')` | only for dynamic coloring; painted lines get pickers automatically |
| `Average(x, n)` | `sma(x, n)` | |
| `ExpAverage(x, n)` | `ema(x, n)` | seed/warm-up may differ from TOS — small drift on first ~3n bars `[UNVERIFIED]` |
| `WildersAverage(x, n)` | `wildma(x, n)` | |
| `WMA(x, n)` / `HullMovingAvg(x, n)` / `VWMA` | `wma` / `hullma` / `vwma` | |
| `MovingAverage(AverageType.X, x, n)` | `indicators[type](x, n)` with `type` from `constants.ma_types` | |
| `StDev(x, n)` | `stdev(x, n)` | population vs sample unspecified `[UNVERIFIED]`; check vs TOS BollingerBands |
| `TrueRange(high, close, low)` | manual loop: `Math.max(h-l, |h-c1|, |l-c1|)` | see §4 |
| `ATR(length, averageType = WILDERS)` | `atr(n)` — smoothing unspecified `[UNVERIFIED]`; exact: `wildma(tr, n)` / `sma(tr, n)` | |
| `Inertia(x, n)` | `linreg(x, n)` `[UNVERIFIED endpoint]` or explicit `lsma(x, n)` (§4) | TOS Inertia = regression value at current bar |
| `LinearRegressionSlope` / `LinearRegCurve` | manual via `sliding_window_function` | |
| `Highest(x, n)` / `Lowest(x, n)` / `Sum(x, n)` | `highest` / `lowest` / `sum` | trailing windows incl. current bar |
| `x[1]` (previous bar) | `shift(x, 1)` (series) or `x[i-1]` (loop) | |
| `x[-1]` (next bar) | `shift(x, -1)` | repaints — never in scan/backtest logic |
| `rec v = v[1] + a;` / `CompoundValue(1, expr, init)` | loop writing `v[i] = v[i-1] + a[i]` into `series_of(null)`, or `for_every(a, (aV, prev, i) => (prev ?? init) + aV)` | `prev` undefined on bar 0 |
| `if a then b else c` (per bar) | `for_every(a, b, c, (av, bv, cv) => av ? bv : cv)` | |
| `Crosses(a, b, CrossingDirection.ABOVE)` / `a crosses above b` | `crossover(a, b)` helper (§4) | |
| `plot p = expr;` | `paint(expr, {name: 'p', color: 'blue'})` | name is the ID used in scans; keep static |
| `p.SetPaintingStrategy(PaintingStrategy.HISTOGRAM)` | `{style: 'histogram'}` (`'column'` in api.md) | |
| `…POINTS` / `…SQUARES` / `…DASHES` | `{style: 'dotted', marker: 'circle'|'square'}`; dashed line style not documented `[UNVERIFIED]` | |
| `…ARROW_UP` / `…ARROW_DOWN` / `BOOLEAN_ARROW_UP` | `paint(sparse.map(v => v ? '▲' : null), {style: 'labels_below'})` / `'▼'` `labels_above` | or `constants.icons.triangle_up` |
| `…LINE_VS_POINTS`, `…HORIZONTAL` | `line` / `horizontal_line` | |
| `p.SetDefaultColor(Color.CYAN)` | `{color: '#00e5ff'}` | any CSS color |
| `p.AssignValueColor(if c then Color.A else Color.B)` | `{color: for_every(c, v => v ? 'colorA' : 'colorB')}` | |
| `p.SetLineWeight(3)` | `{thickness: 3}` | |
| `p.Hide()` / `p.HideBubble()` / `p.HideTitle()` | `{hidden: true}` or `{invisibleByDefault: true}` / `{hideInLegend: true}` | |
| `p.SetStyle(Curve.SHORT_DASH)` | not documented `[UNVERIFIED]` | |
| `AddCloud(a, b, Color.UP, Color.DOWN)` | `color_cloud(a, b, 'up', 'down')` | or `fill(paint(a), paint(b), color, opacity)` |
| `AssignPriceColor(if c then Color.X else Color.CURRENT)` | `color_candles(for_every(c, v => v ? 'x' : null))` | null = default color; kills MTFA secondary TF |
| `AddLabel(yes, "text", color)` | `paint_overlay('Label', {position: 'top_right'}, {rows: [{cells: [{text: 'text', color: 'red'}]}]})` | shows latest values only; one table per name |
| `AddChartBubble(cond, price, "text", color)` | `paint(for_every(cond, v => v ? 'text' : null), {style: 'labels_above', color})` | |
| `AddVerticalLine(cond, "text")` | not documented — approximate with `color_candles` or a label `[UNVERIFIED]` | |
| `Alert(cond, "text", Alert.BAR, Sound.Ding)` | `register_signal(cond, 'Name')`, then Alerts&Bots → Multi-Factor Alert → "Name Signal emerged" | alerts run in the cloud on candle close |
| `close(period = AggregationPeriod.DAY)` | `const d = await request.history(current.ticker, 'D'); land + interpolate` | see §3 Lookahead |
| `close("SPY")` (other symbol) | `await request.history('SPY', current.resolution)` + land onto `time` | landing mandatory even for same TF |
| `GetAggregationPeriod()` / `AggregationPeriod.FIVE_MIN` | `current.resolution` (`'5'`, `'60'`, `'D'`) | |
| `GetSymbol()` | `current.ticker` | |
| `BarNumber()` / `IsNaN(x)` / `Double.NaN` | loop index / `x === null` / `null` | |
| `GetTime()`, `SecondsFromTime(0930)`, `GetDay()`, `GetDayOfWeek()` | `time_of(time[i])` → `.hours .minutes .dayOfWeek(ISO) .dayOfMonth` | exchange timezone |
| `RegularTradingStart/End` | `current.session.start/end` | |
| `fold i = 0 to n with s do …` | JS loop or `sliding_window_function(series, n, values => …)` | |
| `reference RSI()` / `RSI().RSI` | `rsi(close, 14)` | TOS RSI default Wilders → matches `rsi()` `[UNVERIFIED]` |
| `MACD()` | `sub(ema(close,12), ema(close,26))`, signal `ema(macd, 9)` | |
| `BollingerBands()` | `compute_band(sma(close,20), 'St.Dev.', 2, 20)` → `{upper, lower}` | |
| `KeltnerChannels()` | `compute_band(ema(close,20), 'ATR', 1.5, 20)` (ATR method `[UNVERIFIED]`) or manual | |
| `DonchianChannel` / `Highest(high,n)` | `highest(high,n)` / `lowest(low,n)` | |
| `VWAP` / anchored | `vwap(fromIndex)`; anchor via `input.anchor('date')` | |
| `Script` blocks / user functions | plain JS functions | |
| `def` (non-plotted) | `const` series | |
| `plot.SetHiding(cond)` | `{invisibleByDefault}` / paint `series_of(null)` | must still call paint |

## 3. Semantic pitfalls
**Series vs scalar.** Every `sma/ema/...` returns a full array; comparisons like `sma(close,20) > close` are
array-vs-array in JS (always false or nonsense). Use `for_every` or index into arrays. Inputs are scalars; a
thinkscript `def` that is a constant should be a JS number, not a series (use `series_of(v)` only when a series is needed).

**Null math.** Warm-up bars are `null`. In JS `null + 1 === 1`, `null * 2 === 0`, `null > 0 === false`,
`null < 0 === false`, `Math.max(null, 3) === 3`. Thinkscript propagates NaN; TrendSpider silently coerces. Guard:
`if (a === null || b === null) return null;` inside `for_every`, and check `values.some(v => v === null)` in windows.

**Indexing direction.** TOS `x[1]` is older; TrendSpider `x[i-1]` is older, `shift(x, 1)` produces "older value at
this index". TOS negative offsets (`x[-1]`) are forward-looking; so is `shift(x, -1)`.

**Repainting.** Fractals/pivots/zigzag need future bars: `fractal_high(high, 5)` marks bar i using i+1..i+2. In scans,
alerts, bots and backtests offset the value by its stabilization lag (Williams fractal: 3 candles per KB) — e.g. use
`shift(fractalSeries, 3)` or the Visual Script "X candles ago" offset. `interpolate_sparse_series(..., 'linear')` and
negative `shift` are also forward-looking. Strategy Bots auto-stop when signals move between runs
(https://help.trendspider.com/kb/indicators/repainting-indicators-and-offsets).

**MTF lookahead.** In TOS, `close(period = DAY)` on an intraday chart returns the *current, still-forming* daily bar,
so a backtest sees the day's close from 9:30 — classic lookahead. In TrendSpider the docs' landing recipe
(`land_points_onto_series(daily.time, dailyClose, time)`) places each daily value at the daily bar's timestamp, i.e.
on the first intraday candle of that day, then `'constant'` interpolation carries it forward — the same lookahead.
Backtest-safe pattern:
```js
const daily = await request.history(current.ticker, 'D');
const dailySma = sma(daily.close, 20);
const prevCompleted = shift(dailySma, 1);                      // value known at the START of each day
const landed = land_points_onto_series(daily.time, prevCompleted, time, 'ge');
paint(interpolate_sparse_series(landed, 'constant'), { name: 'Daily SMA20 (prior day)', style: 'ladder' });
```
Use the un-shifted version only for live/visual context. Lower-than-chart TF requests return only ~300 candles.

**Chart-type dependence.** `open/high/low/close` follow the chart type (Heikin Ashi, Raindrop). TOS ports assume raw
OHLC; if the user runs Heikin Ashi charts, either `assert(current.chart_type === 'candles', ...)` or request raw candles
via `request.history(current.ticker, current.resolution, {chart_type: 'candles'})` and land them.

**Save-time metadata.** Line names and signal names are frozen at Save. Dynamic names (`` `SMA(${len})` ``),
conditional `paint()`s, or paints in variable-length loops break silently. Use `series_of(null)` placeholders.

**Timestamps.** `time[i]` is seconds. `Date.parse(...)/1e3` when hard-coding dates. `time_of()` is exchange-TZ.

**Warm-up length.** Default `describe_indicator` auto-detects warm-up; for scanner/backtest correctness on
deep-lookback studies set `{ warmup: N }` explicitly.

**One pane.** A TOS study that plots on price AND in a lower pane must become two TrendSpider scripts.

**Extended hours.** Session-based logic (`SecondsFromTime`) must consider `current.is_ext_hours`; scanner/backtester
have their own ext-hours toggles.

## 4. Helper snippets (copy into scripts)
```js
// True Range series (thinkscript TrueRange(high, close, low))
function trueRange() {
  const tr = series_of(null);
  tr[0] = high[0] - low[0];
  for (let i = 1; i < close.length; i += 1) {
    tr[i] = Math.max(high[i] - low[i], Math.abs(high[i] - close[i - 1]), Math.abs(low[i] - close[i - 1]));
  }
  return tr;
}

// Inertia(x, n): least-squares regression value at the last bar of each n-bar window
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

// crosses above / below (from the official migration page)
const crossover  = (a, b) => for_every(a, b, shift(a, 1), shift(b, 1), (a0, b0, a1, b1) => a1 !== null && b1 !== null && a1 <= b1 && a0 > b0);
const crossunder = (a, b) => for_every(a, b, shift(a, 1), shift(b, 1), (a0, b0, a1, b1) => a1 !== null && b1 !== null && a1 >= b1 && a0 < b0);

// barssince / valuewhen (official migration page, corrected typo)
const barssince = cond => { let k = null; return cond.map(c => (c ? (k = 0) : (k === null ? null : ++k))); };
function valuewhen(cond, src, occurrence = 0) {
  const out = series_of(null), seen = [];
  for (let i = 0; i < cond.length; i += 1) {
    if (cond[i]) seen.push(src[i]);
    out[i] = seen.length > occurrence ? seen[seen.length - 1 - occurrence] : null;
  }
  return out;
}

// recursive def:  rec v = if cond then a else v[1];
const held = for_every(cond, a, (c, av, prev) => (c ? av : (prev ?? null)));
```

## 5. Porting checklist
1. Split the study by pane (price vs lower) and by output count (≤70 series).
2. Translate inputs first; keep TOS defaults; give every paint a fixed `name` equal to the TOS plot name so
   scan conditions read naturally ("SqzPro Momentum crossed up 0").
3. Replace each TOS built-in via §2; write manual TR/LSMA when exactness matters.
4. Replace `[k]` offsets with `shift`/index; hunt for negative offsets and `AggregationPeriod` references (lookahead).
5. Convert `rec`/`CompoundValue` into a loop; initialize explicitly.
6. Add null guards in every `for_every`.
7. Add `register_signal()` for every condition the trader alerts on in TOS (`Alert`, arrows, bubbles).
8. Paste into the editor, Apply, compare the last 50 bars with TOS values (Chart Key shows numbers); check first-bar
   warm-up drift on EMA-heavy studies.
9. Save, then create a Visual Script using the indicator in Scanner → verify a known symbol/date triggers.
10. Backtest: use "X candles ago" offsets for anything repainting; prefer "after candle close" exits for bot parity.

## 6. Extra ports
### EMA 8/13/21 pullback (Simpler-style "buy the 21 in an uptrend")
```js
describe_indicator('EMA 8/13/21 Pullback');
const e8 = ema(close, 8), e13 = ema(close, 13), e21 = ema(close, 21);
paint(e8, { name: 'EMA 8', color: '#00c853' });
paint(e13, { name: 'EMA 13', color: '#ffab00' });
paint(e21, { name: 'EMA 21', color: '#d50000' });
const bullStack = for_every(e8, e13, e21, (a, b, c) => a !== null && c !== null && a > b && b > c);
const touched21 = for_every(low, close, e21, (l, c, m) => m !== null && l <= m && c > m);   // wick into 21, close above
const pullback = for_every(bullStack, touched21, (s, t) => s && t);
paint(pullback.map(v => (v ? '▲' : null)), { name: 'Pullback Marker', style: 'labels_below', color: '#00c853' }); // keep line and signal names distinct
register_signal(bullStack, 'Bull Stack');
register_signal(pullback, 'Pullback Buy');
register_signal(crossover(e8, e21), '8 over 21');   // crossover helper from §4
```
### Momentum-continuation / reversal style signals (generic reconstruction — not Simpler's proprietary code)
```js
describe_indicator('Momentum Continuation', 'lower');
const len = input.number('Length', 20, { min: 2 });
const basis = div(add(div(add(highest(high, len), lowest(low, len)), 2), ema(close, len)), 2);
const mom = lsma(sub(close, basis), len);                  // lsma from §4
const rising = for_every(mom, shift(mom, 1), (m, p) => m !== null && p !== null && m > p);
paint(mom, { name: 'Momentum', style: 'histogram',
  color: for_every(mom, rising, (m, r) => (m === null ? null : m >= 0 ? (r ? '#00e5ff' : '#1e40ff') : (r ? '#ffd600' : '#ff1744'))) });
register_signal(for_every(mom, rising, (m, r) => m > 0 && r), 'Bull Continuation');
register_signal(for_every(mom, rising, shift(rising, 1), (m, r, pr) => m < 0 && r && !pr), 'Bull Reversal');
register_signal(for_every(mom, rising, (m, r) => m < 0 && !r), 'Bear Continuation');
register_signal(for_every(mom, rising, shift(rising, 1), (m, r, pr) => m > 0 && !r && pr), 'Bear Reversal');
```
