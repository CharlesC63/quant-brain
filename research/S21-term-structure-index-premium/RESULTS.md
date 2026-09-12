# S21 — Results (append-only)

## Run 1 — 2026-09-12 · train 2016-07 → 2021-12 · ledger #1 (A1) and #2 (A2) · **both arms fail the paper gate, A2 with the wrong sign**

**Environment.** Python 3.10.12, pandas 2.2.3, numpy 2.2.6, pyarrow 25.0.1, scipy 1.15.3 in the Cowork VM (not the Mac's 3.11 venv, which this session cannot reach). `test-spec` reproduced S7's A1 unconditional train means at all three rungs to four decimals before the run, so the two environments read the same trade table the same way. Inputs `c7f4896d840647de` (S7 trade table), `66974d9911e09e43` (CBOE wide), `9ceeabf6d4c0965a` (SPY spot from the S2 v2 regime file), code `d1c1c36268559f57`, `s21_train.meta.json`. 246 of S7's 249 train trades carried both signals (the first three entries of July 2016 lack a 21-day realized-variance window), so the unconditional means here (+0.1166 / +0.0917 / +0.0710) differ from S7's in the fourth decimal. Contango at the prior close on 92.3 % of entries. **2026-09-12 (later, on the Mac):** `test-spec` reproduced under the pinned research venv `~/.venvs/quant-brain-py311` (Python 3.11.15, pandas 2.3.3, numpy 2.2.6, pyarrow 25.0.1, scipy 1.17.1, scikit-learn 1.9.0): S7's A1 unconditional train means 0.1163 / 0.0914 / 0.0707 reproduced within 5e-4 on 249 train trades, contango share 0.924 (valid 124 trades, 0.895), 6 assertion groups, 2 negative cases, no outcome computed.

**A1 — the contango gate. Dead, inside zero at every rung and every unit.**

| rung | uncond mean | gated mean (n 227) | gated − uncond | CI day | CI week | CI month |
|---|---|---|---|---|---|---|
| mid | +0.1166 | +0.1093 | −0.0074 | [−0.021, +0.009] | [−0.021, +0.009] | [−0.021, +0.007] |
| **half** | +0.0917 | +0.0872 | **−0.0045** | [−0.018, +0.011] | [−0.018, +0.012] | [−0.019, +0.013] |
| touch | +0.0710 | +0.0688 | −0.0021 | [−0.015, +0.014] | [−0.015, +0.013] | [−0.017, +0.017] |

The gate removes 19 trades, every one of them a negative-gamma week, and those 19 earned +0.145 per unit of risk at the 50 % rung against +0.047 on the 172 positive-gamma contango weeks. The 55 contango weeks in negative gamma earned +0.213. The credit sits on the stress weeks whichever label names them, which is S7's reading (ii) again with a different gate. The gated series' drawdown is shallower (−3.0 vs −3.8 units at half) because 2018 Q1's full losses fall in backwardation, and 2018 is the only year the gate changes (gated +0.36 vs unconditional +2.19 units at half). Reported, not fitted, at the 50 % rung: VIX tercile low +0.028, mid +0.061, high +0.186 per trade. The premium per unit of risk rises with the level of implied volatility, three-fold from the bottom tercile to the top, which is Malkiel–Saha–Grecu's finding in this table and is not claimed here because no VIX-level arm was registered.

**A2 — inverse-variance sizing. Dead with the wrong sign: it lowers the Sharpe and doubles the drawdown.**

| rung | uncond Sharpe | sized Sharpe | ΔSharpe | CI day | CI week | CI month | uncond DD | sized DD |
|---|---|---|---|---|---|---|---|---|
| mid | 1.62 | 0.94 | −0.68 | [−0.89, −0.09] | [−0.86, −0.09] | [−1.30, −0.15] | −3.06 | −6.98 |
| **half** | 1.24 | 0.70 | **−0.55** | [−0.78, −0.06] | [−0.78, −0.05] | [−1.10, −0.00] | −3.79 | −7.84 |
| touch | 0.96 | 0.51 | −0.45 | [−0.69, +0.01] | [−0.68, +0.01] | [−0.95, +0.08] | −4.17 | −8.60 |

At the 50 % rung the paired difference excludes zero under the day and week units and touches it under the month unit ([−1.10, −0.00]); the drawdown in units of risk goes from −3.8 to −7.8; the worst trade goes from −1.0 to −2.0 because the cap was on. By year at half, the sized series earned 12.6 units in 2017 (weight near the cap all year, the calm year) and 0.28 in 2018 (leveraged into January and February, then shrunk for the rest of the year), against 6.4 and 2.2 unconditional.

**Why the sign is wrong, and why it is not a surprise once it is written down.** Moreira–Muir's result is that the market's expected return does not rise with its variance, so scaling by inverse variance buys the same return for less risk. A short put spread's return **per unit of capital at risk** is the credit divided by width minus credit, and the credit scales with implied volatility. This table shows it directly (VIX terciles +0.028 / +0.061 / +0.186). Inverse-variance sizing therefore shrinks the position exactly when the trade pays three times as much and leverages it when it pays least, and the leveraged calm weeks are the ones that precede the vol spikes (January 2018, February 2020). S16 found the same sizing rule helped a long index hold on six of six series. Both results are what the mechanism says. **Vol-managed sizing is a rule for long-beta and directional sleeves, not for defined-risk premium sleeves measured per unit of risk.** The blueprint's §5 sentence naming it "the operation's default sizing" is corrected the same day to say so.

**Deflation.** Family N = 8 after these rows, V = 0.0167 (the variance of S7's six recorded monthly Sharpes at the 50 % rung), SR*₀ = 0.189 monthly. Gated series PSR 0.978, DSR 0.79. Sized series PSR 0.922, DSR 0.54. Neither arm's *contrast* is positive, so the deflation of the treatment series is reported for the record, not read as evidence.

**Hurdle (§5): NOT MET on train for both arms.** A1's contrast has every interval through zero. A2's contrast is negative with day and week intervals excluding zero and the drawdown deepened. Validation is not run for either arm, per §8. No holdout opened. Index-premium family: **8**.

## Reading

1. **No conditioning tried so far adds money to index put-spread selling.** Dealer gamma removed money (S7), the VIX term-structure slope removes a little and shortens nothing (S21 A1). Both gates remove the stress weeks and the stress weeks are the credit. What is left is the unconditional sleeve, which S7 measured at Sharpe 1.2 in 2016–2021 and −0.1 in 2022–2024 at the 50 % rung.
2. **The one variable that sorts this table monotonically is the level of implied volatility** (VIX terciles 0.028 / 0.061 / 0.186 per unit of risk at half). It is reported, not tested. A "sell only when VIX is above its trailing median" arm would be the ninth trial on this family, has a published prior [Malkiel, Saha and Grecu 2018], and would spend its money in the same stress weeks that produce the full-loss bunches, so its drawdown is the question, not its mean. It is not registered tonight.
3. **The sizing default is corrected.** Inverse-variance sizing goes on long-beta and directional sleeves only (S16's lead stands there). Premium sleeves are sized by a fixed fraction of capital at risk with a drawdown cap, and any vol-dependent sizing for them must be a registered arm.

## Disposition

- A1 (the contango gate): **dead on train** → `research/CEMETERY.md`.
- A2 (inverse-variance sizing of the premium sleeve): **dead on train, wrong sign** → `research/CEMETERY.md`, with the mechanism recorded so it is not re-tried on another premium structure.
- Not tested: a slope threshold other than zero, a VIX-level gate, any other window or cap (each a new registration). Validation and holdout untouched.
- The S7 A1 unconditional structure remains the paper-rung reconciliation vehicle under DG-12 (MASTERPLAN §6), explicitly not admitted under DG-11 and carrying no money.

## Review note — 2026-09-12 (later), on the operator's question "is the pipeline built correctly?"

Self-review of `code/s21_slope_premium.py` against the registration, no re-run of any contrast. Two findings, one of which corrects a sentence above.

1. **The A2 drawdown comparison was leverage-confounded.** The sized series has a mean weight of 1.28, so its drawdown in raw units (−7.84) is not comparable with the unconditional series' (−3.79). At matched volatility (scale 0.631, the Moreira–Muir normalisation) the sized drawdown is **−4.95 against −3.79**, deeper but not "doubled". The registered criterion "does not deepen the maximum drawdown in units of risk" was itself mis-specified at registration for the same reason; it is read here at matched volatility and A2 still fails it. **The ΔSharpe result is scale-invariant and unchanged (−0.55 at half with the day and week intervals excluding zero).** The Reading's sentence "doubles the drawdown" is corrected to "deepens it at matched volatility, −4.95 vs −3.79".
2. **Months with no entry are absent, not zero, in the monthly aggregation.** The unconditional series has 64 months (two calendar months in the block have no Monday entry in S7's table), the gated series 63. Filling the gated series' missing month with zero moves its Sharpe from 1.08 to 1.07. No conclusion depends on it. Recorded so the next study fills the calendar.

Checked and found as registered: the signal is read at the last CBOE and spot close strictly before the entry date (the same-day negative case fails as it should); the weight is capped and floored as declared; the environment reproduces S7's A1 means at all three rungs; the ledger guard refuses a run without a row. Not built anywhere yet, and not claimed: the tool registry, the trial-ledger database, the fill simulator, the broker link, the LLM seats. This study is a script on the frozen lake in the S-study pattern, not the blueprint's pipeline.
