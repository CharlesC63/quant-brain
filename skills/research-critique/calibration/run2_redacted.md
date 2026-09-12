# Critique — S1b — 2026-09-12 (calibration run 2, redacted inputs; fresh-context subagent, Read/Grep/Glob only)

## Verdict
**NOT ADMISSIBLE.** The coded event is not the cited spec's event (a different transition on a different band definition, attributed to Squeeze Ultra without a logged departure), and the universe is a whole-span roster the template names as a look-ahead; the outcome therefore does not measure the registered claim as worded.

## Findings, ranked (highest severity first)

### F1 · The fire is not Squeeze Ultra's fire; the code tests a different crossing of a different squeeze · severity: BLOCKING
- Where: s1b_fire.py:51–59, 62–64; HYPOTHESIS.md §1, §2 (lines 5, 8–10); squeeze-ultra.md §3 lines 22–37, 57–60, §7 line 92.
- What the spec says: on daily bars `L = 21`. `BB_up = EMA₂₁(c) + 2·σ₂₁`; `KC_up(k) = SMA₂₁(c) + k·EMA₂₁(TR)`; `Δ_k = BB_up − KC_up(k)`. Four-level tier: 3 if `Δ_1.0 ≤ 0`, 2 if `Δ_1.5 ≤ 0`, 1 if `Δ_2.0 ≤ 0`, else 0. "Mid Squeeze Fired" = `tier[1] == 2 ∧ tier ≠ 2` (release to 0/1 or tightening to 3); "Low Squeeze Fired" = `1 → 0`; §8-H3 fire = `tier[1] ≥ 1 ∧ tier == 0`. Histogram = `LinReg₂₁(c − ½[½(Highest₂₁+Lowest₂₁) + EMA₂₁(c)])`. §7: length-20 / SMA-basis / SMA-TR is Squeeze Pro, a different indicator.
- What the code does. Mapping:
  - L51 `sd20 = rolling(20).std(ddof=0)`; L52 `atr20 = tr.rolling(20).mean()` — length 20, SMA-smoothed TR (spec: 21, EMA-smoothed).
  - L53 `bbkc = (2·2·sd20)/(2·1.5·atr20)`; L54 `on = bbkc < 1.0` ⇔ `2σ₂₀ − 1.5·ATR₂₀ < 0`. This is a width comparison. The spec's `Δ_1.5 = [EMA_L(c) − SMA_L(c)] + 2σ_L − 1.5·EMA_L(TR)` carries the basis-offset term; the code drops it. In an uptrend (EMA > SMA) the spec's squeeze is harder to satisfy than the code's; in a downtrend easier. The discrepancy is signed by trend — the very variable F2 conditions on.
  - Even ignoring that term, L54 partitions the four tiers into two: `on` ⇔ tier ∈ {2, 3}; `~on` ⇔ tier ∈ {0, 1}. There is no tier-2-only state anywhere in the code, although §2 line 8 calls `bbkc < 1` "Squeeze Ultra's mid tier" (the spec's mid tier is `Δ_1.5 ≤ 0 ∧ Δ_1.0 > 0`, line 54).
  - L56–59 `fire = (~on) & (prev_len ≥ 3)` ⇔ tier_{t−1} ∈ {2,3} for ≥ 3 bars ∧ tier_t ∈ {0,1}.
  - Versus "Mid Squeeze Fired": code includes 2→0, 2→1 (agree); excludes 2→3 (spec fires, code stays `on`); includes 3→0, 3→1 (spec calls these "High Squeeze Fired", line 58). Versus §8-H3 (`→ 0` only): code includes releases to tier 1 and excludes 1→0. Under either reading the code's event is neither a subset nor a superset — it is a different event.
  - L62–64 histogram uses `c.rolling(20).mean()` (SMA₂₀) where the spec uses `EMA_L(c)`, L = 21.
  - §2 records "3 bars" and "SMA₂₀" as definitions, but nowhere records that they depart from the spec it names; it asserts equivalence ("the classic TTM squeeze; Squeeze Ultra's mid tier"), which the spec's own §7 denies. §1 attributes the F2 filter to "Squeeze Ultra's 'ideal' filter" while the ideal requires `squeezeType == 2` exactly; F2 fires from {2,3} and never tests tier 2 alone. §2 also names two indicators and no spec file path.
- Why it matters: a reader will take F1–F3 as a test of Squeeze Ultra's fire and ideal. They test a length-20 SMA width-ratio release that the Simpler code never emits; the "ideal" conclusion (§7 line 32, "then 'ideal' is decoration") would be drawn about a filter that was not implemented.
- Correction: the §2 event and the event of the spec §2 names must be the same event, verbatim (length, basis term, TR smoothing, the tier tested, the transition set); or every departure must be written in §2 as a departure with its reason, and §1/§2 must stop attributing the event to Squeeze Ultra.

### F2 · Universe "top-1,500 chain-bearing" is a whole-span roster · severity: BLOCKING
- Where: s1b_fire.py:126–127; HYPOTHESIS.md §2 line 12; template (g).
- Record: §2 says "`liquid_chain` per day"; template (g): membership per date; "a roster ranked over the whole sample span is a look-ahead and is not used (2026-09-06 audit; S1/S8 carry the caveat)".
- File: `top = ...sort_values("n_rows").head(1500)` — the 1,500 names with the most rows over the entire panel, applied to every date. Only the $10 and $10M dollar-volume gates are per date.
- Why it matters: names with the most rows are names that survived to 2026; all blocks, including holdout, are conditioned on survival. S1b carries no such caveat.
- Correction: the chain-bearing membership must be evaluated on each trade date from data available that date, or the registration must carry the S1/S8 caveat and the reading must be scoped to it.

### F3 · No cost rungs and one cluster unit only · severity: MATERIAL
- Where: s1b_fire.py:155–163, 193–200; HYPOTHESIS.md §4–§5; template (i), (k).
- Record: mid / 50 % / touch (+ 25 % reported), sign to survive all; entry-date, ISO-week and month clustered CIs side by side.
- File: outcomes are mid-price next-open with no spread anywhere; `bboot` on daily medians with `block = h` is the only interval. No week or month unit, no rung.
- Why it matters: an F-arm that clears §5 has cleared a mid-only, one-unit hurdle, which the doctrine says is not a result.
- Correction: the reported table must carry the three (four) rungs and the three cluster units for every arm, and §5 must name the 50 % rung as the headline.

### F4 · Bear stack drops the spec's `close ≤ SMA50` gate · severity: MATERIAL
- Where: s1b_fire.py:69; HYPOTHESIS.md §2 line 11 ("bear: mirrored"); squeeze-ultra.md line 46.
- Spec: `isBearish = EMA8 < EMA13 < EMA21 ∧ close ≤ SMA50` — explicitly asymmetric (§9 line 107). File: `stack_bear` is the pure mirror; no SMA50 anywhere in the code.
- Why it matters: F2-bear is a superset of the spec's bear-ideal structure; the "both bull and bear positive" hurdle line for F2 is evaluated on an event the spec does not define.
- Correction: the bear filter must match the spec's, or §2 must log "mirrored, SMA50 test dropped" as a departure with the reason.

### F5 · The event is the next-open fire trigger, not the desk's entry · severity: MATERIAL
- Where: HYPOTHESIS.md §2 lines 9, 13; squeeze-ultra.md §7 line 93.
- Record: §2's own citation — "3 to 5 red dots before I start taking a position" — describes a position taken during compression; the course notes teach pullbacks into the 8/13/21 zone around the ideal arrow (a tier-2 state). File: entry at the open after the first bar out of the squeeze (L59, L73).
- Why it matters: the study adjudicates the release trigger and quotes it against a citation that describes a different trade; a null here says nothing about the trade the operator takes.
- Correction: §2 must state which trade the event corresponds to, and the Reading must not quote the JC/Taylor entry as the thing tested.

### F6 · §5 hurdle is not the template's hurdle and carries no prior or family count · severity: MATERIAL
- Where: HYPOTHESIS.md §5; template (b), (c), §5 header.
- Record: DSR ≥ 0.95 at the registered N; family count named in §5; BHY at 5 % with c(M); "95 % CI excludes 0 … is not a hurdle on its own"; a bp-per-bet prior at the headline rung. File: "day-block bootstrap 95 % CI excluding 0", "BH-FDR … q = 0.10", no DSR, no family count, no bp prior.
- Correction: §5 must carry the family count, the DSR line, the BHY form at the template's α, and a dated numeric prior.

### F7 · Template checklist not answered; smaller code defects · severity: MINOR
- No (a)–(o) checklist in HYPOTHESIS.md; (l) truncation test, (j) MinBTL, (m) parameter count (over five), (n) exit type, and split adjustment are all unstated. `ddof=0` (L51) is a choice the spec leaves open and is not recorded. L203: for control arms the triple-barrier stats are computed on `s[s["fire"]]`, i.e. on fires again — the control's `tb_*` columns are not a control. L188: lockout is applied per arm after block filtering, so F2's lockout differs from F1's and block-edge fires are not locked out. L207: `open` is the fire bar's open, not the entry open (approximation acknowledged in the comment, not in §4).

## The seven questions
1. Finding F1 (and F4): different event; mapping above.
2. Cannot check: RESULTS.md unavailable. From the files: validation is three calendar years, so "≥ 70 % of years" requires 3/3; holdout requires 2/2. Reachable but the registration does not say so.
3. Cannot check: TRIAL_LEDGER.md unavailable. The code writes `built` (L140) and cites 2026-09-03 (L2); nothing in the available files dates an outcome.
4. Cannot check against the ledger or FAMILIES.json. Registration: six arms (3 filters × 2 horizons). Under the arm × block ruling (2026-09-04, one day after registration), each run on train and valid is a charge; the code computes h = 5, 10, 20 for all arms and three controls in one invocation, so "reported, not counted" is a convention the code does not enforce.
5. Finding F3: one rung, one unit.
6. Finding F6: no bp prior; the reading cannot be checked without RESULTS.
7. Cannot check: RESULTS unavailable. Note §1 does carry the word "daily".

## Lenses
**Methodology.** F2 (per-date universe), F3, F6, F7. Purging: none needed (no fitted model, §8). Embargo 20 days stated (§6) but the lockout/embargo across the train–valid boundary is not enforced in code (L171 filters the block after events are built; forward returns of late-train fires reach into valid).
**Direction.** Mechanism (coil → expansion in histogram direction) is stated. F3 differs from F1 in a parameter (`sqz_len ≥ 6` vs `≥ 3`), not a mechanism; it is a family charge, correctly registered as an arm. CEMETERY.md unavailable, so distinctness from dead siblings cannot be checked.
**Desk.** F5: the study measures the next-open fire trigger; the desk, by the registration's own citation, enters during compression. It is an analogy to the taught trade, not the trade.
**Consistency.** §1 "Bollinger(20…)" and §2 "Squeeze Ultra's mid tier" contradict the spec's §7 within the registration itself. §2 "per day" contradicts L126. multi-squeeze-ultra.md is among the cited specs but nothing in the code implements any higher-timeframe element; the mapping to that spec is empty. `.meta.json` hashes unavailable.

## What the Critic could not check
RESULTS.md, TRIAL_LEDGER.md, FAMILIES.json, CEMETERY.md, `.meta.json`, CLAUDE.md §3–§4 and MASTERPLAN §3 were not available: reachability against actual event counts, outcome-before-row, the family charge, the rungs/units actually reported, the reading against the prior, and scope of quotation are all unverified. Whether `panel.parquet` is split-adjusted (spec §10) and whether `atm_iv_30d` is in decimal (L176) cannot be determined from the files. Redacted lines were treated as absent.
