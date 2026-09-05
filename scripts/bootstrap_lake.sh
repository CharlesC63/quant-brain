#!/usr/bin/env bash
# Rebuild the local research lake for quant-brain on a machine that has the `optionsrr` AWS profile.
# Everything here is a read of the 703 mirror (no vendor API, no purchase) followed by deterministic rebuilds
# whose code and hashes live in research/*/code. Run from the repo root:  bash scripts/bootstrap_lake.sh
# Target: ./lake/  (gitignored). Idempotent — skips objects that already exist.
set -euo pipefail
B=s3://optionsrr-703-research-569016464204
P=${AWS_PROFILE:-optionsrr}
L=${LAKE_DIR:-lake}
mkdir -p "$L"/s1_panel_v1 "$L"/s2 "$L"/s4 "$L"/s7
py() { python3 - "$@"; }

echo "== 1/5 S1 panel (Athena export, 5 parts, ~742 MB) -> $L/s1_panel_v1/panel.parquet"
aws s3 sync "$B/quant-brain/exports/s1_panel_v1/" "$L/s1_panel_v1/parts/" --profile "$P"
[ -f "$L/s1_panel_v1/panel.parquet" ] || py <<'PY'
import pandas as pd, glob, os
L=os.environ.get("LAKE_DIR","lake"); parts=sorted(glob.glob(f"{L}/s1_panel_v1/parts/*"))
df=pd.concat([pd.read_parquet(p) for p in parts], ignore_index=True).sort_values(["ticker","trade_date"])
df.to_parquet(f"{L}/s1_panel_v1/panel.parquet", index=False); print("panel rows", len(df))
PY
# sha256 of the panel used by every S-file: c6cc09a0330afd5a (first 16 hex). Verify:
py <<'PY'
import hashlib, os; L=os.environ.get("LAKE_DIR","lake")
h=hashlib.sha256(open(f"{L}/s1_panel_v1/panel.parquet","rb").read()).hexdigest()[:16]
print("panel sha256:", h, "(expected c6cc09a0330afd5a; a different value means the concatenation order differs — the rows are the same, but re-record the hash in any new RESULTS)")
PY

echo "== 2/5 S2 inputs: gex_strikes (~218 MB) and the frozen v1 re-pricing grid (~20 MB)"
aws s3 sync "$B/quant-brain/lake/s2_gex_strikes/" "$L/s2/gex_strikes_parts/" --profile "$P"
aws s3 sync "$B/quant-brain/lake/s2_gamma_profile/" "$L/s2/gamma_profile_parts/" --profile "$P"
py <<'PY'
import pandas as pd, glob, os
L=os.environ.get("LAKE_DIR","lake")
for name in ["gex_strikes","gamma_profile"]:
    out=f"{L}/s2/{name}.parquet"
    if not os.path.exists(out):
        df=pd.concat([pd.read_parquet(p) for p in sorted(glob.glob(f"{L}/s2/{name}_parts/*"))], ignore_index=True); df.to_parquet(out, index=False); print(name, len(df))
PY
echo "   rebuilding the v2 re-pricing grid and the v2 regime label (research/S2 Amendment 3) ..."
python3 research/S2-gex-proxy-regime/code/s2_profile_v2.py test-spec
[ -f "$L/s2/gamma_profile_v2.parquet" ] || python3 research/S2-gex-proxy-regime/code/s2_profile_v2.py build --strikes "$L/s2/gex_strikes.parquet" --out "$L/s2/gamma_profile_v2.parquet"
python3 research/S2-gex-proxy-regime/code/s2_regime_from_profile.py test-spec
[ -f "$L/s2/s2_gamma_regime_v2.parquet" ] || python3 research/S2-gex-proxy-regime/code/s2_regime_from_profile.py build --profile "$L/s2/gamma_profile_v2.parquet" --out "$L/s2/s2_gamma_regime_v2.parquet"
echo "   verify the frozen v1 label reproduces from the v1 grid (expect 33,461/33,464):"
python3 research/S2-gex-proxy-regime/code/s2_regime_from_profile.py verify --profile "$L/s2/gamma_profile.parquet" --operative research/S2-gex-proxy-regime/data/s2_gamma_regime.parquet | tail -2

echo "== 3/5 S1b-v2 events (the taught squeeze fire; ~5 min)"
[ -f "$L/s1_panel_v1/s1b2_events.parquet" ] || python3 research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py build --panel "$L/s1_panel_v1/panel.parquet" --rank research/S1-surface-compression/code/strikes_rank_2016_2026.parquet --out "$L/s1_panel_v1/s1b2_events.parquet"

echo "== 4/5 S7 puts export (SPX, SPXW, SPY puts with bid/ask, DTE<=60; ~225 MB)"
aws s3 sync "$B/quant-brain/lake/s7_spx_puts/" "$L/s7/parts/" --profile "$P"
py <<'PY'
import pandas as pd, glob, os
L=os.environ.get("LAKE_DIR","lake"); out=f"{L}/s7/s7_spx_puts.parquet"
if not os.path.exists(out):
    df=pd.concat([pd.read_parquet(p) for p in sorted(glob.glob(f"{L}/s7/parts/*"))], ignore_index=True); df.to_parquet(out, index=False); print("puts", len(df))
p=pd.read_parquet(f"{L}/s1_panel_v1/panel.parquet", columns=["ticker","trade_date","atm_iv_30d","term_slope_30_90","hv_20d"])
p[p.ticker=="SPY"].drop(columns="ticker").to_parquet(f"{L}/s7/feats_spy.parquet", index=False)
PY

echo "== 5/5 S4 daily table is small and lives in the repo (research/S4-regime-classifier/data/)."
echo "Done. Local lake:"; du -sh "$L"/*
echo "Re-running a study: see the docstring at the top of each research/*/code/*.py. Never open a holdout without a ledger row."
