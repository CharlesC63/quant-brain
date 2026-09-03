# 703lake — access recipe and layout (verified 2026-09-02)

Bucket: `s3://optionsrr-703-research-569016464204` (us-east-1). IAM user `optionsrr` (account 569016464204). Credentials live in the operator's `~/.aws` under profile **`optionsrr`** — the AWS connector on the operator's Mac (`AWS_API_MCP_Server`) finds them when every command carries `--profile optionsrr`; without the profile it reports "No AWS credentials found". The cloud sandbox has no credentials of its own.

## Working access pattern (tested)
1. List/inspect with the connector: `aws s3 ls s3://optionsrr-703-research-569016464204/<prefix>/ --profile optionsrr` (large listings are saved to a file by the tool; summarize with Python).
2. Pull a file into the sandbox: `aws s3 presign s3://…/<key> --profile optionsrr --expires-in 3600` → `curl -o <local> "<url>"` in the sandbox (tested: 200 OK, 75 KB manifest). Presign one URL per object; monthly parquet partitions are small enough (SPY: 1,178 objects, 881 MiB for 2007→2026).
3. Compute in the sandbox (pandas/pyarrow). Heavy jobs (full-universe scans over `historical/` — 25,797 ticker prefixes) should run where the data is (the operator's Mac with the optionsrr toolchain, or an EC2/Athena job), not through presigned pulls.

## Layout
| Prefix | Contents | Range |
|---|---|---|
| `historical/<TICKER>/iv_surface/yyyy=…/mm=…/` | ORATS EOD IV surface per ticker, monthly parquet + manifest | 2007-01 → 2026-06 |
| `historical/<TICKER>/strikes/…` | ORATS EOD strike chains (`hist/strikes`) | 2007-01 → 2026-06 |
| `historical/<TICKER>/underlying_features/…` | derived underlying features | 2016-07 → 2026-07 (SPY) |
| `orats/smv_strikes/<yyyy>/` | ORATS SMV strikes bulk | 2007 → 2026 |
| `massive/us_indices/minute_aggs_v1/<yyyy>/<mm>/<date>.csv.gz` | Massive index 1-min bars (I:SPX etc.; ~140 MB/day gz) | 2023 → 2026-07 |
| `massive/us_indices/day_aggs_v1/` | Massive index daily bars | 884 objects |
| `massive-stocks/by-ticker/`, `corpactions/`, `_ingest_state/` | Massive stock bars per ticker + corporate actions | resumable ≥ 5y |
| `mirrors/cboe_index/yyyy=…/mm=…/cboe_index_<ym>.parquet` | CBOE index mirror (VIX family; source of `vix_slope`) | 1990 → 2026 |
| `research_mirror/Charless-MacBook-Pro-2.local/data/` | OptionsRR research outputs mirrored from the Mac (`cemetery_*.parquet`, …) | 2026-07 → |
| `research_mirror/…/optionsr_logs/` | OptionsRR run logs | |
| `_manifests/` | ingest manifests (`ingest_703_{indices,orats,stocks}_*.json`, `massive-stocks.sha256`, `underlying_features_universe.parquet`) | |

Notes: `orats_gex_real` (OI-weighted GEX 2010→, the S2 proxy) and `vix_slope` are OptionsRR-derived tables — locate them under `research_mirror/…/data/` or rebuild from `historical/<T>/strikes` before S2 runs. Ticker prefixes use `_` for share classes (`BRK_B`) and `.WS` for warrants. `RUTMINI` is present as an index-like prefix.

## OptionsRR research universe — `liquid_chain` (LOCK-048 D2, ratified 2026-07-10; QuantArmyCharter §6.1)
The constitutional universe for ALL OptionsRR research is a policy, not a roster: a ticker is in the universe on a date iff it is **chain-bearing** (≥1 transcoded strikes partition per `orats/_manifests/strikes_universe.parquet` — 8,000+ chain-bearing tickers; SMV strikes ≈ 5,790 names/day in 2024) **and `liquid_priced`** (close ≥ $10 AND trailing-21-day mean dollar volume ≥ $10M; W ∈ [20, 60]). Resolution: `optionsr.data.universe.resolve_liquid_chain_universe(on_date, w=21, max_candidates=1500)` — evaluates the **top-1,500 chain-bearing names by manifest row count** and applies the liquidity floors as of the discovery-window end; fail-LOUD on an empty manifest (no roster fallback). Known debt: frozen as-of set carries a liquidity-momentum bias until per-date evaluation ships. The 22/23-ETF era and the `universe.yaml` (113) / `universe_v2.yaml` (~143 + 25 indices, LOCK-009 v2) rosters are **retired as universes** by the 2026-07-10 amendment ("no roster, fallback, doc, or memo may quote it as a universe"); v2 remains useful only as tier vocabulary. The system preregs (squeeze_ultra, raf_full, weekly_wires) were amended to `universe_policy: liquid_chain`, each consuming a trial. v2's storage paths (`optionsrr-orats-…`, `optionsrr-data-…`) are dead buckets (NoSuchBucket 2026-07-10); only strikes were rebuilt into the 703 bucket, and cores/summaries/hvs/ivrank vendor tables were lost (LOCK-048 amendment 001) — the wide-universe IV surface is `historical/{ticker}/iv_surface/` derived from transcoded strikes (`orats/_manifests/iv_surface_universe.parquet`).

**S1–S6 universe rule for this repo:** declare `liquid_chain` (top-1,500 candidates, liquid_priced, as-of) as the universe, identical to OptionsRR, so results are comparable and the same manifests drive membership.

## Schemas (probed 2026-09-02 on SPY 2025-06 partitions)
**Coverage manifests** (`orats/_manifests/strikes_universe.parquet`, `iv_surface_universe.parquet`; `_manifests/underlying_features_universe.parquet`): one row per (ticker, yyyy, mm) with `n_days`, `n_rows` (+ `derivation_version`, `schema_version`). strikes/iv_surface: **12,252 tickers, 2007→2026** (≈3,600/yr in 2007 rising to ≈6,300/yr from 2022; SPXW, SPX, XSP, NDX, RUT, XEO index chains present — relevant to S6). underlying_features: 23,452 tickers, 2016-07→2026. Top-1,500 by 2025 strikes `n_rows` cuts at ≈56k rows/yr; SPXW/NDX/XSP/SPY/SPX/QQQ/RUT head the list.

**`historical/{T}/iv_surface/` (derivation v3, schema v2; one row per trade_date):** `atm_iv_30d/60d/90d`, `skew_30d`, `rr25_30d`, `smile_curv_30d`, `term_slope_30_90`, `iv_pctile_1y`, `iv_rv_gap_30d`, `vol_of_vol_30d`, `vol_spread_30d`, `net_gamma_oi`, `d_oi_net_1d`, `implied_event_move`, `event_kink_days`, `borrow_30d`, `n_expiries_used_30d`, `atm_support_30d`. ⚠ `net_gamma_oi` contains overflow garbage (−1.29e36 on SPY 2025-06-04) — filter |x| > 1e6 before use; report to OptionsRR.

**`historical/{T}/underlying_features/` (derivation v2; one row per trade_date):** `hv_20d`, `hv_20d_yz`, `hv_20d_gk`, `hv_60d`, `hv_60d_yz`, `hv_60d_gk`, `idio_vol_21d`, `correl_spy_252d`, `ret_21d`, `dollar_vol_pctile_21d`, `volume`. **No close price** — `liquid_priced` (close ≥ $10) and any bar-based feature (ATR, BB/KC width, short-window HV) need `massive-stocks/by-ticker/` bars.

**Mapping S1's ORATS-field vocabulary onto the lake:** `orHv5d/orHv90d` → hv_20d/hv_60d (+ hv_5d from bars); `clsHvXern20d_ratioTo50dAvg` → hv_20d ÷ rolling-50d mean of hv_20d; `orFcst20d/exErnIv30d` → the `iv_rv_gap_30d` sign/size PLUS a repo-built horizon-matched pure-HV forecast (Natenberg Ch.14 weights) ÷ atm_iv_30d — the ORATS `orFcst` table itself is NOT in the lake (lost with the old bucket); `slopepctile` → rolling 1y percentile of skew_30d / rr25_30d; `contango` → term_slope_30_90 (and VIX/VIX3M from `mirrors/cboe_index`); `ivPct1y` → iv_pctile_1y; earnings exclusion → implied_event_move / event_kink_days (non-null = event inside 30d) — verify against an earnings calendar.

**Compute path:** the `optionsrr` IAM user has AdministratorAccess; Athena (workgroup `primary`, engine v3) is enabled with no Glue databases yet. For universe-scale pulls, create a Glue table with partition projection over `historical/${ticker}/<dataset>/yyyy=${yyyy}/mm=${mm}/` (ticker as an *injected* partition), `UNLOAD` the ticker list's rows to a dedicated prefix, presign the few result files. Never write under prefixes with sole-writer locks (LOCK-012) — use `quant-brain/` at the bucket root.

## Athena objects created by quant-brain (2026-09-02/03) — database `quant_brain`
Manifest tables `iv_surface_universe`, `underlying_features_universe`, `strikes_universe` (copies under `quant-brain/manifests/`); symlink tables `ivs_slp`, `uf_slp`, `bars_slp`, `strikes_idx_slp` (100/40-way split manifests under `quant-brain/symlinks/` — Athena cannot read the lake prefixes directly because each partition folder also holds a `.manifest.json`, and the symlink reader needs UNCOMPRESSED manifests, `compression='NONE'`); consolidated tables `ivs_c`, `uf_c`, `bars_c` (top-2,000 names, year-partitioned, `quant-brain/lake/`), `s2_gex_strikes` (per-strike gamma×OI, 7 index roots 2007→), `s2_gamma_profile` (re-priced dealer gamma on a ±10% spot grid). Exports under `quant-brain/exports/`. Presign the single-file CTAS outputs to pull them. Cost so far ≈ $0.10 of scans.

**Coverage caveats found:** strikes/iv_surface end 2026-06-24 (SMV mirror ingested 2026-07-06); several 2026 SMV daily zips are tiny (2026-01-07, 01-20, 02-13, 02-17, 02-19, 03-06, 03-10, 03-13, 03-26→03-31, 04-15, 04-20, 04-29→05-04, 05-06, 05-26, 06-03→06-05, 06-18 are 0.1–14 MB vs ≈ 95 MB normal) — those days are missing most tickers; treat as holes. `massive/us_indices` daily/minute aggregates start 2023; the CBOE mirror carries VIX, VIX3M, VVIX, SKEW only (no SPX close) — index spot for 2007→ is derived from the chain (delta-0.5 forward). SPXW appears as its own root only from 2021-03-12; QQQ strikes from 2008-04.
