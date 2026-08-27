# TrendSpider Custom Scripting API — verified reference

Verified 2026-08-25 against the official docs (docsify markdown pages) and the TypeScript definitions:
- API reference: https://charts.trendspider.com/scripting/docs/#/api (raw: https://charts.trendspider.com/scripting/docs/api.md)
- Type defs: https://charts.trendspider.com/scripting/docs/files/index.d.ts (canonical list of declared globals)
- Painting: https://charts.trendspider.com/scripting/docs/#/painting
- Signals: https://charts.trendspider.com/scripting/docs/#/signals
- Strategies in JS: https://charts.trendspider.com/scripting/docs/#/strategies
- Fetching TrendSpider data (MTF, alt data): https://charts.trendspider.com/scripting/docs/#/additional_series
- Fetching external data: https://charts.trendspider.com/scripting/docs/#/fetching_data_from_apis
- Chart overlays: https://charts.trendspider.com/scripting/docs/#/chart_overlays
- Common mistakes: https://charts.trendspider.com/scripting/docs/#/common_mistakes
- Limitations: https://charts.trendspider.com/scripting/docs/#/limitations
- Writing & debugging: https://charts.trendspider.com/scripting/docs/#/writing_ang_debugging
- Help-center entry page: https://help.trendspider.com/kb/indicators/custom-indicators-js-scripting

Contents: 1 Runtime · 2 Data variables · 3 Inputs · 4 Indicator functions · 5 Series helpers ·
6 Painting · 7 Signals · 8 Multi-timeframe & alt data · 9 Context/constants · 10 Libraries · 11 Limits ·
12 Legacy aliases & unverified names · 13 Real-world community code

## 1. Runtime model
- ES6 JavaScript in strict mode; on charts it runs in a browser Web Worker, elsewhere (scanner, backtester,
  alerts, bots) in a serverless backend. `console.log()` works; `debugger` needs
  `localStorage.forceNoCustomScriptingWorkerTimeout = 1`. (scripting_language.md, writing_ang_debugging.md)
- The script executes ONCE for the entire candle set and must return series (arrays) as outputs; no state
  survives between executions; every real-time tick recomputes everything.
- Series = plain JS arrays, index 0 = oldest candle, last index = most recent. Warm-up values are `null`
  (community code checks `=== null`; api.md calls sparse series "a mix of null and numbers").
- Timestamps are Unix **seconds** (`time` series), not JS milliseconds.
- `await` is allowed at top level (all `request.*` calls return promises).
- Local dev loop: serve `http://localhost:8000/trendspider_indicator.js` with CORS and click "Connect to local
  dev server" in the editor; the app polls and auto-Applies. (writing_ang_debugging.md)

## 2. Data variables (globals)
`time open high low close volume hl2 oc2 hlc3 ohlc4 wclose body_top body_bottom` — all series.
`market` namespace mirrors them (`market.close` ≡ `close`) so a price source can be chosen dynamically:
`market[input('Price', 'close', constants.price_source_options)]`. (api.md#market)
Values depend on chart type: on Heikin Ashi / Raindrop charts `open/close` are the synthetic values
(`current.chart_type` tells you which). (api.md#currentchart_type; strategy-tester KB)

## 3. Inputs (api.md#input*)
| Function | Returns | Notes |
|---|---|---|
| `input(title, default, optionsOrArray)` | number or string | array → dropdown; `{min,max}` → numeric bounds |
| `input.number(title, default=0, {min,max,hide_in_legend})` | number | |
| `input.text(title, default='', {hide_in_legend})` | string | |
| `input.select(title, default, [options])` | number or string | |
| `input.boolean(title, default=true, {hide_in_legend})` | boolean | |
| `input.color(title, default='black')` | CSS color string | only needed for dynamic coloring — painted lines get color pickers automatically |
| `input.symbol(title, default='SPY')` | ticker string | symbol search box in UI |
| `input.anchor(defaultType='highest high', windowSize=20)` | `{candleIndex, fromCandleIndex, toCandleIndex}` or null | types: `date`, `highest vol.`, `highest high`, `lowest low`, `day/week/month/qtr/year to date`, `visible range` |
Reserved input names: `offset` (shifts all lines forward N candles at engine level) and `{linename}__offset`
for per-line offsets. (painting.md "Shifting lines")

## 4. Indicator functions (all return series unless noted; api.md + index.d.ts)
Moving averages: `sma(s,len)` (len may be a series), `ema(s,len)`, `wma(s,len)`, `wildma(s,len)` (Wilder/RMA/SMMA),
`hullma(s,len)`, `vwma(s,len)`, `alma(s,window,sigma,smooth)`, `kama(s,erLen,fast,slow)`, `custwma(s,[weights])`,
`indicators.tema(s,len)`, `linreg(s,len)` ("linear regression line" — whether it is the LSMA endpoint or something
else is not stated `[UNVERIFIED]`). Dynamic: `indicators[name](s,len)` for any `name` in `constants.ma_types`;
`indicators` also exposes avg, highest, lowest, sum, momentum, stdev, fractal_high/low, vwap, atr, stochastic, psar,
vortex, rsi, seqcount, cmo, linreg, bop, absdev, cci, mfi, roc, custwma, tsi, variance, stochastic_rsi, tema, adx.

Statistics/range: `stdev(s,len)`, `variance(s,len)`, `absdev(s,len)`, `highest(s,len)`, `lowest(s,len)`, `sum(s,len)`,
`momentum(s,len)` (`momentum(close,2)` ≡ Pine `ta.change`), `roc(s,len)` (% change), `correlation(s1,s2,len)`,
`atr(len)` or `atr(high,low,close,len)` (smoothing method not documented `[UNVERIFIED]`),
`compute_band(line, 'St.Dev.'|'Constant'|'ATR'|'Percentage', mult=1, len=2, {percentageBasis})` → `{upper, lower}`.

Oscillators/others: `rsi(s,len)`, `stochastic(close,high,low,len)`, `stochastic_rsi(s,len,smooth)`, `cci(s,len)`,
`mfi(price,volume,len)`, `cmo(s,len)`, `tsi(s,long,short)`, `will_r(len)` / `will_r(h,l,c,len)`, `bop(len)` /
`bop(o,h,l,c,len)`, `psar(max,accel,start)`, `supertrend(len=14,mult=3,useWicks=true)`, `vortex(len)` →
`{positive,negative}`, `indicators.adx(period,maType)` → object, `vwap(fromIdx,toIdx)` or `vwap(priceS, volS, fromIdx)`,
`twap(price,timeSeries,session)`, `seqcount()` → `{buySetup,sellSetup,countdownBuy,countdownSell}`.

Pivots/patterns (sparse outputs, REPAINT): `fractal_high(s,len,peakIndex)`, `fractal_low`, `pivot_high(s,left,right)`,
`pivot_low`, `zigzag_points(depth,deviation,backstep)`, `find_trends(...)`, `find_channel`, `find_triangle`, `find_wedge`,
`find_broadening`, `find_head_and_shoulders`, `find_double_peak_formation`, `find_cup_and_handle`.

Options math: `options.compute_greeks(optPrice, underlying, strike, dte, type, rf)`,
`options.compute_option_price(underlying, strike, dte, vol, type, rf, divYield)`.

## 5. Series helpers (api.md)
- Arithmetic: `add(s, ...s|n)`, `sub`, `mult`, `div`, `max_of`, `min_of` — variadic, numbers allowed.
- Construction: `series_of(value)` (full-length constant, use `series_of(null)` to allocate), `horizontal_line(v, fromIdx, toIdx)`,
  `line(i1,p1,i2,p2,extendRight=true)`, `cut_series(s, from, to)` (nulls a slice; negative = from end).
- Shifting: `shift(s, n)` — positive n moves values to the RIGHT (later), i.e. `shift(s,1)[i] === s[i-1]` = "previous bar";
  negative n pulls future values (repaints).
- Iteration: `for_every(s1, s2, ..., (v1, v2, ..., prevResult, index) => value)`; `sliding_window_function(s, n, values => value)`;
  or plain `for` loops writing into `series_of(null)`. `Array.map` is fine.
- Sparse series: `indexed_points_of(s)` → `[{value, candleIndex}]`, `interpolate_sparse_series(s, 'constant'|'linear')`
  (`linear` is forward-looking — docs say "no go for backtesting"), `land_points_onto_series(srcTime, srcValues, targetTime, 'eq'|'gt'|'ge'|'lt'|'le', merge)`.
- Time: `time_of(ts)` → `{minutes,hours,dayOfWeek(ISO 1=Mon),dayOfMonth,dayOfYear,weekOfYear,quarter,month(0-11),year}`,
  `time_difference(t1,t2)` → `{seconds,minutes,hours,days,weeks,months,years}`, `bar_at(ts, resolution='D', sessionDef, format)` → `{session, sessionStartsAt}`.
- `assert(cond, message)` throws; `throw Error('msg')` shows in the Chart Key.

## 6. Painting (painting.md, api.md#paint)
`paint(series, { name, color, style, thickness, hidden, ignoreWhenScaling, editorHidden, hideInLegend, hideInScriptEditor,
lastValueLineEnabled, lastValueLabelEnabled, invisibleByDefault, fontSize, backgroundColor, backgroundOpacity,
backgroundBorderRadius, verticalOffset })` → `line_ref`. Positional form `paint(series, name, color, thickness|style)` also works.
- `style` values (api.md): `line column stacked_column dotted ladder labels_above labels_below area arearange columnrange candles boxplot bubble`.
  painting.md examples also use `'histogram'` and `'stacked_histogram'` (accepted aliases in practice).
- Object-point styles: `arearange`/`columnrange` need `{high, low}`; `boxplot` needs `{high, low, q1, q3, median}`; `bubble` needs `{y, z}` (+ `min_radius`, `max_radius`, `labels`).
- `dotted` extras: `marker: 'circle'|'square'|'diamond'|'triangle'|'triangle-down'`.
- `stacked_histogram` extras: `stacking: 'normal'|'percent'`, `padding: 0..0.5`.
- Labels: pass a sparse series of strings/numbers with `labels_above`/`labels_below`; `fontSize` 10–25.
- `color` can be one CSS color or a per-bar series of CSS colors (any CSS notation, alpha OK on most styles).
- `color_cloud(s1, s2, colorWhen1Above, colorWhen2Above, name1, name2, opacity=0.33)` — takes raw series.
- `fill(lineRef1, lineRef2, color='red', opacity=0.33, title)` — takes `paint()` refs; use `{hidden:true}` to hide the border lines.
- `color_candles(colorSeries)` — nulls keep default color; not for line charts; disables MTFA secondary-TF use.
- `paint_label_at_line(lineRef, index, text, {color, border_radius, border_width, border_color, background_color, halo, vertical_align})`.
- `paint_projection(lineRef, values)` or `paint_projection(values, params)` — up to 100 future points.
- `paint_overlay(name, {position: 'top_left'|'center_left'|'bottom_left'|'top_right'|'center_right'|'bottom_right', parent, order, offset_x, offset_y}, {rows:[{cells:[{text, colspan, rowspan, ...css}]}]})` — declarative table; cells may hold `chart` (Chart.js) or nested `table`; CSS vars `--text-color`, `--background-color`, `--border-color` for theme safety.
- Rules: every `paint()` (and `fill`, `paint_overlay`, `register_signal`) must run on every execution with a static
  name; never paint inside loops unless the trip count is a hard constant; ≤70 output series; a script paints
  EITHER the price pane OR a lower pane; a lower indicator with only clouds and nothing else will not render.

## 7. Signals (signals.md, api.md#register_signal)
`register_signal(truthySeries, 'Name')` creates an invisible output usable in Visual Scripts with operators
`Signal emerged` (false→true), `Signal active`, `Signal disappeared`, `Signal not active`. Falsy = `0,false,null`.
Register unconditionally with static names. A script can consist of signals only (nothing painted).
Strategy pattern (strategies.md): compute indicators → loop candles maintaining `currentPosition` → write
`entrySignals[i]=true` / `exitSignals[i]=true` → `register_signal(entrySignals,'Entry')`, `register_signal(exitSignals,'Exit')`
→ in Strategy Tester choose those signals as Entry/Exit conditions. The tester is position-aware and ignores
conflicting duplicates.

## 8. Multi-timeframe & alternative data (additional_series.md, api.md#request*)
- `await request.history(ticker, resolution, { chart_type: 'candles'|'heikinashi'|'rainfall', ext_session: bool, land_onto_current_candles: bool })`
  → `{time, open, high, low, close, volume}`. Resolution strings: minutes as numbers/strings (`30`, `'60'`), `'D'`, `'W'`
  (`constants.time_frames` lists them). If requested TF ≥ current TF it covers the whole current history; if lower, ≈300 candles only.
- Landing: compute the HTF indicator on HTF arrays, then `interpolate_sparse_series(land_points_onto_series(htf.time, values, time, 'eq'), 'constant')`.
  The docs' example lands the HTF value at the HTF bar's own timestamp, i.e., at the FIRST lower-TF candle of that
  period — the completed HTF close is therefore visible before it happened. For backtest-safe HTF series `shift(values, 1)`
  on the HTF array before landing (see thinkscript-porting.md §Lookahead).
- Parallelize: `const [a, b] = await Promise.all([request.history(...), request.history(...)])`.
- Alt data (all promise → array of records, filterable with `{ filters: [{field, filter, value}] }`): `request.news`,
  `analyst_ratings`, `splits`, `dividends`, `earnings` (`timestamp, eps, eps_est, change, eps_surprise_percent, revenue...`; future
  events trimmed to +3 days unless a timestamp filter is set), `insider_trading`, `short_volume`, `unusual_options`
  (`timestamp, expDate, daysToExp, strike, costBasis, oi, type, tags, size`), `wallstreetbets`, `market_breadth(ticker, data_type, list_id)`,
  `retail_trading`, `fred_series(id)`, `crypto_fear`, `dark_pool`, `seasonality(ticker, granularity, dataPoint)`,
  `congress_trading`, `relative_performance(ticker, type, universe)`, `fundamental(ticker, [metrics], quarters)` →
  `{metric: [{reportdate, value}]}`, `options_schedule(ticker)`, `options_data_for_expiration(ticker, expiration, metrics)`,
  `options_data_for_all_expirations(ticker, strikes, metrics, optionTypes)`.
- External: `request.http(url, cacheTTLSeconds, headers)` — GET only, max 6 per script; custom time series can be
  uploaded as a custom symbol and read via `request.history` (https://help.trendspider.com/kb/data-feeds/uploading-custom-data-to-trendspider).
- Filter operators: `equals not_equals greater greater_equal less less_equal is_empty is_not_empty contains starts_with ends_with all_of any_of`.

## 9. Context & constants (api.md#current*, #constants*)
`current.ticker` (alias `current.symbol`), `current.resolution` (`'15'`, `'60'`, `'D'`), `current.chart_type`
(`line bars candles hollowcandles rainfall heikinashi`), `current.decimals`, `current.now` (server time), `current.session`
`{timezone,start:{hours,minutes},end:{...},lengthMinutes,marketDays}`, `current.ext_session`, `current.ext_session_premarket`,
`current.ext_session_postmarket`, `current.industry`, `current.sector`, `current.assetType`
(`custom composite fx futures index stock crypto crypto_futures etf stock_otc`), `current.volumeDataAvailable`,
`current.contractSize`, `current.root`/`futuresRoot`, `current.expiration`, `current.strike`, `current.option_type`,
`current.is_ext_hours`, `current.assets_involved`.
`constants.empty_series`, `constants.price_source_options`, `constants.time_frames`, `constants.ma_types`,
`constants.band_types`, `constants.icons` (`arrow_up arrow_up_diagonal arrow_down arrow_down_diagonal triangle_up triangle_down diamond circle square star sun flag`).

## 10. Libraries (api.md#library)
`library(name)` whitelist only: `jstat`, `fft-js`, `tinycolor2`, `binary-search-bounds`, `moment-timezone`, `lodash`,
`papaparse` (`parse` only), `fast-xml-parser` (`parse` only). E.g. `tinycolor(c).setAlpha(0.2).toRgbString()`,
`jstat.percentile(arr, 0.75)`.

## 11. Limits (limitations.md)
- One pane per indicator (price OR lower). ≤70 output series.
- `request.history`: 16 calls on-chart, 6 in scanner/backtester/alerts/bots. `request.http`: 6. Other `request.*`: 6 (12 total "other data").
- Each Apply runs the script (NUMBER_OF_CHARTS + 1) times; Save runs more.
- Lower indicators consisting only of color clouds do not paint.
- NPM whitelist only.
- `paint_projection` max 100 points.

## 12. Legacy aliases and unverified names
Seen in official examples or community code but NOT declared in index.d.ts — prefer the canonical form:
| Seen | Canonical | Where seen |
|---|---|---|
| `prices[source]` | `market[source]` | examples.md, Trendoscope iRsi.js |
| `constants.ticker`, `constants.resolution`, `constants.ext_session_premarket` | `current.ticker`, `current.resolution`, `current.ext_session_premarket` | examples.md, best_practices.md |
| `session_of(ts, resolution, sessionDef)` | `bar_at(ts, resolution, sessionDef)` | examples.md pre-market range |
| `input.string()` | `input.text()` | additional_series.md |
| `style: 'histogram'` / `'stacked_histogram'` | `'column'` / `'stacked_column'` per api.md | painting.md (both forms appear to work) |
Not documented anywhere (do not assume they exist): a vertical-line primitive, `plot`-style dashed line styles,
`alert()`/`alertcondition()` (use `register_signal`), per-bar `AddLabel`, `barssince`/`valuewhen`/`crossover`
(the docs give JS implementations in migrating_from_other_platforms.md — copy those).

## 13. Real-world community code (syntax confirmation)
- https://github.com/bondjames12/trend-spider-indicators — `SMA RSI.js` (5 lines: `describe_indicator`, `input.number`, `sma(rsi(...))`, `paint`),
  `Market Bias.js` (ported from TradingView: `library('tinycolor2')`, `input.color`, `input.boolean`, `ema`, manual Heikin-Ashi loop,
  `shift(o2,-1)` (forward-looking — the author's weekly variants are labelled "DO NOT USE FOR BACKTESTING"),
  `for_every(a, b, (a, b, prevValue, index) => ...)` mutating `series_of(null)` arrays by index).
- https://github.com/trendoscope-algorithms/trendspider — `iSupertrend.js` (`describe_indicator(name,'price',{shortName})`,
  `input(..., [...constants.ma_types, 'highest'])`, `mult(atr(length), multiplier)`, manual TR loop, `indicators[type](series, len)`),
  `iRsi.js` (`rsi(prices[source], length)`, `highest/lowest`, positional `paint(series, 'Name', 'color')`).
- Official examples: https://trendspider.com/developers/examples/ and the Store's open-source community indicators
  (https://trendspider.com/trading-tools-store/indicators/) — many built-ins are written in JS with readable source.
