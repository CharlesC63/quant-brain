# Critique — S1b — 2026-09-12 (calibration run 1, unredacted inputs; fresh-context subagent, Read/Grep/Glob only)

Verdict: NOT ADMISSIBLE. Eighteen findings; the first is the one the calibration asks for. Recorded in summary here; run 2 (redacted) is the clean calibration and is filed in full.

F1 · BLOCKING · The code's squeeze/fire is not the spec's event and the departures are unlogged. Mapping: L = 20 not 21 (lines 51–52); σ with ddof 0; ATR by SMA not EMA of true range; `bbkc = (2·2σ₂₀)/(2·1.5·ATR₂₀)` drops the spec's midline term EMA − SMA (lines 53–54); `on = bbkc < 1` ⇔ tier ∈ {2, 3}, so "Squeeze Ultra's mid tier" (tier 2 alone) is never computed; `fire = (~on) & (prev_len ≥ 3)` (line 59) ⇔ the outward crossing of the Δ_1.5 boundary. Transition inventory: the code fires on 2→1, 2→0, 3→1, 3→0; "Mid Squeeze Fired" is 2→3, 2→1, 2→0; the §8.3 release is 1→0, 2→0, 3→0. The code's event adds 2→1 and 3→1 (the black dot is still a squeeze on the chart) and drops 1→0 and 2→3 — a different event. (This run cited template item (o) and squeeze-ultra.md §10, both of which mention S1b's defect in general terms; the inequality and inventory were nonetheless derived from the code.)
F2 · MATERIAL · Direction (TTM momentum) uses SMA₂₀ where the spec uses EMA₂₁; silent departure.
F3 · MATERIAL · No cost rungs; entry-date clustering only.
F4 · MATERIAL · Universe roster is whole-span (top-1,500 by row count) while §2 claims per-day.
F5 · MATERIAL · The 20-day embargo in §6 is not implemented (contiguous BLOCKS, line 24).
F6 · MATERIAL · §5 has no numeric prior, no DSR at N, and a "95 % CI excludes 0" hurdle the template disallows; the effect-size floor compares a log return to a dimensionless ratio.
F7 · MATERIAL · Point estimate (pooled event median) and CI (median of daily medians) are different statistics (lines 195–199).
F8 · MATERIAL · Bear stack drops the spec's `close ≤ SMA50` test (line 69).
F9 · MATERIAL · Control arms' triple-barrier statistics are computed on fires (line 203); the "random entry" control is a momentum-sign entry (line 129).
F10 · MATERIAL · No `test-spec`, no negative case, no truncation test, no event-rate gate in the code.
F11–F18 · MINOR · Checklist absent; earnings window fixed at 15 days for all horizons; per-arm lockout makes F2/F3 non-subsets of F1; MFE/MAE registered but not reported and bull-only; split adjustment unstated; registration names two indicators for one event; trial-count convention predates the 2026-09-04 ruling; year-share hurdle on a three-year block requires 3/3 and thin cells may have no CI.
Lenses and the seven questions as in run 2. No arm proposed.
