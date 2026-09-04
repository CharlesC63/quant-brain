# S2 — Dealer-gamma regime proxy from ORATS open interest, and its effect on squeeze fires
Status: **RUN 2026-09-03 — proxy built 2007→2026 (A′ internal validity strong); (A) PARKED - no post-2026-06-24 chain data will be bought until the system proves out (QDP s7, 2026-09-03); the 26-issue Squeeze Intel archive (2026-07-27 -> 09-02) is retained as the ground truth for the day it is; (B) run 2 WITHDRAWN as untested (Amendment 2 — wrong event); (B)-v2 run 4 on the taught fire falsified/reversed → CEMETERY; see RESULTS.md** · Registered: 2026-08-27 · Owner: operator · Trial budget: ≤ 8 variants (placeholder)

## 1. Claim
(A) A net-gamma-by-strike series rebuilt from ORATS EOD open interest under the index convention (calls → dealers long, puts → dealers short) reproduces the sign of SpotGamma's published regime (spot above/below Zero Gamma) on ≥ 80% of days and its Call/Put Wall within one strike on ≥ 60% of days, measured forward from 2026-08-25 on SPX/SPY/QQQ and the Squeeze Intel names. (B) Conditional on (A) passing, ideal-squeeze fires (Ultra definition) that occur with the underlying below its proxy Zero Gamma show larger 10-bar MFE and lower reversal frequency than fires above it.

## 2. Event definition
Proxy: for each (name, day) sum over strikes and expiries of `gamma × OI × 100 × spot² × 0.01 × sign` using `hist-eod-strikes` (call-side gamma; put gamma by parity; put sign −). Zero Gamma = spot where cumulative signed gamma crosses zero (interpolated); Call Wall = strike with max positive; Put Wall = strike with max negative. Squeeze fire event from `quant-research/indicators/squeeze_ultra.py` (ideal bull, daily). Universe as S1; no earnings within 10 bars.

## 3. Features frozen at event
regime = sign(spot − ZeroGamma_proxy) (−), distance to nearest wall in ATR (+ for continuation room), `net_gex / max_gex` (−), `iv30d/orFcst20d` (−), weekly squeeze tier (+), `contango` (−), day-of-week (no prior), OPEX week flag (−).

## 4. Outcomes
(A) daily agreement rates vs the SpotGamma Equity Hub export archived by the desk loop (`data/spotgamma/YYYY-MM-DD.csv`), by name and by month. (B) 10-bar MFE/MAE in ATR-14, P(+1.5 ATR before −1 ATR), bars-to-first-histogram-inflection; positive- vs negative-gamma buckets.

## 5. Hurdle
(A) 80% / 60% thresholds above (placeholders); if unmet, stop — the proxy is not a substitute and part (B) runs only on the true-export window when it reaches ≥ 120 trading days. (B) difference in P(+1.5 ATR first) ≥ 8 percentage points with bootstrap 95% CI excluding 0; holds in ≥ 4 of 6 three-year blocks.

## 6. Data & code
`hist-eod-strikes` 2007→ (large pull — batch by name; Data API token required); SpotGamma daily export from the desk loop; OHLCV from Massive. Scripts in `quant-research/research/S2/`.

## 7. What would kill it
(A) fails — OI-based proxy diverges from SpotGamma's inventory model (then the regime label needs their data and history starts 2026-08); (B) effect only in index ETFs, not single names; effect explained entirely by VIX level (control: regress out `contango`, `ivPct1y`); fires below Zero Gamma are rarer and mostly in drawdowns (survivorship of the regime).

## 8. Holdout
Proxy validation is inherently forward (no holdout). Part (B): train 2007–2021, validate 2022–2024, final 2025→ once.
Added 2026-08-27: part (B) folds are purged by date (drop training fires whose 10-bar outcome span overlaps any test fire — all names share the day's index return, so ticker grouping alone does not remove the leak) and embargoed ≥ 10 bars; the positive- vs negative-gamma MFE/hit-rate contrast is computed on detrended returns (or against a same-position-bias random rule), because fires below Zero Gamma cluster in drawdowns and a long-biased comparison across the two buckets otherwise inherits the drift difference [AFML p.131–136 (104–109) → domains/backtesting-and-validation/books/afml-part1-ch01-10.md; Aronson p.39–44 (23–28) → domains/backtesting-and-validation/books/aronson-part1-ch01-04.md]. Part (A)'s forward-only design is a walk-forward by construction — say so in RESULTS.md [AFML p.188–189 (161–162) → afml-part2-ch11-22.md].

---

## Amendment 2 — 2026-09-04 · Part (B) was run on the wrong event; withdrawn and re-registered as (B)-v2 **before any outcome is computed**

**Why.** Run 2 (ledger #2) used "S1b fires (F1, F2)". S1b Amendment 2 (2026-09-04) established that S1b's fire column was the red→black tier *downgrade* (97.3% of its events), not the fire; the operator's ruling and `indicators/squeeze-ultra.md` §3 define the fire as tier → 0 (green dot). The (B) CEMETERY row of 2026-09-03 therefore adjudicated the wrong event and is withdrawn as **untested**. The gamma label (A′) is unaffected — it was built from OI and never touched the fire column.

**(B)-v2 — registered now.** Same claim, same hurdle, correct event:
- **Event**: S1b-v2 fires (`research/S1b-v2-squeeze-fire-taught/`, events `19f8396a08364b30`, gate 2b-2 passed as a precision check of the code's 44 fire dates with scope — see that study's gate file), after the S1b-v2 universe/earnings/direction filters and 20-bar lockout. **Primary arm = F3 (`ideal_in_run`)** — the claim as written says "ideal-squeeze fires (Ultra definition)"; F1 (all fires) and F2 (stack agrees) are reported as secondary. Regime = `SPX_CPLX` label on the fire date (−1 below Zero Gamma, +1 above; the 9 zero days dropped).
- **Outcomes** (as v1): P(+1.5 ATR first) negative vs positive gamma, difference in pp with a day-block bootstrap 95% CI; adjusted 10-day return; MFE in ATR. Bull and bear separately and pooled.
- **Hurdle** (as v1 §17): difference ≥ +8 pp with the CI excluding 0; holds in ≥ 4 of 6 three-year blocks — with only 8½ years of fires the block test is run per calendar year and requires the sign in ≥ 6 of 9 years.
- **Blocks**: train 2016-07→2021-12 and valid 2022-01→2024-12 reported separately and pooled, as v1 did. Holdout untouched.
- **Multiplicity**: charged as one trial on the S2 ledger (#4) and one on the squeeze-fire family (now **26** under the arm × block convention — S1b 12 + S2(B) v1 1 + S1b-v2 12 + this 1; ruling 2026-09-04).
- **Conformance** (template (o)): inherits S1b-v2's three passed gates; the regime label is joined on `trade_date` only — no recomputation.
