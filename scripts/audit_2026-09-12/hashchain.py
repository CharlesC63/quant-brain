import glob
import hashlib
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]
# recorded -> (file whose hash it is, source of the record)
checks = [
 ("lake/s1_panel_v1/panel.parquet", "5093886e8c141c09", "LAKE_ACCESS local rebuild; s12/s9/s11/macro meta panel_sha256"),
 ("lake/s2/gex_strikes.parquet", "3b1e8a6141721086", "S2 meta strikes_sha256"),
 ("lake/s2/gamma_profile.parquet", "7def87e48e2a9a0d", "LAKE_ACCESS"),
 ("lake/s2/gamma_profile_v2.parquet", "5d59444db4596277", "s2_gamma_regime_v2 meta profile_sha256 (local)"),
 ("lake/s2/s2_gamma_regime_v2.parquet", "9ceeabf6d4c0965a", "LAKE_ACCESS local; s9 meta regime_sha256"),
 ("lake/s7/s7_spx_puts.parquet", "5516dedae8c97d44", "LAKE_ACCESS"),
 ("lake/s7/feats_spy.parquet", "9ae332af4c1bb25c", "LAKE_ACCESS"),
 ("lake/s11/s11_events.parquet", "5a91ceb0f1a7c267", "s11 meta hashes.events; s9 meta events_sha256"),
 ("lake/s12/s12_entries.parquet", "f82e9396ac53dcb5", "features_daily meta entries_sha256; bootstrap"),
 ("lake/s9/s9_features.parquet", "504cebe92d46e207", "CLAUDE.md / bootstrap recorded"),
 ("lake/s8/s8_a5_panel.parquet", "44bd13bdfdc55296", "s8_hedged meta a5_sha256"),
 ("lake/s8/s8_path_quotes.parquet", "8cfca1bdf931e381", "s8_hedged meta path_sha256"),
 ("lake/s8/s8_straddle_quotes.parquet", "0a00434fcf73cbd2", "s8_a5_panel meta quotes_sha256"),
 ("research/S1-surface-compression/code/strikes_rank_2016_2026.parquet", "4129d3a2b1eee72b", "s12/s8 meta rank_sha256"),
 # code files vs recorded code hashes
 ("research/S12-early-squeeze-entry/code/s12_entry.py", "6bed149b56b96575", "s12_entries meta code_sha256"),
 ("docs/dashboard/build_features.py", "37d6bc8b00a18176", "features_daily meta code_sha256"),
 ("docs/dashboard/build_macro.py", "104c17882a709924", "macro meta code_sha256"),
 ("research/S9-fire-feature-importance/code/s9_features.py", "103b7b14a95b8f51", "s9 meta code_sha256"),
 ("research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py", "7824af378755e1b0", "CLAUDE.md: S1b-v2 code hash now 7824af378755e1b0 (meta on disk 19f8396a08364b30)"),
 ("research/S2-gex-proxy-regime/code/s2_profile_v2.py", "35b5b0aa48194fe1", "gamma_profile_v2 meta code_sha256"),
 ("research/S2-gex-proxy-regime/code/s2_regime_from_profile.py", "7ed24ec50757a783", "s2_gamma_regime_v2 meta code_sha256"),
 ("research/S11-pre-earnings-straddle/code/s11_reach.py", "814f503560aaea3d", "s11 meta hashes.code"),
 ("research/S12-early-squeeze-entry/code/s12_chains.py", "bc468634b217e497", "s12_chain_daily meta code_sha256"),
 ("research/S8-cross-sectional-options/code/s8_panel.py", "5c249add72ff4604", "s8_a5_panel meta code_sha256"),
 ("research/S8-cross-sectional-options/code/s8_hedged.py", "d77a06df22824d17", "s8_hedged meta code_sha256"),
]
for m in ["c1_squeeze_internals","c2_trend_structure","c3_composite_scores","c4_oscillators","c5_htf_alignment","c6_extension","c7_volume"]:
    with open(ROOT/"lake/s9/s9_features.parquet.meta.json") as fh:
        rec = json.load(fh)["ports_sha256"][m]
    checks.append((f"research/S9-fire-feature-importance/code/ports/{m}.py", rec, "s9 meta ports_sha256"))
bad = 0
for f, rec, src in checks:
    p = ROOT/f
    if not p.exists(): print(f"MISSING  {f}  (recorded {rec}; {src})"); bad += 1; continue
    h = sha(p); ok = h == rec
    if not ok: bad += 1
    print(f"{'OK   ' if ok else 'DRIFT'}  {f}  current {h}  recorded {rec}  [{src}]")
print("mismatches:", bad)
# study-level meta files that record their own input hashes
for mf in sorted(glob.glob(str(ROOT/"research/S*/**/*.meta.json"), recursive=True)):
    print("--", os.path.relpath(mf, ROOT))
    with open(mf) as fh:
        print("   ", fh.read().replace("\n"," ")[:600])
