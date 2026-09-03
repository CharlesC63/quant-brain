# ATR trailing stops — ST_AtrStopWAlert (Gambell) + ST_ATR_TrailingStop "Fixed" (Multi-ATR label) — clean-room specs
Sources: `ST_ATRSTOPwALERT_HGSTUDY.ts` (header "ST_AtrStopWAlert"; no author/© line; "HG" in the file name = Henry Gambell's copy of the thinkorswim ATRTrailingStop with alerts added — the stop taught in Options Flow Secrets and the 0DTE playbook) and `ST_MultiATRLabelSTUDY.ts` (header "ST_ATR_TrailingStop - Fixed / Based on ST_Multi_MA by Eric Purdy"; no © line) — source NOT reproduced; these are functional specifications · exported from thinkorswim by the operator 2026-09-03 · Spec date 2026-09-03

---
# A. ST_AtrStopWAlert — the 9 × 2.9 "modified" ATR flip stop

## A1. Purpose
A two-state (long/short) trailing stop that ratchets toward price by `ATRFactor × ATR(ATRPeriod)` and **flips** state when the close crosses the stop; the stop line is the only plot (blue when long, red when short). It is the thinkorswim built-in ATRTrailingStop algorithm with two `alert()` calls added; every taught parameter set for it in this library (9 × 2.9 on 2-minute ES/SPX [SG-notes §D; courses/options-flow-secrets.md]; Big 3's 9 × 2.4; True Momentum's 10 × 3.1) is this study with different inputs.

## A2. Inputs
| name | default | meaning |
|---|---|---|
| `trailType` | modified | `modified` = Simpler/ToS "modified true range" (below); `unmodified` = standard TrueRange |
| `ATRPeriod` | 9 | length of the true-range average |
| `ATRFactor` | 2.9 | stop distance in ATRs (asserted > 0) |
| `firstTrade` | long | initial state on the first bar with a valid ATR |
| `averageType` | EXPONENTIAL | smoothing of the true range (EMA by default — not Wilder, not SMA) |
| `EnableAlerts` | no | fire the two alerts |

## A3. Computation
* Modified true range (per bar): `HiLo = min(H − L, 1.5 × SMA_ATRPeriod(H − L))`; `HRef = H − C₋₁` if `L ≤ H₋₁` else `(H − C₋₁) − 0.5 × (L − H₋₁)`; `LRef = C₋₁ − L` if `H ≥ L₋₁` else `(C₋₁ − L) − 0.5 × (L₋₁ − H)`; `TR_mod = max(HiLo, HRef, LRef)`. The `HiLo` cap limits a single wide bar to 1.5× the average range; the `HRef/LRef` gap terms *halve* the contribution of a gap beyond the prior bar's range. Unmodified = standard `TrueRange(H, C, L)`.
* `loss = ATRFactor × MovingAverage(averageType, TR, ATRPeriod)`.
* State machine, read from the previous bar:
  * `init` → when `loss` is valid: long → `trail = C − loss`; short → `trail = C + loss`.
  * `long`: if `C > trail₋₁` → stay long, `trail = max(trail₋₁, C − loss)` (ratchets up only); else → **short**, `trail = C + loss`.
  * `short`: if `C < trail₋₁` → stay short, `trail = min(trail₋₁, C + loss)`; else → **long**, `trail = C − loss`.
* Flip is decided on the **close** against the *previous bar's* trail; the new trail after a flip is re-seeded from the flip bar's close.

## A4. Signals / plots / alerts
* `TrailingStop` = `trail`, weight 5, long-dash, blue in long state / red in short state.
* Internal `BuySignal`/`SellSignal` (state crossing into long/short) are defined but not plotted.
* Alerts (only if `EnableAlerts`): "ATR Trailing Stop Short Alert" when `state₋₁ = short` and `state₋₂ ≠ short`; "…Long Alert" symmetrically — i.e. the alert fires **one bar after** the flip bar (the `[1]`/`[2]` offsets), on bar close, ring sound.

## A5. Repaint & look-ahead audit
* No `[−n]` offsets, no `HighestAll`; the recursion uses only past values. The current bar's `trail` moves with the live close until the bar closes (provisional), then is fixed.
* The flip test uses the *close*, so an intrabar excursion through the stop does not flip it — a real-money stop order at `trail₋₁` would fill where the study does not flip. Any backtest must choose one convention and say so (S3 grid: the study's close rule vs a stop-order rule are two cells).
* The alert lag of one bar is deliberate (avoids provisional flips) and means the audible signal is one bar late relative to the plot's color change.

## A6. Portability notes
* Python: straightforward per-bar loop; the modified TR needs the prior bar's H/L/C and the rolling SMA of H−L. Use EMA (`alpha = 2/(n+1)`) for the average, not Wilder's — the study's `AverageType.EXPONENTIAL` is ToS's EMA.
* TrendSpider: the built-in ATR trailing stop is a chandelier (highest-high − k·ATR) — a different object from the flip stop; script it.
* Massive/ORATS: bars only; nothing options-specific.

## A7. Relationship
The chart-side stop in `docs/ZERO_DTE_PLAYBOOK.md` §3 ("ATR stop 9×2.9 on 2m") and `REGIME_PLAYBOOK` §8 (Allison/Gambell stop rows); the Big 3 9 × 2.4 and True Momentum 10 × 3.1 stops are the same algorithm [indicators/big3-squeeze.md; indicators/true-momentum.md]. Chan's rule that stops belong to momentum trades and not to reversal entries [chan-quantitative-trading.md Ch. 6–7] applies to *this* study: on Quick Hits / IC fades it exits at the worst point by construction.

## A8. Testable hypotheses
* H-ATR1: on 2-minute ES, the 9 × 2.9 modified stop's flip-to-flip segments have positive expectancy net of 1 bp only in negative-gamma days (S6 arm) — the vendor claim is that it "keeps you in the trend"; measure segment P&L by S2 regime.
* H-ATR2: modified vs unmodified TR changes the flip count by > 20 % on gap-prone names (the gap-halving term) — determines whether the "modified" default is a parameter that matters (S3 grid axis).

## A9. Open questions
* Whether Gambell runs it on 2-minute *ES* or *SPX* bars (the courses say both) — the ATR in points differs by the futures basis, not materially.
* No author/© header: treat the file as the operator's own export of a shared study; the algorithm is thinkorswim's, so no Simpler IP is involved beyond the alert lines.

---
# B. ST_ATR_TrailingStop "Fixed" (file `ST_MultiATRLabel`) — chandelier stop with label

## B1. Purpose
A single chandelier-style stop: `Highest(high, n) − k·ATR(n)` while price is above the stop, `Lowest(low, n) + k·ATR(n)` while below, ratcheting in the trade direction, drawn only over the last `plotBarsBack` bars with a price bubble. Derived from Purdy's ST_Multi_MA label framework (same display/offset inputs).

## B2. Inputs
| name | default | meaning |
|---|---|---|
| `displayUpdate` | atBarClose | `atBarClose` computes everything from the **previous** bar (H₋₁, L₋₁, C₋₁ → no intrabar movement); `realTime` uses the forming bar |
| `showHistorical` | no | draw the stop over the whole history (approximation-enabled line) |
| `showLabels` | yes | price bubble "ATRStop <price>" |
| `atrLength` | 10 | ATR and highest/lowest lookback (one length for both) |
| `atrMult` | 3.0 | stop distance |
| `plotBarsBack` | 40 | bars over which the stop line is drawn |
| `labelOffset` | 2 | bubble position from the line's start |

## B3. Computation
* `ATR = SMA_n(TrueRange)` on the previous bar (atBarClose) or the current bar (realTime) — **simple** average, unlike study A.
* `longStop = Highest(H, n) − k·ATR`; `shortStop = Lowest(L, n) + k·ATR` (same bar convention).
* `ATRStop` recursion: seed = `longStop`; if `C > ATRStop₋₁` → `max(ATRStop₋₁, longStop)`; else → `min(ATRStop₋₁, shortStop)`. Note the asymmetry: the test is on the *close vs the prior stop*, but the branch taken when the close is **below** the stop always uses `shortStop` — so after a long-side stop-out the line jumps to the chandelier above price and then ratchets down.

## B4. Signals / plots
* `ATRStopLine` (cyan, weight 2) only for the last `plotBarsBack` bars; `Historical_ATRStop` optional over all bars; one bubble with the stop price. No alerts, no state plot.

## B5. Repaint & look-ahead audit
* `HighestAll(BarNumber())` is used only to position the visible window and bubble (cosmetic; no value leakage). With `displayUpdate = atBarClose` nothing on the current bar changes intrabar — the intended "fixed" behaviour of the name.
* The recursion's seed at the first valid bar is `longStop` regardless of trend — the first few bars after chart start are meaningless.

## B6. Portability notes
Trivial; the chandelier is TrendSpider's built-in ATR trailing stop (verify it uses SMA-ATR and the same n for the extreme and the ATR).

## B7. Relationship / B8. Hypotheses / B9. Open questions
* The 10 × 3.0 default is not the True Momentum 10 × 3.1 [indicators/true-momentum.md]; treat as a display helper. H-ATR3: chandelier (this) vs flip stop (A) on the same entries — which has the smaller MAE-to-exit ratio in the S3 grid? Open: whether "Fixed" refers to the atBarClose option or to a bug fix in Purdy's original (no changelog).
