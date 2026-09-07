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
