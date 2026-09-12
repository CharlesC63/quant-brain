# Handoff verification, Cowork session, 2026-09-12 (late)

Run by the Cowork orchestrator on the Desktop copy through the mounted folder, against the checklist the Mac session sent. Each line gives the expected answer and the one obtained. "VM" is the Cowork Linux VM, which mounts the Mac's repo folder but cannot reach the Mac's venv, `pre-commit` binary, AWS profile, or full memory.

## 1. Repository and record
- Expected HEAD `9b67f3a`, clean. **Obtained `a2bfe67` on `master`** (the Critic seat, committed on top of `9b67f3a` before the checklist arrived); tree clean except the tracked-but-ignored `msg.txt`.
- `python -m qb.ledger check`: **passes.** `families`: squeeze-fire 36, directional 30, index hold 7, index premium 8, cross-sectional 6 with straddle as its alias, squeeze-state 2, earnings-event 0. **As expected.**
- `pre-commit run --all-files`: **not runnable in the VM** (`pre-commit` not found; `~/.venvs/quant-brain-py311` not found). The five hooks' checks were run by hand under the VM venv: ruff clean, ledger check OK, registry spec 8/8, no credential pattern in the staged diff, no `.ts` newly staged. **Note for the Mac:** `git ls-files` carries seven tracked `.ts` files under `sources/tos-suite/` (the operator's own thinkorswim studies, not Simpler source, per INDEX). They predate the hook; any future edit to them will trip `no-simpler-source` and the hook's regex should exempt that folder or the files should be renamed `.thinkscript`.

## 2. Environment
- Expected 3.11.x / 2.3.3 / 2.2.6 / 25.0.1 / 1.17.1 / 1.9.0. **The VM cannot reach that venv.** VM venv: Python 3.10.12, pandas 2.2.3, numpy 2.2.6, pyarrow 25.0.1, scipy 1.15.3, no scikit-learn. Recorded here and in any RESULTS entry this session writes (none tonight). No new venv created beyond the VM's existing `~/qb311`.

## 3. Lake
- `bootstrap_lake.sh` **not re-run** from the VM (needs the `optionsrr` AWS profile and 1.2 GB of reads; the Mac's rebuilt lake is the one mounted).
- `lake/corpactions/splits.parquet` → **d176711949cd8c9a. As expected.**
- `lake/s12/s12_entries.parquet.meta.json`: fills **77,743**, fires **120,004**, split bars **580**, gap bars **253**, vendor rows unmatched **23**, code 668ba21245f11c72, splits d176711949cd8c9a. **As expected.** The archived `s12_entries_2026-09-06` meta still reads 77,756 / 120,013 / 489 / 264 and was not touched.
- `python -m qb.tests.test_registry`: **8/8**, including the S16 reference on the rebuilt feature table.
- IV holes: **91** documented (`DATA_AUDIT` §1 table, LAKE_ACCESS). CBOE holiday rows: **32 from 2022-05-30** documented (`DATA_AUDIT` F7). Neither touched.

## 4. Corrections not undone
- `research/S15-post-earnings-short/RESULTS.md` **ends with the two audit corrections** (the tercile withdrawal and the embargo re-read: +63.0 bp, month [−11.3, +136.3] at 3 %; +84.3 [+10.2, +157.5] at 0.5 %).
- S13 and S15 registrations **carry the dated embargo note** (S13 HYPOTHESIS line 59; S15 lines 34, 49).
- Live record grep for the withdrawn phrasings: every hit is a dated entry that states the correction. Two lines in the blueprint that still leaned on the old readings were reworded tonight (S15 option-form row; the §8 week-1 row now names the families as 36 / 30 / 7 / 8 / 6 / 2 / 0).

## 5. May and may not
- Started tonight before the checklist: the Critic seat (permitted). Nothing else started. No study re-run, no holdout, no registration, no indicator batch, archived builds untouched, no vendor API call, no push.

## 6. The S15 successor on this machine
- `s15_pead_short.py rates --block valid` **is not runnable in the VM**: the process is killed at `prep(features)` (exit 137, out of memory loading the 4.5M-row feature table). The Mac session's figure of **4,069** validation entries stands as the number to use when the borrow check comes in. The successor runs on the Mac, not from here.
