# S1 — Surface-state compression: the ORATS-native squeeze
Status: PRE-REGISTERED · Registered: 2026-08-27 · Owner: operator · Trial budget: ≤ 12 variants (placeholder — operator sets)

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
