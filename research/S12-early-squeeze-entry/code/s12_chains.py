"""S12 — single-name option chains for the five replay names (SPY, QQQ, AAPL, NVDA, TSLA), pulled from the lake's ORATS strike files
through Athena (quant_brain.s12_chains, CTAS 2026-09-07 into quant-brain/lake/s12_chains/) and aggregated to:
  * per (ticker, trade_date, strike): call_goi / put_goi = sum over expiries of the vendor per-contract gamma x open interest (the
    S2 gex_strikes units), call/put OI and volume, and the 5-day-to-expiry subset (goi_5d);
  * per (ticker, trade_date): S2's daily levels (research/S2-gex-proxy-regime/code/s2_gex.py daily_levels: Call Wall = argmax call goi,
    Put Wall = argmax put goi, Zero Gamma from the cumulative net profile, put/call OI and volume), spot from the front-expiry
    0.5-delta pair (S2's spot_from_pair), the ATM IV per expiry bucket (nearest 7 / 30 / 60 / 90 calendar days), the front-month
    ATM straddle mid as an expected move, and the 25-delta put minus call IV (skew) at the 30-day expiry.
  * the vendor overflow garbage (|goi| > 1e6, LAKE_ACCESS.md) is filtered before anything is computed (S2 rule).
Nothing here reads an outcome column. Commands: test-spec | download | aggregate."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "research/S2-gex-proxy-regime/code"))
import s2_gex
BUCKET = "s3://optionsrr-703-research-569016464204"; NAMES = ["SPY", "QQQ", "AAPL", "NVDA", "TSLA"]; OVERFLOW = 1e6

def spot_from_pair(k_a, k_b, d_a, d_b): return k_a + (d_a - 0.5) / (d_a - d_b) * (k_b - k_a)

def front_pair(day: pd.DataFrame):
    """0.5-delta bracketing call pair on the nearest expiry with >= 2 quoted calls (S2 v2 convention)."""
    for exp, e in day[day.option_type == "C"].sort_values("expir_date").groupby("expir_date", sort=True):
        e = e.dropna(subset=["delta"]).sort_values("strike")
        if len(e) < 2: continue
        above = e[e.delta >= 0.5]; below = e[e.delta < 0.5]
        if above.empty or below.empty: continue
        a, b = above.iloc[-1], below.iloc[0]
        if a.delta == b.delta: continue
        return spot_from_pair(a.strike, b.strike, a.delta, b.delta)
    return np.nan

def aggregate_day(day: pd.DataFrame, spot_fallback: float) -> tuple[pd.DataFrame, dict]:
    day = day[(day.gamma.abs() * day.open_interest.abs() < OVERFLOW)]
    spot = front_pair(day)
    if not np.isfinite(spot): spot = spot_fallback
    goi = day.gamma * day.open_interest
    day = day.assign(goi=goi, goi5=goi.where(day.dte <= 5, 0.0))
    c, p = day[day.option_type == "C"], day[day.option_type == "P"]
    ks = pd.DataFrame({"call_goi": c.groupby("strike").goi.sum(), "put_goi": p.groupby("strike").goi.sum(), "call_goi_5d": c.groupby("strike").goi5.sum(), "put_goi_5d": p.groupby("strike").goi5.sum(),
                       "call_oi": c.groupby("strike").open_interest.sum(), "put_oi": p.groupby("strike").open_interest.sum(), "call_vol": c.groupby("strike").volume.sum(), "put_vol": p.groupby("strike").volume.sum()}).fillna(0).reset_index()
    ks["spot"] = spot
    lv = s2_gex.daily_levels(ks) if len(ks) else {}
    # term structure: ATM IV per expiry (strike nearest spot, mean of call and put mid_iv), bucketed to 7/30/60/90 calendar days
    atm = {}
    for exp, e in day.groupby("expir_date"):
        e = e.dropna(subset=["mid_iv"]); e = e[e.mid_iv > 0]
        if e.empty: continue
        k = e.iloc[(e.strike - spot).abs().argsort()[:2]]; atm[int(e.dte.iloc[0])] = float(k.mid_iv.mean())
    for tgt in (7, 30, 60, 90):
        if atm: d = min(atm, key=lambda x: abs(x - tgt)); lv[f"iv_{tgt}"] = atm[d]; lv[f"dte_{tgt}"] = d
    # front-month ATM straddle (nearest expiry with dte >= 7) as an expected move; 25-delta skew at the ~30-day expiry
    fm = day[day.dte >= 7]
    if not fm.empty:
        exp = fm.expir_date.min(); e = fm[fm.expir_date == exp]; k = e.strike.iloc[(e.strike - spot).abs().argsort()[:1]].iloc[0]
        cc, pp = e[(e.strike == k) & (e.option_type == "C")], e[(e.strike == k) & (e.option_type == "P")]
        if len(cc) and len(pp): lv["straddle_mid"] = float((cc.bid.iloc[0] + cc.ask.iloc[0] + pp.bid.iloc[0] + pp.ask.iloc[0]) / 2); lv["exp_move_pct"] = lv["straddle_mid"] / spot * 100; lv["straddle_dte"] = int(e.dte.iloc[0]); lv["straddle_spread_pct"] = float(((cc.ask.iloc[0] - cc.bid.iloc[0]) + (pp.ask.iloc[0] - pp.bid.iloc[0])) / max(lv["straddle_mid"], 1e-9) * 100)
    if atm:
        d30 = min(atm, key=lambda x: abs(x - 30)); e = day[day.dte == d30].dropna(subset=["delta", "mid_iv"])
        pc = e[(e.option_type == "P")]; cc = e[(e.option_type == "C")]
        if len(pc) and len(cc):
            p25 = pc.iloc[(pc.delta + 0.25).abs().argsort()[:1]]; c25 = cc.iloc[(cc.delta - 0.25).abs().argsort()[:1]]
            lv["skew25_30"] = float(p25.mid_iv.iloc[0] - c25.mid_iv.iloc[0])
    lv["n_rows"] = int(len(day)); lv["n_expiries"] = int(day.expir_date.nunique())
    return ks, lv

def aggregate(chains_dir: Path, panel: Path, out_dir: Path) -> None:
    px = pd.read_parquet(panel, columns=["ticker", "trade_date", "close"]); px = px[px.ticker.isin(NAMES)]; px["trade_date"] = pd.to_datetime(px.trade_date); px = px.set_index(["ticker", "trade_date"]).close
    strikes, daily = [], []
    for tk in NAMES:
        files = sorted((chains_dir).glob(f"ticker={tk}/*.parquet")) or sorted(chains_dir.glob(f"**/ticker={tk}/*"))
        if not files: print(tk, "no files"); continue
        df = pd.concat([pd.read_parquet(f, columns=["trade_date", "expir_date", "dte", "strike", "option_type", "bid", "ask", "mid_iv", "delta", "gamma", "open_interest", "volume"]) for f in files], ignore_index=True); df["ticker"] = tk; df["trade_date"] = pd.to_datetime(df.trade_date); df["expir_date"] = pd.to_datetime(df.expir_date); df["option_type"] = df.option_type.astype("category")
        print(tk, "rows", len(df), "dates", df.trade_date.nunique(), flush=True)
        for d, day in df.groupby("trade_date", sort=True):
            ks, lv = aggregate_day(day, float(px.get((tk, d), np.nan)))
            ks.insert(0, "trade_date", d); ks.insert(0, "ticker", tk); strikes.append(ks); lv.update(ticker=tk, trade_date=d); daily.append(lv)
    S = pd.concat(strikes, ignore_index=True); D = pd.DataFrame(daily).sort_values(["ticker", "trade_date"]).reset_index(drop=True)
    out_dir.mkdir(parents=True, exist_ok=True); S.to_parquet(out_dir / "s12_chain_strikes.parquet", index=False); D.to_parquet(out_dir / "s12_chain_daily.parquet", index=False)
    meta = {"code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16], "strike_rows": int(len(S)), "daily_rows": int(len(D)), "first": str(D.trade_date.min().date()), "last": str(D.trade_date.max().date()), "names": NAMES, "built": str(pd.Timestamp.today().date())}
    (out_dir / "s12_chain_daily.parquet.meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps(meta, indent=1))
    print(D[D.ticker == "SPY"][["trade_date", "spot", "call_wall", "put_wall", "zero_gamma", "iv_30", "exp_move_pct", "skew25_30"]].tail(3).round(3).to_string())

def download(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    subprocess.check_call(["aws", "s3", "sync", f"{BUCKET}/quant-brain/lake/s12_chains/", str(out_dir), "--profile", "optionsrr", "--only-show-errors"])
    n = sum(1 for _ in out_dir.glob("**/*")); print("downloaded objects", n)

def test_spec() -> None:
    d = pd.Timestamp("2024-01-02"); rows = []
    # synthetic day: two expiries (dte 3 and 31), strikes 95..105; call OI peaks at 98, put OI at 102, but NET gamma peaks at 100
    for dte in (3, 31):
        for k in range(95, 106):
            g = 0.05 - abs(k - 100) * 0.004; coi = 1000 if k == 98 else 300 if k == 100 else 100; poi = 1200 if k == 102 else 300 if k == 100 else 100
            rows.append(dict(trade_date=d, expir_date=d + pd.Timedelta(days=dte), dte=dte, strike=float(k), option_type="C", bid=1.0, ask=1.2, mid_iv=0.20 + (dte - 3) * 0.001 + abs(k - 100) * 0.002, delta=max(0.02, min(0.98, 0.5 - (k - 100) * 0.08)), gamma=g, theta=0.0, vega=0.1, open_interest=coi, volume=10))
            rows.append(dict(trade_date=d, expir_date=d + pd.Timedelta(days=dte), dte=dte, strike=float(k), option_type="P", bid=1.0, ask=1.2, mid_iv=0.22 + (dte - 3) * 0.001 + abs(k - 100) * 0.003, delta=-max(0.02, min(0.98, 0.5 + (k - 100) * 0.08)), gamma=g, theta=0.0, vega=0.1, open_interest=poi, volume=12))
    day = pd.DataFrame(rows); ks, lv = aggregate_day(day, 100.0); n = 0
    assert abs(lv["spot"] - 100.0) < 1e-9, lv["spot"]; n += 1                                            # 0.5-delta pair interpolates to 100
    assert lv["call_wall"] == 98.0 and lv["put_wall"] == 102.0, (lv["call_wall"], lv["put_wall"]); n += 1     # walls = per-type maxima
    assert lv["abs_gamma_strike"] != lv["call_wall"], "NEGATIVE: the max-|net| strike is not the Call Wall"; n += 1
    assert abs(ks.loc[ks.strike == 98, "call_goi"].iloc[0] - 2 * 1000 * (0.05 - 2 * 0.004)) < 1e-9; n += 1      # goi sums over both expiries
    assert ks.loc[ks.strike == 98, "call_goi_5d"].iloc[0] < ks.loc[ks.strike == 98, "call_goi"].iloc[0]; n += 1  # 5d subset smaller
    assert lv["dte_7"] == 3 and lv["dte_30"] == 31 and abs(lv["iv_30"] - (0.21 + 0.028 + 0.0)) < 0.01; n += 1     # buckets pick nearest expiry; ATM = strike 100 mean of C/P
    assert lv["straddle_dte"] == 31 and abs(lv["straddle_mid"] - 2.2) < 1e-9 and abs(lv["exp_move_pct"] - 2.2) < 1e-9; n += 1
    assert lv["skew25_30"] > 0; n += 1                                                                       # puts richer than calls by construction
    bad = day.copy(); bad.loc[bad.index[0], "open_interest"] = 1e12; ks2, lv2 = aggregate_day(bad, 100.0)
    assert lv2["call_wall"] == 98.0, "NEGATIVE: an overflow row must be filtered, not become the wall"; n += 1
    print(f"test-spec OK: {n} assertions (2 negative)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True); sub.add_parser("test-spec")
    dl = sub.add_parser("download"); dl.add_argument("--out", type=Path, default=ROOT / "lake/s12_chains")
    ag = sub.add_parser("aggregate"); ag.add_argument("--chains", type=Path, default=ROOT / "lake/s12_chains"); ag.add_argument("--panel", type=Path, default=ROOT / "lake/s1_panel_v1/panel.parquet"); ag.add_argument("--out", type=Path, default=ROOT / "lake/s12_chains")
    a = ap.parse_args()
    if a.cmd == "test-spec": test_spec()
    elif a.cmd == "download": download(a.out)
    elif a.cmd == "aggregate": aggregate(a.chains, a.panel, a.out)
