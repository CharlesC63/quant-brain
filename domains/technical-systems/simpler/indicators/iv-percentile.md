# IV Percentile label — clean-room spec
Source: `IVPercentileSTUDY.ts` (no copyright/author header; "Updated 08/03/25"; shipped alongside the Simpler True Momentum package — source NOT reproduced; this is a functional specification) · Spec date 2026-08-26
Related: `shared_IVPercentSTUDY.ts` (no header; computes IV *Rank* under the label "IV%") — noted in §7.

## 1. Purpose
Daily-and-higher label showing the implied-volatility percentile: the share of the last N trading days on which the symbol's IV was below today's IV. Colored red when high (> 69), green when low (< 29), gray otherwise — an options-pricing context flag for whether to prefer debit or credit structures around a squeeze/momentum setup.

## 2. Inputs
| name | default | meaning |
|---|---|---|
| `period` | 252 | lookback in bars (≈ 1 year daily) |
| `highIVPercentile` | 69 | red threshold (strictly greater) |
| `lowIVPercentile` | 29 | green threshold (strictly less) |

Hidden on intraday charts.

## 3. Computation
- `IV` = platform implied volatility series, forward-filled over NaN bars (last good value carried).
- `countBelow` = number of bars i = 1 … period−1 (the loop's upper bound is exclusive, so 251 prior bars, not 252) with IV[i] < IV[0].
- `IVPercentile = round(100 × countBelow / period)`. Because only 251 bars are counted but the divisor is 252, the maximum attainable value is 99.6 → rounds to 100; the effective scale is compressed by 0.4%.
- Ties (IV[i] == IV[0]) count as not-below.

## 4. Signals / plots / labels / alerts / scan conditions
One label "IV%: n"; red if n > 69, green (0,191,0) if n < 29, gray otherwise. No plots or alerts.

## 5. Repaint & look-ahead audit
- Uses only current and prior bars; no look-ahead. The current bar's IV updates intrabar on daily charts during the session.
- The platform's IV series is itself a derived, sometimes revised value; historical percentiles can shift if the vendor restates IV history.
- NaN forward-fill means gaps (holidays, missing data) repeat the prior IV, slightly biasing counts.

## 6. Portability notes
- Python: `iv.rolling(period).apply(lambda w: (w[:-1] < w[-1]).mean())` (use `w[:-1]` and divide by `period − 1` for the textbook definition, or replicate the file's `/period` quirk). Needs an IV history source (ORATS `ivRank`/`iv30d` history — see the orats skill: ORATS supplies both IV rank and percentile fields directly).
- TrendSpider: no IV series; not portable there.
- thinkorswim-only: `imp_volatility()`, `fold`.

## 7. Relationship to other Simpler studies
- `shared_IVPercentSTUDY.ts` (sibling, not in the requested list) labels the *rank* — `100 × (IV − min_252) / (max_252 − min_252)`, one decimal, with a red→green gradient by value — under the same "IV%" caption. The two labels can disagree substantially (percentile vs rank); treat "IV%" in course materials as ambiguous unless the study is identified.
- Context helper for the True Momentum and Squeeze Ultra option-structure choices (course notes: ≥ 30-DTE ITM calls or debit spreads when IV is low, credit spreads when high).

## 8. Testable hypotheses
1. Squeeze Ultra ideal fires with IV percentile < 29 have larger realized-move-to-implied-move ratios over the next 10 days than fires with percentile > 69 (i.e., low-IV squeezes are cheap to buy).
2. IV percentile > 69 on the fire bar predicts a lower probability of the post-squeeze run exceeding 1.5 ATR (volatility already priced).
3. Percentile and rank disagree by > 20 points on ≥ 25% of days for high-beta names — establishing that the two "IV%" labels are not interchangeable.

## 9. Open questions / undisclosed
- Whether the 251/252 divisor mismatch is intentional (likely an off-by-one).
- Which IV tenor the platform series represents (typically a ~30-day interpolated IV) — undocumented in the file.
