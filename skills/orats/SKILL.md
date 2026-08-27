---
name: orats
description: ORATS options analytics domain knowledge — field interpretation, data relationships, endpoint selection, and methodology context for the ORATS CLI. Use when working with ORATS data endpoints, querying options/volatility data via `orats data`, interpreting IV/vol fields, choosing between cores/summaries/monies/strikes endpoints, or understanding ORATS-specific formulas and signal thresholds.
---

# ORATS Domain Knowledge

## Quick Reference

**Data pipeline:** Exchange quotes -> SMV smoothing -> IV surface (monies) -> constant-maturity interpolation (summaries) -> cross-sectional analytics (cores)

**Snapshot timing:** EOD snapshot ~3:46 PM ET. Live refreshes ~3:46–4:00 PM then serves close snapshot. `tradeDate` lags overnight (pre-9:30 ET = prior trading day — check `updatedAt` for freshness).

**Coverage windows:** EOD cores 2007+ (dailies/hvs 2006+). Intraday summaries/monies-implied/strikes-chain Aug 2020+; strikes-option Jan 2022+. Intraday market hours 09:30–16:15 ET weekdays. CLI pre-validates weekends/holidays/future/coverage.

**Key formula — IV at any strike:**
```
IV = atmIv * (1 + (slope/1000 + (deriv/1000 * (delta*100 - 50) / 2)) * (delta*100 - 50))
```
Delta 0-1; slope/deriv per-10-delta. `atmIv` source: `atmiv` (monies, per-expiry), `atmIvM1` (cores front month), or `iv30d`/`iv60d`/`iv90d` (const-mat — unit-scale). **Reliable 25-75 delta; degrades in wings** (worse upside on indices). For wings use `vol5`/`vol95` from `live-monies-implied` directly.

**Key formula — Interpolation (30d to infinite-horizon):**
```
weight_30 = |sqrt(730) - sqrt(target_DTE)| / (|sqrt(target_DTE) - sqrt(30)| + |sqrt(730) - sqrt(target_DTE)|)
```
weight_inf = 1 - weight_30. DTE < 30 → 30d only; DTE > 730 → infinite only. CONSTANT-MATURITY, not per-expiration — for per-expiry slope/deriv read `live-monies-implied` directly.

**2y / infinite-horizon pillar** — cores: `orIvXernInf`/`slopeInf`/`derivInf`/`orFcstInf`/`slopeFcstInf`/`derivFcstInf`/`mktWidthVolInf`. Summaries: `rVol2y`/`rSlp2y`/`rDrv2y`/`borrow2y`(`borrow2yr`)/`mwAdj2y`/`riskFree2y`. `orIvXernInf` ≡ `rVol2y` (ex-earnings, 100× scaled).

**Signal thresholds:** `iv30d / orFcst20d` > 1.15 = overpriced (sell), < 0.85 = underpriced (buy). `orFcst20d` is cores-only — use `delayed-cores`/`hist-eod-cores` (not `live-summaries`).

**Rate limit:** 1,000 requests/minute across all endpoints.

**Top gotchas:**
1. **Units differ by endpoint.** Cores/ivrank = pct points (28.8); summaries/monies/intraday = decimals (0.288). Table below.
2. **`--ticker`** — REQUIRED on `live-*` + `hist-eod-{strikes*,monies*,earnings,divs,splits}` (strikes-options also needs `--expir-date`+`--strike`); OPTIONAL on `delayed-*`; `hist-eod-{cores,summaries,hvs,dailies,ivrank}` need one-of `--ticker`/`--trade-date`. (`live-strikes-options` uses OCC via `--tickers`.)
3. **`nextErn` is null everywhere.** Use `wksNextErn` + `nextErnTod` together — `wksNextErn=0` is ambiguous (this-week OR no-schedule); `nextErnTod` discriminates (docs list `nextErnTod` as deprecated but it still populates; codes match `hist-eod-earnings.anncTod`): 900/1200/1630 = disclosed time (pre-open/midday/post-close), 2359 = time TBD (ETFs/indices w/o earnings, OR equities w/ undisclosed time — cross-check `hist-eod-earnings`). Fallbacks: `lastErn` + ~91d, `hist-eod-earnings`.
4. **`live-strikes` / `hist-eod-strikes` combine call+put per row** (`callBidPrice`, `putBidPrice`) — use `--fields` to drop unwanted side.

**Standalone commands (no API, no token):**
- `orats mcp add --agent claude-code` / `orats mcp doctor` — register/diagnose the MCP server; `orats --mcp`, `orats --llms` — machine-readable manifests. `orats skills` re-syncs this skill from the installed CLI (Node ≥ 22).
- `orats glossary <field-or-glob>` — field descriptions + per-schema units.
- `orats data <endpoint> --list-fields true|'pattern'` — enumerate/filter fields.
- `orats data <endpoint> --schema` — JSON Schema.

**Units — 100x scaling:**
| Scales 100x (cores→summaries) | No scaling (same on both) |
|---|---|
| `iv*`, `exErnIv*`, `dlt*Iv*`, `exErnDlt*Iv*`, `fwd*`, `ffwd*`, `fexErn*`, `ffexErn*`, `confidence`, `borrow*`, `impliedMove`, `impliedEarningsMove` | `slope`, `deriv`, `contango`, `rip`, `$` amounts (`annActDiv`, `nextDiv`, `annIdiv`), ratios (`fbfwd*`, `ivSpyRatio`, `etfSlopeRatio`), `ieeEarnEffect`, `impliedIee` (already pct) |

Cores-only pct-point fields (no summaries counterpart): `atmIv*`, `atmFit*`, `atmFcst*`, `orFcst*`, `orIvFcst*`, `orIvXern*`, `iv200Ma`, `fairVol*`, `fair*Xiee*`, `iRate*`, `impErnMv90d`, `impErnMvMth290d`. (`mktWidthVol*` = summaries `mwAdj30`/`mwAdj2y` under iv-family 100× scaling — see methodology.md §11. `volOfVol`/`volOfIvol` — stdev of vol, small decimals regardless.)

**Aliases bidirectional** — output key matches typed form; glob yields canonical only (`iv1y` summaries / `iv1yr` cores). `impErnMv` = `impMth2ErnMv` = `impliedMove` (term-structure implied move). `impErnMv90d`/`impErnMvMth290d` are earnings-month IV *adders* (points, not moves).

## Entitlements (verified 2026-08-25)
- Dashboard subscriptions (e.g., "Dashboard | Basic License") do NOT include a Data API token — the API Console shows "No API token is associated with your email / No data access". The CLI needs `ORATS_TOKEN` from a Data API plan (Delayed $99/mo 20K req/mo; Live $199 100K; Live Intraday $399 1M) — see docs.orats.io. `wksNextErn`/`nextErn` are documented as "available through another subscription".
- The Dashboard's Custom Backtester (EOD 2007+, intraday 1-min Oct 2020+ with **Upload signal CSV**) and Otto agent are separate products from the API and are not reachable from this CLI.

## Decision Guide

### Tier Selection
- **`live-*`** — real-time (<10s). Default for "live/current" queries.
- **`delayed-*`** — ~15 min delayed. Only `cores`/`ivrank`/`tickers`. Use when a field exists ONLY on cores (e.g., `orFcst20d`, `wksNextErn`). Cores is wide — pair with `--fields`.
- **`hist-eod-*`** — EOD 2007+. Required for `hvs`, `dailies`, `earnings`, `divs`, `splits`, and past trade dates.
- **`hist-intraday-*`** — 1-min Aug 2020+. `--trade-date` = `YYYYMMDDHHMM` (minute) or `YYYYMMDD` (full day); `strikes-chain` is minute-only.

**Endpoint row-schema notes:**
- **`{live,hist-eod}-monies-implied`** have no `dte` — compute `expirDate − tradeDate` (yields `strikes.dte − 1`). `hist-intraday-monies-implied` DOES expose `dte`/`dtePct`. `vol0..vol100` are per-call-delta seed vols: for D-delta PUT, use `vol(100 − D·100)` (e.g., 25-delta put = `vol75`). `*-monies-forecast` lack `atmiv` — `vol50` is ATM.
- **`live-expirations`** returns flat array of date strings. `--include true` changes shape to `[{expirDate, strikes, expiryTod}, ...]`. ORATS doesn't tag monthlies — use 3rd-Friday heuristic.
- **`live-strikes-options`** row = per-contract (symbol specifies C/P). **`hist-eod-strikes-options`** returns both-sides-per-row chain shape. Different despite similar name.

### Query Patterns
- **`--fields`** — globs (`'iv*'`), aliases, validation; auto-adds `ticker`/`tradeDate` on multi-batch/multi-date. `--filter-output` is a post-projection w/ array-slice (`keys,array[0,3]`) and computed columns (`name=expr`, e.g. `skew=vol75-vol25`) — warns on unknown keys; no alias/glob expansion.
- **One cores call beats many.** IV + forecast + earnings + skew on one ticker: `delayed-cores --ticker AAPL --fields iv30d,orFcst20d,impliedIee,slope,wksNextErn`.
- **Multi-ticker:** `--ticker AAPL,TSLA,SPY`. Auto-batches in groups of 10. Don't mix `--ticker` and `--tickers`.
- **Intraday `--trade-date`:** minute = `YYYYMMDDHHMM`/`YYYY-MM-DDTHH:MM`; full-day = `YYYYMMDD`/`YYYY-MM-DD` (all except `strikes-chain` which is minute-only). EOD uses `YYYY-MM-DD`.
- **Date-range `--trade-date`:** `2025-01-01,2025-03-31` fans parallel per weekday; skips weekends/holidays; cap 60 trading days. Auto-includes `tradeDate`. All hist-eod + hist-intraday (YYYY-MM-DD only); `hist-intraday-strikes-chain` rejects (payload).
- **Expiry param differs:** `--expiry` (`live-strikes-monthly`), `--expir-date` (`hist-eod-strikes-options`).
- **`--sort <field>`** or `-field` (desc), client-side. Multi: `--sort iv30d,-ticker`. Sort field need not be in `--fields`. Also accepts an arithmetic expression: `--sort '-(iv30d/orFcst20d)'`.
- **`--where '<predicate>'`** — keep rows matching a value predicate, client-side. Operators: comparison (`> >= < <= == !=`), boolean (`and`/`or`/`not`), arithmetic (`+ - * /`), parens, functions (`abs floor ceil round lower upper substr`). e.g. `--where 'iv30d > 0.3'`, `--where 'iv30d/orFcst20d > 1.15 and avgOptVolu20d > 5000'`. Native replacement for `jq select` — no external tools. Referenced fields must be in `--fields` (or omit `--fields`). Combine with `--sort`/`--limit` for screeners.
- **`--unique-by <key>`** — keep the first row per distinct key, client-side, after `--sort` (so `--sort` decides which row wins each group). Key is a field, a comma-list (composite key), or an expression. e.g. `--unique-by ticker`, `--unique-by ticker,expirDate`, `--unique-by 'substr(exDate,0,7)'`. Native replacement for `jq group_by | first` / `max_by`.
- **`--list-fields <glob>`** — single pattern. `'iv*'` startswith, `'*iv*'` contains. No `--ticker` needed.
- **`--limit N`** — client-side row cap after `--sort`. Pair with `-field` for top-N.
- **Meta-flags:** `--verbose` (hidden from `--help`), `--full-output` (1.2.0: disable truncation), `--schema`, `--token-{count,limit,offset}`, `--precision`, `--quiet`, `--watch`.
- **Format/piping:** toon (TTY) / json (piped). Override `--format toon|json|yaml|md|jsonl|csv` (or `--csv true`). stdout clean; Notes/Warnings on stderr.

### Data Interpretation
- **Cross-ticker IV comparison:** use `exErnIv30d`, not raw `iv30d` — earnings effects vary by ticker.
- **IV rank ≠ percentile.** Rank = range-sensitive (spike-distorted); percentile = observation-count (robust, prefer for screening). Cores `ivPctile1y` (int) vs ivrank `ivPct1y` (fractional) can diverge ~1–2 pts — different snapshots/windows, not pure rounding. ivrank `iv` = `orIvXern20d`, not `iv30d`.
- **`orFcst20d`** = realized vol forecast; **`orIvFcst20d`** = IV forecast. Don't conflate.
- **Term-structure tenors:** `iv{10,20,30,60,90}d,iv6m,iv1y` (summaries) / `iv1yr` (cores).

### Cross-Endpoint Data Caveats
Upstream behaviors — pick one endpoint per analysis; don't mix:

**Prices and IV:**
- **Stock price** differs: `hist-eod-summaries.stockPrice` = 3:46 PM snap, `live-summaries.stockPrice` ≈ 4:00 PM close; `cores.stockPrice` (= `pxCls` = `priorCls`) = **prior trading day's close** (use `pxAtmIv` for the 3:46 PM snap); `dailies.clsPx` = 4:00 PM official close.
- **`slope` / `contango`**: cores/summaries are 30d const-maturity (match ~rounding). `live-monies-implied.slope` is per-expiry — don't cross-compare.
- **`orHv`/`clsHv` on cores lag 1 trading day vs hvs.** `cores.hv(T)` ≈ `hvs.hv(T−1)` — cores is captured at 3:46 PM snap using prior-day close; `hist-eod-hvs` recomputes overnight with day T's close. Use `hvs` for current-trade-date HV.
- **Monies `atmiv` ≠ `vol50`.** `atmiv` = raw-fit ATM IV; `vol50` = vol at delta=0.50. Use `atmiv` for ATM.

**Index quirks (SPX, NDX, RUT, VIX):**
- **Cash-settled indices `stockPrice`:** strikes — `stockPrice`=per-expiry forward, `spotPrice`=cash; `live-monies-implied`=forward curve per-expiry; summaries endpoints expose `stockPrice` only (no `spotPrice` field, on any ticker). Equities/ETFs: where both fields exist (`strikes`, `monies-implied`), `stockPrice ≈ spotPrice`.
- **Cash-index `borrow*` is a model artifact** (no borrow market). Use `riskFree*` for index cost-of-carry.
- **Index `live-monies-implied` rows dup `expirDate`** — join on `(expirDate, expiryTod)`. `hist-eod-monies-implied` also dups but lacks `expiryTod` — cross-ref `hist-eod-strikes --dte 0,0` or `hist-intraday-monies-implied`.

**Greeks and strike behavior:**
- **Strike endpoints: one greek set per row** (call-side; put greeks via parity, put delta = call − 1). On `live-strikes-options`, put rows COPY call `theta`/`rho`/`phi`/`driftlessTheta` (upstream bug — put rho sign wrong). `gamma`/`vega` correct via parity.
- **`strikes.dte` = `(expirDate − tradeDate) + 1`**, not raw calendar DTE — all strikes endpoints. CLI auto-expands `--dte 0,0` to include dte=1 (same-day).
- **`*-monies-forecast` short-DTE floor:** `vol0..vol100` identical row-to-row near-term — use longer-dated.

**Multi-ticker, dead fields, dividends:**
- **Multi-ticker ordering:** `delayed-cores`/`delayed-ivrank` alphabetize within 10-ticker batches. `live-summaries`/`delayed-tickers` preserve input order. Join by `ticker`, not array index.
- **Single-ticker-only:** all intraday; `live-monies-*`, `live-strikes`/`-monthly`, `live-expirations`; `hist-eod-monies-*`, `hist-eod-strikes-options`. (`live-summaries`, `delayed-*`, `live-strikes-options --tickers` fan-out.)
- **Dead fields on cores** (always 0/null/empty): `nextErn`, `daysToNextErn`, `hiHedge`, `loHedge`, `ivEarnReturn`, `cAddPrem`, `pAddPrem`, `divGrwth`, `etfIncl` (use `bestEtf`).
- **`divFreq` encoding differs per endpoint:** delayed-cores=days-between (91=Q) — OBSERVED, but docs define divFreq as 'number of dividends per year' and the `/cores` doc example shows `4`; re-verify on your token before relying on it; hist-eod-cores=payments/year int (4=Q); hist-eod-divs=payments/year string ("4"=Q). Don't cross-compare.
- **Dividends have revisions + future projections** (multi-record/quarter; some `divAmt: 0`). One paid dividend per period: `--where 'divAmt > 0 and exDate <= "<today>"' --sort -exDate --unique-by 'substr(exDate,0,7)'` — filters to paid past dividends, then keeps the latest-`exDate` revision per year-month (revisions have near-duplicate, not identical, ex-dates).

### Filtering and computed values
`--where`, `--sort`, `--filter-output`, and `--unique-by` all evaluate expressions inside the CLI — comparison, boolean, and arithmetic operators plus functions (`abs floor ceil round lower upper substr`) — so value screens, ratio rankings, derived columns, and grouping need no external tools. `--where` selects rows; `--sort '<expr>'` orders by a computed key; `--filter-output 'name=expr'` adds a computed column; `--unique-by '<key>'` keeps one row per group.
```bash
# top 3 most overpriced (iv30d/orFcst20d > 1.15). avgOptVolu20d screens for liquidity
# (>5000 = tradable; <1000 admits microcaps that distort ratio rankings):
orats data delayed-cores --fields ticker,iv30d,orFcst20d,avgOptVolu20d \
  --where 'orFcst20d > 0 and iv30d/orFcst20d > 1.15 and avgOptVolu20d > 5000' \
  --sort '-(iv30d/orFcst20d)' --limit 3

# 25-delta put-call skew per expiration as a computed column (>0 = put skew). vol* indexed
# by CALL delta, so a 25-delta put reads from vol75 (= 75-call-delta = 25-put-delta):
orats data live-monies-implied --ticker AAPL \
  --fields expirDate,vol25,vol75 --filter-output 'expirDate,skew=vol75-vol25'
```
Fields referenced in any of these expressions must be present in the response — include them in `--fields`, or omit `--fields` so every column is available.

## Command Selection

| Need | Command | Notes |
|------|---------|-------|
| **— Live (<10s) —** | | |
| Price + IV | `orats data live-summaries --ticker SPY --fields stockPrice,iv30d,iv60d,iv90d` | |
| Vol surface | `orats data live-summaries --ticker AAPL` | |
| Per-expiry skew | `orats data live-monies-implied --ticker AAPL` | One row per (expirDate, expiryTod). |
| Forecast vol surface | `orats data live-monies-forecast --ticker AAPL` | No `atmiv` — use `vol50`. Compare to `live-monies-implied` for mispricing. |
| Filtered chain | `orats data live-strikes --ticker AAPL --dte 25,35 --delta .30,.70` | |
| Single-expiry chain | `orats data live-strikes-monthly --ticker AAPL --expiry 2028-01-21 --delta .30,.70` | Fetch `live-expirations` first if no expiry. `--dte` rejected (Error). Upstream `expiry` accepts a comma-delimited list. |
| Specific contracts | `orats data live-strikes-options --tickers AAPL280121C00250000` | OCC format. Batched exit 2 if any contract returned no data. |
| Available expiries | `orats data live-expirations --ticker AAPL` | Flat array of dates. `--include true` → objects `{expirDate, strikes, expiryTod}`. |
| **— Delayed (~15 min) —** | | |
| Full analytics | `orats data delayed-cores --ticker AAPL --fields iv30d,orFcst20d,slope` | Always use `--fields` (wide payload). |
| Implied earnings move | `orats data delayed-cores --ticker NVDA --fields wksNextErn,impliedEarningsMove,impliedMove` | |
| IV screening | `orats data delayed-ivrank --ticker AAPL` | ivrank endpoints use `iv` (not `iv30d`). Omit `--ticker` for all. |
| Ticker universe | `orats data delayed-tickers` | Full universe incl. delisted + date ranges. `delayed-cores` covers only actively traded. |
| **— Historical EOD —** | | |
| Full analytics | `orats data hist-eod-cores --ticker AAPL --trade-date 2024-10-17 --fields iv30d,orFcst20d` | No `--trade-date` = full history since 2007 (CLI warns). |
| Vol surface | `orats data hist-eod-summaries --ticker AAPL --trade-date 2024-10-17 --fields iv30d,exErnIv30d,contango` | Omit `--trade-date` for full history (CLI warns). |
| Per-expiry skew | `orats data hist-eod-monies-implied --ticker AAPL --trade-date 2024-10-17` | |
| Forecast vol | `orats data hist-eod-monies-forecast --ticker AAPL --trade-date 2024-10-17` | |
| Filtered chain | `orats data hist-eod-strikes --ticker AAPL --trade-date 2024-10-17 --dte 25,35` | |
| Historical option | `orats data hist-eod-strikes-options --ticker AAPL --expir-date 2024-10-25 --strike 225 --trade-date 2024-10-17` | Ticker + expiry + strike (not OCC). Omit `--trade-date` to fetch the full contract-lifetime series. |
| IV screening | `orats data hist-eod-ivrank --ticker AAPL --trade-date 2024-10-17` | |
| Price history | `orats data hist-eod-dailies --ticker AAPL --trade-date 2024-10-17` | At least one of `--ticker` or `--trade-date`. |
| HV lookbacks | `orats data hist-eod-hvs --ticker AAPL --trade-date 2024-10-17` | Includes 30d/100d windows not on cores. |
| Earnings dates | `orats data hist-eod-earnings --ticker AAPL` | Historical only (next-earn: gotcha #3). |
| Dividends | `orats data hist-eod-divs --ticker AAPL` | Incl. projected futures — see "Cross-Endpoint Data Caveats" for filter. |
| Splits | `orats data hist-eod-splits --ticker AAPL` | |
| **— Historical Intraday (single-ticker only) —** | | |
| Intraday chain | `orats data hist-intraday-strikes-chain --ticker AAPL --trade-date 202410171200` | Minute-only (YYYYMMDDHHMM). Full-day rejected. |
| Intraday option | `orats data hist-intraday-strikes-option --ticker AAPL24101800225000 --trade-date 202410171200` | ORATS compact format (no C/P). Minute or full-day. |
| Intraday vol surface | `orats data hist-intraday-monies-implied --ticker AAPL --trade-date 202410171200` | |
| Intraday summaries | `orats data hist-intraday-summaries --ticker AAPL --trade-date 202410171200` | |

## Symbol Formats

- **OCC** (with C/P): `AAPL280121C00250000` = AAPL Jan 21 2028 $250 Call. Used by `live-strikes-options`.
- **ORATS compact** (no C/P, both sides on one row): `AAPL28012100250000` = AAPL Jan 21 2028 $250. Used by `hist-intraday-strikes-option`. NOT real OPRA.
- Date portion must match a real expiration. Verify via `live-expirations --ticker <root>` or `hist-eod-strikes --ticker <root> --trade-date <date>`.

## References

**[references/fields.md](references/fields.md)** — Every field, type, description. Per-endpoint schemas; consult before parsing unfamiliar fields.

**[references/methodology.md](references/methodology.md)** — How ORATS computes data. Formulas (strike IV, interpolation), signal interpretation (IV rank, contango, skew), earnings decomposition, HV methods, borrow.
