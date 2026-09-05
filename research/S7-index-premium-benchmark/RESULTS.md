# S7 — Results (append-only)

## Runs 1–2 — 2026-09-05 · train 2016-07→2021-12 and validation 2022-01→2024-12 · ledger #1, #2 · **HURDLE NOT MET — the gate runs the wrong way**

**Data.** SPY put chains with bid/ask, weekly cadence, expiry closest to 30 days inside [21, 35] among expiries with ≥ 20 quoted strikes (Amendments 1–2); gate = SPX-complex **v2** regime at the prior close; spot and Put Wall from SPY. 2,281 trades 2007→2026 across three arms; **696 in training, 354 in validation.** Zero-bid long legs: 0.0% (the F02 halt never fired). A3 fell back to Δ20 on 30 / 9 entries where the wall sat at or above spot. Exits: 75% profit-take, 17% time, 7% max-loss, 1% settled at expiry.

**The registered contrast, `gated − unconditional`, mean trade return in units of capital at risk, with 95% CIs under the three clustering units:**

| block | arm | rung | uncond | gated | gated − uncond | CI day | CI week | CI month |
|---|---|---|---|---|---|---|---|---|
| train | **A1 ATM** | mid | +0.116 | +0.069 | **−0.048** | [−0.076, −0.020] | [−0.076, −0.020] | [−0.083, −0.019] |
| train | A1 ATM | **half** | +0.091 | +0.047 | **−0.044** | [−0.073, −0.016] | [−0.073, −0.016] | [−0.081, −0.015] |
| train | A1 ATM | touch | +0.071 | +0.030 | −0.040 | [−0.069, −0.013] | [−0.069, −0.013] | [−0.077, −0.010] |
| train | A2 Δ30 | half | +0.029 | −0.002 | **−0.031** | [−0.049, −0.012] | [−0.049, −0.012] | [−0.058, −0.008] |
| train | A3 wall | half | +0.049 | +0.023 | **−0.026** | [−0.049, −0.004] | [−0.049, −0.004] | [−0.050, −0.003] |
| valid | A1 ATM | half | −0.010 | +0.009 | +0.019 | [−0.084, +0.118] | [−0.084, +0.118] | [−0.101, +0.135] |
| valid | A2 Δ30 | half | −0.004 | −0.012 | −0.008 | [−0.063, +0.053] | [−0.063, +0.053] | [−0.072, +0.052] |
| valid | A3 wall | half | +0.007 | +0.018 | +0.011 | [−0.069, +0.084] | [−0.069, +0.084] | [−0.086, +0.097] |

**Training: the gate subtracts money in every arm at every rung, and the CI excludes zero on the negative side under all three units** (A3 at touch just reaches it: [−0.046, −0.001]). **Validation: the gate does nothing** — every contrast is inside ±0.02 with a CI five times wider. The plan's full entry (`conj`: gated ∧ contango ∧ IV/RV > 1.1 ∧ not OPEX) is worse still: A2 at the 50% rung **−0.033 per trade, Sharpe −0.49**, on 66 trades.

**Where the edge actually sat.** Split by the prior-close regime, training, 50% rung: A1 earned **+0.196 per unit of risk on negative-gamma Mondays (n = 74) and +0.047 on positive-gamma Mondays (n = 175)**; A2 +0.106 vs −0.002; A3 +0.119 vs +0.023. The credit is richest and the ten-day mean reversion that S2 measured in negative gamma is what a short put spread collects; positive gamma is the calm, thin-credit state. And **four of the five worst training trades — the full-loss weeks of January, March, September and October 2018 — were entered in positive gamma**, because the label flips *after* the move. This is what `docs/PROGRAM_AUDIT_2026-09-04.md` decisive finding 2 predicted from the vol ratio ("Volmageddon passes every System 1 filter"); in dollars the lift does not merely shrink, it reverses.

**The unconditional structures themselves.** Training, A1 ATM (the Weekly Wires structure): Sharpe **1.62 at mid, 1.24 at half, 0.96 at touch** (0.89 / 0.68 / 0.53 after the haircut), win rate 83%, reward:risk 0.52 against a breakeven win rate of 66%, max drawdown −3.1 units, 20 full-loss trades in 249. **Validation: Sharpe +0.09 at mid, −0.09 at half, −0.21 at touch; 2022 alone −0.17 per trade; 23 full-loss trades in 124; max drawdown −7.8 units at the 50% rung.** A2 and A3 the same shape at smaller amplitude. The 2016–2021 harvest did not survive 2022–2024 at any realistic fill.

**Hurdle (§5): NOT MET.** (i) fails in training with the wrong sign and in validation with a CI spanning zero; (ii) the gated Sharpe after haircut is 0.28 (train) / 0.04 (valid) at the 50% rung against the [0.5, 0.9] band; (iii) holds by construction (no trade below −1.0); (v) no arm approaches t ≥ 3. **The ambiguous-day exclusion changes nothing** (`gated_xamb` vs `gated` within 0.005 everywhere). Holdout 2007–2015 **not opened** — nothing passed to test there.

## Reading
1. **Conditioning index put-spread selling on positive dealer gamma does not add money. In 2016–2021 it removed about 0.04 per unit of risk per trade — roughly 40% of the unconditional edge — and in 2022–2024 there was nothing left to remove.** The premium, when it existed, was harvested on the negative-gamma weeks the gate excludes.
2. **"Sell premium in positive gamma" is measured wrong in dollars.** It was right as a vol-ratio statement (S4: realized/implied lower in positive gamma) and wrong as a trade, because the ratio is scale-free and the credit is not: positive gamma pays little, and the tail days it is supposed to avoid are inside it. The desk's default trade of 2026-09-04 is withdrawn; `REGIME_PLAYBOOK.md` §11 rule (i) is re-scoped to what it is — a realized-vol statement, not an entry rule.
3. **Index premium is ballast at best**, exactly as the operator's own research said: unconditional ATM spreads earned a haircut Sharpe of 0.5–0.7 at realistic fills in a benign five years and ≈ 0 in the next three. Not a system candidate.
4. **What survives for the desk, as base rates:** a 30-day ATM SPY put spread wins ≈ 70–83% of the time at reward:risk ≈ 0.5, i.e. a breakeven win rate of ≈ 65%; full losses cluster (2018 Q1, 2018 Q4, 2022 H1) and arrive in bunches of 3–5 consecutive weeks; the 50% rung costs ≈ 0.02–0.03 per trade against mid and the touch rung another 0.02 — on a structure whose mean is 0.03–0.10, **fills are the whole edge**.
5. The gate's effect on drawdown is **opposite in the two blocks**: in training it *deepened* it (A1 −4.3 gated vs −3.1 unconditional, because 2018's full losses were positive-gamma entries); in validation it *halved* it (A1 −3.8 vs −6.3, A2 −1.6 vs −3.8, A3 −2.1 vs −4.9, because 2022 H1's run of full losses were negative-gamma entries). A filter that removes the worst weeks in one regime of history and the best weeks in another is not a risk tool either — recorded, not claimed.

## Disposition
- Claim §1: **falsified on training (wrong sign), not confirmed on validation.** → `research/CEMETERY.md`. Index-premium family: 6 trials.
- **System 1 as "gamma-regime premium" does not exist.** The program's next candidate is `research/S8-cross-sectional-options/` — the operator's own recommended core — which is already registered.
- Not tested: SPX with SPXW merged (robustness, deferred — it cannot change a wrong-signed contrast into a right-signed one); the `conj` filter as a tested arm (reported only, worse everywhere); any exit variant (the audit's S3-for-premium is moot with no premium system to exit).
