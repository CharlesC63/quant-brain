# S14 — Triggers without Simpler: twelve library-named OHLCV and event triggers over the universe, one pipeline, one counted batch
Status: **RUN 2026-09-07 — A1 on train: no rule passes with the batch deflation (best: post-earnings drift held 21 bars, +51.1 bp, p 0.254, DSR 0.00; the short side carries every positive series); CEMETERY; A2 not run — see RESULTS.md** · Registered: 2026-09-07 · Owner: operator · Trial budget: **12 rules × train = 12 trials, + validation for survivors** · Family: **directional batch** (14 at registration → 26 after A1; the DSR deflates at the family's running N) · Plain name: **triggers without Simpler**

## 0. Why this study exists
The operator (2026-09-07), after the fourteen Simpler-taught rules failed as a counted batch: *"Forgetting Simpler Trading, can we create any trigger?"* The library names triggers outside the Simpler material with numbers attached: Chan's stock buy-on-gap (APR 8.7%, Sharpe 1.5 on S&P 500 names) and one-day cross-sectional reversal (Khandani–Lo, APR 13.7%, Sharpe 1.3 gross; **0.25 after costs in Chan's own re-run**), post-earnings-announcement drift, Kaufman's Donchian 20/40 breakout, the OHLCV playbook's internal bar strength, gap-fill rates by gap size, NR7 contraction, the 12-1 cross-sectional momentum decile, vol-scaled time-series momentum on futures/ETFs, and the S&P overnight drift (≈ 2.6%/yr). None was proposed by looking at this lake's outcomes. Same pipeline as S13, same count.

**Prior, stated.** Fama: daily and weekly returns are predictable from past returns "on a statistical basis" but the tests are joint with the model; Chan's after-cost re-run of the reversal strategy fell from 4.47 to 0.25 Sharpe; the OHLCV playbook itself says raw OHLCV alpha "is hard and decaying". The record's own finding is mean reversion against the universe after momentum signals at the daily horizon, so the reversal-family rules (T1, T2, T3, T4a, T9) carry the only positive prior; the momentum rules (T6, T7, T8, T4b) the negative one.

## 1. Claim
At least one of the twelve rules below, run over the per-date universe (or its declared instrument set) with the declared fill and exit, earns a positive market-adjusted return per bet on train with the 95% interval excluding zero under all three cluster units at the 5 bp rung, survives BHY across the batch and the best-of-batch null, deflates to DSR ≥ 0.95 at the directional family's N, and keeps its sign on validation.

## 2. Event definitions — `code/s14_triggers.py` (rule registry; `test-spec` with a negative case per family)
Inputs: `lake/features/features_daily.parquet` (split-adjusted bars, the per-bar entry-model columns, ATR14), the panel's raw close for the universe test, `lake/s11/s11_events.parquet` (announcement dates recovered from the IV kink, S11 §2: 61,735 events, 3.41 per name-year, LULU/TSLA 2018 hit exactly), `lake/macro/macro_daily.parquet` (VIX for the descriptive split). Per-date universe, earnings exclusion **except** for T5 (whose event is the announcement), 20-bar lockout per name per rule (T2, T7, T8: one entry per name per rebalance date instead). Fill at the next open unless stated. σ₉₀ = the 90-day standard deviation of close-to-close log returns; σ₉₀ᶜᵒ the same of close-to-open.

| # | Rule (plain) | Signal / fill | Side | Exit (declared) | Source |
|---|---|---|---|---|---|
| T1 | **Buy on gap** | open_{t+1} < low_t − 1·σ₉₀ ∧ open_{t+1} > MA20(close)_t; buy at that open | long | **E0** the same day's close; E1 | Chan 2013 ch.4 [p.66] (rules 1–2) |
| T2 | **One-day cross-sectional reversal** | at close t, rank r_t (close-to-close, detrended by the day's median) across the universe: bottom decile → long, top decile → short; enter at open t+1 | both | E0 close t+1; **E5** close t+5 | Chan 2013 ch.4 (Khandani–Lo, eq. 4.1); Chan QT Ex 3.7 |
| T3 | **Internal bar strength** | IBS_t = (close − low)/(high − low) < 0.2 → long; > 0.8 → short; next open | both | E0; E1 | OHLCV playbook C1.13 (Alvarez) |
| T4a | **Small gap fade** | \|open_{t+1} − close_t\| < 0.3·ATR14 ∧ gap ≠ 0: fade the gap at the open | both (contrarian) | E0 | playbook C1.12 (77.8% fill rate < 0.3 ATR) |
| T4b | **Large gap trend** | \|gap\| > 1.2·ATR14: follow the gap at the open | both | E0; E1 | playbook C1.12 (8.2% fill rate > 1.2 ATR) |
| T5 | **Post-earnings drift** | first bar after a recovered announcement: \|close-to-open return\| ≥ 0.5·σ₉₀ᶜᵒ → follow the gap's sign at that open | both | E0; E1; **E21** time only, 21 bars | Chan 2013 ch.7 (PEAD rule) |
| T6 | **Donchian 40-day breakout** | high_t > max(high, 40)_{t−1} → long; low_t < min(low, 40)_{t−1} → short; next open | both | E2; E4 | Kaufman TSAM ch.8 [p.373] |
| T7 | **12-1 cross-sectional momentum** | first trading day of each month: rank the 252-day return skipping the last 21 days; top decile long, bottom decile short; enter at the open | both | **E21** | playbook C1.4 (Jegadeesh–Titman); Fama §III |
| T8 | **Time-series momentum on ETFs** | first trading day of each month, on the 19 ETFs of the macro page (SPY, QQQ, IWM, TLT, IEF, UUP, HYG, GLD, the nine sector SPDRs, RSP, DIA): sign of the 252-day return; equal bets (the vol scaling of C1.2 is reported, not applied) | both | E21 | playbook C1.1–C1.2 (Moskowitz–Ooi–Pedersen) |
| T9 | **NR7 expansion** | range_t = min of the last 7 ranges → next bar's first close beyond the NR7 bar's high/low sets the side; enter at the following open | both | E1; E4 | playbook C1.14 |
| T10 | **Index overnight drift** | SPY, QQQ, IWM: buy at every close, sell at the next open | long | **EO** next open | playbook C1.9 (NY Fed) |
| T11 | **Chan's VIX-conditioned gap** | T1 only when the prior day's VIX > 35 | long | E0 | Chan 2013 ch.8 [p.125] (APR 17.2%, Sharpe 1.4) |

Exits: E0 = the close of the entry bar; EO = the next open; E5 / E21 = the close after 5 / 21 bars, no stop; E1 = the +1.5/−1 ATR barrier over 10 bars; E2 / E4 = the S12 engine's stop-only / inflection cells (2.0, 40). Every exit listed for a rule is reported; none is searched.

## 3–4. Outcomes
As S13 §4 (adjusted return per bet at 0 / **5** / 10 bp per side + $0.01/share; three cluster units; per side; years; PROM; bets/yr; E1's P(target) vs 0.35). For the one-day rules the cost rung is decisive by construction and is stated as such. Descriptive splits by VIX bucket.

## 5. Method, arms and hurdle
As S13 §5: A1 the batch on train (12 trials); **H1** per rule-exit (interval excludes zero under all three units at 5 bp; ≥ 70% of years; both sides positive or single-sided as declared; month-clustered t ≥ 3 floor), BHY q 0.05 across the rule-exit tests, the best-of-batch null (shared sign flips, 500 draws), **DSR ≥ 0.95 at N = 26** (the directional family's running count after this batch: 14 + 12; the trial-Sharpe variance pooled from both batches' best-per-rule Sharpes); A2 validation frozen for survivors. Stopping rule: the batch is final. **Reachability:** at N = 26, E[max] ≈ 2.0 trial-SDs → MinBTL ≈ 4.1 years at SR 1; train clears.

## 6. Data & code
Feature table `0e71599facfe1f38`; S11 events; macro table; `code/s14_triggers.py` (imports `s13_assembly.py` and `s12_exits.py`; adds the E0/EO/E5/E21 evaluators and the cross-sectional rank rules; `test-spec` with negatives: a gap inside 1σ must not trigger T1, an IBS of 0.5 nothing, an NR7 bar with no close beyond its range nothing, a non-first-of-month day nothing for T7/T8; refuses without `--i-have-a-ledger-row`; holdout refused). Hashes in the ledger rows.

## 7. What would kill it
1. No rule passes → the library's non-Simpler daily triggers have no edge on this universe at the desk's cost rung; CEMETERY with the count.
2. One-day rules positive at mid and dead at 5 bp → Chan's own after-cost finding, reproduced; not a strategy.
3. A survivor fails validation. 4. A survivor confined to one regime (reported). 5. T5 depends on the kink-recovered dates; a date error would dilute, not create, an effect.

## 8. Blocks and holdout
As S13 §8.

## 9. Checklist
As S13 §9; **(m)** zero free parameters (every threshold is the source's); **(n)** the reversal rules are mean-reversion entries and carry no stop (E0/E5 exits only), per Chan; the momentum rules carry the stop/reversal exits.

## Amendment 1 — 2026-09-07, before any outcome was computed (not trial-consuming)
The §2 table lists twelve rows (T4 in two forms); the registration's header said eleven. Corrected to **twelve trials** and the family N to **26** throughout, before the ledger rows were written and before any outcome was read. T1/T4/T5/T11 are 'signal-at-open' rules: the entry bar is the bar that shows the gap and the fill is its open (the signal needs only the prior close/low and the opening print). T2's rank uses the day's detrended close-to-close return; T7's the 252-day return skipping 21 days, ranked on the last trading day of the month and filled at the first trading day's open. Exits E0/EO/E5/E21 are detrended by the universe median open-to-close (E0), close-to-open (EO) and close-to-close (E5/E21) returns over the same span.

**Note of 2026-09-07 (late).** §2 row T5 says "first bar after a recovered announcement"; the code used `lake/s11/s11_events.parquet` column `E`, which is the option expiry, not `dstar`, the announcement day. What T5 measured is stated in RESULTS (note of the same date); the corrected event is S15.
