# Data audit 2026-09-12 — scripts and logs

Run from the repo root with the study venv (`~/.venvs/quant-brain-py311/bin/python`). Each script reads the lake and the recorded
study outputs only; none computes a new outcome or opens the holdout.

| Script | What it checks | Log |
|---|---|---|
| `hashchain.py` | every recorded input / code hash in the lake `.meta.json` files, `LAKE_ACCESS.md` and the study metas against the current bytes | printed |
| `integrity.py` | the panel (keys, OHLC, NaN, calendar, survivorship, IV holes), the feature table (split adjustment vs the panel, known splits, split-volume test), the S7 / S8 option quote tables, the CBOE mirror, the S2 regime table, the S11 events, block bleed in the S15 bet tables | `integrity_2026-09-12.log` |
| `splitcheck.py` | for every detected split bar: share volume after vs before against 1/ratio; the misread real events; which recorded bet tables hold a position across one | `splitcheck_2026-09-12.log`, `sources/data-lake/split_volume_test_2026-09-12.csv` |
| `s15_audit.py` | S15's recorded bets: the fill-bar decomposition and the dollar-volume terciles recomputed on raw dollar volume | `s15_audit_2026-09-12.log` |

`spectests_2026-09-12.log` is the output of every study's `test-spec` under the venv on 2026-09-12 (16 files, all pass).
Findings: `docs/DATA_AUDIT_2026-09-12.md`.
