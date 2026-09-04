# S1b-v2 — Results (append-only)

## Runs 1–2 — 2026-09-04 · train 2016-07→2021-12 and validation 2022-01→2024-12 · ledger #1, #2 · **gate 2b-2 PASSED the same day (44/44 code fires on the operator's chart, 0 missed) — not provisional**

**Gates.** (1) `test-spec` PASS — tier table, nesting, fire ⇒ tier 0 from tier ≥ 1 after ≥ 3 bars, and the negative case (red→black downgrade is *not* a fire). (3) `truncate-test` PASS — 100 sampled tickers, input cut 60 trading days early, 226,990 overlapping bars, **0 mismatches** in tier, fire or momentum. (2) Operator chart count: **PASS** — the operator placed the crosshair on all 44 code fire dates for SPY/QQQ/AAPL/TSLA/NVDA 2025; pixel classification of the dot row found a green dot after ≥3 in-squeeze dots at 44/44 (38 exact, 2 within one bar, 4 by eye), and no chart fire the code lacked inside windows covering ≈95% of the five name-years. `gate/GATE_2025_CHART_COUNT.md`.

**Data.** Panel `c6cc09a0330afd5a`, code `19f8396a08364b30`. **119,749 raw fires (6.72 per name-year)** on 1,975 names — tier → 0 after ≥ 3 in-squeeze bars of any tier, Squeeze Ultra band math (L = 21, EMA-basis BB, SMA-basis KC with EMA-smoothed TR). 98.9% release from a black dot (nested bands widen through black before green); the run had reached red in 41% of fires and orange in 26%. After universe, earnings proxy, direction ≠ 0 and the 20-bar lockout: **32,000 F1 events in training (18,690 bull / 12,895 bear), 17,894 in validation.** Control `ctl_S1b_downgrade` = the red→black bar S1b actually tested, on the new band math.

| block | arm | n | adj. 10-day median (bp) | CI day-block | CI day-cluster | CI week | CI month | years > 0 | adj. 20-day (bp) | CI | P(+1.5 ATR first) | P(−1 ATR first) | expectancy (ATR) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | **F1 all** | 32,000 | **+1.0** | [−10, +7] | [−4, +7] | [−6, +8] | [−6, +9] | 4/6 | +5.6 | [−8, +25] | **0.352** | 0.563 | −0.01 |
| train | F1 bull | 18,690 | −1.6 | [−22, +8] | [−11, +6] | [−12, +8] | [−12, +9] | 2/6 | +6.9 | [−20, +15] | 0.370 | 0.552 | +0.03 |
| train | F1 bear | 12,895 | +5.0 | [+2, +24] | [−2, +14] | [−4, +17] | [−5, +16] | 5/6 | +4.1 | [−16, +32] | 0.327 | 0.578 | −0.07 |
| train | F2 (stack agrees) | 28,536 | +1.7 | [−15, +7] | [−4, +9] | [−6, +10] | [−6, +11] | 3/6 | +10.7 | [−11, +32] | 0.354 | 0.561 | −0.01 |
| train | **F3 (ideal squeeze in run)** | 19,849 | **+2.0** | [−12, +9] | [−4, +9] | [−7, +11] | [−7, +13] | 4/6 | +7.5 | [−13, +31] | **0.357** | 0.559 | −0.00 |
| train | control: any universe day, momentum direction | 1,418,726 | +2.5 | [0, +10] | [0, +5] | [−1, +7] | [−2, +8] | 4/6 | −0.5 | [−4, +13] | **0.352** | 0.560 | −0.01 |
| train | control: in-squeeze, no fire | 520,240 | 0.0 | [−1, +7] | [−2, +2] | [−4, +4] | [−4, +5] | 2/6 | −3.1 | [−10, +7] | — | — | — |
| train | control: S1b's downgrade bar | 35,647 | +0.1 | [−9, +8] | [−5, +6] | [−7, +8] | [−7, +8] | 4/6 | +3.3 | [−10, +15] | — | — | — |
| valid | **F1 all** | 17,894 | **−4.2** | [−17, +12] | [−14, +4] | [−16, +7] | [−17, +8] | 0/3 | +5.7 | [−16, +24] | **0.350** | 0.569 | −0.02 |
| valid | F1 bull | 8,887 | +1.2 | [−15, +14] | [−9, +14] | [−10, +17] | [−12, +18] | 2/3 | +16.9 | [−25, +35] | 0.374 | 0.547 | +0.04 |
| valid | F1 bear | 9,000 | −12.5 | [−24, +21] | [−24, +1] | [−29, +7] | [−31, +9] | 1/3 | −3.2 | [−27, +38] | 0.327 | 0.591 | −0.08 |
| valid | F2 | 15,904 | −4.4 | [−18, +13] | [−15, +5] | [−16, +8] | [−19, +9] | 0/3 | +4.6 | [−20, +30] | 0.346 | 0.574 | −0.03 |
| valid | **F3 (ideal)** | 9,952 | **−2.3** | [−16, +22] | [−14, +8] | [−17, +13] | [−21, +16] | 1/3 | +2.6 | [−19, +26] | **0.335** | 0.581 | −0.06 |
| valid | control: any universe day, momentum direction | 807,112 | +0.6 | [−4, +9] | [−2, +4] | [−5, +6] | [−5, +7] | 2/3 | +6.6 | [−10, +20] | **0.349** | 0.571 | −0.03 |

Expected-move units (raw directional 10-day return ÷ IV·√(10/252)): F1 −0.003 (train) / +0.005 (valid) against the 0.10 floor.

**Hurdle (§5): NOT MET — either block, every arm.** No arm's 10-day CI excludes zero on the positive side under all three clustering units (the training bear side does so under the day-block bootstrap alone — [+2, +24] — and fails under day-, week- and month-cluster; it then reverses to −12.5 bp in validation). No arm reaches 70% positive years. **Triple-barrier P(target first) is 0.335–0.357 against the 0.45 hurdle and equals the unconditional control (0.352 / 0.349) to the third decimal.** Expectancy ≈ 0 before costs. The "ideal squeeze" arm F3 — the trade Squeeze Ultra is sold to find — is the best arm in training (+2.0 bp) and the worst in validation (−2.3 bp, P(target) 0.335).

**Feature priors (§3), pooled 2016-07→2024-12, n = 49,344 F1 events, Spearman with the adjusted 10-day return:** tier_from −0.001, tier_max +0.003, sqz_len_at_fire +0.004, n_red +0.002, |mom|/ATR −0.007, iv_pctile_1y −0.023, hv_20d/hv_60d +0.014, breadth −0.003. Nothing above |0.03|. **By the tightest tier the squeeze reached:** black-only (n = 12,267) −0.2 bp, P(target) 0.355; reached red (21,054) −6.1 bp, 0.349; reached orange (16,023) +5.3 bp, 0.351. By red-dot count: 0 → −0.2 bp, 1–2 → −4.0, 3–5 → −9.8, ≥ 6 → +1.8; P(target) 0.345–0.355 throughout. The compression depth JC, Lorna and the attendee argued about (ATLAS §4: "a squeeze is still a squeeze" vs "high compression fires counter-trend") moves nothing at this horizon.

## Reading
1. **The squeeze fire as taught — Squeeze Ultra's dot turning green after three or more dots of any colour, traded in the histogram direction — has no directional edge over entering any day in the histogram direction.** This is now measured on the taught event, with the taught band math, under the operator's own tier ruling, with three clustering units, on ≈ 1,100 liquid names a day over 8½ years. Hit rate, expectancy and adjusted return are indistinguishable from the control in both blocks. The 2026-09-03 S1b null said the same thing about the wrong event; this is the right event, and it says the same thing.
2. **"Ideal" is decoration at this horizon** — on the correct event, F3 ≈ F1 in training and worse in validation. That is the second time the Squeeze Ultra ideal filter has failed to separate from the unfiltered fire (S2 part (B) is the first, in the gamma split).
3. **Reconciliation with S1b.** The downgrade bar S1b measured (+0.1 bp, P(target) n/a) and the true fire (+1.0 / −4.2 bp) are both zero. S1b's *number* survives its *encoding error* by accident: on daily bars, neither the squeeze loosening nor the squeeze ending carries direction. What S1b could not claim — that the taught trade was tested — this study can.
4. **What survives for the desk:** base rates only. A momentum-direction entry on any liquid name: P(+1.5 ATR before −1 ATR) ≈ 0.35, P(−1 ATR first) ≈ 0.56–0.57, in every regime and every squeeze state examined; bull entries carried ≈ +40 bp of raw 10-day drift in 2016–2021 and ≈ +38 bp in 2022–2024, bear entries paid ≈ −60 / −39 bp to it. The taught 1.5-ATR target / 1-ATR stop is a ~35/57 proposition on any entry; S3 must price the exit ladder against that, not against a squeeze premium that is not there.
5. **Where the squeeze can still live:** (a) intraday fires (the minute lake — S1b-v2 is daily only and the desk's squeezes are mostly 30M–4H); (b) as a *volatility* timing tool for premium *selling* rather than a direction tool — S1 measured the state, not the fire, in vol units and found VRP dominates; the fire's effect on forward realized/implied is not in this study; (c) conditioned on the S2 gamma regime, which S2 part (B) already tested on the *ideal* fire and found reversed. Only (a) and (b) are open.

## Disposition
- Claim §1: **falsified on training, confirmed on validation.** All three conformance gates passed. → `research/CEMETERY.md`.
- Family trial count: 18 (S1b 12 + S1b-v2 6). Any further squeeze-fire registration deflates against 18.
- Holdout 2025-01→2026-06 untouched.
- Not tested (new registrations only): intraday fires; the fire as a vol event (forward RV/IV after the green dot); weekly/daily multi-timeframe confluence.
