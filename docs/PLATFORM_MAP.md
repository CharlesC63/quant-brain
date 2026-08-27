# Platform Map — ORATS · SpotGamma · Simpler Trading · TrendSpider · thinkorswim

*Written 2026-08-25 from web research (sourced in `sources/research/`), your logged-in dashboards (observed), your course materials (`domains/technical-systems/simpler-spotgamma-course-notes.md`), and the OptionsRR ORATS assessment memo (2026-08-13). Every "observed" fact is from your accounts on that date.*

## 0. The one-paragraph answer

You have four tools that do four different jobs, and today they are only loosely connected. **Simpler (Squeeze Ultra + scanner + Squeeze Intel)** finds *when* a name is coiled — a volatility-compression timing signal on price. **SpotGamma** tells you *where* the option-dealer hedging will push or pin price, and in which regime (mean-revert vs trend) the coil will release. **ORATS** tells you *what the option is worth* — whether implied vol is cheap or rich against its own forecast, how much of it is an earnings adder, what the expected move is — and it is the only one of the four with a real research engine (EOD since 2007, 1-minute since Oct 2020) that can backtest a squeeze signal as an *options* trade. **TrendSpider** is your programmable chart: it runs your ported thinkscripts, backtests price-only strategies fast, scans, and hosts SpotGamma levels — but it has no options data. thinkorswim stays the execution and discretionary cockpit. The plan below wires these into one loop: Simpler/TrendSpider generate the signal → SpotGamma sets context and levels → ORATS prices the structure → thinkorswim executes → and the same signal CSV goes into ORATS's backtester so every discretionary rule gets a measured base rate.

## 1. What each platform actually is

### ORATS
- **Data core.** Exchange quotes → SMV smoothed surface (residual-yield parity fit, wings extended by rational skew) → per-expiry monies (`atmiv`, `slope`, `deriv`, `vol0..vol100`) → constant-maturity summaries (`iv10d…iv1y`, `exErnIv*`, `contango`) → cross-sectional cores (`orFcst20d` realized-vol forecast, `impliedEarningsMove`, `ivPctile`, `borrow`). EOD snapshot at ~3:46 PM ET; history 2007+; 1-min intraday Aug 2020+. Sources: `sources/research/orats-research-notes.md`.
- **Signal ORATS itself sells:** `iv30d / orFcst20d` > 1.15 = premium rich (sell), < 0.85 = cheap (buy), filter `fcstR2 > 0.4`. Treat as a hypothesis, not a fact — no out-of-sample P&L is published.
- **Products.** Dashboard (Browse 300M precomputed backtests · Custom Backtester EOD + **Intraday with "Upload signal CSV"** · Optimizer · Saved backtests with live entry signals and paper autotrade · Stock/Option Scanner · Trade Builder · Risk Profile · Earnings research · Happenings/Largest Trades · **Otto** AI agent, 30-message quota observed) and a separate **Data API** (Delayed $99 / Live $199 / Live-Intraday $399 per month) with the `@orats/cli` 1.2.0 CLI + MCP server.
- **Your account (observed).** Dashboard Basic $99/mo. **No Data API token on this login** ("No data access"). OptionsRR resolves an `ORATS_TOKEN` from AWS Secrets Manager / `~/.optionsrr/.env`, so a data plan exists under another login. Action: confirm which email owns the token; the `orats` CLI skill is only useful on that one.
- **Backtester conventions you must copy into your own research:** fills at 3:46 PM bid/ask with slippage = 75% of the spread for single legs sliding to ~53% for four-leg; one entry per day while criteria hold (overlapping trades, no HAC correction — their Sharpes are anti-conservative); notional vs margin returns; intraday engine caps DTE target at 30 (observed on your Aug 21 run).

### SpotGamma
- **What it computes.** Dealer gamma exposure per strike from open interest under a positioning model (index convention: calls → dealers long gamma, puts → short; SpotGamma calls this "a simplifying inventory convention"), then derives levels: Call Wall, Put Wall, Zero Gamma, Volatility Trigger (proprietary, ≠ Zero Gamma), Hedge Wall (stock analogue), Key Gamma / Key Delta / Absolute Gamma strikes, Large Gamma 1–4, Combo 1–4 (index+ETF), SG Implied 1-Day Move. Real-time: **HIRO** (signed delta-notional of every option trade using ASK/BID/MID side tags — MID is undetermined), **TRACE** (1–10 min SPX gamma/delta/charm heatmaps under several positioning lenses, 0DTE toggle, Stability gauge).
- **Regime claim with academic support:** negative net gamma → intraday momentum and larger ranges; positive → mean reversion (Baltussen et al. JFE 2021). Wall hit-rates and the Inventory Model are vendor claims — unaudited. Volatility Trigger stat SpotGamma publishes: SPX 5-day realized vol averages 13% when open above VT vs 18% below.
- **Data access (observed).** No API. **Equity Hub / Scanners table exports 5,020 symbols daily** with Key Gamma Strike, Key Delta Strike, Hedge Wall, Call Wall, Put Wall, Options Impact. Index Levels has **Copy All**. **Thinkorswim integration exists**: a study file you must re-download and re-paste every day (ToS limitation), set chart Expansion Area ≥ 20 bars. TrendSpider: "SpotGamma Levels" from the Tools Store, paste Copy-All text.
- **Validation found today:** Squeeze Intel's `cwall: 35 / pwall: 29` for GEO equals SpotGamma Equity Hub's Call Wall $35 / Put Wall $29. The nightly newsletter's GEX layer is SpotGamma-sourced (or an identical OI model).

### Simpler Trading (Squeeze Ultra, scanner, Squeeze Intel)
- **The indicator, from your own thinkscript** (`ST_MultiSqueezeUltraSTUDY.ts`): Bollinger (EMA basis, 2σ) vs Keltner (SMA basis, EMA of TrueRange × 1.0 / 1.5 / 2.0 = high / mid / low compression); Length 13 intraday, 21 daily+. **"Ideal" bull squeeze = EMA8 > EMA13 > EMA21, EMA13 and EMA21 rising, and BB inside the 1.5× Keltner but outside the 1.0×** (mid-tier compression only); bear adds close ≤ SMA50. This is the whole "three dynamic filters" marketing claim, and it is fully specified — hence portable and backtestable.
- **As taught (Feb 28 2026 workshop):** trade only ideal squeezes; buy pullbacks to the 8/13/21 zone with laddered GTC limits; options ≥ 30 DTE slightly ITM calls or 30-DTE Δ40/Δ20 call debit spreads or ATM put credit spreads; exits ⅓ at 1.5 ATR, ⅓ at 2.5 ATR or 1.618 extension, last ⅓ on momentum warning; SPX stats-tool: 37 daily mid-tier squeezes in 10 years, 27 fired long, avg run 7 bars, avg 2.0%.
- **Squeeze Intel (nightly JSON you receive).** Exposes: `sqz_d/w/m` state and bar counts, `compress` (realized vol vs 1-year baseline), `pct_52w_range`, `short_float`, `atm_iv`, `iv_hv`, `skew`, `net_gex`, `max_gex`, `gex_dir`, `gamma_flip`, `cwall/pwall` + OI, `magnet`, `pc_vol`, `cp_oi`, `exp_mv`, flow tag, `er_days`, grade + score, trade idea with `tos_order`, portfolio rules (10-slot cap, 5-day pending TTL, T1 partial, trailing stop, closed-leg stats 72.8% win / 3.5% avg). The scoring weights are undisclosed but the *inputs* are all reproducible from SpotGamma export + ORATS cores + your scanner. Schema notes: `sources/squeeze-intel/SCHEMA.md`.

### TrendSpider (observed)
- JavaScript-style Custom Indicator Editor (whole-array execution; `describe_indicator`, `paint`, `for_every`, `shift`, `input.*`, `register_signal`) — you already have `ST Ready Aim Fire Pro`, `ST_MomentumContinuation`, `ST_MomentumReversal` ported. Strategy Tester (AI-described or point-and-click; next-open fills, zero slippage, long-or-short, 100% sizing), Market Scanner, Alerts & Bots (webhooks), Sidekick AI, **ML Quant Lab** (classic ML on fixed-R:R labels — needs OOS discipline), SpotGamma Levels integration. Plan: 6 workspaces (you have 7). Simpler's own "Squeeze Pro by SimplerTrading" showed *Indicator not supported* on your PLTR 5-min chart — your own port is the reliable path.
- No options data → price/volume research only.

## 2. Mapping to your three goals

### Goal A — Improve discretionary trading on thinkorswim (SpotGamma + ORATS complementing Squeeze Ultra)
Daily loop (full checklist in `skills/spotgamma/references/workflow-daily.md`):
1. **Pre-market (SpotGamma):** Copy-All index levels; note overnight *shifts* (Call Wall/Key Gamma up = bullish, VT/Call Wall down = bearish, Put Wall up = support rising); read regime = spot vs Zero Gamma / VT (index) or Hedge Wall (stock); re-paste the ToS levels study.
2. **Candidates (Simpler):** scanner / Squeeze Intel picks; keep only *ideal* squeezes per the code definition; check `er_days` — earnings inside the trade window is a C-grade by construction.
3. **Pricing (ORATS, Dashboard or Otto until the API token is sorted):** `iv30d/orFcst20d` and `exErnIv30d` → debit vs credit structure; `contango` sign → expiry choice; `impliedEarningsMove` vs `ernMv1–12` before any earnings-spanning position; expected move = `exErnIv × √(DTE/252) × price` for target/stop placement.
4. **Entry (HIRO):** level touch + HIRO reversal, not the touch alone; ignore MID-side flow; check whether flow is 0DTE-driven.
5. **Targets/invalidation:** next wall / Combo / Key Gamma; invalidation = wall break or Hedge Wall rolling lower; 2-minute ATR(9, ×2.9) trailing stop per MTTU.

### Goal B — Research & develop your own indicators
- Source of truth = the 70 thinkscripts in SimplerX (clean-room specs, not redistribution). Pipeline: thinkscript → plain-English spec → Python reference implementation with tests → TrendSpider port (`skills/trendspider/references/thinkscript-porting.md`) → ToS remains the display.
- First targets, because they define the whole Simpler system: `MultiSqueezeUltra` (ideal-squeeze logic — already decoded), `SqueezeStatsUltra` (their stats tool), `TrueMomentumScore` (Sam's scorecard), `Squeeze_Rotation`, `Trend_Rotation_Reg/SD`, `HiLoElite`, `Micro_Voodoo_Lines`, `QuantPivots`, `VScore`.
- Indicator research gets a base rate before it gets an opinion: for each, compute fire rate, average run in bars, hit rate to 1.5/2.5 ATR, split by SpotGamma regime and by `iv_hv` bucket. Section 5 of `skills/spotgamma/SKILL.md` lists 11 falsifiable hypotheses; the course notes list 15 more.

### Goal C — Automated quant options strategies using ORATS
- **Fastest credible path (no code):** export squeeze fire timestamps from TrendSpider/ToS → ORATS Custom Backtester **Intraday, Upload signal CSV** → configure the taught structure (30-DTE Δ40/Δ20 call debit spread; or PCS) → ORATS's own slippage convention → download the trade log. This measures the *options* P&L of the squeeze in minutes; it is what OptionsRR's assessment ranked adoption #1 as a cross-engine check.
- **Systematic path (code):** needs the Data API token → `orats` CLI/MCP → Python: hist-eod-cores + hist-eod-strikes joined on (tradeDate, expiry, strike), with OptionsRR's discipline (pre-registration, purged CV, DSR, cost model ≥ ORATS's 53–75%-of-width fills). Never import ORATS Sharpes as evidence — same SMV data, no HAC, 1.65M-backtest selection.
- **Regime overlay:** join the daily SpotGamma export (Call/Put Wall, Hedge Wall, Key Gamma) so structures switch by gamma regime (credit in positive gamma, debit/momentum in negative). This is the first genuinely new research thread none of the vendors sell.

## 3. Gaps and decisions
1. **ORATS token/login mismatch** — decide which account carries the Data API; without it Goals B/C stay dashboard-only.
2. **SpotGamma has no API** — the daily 5,020-row Export is a manual click; a browser-driven daily capture (you approve it, like the ToS study re-download) is the realistic automation.
3. **Squeeze Intel raw JSON** — start dropping each night's JSON into a folder; five days is already enough to reverse-engineer the grade against `compress`, `iv_hv`, `net_gex`, `er_days`.
4. **Simpler thinkscript license** — files say sharing/modification is prohibited; your KB stores *specs and clean-room reimplementations*, not the source.
5. **TrendSpider workspace cap** — 7 of 6; delete one before creating anything.

## 4. Where the skills fit
- `skills/orats/` — corrected copy of the ORATS-bundled 1.2.0 skill + audit caveats (`sources/orats-skill-verification.md`). Replace the synced version.
- `skills/spotgamma/` — new: levels glossary, regime playbook, HIRO/TRACE rules, data access, Squeeze Intel mapping, critiques, daily workflow, research hooks.
- `skills/trendspider/` — new: scripting API, verified TTM Squeeze Pro port, thinkscript→TrendSpider mapping, Strategy Tester / Scanner / ML Quant Lab / bots, SpotGamma levels steps.
- Next skills to build: `squeeze-systems` (the decoded Simpler indicator specs + stats), `thinkscript-port` (the pipeline), `research-critique` (OptionsRR discipline applied to any new idea).
