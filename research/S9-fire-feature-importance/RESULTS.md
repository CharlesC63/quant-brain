# S9 — What the indicators know at the fire · RESULTS (append-only)

## Run 1 — 2026-09-06 · Arm A1, label (A) direction, train · ledger row 1 · squeeze-fire family count 27 · **H1 not met: no cluster carries direction information at the daily fire** · chart-conformance gate PENDING (DG-9 (v)) — provisional

**Setup (HYPOTHESIS §2–§5, Amendment 1; DG-9).** Row set: the S1b-v2 fires with a defined barrier label after the 20-bar lockout, train 2016-07 → 2021-12: **31,642 fires**, base rate P(target first) **0.352** (the any-day control's own rate). **102 features in 8 clusters** after the Amendment 1 drops (C1 6, C2 24, C3 17, C4 13, C5 16, C6 8, C7 11, C8 7 with the `c8_has_event` flag). Purged, embargoed 5-fold CV by date with uniqueness weights; BaggingClassifier of 500 depth-4 class-balanced trees; MDA = out-of-fold weighted log-loss increase over 20 joint shuffles per fold (100 repeats per cluster); null = 500 within-date label permutations at 100 trees / 5 shuffles, the maximum cluster MDA per draw; BHY q = 0.10 over 8. Inputs: features `504cebe92d46e207`, events `5a91ceb0f1a7c267`; code `s9_importance.py 72a75276ffca1f99`. Runtime ≈ 5.5 h (the null). Outputs `out/s9_A1_train.{json}`, `_spearman.csv`, `_oof.parquet`.

| cluster | what it holds | mean MDA (log-loss units) | share of repeats > 0 | p vs the null's max | H1 |
|---|---|---|---|---|---|
| C1 squeeze internals | tier, run length, histogram size and slope | −0.00064 | 0.44 | 1.00 | no |
| C2 trend structure | 8/13/21 stack and slopes, Sam cloud, Big 3 structure, ATR stop side | −0.00061 | 0.00 | 1.00 | no |
| C3 composite scores | Big 3 score and pillars, True Momentum Score | −0.00048 | 0.18 | 1.00 | no |
| C4 oscillators | True Momentum (weekly), Ready-Aim-Fire, HiLo Elite | **+0.00117** | 0.80 | 0.72 | no |
| C5 higher-timeframe alignment | weekly tier and ideal, weekly histogram state, rotation sums | −0.00026 | 0.03 | 1.00 | no |
| C6 extension | Top Hat, 52-week distances, Big 3 target envelope | −0.00024 | 0.35 | 1.00 | no |
| C7 volume | relative volume, MC/MR flags, relative-high states | +0.00001 | 0.56 | 1.00 | no |
| C8 options surface (control) | IV percentile, HV ratio, term slope, skew, event move, gamma sign | **+0.00145** | 0.98 | 0.50 | no |

**The null.** The maximum cluster MDA under labels permuted within date has median **0.00144**, 90th percentile 0.00226, 95th 0.00247, 99th 0.00302. The best observed cluster, the options-surface control at 0.00145, sits **exactly at the null's median** (p 0.50); the best Simpler cluster, the oscillators at 0.00117, is below it (p 0.72). Nothing is BHY-rejected; **H1 fails for every cluster**, so A3 (the meta-labelled direction bet) is not run and not charged.

**Descriptive Spearmans (§5, reported not tested).** The largest rank correlation of any feature with label (A) is **0.054** (the 3-bar histogram slope), followed by the trend-structure flags at ±0.045 (sloping-down −0.045, sloping-up +0.044, EMA21 slope +0.045) and the gamma sign at +0.044; with the adjusted 10-day return the largest is 0.028. Trend-aligned fires reach the target marginally more often than trend-opposed ones — a difference the model cannot convert into out-of-sample information once the label is shuffled within date, i.e. it is the cross-sectional day effect, not the indicator. Note on the loss figures: the class-balanced learner's out-of-fold log loss (0.693) is above the constant-rate loss (0.649) by construction of the balancing, so the comparison is not the hurdle; the MDA is measured against the model's own loss.

**Reading.** At the daily fire, **no cluster of Simpler indicator states carries out-of-sample information about whether the +1.5 ATR target is reached before the −1 ATR stop**, and neither does the options-surface control. The direction question that S1b-v2 answered for the fire alone is now answered for the fire *with* every other indicator in the library read alongside it: the answer is the same. The likely answer stated in §0 is the answer.

**Disposition.** A1: H1 not met; provisional until the operator's chart check closes the (o)(3) gate (an indicator that fails it is excluded and this arm re-run as a new trial — with every cluster at the null, a port error could only remove information, not add it). A2 (label (B), expansion) is in flight; the claim's disposition waits on it.

## Run 2 — 2026-09-07 · Arm A2, label (B) expansion, train · ledger row 2 · squeeze-fire family count 28 · **H1 met: the expansion after a daily fire carries a little out-of-sample information — most of it in the options surface, a little in the composite scores and the volume states** · chart-conformance gate still PENDING — provisional

**Setup (as Run 1).** Row set: the same fires with a defined expansion label (forward 10-bar realized vol ÷ ATM IV₃₀ as a log ratio, above the same-day in-universe median): **31,400 fires**, base rate 0.494. 102 features in 8 clusters; the same learner, folds, MDA and null (500 within-date permutations, max cluster MDA per draw: median 0.000135, 95th 0.000445, 99th 0.000632); BHY q 0.10 over 8. Inputs features `504cebe92d46e207`, events `5a91ceb0f1a7c267`; code `72a75276ffca1f99`. Runtime 6 h 36 min (21:25 → 04:01; three joblib worker restarts). Out-of-fold log loss **0.68973 against 0.69306 for the constant** (a 0.5 % gain; folds 0.6920 / 0.6906 / 0.6877 / 0.6891 / 0.6893).

| cluster | what it holds | mean MDA | share of repeats > 0 | p vs the null's max | BHY | H1 (≥ 0.80 ∧ BHY) |
|---|---|---|---|---|---|---|
| C1 squeeze internals | tier, run length, histogram size and slope | +0.00007 | 0.68 | 0.74 | no | no |
| C2 trend structure | 8/13/21 stack and slopes, Sam cloud, Big 3 structure, ATR stop side | +0.00004 | 0.65 | 0.86 | no | no |
| C3 composite scores | Big 3 score and pillars, True Momentum Score | **+0.00067** | 0.96 | 0.012 | yes | **yes** |
| C4 oscillators | True Momentum (weekly), Ready-Aim-Fire, HiLo Elite | +0.00084 | 0.79 | 0.002 | yes | no (share 0.79) |
| C5 higher-timeframe alignment | weekly tier / ideal / histogram, rotation sums | +0.00004 | 0.68 | 0.85 | no | no |
| C6 extension and exhaustion | Top / Bottom Hat, 52-week distances, Big 3 envelope | +0.00022 | 0.73 | 0.25 | no | no |
| C7 volume | relative volume on the fire bar and over the squeeze, MC condition, VScore states | **+0.00058** | 0.97 | 0.018 | yes | **yes** |
| C8 options surface (the control) | IV percentile, HV ratio, term slope, skew, implied event move, gamma sign | **+0.00475** | 1.00 | 0.002 | yes | **yes** |

**Descriptive Spearmans (reported, not tested):** the largest rank correlation with label (B) is **−0.039** (the Big 3 "structure positive" flag), then the weekly Squeeze Rotation state −0.035 and the weekly histogram state −0.033, the 30/90 term slope +0.032, `tier_max` −0.031, relative volume +0.030, skew +0.027. Every one is small.

**Reading.** At the daily fire, whether the next ten bars realize more volatility than the surface implied, relative to the day's universe, is **predictable a little**: the options surface (term slope and skew — a steep front and a rich put wing precede expansion) carries seven times the information of any Simpler cluster; the composite scores and the volume states add a real but small amount; the squeeze internals, trend structure, weekly alignment and extension clusters add nothing, and the oscillators sit one point under the repeat-share bar. Direction (Run 1) had nothing; expansion has this. It is the same statement S1 and S2 made about the daily squeeze — the vol regime is real, the direction is not — now with every library indicator read at once.

**Disposition.** H1 met on (B). The pre-registered next step is **A4** (a meta-label for expansion on C3, C7, C8; two trials, squeeze-fire 37 and 38). **Held**, with the reason: the study registered no P&L object for (B) — "a fire that predicts expansion is a long-vol event" — and the only single-name long-vol instrument on this lake is a straddle whose round trip costs 15–25 % of premium at the 50 % rung (S8, S11); a classifier that lifts expansion precision by a few points has nothing to monetize at retail fills, so its two trials would buy a number with no trade behind it. The finding stands as a statement about the daily fire, available to the operator's discretion (which fires to expect movement from) on the replay; A4 is charged only if a gate names an instrument. The (o)(3) chart-conformance gate remains the operator's and both runs stay provisional until it closes. Recorded in MASTERPLAN §6 (DG-9).
