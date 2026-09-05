"""S2 — step 1 of the regime label, v2 (2026-09-05): per-strike gamma re-pricing profile from gex_strikes.
The original (v1) re-pricing script is lost (CONFORMANCE_2026-09-05_S2_S4.md A1) and could not be reproduced by
any single-sigma Black-Scholes construction (rel. RMSE 4-17% vs the surviving v1 grid). v2 is a NEW, documented,
spec-conformant construction; its agreement with v1 is measured, not assumed (`compare` command).

Construction (HYPOTHESIS s2: "net gamma by strike rebuilt from OI under the index convention; Zero Gamma = spot where
cumulative signed gamma crosses zero" -- the re-priced reading, RESULTS Run 1):
  * spot = the 0.5-delta strike interpolated from the front-expiry pair (k_a, d_a), (k_b, d_b) [same as v1: reproduces v1 spot exactly].
  * For each strike K the vendor's per-contract gamma at today's spot is g_K = (call_goi + put_goi) / (call_oi + put_oi).
    Its Black-Scholes total volatility w_K = sigma*sqrt(T) is backed out from g_K = phi(d1)/(S*w), d1 = (ln(S/K) + w^2/2)/w.
    gamma(w) is not monotone for far strikes (two roots straddling its peak); the root on the descending branch (w >= the
    peak) is taken -- the longer-dated / smile-consistent reading -- else the largest root. w_ref (ATM, OI-weighted) is
    kept as the reported day-level reference only. Strikes with no OI or no root are dropped (they carry ~0 gamma).
  * Re-price along the spot axis: for j in [-10, 10], s_j = spot*(1+j/100), Gamma_K(s_j) = phi(d1(s_j, K, w_K))/(s_j*w_K);
    call_gamma_j = sum_K call_oi_K*Gamma_K(s_j), put_gamma_j = sum_K put_oi_K*Gamma_K(s_j), net = call - put (dealers long
    calls, short puts). Invariant: at j = 0, call_gamma = sum call_goi and put_gamma = sum put_goi (vendor units), by construction.
  * The |x| > 1e6 overflow garbage in vendor goi (LAKE_ACCESS.md) is filtered BEFORE anything is computed.

    python s2_profile_v2.py build   --strikes gex_strikes.parquet --out gamma_profile_v2.parquet
    python s2_profile_v2.py compare --v1 gamma_profile.parquet --v2 gamma_profile_v2.parquet --regime-v1 s2_gamma_regime.parquet
    python s2_profile_v2.py test-spec
"""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import norm
sys.path.insert(0, str(Path(__file__).parent)); from s2_regime_from_profile import build as regime_from_profile

J = np.arange(-10, 11); WGRID = np.exp(np.linspace(np.log(0.003), np.log(2.5), 160)); OVERFLOW = 1e6

def bs_gamma(S, K, w):  # arrays broadcast; r = q = 0
    d1 = (np.log(S / K) + 0.5 * w * w) / w
    return norm.pdf(d1) / (S * w)

def spot_from_pair(k_a, k_b, d_a, d_b):
    return k_a + (d_a - 0.5) / (d_a - d_b) * (k_b - k_a)

def implied_w(S: float, K: np.ndarray, g: np.ndarray, w_ref: float) -> np.ndarray:
    """Per-strike w solving gamma(w) = g, root nearest w_ref; NaN where no root."""
    G = bs_gamma(S, K[:, None], WGRID[None, :])                      # (nK, nW)
    diff = G - g[:, None]; s = np.sign(diff)
    cross = (s[:, :-1] * s[:, 1:] < 0)                                # sign change between grid nodes
    out = np.full(len(K), np.nan)
    for i in np.where(cross.any(axis=1))[0]:
        idx = np.where(cross[i])[0]
        # linear interp in log w at each crossing
        roots = []
        for c in idx:
            w0, w1 = WGRID[c], WGRID[c + 1]; f0, f1 = diff[i, c], diff[i, c + 1]
            lw = np.log(w0) + (np.log(w1) - np.log(w0)) * (f0 / (f0 - f1)); roots.append(np.exp(lw))
        # far-OTM strikes have two roots straddling the peak of gamma(w) at fixed ln(S/K): a tiny-w (near-dated) branch below
        # the peak and a large-w branch above it. The vendor's aggregate at a far strike is dominated by longer-dated expiries
        # and the smile (sigma_K >= sigma_ATM), so the descending-branch root (w >= w_peak) is taken; else the largest root.
        w_peak = WGRID[int(np.argmax(G[i]))]
        above = [r for r in roots if r >= w_peak]
        out[i] = min(above) if above else max(roots)
    return out

def per_day(s: pd.DataFrame) -> pd.DataFrame | None:
    s = s[(s["call_goi"].abs() < OVERFLOW) & (s["put_goi"].abs() < OVERFLOW)]
    r = s.iloc[0]; S = spot_from_pair(r["k_a"], r["k_b"], r["d_a"], r["d_b"])
    if not np.isfinite(S) or S <= 0: return None
    oi = (s["call_oi"] + s["put_oi"]).values.astype(float); goi = (s["call_goi"] + s["put_goi"]).values
    keep = (oi > 0) & (goi > 0); s = s[keep]; oi = oi[keep]; goi = goi[keep]
    if len(s) < 5: return None
    K = s["strike"].values.astype(float); g = goi / oi
    atm = np.abs(K / S - 1) < 0.01
    if atm.sum() == 0: atm = np.argsort(np.abs(K / S - 1))[:3]
    # ATM reference w: gamma at the money is monotone decreasing in w -> unique root: w = 1/(S*g*sqrt(2*pi)) approx (d1~0)
    g_atm = np.average(g[atm], weights=oi[atm]); w_ref = float(1.0 / (S * g_atm * np.sqrt(2 * np.pi)))
    w = implied_w(S, K, g, w_ref); ok = np.isfinite(w); K, w = K[ok], w[ok]
    coi = s["call_oi"].values.astype(float)[ok]; poi = s["put_oi"].values.astype(float)[ok]
    S_j = S * (1 + J / 100.0)
    G = bs_gamma(S_j[:, None], K[None, :], w[None, :])                 # (21, nK)
    cg = (G * coi[None, :]).sum(1); pg = (G * poi[None, :]).sum(1)
    return pd.DataFrame(dict(j=J, s_hyp=S_j, net_gamma=cg - pg, call_gamma=cg, put_gamma=pg))

def build(strikes: Path, out: Path):
    g = pd.read_parquet(strikes); parts = []; n = 0
    for (tk, dt), s in g.groupby(["ticker", "trade_date"], sort=True):
        p = per_day(s)
        if p is None: continue
        p.insert(0, "trade_date", dt); p.insert(0, "ticker", tk); parts.append(p); n += 1
        if n % 2000 == 0: print("days:", n, flush=True)
    prof = pd.concat(parts, ignore_index=True); prof.to_parquet(out, index=False)
    meta = dict(strikes_sha256=_sha(strikes), code_sha256=_sha(Path(__file__)), days=n, rows=int(len(prof)), built=str(pd.Timestamp.today().date()), construction="v2 per-strike vendor-implied w, descending-branch root (w >= peak of gamma(w)) else largest, r=q=0")
    Path(str(out) + ".meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps(meta, indent=1))

def compare(v1: Path, v2: Path, regime_v1: Path):
    p1 = pd.read_parquet(v1); p2 = pd.read_parquet(v2)
    r1 = pd.read_parquet(regime_v1); r1["trade_date"] = pd.to_datetime(r1["trade_date"]); r2 = regime_from_profile(p2)
    m = r1.merge(r2, on=["ticker", "trade_date"], suffixes=("_1", "_2"))
    print(f"ticker-days compared: {len(m):,} of v1 {len(r1):,} / v2 {len(r2):,}")
    for tk, g in m.groupby("ticker"):
        agree = (g["regime_1"] == g["regime_2"]).mean(); both = g.dropna(subset=["dist_zg_pct_1", "dist_zg_pct_2"])
        d = (both["zero_gamma_2"] / both["zero_gamma_1"] - 1).abs() * 100
        print(f"  {tk:9s} regime agreement {agree*100:6.2f}%   |ZG_2/ZG_1 - 1| median {d.median():.3f}%  p90 {d.quantile(.9):.3f}%   n={len(g):,}")
    g = m[m["ticker"] == "SPX_CPLX"]; print("SPX_CPLX disagreement by year:", (g.assign(y=g.trade_date.dt.year, dis=(g.regime_1 != g.regime_2)).groupby("y")["dis"].mean() * 100).round(1).to_dict())
    # profile-level: correlation of net_gamma across j on matched days
    j = p1.merge(p2, on=["ticker", "trade_date", "j"], suffixes=("_1", "_2")); c = j.groupby(["ticker", "trade_date"]).apply(lambda x: np.corrcoef(x.net_gamma_1, x.net_gamma_2)[0, 1])
    print(f"per-day corr of the 21-point net-gamma profiles: median {c.median():.3f}, p10 {c.quantile(.1):.3f}")

def test_spec():
    # 1) spot from the delta pair reproduces the known SPX 2025-06-02 value
    assert abs(spot_from_pair(5940.0, 5945.0, 0.505208, 0.49467) - 5942.471) < 1e-2
    # 2) invariant: at j=0 the re-priced sums equal the vendor sums (synthetic book, exact w per strike)
    S = 100.0; K = np.array([90., 95., 100., 105., 110.]); w_true = np.array([.12, .10, .09, .10, .13]); coi = np.array([100., 200., 300., 250., 120.]); poi = np.array([400., 300., 200., 100., 50.])
    gK = bs_gamma(S, K, w_true); df = pd.DataFrame(dict(strike=K, call_oi=coi, put_oi=poi, call_goi=gK * coi, put_goi=gK * poi, k_a=100., k_b=101., d_a=.5, d_b=.49))
    p = per_day(df); z = p[p.j == 0].iloc[0]
    assert np.isclose(z.call_gamma, (gK * coi).sum(), rtol=1e-3) and np.isclose(z.put_gamma, (gK * poi).sum(), rtol=1e-3), z
    # 3) recovered w equals the true w (root selection nearest ATM reference)
    g = (gK * coi + gK * poi) / (coi + poi); w = implied_w(S, K, g, 0.09); assert np.allclose(w, w_true, rtol=2e-3), (w, w_true)
    # 4) NEGATIVE: overflow rows are dropped, not propagated
    df2 = pd.concat([df, pd.DataFrame(dict(strike=[120.], call_oi=[10.], put_oi=[10.], call_goi=[-1.29e36], put_goi=[0.], k_a=100., k_b=101., d_a=.5, d_b=.49))])
    p2 = per_day(df2); assert np.allclose(p2.net_gamma.values, p.net_gamma.values)
    # 5) NEGATIVE: a puts-heavy book has net gamma NEGATIVE at spot and rising with spot (dealers short puts)
    df3 = df.copy(); df3["put_oi"] *= 10; df3["put_goi"] *= 10; p3 = per_day(df3)
    assert p3[p3.j == 0].net_gamma.iloc[0] < 0 and p3[p3.j == 5].net_gamma.iloc[0] > p3[p3.j == -5].net_gamma.iloc[0]
    # 6) NEGATIVE: sign convention -- a calls-only book is positive everywhere
    df4 = df.copy(); df4["put_oi"] = 0; df4["put_goi"] = 0.; p4 = per_day(df4); assert (p4.net_gamma > 0).all()
    print("test-spec OK: 6 checks (3 negative)")

def _sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()[:16]

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--strikes", type=Path, required=True); b.add_argument("--out", type=Path, required=True)
    c = sub.add_parser("compare"); c.add_argument("--v1", type=Path, required=True); c.add_argument("--v2", type=Path, required=True); c.add_argument("--regime-v1", type=Path, required=True)
    sub.add_parser("test-spec"); ns = ap.parse_args()
    {"build": lambda: build(ns.strikes, ns.out), "compare": lambda: compare(ns.v1, ns.v2, ns.regime_v1), "test-spec": test_spec}[ns.cmd]()
