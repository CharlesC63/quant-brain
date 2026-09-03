"""S2 — dealer-gamma proxy from ORATS open interest (lake rebuild), regime labels, checks.

Input: gex_strikes.parquet = Athena export of per-(ticker, date, strike) gamma×OI sums for
SPX, SPXW, SPY, QQQ, NDX, IWM, XSP (2007-01 → 2026-06) plus the delta-0.5 forward brackets.

    python s2_gex.py build   --strikes gex_strikes.parquet --out s2_gamma_daily.parquet
    python s2_gex.py check   --daily s2_gamma_daily.parquet --bars <s1 panel.parquet>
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


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--strikes", type=Path, required=True); b.add_argument("--out", type=Path, required=True)
    c = sub.add_parser("check"); c.add_argument("--daily", type=Path, required=True); c.add_argument("--bars", type=Path, required=True)
    ns = ap.parse_args()
    build(ns.strikes, ns.out) if ns.cmd == "build" else check(ns.daily, ns.bars)
