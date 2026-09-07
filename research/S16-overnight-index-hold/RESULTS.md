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

## Run 2 — 2026-09-07 late · Amendment 1: IWM as the primary (A3 plain, A4 vol-managed), train re-read then validation · ledger rows 3–6 · index-hold family 7 · **the IWM lead dies on validation: the sign holds, the intervals do not; the overnight premium on SPY was nearly absent in 2022–2024**

**Setup.** Code `s16_overnight.py 75f957fc2b8592ff`, `--primary IWM`; every deflation at N = 3 with the variance of the three ETFs' per-night Sharpes (the selection null); A4 with the frozen train c (IWM 3.6057e-4). Train 1,381 nights, validation 733 (2022-02-01 → 2024-12-31). Gate on validation (Amendment 1, DG-11 form): mean > 0 with the month- and week-block intervals excluding zero, ≥ 2 of 3 years, selection DSR ≥ 0.95, and H1b (Sharpe over buy-and-hold, paired interval clear) for paper.

**Train re-read (the numbers of Run 1, now with the selection deflation):** IWM plain +7.44 bp a night net, month [+1.34, +12.74], week [+2.96, +11.70], 6/6 years, Sharpe 1.270 vs 0.494 buy-and-hold, difference +0.78 [+0.17, +1.57] — the DG-11 gate and H1b both hold; selection DSR 0.990. IWM vol-managed +9.00, month [+3.70, +14.30], t 3.33, Sharpe 1.536; DSR 0.999; H2 (over plain) +0.27 [−0.31, +0.79] not clear.

**Validation (the test):**

| ETF | arm | net bp/night | raw | month CI | week CI | t (month) | years | SR ann. | B&H SR | session bp (SR) | SR diff [paired CI] | gate | paper |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **IWM** | **A3 plain** | **+2.58** | +3.58 | [−3.21, +8.72] | [−3.93, +8.37] | 0.85 | 2/3 | 0.476 | 0.139 | −2.21 (−0.30) | on − B&H **+0.34 [−0.78, +1.48]** | **fails** | no |
| IWM | A4 vol-managed | +4.12 | +5.48 | [−3.91, +12.16] | [−4.30, +12.06] | 1.01 | 2/3 | 0.575 | 0.139 | — | managed − plain +0.10 [−0.10, +0.29]; alpha +0.78 [−0.67, +2.16] | fails | no |
| SPY | plain (beside) | +0.36 | +1.36 | [−3.86, +4.42] | [−4.12, +4.64] | 0.17 | 2/3 | 0.088 | 0.519 | +2.30 (+0.41) | −0.43 [−1.39, +0.49] | — | — |
| SPY | vol-managed (beside) | +1.19 | +2.64 | [−4.73, +6.99] | — | 0.40 | 2/3 | 0.210 | 0.519 | — | managed − plain +0.12 [−0.01, +0.28]; alpha +0.70 [−0.05, +1.53] | — | — |
| QQQ | plain (beside) | +1.05 | +2.05 | [−3.88, +6.07] | — | 0.41 | 2/3 | 0.197 | 0.499 | +2.65 (+0.34) | −0.30 [−1.23, +0.61] | — | — |
| QQQ | vol-managed (beside) | +4.55 | +5.82 | [−0.92, +10.52] | [−2.19, +10.69] | 1.56 | 2/3 | 0.741 | 0.499 | — | **managed − plain +0.55 [+0.25, +0.84]; alpha +3.41 [+1.65, +5.13]** | — | — |

Selection DSR on validation: A3 0.698, A4 0.722. Overnight share of close-to-close variance on validation 0.33–0.35 (0.39–0.46 on train).

**Reading.** (1) **IWM kept its shape and lost its size.** The session was negative again (−2.2 bp a day), the overnight hold's Sharpe was three times buy-and-hold's (0.48 vs 0.14), and the mean fell from +7.4 to +2.6 bp a night, which on 733 nights is a t of 0.85; the paired Sharpe difference, +0.34, has an interval of [−0.78, +1.48]. The pattern replicated in sign and failed every interval. **The gate fails; the lead dies.** (2) **The SPY overnight premium was nearly absent in 2022–2024**: +0.36 bp a night net against +2.3 bp a day in the session; the overnight share of variance fell to a third. Post-publication decay of a well-known effect [McLean–Pontiff 2016], on schedule; the plan's expectation for the slow index studies was the opposite, and this is the correction. (3) **The one thing that replicated in sign on every series and both blocks is the sizing rule, not the timing.** Vol-managing raised the point Sharpe of the overnight hold on all three ETFs on train (+0.47 / +0.26 / +0.27) and on validation (+0.12 / +0.55 / +0.10), six of six, with one interval clear (QQQ on validation, +0.55 [+0.25, +0.84], alpha +3.4 bp a night [+1.65, +5.13]). It was never registered as the claim on validation for SPY (H2 failed on train, so SPY's A2 was not charged there) and QQQ is a reported series; it is a lead for a registration of the sizing rule on its own — on a *held* beta, not an overnight one — and nothing more here.

**Disposition.** **CEMETERY** for the IWM arms (index hold 4–7 charged); no paper trade; Layer 3 stays empty. Recorded leads, each a new registration if pursued: the inverse-variance sizing of a held index position as a rule about drawdown and Sharpe (six of six positive, one interval clear); nothing on the overnight timing.
