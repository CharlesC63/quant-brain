# True Momentum Scan — clean-room spec
Source: `ST_TrueMomentum_ScanSTUDY.ts` (Simpler Trading, © 2026 — source NOT reproduced; this is a functional specification) · Header: "Created by Sam Shames · Last update 7/13/26" · Spec date 2026-08-26

## 1. Purpose
Scan-only version of the True Momentum oscillator. Because thinkorswim scans cannot reference a secondary aggregation, the study computes the oscillator on the *scan's own* close and asks the user to run the scan on the higher timeframe named in the preset (e.g. preset "Daily-Use Wk Aggregation" with the scan aggregation set to Week reproduces the daily chart's oscillator). Exposes eleven hidden boolean plots for scan conditions: crosses, alignment, rising/falling-EMA crosses, extreme bands, and caution.

## 2. Inputs
| name | default | meaning |
|---|---|---|
| `preset` | "Daily-Use Wk Aggregation" | selects L1/L2; the name tells the user which aggregation to run the scan on |

Preset table (L1, L2): Quarterly→Qr 20/30; Monthly→Qr 20/23; Weekly→Mo 15/18; ThreeDay→Wk 30/80; TwoDay→Wk 30/60; Daily→Wk 21/21; FourHour→3D 30/26; TwoHour→3D 30/21; Hourly→D 30/21; **ThirtyMin→4h 33/40**; FifteenMin→1h 30/35; TenMin→1h 30/40; **FiveMin→30m 50/45**; ThreeMin→15m 50/50; TwoMin→10m 50/50; OneMin→10m 50/35.
Bold rows differ from the chart study (`true-momentum.md`: 30 m → 33/45, 5 m → 50/40); the two L2 values are transposed between files — one is a typo, undetermined which.

## 3. Computation
On the scan aggregation's close `C`: `Δ = C − C[1]`; `A1 = EMA_L1(Δ)`; `A2 = EMA_L1(|Δ|)`; `A3 = A1/A2` (0 if A2 ≤ 0); `TM = 50(1 + A3)`; `Sig = EMA_L2(TM)`.
Cross logic identical to the chart study: strong (same-bar, gap ≥ 8) or confirmed (cross on the previous bar and still on the same side) → `bullSig` / `bearSig`. No trend-direction latch, no warm-up gate, no arrows.
`emaRising` = Sig higher on each of the last three bars (Sig > Sig[1] > Sig[2] > Sig[3]); `emaFalling` mirrored.
Caution: `bullEmaOnly` = TM < 69 and Sig ≥ 69; `bearEmaOnly` = TM > 31 and Sig ≤ 31.

## 4. Signals / plots / labels / alerts / scan conditions
All plots hidden booleans: `ScanCrossUp` (bullSig), `ScanCrossDown` (bearSig), `BullishAlignment` (TM > Sig), `BearishAlignment` (TM < Sig), `RisingEMABullishCross` (bullSig and emaRising), `FallingEMABearishCross` (bearSig and emaFalling), `OscAbove70` (TM ≥ 69), `EmaAbove70` (Sig ≥ 69), `OscBelow30` (TM ≤ 31), `EmaBelow30` (Sig ≤ 31), `CautionScan` (either caution). Note the "70/30" names use 69/31 thresholds.

## 5. Repaint & look-ahead audit
- Single aggregation, `[1..3]` offsets only; no look-ahead. The scan's last bar is the forming HTF bar unless the scan is run after that bar closes — intraday runs of a weekly-aggregation scan use a partial week.
- Because there is no `trendDir` latch, `ScanCrossUp` fires on every qualifying cross, including a strong cross followed by a confirmed cross of the same event (two consecutive bars can both be true). The chart study would print only one arrow.
- Numerically differs from the chart study whenever the chart study's HTF semantics are not "previous HTF bar" (see `true-momentum.md` §5) and for the 30 m / 5 m L2 transposition.

## 6. Portability notes
- Python: identical to the chart oscillator computed directly on HTF bars; the scan conditions are simple boolean columns.
- TrendSpider: scanner conditions map one-to-one (cross above/below, greater-than, three-bar rising test).
- thinkorswim-only: hidden boolean plots as scan conditions; the "run on aggregation X" convention.

## 7. Relationship to other Simpler studies
- Scan port of `true-momentum.md`; the preset names document the chart study's HTF mapping explicitly.
- Not used by `true-momentum-score.md`.

## 8. Testable hypotheses
1. **Scan/chart equivalence.** For a set of symbols, the scan on weekly aggregation with the Daily preset should reproduce the daily chart study's TM at each weekly close within floating tolerance; failure falsifies the HTF-bar semantics assumed in `true-momentum.md`.
2. **RisingEMA filter improves cross hit rate.** Compare 10-bar forward return after `ScanCrossUp` vs `RisingEMABullishCross`; hypothesis: the filtered subset has ≥ 5-point higher hit rate and fewer immediate reversals.
3. **Duplicate signals inflate scan counts.** Fraction of `ScanCrossUp` bars whose previous bar was also true (strong then confirmed); hypothesis: 10–25%, which should be de-duplicated in any scan-based statistics.

## 9. Open questions / undisclosed
- Which of the 30 m / 5 m L2 values is correct.
- Whether the scan is meant to run at HTF close only (the names imply yes).
