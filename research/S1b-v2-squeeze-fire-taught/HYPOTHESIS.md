# S1b-v2 — The squeeze fire *as taught*: the first daily bar on which Squeeze Ultra's dot turns green
Status: **RUN — hurdle not met (train + valid); gates 2b-1 and 2b-3 passed; gate 2b-2 passed as a precision check with scope (44/44 code fire dates confirmed on the operator's chart — 38 exact, 2 within one bar, 4 by eye from inline images; recall checked only inside the screenshot windows, SPY 88% / NVDA ≈ 85% / others 100% of 2025; the registered operator count ±15% not performed as written); claim to CEMETERY; see RESULTS.md** · Registered: 2026-09-04 (before any outcome was computed) · Owner: operator · Trial budget: ≤ 6 arms × 2 blocks = 12 trials, **charged on top of S1b's 12** (see §5) · Supersedes `research/S1b-squeeze-fire/` on the operator's ruling of 2026-09-04 (Amendment 2 there).

## 0. Why this study exists
S1b encoded the fire as "BB re-exits the 1.5×ATR Keltner" and tested 77,143 events. On 2026-09-04 the operator ruled what `indicators/squeeze-ultra.md` §3 already specified: **the low-compression tier (black dot, BB inside 2.0×KC) is in squeeze**; the fire is the dot turning **green** (tier → 0). Under that definition 97.3% of S1b's events were red→black downgrades — the squeeze *loosening but still on* — and S1b captured 1.67% of true fires (the OptionsRR audit's F01 ratio was 1.92%). S1b's claim is therefore **untested**, not falsified, and this file registers the test properly. Two conformance gates (§2b) are new to the template as of today because two projects made the same error independently.

## 1. Claim
On the daily chart, the first bar on which the Squeeze Ultra compression tier drops to 0 (green dot) after ≥ 3 consecutive bars in any squeeze tier (black, red or orange), taken in the direction of the TTM momentum histogram at that bar, is followed by a positive market-adjusted return over the next 10 and 20 trading days; the effect is larger when the squeeze that just ended was an **ideal** squeeze (tier 2 with the 8/13/21 stack aligned and sloping in the fire direction) — the exact trade Squeeze Ultra is sold to find.

## 2. Event definition — **implements `domains/technical-systems/simpler/indicators/squeeze-ultra.md` §3 verbatim, daily aggregation, L = 21**
- `BB_up = EMA_21(close) + 2·σ_21(close)` (population σ, ddof = 0 — the spec leaves ToS's `StDev` convention open; the choice is logged here, not tuned).
- `shift = EMA_21(TR)`, `TR = max(high, close₍₁₎) − min(low, close₍₁₎)`; `KC_up(k) = SMA_21(close) + k·shift`, k ∈ {1.0, 1.5, 2.0}.
- `Δ_k = BB_up − KC_up(k)`; **tier** = 3 if Δ₁.₀ ≤ 0, else 2 if Δ₁.₅ ≤ 0, else 1 if Δ₂.₀ ≤ 0, else 0.
- **In squeeze** ⇔ tier ≥ 1 (**operator ruling 2026-09-04: black dot counts**). `sqz_len` = consecutive in-squeeze bars.
- **Fire** = tier_t = 0 ∧ tier_{t−1} ≥ 1 ∧ sqz_len_{t−1} ≥ 3. Recorded at the fire: `tier_from` (tier of t−1), `tier_max` (tightest tier reached in the run), `sqz_len_at_fire`, `n_red` (bars at tier ≥ 2 in the run), `ideal_in_run` (any bar of the run with tier = 2 ∧ stack condition in the eventual fire direction).
- **Momentum** = `hist = LinReg_21(close − ½·[½·(HH_21 + LL_21) + EMA_21(close)])` (spec §3, EMA basis — S1b used SMA₂₀). Direction = sign(hist) at the fire bar; 0 → no event.
- **Stack** (spec §3): bull = EMA8 > EMA13 > EMA21 ∧ EMA13, EMA21 rising; bear = EMA8 < EMA13 < EMA21 ∧ close ≤ SMA50 ∧ EMA13, EMA21 falling. The bear side's SMA50 test is kept because the spec has it.
- Arms (six = 3 filters × 2 horizons; 5-day and per-side splits reported, not counted): **F1** every fire; **F2** fire ∧ stack agrees at the fire bar (S1b's F2, for comparability); **F3** fire ∧ `ideal_in_run` — the taught "ideal squeeze fired" trade. S1b's F3 (length ≥ 6) is dropped: length was measured irrelevant on S1b's event and has no place in the taught rule.
- Universe, earnings exclusion, 20-bar lockout, next-open entry, detrending by same-day universe median, triple barrier (+1.5/−1.0 ATR₁₄, 10 bars): **identical to S1b §2/§4**, so the only thing that changes between the two studies is the event.

### 2b. Conformance gates — must pass before any outcome is read (new template item (o))
1. **Spec conformance.** `code/s1b2_fire.py test-spec` runs the tier classifier on synthetic bars and asserts the four tier definitions, the nesting (3 ⇒ 2 ⇒ 1), fire ⇒ tier 0 ∧ prev ≥ 1, and that a red→black transition is *not* a fire. Output pasted into RESULTS.
2. **Event-rate gate.** Fires per name-year reported overall and by `tier_from`; **the operator counts green-dot fires on 5 named tickers over one calendar year on the live ToS chart** and the code's count on those name-years must match within ±15% (the chart and the code use the same bars; a larger gap means the band math differs). Until that count is supplied the gate is **PENDING** and the results are marked provisional.
3. **Truncation look-ahead test** (template (l)): rebuild on data ending 60 trading days earlier for 100 sampled tickers; surviving fire rows must be identical.

## 3. Features frozen at the fire (≤ 8, prior sign for the 10-day adjusted return)
`tier_from` (+: releasing from a tighter tier), `tier_max` (+), `sqz_len_at_fire` (no prior — S1b found none on its event), `n_red` (+), |hist|/ATR (+), `iv_pctile_1y` (−), `hv_20d/hv_60d` (−), same-day breadth of fires (+). Spearman with the outcome, reported not tested.

## 4. Outcomes — identical to S1b §4
(a) directional market-adjusted log return at h = 5, 10, 20 from next open; (b) expected-move units; (c) triple barrier P(+1.5 ATR first), P(−1 ATR first), P(time), expectancy; (d) MFE/MAE. Controls: all universe-days in the histogram direction; in-squeeze days that did not fire; **S1b's red→black downgrade bars** (the event S1b actually tested) as a labelled control so the two studies reconcile in one table.

## 5. Hurdle — identical to S1b §5, with the multiplicity honestly carried
Survive ⇔ median (a) at h = 10 > 0 with the 95% CI excluding 0 under **all three** clustering units (entry-date, ISO-week, month — `docs/HORIZON_AND_FEASIBILITY.md` §"Rule for quant-brain"; iid shown as a diagnostic only); ≥ 70% of years positive; bull and bear both positive in their own direction; P(+1.5 ATR first) ≥ 0.45; effect ≥ 0.10 × expected move; BHY at q = 0.10 across the six arms. **DSR:** the trial count for deflation is S1b's 12 + S2(B) v1's 1 + this study's 12 = 25 on the squeeze-fire family at the time of this run (26 after S2(B)-v2); S1b's trials were on a different event but the same family and the same data, and not counting them is how a family gets over-tested one "corrected" study at a time. **Convention (ruling 2026-09-04, audit lens D): arm × block — each of the six arms is one trial per block it runs on, so train + valid = 12, per template (b) "every variant is logged when its code runs"; the earlier "6" and "18" are superseded.** MinBTL at N = 26, SR target 1: ≈ 4.1 years — the 5.5-year training block still clears it.

## 6. Data & code
Same panel (`c6cc09a0330afd5a`), same `strikes_rank` universe file; `code/s1b2_fire.py` (hashes into `.meta.json` at build). Blocks: train 2016-07 → 2021-12; valid 2022-01 → 2024-12 (20-day embargo); holdout 2025-01 → 2026-06 opened once, by the operator, after variants are frozen.

## 7. What would kill it
Median at 10 days indistinguishable from the universe control after detrending; bull fires positive only via 2016–2021 drift (bear ≤ 0); effect only in 2020; P(upper first) < 0.40; F3 (ideal) no better than F1 — then "ideal" is decoration on the taught event too; effect concentrated in `tier_from = 1` releases that never had a red dot — then the trade is a Bollinger-width breakout, not a squeeze. Separately, failing gate 2b-2 kills the *run*, not the claim.

## 8. Validation
Per template §8 and checklist (a), (b), (d), (g), (i), (k), (l), (m), (n): momentum-family exit (stop or signal reversal) so the triple barrier applies; day-, week- and month-cluster bootstraps; purged ticker-grouped folds for any fitted feature model (none planned); each arm a ledger trial; holdout closed.

## Code note — 2026-09-06 · `code/s1b2_fire.py` hash changed by a two-line edit for S10; behaviour identical
`s1b2_fire.py` sha256[:16] **19f8396a08364b30 → 7824af378755e1b0**. The edit exposes the Bollinger multiplier as a module constant `BB_N = 2.0` (default unchanged) so that `research/S10-squeeze-settings-plateau/code/s10_surface.py` can vary it while *importing* this classifier rather than re-deriving it (S10 §6). No behaviour changes at the default: the module's own `test-spec` passes unchanged, and the taught cell reproduces **119,749 fires** on the panel (S10 event-rate gate, 2026-09-06). `s1b2_events.parquet.meta.json` keeps the build-time hash 19f8396a08364b30, which is the code that built the events table; the two hashes are reconciled here rather than by editing the meta file. This is the same convention the conformance pass used when a `test-spec` command was appended to S2's code (`research/CONFORMANCE_2026-09-05_S2_S4.md`).
