# ORATS SMV mirror top-up — 2026-06-25 → current (operator runbook, written 2026-09-03)

> **STATUS: PARKED (operator decision 2026-09-03).** No further ORATS data will be purchased until the system proves it works (QDP s7 decision). Nothing below is pending; the runbook is kept so the top-up is a 15-minute job on the day data is bought. Until then the research edge is 2026-06-24.

**Why this exists.** The 703 lake's strikes end at 2026-06-24 because the vendor mirror `s3://optionsrr-703-research-569016464204/orats/smv_strikes/` ends there (4,903 day-zips, 2007-01-03 → 2026-06-24; `BUCKET_STUDY.md §3`). Everything downstream — `historical/{T}/strikes`, `iv_surface`, `strikes_ext`, and this repo's Athena tables — inherits that edge. S2 part (A) (proxy vs SpotGamma agreement on the Squeeze Intel names, ground truth 2026-07-27 → 09-02, 26 issues) cannot run until the mirror covers that window.

**Why it is an operator act and not mine.** OptionsRR's own constitution: vendor data enters only via operator-run bulk mirrors; research never calls vendor APIs (LOCK-048 am-001); the legal writers to the mirror are `scripts/ingest_massive_flatfiles.py` and *operator-run* `aws s3 sync` of the local ORATS bulk (LOCK-045 am-002 §am-002-1). The ORATS download itself needs the operator's ORATS login/token, which I do not handle. The earlier idea of ~2,600 `hist/strikes` API requests is withdrawn — the bulk path is the sanctioned one and tops up every ticker at once.

## 1. What is missing (measured 2026-09-03 via `list-objects-v2`)

- **49 trading days: 2026-06-25 → 2026-09-02** (2026-07-03 is the Independence Day holiday; no zip expected):
  `20260625 20260626 20260629 20260630 20260701 20260702 20260706 20260707 20260708 20260709 20260710 20260713 20260714 20260715 20260716 20260717 20260720 20260721 20260722 20260723 20260724 20260727 20260728 20260729 20260730 20260731 20260803 20260804 20260805 20260806 20260807 20260810 20260811 20260812 20260813 20260814 20260817 20260818 20260819 20260820 20260821 20260824 20260825 20260826 20260827 20260828 20260831 20260901 20260902`
- **1 truncated day to replace: 2026-06-18** (1,156,401 bytes in the mirror; healthy 2026 days are 107–110 MB). It is in the known truncated-day inventory (`config/truncated_strike_days.txt`; 24 such days in 2026) — re-download and let the transcode resume heal it, as in the EDGE-13 heal runbook.
- Add each later trading day as it becomes available; the mirror is the freshness ceiling for the whole lake.

Expected size: ≈ 50 × ~108 MB ≈ 5.4 GB.

## 2. Steps (≈ 15 minutes of attention; the transcode runs unattended)

1. **Download** from the ORATS account the daily SMV strikes files `ORATS_SMV_Strikes_YYYYMMDD.zip` for the days in §1 into the local bulk archive year folder (the runbook location is `/Users/charleslyding/Desktop/ORATS_Historical_Bulk/2026/`; the M1.0 runbook later relocated the archive to `~/Library/Application Support/optionsrr/orats_historical_bulk_archive/` — use whichever folder is current and keep one).
2. **Verify** each file: `unzip -tq <file>` exits 0 and the size is > 20 MB (the BUCKET_STUDY truncation screen). The EDGE-13 runbook's batch snippet does this for a list of days.
3. **Sync to the mirror** (operator-run, the legal writer):
   ```bash
   aws s3 sync "<archive>/2026/" "s3://optionsrr-703-research-569016464204/orats/smv_strikes/2026/" \
     --exclude "*" --include "ORATS_SMV_Strikes_2026*.zip" --profile optionsrr --size-only
   ```
   `--size-only` makes the replaced 2026-06-18 zip upload (size differs) without re-uploading the ~120 healthy days.
4. **Transcode** the affected months with the sole legal writer (resumable; per-month sidecars; forbid-guard the deep window as the docstring shows):
   ```bash
   cd /Users/charleslyding/Documents/Projects/optionsrr
   PYTHONPATH=src uv run --no-sync python scripts/ingest/transcode_orats_strikes.py \
     --months 2026-06 2026-07 2026-08 2026-09 \
     --forbid-from 2007-01-01 --forbid-to 2026-05-31 \
     --budget-requests 200000 --budget-gb 80
   ```
   Budget sizing: the O-2 window (2022-01 → 2026-07, ~55 months) was run at 1.5 M requests / 700 GB, i.e. ≈ 27 k requests and ≈ 13 GB per month; four months with headroom ≈ 200 k / 80 GB. Both ceilings are OPERATOR-SETS.
5. **Derive** the dependent datasets for the same months, in the order the drivers expect (each is local-mirror-only; refresh the local caches first if they are stale): `derive_iv_surface_v2.py --start-month 2026-06 --end-month 2026-09` (run `--validate-only` first), `derive_strikes_ext.py`, and — once the Massive bars mirror is topped up (it ends 2026-07-03; M1.1 runbook) — `derive_underlying_features.py`. Bump `--derivation-version` only where the driver's overwrite rule requires it.
6. **Update** `config/data_coverage.yaml` `coverage_end` stamps (strikes, iv_surface) — the EDGE-13 gap-closure pattern.

## 3. What I do once the mirror has the days (my side, no operator action)

- Rebuild the `quant_brain` Athena manifests for `strikes` (the split symlink tables and the `s2_gex_strikes` / `s2_gamma_profile` CTAS) for 2026-06 → 2026-09; refresh `LAKE_ACCESS.md` coverage.
- Run **S2 part (A)** as pre-registered: proxy regime sign vs the Squeeze Intel `gamma_flip`, Call/Put Wall within one strike, by name and by day, for 2026-07-27 → 09-02, plus the SPX levels of 2026-08-25. Hurdle 80 % / 60 %.
- Extend S1/S1b/S4 tables to the new edge in the next runs.

## 4. Verification queries (after step 4)

```sql
-- new strike days visible to the lake (run after the manifests are rebuilt)
SELECT ticker, count(distinct trade_date) AS days, max(trade_date) AS last_day
FROM quant_brain.strikes_2026h2 WHERE ticker IN ('SPY','SPX','SPXW','QQQ') GROUP BY 1;
```
(A `s3api list-objects-v2 --prefix orats/smv_strikes/2026/` sorted by key should end at the newest downloaded day, with every 2026 object > 20 MB except the vendor's genuine short days.)
