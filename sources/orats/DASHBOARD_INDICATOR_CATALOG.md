# ORATS Dashboard — indicator catalog, Optimizer presets, scan templates (observed 2026-08-25)

Captured from the logged-in dashboard. Full list: `stock-scanner-indicator-catalog.tsv` (752 rows, name + ORATS description).

## 1. Stock Scanner "Add Custom Indicator" — 752 fields
Preset tabs: Fundamentals · Price · Volume · Implied Volatility · Historical Volatility · Ratios · Earnings · Dividends · Forecasts · Skew. Custom mode: `Single` or `ratio to <field>` with an `is <condition>` (Any / ranges). Symbol universe: All symbols or a component list (`SPY_C`, `XLK_C` …) or pasted list.

Composition of the 752:
| Family | Count | Examples |
|---|---|---|
| `X_ratioTo{3,5,10,20,50}dAvg` — a field divided by its own trailing N-day average (ORATS's "momentum of a vol field") | 370 | `exErnIv30d_ratioTo20dAvg`, `slope_ratioTo5dAvg`, `borrow30_ratioTo3dAvg`, `contango_ratioTo50dAvg` |
| Earnings | 104 | `ernMv1..12`, `ernStraPct1..12`, `ernEffct1..12`, `impliedEarningsMove`, `impErnMv`, `impMth2ErnMv`, `fcstErnEffct`, `impliedIee`, `impliedEe`, `absAvgErnMv`, `ernMvStdv`, `lastErnTod`, `fairVol90d`, `impErnMv90d` |
| Historical vols | 40 | `orHv{5,10,20,60,90,120,252,500,1000}d`, `clsHv…`, `…Xern…` |
| Forward vols | 30 | `fwd30_20 … fwd180_90`, `fexErn…`, `ffwd…`, `ffexErn…`, `fbfwd…`, `fbfexErn…` |
| Delta-wing IVs | 28 | `dlt{5,25,75,95}Iv{10d…1y}`, `exErnDlt…` |
| Skew / slope / deriv | 24 | `slope`, `slopeInf`, `slopeFcst`, `deriv`, `derivFcst`, `rSlp30`, `rDrv2y`, `slopepctile`, `etfSlopeRatio…`, `skewing` |
| ATM / term IVs | 23 | `iv10d…iv1y`, `exErnIv…`, `atmIvM1..4`, `atmFitIvM1..4`, `atmFcstIvM1..4`, `rVol30`, `rVol2y` |
| Fundamentals (Capitalized) | 21 | `PEratio`, `ForwardPEratio`, `AnalystRating`, `PriceToBook`, `SharesShort`, `PercentInstitutions`, `Sector`, `PriceTo52WeekHigh/Low` |
| Other | 112 | price/volume (`stockPrice`, `pxCls`, `stkVolu`, `avgOptVolu20d`, `oi`, `clsPx1w/1m/6m/1y`, `stkPxChng…`), borrow (`borrow30`, `borrow2yr`), dividends, correlations/betas (`correlSpy1m/1y`, `correlEtf1m/1y`, `beta1m/1y`), IV stats (`ivRank1m/1y`, `ivPct1m/1y`, `ivStdvMean`, `ivSpyRatio…`, `ivHvXernRatio…`, `etfIvHvXernRatio…`), straddles (`straPxM1/2`, `smoothStraPxM1`, `fcstStraPxM1`, `lo/hiStrikeM1/2`), `px1kGam`, `confidence`, `mwAdj30/2y`, `contango`, `tkOver` |

**Not present:** any Bollinger, Keltner, ATR, EMA/SMA-of-price, RSI, MACD, channel, or breakout field. The only price-based fields are levels and %-changes over 1w/1m/6m/1y and `PriceTo52WeekHigh/Low`. → The TTM Squeeze cannot be expressed in the Stock Scanner; realized-vol compression can (`orHv5d / orHv90d`, `clsHvXern20d_ratioTo50dAvg`, etc.).

## 2. Optimizer ("Improve backtest stats")
- Data sets: **83 base indicators** (Single) or **any/any Ratio** of them (the origin of the "700+" figure). Each row shows Best Technical (SMA short/medium/long), P-value, Correlation with the equity curve.
- Technical presets applied to a chosen data set: **Simple Moving Average, Bollinger Bands, RSI, CCI — each with short / medium / long** (12 combinations observed; Otto's "15 presets" not reproduced). Conditions chain with AND/OR. So "Bollinger" here = bands around *any ORATS field's* series (e.g., Bollinger on `exErnIv30d`), not price channels on a chart.
- Top "Popular" data sets shown for SPY IC: `pxAtmIv` (price), `etfIvHvXernRatio_etfIvHvXernRatio1m`, `orIvFcst20d_exErnIv30d`, `orFcst20d_exErnIv30d`, `contango`, `ivEtfRatio`, `fbfexErn60_30`, `exErnIv20d`.
- Caveat (OptionsRR memo): the Optimizer is post-hoc overlay search over a 1.65M-backtest grid with no multiplicity correction — a HARKing channel unless every candidate is charged as a trial and re-derived.

## 3. Stock Scanner templates (18) — exact indicator sets
- **Low IV30d** (sort desc by `orFcst20d / exErnIv30d`): `iv30d / orHv90d`, `iv30d ratio to Best ETF_C`, `orFcst20d / exErnIv30d`, `stockPrice`, `confidence`, `iv30d`, `ivPct1m`, `ivPct1y`, `etfIvHvXernRatio`, `exErnIv30d_ratioTo5dAvg`, `exErnIv30d_ratioTo20dAvg`, `exErnIv30d_ratioTo50dAvg`, `avgOptVolu20d`, `tkOver`. **High IV30d** = same set sorted ascending.
- **Buy cheap calls / Buy cheap puts on these**: `orFcst20d / exErnIv30d`, `orHvXern5d / exErnIv30d`, `stockPrice`, `exErnIv30d`, `etfIvHvXernRatio`, `slopepctile`, `avgOptVolu20d`.
- **Liquid Normal Symbols**: `orFcst20d / exErnIv20d`, `stockPrice`, `iv30d`, `mwAdj30`, `avgOptVolu20d`.
- **ETF IV/HV sell vol**: `stockPrice`, `confidence`, `exErnIv10d`, `ivHvXernRatio`, `assetType`, `avgOptVolu20d`.
- **Calendars – Low Contango Stocks**: `stockPrice`, `exErnIv30d`, `contango` (asc), `wksNextErn`, `assetType`, `mktCap`, `avgOptVolu20d`.
- **Put-Call Skew Rich / Cheap**: `slope`, `slope_ratioTo{5,20,50}dAvg`, `slopepctile`, `slopeFcst_slope` (asc/desc), `slopeFcst`, `iv30d`, `mwAdj30`, `confidence`, `avgOptVolu20d`, `tkOver`.
- **Unusual Call / Put Volume**: `cVolu / avgOptVolu20d` (or `pVolu`), `iv30d`, `ivPct1y`, `exErnIv30d_ratioTo3dAvg`, `slopepctile`.
- **Earnings This Week**: `optionVolume`, `smoothStraPxM1 / stockPrice`, `wksNextErn`, `ernStraPct1`, `confidence`, `orHv1000d`. **Bullish Upcoming Earnings**: `fcstErnEffct / impliedIee`, `impErnMv / impliedEarningsMove`, `wksNextErn`. **EARNS liquid fairly valued** and **new Earnings prediction BUY move** (Jul 2025): `fcstErnEffct / impliedIee` asc, `absAvgErnMv / impliedEarningsMove`, `iv30d`, `wksNextErn`, `avgOptVolu20d`.
- **ORhv1day high buy vol**: `orHv1d / orHv20d`, `orFcst20d / orHv20d`, `orHv1d / exErnIv30d`, `clsHv5d / orHv5d`, `ivPct1m`. **Hard-To-Borrow**: `borrow30`, `stkPxChng1wk/1m`. **MidCap Div Liquid PMCC**: fundamentals + `iv1yr`.

## 4. Otto's claim, evaluated
Otto: "no TTM Squeeze… no Bollinger or Keltner field… Optimizer has Bollinger presets… Low IV30d is the same trade thesis expressed natively." Verdict: **catalog claims confirmed exactly** (0 band fields; Bollinger only as an Optimizer overlay on any series). The thesis claim is **half right**: TTM Squeeze = *realized price-range* compression (BB inside KC) which is an `orHv5d/orHv90d`-type condition, while Low IV30d = *implied* cheapness vs forecast/realized/sector. They are different objects: a squeeze can occur with rich IV (the Squeeze Intel `iv_hv` field is exactly that split — GEO 1.48 vs ETSY 1.10 on 8/24). The native ORATS analogue of a squeeze is `orHv5d/orHv90d` (or `clsHvXern20d_ratioTo50dAvg`) *low*, and the best trade filter is that AND `orFcst20d/exErnIv30d` *high* (cheap options into a coil) — a two-field scan the templates don't ship.
