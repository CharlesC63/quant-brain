# S18 — Risk-managed time-series momentum on the ETF set: the sign of the 12-month return, scaled to constant volatility, monthly
Status: **PRE-REGISTERED 2026-09-07 late** · Owner: operator (delegated under DG-10 / DG-11) · Trial budget: **2** (A1 train, A2 validation; the pooled read is the union of the two and not a trial) · Family: **directional batch** (29 at registration → 30 after A1 → 31 after A2; S14's T8 was the unscaled form of this object) · Plain name: **the ETF trend book**

## 0. Why this study exists
Operating plan §5 row S18. The literature's survivor among slow rules: the sign of an asset's own past 12-month return, held a month, on a diversified set, earns a positive premium across asset classes and decades [Moskowitz–Ooi–Pedersen 2012], and scaling each position to a constant volatility target removes the momentum crashes and roughly doubles the Sharpe [Barroso–Santa-Clara 2015; Moreira–Muir 2017] (`docs/RETAIL_QUANT_OPERATION_2026-09-07.md` §2, §8). **On this lake, the unscaled form was S14's T8** (sign of the 252-day return, equal bets, 19 ETFs, monthly, 21-bar hold): −6.7 bp per bet at 5 bp (mid +3.3), 2 of 5 years, longs −20 / shorts +27 — a null. This registration is the risk-managed form the literature actually recommends, at the ETF's own cost rung, against the benchmarks that separate the two claims (does the sign add over a vol-scaled long book? does the scaling add over the sign?).

**Prior, stated before the run.** Sharpe 0.5–0.8 net on a diversified ETF set after the publication haircut (plan §5). **Two things argue it down here:** the 19-ETF set is equity-heavy (twelve US equity ETFs that move together, plus TLT, IEF, HYG, GLD, UUP), so the diversification the paper's 58 futures supply is thin; and 2017–2021 is one long equity trend with one crash, in which a sign rule on equities is mostly long. The 8-asset core (SPY, QQQ, IWM, TLT, IEF, UUP, HYG, GLD) is reported as a descriptive sub-book for that reason and is not a hurdle.

**Reachability, stated before the run (the reason the paper criterion is pooled).** The 252-bar lookback makes the first signal 2017-07-31: train holds **53 months**, validation **35**, together **89** (7.4 years). A bootstrap interval of the monthly mean excludes zero at roughly t ≥ 2, i.e. an annualized Sharpe of ≈ 0.95 on 53 months, ≈ 1.2 on 35, ≈ 0.72 on 89. The prior (0.5–0.8) cannot clear the interval on either block alone by arithmetic. So: each block is a counted trial with its own report; **the DG-11 paper criterion is read once on the pooled 89-month series after both blocks have run, with nothing fitted between them** (the rule has no fitted parameter). Real money would need the full gate (t ≥ 3 and the family DSR), which this lake's length cannot supply for a monthly rule — said now.

## 1. Claim
A book that, at each month-end, takes the sign of each ETF's 252-bar return, sizes it to a 10 % annualized volatility target by its trailing 60-bar realized volatility (capped at 2× per asset), fills at the next open and holds to the following month's first open, earns a positive net monthly return at 0.5 bp per side of turnover with both bootstrap intervals excluding zero and an annualized Sharpe ≥ 0.5, on the pooled train-plus-validation series, each block having shown the sign and the Sharpe on its own.

## 2. Event definition — `code/s18_tsmom.py` (`test-spec`: 9 assertions, 3 negative; `rates`; `truncate-test`)
Spec: Moskowitz–Ooi–Pedersen 2012 §3 (sign of the past 12-month return; position = σ_target / σ̂ₜ; one-month hold) with the constant-volatility scaling of Barroso–Santa-Clara 2015 §3; cited from the operating plan §8. S14 §2 row T8 is the unscaled form.
- **Instruments:** the 19 ETFs of the macro page — SPY, QQQ, IWM, TLT, IEF, UUP, HYG, GLD, XLF, XLK, XLE, XLU, XLP, XLY, XLV, XLI, XLB, RSP, DIA — all present 2016-07-11 → 2026-07-09 in `lake/features/features_daily.parquet` (`0e71599facfe1f38`). Equal weight across the 19 (the book = the average of the 19 scaled positions).
- **Signal, at the close of the last trading day of each month:** `s_i = sign(close_t / close_{t−252} − 1)`; no position without 252 bars. **Scale:** `σ̂_i` = annualized standard deviation of the last 60 daily log returns; `w_i = s_i · min(σ_T / σ̂_i, 2.0)` with **σ_T = 10 %**. Three declared parameters (252, 60, 2.0); σ_T is a scale and does not change the Sharpe.
- **Fill and hold:** enter at the open of the next trading day (the month's first), exit at the open of the following month's first trading day; simple return per asset over the held month; book return = the mean over the 19. **Cost:** 0 / **0.5** / 1.0 bp per side on the turnover `mean|w_t − w_{t−1}|` (one rebalance a month). Dividends: price-only bars understate every long leg and overstate every short leg by the yield over the month, ≈ 1–2 bp a month on the book; recorded, not corrected.
- **Benchmarks, same construction and months:** **B1** vol-scaled long-only (`w_i = min(σ_T/σ̂_i, 2)`, no sign) — does the sign add?; **B2** the unscaled sign (`w_i = s_i`, S14's T8) — does the scaling add?; **B3** equal-weight buy-and-hold (`w_i = 1`).
- **Blocks:** train 2016-07 → 2021-12 holds the months entered 2017-08-01 → 2021-12-01 (53, the January 2022 month exits 2022-01-03); validation 2022-02 → 2024-12 (35; the January 2022 month is the embargo); pooled = the union (89).
- **Event rate (`rates`, no outcome read):** train 53 held months, mean |w| per asset 0.87, mean turnover 0.28 per month, 71 % of positions long; validation 35 months, |w| 0.72, turnover 0.26, 59 % long; pooled 89. `truncate-test` PASS (last 60 days dropped; the 116 × 19 weight matrix identical before the cut).

## 3. Features frozen at event
`σ̂_i` (prior: sizing by inverse vol raises the Sharpe), `s_i` (prior: positive). No learner.

## 4. Outcomes
On the monthly net series (headline 0.5 bp; 0 and 1.0 beside): mean and SD (bp per month), annualized Sharpe, iid and 3-month-block bootstrap intervals of the mean (5,000 draws), years positive, max drawdown (log), hit rate, skew, kurtosis, total return, mean gross leverage, turnover; the same for B1–B3; paired bootstrap intervals of Sharpe(book) − Sharpe(B1 / B2 / B3); per-asset total contribution; the 8-asset core book (descriptive).

## 5. Method, arms and hurdle
- **A1 — train.** Reported whole. **A1 passes to A2 iff** net mean > 0, annualized Sharpe ≥ 0.5, ≥ 70 % of years positive (4 of 5 on train); the interval criterion is reported and not required at this stage (§0 reachability). A1 fails → CEMETERY, A2 not charged.
- **A2 — validation.** The same three, with ≥ 2 of 3 years. Reported whole. A2 fails → CEMETERY with both blocks recorded.
- **Pooled read (not a trial):** after A1 and A2 both pass, the 89-month series is evaluated once. **DG-11 paper criterion:** net mean > 0 with **both** the iid and the 3-month-block 95 % intervals excluding zero, annualized Sharpe ≥ 0.5, ≥ 70 % of the 8 years positive, PSR ≥ 0.95 at N = 1. A pass → Layer 3 paper for a quarter (plan §4) at the 40–50 % Sharpe haircut and the sizing already inside the rule. Reported beside: the Sharpe differences against B1 and B2 with their intervals (the book must not be a worse way to hold the same beta than B1; a negative point difference against B1 is recorded as a warning even when the book passes).
- **Deflation:** directional family N = 30 / 31; the family DSR is reported and is not reachable for a monthly rule on this length (§0); the paper gate is DG-11's.

## 6. Data & code
Features `0e71599facfe1f38`; `code/s18_tsmom.py` **`d17c8753f5f271dd`** (imports `s12_exits.py f17b611848618fa5` for the blocks). Outputs `out/s18_{train,valid,pooled}.{json,_months.csv}`. Refuses without `--i-have-a-ledger-row`; holdout refused.

## 7. What would kill it
1. Train Sharpe < 0.5 or the sign wrong → the risk-managed form is as empty on this set as the unscaled one; CEMETERY.
2. Train passes, validation fails → 2022 (the year every trend rule needed: equities and bonds down together) did not pay here; recorded.
3. Both pass, the pooled interval does not → the prior was right and the sample too short; the study is not dead but cannot reach paper on this lake; recorded as such, no re-cut.
4. The book's Sharpe is below B1's → the sign subtracts; the honest product is the vol-scaled long book, which is S16's cousin and a new registration.
5. The result rests on 2020 or on one asset → the year and contribution tables show it.

## 8. Blocks and holdout
Train 2016-07 → 2021-12; validation 2022-02 → 2024-12 (the January 2022 month embargoed); holdout 2025-01 → 2026-06, opened once by the operator with its own ledger row.

## 9. Checklist (a)–(o)
**(a)** benchmarks are the same-month vol-scaled long book, the unscaled sign and buy-and-hold; no universe detrending (the object is the index premium's timing). **(b)** two rows, arm × block; the pooled read declared as not a trial. **(c)** single test. **(d)** no learner. **(e)** no re-fit. **(f)** no grid (252 / 60 / 2.0 declared; σ_T a scale). **(g)** 53 + 35 months; 7.4 years pooled with bull, bear and sideways; the reachability arithmetic in §0. **(h)** no batch. **(i)** iid and 3-month-block intervals side by side (one series, no cross-section). **(j)** §0. **(k)** next-open fills at the official open; cost on turnover; three rungs. **(l)** `truncate-test` PASS. **(m)** three parameters. **(n)** a trend rule with a time exit (the monthly rebalance is the reversal exit). **(o)** spec named; `test-spec` with three negatives (no position without a lookback; signals only at month-ends; no month held past the data); rates above.
