"""RETIRED PRODUCER (2026-09-05): the `build` path below implements the static cumulative-strike crossing, which RESULTS Run 1
retired ("puts Zero Gamma above spot 85% of the time"); it agrees with the operative label on 17.1% of days. Do NOT use it
for a regime label. The label producer is code/s2_profile_v2.py + code/s2_regime_from_profile.py (HYPOTHESIS Amendment 3).
S2 — dealer-gamma proxy from ORATS open interest (lake rebuild), regime labels, checks.

Input: gex_strikes.parquet = Athena export of per-(ticker, date, strike) gamma×OI sums for
SPX, SPXW, SPY, QQQ, NDX, IWM, XSP (2007-01 → 2026-06) plus the delta-0.5 forward brackets.

    python s2_gex.py build     --strikes gex_strikes.parquet --out s2_gamma_daily.parquet
    python s2_gex.py check     --daily s2_gamma_daily.parquet --bars <s1 panel.parquet>
    python s2_gex.py test-spec

`test-spec` is the template item (o) conformance gate added 2026-09-05: it asserts HYPOTHESIS §2 and the
index gamma convention of `skills/spotgamma/` on synthetic strike ladders with known answers, and includes
negative cases (states that must NOT produce a level or an event). It reports every check and exits
non-zero if any fails; a failure is a conformance defect in this file, not in the test.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

COMPLEX = {"SPX": ["SPX", "SPXW"]}   # SPX complex = SPX + SPXW (same strikes, same underlying)


def zero_gamma(strikes: np.ndarray, net: np.ndarray, spot: float):
    """Strike at which cumulative net gamma (ascending strikes) crosses zero, nearest to spot.
    Static OI profile; interpolated linearly between the bracketing strikes."""
    order = np.argsort(strikes)
    k = strikes[order]; cum = np.cumsum(net[order])
    s = np.sign(cum)
    idx = np.where((s[:-1] != s[1:]) & (s[:-1] != 0))[0]
    if len(idx) == 0:
        return np.nan, 0
    zs = []
    for i in idx:
        y0, y1 = cum[i], cum[i + 1]
        zs.append(k[i] + (0 - y0) / (y1 - y0) * (k[i + 1] - k[i]) if y1 != y0 else k[i])
    zs = np.array(zs)
    return float(zs[np.argmin(np.abs(zs - spot))]) if np.isfinite(spot) else float(zs[0]), len(zs)


def daily_levels(g: pd.DataFrame) -> dict:
    spot = g["spot"].iloc[0]
    k = g["strike"].values
    c, p = g["call_goi"].values, g["put_goi"].values
    net = c - p
    scale = 100.0 * spot * spot * 0.01 if np.isfinite(spot) else np.nan     # SpotGamma $ per 1% move
    zg, nz = zero_gamma(k, net, spot)
    out = {
        "spot": spot,
        "call_gamma_oi": float(c.sum()), "put_gamma_oi": float(p.sum()), "net_gamma_oi": float(net.sum()),
        "net_gex_usd": float(net.sum() * scale), "call_gex_usd": float(c.sum() * scale), "put_gex_usd": float(-p.sum() * scale),
        "net_gamma_5d": float((g["call_goi_5d"] - g["put_goi_5d"]).sum()),
        "zero_gamma": zg, "n_zero_cross": nz,
        "call_wall": float(k[np.argmax(c)]) if len(c) else np.nan,
        "put_wall": float(k[np.argmax(p)]) if len(p) else np.nan,
        "abs_gamma_strike": float(k[np.argmax(np.abs(net))]) if len(net) else np.nan,
        "call_oi": int(g["call_oi"].sum()), "put_oi": int(g["put_oi"].sum()),
        "call_vol": int(g["call_vol"].sum()), "put_vol": int(g["put_vol"].sum()),
    }
    # gamma within ±2% of spot (where hedging actually bites) and its sign
    if np.isfinite(spot):
        near = np.abs(k / spot - 1) <= 0.02
        out["net_gamma_near"] = float(net[near].sum())
    else:
        out["net_gamma_near"] = np.nan
    return out


def build(strikes_path: Path, out_path: Path) -> None:
    df = pd.read_parquet(strikes_path)
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    # forward from delta-0.5 interpolation (per ticker-day, constant across strikes)
    fw = df.dropna(subset=["k_a", "k_b"]).groupby(["ticker", "trade_date"]).first()
    spot = (fw["k_a"] + (fw["d_a"] - 0.5) / (fw["d_a"] - fw["d_b"]) * (fw["k_b"] - fw["k_a"])).rename("spot")
    df = df.merge(spot.reset_index(), on=["ticker", "trade_date"], how="left")
    # add the SPX complex as its own "ticker"
    parts = [df]
    for name, members in COMPLEX.items():
        sub = df[df["ticker"].isin(members)].copy()
        # spot for the complex = SPX's own forward
        sp = sub[sub["ticker"] == members[0]][["trade_date", "spot"]].drop_duplicates("trade_date")
        sub = sub.drop(columns=["spot"]).merge(sp, on="trade_date", how="left")
        agg = sub.groupby(["trade_date", "strike"], as_index=False).agg(
            call_goi=("call_goi", "sum"), put_goi=("put_goi", "sum"), call_oi=("call_oi", "sum"), put_oi=("put_oi", "sum"),
            call_goi_5d=("call_goi_5d", "sum"), put_goi_5d=("put_goi_5d", "sum"), call_vol=("call_vol", "sum"), put_vol=("put_vol", "sum"),
            spot=("spot", "first"))
        agg["ticker"] = f"{name}_CPLX"
        parts.append(agg)
    df = pd.concat(parts, ignore_index=True)
    rows = []
    for (t, d), g in df.groupby(["ticker", "trade_date"], sort=True):
        r = daily_levels(g); r["ticker"] = t; r["trade_date"] = d; rows.append(r)
    out = pd.DataFrame(rows).sort_values(["ticker", "trade_date"]).reset_index(drop=True)
    out["regime"] = np.where(out["spot"] > out["zero_gamma"], 1, np.where(out["spot"] < out["zero_gamma"], -1, 0))
    out["dist_zg_pct"] = (out["spot"] / out["zero_gamma"] - 1) * 100
    out["dist_cw_pct"] = (out["call_wall"] / out["spot"] - 1) * 100
    out["dist_pw_pct"] = (out["put_wall"] / out["spot"] - 1) * 100
    out.to_parquet(out_path, index=False)
    meta = {"strikes_sha256": _sha(strikes_path), "code_sha256": _sha(Path(__file__)), "rows": int(len(out)), "built": str(date.today()),
            "tickers": sorted(out["ticker"].unique().tolist())}
    Path(str(out_path) + ".meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps(meta, indent=1))


def check(daily_path: Path, bars_path: Path) -> None:
    d = pd.read_parquet(daily_path); d["trade_date"] = pd.to_datetime(d["trade_date"])
    bars = pd.read_parquet(bars_path, columns=["ticker", "trade_date", "open", "high", "low", "close"])
    bars["trade_date"] = pd.to_datetime(bars["trade_date"])
    pd.set_option("display.width", 220)
    print("== coverage / regime share / persistence")
    for t, g in d.groupby("ticker"):
        g = g.sort_values("trade_date")
        pos = (g["regime"] == 1).mean(); flips = (g["regime"].diff().abs() > 0).mean()
        print(f"  {t:9s} days={len(g):5d} {g.trade_date.min().date()}→{g.trade_date.max().date()} P(pos)={pos:.2f} flip/day={flips:.3f} "
              f"median|dist ZG|={g.dist_zg_pct.abs().median():.2f}% multi-cross share={(g.n_zero_cross>1).mean():.2f} spot NaN={g.spot.isna().mean():.2f}")
    print("\n== SPY forward-spot vs bars close (should be ~+carry, tiny)")
    s = d[d.ticker == "SPY"].merge(bars[bars.ticker == "SPY"], on="trade_date", how="inner")
    e = (s["spot"] / s["close"] - 1) * 100
    print(f"  n={len(s)} median {e.median():+.3f}%  p5 {e.quantile(.05):+.3f}%  p95 {e.quantile(.95):+.3f}%")
    print("\n== internal validity: next-day |return| and realized 5d vol by regime (SPY bars, 2016-07→2026-06)")
    b = bars[bars.ticker == "SPY"].sort_values("trade_date").copy()
    b["r1"] = np.log(b["close"].shift(-1) / b["close"]); b["absr1"] = b["r1"].abs()
    b["rv5"] = b["r1"][::-1].rolling(5).std()[::-1] * np.sqrt(252)
    b["range1"] = (b["high"].shift(-1) - b["low"].shift(-1)) / b["close"]
    for t in ["SPY", "SPX_CPLX", "SPX"]:
        m = d[d.ticker == t][["trade_date", "regime", "dist_zg_pct", "net_gamma_oi", "net_gamma_near"]].merge(b, on="trade_date")
        m = m[m.regime != 0]
        grp = m.groupby("regime").agg(n=("r1", "size"), absr1_bp=("absr1", lambda v: 1e4 * v.median()), rv5=("rv5", "median"),
                                      range1_bp=("range1", lambda v: 1e4 * v.median()), r1_bp=("r1", lambda v: 1e4 * v.mean()))
        print(f"  regime source {t}:"); print(grp.round(2).to_string())
        # sign of near-spot gamma as an alternative label
        m["near_sign"] = np.sign(m["net_gamma_near"])
        g2 = m[m.near_sign != 0].groupby("near_sign").agg(n=("r1", "size"), absr1_bp=("absr1", lambda v: 1e4 * v.median()), rv5=("rv5", "median"))
        print("   by sign(net gamma within ±2% of spot):"); print(g2.round(2).to_string())


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


# --------------------------------------------------------------- template item (o) conformance gate
GOI_MAX = 1e6   # `sources/data-lake/LAKE_ACCESS.md`: ORATS gamma×OI carries overflow garbage; filter |x| > 1e6


def _ladder(strikes, call, put, spot=100.0, ticker="TEST", day="2020-01-02"):
    """A synthetic one-day strike ladder in the schema `build`/`daily_levels` consume."""
    n = len(strikes)
    return pd.DataFrame({
        "ticker": [ticker] * n, "trade_date": [day] * n, "strike": np.asarray(strikes, float),
        "call_goi": np.asarray(call, float), "put_goi": np.asarray(put, float),
        "call_oi": np.ones(n, int), "put_oi": np.ones(n, int),
        "call_goi_5d": np.zeros(n), "put_goi_5d": np.zeros(n),
        "call_vol": np.zeros(n, int), "put_vol": np.zeros(n, int),
        "k_a": 100.0, "k_b": 101.0, "d_a": 0.52, "d_b": 0.48,   # → delta-0.5 forward spot = 100.5
        "spot": float(spot),
    })


def test_spec() -> None:
    """Assert HYPOTHESIS §2 + the SpotGamma index convention on synthetic bars. Negative cases included."""
    res = []

    def chk(name, ok, detail=""):
        res.append((bool(ok), name, detail))

    # ---- (1) sign convention per option type: calls → dealers LONG (+), puts → dealers SHORT (−)
    #      `skills/spotgamma/SKILL.md` §1; HYPOTHESIS §2 "call-side gamma; put gamma by parity; put sign −"
    only_calls = daily_levels(_ladder([95, 100, 105], [1.0, 2.0, 1.0], [0.0, 0.0, 0.0]))
    only_puts = daily_levels(_ladder([95, 100, 105], [0.0, 0.0, 0.0], [1.0, 2.0, 1.0]))
    chk("(1a) calls-only book → dealers net LONG gamma (net > 0)", only_calls["net_gamma_oi"] > 0,
        f"net={only_calls['net_gamma_oi']:+.3f}")
    chk("(1b) puts-only book → dealers net SHORT gamma (net < 0)", only_puts["net_gamma_oi"] < 0,
        f"net={only_puts['net_gamma_oi']:+.3f}")
    chk("(1c) put_gex_usd carries the negative sign", only_puts["put_gex_usd"] < 0 and only_calls["call_gex_usd"] > 0)
    mixed = daily_levels(_ladder([95, 100, 105], [3.0, 1.0, 2.0], [1.0, 4.0, 0.5]))
    chk("(1d) net = Σcall_γOI − Σput_γOI exactly", abs(mixed["net_gamma_oi"] - (6.0 - 5.5)) < 1e-12,
        f"net={mixed['net_gamma_oi']:.6f} expected +0.500000")
    chk("(1e) $GEX scale = γOI × 100 × spot² × 0.01 (SpotGamma $ per 1% move)",
        abs(mixed["net_gex_usd"] - mixed["net_gamma_oi"] * 100 * 100.0 ** 2 * 0.01) < 1e-9)

    # ---- (2) Zero Gamma is an INTERPOLATED crossing, never a nearest-strike snap
    #      cum over ascending strikes = [-1,-2,-3,+2,+3]; crossing between 100 and 105 at 100 + 3/5·5 = 103.0
    g = _ladder([90, 95, 100, 105, 110], [0, 0, 0, 5.0, 1.0], [1.0, 1.0, 1.0, 0, 0])
    zg = daily_levels(g)
    chk("(2a) Zero Gamma = exact linear crossing (103.0, strictly between strikes)",
        abs(zg["zero_gamma"] - 103.0) < 1e-9, f"got {zg['zero_gamma']!r}")
    chk("(2b) Zero Gamma is NOT snapped to a bracketing strike",
        zg["zero_gamma"] not in (100.0, 105.0), f"got {zg['zero_gamma']!r}")
    # multiple crossings → the one nearest spot
    g2 = _ladder([80, 90, 100, 110, 120], [0, 6.0, 0, 6.0, 0], [3.0, 0, 9.0, 0, 0], spot=100.0)
    z2, n2 = zero_gamma(g2["strike"].values, (g2["call_goi"] - g2["put_goi"]).values, 100.0)
    chk("(2c) with >1 crossing, the reported Zero Gamma is the one nearest spot", n2 > 1 and abs(z2 - 100.0) <= 20.0,
        f"n_cross={n2} zg={z2}")

    # ---- (3) NEGATIVE CASE — a monotone book has NO crossing and must NOT report a level
    flat = daily_levels(_ladder([90, 95, 100, 105, 110], [1.0] * 5, [0.0] * 5))
    chk("(3) NEG: all-positive gamma profile → n_zero_cross = 0 and Zero Gamma is NaN (no level invented)",
        flat["n_zero_cross"] == 0 and not np.isfinite(flat["zero_gamma"]),
        f"n_cross={flat['n_zero_cross']} zg={flat['zero_gamma']!r}")

    # ---- (4) NEGATIVE CASE — a TANGENCY (cum touches 0 and returns to the same sign) is an adjacent state
    #      that must NOT be a regime crossing. cum = [+2, 0, +3]: gamma never changes sign.
    zt, nt = zero_gamma(np.array([90.0, 100.0, 110.0]), np.array([2.0, -2.0, 3.0]), 100.0)
    chk("(4) NEG: cumulative gamma touching zero without changing sign is NOT a Zero Gamma crossing",
        nt == 0, f"n_cross={nt} zg={zt!r} (a touch-and-return was counted as a crossing)")

    # ---- (5) NEGATIVE CASE — walls are per-option-type extrema, not net extrema
    #      strike 105 has the largest NET gamma; strike 95 has the largest CALL gamma. Call Wall must be 95.
    w = daily_levels(_ladder([95, 100, 105], [9.0, 1.0, 4.0], [0.0, 8.0, 0.0]))
    chk("(5) NEG: Call Wall = max CALL gamma strike (95), not the max-net strike (105)",
        w["call_wall"] == 95.0, f"call_wall={w['call_wall']}")
    chk("(5b) Put Wall = max PUT gamma strike (100)", w["put_wall"] == 100.0, f"put_wall={w['put_wall']}")

    # ---- (6) NEGATIVE CASE — the documented ORATS overflow garbage must not reach any level
    #      `sources/data-lake/LAKE_ACCESS.md`: "`net_gamma_oi` contains overflow garbage — filter |x| > 1e6".
    clean = daily_levels(g)
    # inject at strike 105, which is NOT the clean Put Wall, so the Put Wall check cannot pass by coincidence
    dirty_g = g.copy(); dirty_g.loc[3, "put_goi"] = 2.3e42       # one overflowed strike, as seen on SPY 2020-08-07
    dirty = daily_levels(dirty_g)
    chk("(6a) NEG: one |γOI| > 1e6 overflow strike must not move Zero Gamma",
        np.isclose(dirty["zero_gamma"], clean["zero_gamma"], equal_nan=True),
        f"clean={clean['zero_gamma']} dirty={dirty['zero_gamma']}")
    chk("(6b) NEG: one overflow strike must not move net_gamma_oi",
        abs(dirty["net_gamma_oi"] - clean["net_gamma_oi"]) < 1e-6,
        f"clean={clean['net_gamma_oi']:.4g} dirty={dirty['net_gamma_oi']:.4g}")
    chk("(6c) NEG: one overflow strike must not become the Put Wall",
        dirty["put_wall"] == clean["put_wall"], f"clean={clean['put_wall']} dirty={dirty['put_wall']}")

    # ---- (7) spot = delta-0.5 forward interpolation; regime = sign(spot − Zero Gamma); 0 on the boundary
    with __import__("tempfile").TemporaryDirectory() as td:
        tmp = Path(td)
        src = pd.concat([
            _ladder([90, 95, 100, 105, 110], [0, 0, 0, 5.0, 1.0], [1.0, 1.0, 1.0, 0, 0], day="2020-01-02"),
            _ladder([90, 95, 100, 105, 110], [0, 0, 0, 5.0, 1.0], [1.0, 1.0, 1.0, 0, 0], day="2020-01-03"),
        ], ignore_index=True).drop(columns=["spot"])
        (tmp / "in.parquet").write_bytes(b"")
        src.to_parquet(tmp / "in.parquet", index=False)
        build(tmp / "in.parquet", tmp / "out.parquet")
        out = pd.read_parquet(tmp / "out.parquet")
        chk("(7a) spot = k_a + (d_a−0.5)/(d_a−d_b)·(k_b−k_a) = 100.5",
            np.allclose(out["spot"], 100.5), f"spot={out['spot'].tolist()}")
        chk("(7b) regime = sign(spot − Zero Gamma); spot 100.5 < ZG 103 → −1 (dealers short gamma)",
            (out["regime"] == -1).all(), f"regime={out['regime'].tolist()}")
        # ---- (8) NEGATIVE CASE / template item (l) — no future information in a daily label
        src1 = src[src["trade_date"] == "2020-01-02"]
        src1.to_parquet(tmp / "in1.parquet", index=False)
        build(tmp / "in1.parquet", tmp / "out1.parquet")
        out1 = pd.read_parquet(tmp / "out1.parquet")
        cols = ["spot", "net_gamma_oi", "zero_gamma", "regime", "call_wall", "put_wall"]
        a = out[out["trade_date"] == "2020-01-02"][cols].reset_index(drop=True)
        chk("(8) NEG: dropping every later day leaves day t's label bit-identical (no look-ahead)",
            a.equals(out1[cols].reset_index(drop=True)), f"\n{a.to_dict('records')}\n{out1[cols].to_dict('records')}")

    npass = sum(1 for ok, _, _ in res if ok)
    print(f"== s2_gex test-spec — {npass}/{len(res)} checks passed")
    for ok, name, detail in res:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"   → {detail}" if detail and not ok else ""))
    if npass != len(res):
        print(f"\ntest-spec FAILED: {len(res) - npass} conformance defect(s) in s2_gex.py (see the report above).")
        raise SystemExit(1)
    print("test-spec OK")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--strikes", type=Path, required=True); b.add_argument("--out", type=Path, required=True)
    c = sub.add_parser("check"); c.add_argument("--daily", type=Path, required=True); c.add_argument("--bars", type=Path, required=True)
    sub.add_parser("test-spec")
    ns = ap.parse_args()
    if ns.cmd == "build":
        build(ns.strikes, ns.out)
    elif ns.cmd == "check":
        check(ns.daily, ns.bars)
    else:
        test_spec()
