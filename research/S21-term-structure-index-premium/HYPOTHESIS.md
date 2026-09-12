# S21 — The term-structure-conditioned and vol-managed index premium (two arms on S7's fixed structure)

Registered 2026-09-12 under the operator's delegation of the same day ("I will leave all decisions to you"), before any outcome was computed. Plain name in MASTERPLAN §1a: **the index premium, conditioned on the VIX term structure and sized by realized variance (S21)**. Family: **index premium** (6 trials after S7; this registration charges 7 and 8 on train, 9 and 10 on validation only if train passes the paper gate).

## 0. Why this file exists and what it inherits

S7 measured the unconditional 30-day ATM SPY put spread (arm A1) on both blocks and it is the control here, unchanged: train Sharpe 1.24 at the 50 % rung, validation −0.09, win rate 83 % then 81 %, full losses in bunches (`research/S7-index-premium-benchmark/RESULTS.md`). Index premium is ballast at best, and the blueprint of 2026-09-12 (`docs/LLM_QUANT_OPERATION_2026-09-12.md` §5) named two things the literature supports that S7 did not test: conditioning on the VIX term structure rather than on dealer gamma, and sizing the position by trailing realized variance rather than holding it constant. Both are tested here on S7's own trade table. **No new data, no new structure, no new exit, no parameter grid.** The S7 trade table, the CBOE index file and the SPY spot series are the inputs, hashed at run time in §6.

This registration is explicitly not a re-measure of the unconditional sleeve. The unconditional series is read only as the control it already was in S7.

## 1. Claim (falsifiable, one sentence each)

- **A1 (the slope gate).** Opening the S7 A1 structure only when the VIX term structure is in contango at the prior close (VIX3M > VIX) earns a higher mean return per unit of capital at risk than the unconditional series, at the 50 % rung, with the 95 % interval of `gated − uncond` excluding zero under all three cluster units.
- **A2 (the sizing rule).** Scaling the unconditional series by trailing 21-day realized variance of SPY (weight = σ_ref² ÷ RV₂₁, σ_ref = 16 % annualized, capped at 2×, floored at 0.25×) raises the monthly Sharpe at the 50 % rung against the unscaled series, with the paired bootstrap interval over months excluding zero, and does not deepen the maximum drawdown in units of risk.

## 2. Event definition (code-level, data at bar close only)

- Trades: every A1 row of `research/S7-index-premium-benchmark/data/s7_trades_spy.parquet` (2,281 rows across arms, A1 ≈ 760, weekly entries at Monday's close, 30-day tenor in [21, 35], exit at 50 % of credit, 7 days to expiry, or structural max loss; returns already computed at mid, 50 % and touch in units of width − credit). The 25 % rung of 2026-09-06 is not in that table and is not reported here, stated rather than approximated.
- Signal for A1: `slope = VIX3M/VIX − 1` at the close of the last trading day before the entry date (the CBOE file's `event_date`). Contango = `slope > 0`. No threshold grid.
- Signal for A2: `RV21 = 252 × mean(r²)` over the 21 SPY log returns ending at the prior close, spot from `lake/s2/s2_gamma_regime_v2.parquet` (ticker SPY, the same spot S7 used for strike selection). `w = clip(0.16² / RV21, 0.25, 2.0)`. Per-trade return of the sized series = `w × ret`.
- Prior-close alignment is enforced in code and tested with a negative case (a signal read on the entry date itself must differ on at least one date in each block).

## 3. Features frozen at event (≤ 8, prior sign)

`slope` (+ for A1), `RV21` (− for the raw series' next return, the reason A2 exists), VIX level (+ per Malkiel–Saha–Grecu 2018, reported only), `regime_prev` from S7 (reported only, so the two conditionings can be read against each other), `credit ÷ width` (+). Reported against outcome, never fitted.

## 4. Outcomes

Per trade, return on capital at risk at mid, 50 % and touch. Per series (uncond, gated, sized, and gated ∧ sized as a reported cross), mean and median trade return, win rate, monthly Sharpe, maximum drawdown in units, worst trade, share of years positive. The registered contrasts are `gated − uncond` (A1) and `Sharpe(sized) − Sharpe(uncond)` (A2), each with 95 % bootstrap intervals under entry-date, ISO-week and month clustering (2,000 resamples, clusters drawn with replacement). Headline rung 50 %.

## 5. Hurdle

The **paper gate (DG-11)** on the train read and again on validation: the registered contrast positive at the 50 % rung with all three cluster intervals excluding zero, ≥ 70 % of years positive for the treatment series, PSR ≥ 0.95 at N = trials confirmed on that block, no batch deflation on the validation read, one trial per arm per block. DSR is reported at the family N (8 after the train rows) with V = the variance of the family's recorded monthly Sharpes at the 50 % rung (S7's six series). The **full gate (t ≥ 3, DSR ≥ 0.95 at family N)** stays for real money and neither arm is expected to reach it on 66 train months.

**Priors, written now.** A1: −0.02 to +0.02 per unit of risk on train. S7 showed the credit sits on the stress weeks and the tail losses sit inside the calm label, Cheng (2018) shows the VIX premium falls when risk rises, Johnson (2017) shows the slope prices variance risk. Those pull in opposite directions for a binary gate and I expect the interval to include zero. A2: Sharpe +0.10 to +0.30 on train (Moreira–Muir 2017 report ≈ ×1.25 on the market), with the month interval likely through zero at 66 months, and the drawdown lower. Validation on 36 months is expected to be uninformative for A2 and negative-to-flat for A1 because the unconditional series is ≈ 0 there.

**Reachability, computed before the run.** Train A1 has 249 trades over 66 months. Contango holds on roughly 85 % of days in 2016–2021, so the gate removes about 35–40 trades and the contrast is powered only for an effect above ≈ 0.04 per unit, which is the size of S7's gamma effect. A2 has 66 monthly observations, enough to detect a Sharpe difference of ≈ 0.5 at conventional levels and not ≈ 0.2. Stated so a null is read as under-powered rather than as evidence of absence.

## 6. Data and code

- `research/S7-index-premium-benchmark/data/s7_trades_spy.parquet` (S7 meta: code 52bbc965a7933d3e, puts 5516dedae8c97d44, regime 25054397d336c03a).
- `research/S4-regime-classifier/data/cboe_wide.parquet` (VIX, VIX3M, 2009-09-18 → 2026-07-16; VIX3M does not exist before 2009-09-18, so the 2007–2015 holdout is only partly reachable for A1 and this is stated now).
- `lake/s2/s2_gamma_regime_v2.parquet` (SPY spot).
- Code `code/s21_slope_premium.py`. `test-spec` asserts: the A1 unconditional train means reproduce S7's 0.1163 / 0.0914 / 0.0707 (environment check, this run uses Python 3.10.12 with pandas 2.2.3, numpy 2.2.6, pyarrow 25.0.1, scipy 1.15.3 in the Cowork VM rather than the Mac's 3.11 venv, recorded here); contango on 2017-06-05 and backwardation on 2020-03-16 by hand; the negative alignment case; the weight cap and floor; and that a same-day signal is rejected. `run --block train` refuses without a ledger row for that block.
- Hashes of the three inputs are written to `s21_train.meta.json` at run time.

## 7. What would kill it

A1: the contrast inside zero at the 50 % rung (the prior), or positive at mid and gone at touch, or the gate's gain coming from one episode (2018 Q1, 2020 Q1, 2022 H1). A2: the Sharpe gain inside zero on the month unit, or a deeper drawdown, or the gain vanishing at the 2× cap (a sizing rule that works only through leverage is a leverage result).

## 8. Validation and holdout

Blocks as S7: train 2016-07 → 2021-12, validation 2022-01 → 2024-12, holdout 2007-01 → 2015-12 (opened once, by the operator, never under this delegation). Validation is run for an arm only if that arm passes the paper gate on train, and it is then the test at one trial per block (the DG-11 convention). No exit or tenor variant is admissible under this ID. Any threshold on `slope` other than zero, any window other than 21 days, any cap other than 2×, is a new registration.

## Amendments

(none)

### Amendment 1 — 2026-09-12, before any outcome was computed · σ_ref

`test-spec`'s event-rate report showed the registered σ_ref = 16 % puts the sizing weight at the 2× cap on 73 % of train entries (train median 21-day realized vol is 10.3 %), which would make A2 a leverage result rather than a sizing result (§7's own kill criterion). The median 21-day realized vol of the SPY spot series over the whole CBOE-covered span 2009-09-18 → 2026-06-24 is 12.65 % (a property of the spot file, not of any outcome). **σ_ref is set to 12 %**, at which the cap binds on ≈ 19 % of days and the floor on ≈ 10 % across that span. No outcome had been read. The cap and floor stay at 2× and 0.25×. The `test-spec` reference for the touch rung is corrected from 0.0714 to S7's actual 0.0707 (a transcription error in this file, not in S7).
