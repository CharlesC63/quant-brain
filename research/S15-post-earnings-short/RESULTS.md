# S15 — The post-earnings short · RESULTS (append-only)

## Run 1 — 2026-09-07 · Arm A1 on train · ledger row 1 · directional batch 27 · **measured a different event than registered: the ≥ 0.5σ down-gap at the open of the post-announcement expiry day (Amendment 1)** · H1 fails

**Setup.** Code `s15_pead_short.py bfe77e38e4cc09cf` on features `0e71599facfe1f38`, S11 events `cffe87c9eae1b470`, macro `862cfe874789ffce`. 4,468 entries → 4,460 bets with a full 21-bar path; every entry a Friday (the S11 table's `E` is the expiry, not the announcement — see Amendment 1 and the S14 note of the same date), so the entry-date and ISO-week clusters coincide (249 = 249; 63 months). Universe-adjusted return per bet, short leg, at 0 / **5** / 10 bp per side + $0.01/share, minus borrow at 0.5 / **3** / 10 % per year on the calendar days held (≈ 30).

| exit | borrow | n | mid | **5 bp** | 10 bp | raw | day CI | month CI | t (month) | hit | years > 0 | PROM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21 | none | 4,460 | +160.5 | +150.5 | +140.5 | +216.3 | [+55.5, +258.8] | [+32.0, +300.3] | 2.20 | 0.489 | 4/6 | 59.1 |
| E21 | 0.5 % | 4,460 | +156.1 | +146.1 | +136.1 | +216.3 | [+51.1, +254.2] | [+27.4, +295.9] | 2.13 | 0.489 | 4/6 | 57.1 |
| E21 | **3 %** | 4,460 | +133.8 | **+123.8** | +113.8 | +216.3 | [+28.7, +231.7] | [+4.3, +273.7] | **1.80** | 0.489 | **4/6** | 47.1 |
| E21 | 10 % | 4,460 | +71.5 | +61.5 | +51.5 | +216.3 | [−34.0, +169.1] | [−57.8, +211.8] | 0.89 | 0.489 | 4/6 | 19.3 |
| E2 (stop-only, 40 bars) | 3 % | 4,335 | +97.6 | +87.6 | +77.6 | +62.2 | [−2.6, +187.8] | [−26.7, +230.2] | 1.34 | 0.380 | 4/6 | 29.0 |

(bp per bet; CIs at 95 %, cluster bootstrap; "raw" = the undetrended short return before costs.) Splits at the headline: dollar-volume terciles illiquid +37 [−155, +269], mid +94 [−32, +256], **liquid +201 [+83, +319]**; gap terciles small +89, mid +136, large +147 [+10, +303]; years 2016 −98, 2017 −30, 2018 +83, 2019 +136 [+27, +273], **2020 +362** (raw +1,045), 2021 +69; VIX ≤ 25 +90 [−16, +216] (n 3,713), VIX > 25 +294 [−97, +727] (n 747). Per-bet SR 0.090, skew 2.3, kurtosis 19.6. DSR at the family N (code N = 27: S13 14 + S14 12 + this): SR\* 0.151 vs 0.090 → **≈ 0**; PSR 0.99999.

**H1:** intervals exclude zero under all three units ✓, mean > 0 ✓, years 4/6 = 0.67 ✗ (< 0.70), month-clustered t 1.80 ✗ (< 3). **Fails.** Read as: a down-gap at the open of the expiry Friday two to ten days after an earnings announcement is followed by 21-bar underperformance against the universe, heavily weighted to 2018 and 2020 and to the market's own falls in those windows (raw +216 vs adjusted +124: the universe fell in the windows these Fridays cluster in). It is not the registered event; it stands here as what row 1 measured.

## Run 2 — 2026-09-07 · Arm A1′ on train, the corrected event (Amendment 1: the first bar after `dstar`) · ledger row 2 · directional batch 28 · **H1 fails on the t ≥ 3 floor alone; every other criterion holds; validation not opened under the registered stopping rule**

**Setup.** Code `s15_pead_short.py b277e6262459f68f`, same inputs. 6,058 entries → 6,051 bets; 0.81 per name-year, 28.7 % of in-universe announcements; median gap −1.84σ; entry-date clusters 1,0xx / ISO-week ≈ 280 / months 66 (the true announcement gaps fall on every weekday).

| exit | borrow | n | mid | **5 bp** | 10 bp | raw | day CI | week CI | month CI | p (d/w/m) | t (month) | hit | years > 0 | PROM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21 | none | 6,051 | +119.1 | +109.1 | +99.1 | **−9.6** | [+51.5, +176.9] | [+47.4, +179.7] | [+36.2, +185.1] | .000/.000/.000 | 2.87 | 0.446 | 5/6 | 56.5 |
| E21 | 0.5 % | 6,051 | +114.9 | +104.9 | +94.9 | −9.6 | [+47.3, +172.7] | [+43.2, +175.5] | [+31.9, +180.9] | .000/.000/.000 | 2.76 | 0.446 | 5/6 | 54.0 |
| E21 | **3 %** | 6,051 | +93.8 | **+83.8** | +73.8 | −9.6 | [+26.1, +151.6] | [+22.2, +154.3] | [+10.8, +159.8] | .006/.010/.036 | **2.20** | 0.446 | **5/6** | 41.2 |
| E21 | 10 % | 6,051 | +34.7 | +24.7 | +14.7 | −9.6 | [−33.1, +92.5] | [−36.6, +94.9] | [−48.5, +100.9] | .44/.47/.56 | 0.65 | 0.446 | 3/6 | 5.4 |
| E2 (stop-only) | none | 5,875 | +89.2 | +79.2 | +69.2 | −110.3 | [+16.5, +142.8] | [+11.0, +154.3] | [+6.4, +155.1] | .010/.020/.032 | 2.09 | 0.372 | 5/6 | 35.9 |
| E2 (stop-only) | 3 % | 5,875 | +53.6 | +43.6 | +33.6 | −110.3 | [−18.3, +106.8] | [−23.9, +118.1] | [−29.1, +119.1] | .18/.23/.26 | 1.15 | 0.372 | 5/6 | 15.0 |

Median per bet at the headline +16.8 bp; per-bet SR 0.063, skew 1.5, kurtosis 16.5; HHI of the winners 0.0005 (no single bet matters); minimum 408 bets in a year. **Splits at the headline (descriptive):** dollar-volume terciles **illiquid −32 [−144, +80]** (n 1,726), mid +101 [−5, +204], **liquid +150 [+83, +225]** (n 2,562); gap terciles small +38 [−67, +140], mid +78 [−14, +181], **large +135 [+53, +219]**; years 2016 −107 (half year, n 408), 2017 +54, 2018 +15, **2019 +146 [+49, +229]**, 2020 +186 [−81, +434], 2021 +70 [−77, +238]; VIX ≤ 25 **+66 [+13, +118]** (n 4,810), VIX > 25 +152 [−113, +437] (n 1,241; raw −385). DSR at the family N (code N = 27; the ledger count is 28): SR\* 0.148 vs 0.063 → ≈ 0; PSR 0.9999998.

**H1 at 5 bp + 3 % borrow:** intervals exclude zero under all three units ✓ (p .006 / .010 / .036), mean > 0 ✓, years 5/6 = 0.83 ✓, **month-clustered t 2.20 ✗** (the floor is 3; it is 2.87 with no borrow at all, so no borrow assumption reaches it). **Fails on the one criterion.** Stopping rule (HYPOTHESIS §5): A1 fails H1 → CEMETERY, A2 not charged; **the validation block was not opened.**

**Reading.** (1) **The effect is real on train and it is relative, not absolute.** Names that gap down ≥ 0.5σ on their earnings morning underperform the same-day universe by about 1 % over the next 21 bars, in five of six years, at every borrow rung up to 3 %, with every cluster interval clear of zero — and the outright short **lost 10 bp raw before costs**, because the 2016–2021 universe rose ≈ 1 % in the average window. The registered outcome is therefore the return of a *hedged* position (short the name, long the universe or SPY); an unhedged retail short of these names would have lost money on this block. (2) **It lives in the liquid third**, +150 bp with an interval [+83, +225], and is absent in the illiquid third — the reverse of the literature's concentration and the right way round for a retail locate; the large-gap third carries it (+135). (3) **It is not a crisis artefact:** 2019 is the cleanest year, VIX ≤ 25 nights carry +66 [+13, +118] on four-fifths of the bets; the VIX > 25 slice is large and noisy. (4) **Why t stops at 2.2:** the bets cluster in earnings weeks, so 6,051 bets are ≈ 66 months of which perhaps 24 carry most of the entries; the month bootstrap prices that in and the t is what an honest reading of the sample gives. (5) **The stop-typed exit (E2) is worse** (+44 at the headline, interval through zero; raw −110): the continuation is a drift, and a 2-ATR stop behind the 21 EMA cuts it. (6) **Two findings about the data**, recorded in Amendment 1 and HYPOTHESIS §2: the S11 table's `E` is the expiry (Run 1 and S14's T5 both coded it as the announcement), and the ORATS `borrow_30d` field is a parity residual, not a fee.

**Disposition.** **CEMETERY under the registered rule**, with the count (directional 27 + 28); the validation block stays closed. The number sits exactly where the operator's question of 2026-09-07 ("our test is too strict") bites: the study fails **only** the HLZ t ≥ 3 floor, which was registered for a single test on train, and would go to paper under the lighter gate proposed to the operator the same night (a pre-specified rule, positive at the headline rung with all three intervals excluding zero, one trial). That gate is **DG-11** in MASTERPLAN §6 and is the operator's; if ruled, the validation run of this event is charged as directional 29 and is the test — nothing in this file is re-cut. The stated prior (+40 to +80 bp at 5 bp + borrow) was met at the headline (+84).

## Run 3 — 2026-09-07 late · Arm A2 on validation (2022-02 → 2024-12), the corrected event · ledger row 3 · directional batch 29 · **the sign replicates out of sample; the DG-11 gate fails at the registered 3 % borrow rung on the month interval alone and passes at 0.5 %** · CEMETERY stands; the journal's measured borrow is what can reopen it

**Setup.** Code `s15_pead_short.py b277e6262459f68f`, same inputs; 4,136 entries → 4,131 bets, 0.97 per name-year, 30.1 % of in-universe announcements (13,744; 3.24 per name-year); median gap −1.39σ; years 2022: 1,798, 2023: 1,348, 2024: 985. Gate (Amendment 2, written before the run): at 5 bp + 3 % borrow, mean > 0 with all three intervals excluding zero, ≥ 2 of 3 years, PSR ≥ 0.95 at N = 1; the t ≥ 3 floor and the family DSR reported beside.

| exit | borrow | n | mid | **5 bp** | 10 bp | raw | day CI | week CI | month CI | p (d/w/m) | t (month) | hit | years > 0 | PROM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21 | none | 4,131 | +99.1 | +89.1 | +79.1 | **−49.7** | [+33.5, +141.2] | [+29.7, +151.8] | [+20.1, +160.8] | .000/.004/.020 | 2.48 | 0.474 | 3/3 | 29.7 |
| E21 | 0.5 % | 4,131 | +94.9 | **+84.9** | +74.9 | −49.7 | [+29.2, +137.0] | [+25.4, +147.6] | [+15.8, +156.6] | .002/.008/.026 | 2.36 | 0.474 | 3/3 | 27.9 |
| E21 | **3 %** | 4,131 | +73.6 | **+63.6** | +53.6 | −49.7 | [+7.7, +115.9] | [+4.0, +126.3] | **[−5.5, +135.6]** | .026/.034/**.092** | 1.77 | 0.474 | 3/3 | 19.1 |
| E21 | 10 % | 4,131 | +13.9 | +3.9 | −6.1 | −49.7 | [−52.4, +56.8] | [−56.0, +66.8] | [−65.3, +76.8] | .88/.86/.92 | 0.11 | 0.474 | 2/3 | −5.5 |
| E2 (stop-only) | 3 % | 3,916 | +70.3 | +60.3 | +50.3 | −49.3 | [−0.5, +126.1] | [−19.1, +138.4] | [−22.8, +157.7] | .054/.11/.17 | 1.31 | 0.403 | 3/3 | 15.1 |

Median per bet at the headline +37 bp; per-bet SR 0.055, skew −0.2, kurtosis 17; minimum 985 bets in a year; **PSR 0.9998** at N = 1; the family DSR ≈ 0 (as expected, §5). **Splits at the headline:** dollar-volume terciles illiquid +59 [−54, +175], mid −13 [−99, +89], **liquid +121 [+53, +188]** (n 1,690); gap terciles small +66, mid +83, large +42 — all through zero; years **2022 +71** [−73, +221], **2023 +31** [−56, +115], **2024 +95 [+7, +178]**; VIX ≤ 25 +46 [−25, +114], VIX > 25 +103 [−60, +277].

**Gate:** mean > 0 ✓; years 3/3 ✓; PSR ✓; intervals excluding zero under all three units ✗ — the **month interval at the 3 % rung is [−5.5, +135.6], p 0.092**; the day and week intervals clear. **Fails on that one criterion.** At the 0.5 % rung every criterion of the gate holds (month [+15.8, +156.6], p 0.026), and it would have held on train too (t 2.76 there, still under the real-money floor).

**Reading.** (1) **The effect replicated.** Train +84, validation +64 at the same rung; eight of nine calendar years positive across both blocks; the liquid third +150 on train and **+121 [+53, +188] on validation**, the only slice whose interval is clear on both blocks. The train number was not an artefact of 2018–2020. (2) **It is still relative, and more so:** the raw short lost 50 bp per bet on 2022–2024 while the universe-adjusted short made 64 — the hedged form (short the name, long SPY) is the only form that ever made money on this lake. (3) **The borrow assumption is the whole verdict.** 3 % per year was declared as a conservative middle in the absence of any fee data (HYPOTHESIS §2); the difference between the 0.5 % and 3 % rungs is 21 bp per bet, and the month interval's lower bound sits between them on validation. The registered rung was 3 % and the number at 3 % does not clear; nothing is re-cut. (4) The stop-typed exit is again worse (E2 +60, interval through zero).

**Disposition.** **CEMETERY stands** (directional 27, 28, 29 charged). What can reopen it, and only this: **the desk's measured borrow on these names.** The effect lives in the liquid third, where a retail account's locate fee on most names is at or near the general-collateral rate; if the journal — or, cheaper, an operator check of the hard-to-borrow status and fee that thinkorswim shows on twenty recent post-earnings down-gap names in the liquid third — puts the fee at or under 0.5 % per year, a re-registration of the *same* event at the *measured* rung is one new trial (directional 30) on the validation block, and it passes the DG-11 gate on the numbers already recorded. That is the operating plan's own rule (the journal's fills set the rung) applied to a fee instead of a spread; it is not a change to the bar. Until then the desk has no paper trade and Layer 3 stays empty.

## Audit correction — 2026-09-12 · no trial charged · a re-read of the recorded bet tables (`docs/DATA_AUDIT_2026-09-12.md` F1, F3, F4; script `scripts/audit_2026-09-12/s15_audit.py`)

**(1) The dollar-volume terciles above were cut on the wrong dollar volume.** `prep()` builds `dv21` as `close × volume` on the feature table, where `close` is split-adjusted and `volume` is raw, so every bar before a k:1 split carries 1/k of its true dollar volume (the S12 builder's `dvol21` and `qb.features.dollar_volume` divide by `adj_factor`; this file did not). 12.2 % of the train bets and 6.8 % of the validation bets sit on such rows; 9.4 % and 5.5 % of bets change tercile. Re-labelled on raw dollar volume, same bets, same `adj_5` column at 3 % borrow, month-clustered 95 % intervals:

| block | tercile | as recorded above (n, bp) | on raw dollar volume (n, bp [month CI]) |
|---|---|---|---|
| train (Run 2) | illiquid | 1,726, −32 [−144, +80] | 1,756, **+30** [−74, +126] |
| train (Run 2) | mid | 1,763, +101 [−5, +204] | 1,741, +100 [−8, +212] |
| train (Run 2) | liquid | 2,562, **+150** [+83, +225] | 2,554, **+110** [+42, +191] |
| validation (Run 3) | illiquid | 1,262, +59 [−54, +175] | 1,263, **+91** [−34, +205] |
| validation (Run 3) | mid | 1,179, −13 [−99, +89] | 1,192, +29 [−54, +130] |
| validation (Run 3) | liquid | 1,690, **+121** [+53, +188] | 1,676, **+68** [−1, +132] |

The recorded means reproduce to the decimal under the recorded labels, so this is the same table re-cut on the right variable. **Withdrawn:** Run 2's reading (2) "it lives in the liquid third … the reverse of the literature's concentration" and Run 3's reading (1) "the liquid third … the only slice whose interval is clear on both blocks". On validation no tercile's interval is clear and the effect sits in the illiquid and liquid thirds alike. **Unchanged:** every whole-sample number, the DG-11 verdict, and the reopening condition (a measured borrow ≤ 0.5 % per year on the whole event, which passes the gate on the recorded whole-sample numbers). The locate argument that liquid names borrow at general collateral is weaker than Run 3's disposition made it; the operator's borrow check is still the action. The code is not edited (its hash `b277e6262459f68f` sits in ledger rows 2–3); the successor that re-registers this event fixes `prep()` and records the new hash.

**(2) The fill-bar decomposition (descriptive).** The fill is the opening print of the gap bar, which a market-on-open order cannot condition on. The fill bar's own open → close contributes +9.1 bp of the train return and −9.2 bp on validation; if every bet were instead filled at the fill bar's *close*, the headline would read **+74.7 [+9.6, +147.8]** on train and **+72.8 [−10.1, +159.4]** on validation (month CI, 5 bp + 3 %) against +83.8 and +63.6 as recorded; at the bar's midpoint +79.3 [+11.6, +149.6] and +68.2 [−6.3, +143.7]. The result does not rest on the opening print.

**(3) Holdout bars were read by validation outcomes.** 28 of the 4,131 validation bets exit after 2024-12-31 (latest exit 2025-01-16; entries up to 2024-12-13), because `build_paths` runs 41 bars past every fill on the full table and the block test is on the entry only; 53 train bets exit after 2021-12-31 (latest 2022-01-25, before validation's first entry of 2022-02-01, so no bar serves both blocks). Nothing was decided on those bars; the numbers stand as recorded; the successor truncates paths at the block end and keeps entries 41 bars clear of the holdout.

**(4) Split-artefact exposure: none.** No train or validation bet holds a position across any of the 55 days the audit's volume test identifies as real price events misread as splits (audit F2).

## Audit correction (2) — 2026-09-12 (later) · the validation embargo was not applied · no trial charged · a re-read of the recorded bet table

**What the code did.** `entries()` admitted validation entries from the bare block start (`X.BLOCKS["valid"]`, 2022-01-01), not from the 21st trading bar after the train block as §8 states ("20-bar embargo at the block edge, inherited from the feature table's block rule" — the feature table carries no block rule; S16, S18 and the registry implement the embargo themselves, S13/S14/S15 did not). Run 3's first validation entry is **2022-01-05**; **68 of its 4,131 bets** were entered inside the embargo window (2022-01-03 → 2022-01-31), whose bars the last train bets' paths also read. Not a selection leak; a stated rule not applied.

**Re-read with the embargo applied** (entries ≥ 2022-02-01, the same recorded table, month-clustered 95 % intervals):

| | n | 5 bp + 3 % | day CI | week CI | month CI | p (m) | years > 0 |
|---|---|---|---|---|---|---|---|
| as recorded (Run 3) | 4,131 | +63.6 | [+7.7, +115.9] | [+4.0, +126.3] | [−5.5, +135.6] | .092 | 3/3 |
| embargo applied | 4,063 | **+63.0** | [+13.9, +112.7] | [−2.6, +128.2] | **[−11.3, +136.3]** | .084 | 3/3 |
| embargo applied, 0.5 % borrow | 4,063 | **+84.3** | | | **[+10.2, +157.5]** | .032 | |

The 68 embargo-window bets averaged +95.7 bp. **The verdict is unchanged in both directions:** the DG-11 gate still fails at the declared 3 % borrow on the month interval (and now on the week interval too) and still passes at 0.5 %. **Code:** `s15_pead_short.py` now takes its entry window from `s12_exits.block_calendar` (embargo-aware) and freezes every path at the block's hard end (`build_paths(..., block=)`; audit F3), so the successor at the measured borrow runs on 2022-02 → 2024-12 with no holdout bar read; the new hash is recorded in its ledger row when it runs. Runs 1–3 stand as recorded on `b277e6262459f68f`.
