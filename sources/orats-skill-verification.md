# ORATS Skill Verification Report

**Audited:** `/root/.claude/skills/synced/orats/{SKILL.md, references/fields.md, references/methodology.md}` — 2026-08-25
**Sources fetched:** docs.orats.io datav2 guide (`/`, `data.html`, `definitions.html`, `core-research.html`), Live API guide, 1-minute API guide, Snapshot guide, Scanner/Backtest guides; orats.com `/ai-agents`, `/data-api`, `/dividends`, `/otto`, `/intraday-backtester`, `/university/historical-data`; ORATS blogs (SMV, contango, HV); npm registry + `@orats/cli@1.2.0` tarball (`README`, `CHANGELOG`, `openapi.yaml`, `dist/index.js`, bundled `skills/`). npmjs.com HTML and GitHub repo returned 403/404.

Codes: **D**=docs.orats.io, **W**=orats.com, **C**=CLI 1.2.0 package (ORATS-authored). "CLI-only" = in ORATS's CLI package, absent from public docs.

## 1. Claim table

| # | Claim | Source | Verdict | Notes / correct value |
|---|---|---|---|---|
| 1 | Rate limit 1,000 req/min | D, C | CONFIRMED | Skill omits monthly quotas 20k/100k/1M per tier (W). |
| 2 | EOD 2007+ | D (`min: 2007-01-03`), W | CONFIRMED | |
| 3 | dailies/hvs 2006+ | C index.js | CONFIRMED (CLI-only) | |
| 4 | Intraday summaries/monies/chain Aug 2020+; strikes-option Jan 2022+ | D 1-min guide | CONFIRMED | |
| 5 | Intraday hours 09:30–16:15 ET | C openapi | CONFIRMED (CLI-only) | |
| 6 | Snapshot ~3:46 PM ET | W, D core-research ("14 minutes before the close") | CONFIRMED | |
| 7 | Live refreshes 3:46–4:00 then serves close | — | UNVERIFIABLE | |
| 8 | IV formula `atmIv*(1+(slope/1000+(deriv/1000*(d*100-50)/2))*(d*100-50))`; example → 31.688 | D core-research | CONFIRMED | Verbatim. |
| 9 | sqrt-DTE weights; DTE<30→30d; >730→inf; 90-DTE 0.8139/0.1861; 32/28→31.26 | D core-research (0.81/0.19) | CONFIRMED | Precise recomputation = 0.8139. |
| 10 | Formula reliable 25–75 delta only | — | UNVERIFIABLE | |
| 11 | Cores/ivrank pct points; summaries/monies/intraday decimals | D examples (17.73 vs 0.177298; ivrank iv 23.995), C | CONFIRMED | |
| 12 | 100× family `iv*`, `confidence`, `borrow*`, `impliedMove` | D examples (93.65/0.9365; 0.361/0.00361; 5.61/0.056) | CONFIRMED | |
| 13 | Unscaled `slope`, `contango`, `ieeEarnEffect` | D examples (2.38237=2.38237; 0.87≈0.8712; 3.57895=3.57895) | CONFIRMED | |
| 14 | `slope`≡`rSlp30`, `deriv`≡`rDrv30` | D definitions + example | CONFIRMED | |
| 15 | `orIvXernInf` ≡ `rVol2y` | D definitions | UNVERIFIABLE | Both "2 year"; equality not stated. |
| 16 | `strikes.dte` = calendar + 1 | D 19 example rows (3 guides) | CONFIRMED | All diff = +1. |
| 17 | `--dte 0,0` expands to dte=1 | C openapi | CONFIRMED | |
| 18 | 26 endpoints / 4 tiers, names & paths | C openapi, D, W | CONFIRMED | |
| 19 | Required params per endpoint (live ticker; hist-strikes ticker+tradeDate; one-of on cores/summaries/hvs/dailies/ivrank; ticker on earnings/divs/splits) | D arg tables, C | CONFIRMED | Upstream `live/summaries` ticker is optional (D). |
| 20 | `hist-eod-strikes-options` = ticker+expirDate+strike (+tradeDate) | D, C | CONFIRMED | |
| 21 | OCC symbol format; `live-strikes-options --tickers` | D, C | CONFIRMED | Upstream `symbols` also accepts underlyings (`...,MSFT,IBM`). |
| 22 | ORATS compact symbol (no C/P, 5+3 digits) | D 1-min guide | CONFIRMED | |
| 23 | Intraday `--trade-date` `YYYYMMDDHHMM`/`YYYYMMDD`/ISO | D, C | CONFIRMED | |
| 24 | `strikes-chain` minute-only, rejects range | D (chain history requires date&time), C | CONFIRMED | |
| 25 | Date-range cap 60 trading days; weekend/holiday pre-validation | C index.js | CONFIRMED (CLI-only) | Upstream 1-min caps: 20 td monies, 40 td summaries/option. |
| 26 | Auto-batch groups of 10; don't mix `--ticker`/`--tickers` | C | CONFIRMED | |
| 27 | Batched exit 2 when contract missing | C index.js | CONFIRMED | |
| 28 | `--include true` → `{expirDate,strikes,expiryTod}` | D example shows `{expiration,strikes}`; C says `expirDate`+`expiryTod` | PARTIAL | |
| 29 | `--expiry` vs `--expir-date`; `--dte` rejected on monthly | C | CONFIRMED | Upstream `expiry` accepts comma list (D). |
| 30 | `--sort`/`--limit`/`--fields`/`--list-fields`/`--schema` semantics | C openapi/README | CONFIRMED | |
| 31 | `--filter-output` subset-only; "they don't compute… pipe to jq" | C CHANGELOG 1.1.0, README, bundled skill | **CONTRADICTED** | `--where`, `--sort <expr>`, `--filter-output name=expr`, `--unique-by`, functions `abs floor ceil round lower upper substr`. |
| 32 | Meta-flags `--verbose --token-* --precision --quiet --watch` | C | CONFIRMED | 1.2.0 adds `--full-output`; `--verbose` hidden from help. |
| 33 | Formats toon/json/yaml/md/jsonl/csv; TTY/pipe default; `--csv true` | C README | CONFIRMED | |
| 34 | `orats glossary`, `orats skills` | C README, W | CONFIRMED | |
| 35 | `orats mcp add` | W (`orats mcp add --agent claude-code`) | CONFIRMED | Not in skill; also `mcp doctor`, `--mcp`, `--llms`. |
| 36 | Threshold `iv30d/orFcst20d` >1.15 / <0.85 | C openapi example (`> 1.15`) | PARTIAL | 0.85 unsourced. |
| 37 | `orFcst20d` RV vs `orIvFcst20d` IV; `orFcstInf` 2y; no `orIvFcstInf` | D definitions | CONFIRMED | |
| 38 | `nextErn` null | D ("available through another subscription"; example `0000-00-00`) | CONFIRMED | |
| 39 | Dead `daysToNextErn hiHedge loHedge cAddPrem pAddPrem` | D "deprecated item"; example zeros | CONFIRMED | |
| 40 | Dead `ivEarnReturn divGrwth etfIncl` | D defines them; example 0/"" | UNVERIFIABLE | |
| 41 | `nextErnTod` 900/1200/1630/2359 | D marks `nextErnTod` **"deprecated item"**; `anncTod` = Before 900/After 1630/During 1200/Unknown 2359; example `nextErnTod: 1630` | PARTIAL | Encoding right; add deprecation caveat. |
| 42 | `wksNextErn` usable | D "available through another subscription"; C recommends it | PARTIAL | |
| 43 | `lastErnTod` 2/3/4/1; `ernMnth` legacy | D | CONFIRMED | |
| 44 | `mktCap` in 000s | D | CONFIRMED | 2026-03-11 encoding change: UNVERIFIABLE. |
| 45 | `divFreq` delayed-cores = days-between (91) | D "number of dividends per year"; `/cores` example `4` | **CONTRADICTED** | |
| 46 | `hist-eod-divs.divFreq` string "4" | D example | CONFIRMED | |
| 47 | `assetType` 0–9 | D | CONFIRMED | Codes 10/11: UNVERIFIABLE. |
| 48 | `bestEtf` "N/A" for ETFs/indices | D "default to SPY or RUT if none" | CONTRADICTED | |
| 49 | HV windows (cores lack 30d/100d; hvs has; `orHv1d`) | D | CONFIRMED | |
| 50 | `orHv` = modified Parkinson | W blog "modified open high low close" | PARTIAL | ORATS never says Parkinson. |
| 51 | Flash-crash 52.18% vs 25.18%; Xern drops day-of + day-after | W blog, D | CONFIRMED | |
| 52 | Contango sub-45d, ~72% since 2007 | W blog (72.5%; "kinked about 45 days") | CONFIRMED | |
| 53 | Forward pairs 30_20 60_30 90_60 180_90 90_30 | D core-research | CONFIRMED | |
| 54 | ivRank/ivPct formulas | D | CONFIRMED | |
| 55 | ivrank `iv` = `orIvXern20d` | D "IV at 30 days interpolated"; C says `orIvXern20d` | PARTIAL | |
| 56 | `impErnMv`=`impMth2ErnMv`=`impliedMove`×100; `impliedEarningsMove` distinct | D example 5.61/5.61/0.056; 3.85 | CONFIRMED | |
| 57 | `fit` "not an IV" | D "the at the money monthly fit volatility" | UNVERIFIABLE | Skill knowingly contradicts docs. |
| 58 | EOD monies lack `dte`; intraday has `dte`,`dtePct` | D examples/headers | CONFIRMED | |
| 59 | Intraday adds `snapShotEstTime snapShotDate tickerId monthId expiryTod` | D CSV headers | CONFIRMED | Intraday summaries also has `tickerId`. |
| 60 | `hist-eod-summaries` no `quoteDate`; `callSmvVol` live/intraday only | D examples | CONFIRMED | |
| 61 | `typeFlag` 0 equity / 2 index | D example 0 | PARTIAL | |
| 62 | `cores.stockPrice`=`pxCls` prior close; `pxAtmIv` snap; cores HV lags hvs | C notes; D `priorCls`/`pxAtmIv` defs | CONFIRMED (CLI-only) | |
| 63 | Borrow method; residual yield fields; `ivHvXernRatio` def | D | CONFIRMED | |
| 64 | Wall Street Horizon, 2.67y | W /dividends | CONFIRMED | |
| 65 | SMV 85–15 delta, bounded spline, ~99% within bid-ask | W SMV blog (has binomial, parity residual yield, "non-arbitrageable smooth curve", historical fallback) | UNVERIFIABLE | Numbers/spline absent. |
| 66 | Intraday single-ticker | C openapi | CONFIRMED (CLI) | Upstream 1-min summaries: ticker optional. |
| 67 | No futures options | D/W "all US equity options" | CONFIRMED | |
| 68 | Monies-forecast near-term frozen curve | C openapi | CONFIRMED (CLI-only) | |
| 69 | Put-row theta/rho bug; index monies dup; batch alphabetization; fcstR2/confidence thresholds | — | UNVERIFIABLE | Empirical. |

## 2. Corrections to SKILL.md

1. **Replace** section "Computed/derived fields" (`` `--fields`/`--filter-output` SUBSET — they don't compute. For value-based selection (`iv30d > 0.3`) or arithmetic (spread, ratios, rankings), pipe to `jq`: `` plus both `jq` examples) **with** the 1.2.0 bundled text "### Filtering and computed values — `--where`, `--sort`, `--filter-output`, and `--unique-by` all evaluate expressions inside the CLI…" and its examples (`--where 'orFcst20d > 0 and iv30d/orFcst20d > 1.15 and avgOptVolu20d > 5000' --sort '-(iv30d/orFcst20d)' --limit 3`; `--filter-output 'expirDate,skew=vol75-vol25'`). Easiest: run `orats skills` — `fields.md`/`methodology.md` are byte-identical to the bundle; only SKILL.md drifted.
2. **Replace** `` Sort field need not be in `--fields`. `` **with** the same plus "Also accepts an arithmetic expression: `--sort '-(iv30d/orFcst20d)'`"; **add** the bundled `--where` and `--unique-by` bullets.
3. **Replace** the dividends jq one-liner **with** `--where 'divAmt > 0 and exDate <= "<today>"' --sort -exDate --unique-by 'substr(exDate,0,7)'`.
4. **Replace** `` post-projection w/ array-slice (`keys,array[0,3]`) — warns `` **with** `… array-slice (`keys,array[0,3]`) and computed columns (`name=expr`) — warns`.
5. Gotcha #3: after "`nextErnTod` discriminates" **add** "(docs list `nextErnTod` as deprecated; it still populates — codes match `hist-eod-earnings.anncTod`)".
6. `divFreq encoding … delayed-cores=days-between (91=Q)` → **add** "(observed; docs define 'number of dividends per year' and the `/cores` example shows `4` — re-verify)".
7. fields.md `bestEtf … "N/A" for ETFs/indices` → **replace with** `docs: "closest SPDR Sector ETF (default to SPY or RUT if none)"; "N/A" observed on some`.
8. Meta-flags: **add** `--full-output` (1.2.0); note `--verbose` hidden from `--help`.
9. Standalone commands: **add** `orats mcp add --agent claude-code`, `orats mcp doctor`, `orats --mcp`, `orats --llms`; Node ≥ 22.
10. methodology §7 "Modified Parkinson" → "modified OHLC intraday estimator (ORATS wording)".
11. methodology §1: flag "85–15 delta", "bounded spline", "~99% within bid-ask" as unsourced.
12. `live-strikes-monthly`: **add** "upstream `expiry` accepts a comma-delimited list".

## 3. Missing from the skill

- **Native filtering** (`--where`, `--unique-by`, `--sort` expressions, computed columns, functions) — synced SKILL.md predates CLI 1.1.0 (2026-05-19).
- **Plan quotas**: Delayed $99/20k req/mo; Live $199/100k; Live Intraday $399/1M. Docs still say Live/1-min "requires a Tradier Brokerage active trading account".
- **Upstream 1-minute features the CLI hides**: current-day `/datav2/one-minute/*` (delayed) and `/datav2/live/one-minute/*` (live); timestamp ranges `YYYYMMDDHHmm,YYYYMMDDHHmm`; caps 20 td (monies) / 40 td (summaries, option); no-ticker whole-market intraday summaries; CSV responses.
- **Snapshot API** `/datav2/snapshot/strikes?tradeDate=YYYYMMDDHHMM` (whole market, gzipped CSV).
- **Component tickers** (`SPX_C`, `NDX_C`, `IWM_C`… 35 listed).
- **POST** variants of `strikes/options`; `symbols` accepting underlyings.
- **Backtest API** (`api.orats.io/backtest/{submit,status,results}`; custom signals = pasted `symbol entryDate exitDate`), **Scanner API** (`POST api.orats.io/scanner/scan`: `backtest`, `totalTrades`, `tradesPerSymbol`, `dataSource`).
- **Intraday Backtester** (dashboard only; ~140 symbols; 1-min from Oct 2020; "Upload a CSV of entry and exit timestamps") and **Otto** (Claude-powered dashboard agent, 95 tools; not API/CLI). One line each so agents don't reach for them via `orats data`.
- `skewing` = `((rVol30 − rVol2y·(1 − 1/sqrtMinDays))·sqrtMinDays)`, sqrtMinDays = 45·0.5.

## 4. Verdict

69 tabulated claims: **48 CONFIRMED** (70%; 8 of them CLI-only), **9 PARTIAL**, **3 CONTRADICTED** (jq/`--filter-output` guidance, `divFreq` on delayed-cores, `bestEtf` default), **9 UNVERIFIABLE** (empirical quirks). Counting PARTIAL as half: ~76%. Quantitative core (formulas, interpolation, units, dte offset, endpoint/param map, coverage, dead fields) matches primary sources verbatim. Main defect is staleness: the synced SKILL.md lags the 1.2.0 bundle and steers agents to `jq` for work the CLI does natively. Run `orats skills`, then apply corrections 5–12.
