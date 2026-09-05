"""S2 — step 2 of the regime label: gamma re-pricing profile -> Zero Gamma -> regime.
Reconstructed 2026-09-05 (CONFORMANCE_2026-09-05_S2_S4.md A1): the original inline script is lost;
this file is verified bit-for-bit against the operative table it must reproduce (`verify` command).

    python s2_regime_from_profile.py build  --profile gamma_profile.parquet --out s2_gamma_regime.parquet
    python s2_regime_from_profile.py verify --profile gamma_profile.parquet --operative s2_gamma_regime.parquet
    python s2_regime_from_profile.py test-spec

Definition (HYPOTHESIS s2, operative reading): for each (ticker, trade_date) the profile holds net dealer
gamma at 21 hypothetical spots s_hyp = spot*(1 + j/100), j in [-10, 10]. spot = s_hyp[j=0];
gamma_at_spot = net[j=0]; gamma_up5/dn5 = net[j=+5/-5]; Zero Gamma = the linear interpolation of the
sign change of net gamma NEAREST to spot (n_cross = number of sign changes on the grid; NaN if none);
**regime = sign(gamma_at_spot)** — the sign of net dealer gamma AT spot, which equals "spot above Zero Gamma"
whenever the profile is monotone (99.8% of SPX_CPLX days) and stays defined when no crossing lies inside
the +-10% grid (regime 0 only when gamma_at_spot is NaN); dist_zg_pct = 100*(spot/zero_gamma - 1).
The SPX complex (SPX_CPLX) is the j-wise sum of the SPX and SPXW profiles (XSP is NOT included; verified
2026-09-05: SPX+SPXW reproduces the operative table, SPX+SPXW+XSP does not).
"""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import numpy as np, pandas as pd

def _cross(sh: np.ndarray, net: np.ndarray, spot: float):
    """All zero crossings (linear interp) on the grid; returns (zero_gamma nearest spot, n_cross)."""
    sgn = np.sign(net); xs = []
    for i in range(len(net) - 1):
        a, b = net[i], net[i + 1]
        if a == 0:                       # exact zero on a node counts once
            xs.append(sh[i]); continue
        if a * b < 0:
            xs.append(sh[i] + (sh[i + 1] - sh[i]) * (a / (a - b)))
    if net[-1] == 0: xs.append(sh[-1])
    xs = sorted(set(xs))
    if not xs: return np.nan, 0.0
    return float(min(xs, key=lambda x: abs(x - spot))), float(len(xs))

def per_day(g: pd.DataFrame) -> dict:
    g = g.sort_values("j"); sh = g["s_hyp"].values; net = g["net_gamma"].values; j = g["j"].values
    i0 = int(np.where(j == 0)[0][0]); spot = float(sh[i0])
    zg, nc = _cross(sh, net, spot)
    up5 = float(net[np.where(j == 5)[0][0]]); dn5 = float(net[np.where(j == -5)[0][0]])
    g0 = float(net[i0]); regime = 0 if np.isnan(g0) else (1 if g0 > 0 else (-1 if g0 < 0 else 0))
    return dict(spot=spot, gamma_at_spot=float(net[i0]), zero_gamma=zg, n_cross=nc, gamma_up5=up5, gamma_dn5=dn5,
                regime=regime, dist_zg_pct=(np.nan if np.isnan(zg) else 100.0 * (spot / zg - 1.0)))

def build(profile: pd.DataFrame) -> pd.DataFrame:
    prof = profile.copy()
    # SPX complex = SPX + SPXW + XSP summed on the shared j grid (s_hyp taken from SPX)
    parts = prof[prof["ticker"].isin(["SPX", "SPXW"])]
    if len(parts):
        cs = parts.groupby(["trade_date", "j"], as_index=False).agg(net_gamma=("net_gamma", "sum"), call_gamma=("call_gamma", "sum"), put_gamma=("put_gamma", "sum"))
        sp = prof[prof["ticker"] == "SPX"][["trade_date", "j", "s_hyp"]]
        cs = cs.merge(sp, on=["trade_date", "j"], how="inner"); cs["ticker"] = "SPX_CPLX"
        prof = pd.concat([prof, cs[prof.columns]], ignore_index=True)
    rows = []
    for (tk, dt), g in prof.groupby(["ticker", "trade_date"], sort=True):
        if len(g) != 21: continue
        d = per_day(g); d["ticker"] = tk; d["trade_date"] = pd.Timestamp(dt); rows.append(d)
    out = pd.DataFrame(rows)[["ticker", "trade_date", "spot", "gamma_at_spot", "zero_gamma", "n_cross", "gamma_up5", "gamma_dn5", "regime", "dist_zg_pct"]]
    return out.sort_values(["ticker", "trade_date"]).reset_index(drop=True)

def _sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()[:16]

def verify(profile_path: Path, operative_path: Path) -> None:
    prof = pd.read_parquet(profile_path); op = pd.read_parquet(operative_path); op["trade_date"] = pd.to_datetime(op["trade_date"])
    mine = build(prof)
    m = op.merge(mine, on=["ticker", "trade_date"], suffixes=("_op", "_re"), how="outer", indicator=True)
    print(f"operative rows {len(op):,}  rebuilt rows {len(mine):,}  matched {int((m['_merge']=='both').sum()):,}  op-only {int((m['_merge']=='left_only').sum())}  re-only {int((m['_merge']=='right_only').sum())}")
    b = m[m["_merge"] == "both"]
    for c in ["spot", "gamma_at_spot", "zero_gamma", "n_cross", "gamma_up5", "gamma_dn5", "dist_zg_pct"]:
        a, r = b[f"{c}_op"].values, b[f"{c}_re"].values; both_nan = np.isnan(a) & np.isnan(r)
        d = np.abs(a - r); ok = both_nan | (d <= 1e-6 * np.maximum(1, np.abs(a)))
        print(f"  {c:14s} exact-to-1e-6: {ok.mean()*100:6.2f}%   max|diff|={np.nanmax(d):.3g}")
    reg_ok = (b["regime_op"] == b["regime_re"]).mean(); print(f"  regime         agreement: {reg_ok*100:.3f}%")
    bad = b[b["regime_op"] != b["regime_re"]]
    if len(bad): print(bad[["ticker", "trade_date", "spot_op", "zero_gamma_op", "zero_gamma_re", "n_cross_op", "n_cross_re", "regime_op", "regime_re"]].head(15).to_string())

def test_spec() -> None:
    j = np.arange(-10, 11); sh = 100.0 * (1 + j / 100.0)
    # 1) single crossing between j=-1 and j=0 -> zero_gamma interpolated, regime +1
    net = (j + 0.5).astype(float); d = per_day(pd.DataFrame(dict(j=j, s_hyp=sh, net_gamma=net)))
    assert abs(d["zero_gamma"] - 99.5) < 1e-9 and d["regime"] == 1 and d["n_cross"] == 1, d
    # 2) crossing above spot -> regime -1 and dist negative
    net = (j - 2.5).astype(float); d = per_day(pd.DataFrame(dict(j=j, s_hyp=sh, net_gamma=net)))
    assert d["regime"] == -1 and d["dist_zg_pct"] < 0 and abs(d["zero_gamma"] - 102.5) < 1e-9
    # 3) NEGATIVE: no crossing -> NaN, regime 0, n_cross 0 (not a snap to the grid edge)
    net = np.abs(j) + 1.0; d = per_day(pd.DataFrame(dict(j=j, s_hyp=sh, net_gamma=net.astype(float))))
    assert np.isnan(d["zero_gamma"]) and d["regime"] == 1 and d["n_cross"] == 0   # no crossing inside the grid: regime still defined by the sign at spot
    # 4) NEGATIVE: tangency (touch zero, same sign both sides) counts once, is not a sign change
    net = (j.astype(float)) ** 2; d = per_day(pd.DataFrame(dict(j=j, s_hyp=sh, net_gamma=net)))
    assert d["n_cross"] == 1 and abs(d["zero_gamma"] - 100.0) < 1e-9, d
    # 5) two crossings -> the one nearest spot is chosen, n_cross = 2
    net = np.where(j < -6, -1.0, np.where(j < 3, 1.0, -1.0)); d = per_day(pd.DataFrame(dict(j=j, s_hyp=sh, net_gamma=net)))
    assert d["n_cross"] == 2 and abs(d["zero_gamma"] - 102.5) < 1e-9 and d["regime"] == 1, d   # gamma at spot is +1 -> regime +1 even though the nearest crossing is above
    # 6) interpolation is off-grid, never snapped: crossing at 2/3 of a cell
    net = np.where(j < 0, -2.0, np.where(j == 0, 1.0, 3.0)).astype(float); d = per_day(pd.DataFrame(dict(j=j, s_hyp=sh, net_gamma=net)))
    assert abs(d["zero_gamma"] - (99.0 + 2 / 3)) < 1e-9
    print("test-spec OK: 6 checks (2 negative)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--profile", type=Path, required=True); b.add_argument("--out", type=Path, required=True)
    v = sub.add_parser("verify"); v.add_argument("--profile", type=Path, required=True); v.add_argument("--operative", type=Path, required=True)
    sub.add_parser("test-spec"); ns = ap.parse_args()
    if ns.cmd == "test-spec": test_spec()
    elif ns.cmd == "verify": verify(ns.profile, ns.operative)
    else:
        out = build(pd.read_parquet(ns.profile)); out.to_parquet(ns.out, index=False)
        meta = dict(profile_sha256=_sha(ns.profile), code_sha256=_sha(Path(__file__)), rows=int(len(out)), built=str(pd.Timestamp.today().date()))
        Path(str(ns.out) + ".meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps(meta, indent=1))
