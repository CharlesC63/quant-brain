# Status prompt for the Cowork orchestrator — quant-brain, 2026-09-12 late (Mac session handoff)

You are picking up the quant-brain repository after a Mac session that ran under the operator's standing delegation. Read `CLAUDE.md` first (§4a is the checkpoint), then `docs/DATA_AUDIT_2026-09-12.md`, then `docs/MASTERPLAN.md` §8's newest entries. The tree is clean at `25dbd13`. Everything below is already in the record; this prompt only tells you where it is and what you may and may not do next.

## What happened tonight, in order (all committed)
1. **Data audit** (`ce084ac`, `docs/DATA_AUDIT_2026-09-12.md`, scripts and logs in `scripts/audit_2026-09-12/`). Inputs intact (38 of 39 recorded hashes match), 16 of 16 study spec tests, registration before results throughout. Three defects: the S15 dollar-volume terciles were cut on split-adjusted dollar volume (the "liquid third" reading is withdrawn; the whole-sample numbers and the DG-11 verdict are unchanged); the split detector adjusted real price events away; outcome paths ran past block ends.
2. **Research venv finished and locked** (`edf6c09`). `requirements-research.txt` installed into `~/.venvs/quant-brain-py311` without touching the five pins (Python 3.11.15, pandas 2.3.3, numpy 2.2.6, pyarrow 25.0.1, scipy 1.17.1, scikit-learn 1.9.0); `requirements-research.lock.txt` frozen; `.pre-commit-config.yaml` installed (ruff over `qb/` and `scripts/`, ledger check, registry spec, no-secrets, no-Simpler-source); S21 `test-spec` reproduced under 3.11.
3. **Audit build items closed** (`20a0ada`, `040ecd7`): splits now come from the mirror's vendor table `massive-stocks/corpactions/splits.parquet`, copied to `lake/corpactions/splits.parquet` (d176711949cd8c9a) and pulled by `bootstrap_lake.sh` step 8a; `s12_entries` 7911129e7fc1e9cd, `features_daily` **127835ac84e91c59**, `macro_daily` fa3efc12505f70c2 rebuilt; `s12_exits.block_calendar` and `build_paths(block=)` give every path study the 20-bar embargo and a hard-end freeze; `qb.plan` takes `fill` and `universe_policy`, `qb.engine` zeroes ineligible positions; registry spec 8 / 8.
4. **Checkpoint** (`25dbd13`, CLAUDE.md §4a).

## Facts you must carry
- **Every recorded result stands on the build its ledger row names.** The old builds are archived on the Mac only (`lake/s12/s12_entries_2026-09-06.parquet`, `lake/features/features_daily_2026-09-07.parquet`, `lake/macro/macro_daily_2026-09-07.parquet`). A fresh `bootstrap_lake.sh` reproduces the new builds; parquet byte hashes are writer-dependent, so cite the content and the meta, as `LAKE_ACCESS.md` says.
- **The recorded S13/S14/S15 runs applied no validation embargo** (S15 Run 3: 68 bets dated 2022-01-05 → 01-31). Re-read without them the S15 verdict is unchanged: +63.0 bp, month [−11.3, +136.3] at 3 % borrow; +84.3 bp, month [+10.2, +157.5] at 0.5 %. Recorded in S15 RESULTS, audit correction (2).
- **S15's tercile claim is withdrawn.** On raw dollar volume the liquid third reads +110 [+42, +191] on train and +68 [−1, +132] on validation. Do not quote "it lives in the liquid third".
- **The S2 label** has no Zero Gamma on 23 % of SPX-complex days (the label is the sign at spot there); the "≈ 18 %" figure is replaced.
- **Families:** squeeze-fire 36, directional 30, index hold 7, index premium 8, cross-sectional 6 (= straddle, one family), squeeze-state 2, earnings-event 0. `python -m qb.ledger check` must pass.
- Nothing was re-run as a trial tonight; no trial charged; no holdout opened.

## What you may do next (under the delegation)
- The blueprint's remaining build order (`docs/LLM_QUANT_OPERATION_2026-09-12.md` §8): the Critic as a scripted seat, the fill simulator on the Alpaca options feed, the journal table. No new registration is owed.
- **The S15 successor at the measured borrow** (directional 31, validation, DG-11 gate) is ready to run once the operator supplies the borrow figure and a ledger row is written: the code takes its window from `block_calendar` and freezes paths at the hard end; entry counts 6,060 train / 4,069 validation from `rates`. Its `prep()` must compute dollar volume on raw close (`close / adj_factor × volume`) before it runs, and the new code hash goes into the ledger row.
- Any registry study on a single name needs `universe_policy: "liquid_chain"` and an explicit `fill`.

## What you must not do
No indicator batch, no re-cut, no lowered bar, no holdout, no new registration before reading MASTERPLAN §6 and §1a. Do not fetch from a vendor API; the mirror is the only source. Do not print or store any token or key. Do not touch the archived builds. If you cannot reach the Mac venv, record your environment in every RESULTS entry as S21 did.

## The operator's two actions (unchanged, in order of value)
1. The borrow check: the hard-to-borrow status and fee thinkorswim shows on twenty recent post-earnings down-gap names.
2. The journal (`journal/TEMPLATE.md`, zero rows).
