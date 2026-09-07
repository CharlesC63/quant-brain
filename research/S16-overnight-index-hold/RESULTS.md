# S16 — The overnight index hold · RESULTS (append-only)

## Run 1 — 2026-09-07 · Arms A1 (plain) and A2 (vol-managed) on train · ledger rows 1–2 · index-hold family 3 · **H1 and H2 both fail on SPY; IWM shows the literature's pattern; validation not opened**

**Setup.** Code `s16_overnight.py 9ed2c42d2d025084` on features `0e71599facfe1f38`. SPY (primary), QQQ, IWM; 1,381 nights each, 2016-07-11 → 2021-12-31; long at every close, flat at the next open; costs 0 / **0.5** / 1.0 bp per side × notional; benchmark buy-and-hold on the same days; A2 weight = min(c / σ̂²₂₁, 1.5), c solved on train (SPY 3.53e-4, QQQ 3.21e-4, IWM 3.61e-4 in daily-variance units, i.e. w = 1 at ≈ 30 % annualized volatility). Bars are price-only: the overnight series is understated by the dividend yield (≈ 0.5 bp per night on SPY and IWM, 0.25 on QQQ), recorded not corrected.

**A1 — plain (net at 0.5 bp per side; bp per night; month-block 95 % CI):**

| ETF | net mean | raw | SD | month CI | week CI | t (month) | years > 0 | SR ann. | buy-and-hold SR | SR diff [paired CI] | session mean (SR) | max DD (log) hold / B&H | overnight share of variance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **SPY** | **+3.79** | +4.79 | 78 | [−2.09, +8.37] | [−0.06, +7.19] | 1.42 | 6/6 | 0.768 | 0.795 | **−0.03 [−0.67, +0.95]** | +1.03 (0.21) | −0.35 / −0.42 | 0.46 |
| QQQ | +5.31 | +6.31 | 85 | [+0.28, +9.89] | [+1.16, +8.97] | 2.16 | 6/6 | 0.989 | 1.075 | −0.09 [−0.75, +0.81] | +2.98 (0.47) | −0.32 / −0.34 | 0.39 |
| IWM | +7.44 | +8.44 | 93 | [+1.34, +12.74] | [+2.96, +11.70] | 2.56 | 6/6 | **1.270** | 0.494 | **+0.78 [+0.17, +1.57]**, p 0.008 | **−3.78 (−0.56)** | −0.35 / −0.55 | 0.40 |

SPY: hit 0.573, skew −3.3, kurtosis 52 (the March 2020 gaps); total log return of the overnight hold +0.52 against +0.80 buy-and-hold. **H1a fails** (month interval through zero, t 1.42); **H1b fails** (the overnight Sharpe equals buy-and-hold's). On QQQ the same. On IWM both the mean and the Sharpe advantage clear their intervals — IWM was registered as a reported series, not the primary, so this is a lead and not a result.

**A2 — vol-managed (SPY primary):**

| ETF | net mean | month CI | t (month) | SR ann. managed | SR plain (same nights) | SR diff [paired CI] | MM alpha bp/night [CI] | β | mean w | nights at the cap | max DD managed / plain | skew, kurt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **SPY** | **+6.11** | [+2.05, +10.69] | 2.77 | **1.238** | 0.768 | **+0.47 [−0.35, +1.07]**, p 0.68 | +3.06 [−0.97, +5.74] | 0.81 | 1.42 | 90 % | **−0.22 / −0.35** | −0.6, 10 |
| QQQ | +6.72 | [+2.20, +11.26] | 2.91 | 1.253 | 0.989 | +0.26 [−0.46, +0.89] | +2.31 [−1.73, +5.46] | 0.83 | 1.34 | 75 % | −0.19 / −0.32 | −0.8, 8 |
| IWM | +9.00 | [+3.70, +14.30] | **3.33** | 1.536 | 1.270 | +0.27 [−0.31, +0.79] | +2.95 [−0.71, +5.88] | 0.81 | 1.37 | 80 % | −0.26 / −0.35 | +0.4, 26 |

**H2 fails on SPY:** the paired month-block interval of the Sharpe difference includes zero. DSR at the index-hold family's N = 3 (T10, A1, A2 on the same per-night quantity): A1 0.917, A2 0.991 — these read the mean against zero and are not the hurdle.

**Reading.** (1) **On 2016–2021 the overnight hold of SPY did not beat holding SPY.** It earned 83 % of the close-to-close mean at 46 % of the variance, but the session was positive too (+1.0 bp a day on SPY, +3.0 on QQQ), so the Sharpe of overnight-only equalled buy-and-hold's. The published pattern (a flat or negative session) appeared only on **IWM**, where the day session lost 3.8 bp and the overnight hold's Sharpe was two and a half times buy-and-hold's with an interval clear of zero. (2) **The vol-managed variant is the paper's shape and this block cannot prove it.** With c set to match the plain series' standard deviation, the 1.5× cap binds on 90 % of nights: the managed series is ≈ 1.4× the plain one that de-levers in the high-variance months. That cut SPY's worst drawdown from −35 % to −22 % (log) and removed the crash tail (skew −0.6 and kurtosis 10 against −3.3 and 52), and it added 0.47 to the annualized Sharpe — but 5.5 years of one crisis give a paired interval of [−0.35, +1.07]. Moreira–Muir's gains come from many crises across ninety years; a decade holds one. (3) **Costs are not the story here**: the whole gap between the 0 and 1 bp rungs is 2 bp a night. (4) Dividends would add ≈ 0.5 bp a night to every overnight number on SPY and IWM; SPY's net would be ≈ +4.3 bp — still under the floor.

**Disposition.** Both hurdles fail on the primary under the registered rule → **CEMETERY** with the count (index hold 2, 3); no validation run. Two leads are recorded for the operator, each a new registration if pursued: the **IWM** overnight hold (the literature's pattern, +0.78 Sharpe over buy-and-hold with an interval clear of zero — and the least liquid of the three ETFs; one of three series, so any registration is deflated at N = 3), and the **vol-managed hold as a drawdown rule rather than a return rule** (the −22 % against −35 % is the thing a retail account with one crisis in it cares about, and it is not a hypothesis this study registered). Layer 3 stays empty: the operating plan's "the overnight index hold, vol-managed, if S16 survives — or nothing" resolves to nothing on this block.
