# S1 — Results (append-only)

## Run 1 — 2026-09-02 · training block 2016-07 → 2021-12 · trial ledger #1
**Data.** 703 lake via Athena (`quant_brain.ivs_c ⋈ uf_c ⋈ bars_c`), panel `c6cc09a0330afd5a`, code `04a9f5b10233a255` (`code/s1_pipeline.py`), event table 4,528,291 ticker-days, 1,975 names, universe = `liquid_chain` evaluated per day (≈1,020–1,230 names/day), earnings proxy exclusion 8.2% of universe-days (Amendment 1a).
**Arms.** C1 = hv_5d/hv_60d bottom trailing-252 quintile ∧ hv_20d below its 50-day mean; C2 = BB(20,2σ)/KC(20,1.5 ATR) width ratio bottom trailing-252 quintile (the TTM squeeze as a ratio); K1 = pure-HV horizon-matched forecast ÷ atm_iv_30d top cross-sectional quintile; K2 = iv_rv_gap_30d bottom cross-sectional quintile. Joint event = first day both true, 20-day lockout. Outcome (a) = realized 10-day vol after the event ÷ atm_iv_30d at the event.

| arm | events | median (a) | vs coil-only | 95% CI (day-block) | vs cheap-only | 95% CI | years ratio > 1 (coil / cheap) |
|---|---|---|---|---|---|---|---|
| C1×K1 | 5,276 | 0.879 | ×1.079 | [1.051, 1.108] | ×1.035 | [1.007, 1.060] | 4/5 · 3/5 |
| C1×K2 | 5,999 | 0.866 | ×1.058 | [1.032, 1.086] | ×1.012 | [0.986, 1.033] | 5/5 · 3/6 |
| C2×K1 | 8,835 | 0.884 | ×1.058 | [1.040, 1.080] | ×1.039 | [1.018, 1.061] | 5/5 · 4/5 |
| C2×K2 | 9,212 | 0.869 | ×1.047 | [1.031, 1.062] | ×1.027 | [1.011, 1.047] | 5/5 · 4/6 |
| universe | 1,407,600 | 0.835 | — | [0.801, 0.847] | — | — | — |

Outcome (b) |10-day return| / (IV·√(10/252)): joint arms 0.58–0.65 vs universe 0.59 (a normal with realized = implied gives 0.67). Outcome (c) MFE/MAE in ATR-14: joint 1.35–1.45 / 1.17–1.29 vs coil-only 1.60 / 1.45 — coiled names without the cheap leg travel *further* in ATR units than the joint set.

**Hurdle (§5): NOT MET.** Required ≥ 1.10 × both controls with CI excluding 1.0 and ≥ 70% of years. Observed: +4.7% to +7.9% over coil-only (CIs exclude 1.0), +1.2% to +3.9% over cheap-only (CI excludes 1.0 for the K1 arms only). The effect is real and small; it fails on magnitude, not on sign.

**Feature priors inside C2×K1 events (Spearman with outcome (a), n = 8,835):** coil_ratio **+0.072** (prior was −), sd_exceed_5d **+0.066** (prior −), skew_pct +0.052 (prior +), cheap_k1 +0.047 (prior +), iv_pctile_1y +0.017, term_slope −0.005, vol_of_vol −0.006, halflife_dev −0.001. The two coil measures carry the *opposite* sign to the pre-registered prior: within events, the tighter the coil, the lower the subsequent realized/implied. Chan's half-life carries nothing at this horizon.

**Splits.** Term-structure sign (contango analogue): joint medians 0.877/0.882 (K1) and 0.865/0.867 (K2) for positive/negative slope — no regime dependence at this horizon. Per year (C2×K1 vs universe): 2017 0.83/0.78, 2018 0.93/0.91, 2019 0.86/0.82, 2020 0.89/0.86, 2021 0.90/0.83 — the joint set sits above the universe in every year and below 1.0 in every year.

## Run 2 — 2026-09-02 · validation block 2022-01 → 2024-12 · trial ledger #2 (pre-registered confirmation, nothing selected)
| arm | events | median (a) | coil-only | cheap-only | universe |
|---|---|---|---|---|---|
| C1×K1 | 3,392 | 0.936 | 0.874 | 0.911 | 0.882 |
| C1×K2 | 3,905 | 0.935 | 0.874 | 0.905 | 0.882 |
| C2×K1 | 5,698 | 0.940 | 0.869 | 0.907 | 0.882 |
| C2×K2 | 5,571 | 0.931 | 0.871 | 0.903 | 0.882 |

Same ordering, same magnitude (+7–8% over coil-only, +3% over cheap-only, +6–7% over the universe), every median still below 1.0. Day-block CIs of the joint arms [0.90, 0.97] do not reach 1.0. Hurdle still not met. Holdout (2025-01 →) remains closed.

## Reading
1. **The variance risk premium dominates everything here.** Across 2.2 million universe-days, 10-day realized vol runs at 0.83–0.88 of 30-day implied at the median. The most compressed *and* cheapest-implied quintile intersection still realizes at 0.87–0.94 of implied. There is no "cheap vol" cell in this two-condition grid where the median long-premium position is bought below subsequent realized. This is Natenberg's index-market bias measured on 1,000 single names [natenberg-part4 p.335–338] and Aronson's base-rate warning applied to the squeeze.
2. **Compression does not predict expansion at 10 days in vol units — it predicts the opposite, weakly.** Both coil measures have positive rank correlation with the outcome inside events (tighter → less expansion), and coil-only names realize *less* of implied (0.83) than the universe (0.835). Vol clustering (low realized persists) outweighs the "coiled spring". The Simpler premise that a squeeze is a *volatility* setup is not supported at this horizon; the C2 ratio (the squeeze itself) behaves like C1.
3. **What the joint condition does buy** is a 4–8% higher realized/implied ratio than coil-only and 1–4% higher than cheap-only, stable across two blocks. That is an edge for a *vol-selling* book's risk (these are the names where short premium is thinnest), not a long-vol signal. For a directional trader it says: on a cheap+coiled name, the expected 10-day range is ~0.6 of the implied-vol expected move, and the MFE (≈1.4 ATR) is *smaller* than on a merely coiled name (≈1.6 ATR).
4. **Not tested here:** the *direction* of the move (outcome (b) is unsigned by design), the 20–40-day horizon, the squeeze *fire* (first bar out) rather than the squeeze state, and an ORATS `orFcst`-based cheap leg (not in the lake). S3 (exits) and the phase axis of S4 remain the right places for the directional and fire-timing questions.

## Disposition
- Claim §1 as pre-registered (≥ 10% over both controls): **falsified on the training block, confirmed falsified on validation.** → `research/CEMETERY.md`.
- Surviving, unregistered observation for the desk (a base rate, not a signal): "cheap + coiled" is the least-overpriced quintile of implied vol, still overpriced; recorded in `docs/REGIME_PLAYBOOK.md` §9 measured-evidence line.
- Follow-ups to register separately (each a new hypothesis file, not an amendment): (i) horizon 20/40 days; (ii) squeeze *fire* event with directional outcome scored on detrended returns; (iii) K1 against a forecast that excludes the last 5 days (to remove the mechanical overlap between hv_5d in the coil and hv_10d in the forecast).


## Caveat — 2026-09-06 · universe survivorship (audit finding; no number changed)
The study's universe is the top-1,500 chains ranked by strikes row count over the whole 2016–2026 span (`strikes_rank_2016_2026.parquet`), then filtered per date by price and dollar volume. The span-wide rank is a look-ahead that favours names which stayed active, and it biases *long-biased raw* returns upward. The numbers above are detrended, market-adjusted or long–short, so no verdict changes; the caveat is recorded here because the results section is where a reader looks. New registrations rank per date (template (g), 2026-09-06).
