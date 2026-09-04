# S2 — Results (append-only)

## Run 1 — 2026-09-03 · proxy built 2007-01 → 2026-06 · ledger #1–#3
**Build.** Per-strike gamma×OI aggregates for SPX, SPXW, SPY, QQQ, NDX, IWM, XSP from the transcoded strikes lake via Athena (`quant_brain.s2_gex_strikes`, 6.78M strike-days), spot = delta-0.5 forward interpolated from the front expiry ≥ 5 DTE (SPY check vs bars close: median +0.03%, 5–95% −0.27%/+0.36%), and — the piece that matters — a **re-priced gamma profile**: for every day, dealer net gamma Σ sign·OI·Γ_BS(S; K, σ_mid, T) evaluated on a ±10% spot grid in 1% steps (expiries ≤ 90 DTE, `quant_brain.s2_gamma_profile`). Zero Gamma = the grid crossing nearest spot; regime = sign of net gamma at spot; SPX complex = SPX + SPXW. Code `code/s2_gex.py` + the inline profile script; table `data/s2_gamma_regime.parquet` (8 tickers, 2007→2026-06), CSV for the SPX complex.

**A first version using the static cumulative-OI crossing was wrong** (it puts Zero Gamma above spot 85% of the time because put OI dominates low strikes) and is retired; only the re-priced profile is used. OptionsRR's `orats_gex_real` (totals only, no Zero Gamma) is superseded.

### Part (A) — agreement with SpotGamma: DEFERRED
The only SpotGamma-derived ground truth on hand (274 ticker-days of Call/Put Wall, gamma_flip, net_gex for 117 single names from the Squeeze Intel archive, 2026-07-27 → 08-25, plus the SPX levels of 2026-08-25) falls entirely **after** the lake's last strikes date (2026-06-24; the ORATS SMV mirror also stops there, ingested 2026-07-06). Part (A) runs as soon as `hist/strikes` for 2026-07-27 → 08-25 is pulled for those 117 names (operator's ORATS token, CLI on the Mac) — about 2,600 single-day requests.

### Part (A′) — internal validity of the proxy (not pre-registered as a hurdle; reported as evidence)
SPX-complex label, SPY bars, 2016-07 → 2026-06 (2,434 days; P(positive) = 0.63; P(neg→neg) = 0.85, P(pos→pos) = 0.89; median run 3 days negative / 4 positive):

| regime | days | next-day \|return\| (bp) | P(\|return\| > 1%) | realized 5-day vol | realized/implied (5-day) | next-day move in implied-SD units |
|---|---|---|---|---|---|---|
| negative | 889 | 82 | 42.5% | 16.4% | 0.92 | 0.73 |
| positive | 1,545 | 36 | 12.9% | 8.7% | 0.70 | 0.48 |

Monotone in distance to Zero Gamma (>2% below: 108 bp; >0.5% above: 34 bp). **The label is not just the VIX level:** within every SPY implied-vol quintile but the lowest, negative-gamma days realize more per unit of implied (q3 0.68 vs 0.51, q4 0.79 vs 0.51, q5 0.78 vs 0.57 implied SDs). Episodes: Feb 2018 91% negative, Dec 2018 100%, Feb–Apr 2020 92%, Jan 2022 86%, Aug 2024 100%, Apr 2025 100%; 2008 was positive on 7% of days, 2017 on 82%. NDX/QQQ and SPY-alone labels behave the same way. **Verdict: the rebuilt proxy carries the information the dealer-gamma regime is supposed to carry, 19 years deep.**

### Part (B) — squeeze fires below vs above Zero Gamma: NOT MET, sign reversed
S1b fires (F1, F2) × SPX-complex regime, 2016-07 → 2024-12 (train + valid), triple barrier +1.5/−1 ATR:

| arm | side | n neg / pos | P(target first) neg | pos | diff (pp) | 95% CI | adj. 10-day neg / pos (bp) |
|---|---|---|---|---|---|---|---|
| F1 | bull | 3,701 / 14,623 | 0.382 | 0.390 | −0.8 | [−1.6, +4.1] | −25 / −1 |
| F1 | bear | 7,193 / 6,926 | 0.338 | 0.350 | −1.2 | [−4.7, +0.5] | −2 / +8 |
| F1 | all | 10,894 / 21,549 | 0.353 | 0.378 | **−2.5** | **[−4.4, −0.6]** | −10 / +2 |
| F2 | all | 8,412 / 17,178 | 0.351 | 0.375 | −2.5 | [−4.9, −1.0] | −15 / +4 |

The pre-registered claim (fires below Zero Gamma travel further) is false; fires in negative gamma do slightly *worse* in their own direction. MFE is the same (1.37 vs 1.44 ATR).

### Exploratory (ledger #3, no claim; to be pre-registered in S4) — momentum continuation by regime
On all 2.2M universe-days, following the TTM-histogram direction earns an adjusted 10-day median of **+6.4 bp in positive gamma vs −7.3 bp in negative gamma** (difference −16 bp, day-block CI [−21, −10]); with |momentum| ≥ 1 ATR: +9.2 vs −9.4; with the 8/13/21 stack aligned: +8.4 vs −11.3. The sign of the difference is negative in **9 of 9 years**. On SPY itself: following the prior 5-day move over the next 5 days returns +12 bp with 56% continuation in positive gamma and **−28 bp with 44% continuation in negative gamma**; next-day continuation 50% vs 48%. At the daily-and-longer horizon the market **mean-reverts in negative gamma and trends gently in positive gamma** — the opposite of the vendor narrative ("negative gamma = trending, positive = pinned"), which describes intraday hedging flow and is untested here (S6, minute bars).

## Reading
1. The desk now has a **19-year daily dealer-gamma regime label** for the SPX complex, SPY, QQQ/NDX, IWM that reproduces every known negative-gamma episode and separates realized-from-implied within vol buckets. This is the first regime axis with measured content; it goes into S4 as-is.
2. **For premium selling** the base rate is stark: 5-day realized/implied 0.70 in positive gamma vs 0.92 in negative — short-premium structures (iron condors, credit spreads, flies) belong in positive gamma; in negative gamma the edge is roughly gone and the tails are 3× more frequent (P(|r| > 1%) 42% vs 13%).
3. **For direction** at the swing horizon: momentum-following (which every Simpler continuation system is) has a small positive expectancy in positive gamma and a negative one in negative gamma; reversal/fade systems are the negative-gamma tools. The squeeze fire itself remains edgeless in both regimes (S1b); the regime decides *which kind* of trade, not whether the fire is good.
4. The exact SpotGamma agreement (part A) is still unmeasured; the proxy is OI-based end-of-day, SpotGamma's is a positioning model with intraday updates. Treat the two as complements until (A) runs.

## Disposition
- (A): deferred, operator action needed (strikes for 2026-07-27 → 08-25).
- ~~(B) as registered: **falsified** → CEMETERY.~~ **Withdrawn 2026-09-04 (HYPOTHESIS Amendment 2): run 2 used S1b's fire column, which was the red→black downgrade — untested, not falsified; re-run as (B)-v2, Run 4 below.**
- (A′) and the exploratory continuation finding: recorded as measured evidence in `docs/REGIME_PLAYBOOK.md` §9 and §11 inputs; S4 pre-registration to test the continuation-by-regime rule properly (walk-forward, detrended, per-system).

## Note — 2026-09-03 · part (A) parked
Operator decision: no further ORATS data until the system proves it works. Part (A) cannot be run inside the data window (the SpotGamma-derived ground truth starts 2026-07-27; the strikes end 2026-06-24) and is parked, not falsified. The proxy's standing rests on (A′) — the internal-validity evidence above — and it is used in S4 as a *measured* label with that caveat written next to it. The Squeeze Intel archive now holds 26 issues (2026-07-27 → 09-02); the part-(A) test is pre-registered and runs unchanged the day post-June strikes exist. Nothing else in S1/S1b/S2/S4 is affected: all of it lies inside the frozen window.

## Run 4 — 2026-09-04 · Part (B)-v2 on the taught fire (S1b-v2 events) · ledger #4 · **NOT MET, sign reversed again**
Run 2 is void (HYPOTHESIS Amendment 2: it used S1b's fire column, which was the red→black downgrade). Re-run on `s1b2_events` (`19f8396a08364b30`, gate 2b-2 passed as a precision check with scope) × `SPX_CPLX` regime, 2016-07 → 2024-12, triple barrier +1.5/−1 ATR, primary arm F3 = ideal squeeze in the run. Reconciliation: F1 n = 48,646 here vs 49,894 F1 events in S1b-v2 (train + valid) — 1,248 events dropped, of which only the 9 zero-regime days are disclosed above — the remainder (presumably fire dates with no `SPX_CPLX` label) is **unreconciled** and should be counted from the two parquet files, with the dropped cohort's outcome distribution beside it (audit lens D, 2026-09-04):

| arm | side | n neg / pos | P(target first) neg | pos | diff (pp) | 95% CI | years neg > pos | adj. 10-day neg / pos (bp) | raw 10-day neg / pos (bp) |
|---|---|---|---|---|---|---|---|---|---|
| **F3 ideal** | bull | 2,582 / 14,834 | 0.372 | 0.374 | −0.2 | [−4.9, +3.1] | 6/9 | −24 / +5 | +31 / +38 |
| **F3 ideal** | bear | 6,565 / 5,407 | 0.295 | 0.338 | −4.3 | [−5.8, +2.9] | 2/9 | −8 / +11 | **−104** / −21 |
| **F3 ideal** | all | 9,147 / 20,241 | **0.317** | **0.365** | **−4.8** | [−5.4, +0.5] | 1/9 | −12 / +6 | −64 / +23 |
| F1 | all | 16,022 / 32,624 | 0.324 | 0.365 | −4.1 | [−5.0, +0.5] | 1/9 | −10 / +3 | −51 / +20 |
| F2 | all | 14,829 / 28,855 | 0.325 | 0.365 | −4.1 | [−5.4, +0.2] | 1/9 | −11 / +5 | −50 / +27 |

**Hurdle (+8 pp, CI excluding 0, ≥ 6/9 years): NOT MET.** The difference has the wrong sign in every arm and in 8 of 9 years for the pooled ideal fire. Fires below Zero Gamma reach the +1.5 ATR target *less* often (0.32 vs 0.37) and the bear side is the tell: a bear ideal fire in negative gamma returns **−104 bp raw over 10 days in its own direction** — the market rallies through the short. This is the daily-horizon mean reversion of negative gamma measured in the exploratory run, now on the taught event.

**Reading.** Unchanged from Run 2, and now on the right event: the squeeze fire is edgeless in both regimes; the regime decides the *kind* of trade (fade in negative gamma, gentle continuation in positive), not whether the fire is good. The ideal filter does not rescue it in either regime. Claim (B) → CEMETERY.
