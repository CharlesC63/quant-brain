#!/usr/bin/env bash
# Rebuild the local research lake for quant-brain on a machine that has the `optionsrr` AWS profile.
# Everything here is a read of the 703 mirror (no vendor API, no purchase) followed by deterministic rebuilds
# whose code and hashes live in research/*/code. Run from the repo root:  bash scripts/bootstrap_lake.sh
# Target: ./lake/  (gitignored). Idempotent — skips objects that already exist.
#
# Hash discipline (T1, verified on the Mac 2026-09-05 — sources/data-lake/LAKE_ACCESS.md "Local rebuild"):
#   * Single-part Athena outputs (gex_strikes, gamma_profile, s7_spx_puts) are copied VERBATIM so their sha256
#     equals what every study .meta.json records (3b1e8a6141721086, 7def87e48e2a9a0d, 5516dedae8c97d44).
#     Re-writing them through pandas changes the bytes and breaks that chain — never do it.
#   * The S1 panel is 5 parts and must be concatenated; its byte hash depends on the parquet writer
#     (cloud build c6cc09a0330afd5a; Mac / pyarrow 23.0.0 build 5093886e8c141c09). Its CONTENT is what is
#     checked: rows / tickers / date range, a library-independent content fingerprint via scripts/content_fingerprint.py (d9d6485ebeaea1e7 on both the Mac and the cloud copy, 2026-09-05),
#     and the S1b-v2 rebuild reproducing fires_total 119,749. Cite the local byte hash in any new RESULTS entry.
#   * S8: s8_straddle_quotes (1 part, verbatim, 0a00434fcf73cbd2) and the A5 panel rebuilt from it (9e54288fbe8e411b).
#   * Derived files (gamma_profile_v2, s2_gamma_regime_v2, s1b2_events) are rebuilt by the study code and also
#     differ byte-wise from the cloud copies; their content is checked against the frozen copies in research/.
set -euo pipefail
B=s3://optionsrr-703-research-569016464204
P=${AWS_PROFILE:-optionsrr}
L=${LAKE_DIR:-lake}
export LAKE_DIR="$L"
# Runtime: the 3.11 venv when present (the Mac's bare python3 = 3.14 + numpy 1.26.4 corrupts datetime pivots; CLAUDE.md §6).
PY=${PYTHON:-$HOME/.venvs/quant-brain-py311/bin/python}; [ -x "$PY" ] || PY=python3
mkdir -p "$L"/s1_panel_v1 "$L"/s2 "$L"/s4 "$L"/s7 "$L"/s8
py() { "$PY" - "$@"; }
sha() { shasum -a 256 "$1" | cut -c1-16; }
# assemble <parts_dir> <out.parquet> <recorded_sha|->  — one part: verbatim copy; several: concatenate.
assemble() {
  local parts="$1" out="$2" exp="$3"
  if [ ! -f "$out" ]; then
    local n; n=$(find "$parts" -type f | wc -l | tr -d ' ')
    if [ "$n" -eq 1 ]; then cp "$(find "$parts" -type f)" "$out"; echo "   $out <- verbatim copy of the single part"
    else PARTS="$parts" OUT="$out" py <<'PY'
import pandas as pd, glob, os
parts=sorted(glob.glob(os.environ["PARTS"]+"/*")); df=pd.concat([pd.read_parquet(p) for p in parts], ignore_index=True)
df.to_parquet(os.environ["OUT"], index=False); print("  ", os.environ["OUT"], "rows", len(df), "from", len(parts), "parts")
PY
    fi
  fi
  local h; h=$(sha "$out"); echo "   sha256 $out = $h (recorded $exp)"
  if [ "$exp" != "-" ] && [ "$h" != "$exp" ]; then echo "   !! differs from the recorded input hash — record the new value in the next RESULTS entry"; fi
}
echo "python = $("$PY" -c 'import sys,pandas,pyarrow,numpy,scipy; print(sys.version.split()[0], "pandas", pandas.__version__, "pyarrow", pyarrow.__version__, "numpy", numpy.__version__, "scipy", scipy.__version__)')"

echo "== 1/5 S1 panel (Athena export, 5 parts, ~742 MB) -> $L/s1_panel_v1/panel.parquet"
aws s3 sync "$B/quant-brain/exports/s1_panel_v1/" "$L/s1_panel_v1/parts/" --profile "$P"
[ -f "$L/s1_panel_v1/panel.parquet" ] || py <<'PY'
import pandas as pd, glob, os
L=os.environ["LAKE_DIR"]; parts=sorted(glob.glob(f"{L}/s1_panel_v1/parts/*"))
df=pd.concat([pd.read_parquet(p) for p in parts], ignore_index=True).sort_values(["ticker","trade_date"], kind="mergesort")
df.to_parquet(f"{L}/s1_panel_v1/panel.parquet", index=False); print("panel rows", len(df))
PY
py <<'PY'
import hashlib, os, pandas as pd
L=os.environ["LAKE_DIR"]; f=f"{L}/s1_panel_v1/panel.parquet"
print("panel sha256 (bytes):", hashlib.sha256(open(f,"rb").read()).hexdigest()[:16], "| cloud build c6cc09a0330afd5a, Mac/pyarrow-23 build 5093886e8c141c09 — writer-dependent; cite yours")
df=pd.read_parquet(f, columns=["ticker","trade_date"])
print("panel content: rows", len(df), "(expect 4528291) | tickers", df.ticker.nunique(), "(expect 1975) |", df.trade_date.min(), "->", df.trade_date.max(), "(expect 2016-07-05 -> 2026-07-09)")
PY
echo "   library-independent content fingerprint (expect d9d6485ebeaea1e7 = the cloud copy every S-file used; pd.util.hash_pandas_object is NOT stable across pandas versions, do not substitute it):"
"$PY" scripts/content_fingerprint.py "$L/s1_panel_v1/panel.parquet"

echo "== 2/5 S2 inputs: gex_strikes (~218 MB) and the frozen v1 re-pricing grid (~20 MB)"
aws s3 sync "$B/quant-brain/lake/s2_gex_strikes/" "$L/s2/gex_strikes_parts/" --profile "$P"
aws s3 sync "$B/quant-brain/lake/s2_gamma_profile/" "$L/s2/gamma_profile_parts/" --profile "$P"
assemble "$L/s2/gex_strikes_parts" "$L/s2/gex_strikes.parquet" 3b1e8a6141721086
assemble "$L/s2/gamma_profile_parts" "$L/s2/gamma_profile.parquet" 7def87e48e2a9a0d
echo "   rebuilding the v2 re-pricing grid and the v2 regime label (research/S2 Amendment 3; numpy RuntimeWarnings on zero-variance strikes are expected) ..."
"$PY" research/S2-gex-proxy-regime/code/s2_profile_v2.py test-spec
[ -f "$L/s2/gamma_profile_v2.parquet" ] || "$PY" research/S2-gex-proxy-regime/code/s2_profile_v2.py build --strikes "$L/s2/gex_strikes.parquet" --out "$L/s2/gamma_profile_v2.parquet"
"$PY" research/S2-gex-proxy-regime/code/s2_regime_from_profile.py test-spec
[ -f "$L/s2/s2_gamma_regime_v2.parquet" ] || "$PY" research/S2-gex-proxy-regime/code/s2_regime_from_profile.py build --profile "$L/s2/gamma_profile_v2.parquet" --out "$L/s2/s2_gamma_regime_v2.parquet"
echo "   verify the frozen v1 label reproduces from the v1 grid (expect 33,461/33,464 — regime agreement 99.991%; the 3 misses are the known-defective operative rows):"
"$PY" research/S2-gex-proxy-regime/code/s2_regime_from_profile.py verify --profile "$L/s2/gamma_profile.parquet" --operative research/S2-gex-proxy-regime/data/s2_gamma_regime.parquet
echo "   verify the rebuilt v2 label against the frozen copy in research/ (expect 33,463 rows, regime identical):"
py <<'PY'
import pandas as pd, numpy as np, os
L=os.environ["LAKE_DIR"]
a=pd.read_parquet(f"{L}/s2/s2_gamma_regime_v2.parquet"); b=pd.read_parquet("research/S2-gex-proxy-regime/data/s2_gamma_regime_v2.parquet")
m=a.merge(b,on=["ticker","trade_date"],suffixes=("_new","_old"),how="outer",indicator=True)
print("   rows", len(a), "/", len(b), "| matched", int((m._merge=="both").sum()), "| regime identical:", bool((m.regime_new==m.regime_old).all()), "| max|dZG|", float(np.nanmax(np.abs(m.zero_gamma_new-m.zero_gamma_old))))
PY

echo "== 3/5 S1b-v2 events (the taught squeeze fire; ~2–5 min)"
[ -f "$L/s1_panel_v1/s1b2_events.parquet" ] || "$PY" research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py build --panel "$L/s1_panel_v1/panel.parquet" --rank research/S1-surface-compression/code/strikes_rank_2016_2026.parquet --out "$L/s1_panel_v1/s1b2_events.parquet"
echo "   $(tr -d '\n ' < "$L/s1_panel_v1/s1b2_events.parquet.meta.json")"
echo "   recorded 2026-09-04: rows 4528291, fires_total 119749, code_sha256 19f8396a08364b30"

echo "== 4/5 S7 puts export (SPX, SPXW, SPY puts with bid/ask, DTE<=60; ~225 MB, 18,766,957 rows)"
aws s3 sync "$B/quant-brain/lake/s7_spx_puts/" "$L/s7/parts/" --profile "$P"
assemble "$L/s7/parts" "$L/s7/s7_spx_puts.parquet" 5516dedae8c97d44
[ -f "$L/s7/feats_spy.parquet" ] || py <<'PY'
import pandas as pd, os
L=os.environ["LAKE_DIR"]
p=pd.read_parquet(f"{L}/s1_panel_v1/panel.parquet", columns=["ticker","trade_date","atm_iv_30d","term_slope_30_90","hv_20d"])
p[p.ticker=="SPY"].drop(columns="ticker").to_parquet(f"{L}/s7/feats_spy.parquet", index=False); print("   feats_spy rows", int((p.ticker=="SPY").sum()), "(expect 2513)")
PY

echo "== 5/6 S8 straddle quotes (1,500 names x 120 monthly-expiration dates, DTE 26-37 and 0; ~182 MB, 16,256,553 rows) + the A5 formation panel"
aws s3 sync "$B/quant-brain/lake/s8_straddle_quotes/" "$L/s8/parts/" --profile "$P"
assemble "$L/s8/parts" "$L/s8/s8_straddle_quotes.parquet" 0a00434fcf73cbd2
[ -f "$L/s8/s8_a5_panel.parquet" ] || "$PY" research/S8-cross-sectional-options/code/s8_panel.py build --quotes "$L/s8/s8_straddle_quotes.parquet" --panel "$L/s1_panel_v1/panel.parquet" --out "$L/s8/s8_a5_panel.parquet"
echo "   $(tr -d '\n ' < "$L/s8/s8_a5_panel.parquet.meta.json")"
echo "   recorded 2026-09-05 (Amendment 2 build): rows 155760, months 116, in_universe 131210, dropped no_target_chain 2351 / no_settle_quote 4713, guarded_returns 1156, p1_first_month 2017-07-21; a5 sha256 44bd13bdfdc55296 (trial-1 build without hv_252d/gs_logHVIV was 9e54288fbe8e411b)"

echo "== 6/7 S9 feature table at the fire (7 spec ports + s9_features.py; ~2 min; no outcome column is read)"
mkdir -p "$L/s9"
[ -f "$L/s9/s9_features.parquet" ] || "$PY" research/S9-fire-feature-importance/code/s9_features.py build --panel "$L/s1_panel_v1/panel.parquet" --events "$L/s1_panel_v1/s1b2_events.parquet" --regime "$L/s2/s2_gamma_regime_v2.parquet" --out "$L/s9/s9_features.parquet"
echo "   $(tr -d '\n ' < "$L/s9/s9_features.parquet.meta.json" | cut -c1-400)"
echo "   recorded 2026-09-06: rows 70472, n_columns 109, features sha256 504cebe92d46e207, code 103b7b14a95b8f51 (S9 HYPOTHESIS Amendment 1)"

echo "== 7/8 S11 pre-earnings artifacts (pre-outcome only): events rebuilt by recover; survey quotes synced from the CTAS output"
mkdir -p "$L/s11"
[ -f "$L/s11/s11_events.parquet" ] || "$PY" research/S11-pre-earnings-straddle/code/s11_reach.py recover --panel "$L/s1_panel_v1/panel.parquet" --events "$L/s1_panel_v1/s1b2_events.parquet" --out "$L/s11/s11_events.parquet"
[ -f "$L/s11/s11_survey_quotes.parquet" ] || "$PY" research/S11-pre-earnings-straddle/code/s11_reach.py download --out "$L/s11/s11_survey_quotes.parquet"
echo "   recorded 2026-09-06: events 61735 (cffe87c9eae1b470), survey quotes 310296 rows (b9746e2d714c4bdb)"

echo "== 8a/9 Vendor split table (703 mirror massive-stocks/corpactions/splits.parquet, verbatim; data audit 2026-09-12 F2)"
mkdir -p "$L/corpactions"
[ -f "$L/corpactions/splits.parquet" ] || aws s3 cp "$B/massive-stocks/corpactions/splits.parquet" "$L/corpactions/splits.parquet" --profile "$P" --only-show-errors
echo "   sha256 $L/corpactions/splits.parquet = $(sha "$L/corpactions/splits.parquet") (recorded 2026-09-12: d176711949cd8c9a; 27,919 rows, ex_date 1978-10-25 -> 2026-09-29)"

echo "== 8/9 S12 early-entry table (operator rule, vendor-split-adjusted since 2026-09-12; no outcome column)"
mkdir -p "$L/s12"
[ -f "$L/s12/s12_entries.parquet" ] || "$PY" research/S12-early-squeeze-entry/code/s12_entry.py build --panel "$L/s1_panel_v1/panel.parquet" --rank research/S1-surface-compression/code/strikes_rank_2016_2026.parquet --out "$L/s12/s12_entries.parquet" --splits "$L/corpactions/splits.parquet"
echo "   $(tr -d '\n ' < "$L/s12/s12_entries.parquet.meta.json")"
echo "   recorded 2026-09-06 (price-only split rule, the build S12-S18 ran on): fills_total 77756, fires_total 120013, split_bars_adjusted 489, gap_bars_excluded 264; entries sha256 f82e9396ac53dcb5, code 6bed149b56b96575"
echo "   recorded 2026-09-12 (vendor split table d176711949cd8c9a, code 668ba21245f11c72): fills_total 77743, fires_total 120004, split_bars_adjusted 580, gap_bars_excluded 253, vendor_rows_unmatched 23; entries sha256 7911129e7fc1e9cd; features_daily 127835ac84e91c59; macro_daily fa3efc12505f70c2"

echo "== 9/9 Dashboard datasets: CBOE index mirror (VIX, VIX3M, VVIX, SKEW) and the macro/breadth daily table"
mkdir -p "$L/cboe_index" "$L/macro"
aws s3 sync s3://optionsrr-703-research-569016464204/mirrors/cboe_index/ "$L/cboe_index/" --profile optionsrr --exclude "*" --include "*.parquet" --only-show-errors
[ -f "$L/macro/macro_daily.parquet" ] || "$PY" docs/dashboard/build_macro.py
echo "   recorded 2026-09-07: 439 CBOE files; macro_daily 2554 rows 2016-07-05 -> 2026-07-16 (LAKE_ACCESS 'Dashboard datasets')"

echo "== S4 daily table is small and lives in the repo (research/S4-regime-classifier/data/)."
echo "Done. Local lake:"; du -sh "$L"/*
echo "Re-running a study: see the docstring at the top of each research/*/code/*.py. Never open a holdout without a ledger row."
