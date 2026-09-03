# S1b — The squeeze *fire*: does the first bar out of a TTM squeeze carry a directional edge?
Status: **RUN — hurdle not met (train + valid), claim to CEMETERY; see RESULTS.md** · Registered: 2026-09-03 (before any outcome was computed) · Owner: operator · Trial budget: ≤ 6 arms · Sibling of S1 (same panel, same universe, same blocks); S1 tested the squeeze *state* in vol units and died — this tests the *fire* in signed price units, which is what the desk trades.

## 1. Claim
On the daily chart, the first bar on which Bollinger(20, 2σ) re-exits Keltner(20, 1.5 × ATR) after a squeeze of ≥ 3 bars ("fire"), taken in the direction of the TTM momentum histogram, is followed by a positive market-adjusted return over the next 10 and 20 trading days, and the effect is larger when the 8/13/21 EMA stack agrees with the fire direction (Squeeze Ultra's "ideal" filter).

## 2. Event definition (daily bars, `bars_c` panel, 1,975 names, 2016-07 → 2026-07)
- `bbkc` = (2·2σ₂₀) / (2·1.5·ATR₂₀); squeeze on ⇔ `bbkc < 1` (BB inside the 1.5× Keltner — the classic TTM squeeze; Squeeze Ultra's mid tier). `sqz_len` = consecutive bars with squeeze on.
- **Fire** = first bar with `bbkc ≥ 1` after `sqz_len ≥ 3` (JC: "3 to 5 red dots before I start taking a position", Quick Hits deck p.159).
- **Direction** = sign of TTM momentum at the fire bar: `mom` = 20-bar linear-regression value of `close − ((Donchian₂₀ mid + SMA₂₀)/2)`; bull if > 0, bear if < 0; zero → no event.
- Arms: **F1** = every fire (bull and bear reported separately and pooled as "in fire direction"); **F2** = F1 ∧ EMA stack agrees (bull: EMA8 > EMA13 > EMA21 with EMA13, EMA21 rising over the last bar; bear: mirrored — the Squeeze Ultra ideal filter without the tier condition); **F3** = F1 ∧ `sqz_len ≥ 6` (the "long squeeze" variant JC and Taylor both prefer). Six arms = 3 filters × 2 horizons (10, 20 days); the 5-day horizon and per-direction splits are reported, not counted.
- Universe = `liquid_chain` per day (top-1,500 chain-bearing, close ≥ $10, 21-day mean dollar volume ≥ $10M). Earnings proxy exclusion as S1 Amendment 1a (kink ≤ H+5 days ∧ implied move ≥ 3%). One event per name per 20 days (lockout).
- Entry at the next bar's open (SIGNAL_RESEARCH §5; Aronson next-open fills).

## 3. Features frozen at the fire (priors for the 10-day directional return)
`sqz_len` (+), `mom` in ATR units (+), `bbkc` at fire (no prior), EMA-stack agreement (+), `atm_iv_30d` percentile `iv_pctile_1y` (−: expensive vol → moves already priced), `term_slope_30_90` (no prior), `hv_20d/hv_60d` (−), same-day universe breadth = share of universe names firing that day (+: triple-squeeze / index-squeeze days). ≤ 8.

## 4. Outcomes
(a) **Directional market-adjusted return**: `dir × (log(close_{t+h}/open_{t+1}) − median over the universe that day of the same quantity)` for h = 5, 10, 20 — the cross-sectional median is the detrending benchmark (Aronson: a rule's return = skill + position bias × drift; subtracting the same-day universe median removes the drift and the position bias in one step). Raw returns reported beside it.
(b) **Expected-move units**: directional raw return ÷ (`atm_iv_30d`·√(h/252)).
(c) **Triple barrier in ATR-14 from the entry open**: upper +1.5 ATR, lower −1.0 ATR, vertical 10 bars; report P(upper first), P(lower first), P(time), and the expectancy of the (+1.5, −1, time-exit-at-close) payoff.
(d) MFE/MAE in ATR over 10 bars in the fire direction.
Controls: all universe-days (random entry); squeeze-on days that did *not* fire; fires with momentum sign *against* the stack (for F2).

## 5. Hurdle (fixed now)
For an arm to survive: median of (a) at h = 10 > 0 with the day-block bootstrap 95% CI excluding 0; ≥ 70% of years with positive median; both bull and bear fires positive in their own direction (no one-sided drift story); triple-barrier P(upper first) ≥ 0.45 (breakeven for +1.5/−1 with time exits ignored is 0.40; 0.45 leaves room for costs); BH-FDR across the six arms at q = 0.10. Effect-size floor: median (a) at 10 days ≥ 0.10 × the expected move (b) — a fire that moves less than a tenth of the implied 10-day move is not tradeable after spreads.

## 6. Data & code
Panel `panel.parquet` (sha `c6cc09a0330afd5a`, Athena export `quant-brain/exports/s1_panel_v1/`), `code/s1b_fire.py` (build + analyze; hashes written to `.meta.json`). Blocks: train 2016-07 → 2021-12; validation 2022-01 → 2024-12 (20-day embargo); holdout 2025-01 → 2026-06 opened once.

## 7. What would kill it
(a) median at 10 days indistinguishable from the random-entry control after detrending; bull fires positive only because of the 2016–2021 drift (bear fires ≤ 0 in their direction); effect present only in 2020; P(upper first) < 0.40; the F2 stack filter adding nothing over F1 (then "ideal" is decoration); effect gone when `sqz_len` threshold is raised (then it is a mean-reversion-after-quiet artifact, not a coil).

## 8. Validation
Per `templates/HYPOTHESIS_TEMPLATE.md §8`: day-level block bootstrap (block = horizon); purged, ticker-grouped folds for any fitted feature model (none planned in this run); each arm a ledger trial; DSR reported on any strategy Sharpe derived downstream; holdout untouched until variants are frozen.
