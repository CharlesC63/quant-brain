# S4 — Results (append-only)

## Run 1 — 2026-09-03 · index-level classifier, SPY/SPX complex, 2016-07 → 2026-06 · ledger #1
**Setup (per the run-1 amendment).** Daily features known at the prior close: S2 gamma regime and distance to Zero Gamma; VIX, VIX/VIX3M, VVIX, SKEW (CBOE mirror); SPY 8/13/21 stack with slope, close vs SMA50, extension in ATR, 8–21 zone, BB/KC squeeze with tier-2 flag, ADX(14), IV/RV (`atm_iv_30d / hv_20d`), OPEX week. Three classifiers: **v0** (the playbook §11.2 precedence rules, index rows), **Regime Detector v10.2** (the operator's ToS study rules), and a **learned table** (per walk-forward window, the family with the best in-sample mean per v0 row). Four trade families with outcomes in daily-SD units, drift-adjusted: LONG (+10-day return), SHORT (−), PREMIUM (1 − realized₁₀/implied), FADE (−sign of the prior 5-day move × 5-day return); FLAT = 0. Walk-forward E = 3 years, T = 6 months, 13 test windows 2020-01 → 2026-07, purge 10 days. Code `code/s4_classifier.py`; table `s4_daily.parquet` (2,500 days).

**Label distributions.** v0: row 1 (positive gamma, bull stack) 48.6%, row 13 (VIX > 30 or backwardation) 17.3%, row 8 (negative gamma, bear stack) 11.5%, row 7 8.1%, rows 2/3/4a/6 3–4% each, 4c 1.2%, 9 and 4b ≈ 0. v10.2: BullQuiet 57.9%, Bear 20.3%, BullVol 14.2%, Crisis 6.4%, Neutral 1.2%. Best-family frequency (day-level argmax): LONG 32%, SHORT 30%, FADE 22%, PREMIUM 15%. No row exceeds the 60% kill line; both classifiers are dominated by one bull row.

### Routing test — hurdle NOT MET for v0 and for v10.2
| measure (mean over 13 OOS windows) | baseline "overall best" | v0 | v10.2 | learned table | PREMIUM always | LONG always | oracle |
|---|---|---|---|---|---|---|---|
| routing accuracy (day-level argmax) | 0.253 | 0.271 | 0.299 | 0.251 (IS 0.369, WFE 0.68) | — | — | 1.0 |
| return-weighted: mean outcome of the routed family, SD/day | −0.023 | −0.051 | −0.067 | **+0.057** | **+0.051** | −0.071 | +0.842 |

v0 beats the baseline on accuracy in 6/13 windows (5 by ≥ 5 pp); on return-weighted outcome its advantage over the baseline has a day-block CI excluding zero in 1 window (positive) and 3 windows (negative). v10.2 is the best on raw accuracy (+4.6 pp over baseline) and the worst on return-weighted outcome. **The learned table converges on "sell premium almost everywhere" and matches PREMIUM-always; neither rule classifier adds value over that single rule.** The four-way day-level argmax is a noisy target (chance = 25%); the return-weighted measure is the one to read.

### What the data does support — per-row conditional means with day-block 95% CIs (whole sample)
| state | n | LONG | SHORT | PREMIUM | FADE | read |
|---|---|---|---|---|---|---|
| row 1 · +gamma, bull stack (≡ v10 BullQuiet) | 1,096 | −0.10 [−0.22, +0.01] | +0.10 | **+0.11 [+0.06, +0.16]** | **−0.08 [−0.16, −0.02]** | the default state: short premium works; fading the 5-day move loses; drift-adjusted long is nothing (the long edge *is* the drift) |
| row 4a · +gamma, bull stack, tier-2 squeeze | 63 | +0.22 [−0.01, +0.45] | −0.22 | **+0.22 [+0.11, +0.31]** | −0.12 | the squeeze state is a premium-selling state (S1 again); long is borderline |
| row 6 · +gamma, flat stack, ADX < 20, VIX < 20 (routed IC) | 91 | **−0.32 [−0.64, −0.08]** | **+0.32 [+0.07, +0.65]** | +0.02 | +0.15 | quiet ranges in positive gamma resolved *down* over 10 days in this decade; the IC edge is nil here |
| row 7 · +gamma, flat stack, VIX 20–30 or IV rich | 183 | −0.07 | +0.07 | +0.10 [−0.00, +0.16] | −0.03 | weakly premium |
| row 8 · −gamma, bear stack (routed SHORT) | 259 | +0.17 [−0.04, +0.37] | −0.17 | 0.00 | −0.01 | **shorting a bear stack in negative gamma has no edge** (weakly wrong); nothing here is reliable |
| row 13 · VIX > 30 or backwardation (≡ v10 Crisis) | 391 / 144 | 0.00 / +0.13 | 0.00 | −0.07 / **−0.19 [−0.52, −0.01]** | **+0.14 [+0.03, +0.23] / +0.25 [+0.08, +0.38]** | crisis: fade the 5-day move, do not sell premium |
| v10 BullVol | 319 | +0.11 | −0.11 | **+0.14 [+0.05, +0.22]** | −0.02 | premium again |
| −gamma × any stack (all) | 827 | +0.16 / −0.15 / +0.15 by stack, none significant | | −0.08 / +0.03 / +0.07 | +0.09 / +0.02 / −0.02 | negative gamma is where no family has a reliable edge; premium is the one that is reliably *not* there |

## Reading
1. **Neither the playbook's v0 rule table nor Regime Detector v10.2 routes better than "sell premium every day."** Over 2016–2026 the only family with a positive drift-adjusted expectancy across most of the sample is short premium, and it is concentrated in positive gamma (S2); the classifiers' extra rows (bear → SHORT, range → IC, crisis → FLAT) either have no edge or the wrong sign. A 13-row router is not supported by an index-level test; a 3-state one is: **positive gamma → short premium (and don't fade); crisis/backwardation → fade, no premium; negative gamma otherwise → nothing reliable, size down.**
2. **The bear rows are the weak spot of every taught regime model.** "Bear stack + negative gamma → short" lost weakly (LONG +0.17); v10.2's Bear routes SHORT with SHORT −0.04. In a decade of V-bottoms, bear labels were entry points, not short signals — and that is exactly the survivorship the pre-registration warned about (kill criterion (7): "fires below Zero Gamma cluster in drawdowns"). A 2007–2016 extension is required before trusting *either* sign. Source for 2007–2016 SPY spot (reconciled 2026-09-04 with PROGRAM_REVIEW §2): the strikes-implied delta-0.5 forward of S2 Run 1 (median +0.03% vs bars close, 5–95% −0.27%/+0.36%); that error band is carried into S4-ext and stated beside every 10-day return.
3. **Fading works only in crisis.** FADE is negative in the default state and positive (+0.14 to +0.25 SD) when VIX > 30 or the curve is inverted — the day-trade-only, fade-at-levels reading of row 13 survives; the "sell premium in high IV" reading does not.
4. The learned table's WFE of 0.68 with OOS equal to PREMIUM-always says the routing table has one stable cell, not thirteen. Pardo's "congested" class and Chan's per-system VIX flip remain untested because the systems are not ported.

## Disposition
- v0 as a router: **hurdle not met** (return-weighted below baseline; accuracy +1.8 pp). v10.2: **hurdle not met** (accuracy +4.6 pp, return-weighted worst). → CEMETERY entries for both routing claims.
- Surviving, CI-supported rules go to `docs/REGIME_PLAYBOOK.md` §11 as *measured* replacements for the rows they contradict (rows 1, 4a, 6, 8, 13); the 13-row table stays as the *structure* vocabulary but its routing is no longer claimed.
- Next: (i) 2007–2016 extension with a chain-derived SPY price (or a bars source), so the bear rows see 2008 and 2011; (ii) per-system routing once ≥ 4 systems are ported (the registered S4); (iii) S6 intraday, where the vendor's gamma-direction story lives. *(2026-09-04: (ii) and (iii) are superseded — the ports are retired and S6 is narrowed and run last, PROGRAM_REVIEW §2/§5; (i) is the registered next run, HYPOTHESIS run-2 amendment.)*
