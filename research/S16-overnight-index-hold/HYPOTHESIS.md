# S16 — The overnight index hold: long SPY / QQQ / IWM from the close to the open, plain and volatility-managed
Status: **PRE-REGISTERED 2026-09-07** · Owner: operator (delegated under DG-10, 2026-09-07) · Trial budget: **2 + 2** (A1 plain, A2 vol-managed; each train then validation) · Family: **index hold** (1 at registration — S14's T10 read the same SPY series against the wrong benchmark — → 3 after the train arms → 5 after validation) · Plain name: **the overnight index hold**

## 0. Why this study exists
The one index-level number in the record: on train SPY earned **+4.8 bp per night** close-to-open and **+1.0 bp per session** open-to-close (QQQ +6.3 / +3.0, IWM +8.4 / −3.8), recorded descriptively in S14 (T10) after that rule's universe-detrended test removed the pattern by construction. The literature says this is the shape of the equity premium itself: the close-to-open return carries essentially all of the market's premium at a fraction of its variance [Cooper–Cliff–Gulen 2008; Liu–Tse 2017; Lou–Polk–Skouras 2019], and scaling exposure by the inverse of trailing realized variance raises the Sharpe of the market and of every factor [Moreira–Muir 2017] (`docs/RETAIL_QUANT_OPERATION_2026-09-07.md` §2, §8). It is beta, not alpha — but for a retail account whose alternative is holding the ETF, the question is whether holding it *only overnight* and *sized by volatility* is a better way to hold the same beta after the ETF's costs. Operating plan §4: until a Layer-3 survivor exists the book is this or nothing.

**Prior, stated before the run.** Overnight ≈ the full close-to-close premium at ≈ 60 % of its variance (annualized Sharpe up by roughly a third to a half over buy-and-hold on the published samples, before the post-publication haircut); the vol-managed variant raises the Sharpe by ×1.3–1.5 on the paper's 1926–2015 market series. On this block's 5.5 years the expected per-night mean at 0.5 bp per side is ≈ +3.8 bp (SPY) against a per-night SD ≈ 60 bp: t ≈ 2.4 — **the month-clustered t ≥ 3 floor is marginal by construction on train**, and is stated as such. **Dividends:** the panel's bars are price-only; the ex-dividend gap falls overnight, so the overnight series is *understated* by roughly the dividend yield (≈ 1.3 % / yr SPY and IWM, ≈ 0.6 % QQQ, ≈ 0.5 / 0.5 / 0.25 bp per night) and buy-and-hold by the same amount — a conservative bias against H1a and neutral for H1b. No dividend table may be fetched (LOCK-048); recorded, not corrected.

## 1. Claim (falsifiable, one sentence)
Holding SPY long from every close to the next open and flat during the session earns a positive net return per night at 0.5 bp per side with the month- and week-block intervals excluding zero and an annualized Sharpe above buy-and-hold on the same days (H1); and scaling that position by the inverse of trailing 21-day realized variance, capped at 1.5×, raises its Sharpe further (H2) — on train and again on validation.

## 2. Event definition — `code/s16_overnight.py` (`test-spec`: 8 assertions, 3 negative; `rates`; `truncate-test`)
Spec: Cooper–Cliff–Gulen 2008 (overnight = close to next open; the session = open to close); Moreira–Muir 2017 eq. (1) (weight = c / σ̂²ₜ₋₁ with c normalising the managed series to the plain series' unconditional standard deviation); cited from the operating plan §8.
- **Instruments:** SPY (primary — the hurdle is read on SPY), QQQ, IWM (reported beside). Bars from `lake/features/features_daily.parquet` (`0e71599facfe1f38`; the ETFs carry no split in the span, `adj_factor` applied regardless).
- **Position:** every trading day t with a next bar: buy at the close of t, sell at the open of t + 1 (MOC / MOO auctions in practice; the official close and open are the fills). `r_on = log(open_{t+1} / close_t)`. The last bar of a block has no position. **Long only.**
- **A1 plain:** one unit every night. **A2 vol-managed:** `σ̂²ₜ` = variance of close-to-close log returns over the 21 bars ending at t (known at the close); `wₜ = min(c / σ̂²ₜ, 1.5)`; no position on the first 20 bars of the sample (no window); **c solved on train** so that std(w·r_on) = std(r_on) (Moreira–Muir's normalisation; one fitted constant, **frozen for validation** and passed by `--frozen-c`). Cap 1.5 = the leverage a retail margin account can carry overnight with room (Reg T allows 2×); declared.
- **Costs:** 0 / **0.5** / 1.0 bp per side × the notional traded (a round trip every night: 2 × rung × |wₜ|). SPY's quoted spread is one cent on ≈ $400 (≈ 0.25 bp), IWM one cent on ≈ $200 (0.5 bp); 0.5 bp is the headline, 1.0 the stress.
- **Benchmarks on the same days:** buy-and-hold `r_cc = log(close_t / close_{t−1})`; the session `r_id = log(close_t / open_t)`; the raw overnight series. The universe median is **not** subtracted (T10's error, S14 RESULTS (4)): the claim is about the index's own premium.
- **Event rate (`rates`, read before any outcome):** train 1,381 nights per ETF (2016-07-11 → 2021-12-31), σ̂² available on 98.5 % (the first 20 bars); validation 733 nights (2022-02-01 → 2024-12-31 after the 20-bar embargo). `truncate-test` PASS (last 60 days dropped; 2,450 = 2,450 identical rows of r_on and σ̂² before the cut).

## 3. Features frozen at event
A2 only: σ̂²ₜ (prior: high variance → lower weight → higher Sharpe). No learner.

## 4. Outcomes
Per ETF and arm: net mean per night at the three rungs (headline 0.5 bp); raw mean; per-night SD; month-block, ISO-week-block and iid (diagnostic) intervals; month-clustered t; years positive; annualized Sharpe of the position, of buy-and-hold and of the session; the overnight share of close-to-close variance; max drawdown (log); mean / max weight and the share of nights at the cap (A2); PROM; hit rate. A1: the paired month-block bootstrap of Sharpe(overnight net) − Sharpe(buy-and-hold). A2: the paired bootstrap of Sharpe(managed) − Sharpe(plain) and the Moreira–Muir alpha of the managed series on the plain one (bp per night, month-block interval).

## 5. Method, arms and hurdle
- **A1 — plain, train.** **H1a:** SPY net mean > 0 at 0.5 bp with the month- and week-block 95 % intervals excluding zero, ≥ 70 % of years positive, month-clustered t ≥ 3. **H1b:** annualized Sharpe(overnight net) − Sharpe(buy-and-hold) > 0 with the paired month-block 95 % interval excluding zero. **H1 = H1a ∧ H1b.** Both are stated to be marginal on 5.5 years (§0).
- **A2 — vol-managed, train.** **H2:** SPY managed net mean > 0 and Sharpe(managed) − Sharpe(plain) > 0 with the paired month-block interval excluding zero at 0.5 bp. Reported: the Moreira–Muir alpha and its interval.
- **Validation (2022-02 → 2024-12):** each train survivor is re-run once with the frozen c; passes iff its H holds again with the sign kept. Survivors go to Layer 3 paper at the 40–50 % Sharpe haircut (operating plan §4). The holdout stays closed.
- **Deflation:** index-hold family N = 3 after the train arms (T10, A1, A2 on the same SPY quantity); DSR at N = 3 with V from those per-night Sharpes — with three near-identical trials the DSR is close to the PSR, and both are reported. There is no batch and no selection among the three ETFs: SPY is the primary by registration.
- **Stopping rule:** A1 fails H1 → A2 still runs (H2 is a separate claim about sizing) but nothing enters the book; both fail → CEMETERY. **MinBTL:** N = 3 → ≈ 1.2 years at SR 1; the block clears.

## 6. Data & code
Features `0e71599facfe1f38`; `code/s16_overnight.py` **`9ed2c42d2d025084`** (imports `s12_exits.py f17b611848618fa5` for the blocks and the cluster bootstrap). Outputs `out/s16_{A1,A2}_{train,valid}.json`. Refuses without `--i-have-a-ledger-row`; validation of A2 refuses without the frozen c; holdout refused.

## 7. What would kill it
1. H1a fails at 0.5 bp → the overnight premium on this block is inside noise after the ETF's own cost; the book stays empty.
2. H1a holds and H1b fails → the overnight hold is not a better way to hold the beta; buy-and-hold is the null and wins.
3. H2 fails → the sizing rule adds nothing here (Moreira–Muir's gains are largest across crises; 2016–2021 holds one).
4. Train holds, validation fails → recorded; 2022–2024 is the post-publication sample for the overnight literature.
5. The result rests on 2020 → the year table and the HHI show it; the operator reads it as such.

## 8. Blocks and holdout
Train 2016-07 → 2021-12; validation 2022-02 → 2024-12 (20-bar embargo); holdout 2025-01 → 2026-06, opened once by the operator with its own ledger row.

## 9. Checklist (a)–(o)
**(a)** the benchmark is buy-and-hold on the same days (the index's own drift is the thing measured, so detrending would remove the object — S14 (4)); the session return is the position-bias control. **(b)** four rows, arm × block; family named. **(c)** single tests; t ≥ 3 on the month unit. **(d)** no learner. **(e)** no re-fit; c frozen. **(f)** no grid (window 21 and cap 1.5 declared; c solved, not scanned). **(g)** 1,381 nights on train, ≥ 120 per year; 5.5 years with bull, bear and sideways. **(h)** no batch. **(i)** month- and week-block intervals; iid as a diagnostic. **(j)** §5. **(k)** MOC / MOO fills at the official prints; three rungs; cost × notional. **(l)** `truncate-test` PASS. **(m)** three parameters (21, 1.5, c). **(n)** a premium harvest, not a momentum or reversal rule: time exit at the open, no stop. **(o)** spec named; `test-spec` with three negatives (no position on the last bar, no weight before 21 bars, the embargo); event rate above.
