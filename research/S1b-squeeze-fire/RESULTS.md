# S1b — Results (append-only)

> **2026-09-04 relabel (Amendment 2):** every number below is measured on the **red→black tier-downgrade bar**, not on the squeeze fire — S1b's code fired when BB left the 1.5×KC, which under the operator's ruling is the squeeze loosening, not ending. The base rates stand under that name. The fire itself is measured in `research/S1b-v2-squeeze-fire-taught/RESULTS.md` (same answer: no directional edge).

## Runs 1–2 — 2026-09-03 · train 2016-07→2021-12 and validation 2022-01→2024-12 · ledger #1, #2
**Data.** Same panel as S1 (`c6cc09a0330afd5a`), code `3f95b887d2bd3c23`. 77,143 raw daily fires (BB 20/2σ re-exiting KC 20/1.5 ATR after ≥ 3 squeeze bars) on 1,975 names; after the `liquid_chain` universe, earnings proxy, momentum ≠ 0 and 20-day lockout: **21,913 F1 events in training (12,484 bull / 9,118 bear), 11,243 in validation**. Direction = sign of the TTM momentum histogram at the fire bar; entry next open; returns market-adjusted by subtracting the same-day universe median.

| block | arm | n | adj. 10-day median (bp) | 95% CI (day-block) | years > 0 | adj. 20-day (bp) | CI | P(+1.5 ATR first) | P(−1 ATR first) | expectancy (ATR) |
|---|---|---|---|---|---|---|---|---|---|---|
| train | F1 all | 21,913 | −4.6 | [−19, +5] | 2/6 | −1.9 | [−18, +18] | 0.363 | 0.563 | +0.00 |
| train | F1 bull | 12,484 | −7.3 | [−26, −1] | 0/6 | −6.5 | [−30, +17] | 0.386 | 0.539 | +0.06 |
| train | F1 bear | 9,118 | −1.7 | [−18, +18] | 3/6 | +5.7 | [−6, +42] | 0.332 | 0.596 | −0.08 |
| train | F2 (stack agrees) | 17,417 | −5.8 | [−20, +4] | 2/6 | +0.7 | [−18, +24] | 0.361 | 0.565 | −0.00 |
| train | F3 (squeeze ≥ 6 bars) | 15,194 | −10.2 | [−23, +3] | 0/6 | −5.5 | [−13, +26] | 0.356 | 0.572 | −0.02 |
| train | control: any day, momentum direction | 1,418,726 | +2.7 | [0, +10] | 4/6 | −0.8 | [−5, +13] | 0.364 | 0.563 | +0.00 |
| valid | F1 all | 11,243 | +2.6 | [−16, +15] | 1/3 | +24.6 | [−24, +29] | 0.379 | 0.558 | +0.03 |
| valid | F2 | 8,513 | +10.1 | [−23, +24] | 1/3 | +16.9 | [−30, +30] | 0.379 | 0.555 | +0.03 |
| valid | F3 | 7,494 | +8.9 | [−26, +16] | 2/3 | +23.8 | [−43, +32] | 0.376 | 0.560 | +0.02 |
| valid | control: any day, momentum direction | 807,112 | 0.0 | [−6, +8] | 2/3 | +5.8 | [−9, +18] | 0.376 | 0.560 | +0.02 |

Return in expected-move units (raw directional 10-day return ÷ IV·√(10/252)): F1 0.007 (train) / 0.033 (valid) vs the 0.10 floor; the unconditional bull-day control is 0.104 / 0.016.

**Hurdle (§5): NOT MET — in either block, by every arm.** No arm's 10-day CI excludes zero on the positive side (F1 bull in training excludes zero on the *negative* side); no arm reaches 70% positive years; the triple-barrier P(target first) is 0.36–0.38 against a 0.45 hurdle and is **identical to the unconditional control (0.364 / 0.376)**; the effect size is a few basis points against a ~500 bp expected 10-day move.

**Feature priors (§3), pooled 2016-07→2024-12, n = 33,125 F1 events, Spearman with the adjusted 10-day return:** sqz_len −0.010, |momentum|/ATR −0.004, bbkc +0.004, iv_pctile_1y −0.022, term slope +0.011, hv_20d/hv_60d +0.013, breadth +0.009. Nothing above |0.03|. Squeeze length does not matter; "index-squeeze days" (≥ 3% of the universe firing, 7,904 events) return +2 bp vs +4 bp on quiet days. The ETF/index subset (507 fires on SPY, QQQ, IWM, sectors, GLD, TLT) shows +1 bp and P(target first) 0.34.

**Per year (F1, adj. medians, bp):** 2016 +0/−13 · 2017 +4/−3 · 2018 −8/+26 · 2019 −15/−27 · 2020 −1/+28 · 2021 −9/−11 · 2022 −4/+45 · 2023 +15/+31 · 2024 −4/−2 (10-day / 20-day). Noise around zero in every year, including 2020.

## Reading
1. ~~**The daily TTM squeeze fire, taken in the histogram direction, has no directional edge over entering any day in the histogram direction.**~~ *(Amendment 2, 2026-09-04: the event measured here is the red→black tier-downgrade bar, not the fire; read "downgrade bar" for "fire" throughout this section — the base rates stand under that name.)* Hit rates, expectancy and adjusted returns of the fire are statistically indistinguishable from the unconditional control in both blocks; before costs the expectancy is zero, so after spreads it is negative. This is the most-taught Simpler entry (Squeeze Ultra, Big 3, Quick Hits legacy), tested on ~1,100 liquid names a day over 8½ years at the exact "3+ red dots then fire" rule.
2. **The "ideal" stack filter and the "long squeeze" preference add nothing** (F2 ≈ F1; F3 slightly worse in training, no better in validation). The Squeeze Ultra ideal filter is decoration in directional terms at this horizon. (Caveat: F2 approximates the stack condition but not the exact tier-2 nesting — BB inside 1.5× KC but outside 1.0× — which S1c may test; the priors from this run say it will not matter.)
3. **Together with S1:** the squeeze *state* does not predict vol expansion (S1) and the squeeze *fire* does not predict direction (S1b). What is left of the squeeze as a research object is (a) timing *within* a regime that supplies direction from elsewhere — dealer gamma, term structure, flow — and (b) intraday behaviour, which daily bars cannot see. That is S2 → S4 territory, and it is consistent with the operator's own diagnosis that the problem is the regime, not the trigger.
4. **What survives for the desk, as base rates:** a bull-momentum entry on any day in 2016–2021 returned ≈ +48 bp raw over 10 days (drift); a bear-momentum entry ≈ −61 bp raw (i.e. shorts lost ≈ 60 bp to drift); with the +1.5/−1 ATR barrier the loss side is hit 56% of the time regardless of setup — the taught 1.5 ATR first-target with a 1 ATR stop is a ~36/56 proposition on any entry, which S3 must price properly against the 2.9× trail.

## Disposition
- ~~Claim §1: **falsified on training, confirmed on validation.** → `research/CEMETERY.md`.~~ **Amendment 2 (2026-09-04): claim §1 withdrawn from the CEMETERY as UNTESTED — the event was the red→black downgrade; these numbers are the downgrade bar's base rate. Successor `research/S1b-v2-squeeze-fire-taught/`.**
- Not tested (would be new registrations): exact tier-2 nesting (1.0/1.5 KC) — now sized at **9,752 type-3-only releases, 0.54/name-yr** (HYPOTHESIS.md Amendment 1); weekly/daily multi-timeframe confluence (the "triple squeeze"); intraday fires (needs the minute lake); fires conditioned on the S2 gamma regime — the last is still the only one with a prior worth spending a trial on.
- **Encoding fidelity (Amendment 1, 2026-09-04, no outcomes touched):** the 77,143 fires are a **100.0%-contained strict subset** of the ThinkScript multi-tier semantics (96,653 events); the 20.2% difference is entirely the type-3→2 tier downgrade, which is not a release. Rate 4.29/name-yr raw, 3.2–3.6/name-yr as post-lockout F1, against the OptionsRR audit's 2.7/name-yr taught-semantics benchmark. ~~The audit's F01 defect (an encoded term firing at ~2% of the taught count) is **not present here**, so this null adjudicates the squeeze fire *as taught*.~~ **Struck by Amendment 2: the defect is present at the same magnitude (1.67% of true fires captured vs the audit's 1.92%); this null adjudicates the downgrade bar, not the fire.**
- Holdout 2025-01→2026-06 untouched.
