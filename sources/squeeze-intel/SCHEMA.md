# Squeeze Intel nightly JSON — schema notes (schema_version 1.3.0)

Observed from five issues (scan dates 2026-08-18, 19, 20, 21, 24); archive now holds 26 issues 2026-07-27 → 2026-09-02 (2026-08-26 was not captured). Issues added 2026-09-03: 08-27, 08-28, 08-31, 09-01 (5 picks only), 09-02 — all schema 1.3.0, VIX 14.4–16.3 contango, swing_health 4 → 2 DETERIORATING across the week. Drop each night's raw JSON into this folder as `YYYY-MM-DD.json`; nothing here is redistributed.

## Top level
`schema_version`, `product`, `scan_date`, `generated_at` (~16:35–16:38 CT), `disclaimer`, `usage_note` ("Grades are absolute: they map to fixed score bands and are not ranked against tonight's list"), `counts {picks, published_picks}`, `profile`, `market`, `picks[]`, `swing_health`, `portfolio`, `portfolio_options`, `context`, `coverage`.

## market
- `vix {close, change_pct, vix3m, term_ratio, term_slope, skew (CBOE SKEW, may be stale), regime: CONTANGO|…}`
- `macro {yield_2y, yield_10y, curve_slope, yield_curve_regime, dxy, pc_ratio, pc_ratio_prev, pc_ratio_10dma, pc_premium_ratio, opt_call_volume, opt_put_volume, opt_total_volume, market_pc_source}`
- `summary[]`, `the_tape[]` (narrative), `regime_reads[]` (e.g., "IWM C/P OI = 0.52 — heaviest hedging in regime universe"; "SPX C/P OI 1.69 vs SPY 0.75 — institutional/retail divergence")

## picks[] (scanner rows; `source: "scanner"` vs `"195m"` display-only intraday badges)
- `ticker, sector (SPDR), spot, chg_pct, market_cap, weekly_options, source, intraday_badge, display_only`
- `grading {grade: A|B+|B|C, score: int (observed −2..10)}` — absolute bands; A observed at 9–10, B+ 5–8, B 3, C ≤ 0.
- `squeeze {squeeze_status "D:On W:Off M:On", sqz_d/sqz_w/sqz_m {compression 0–3, state_low/med/high, bars_low/med/high}, compress (realized vol / 1-yr baseline; deeper coil = lower, e.g., 0.67), pct_52w_range, short_float}`
  - Mapping to the thinkscript (`ST_MultiSqueezeUltraSTUDY.ts`): compression tiers use Keltner ×2.0 (low) / ×1.5 (mid) / ×1.0 (high) with BB 2σ; `state_*` ∈ {0 none, 1 in squeeze, 2 fired?, −2/3 variants observed} — exact enum [UNVERIFIED]; negative `bars_*` = bars inside the squeeze, positive = bars since fire [inferred].
- `options_structure {atm_iv, iv_hv (IV/RV ratio), skew, skew_pts, net_gex, max_gex, gex_dir up|down|atm, gamma_flip, cwall, cwall_oi, pwall, pwall_oi, magnet, pc_vol, cp_oi, exp_mv, exp_mv_pct}`
  - `cwall/pwall` = SpotGamma Call Wall / Put Wall (confirmed GEO 35/29 on 2026-08-24). `gamma_flip` ≈ Zero Gamma; `magnet` ≈ max-pain / Key Gamma [UNVERIFIED]. `net_gex` sign convention = index style (calls +, puts −) [inferred].
- `flow {flow: "🟢 BULL" | "🟡 MIXED" | "⚪ QUIET" | "BULL"}`; `earnings {er_days}`; `trade {trade_idea, verdict, tos_order (thinkorswim order string), structure, risk_reward {expiry, basis, debit, width, max_value, rr_to_max, target_price, value_at_target, rr_to_target, wide_debit_flag}}`; `deep_dive {entry, target, invalidation, structure}`.

## swing_health
10 breadth rows (NYSE/NASDAQ H−L, ADD, VOLD, % above 50/200-DMA for SPX/RUT/NYSE, TRIN 10d) each with eod, avg, trend, read; `score` 0–10, `posture` (DETERIORATING/MIXED/…); 10-day trend.

## portfolio (stock legs) / portfolio_options
- Rules visible in data: 10-slot cap ("closed to make room — weakest open position at the 10-slot cap"); pending limit orders expire after 5 trading days (`ttl_expired`); `squeeze_fired_unfilled` removal ("once the red dots go, the compression we buy is gone"); T1 partial (50%), then trail stop after partial; time stop; `size_multiple` 0.5/1/2; `add_1_price` scale-in; `closed_leg_stats {count 81, win_pct 72.8, avg_return_pct 3.5}`.
- Options book: `budget_per_trade 2500`, positions with `position_source default|deep_dive`, `structure long_call|call_debit_spread|put_credit_spread`, legs, `entry_premium`, `current_premium`, `pnl_*`, `over_budget`, `premium_basis stock_trigger_model|current_listed_chain_net`.

## context
`by_the_numbers[]` (deepest coils, cheapest/richest IV, VEX leaders, net GEX extremes, wall convergence, C/P OI extremes, earnings <14d), `changes_from_yesterday {added, dropped, grade_changes, removed_pending, removed_portfolio}`, `interesting_finds[]`.

## Reverse-engineering plan (needs ≥ 30 issues)
Regress `score` on: `compress`, min(`sqz_*.compression`), `iv_hv` (bucketed: <0.9, 0.9–1.15, >1.15), `gex_dir`/`net_gex` sign, distance to `cwall` in `exp_mv` units, `er_days` < 14 penalty, flow tag, `pct_52w_range`, `cp_oi`. Then test whether grade predicts realized forward return / T1 hit using the portfolio closed legs as labels.
