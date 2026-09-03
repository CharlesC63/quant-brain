# S1 — Surface-state compression: the ORATS-native squeeze
Status: **RUN — hurdle not met (train + valid), claim to CEMETERY; see RESULTS.md** · Registered: 2026-08-27 · Owner: operator · Trial budget: ≤ 12 variants (placeholder — operator sets)

## 1. Claim
Names whose realized range is compressed relative to their own history **and** whose implied vol is cheap relative to ORATS's forecast show (a) higher forward realized vol over the next 10 trading days and (b) larger absolute 10-day returns than names with either condition alone; direction is not claimed here.

## 2. Event definition
Daily, EOD ORATS cores (3:46 PM snapshot). Universe: S&P 500 + Simpler scanner 550 ∪ liquid ETFs, `avgOptVolu20d > 5000`, `wksNextErn > 3` (no earnings inside the horizon). Event = first day on which BOTH:
- coil: `orHv5d / orHv90d` in the bottom quintile of its trailing-252-day distribution (per name), and `clsHvXern20d_ratioTo50dAvg < 1`;
- cheap: `orFcst20d / exErnIv30d` in the top quintile of the cross-section that day.
Quintile edges computed on the training block only. One event per name per 20 days (no re-entry while in-event).

## 3. Features frozen at event (prior sign for outcome (a))
`orHv5d/orHv90d` (−), `orFcst20d/exErnIv30d` (+), `slopepctile` (+: flatter skew → cheaper upside), `contango` (−), `ivPct1y` (−), `cVolu/avgOptVolu20d` (+), gamma-regime label from S2 proxy (−: negative gamma → more expansion), `pct_52w_range` proxy = `PriceTo52WeekHigh` (no prior).

Added 2026-08-27 from the textbook pass (the ≤ 8 cap now binds; operator drops two of the above to keep it — the KB proposes `pct_52w_range` and `cVolu/avgOptVolu20d`):
- `sd_exceed_5d` = number of the last five daily close-to-close changes whose absolute size exceeds one daily SD at the implied vol (`exErnIv30d`/√252 × price); at the implied vol ≈ 1–2 of 5 should exceed it, so 0 of 5 means the realized path "is not consistent with" the implied figure — the coil measured in Natenberg's own units rather than as an HV ratio (prior −: fewer exceedances = tighter coil = more expansion; five days is "a very small sample", so this is a feature, not a filter) [Natenberg part1 p.79–80 (67–68) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md].
- `halflife_dev` = Ornstein–Uhlenbeck half-life −log 2/λ of (close − EMA21) from the regression Δy on y(t−1) over the trailing 252 days — the coil-*duration* measure: a short half-life says deviations from the mean are being absorbed fast (a tight coil), a long or positive λ says the series is drifting (prior −: shorter half-life → faster post-event expansion). Chan applies the half-life only to mean-reversion entries and lists "whether the compression duration (squeeze length) relates to λ" as untested — S1 is where it gets tested [Chan 2013 p.64–66 (46–48) and Open questions → domains/strategy-design/books/chan-2013-algorithmic-trading.md].

## 4. Outcomes
(a) `orHv10d` measured 10 days after event ÷ `exErnIv30d` at event (realized/implied); (b) |10-day close-to-close return| / (`exErnIv30d`·√(10/252)); (c) MFE/MAE in ATR-14 over 10 bars. Controls: same-day universe not in event; coil-only; cheap-only; **cheap-pure-HV** — the "cheap" leg re-defined as `iv30d` vs a horizon-matched pure-historical forecast (Natenberg's weighting of the `orHv5d…orHv250d` ladder concentrated on the 10–20-day window, shrunk toward `orFcstInf`, with *no* implied component), run beside the `orFcst20d` version [Natenberg part3 Ch.14 p.288–291 (279–282) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md]. Splits: gamma regime (S2), VIX term (`contango` sign), year.

## 5. Hurdle
Median (a) for events ≥ 1.10 × median for coil-only AND ≥ 1.10 × cheap-only, bootstrap 95% CI excluding 1.0 (block = 10 days), consistent sign in ≥ 70% of years; BH-FDR across the variant batch; DSR on any strategy Sharpe reported downstream. (Multipliers are placeholders — operator sets.)

## 6. Data & code
`orats data hist-eod-cores --trade-date 2007-01-01,<end>` (needs Data API token) or OptionsRR lake mirror; `hist-eod-hvs` for the post-event `orHv10d`; `hist-eod-earnings` for exclusion. Scripts: `quant-research/research/S1/build_events.py`, `outcomes.py` (to be written); hashes recorded at run.

## 7. What would kill it
Effect present only in 2008/2020 (vol-regime artifact); effect disappears when `avgOptVolu20d` floor is raised (illiquid-name artifact); cheap-only control matches the joint condition (ORATS forecast doing all the work — then it's their signal, not a new one); realized/implied ratio > 1 across the whole universe in the window (base drift); **`orFcst20d` circularity** — ORATS's forecast is Natenberg's horizon-matched historical forecast *already blended with implied* (his 25–75% implied weight is part of what ORATS packages, weights unpublished), so `orFcst20d/exErnIv30d` is partly IV-vs-IV; if the joint effect survives with `orFcst20d` but not with the cheap-pure-HV control in §4, the "cheap" leg is an ORATS construction artifact, not a realized-vs-implied mispricing, and the claim dies [Natenberg part3 Ch.14 p.290–291 (281–282) and the ORATS-mapping synthesis → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md; `skills/orats/references/methodology.md §8`].

## 8. Holdout
Training 2007–2021; validation 2022–2024 (embargo 20 days); final holdout 2025-01 → present opened once, after variants are frozen. Validation per `templates/HYPOTHESIS_TEMPLATE.md §8`: folds purged by date (10-day label span) and grouped by ticker, embargo ≥ 20 days; CPCV N = 11, k = 2 (10 paths) on 2007–2024 reported beside the single split; any directional read of outcome (b) scored on detrended returns [AFML p.131–136 (104–109) → domains/backtesting-and-validation/books/afml-part1-ch01-10.md; Aronson p.39–44 (23–28) → domains/backtesting-and-validation/books/aronson-part1-ch01-04.md].

---
## Amendment 1 — 2026-09-02 (pre-data; no outcome observed; not trial-consuming) — mapping onto the 703 lake
Written after probing the lake schema (`sources/data-lake/LAKE_ACCESS.md`) and before any event or outcome was computed. §1, §5, §7 unchanged. The ORATS `cores`/`hvs`/`ivrank` vendor tables named in §2–§4 are **not in the lake** (lost with the old bucket, LOCK-048 amd. 001); the lake provides `iv_surface` (derived from transcoded strikes, 2007→), `underlying_features` (2016-07→) and Massive daily bars (2016→). Consolidated Athena tables: `quant_brain.ivs_c`, `quant_brain.uf_c`, `quant_brain.bars_c` (top-2,000 chain-bearing names, superset of the universe).

**Universe (replaces §2's roster):** OptionsRR `liquid_chain` — chain-bearing per `strikes_universe` manifest, ranked top-1,500 by strikes `n_rows`, AND `liquid_priced` (close ≥ $10, trailing-21-day mean dollar volume ≥ $10M), evaluated **per event date** from `bars_c` (stricter than OptionsRR's frozen as-of set; its liquidity-momentum caveat therefore does not apply here, but the top-1,500 ranking is still computed on 2016–2026 totals and is disclosed as such). Earnings exclusion: drop event days where `event_kink_days` ≤ 15 or `implied_event_move` is non-null inside the horizon (verify the field semantics on the first pass; if ambiguous, fall back to the OptionsRR earnings table).

**Coil (replaces `orHv5d/orHv90d`, `clsHvXern20d_ratioTo50dAvg`):** C1 = `hv_5d / hv_60d` (hv_5d close-to-close from `bars_c`, hv_60d from `uf_c`) in the bottom quintile of the name's trailing-252-day distribution AND `hv_20d` < trailing-50-day mean of `hv_20d`. C2 (Simpler-native comparison arm) = Bollinger(20, 2σ) width ÷ Keltner(20, 1.5×ATR) width from `bars_c` in the bottom quintile of its trailing-252-day distribution — the TTM squeeze measured as a ratio rather than a flag.

**Cheap (replaces `orFcst20d/exErnIv30d`):** K1 (pure-HV, the §4 control promoted to a primary arm because no ORATS forecast exists in the lake) = F / `atm_iv_30d` in the top cross-sectional quintile that day, with the horizon-matched, implied-free forecast F = 0.30·hv_10d + 0.35·hv_20d + 0.20·hv_60d + 0.15·hv_252d (hv_10d, hv_252d from `bars_c`; weights fixed here, Natenberg Ch.14 pattern for a 10–20-day horizon; not to be tuned). K2 = `iv_rv_gap_30d` in the bottom cross-sectional quintile (the lake's own implied-minus-realized gap; realized window per the derivation, treated as an ORATS-style construct and reported beside K1).

**Features (§3, ≤ 8, priors unchanged where the mapping is direct):** hv_5d/hv_60d (−), F/atm_iv_30d (+), rolling-252-day percentile of `skew_30d` (+), `term_slope_30_90` (−; lake analogue of `contango`), `iv_pctile_1y` (−), `vol_of_vol_30d` (no prior), `sd_exceed_5d` (−; SD at `atm_iv_30d`), `halflife_dev` (−). Dropped: `cVolu/avgOptVolu20d`, `pct_52w_range`, S2 gamma label (S2 not yet run; `net_gamma_oi` is OI-only and contains overflow garbage — nulled where |x| ≥ 1e6, used only as a split once S2 validates it).

**Outcomes (§4):** (a) realized 10-day close-to-close vol after the event (from `bars_c`, annualized √252) ÷ `atm_iv_30d` at event; (b) |10-day return| / (`atm_iv_30d`·√(10/252)); (c) MFE/MAE in ATR-14 over 10 bars. Controls unchanged (non-event universe, coil-only, cheap-only per arm).

**Windows (§8):** training **2016-07 → 2021-12**; validation 2022-01 → 2024-12 (embargo 20 days); final holdout 2025-01 → 2026-06 opened once. The 2007–2016 span of `iv_surface` is reserved for a later vol-only extension (outcome (a) via `iv_rv_gap`-implied realized) and is not part of this registration.

**Trial ledger (≤ 12):** joint arms C{1,2} × K{1,2} = 4; per-arm coil-only and cheap-only controls are not trials; quintile edges fixed on training block; no threshold search. Any change after the first outcome table is a trial-consuming amendment per the template.

**Amendment 1a (2026-09-02, pre-data):** `event_kink_days` is non-null on 25% of ticker-days with a median implied move of 4% — it flags any term-structure kink, not earnings. Exclusion rule fixed as: kink inside `H + 5` days AND `implied_event_move` ≥ 3%. The OptionsRR earnings table is not in the lake; this is the only available proxy and is disclosed as such.
