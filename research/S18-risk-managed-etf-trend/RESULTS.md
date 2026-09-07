# S18 — The ETF trend book · RESULTS (append-only)

## Run 1 — 2026-09-07 late · Arm A1 on train · ledger row 1 · directional batch 30 · **dead on train: the sign subtracts 0.70 of Sharpe from the vol-scaled long book; A2 not charged**

**Setup.** Code `s18_tsmom.py d17c8753f5f271dd` on features `0e71599facfe1f38`; 19 ETFs; 53 held months 2017-08 → 2021-12 (the 252-bar lookback eats the first year); sign of the 252-bar return × 10 % / σ̂₆₀, capped 2×; next-open fills; monthly; 0 / **0.5** / 1.0 bp per side of turnover (mean turnover 0.28 per month, mean |w| 0.87 per asset, 71 % of positions long).

| series | mean bp/month | SD | SR ann. | iid 95 % CI | 3-month-block CI | years > 0 | max DD (log) | total | gross lev. |
|---|---|---|---|---|---|---|---|---|---|
| **the book (sign × vol-scale), 0.5 bp** | **+1.4** | 169 | **0.03** | [−44.7, +45.4] | [−42.5, +43.9] | 2/5 | −0.155 | 0.0 % | 0.87 |
| the book, 0 bp / 1.0 bp | +1.5 / +1.2 | 169 | 0.03 / 0.03 | — | — | 2/5 | −0.155 | 0.0 % | 0.87 |
| B1 vol-scaled long-only | +46.4 | 222 | **0.72** | [−15.2, +98.6] | — | 4/6 | −0.142 | +31 % | 0.90 |
| B2 unscaled sign (S14's T8) | −12.9 | 245 | −0.18 | [−80.1, +49.4] | — | 2/5 | −0.278 | −8 % | 1.00 |
| B3 equal-weight buy-and-hold | +91.2 | 368 | **0.86** | [−1.5, +177.9] | — | 5/6 | −0.213 | +73 % | 1.00 |

Years of the book: 2017 (5 months) +5.2 %, 2018 −3.5 %, 2019 −0.7 %, 2020 −6.6 %, 2021 +6.4 %. Paired Sharpe differences: book − B1 **−0.70 [−2.15, +0.73]**; book − B2 +0.21 [−0.23, +0.72]; book − B3 −0.83 [−2.24, +0.82]. Per-asset total contribution over the 53 months (bp of book return): XLK +204, QQQ +188, XLV +106, XLY +96, DIA +91, SPY +85, IEF +79, XLB +55, TLT +21; IWM −19, UUP −20, XLP −34, XLI −37, GLD −54, RSP −64, XLU −69, XLE −85, **XLF −219, HYG −246**. The 8-asset core book (descriptive): +1.4 bp per month, SR 0.04, 2/5 years.

**H1 on train:** mean > 0 ✓ (by 1.4 bp); intervals ✗; Sharpe ≥ 0.5 ✗ (0.03); years ≥ 70 % ✗ (2/5). **Fails on three of four; A2 not charged.**

**Reading.** (1) **The sign is the problem, not the sizing.** Vol-scaling on its own (B1) held a 0.72 Sharpe over the block with the smallest drawdown of the four; putting the 12-month sign in front of it removed all of it (−0.70 of Sharpe, the book flat over 4.4 years). The unscaled sign (B2, S14's T8) was worse still, −0.18 — so the scaling adds +0.21 over the sign, and the sign subtracts far more than that from the long book. (2) **Where it lost:** 2020 (−6.6 %: the March reversal whipsawed a rule that had gone short in April and long again by summer — the crash it is supposed to avoid, it entered late and exited late) and the two credit and financial ETFs (HYG −246 bp, XLF −219 bp), which spent 2018–2020 crossing their 12-month line. (3) **The prior did not survive the set.** The literature's Sharpe rests on fifty-odd futures across commodities, rates and currencies with low mutual correlation; twelve of these nineteen are US equity slices of one trend, and on 2017–2021 the only trend was up — buy-and-hold (B3, 0.86) beat everything. The 8-asset core does not rescue it (SR 0.04). (4) Costs are irrelevant here (0.2 bp a month between rungs). (5) The reachability warning in HYPOTHESIS §0 never came into play: the study died on sign and Sharpe, not on the interval.

**Disposition.** Kill #1 and #4 → **CEMETERY**, directional 30; validation not opened. The honest product of this study is B1, the vol-scaled long ETF book — which is a sizing rule on beta, S16 A2's cousin, and would be a new registration (index-hold family) if the operator wants the book's beta held that way; the drawdown numbers are recorded above for that decision.
