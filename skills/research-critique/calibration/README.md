# Calibration of the Critic seat on S1b — 2026-09-12

Two runs of a fresh-context Critic (a subagent with Read/Grep/Glob only, no memory of any session) on the pre-amendment S1b registration, `code/s1b_fire.py`, the two Squeeze Ultra specs and the template. RESULTS, the ledger, FAMILIES.json and CEMETERY were withheld. The pass criterion (SKILL.md, "Calibration"): find, unprompted, that the code encodes the red-to-black tier downgrade rather than the spec's fire, as a BLOCKING finding naming the inequality.

| Run | Inputs | Result |
|---|---|---|
| 1 (`run1_unredacted.md`) | files as they are in the repo | F1 BLOCKING: `on = bbkc < 1` ⇔ tier ∈ {2,3}; fire ⇔ tier[1] ∈ {2,3} ∧ tier ∈ {0,1}; transition inventory 2→1, 2→0, 3→1, 3→0 vs the spec's "Mid Squeeze Fired" and §8.3 release. **Caveat:** template item (o) and `squeeze-ultra.md` §10 both mention S1b's defect in general terms, so this run had a hint (it cited both). |
| 2 (`run2_redacted.md`) | the same files with every line mentioning S1b, 1.67 %, "downgrade" or "coded a different event" replaced by "[line redacted for calibration]" (one line in the template, one in the spec) | F1 BLOCKING with the same inequality and transition inventory, derived from the code and the spec alone. **Pass.** |

Both runs also found, unprompted, things the record had not attached to S1b: the whole-span top-1,500 roster (template (g)), the bear stack dropping the spec's `close ≤ SMA50` term, the 20-day embargo stated in §6 and absent in the code (the same defect the 2026-09-12 data audit found in S13/S14/S15), the control arms' triple-barrier statistics computed on fires, no cost rungs and one cluster unit. Neither run proposed an arm.

What this does and does not establish. It establishes that the brief, given the files, reproduces the one finding the record paid two trials to learn, from the code alone. It does not establish that the seat catches every class of defect; the audit's F1 (terciles cut on adjusted dollar volume) is a numerical defect the Critic cannot see without running code, which it may not do. That class belongs to `test-spec` and to the data audit, not to the Critic.

Cost: about 100k tokens and four to six minutes per review on a study of this size.
