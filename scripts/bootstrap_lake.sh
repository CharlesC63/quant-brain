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
#   * Derived files (gamma_profile_v2, s2_gamma_regime_v2, s1b2_events) are rebuilt by the study code and also
#     differ byte-wise from the cloud copies; their content is checked against the frozen copies in research/.
set -euo pipefail
B=s3://optionsrr-703-research-569016464204
P=${AWS_PROFILE:-optionsrr}
L=${LAKE_DIR:-lake}
export LAKE_DIR="$L"
mkdir -p "$L"/s1_panel_v1 "$L"/s2 "$L"/s4 "$L"/s7
py() { python3 - "$@"; }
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
echo "python3 = $(python3 -c 'import sys,pandas,pyarrow,numpy,scipy; print(sys.version.split()[0], "pandas", pandas.__version__, "pyarrow", pyarrow.__version__, "numpy", numpy.__version__, "scipy", scipy.__version__)')"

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
python3 scripts/content_fingerprint.py "$L/s1_panel_v1/panel.parquet"

echo "== 2/5 S2 inputs: gex_strikes (~218 MB) and the frozen v1 re-pricing grid (~20 MB)"
aws s3 sync "$B/quant-brain/lake/s2_gex_strikes/" "$L/s2/gex_strikes_parts/" --profile "$P"
aws s3 sync "$B/quant-brain/lake/s2_gamma_profile/" "$L/s2/gamma_profile_parts/" --profile "$P"
assemble "$L/s2/gex_strikes_parts" "$L/s2/gex_strikes.parquet" 3b1e8a6141721086
assemble "$L/s2/gamma_profile_parts" "$L/s2/gamma_profile.parquet" 7def87e48e2a9a0d
echo "   rebuilding the v2 re-pricing grid and the v2 regime label (research/S2 Amendment 3; numpy RuntimeWarnings on zero-variance strikes are expected) ..."
python3 research/S2-gex-proxy-regime/code/s2_profile_v2.py test-spec
[ -f "$L/s2/gamma_profile_v2.parquet" ] || python3 research/S2-gex-proxy-regime/code/s2_profile_v2.py build --strikes "$L/s2/gex_strikes.parquet" --out "$L/s2/gamma_profile_v2.parquet"
python3 research/S2-gex-proxy-regime/code/s2_regime_from_profile.py test-spec
[ -f "$L/s2/s2_gamma_regime_v2.parquet" ] || python3 research/S2-gex-proxy-regime/code/s2_regime_from_profile.py build --profile "$L/s2/gamma_profile_v2.parquet" --out "$L/s2/s2_gamma_regime_v2.parquet"
echo "   verify the frozen v1 label reproduces from the v1 grid (expect 33,461/33,464 — regime agreement 99.991%; the 3 misses are the known-defective operative rows):"
python3 research/S2-gex-proxy-regime/code/s2_regime_from_profile.py verify --profile "$L/s2/gamma_profile.parquet" --operative research/S2-gex-proxy-regime/data/s2_gamma_regime.parquet
echo "   verify the rebuilt v2 label against the frozen copy in research/ (expect 33,463 rows, regime identical):"
py <<'PY'
import pandas as pd, numpy as np, os
L=os.environ["LAKE_DIR"]
a=pd.read_parquet(f"{L}/s2/s2_gamma_regime_v2.parquet"); b=pd.read_parquet("research/S2-gex-proxy-regime/data/s2_gamma_regime_v2.parquet")
m=a.merge(b,on=["ticker","trade_date"],suffixes=("_new","_old"),how="outer",indicator=True)
print("   rows", len(a), "/", len(b), "| matched", int((m._merge=="both").sum()), "| regime identical:", bool((m.regime_new==m.regime_old).all()), "| max|dZG|", float(np.nanmax(np.abs(m.zero_gamma_new-m.zero_gamma_old))))
PY

echo "== 3/5 S1b-v2 events (the taught squeeze fire; ~2–5 min)"
[ -f "$L/s1_panel_v1/s1b2_events.parquet" ] || python3 research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py build --panel "$L/s1_panel_v1/panel.parquet" --rank research/S1-surface-compression/code/strikes_rank_2016_2026.parquet --out "$L/s1_panel_v1/s1b2_events.parquet"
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

echo "== 5/5 S4 daily table is small and lives in the repo (research/S4-regime-classifier/data/)."
echo "Done. Local lake:"; du -sh "$L"/*
echo "Re-running a study: see the docstring at the top of each research/*/code/*.py. Never open a holdout without a ledger row."
