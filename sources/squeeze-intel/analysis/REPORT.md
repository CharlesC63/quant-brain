# Squeeze Intel archive — analysis report

21 issues, 2026-07-27..08-25 (schema 1.0.0 ×5, 1.1.0 ×8, 1.2.0 ×2, 1.3.0 ×6). Scripts `build_picks.py`, `grade_model.py`, `ledger.py`, `levels.py`; full tables in `*_out.md`, `univariate.csv`, `schema_diff.md`.

## 0. Schema differences (corrections to SCHEMA.md)

- **1.0.0 (Jul 27–31)**: **no `portfolio_options` block**, no `portfolio.closed`; cumulative `portfolio.summary.{wins,losses,avg_return_*}`; `active[]/pending[]` carry `entry_class` ("bplus_promotion") and `bplus_upgraded` (dropped later).
- **1.1.0**: adds `portfolio_options` (closed window 31–42 legs), `grade_overridden/override_reason` (once); still no `portfolio.closed`.
- **1.2.0+**: `picks[].source="195m"` display-only rows (grade, no score), `intraday_badge`, `trade.tos_order`, `portfolio.closed[]` (rolling 12) + `closed_leg_stats`, `swing_health`; options window shrinks to 12.
- **1.3.0**: `trade.risk_reward{}`, `changes_from_yesterday.removed_pending/removed_portfolio` (reason codes), `active[].time_stop_watch`.
- Grades are **A+, A, B+, B, C, D, F**. Bands hold on all 274 scanner rows: A+ 14, A 9–12, B+ 5–8, B 1–4, C −2..0, D −4..−3. **F is an override** (scores −3..7). `sqz_d.compression` is always 2.

## 1. Picks table

`picks.csv`: 301 rows = 274 `scanner` + 27 `195m`; **117 unique scanner tickers** (effective n ≈ 117).

| grade | 1.0.0 | 1.1.0 | 1.2.0 | 1.3.0 | scanner | +195m |
|---|---|---|---|---|---|---|
| A/A+ | 13 | 33 | 9 | 11 | 66 | 93 |
| B+ | 26 | 73 | 8 | 21 | 128 | 128 |
| B | 28 | 9 | 3 | 4 | 44 | 44 |
| C/D/F | 21 | 10 | 0 | 5 | 36 | 36 |
| total | 88 | 125 | 20 | 41 | 274 | 301 |

## 2. Reverse-engineering the grade / score

**(a) Univariate** — mean by grade and Spearman ρ with score ("clean" = er_days ≥ 14, n=209). cp_oi +0.2; pct_52w_range, short_float, gex_dir, cwall distance, sqz_w/m ≈0:

| feature | A | B+ | B | C/D/F | ρ all | ρ clean |
|---|---|---|---|---|---|---|
| pc_vol | 0.35 | 0.83 | 1.57 | 3.40 | **−0.44** | **−0.48** |
| er_days | 78 | 74 | 34 | 8 | +0.52 | +0.10 |
| skew pts | −3.7 | 7.6 | 15.6 | 21.3 | −0.34 | −0.37 |
| iv_hv | 1.04 | 1.06 | 1.25 | 1.51 | −0.39 | −0.11 |
| gamma_flip dist (exp_mv) | 2.8 | 2.1 | 1.3 | 1.5 | +0.31 | +0.29 |
| net_gex (signed log) | 13.5 | 11.7 | 11.3 | 8.1 | +0.25 | +0.28 |
| flow BULL share | 0.21 | 0.06 | 0.02 | 0.08 | +0.22 | +0.28 |
| compress | 0.93 | 0.96 | 0.99 | 0.96 | −0.09 | −0.03 |

**(b) Models.** OLS on score, 274 rows: R² 0.77 (adj 0.75), residual sd 1.6 pts. Compact 8-feature version (R² 0.74; ticker-grouped 5-fold CV R² 0.53):

`score ≈ 10.3 − 4.9·[er_days<14] − 0.70·ln(pc_vol) − 2.6·compress − 1.0·iv_hv − 0.01·skew − 1.3·[skew missing] − 2.2·[net_gex<0] + 2.1·[BULL]`

Clean rows: R² 0.59, grouped-CV R² 0.30 — a hidden per-name input remains; the text names relative-strength percentile ("99.33 RS"), not exported. **Within-ticker first-difference OLS** (157 consecutive-night pairs, removes fixed per-name inputs): R² 0.63; Δskew −0.038/pt (t −6.0), Δln pc_vol −0.65 (t −5.5), Δer<14 −4.4 (t −7.3), Δcompress −6.5 (t −2.8), Δiv_hv −4.2 (t −3.6), ΔBULL +2.1 (t 4.3); Δnet_gex sign n.s. Ordinal logit on grade (standardized z): er<14 −31, iv_hv −10, pc_vol −9, BULL +5.9, net_gex<0 −3.8, compress −3.8, skew −3.3; 61% in-sample. Depth-3 tree splits on er_days ≤ 2.5, then pc_vol and skew; grouped-CV accuracy 0.59 vs majority-class 0.47.

**(c) Hypotheses.**

| hypothesis | verdict | evidence |
|---|---|---|
| er_days<14 → C | **Revised: ≤2 → F deterministic; 3–13 a penalty, forced C only from 1.1.0** | er ≤2 → F 17/17. er 3–13: Aug 5/5 C/D, no A/B+/B inside 19 days; Jul 43 rows → B 25, C 10, B+ 5, D 2, A 1 (≈ −5 pts). C is a real band (≤0): SBCF was C twice at er_days 87 (pc_vol 6.3, net_gex<0). |
| iv_hv>1.3 penalized | **Conditionally** | All rows 2.8 vs 6.5 (p 1e-7), driven by earnings names; clean 6.1 vs 7.3 (p 0.18). Coefficient −1.0 (all) to −3.8 (clean), within-ticker −4.2 (t −3.6): continuous, not a step. Cheap IV not rewarded (p 0.40). |
| deeper compress rewarded | **Only after controls** | Univariate ρ −0.09 (first appearance −0.20, p 0.03); controlled: 0.1 deeper ≈ +0.3–0.5 pts (t −4.2; within-ticker −2.8). |
| BULL flow rewarded | **Yes, stronger** | Clean 9.4 vs 7.0 (p 5e-5); +2.1 pts in OLS and within-ticker (t 4.3). MIXED vs QUIET n.s. (p 0.29). n(BULL)=26. |
| net_gex<0 penalized | **Cross-section yes; within-ticker n.s.** | Clean 4.1 vs 7.4 (p 5e-5, n 12); −1.9..−2.2 pts; one A with net_gex<0 in 274 rows. |
| *unhypothesised:* pc_vol | **Dominant driver, holds** | Clean pc_vol>1 vs ≤1: 4.9 vs 7.9 (p 7e-15); ≈ −0.7 pt per doubling; within-ticker t −5.5. |
| skew / sqz_m | penalized | skew −0.01..−0.03/pt, missing skew −1.2; monthly coil −0.4/level (p 0.01). Weekly, cwall distance, gex_dir, short_float, 52w range, cp_oi add nothing once pc_vol is in. |

**Caveats.** 274 rows / 117 names / 21 nights; 17 negative-GEX, 26 BULL rows. Residual sd 1.6 pts ≈ one band.

## 3. Portfolio performance

**Stock legs.** `portfolio.closed` exists only from 08-14 as a rolling 12-leg window; 1.0.0/1.1.0 expose only cumulative counts (52 legs / 37 wins / 3.5% on 07-27). Union across 8 issues = 26 keys, 2 **restatements** (FTNT, ILMN evictions booked at the 08-18 close, re-booked as 08-19 open fills; ILMN −2.4% → +4.2%). Final ledger 24 legs, closed 08-04..08-20:

| slice | n | win% | mean% | median% | size-wtd% |
|---|---|---|---|---|---|
| all final legs | 24 | 75.0 | 3.31 | 2.00 | 1.62 |
| grade A | 17 | 64.7 | 1.88 | 1.30 | |
| grade B+ | 7 | 100 | 6.77 | 2.90 | |

By exit: T1/partial 8 legs 100% +7.1%; final target 2 +12.5%; trail-after-partial 5 +0.7%; time stop 3 +1.8%; evicted 3 −0.4%; stop hit 2 −4.2%. Median hold 10 days; 2.0× legs win 33%.

**Reconciliation.** Newsletter cumulative stats moved 58 legs/42 wins (08-04) → 81/59 (08-20) ⇒ 23 new legs, 17 wins, mean 3.2–3.8%. Our 23 legs closed 08-05..08-20: 17 wins, mean 3.33% — exact on count and wins. `closed_leg_stats` is a per-leg mean (each partial its own leg), not size-weighted.

**Options legs.** Absent in 1.0.0; in all 16 August issues. Union 65 legs closed 06-04..08-20, 1 restated; dedupe key ticker+leg_group_id+fill+close+reason family.

| slice | n | win% | mean% | median% | $ total |
|---|---|---|---|---|---|
| all | 64 | 53.1 | +7.0 | +3.9 | +26,825 (PF 1.93) |
| long_call (default) | 54 | 55.6 | +9.0 | +4.5 | +25,197 |
| call_debit_spread (deep_dive) | 10 | 40.0 | −3.7 | −7.1 | +1,628 |

By month: Jun +$29.1k (14 legs, 71% win), Jul −$6.6k (15, 47%), Aug +$4.3k (35, 49%; ex-LLY −$8.1k). T1 partials 19 legs 95% win +33%; stop hits 10 legs −36%, −$16.7k; evictions 5 legs, all losers. 38/64 legs exceeded the $2,500 budget.

**Look-ahead.** Issues generate ~16:35 CT; entries are *next-session limit orders* a mean 3.8% (median 3.0%) below the close (123 pending rows), cancelled after 5 sessions or if the squeeze fires unfilled (DINO). Published results condition on a pullback fill and drop runners.

## 4. Level validation

- GEO 08-24 and 08-25: cwall 35 / pwall 29 = SpotGamma Equity Hub exactly (07-27..08-05: 33/30). Confirms cwall/pwall = SpotGamma walls.
- Spot sits median 5.4% below cwall (0.47 exp_mv) and 13.6% above pwall; 32 rows pinned within 0.1 exp_mv of cwall.
- **Broken walls at publication: 3/274** — DOC 07-27 (22.52 vs 22.5, B), CRL 08-05 (260.72 vs 260, F), RLAY 08-25 (20.57 vs 20, B). None below the put wall.
- gamma_flip missing on 95 rows; 43 rows have it >25% below spot (GEO 10.4 vs 32) — low confidence. 6 rows below the flip, all B/B+.

## 5. Changes vs the 16-issue run

- n: 186 → 274 scanner rows, 81 → 117 tickers. Compact OLS R² 0.71 → 0.74; grouped-CV R² 0.60 → 0.53 (all rows), 0.28 → 0.30 (clean).
- **pc_vol holds**: clean ρ −0.52 → −0.48; coefficient −0.79 → −0.70 per ln unit; within-ticker t −4.3 → −5.5.
- **Earnings rule weakened**: ≤2 days → F still 17/17, but 1.0.0 grades 3–13-day names mostly B (only 12/43 C/D) and once A; the "no A/B+/B inside 14 days" pattern is a 1.1.0+ behaviour (or a change in what the scan publishes — August has zero rows with er_days 7–18).
- All-row coefficients shrink (compress −3.9 → −2.6, iv_hv −3.0 → −1.0) because July C/D/F rows are noisier; clean-row and within-ticker coefficients are unchanged or larger. BULL +1.7 → +2.1; net_gex<0 −1.6 → −2.2.
- Tree now beats baseline (0.59 vs 0.47). New broken wall: DOC 07-27.

## 6. What would be needed

1. **≥40 issues** spanning a negative-gamma tape. 2. **The RS input** (per-ticker residual offsets, worth 2–4 pts). 3. **OHLCV forward returns** per pick: next-day open/low (would the limit fill?), 5/10/20-day returns, MFE/MAE, first touch of cwall/pwall/stop — only then can grade be tested as a *predictor*. 4. **Full closed history**: 52 pre-07-27 legs exist only as counts. 5. **Wall-breach labels**: none at publication.
