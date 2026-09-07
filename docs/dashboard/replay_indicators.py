"""Indicator layer for the replay page. Everything is computed on completed daily bars (split-adjusted) with the S9 spec-tested
ports where a Simpler spec exists, and with the definition the library names otherwise. No outcome column is read.

Sources (all ingested):
  Simpler ports  research/S9-fire-feature-importance/code/ports/c2..c7 (specs in domains/technical-systems/simpler/indicators/)
  10x bars       courses/10x-formula.md s2a: DMI(14)/ADX(14) > 20 -> green/red else yellow; conviction dot = volume >= 1.5 x prior 20-bar SMA
  ADX/DMI        ready-aim-fire.md s3/s6: ADX per Wilder, length 14 (thinkorswim default); Big 3 uses ADX > 20 (big3 masterclass s2a)
  MACD           JC layout: MACD(12, 26, 9) (small-account-growth.md s2); Big 3 momentum: EMA24 - EMA52 - EMA9(diff) (big3-squeeze.md s3)
  Anchored VWAP  vscore-volume-suite.md: VWAPMax anchor 2022-01-01 (S9 Amendment 1), volume-weighted; a calendar-year anchor is added as a chart convention
  Walls          research/S2-gex-proxy-regime/code/s2_gex.py: Call Wall = argmax call gamma x OI, Put Wall = argmax put gamma x OI (skills/spotgamma/SKILL.md);
                 Zero Gamma and regime from lake/s2/s2_gamma_regime_v2.parquet (index products only: SPY, QQQ here)
"""
from __future__ import annotations
import importlib, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "research/S9-fire-feature-importance/code")); sys.path.insert(0, str(ROOT / "research/S12-early-squeeze-entry/code"))
from s12_entry import _tr
c3 = importlib.import_module("ports.c3_composite_scores")
PORTS = [importlib.import_module(f"ports.{m}") for m in ("c2_trend_structure", "c3_composite_scores", "c4_oscillators", "c5_htf_alignment", "c6_extension", "c7_volume")]

def ema(s, n): return s.ewm(span=n, adjust=False).mean()
def wilder(s, n): return s.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()

def adx_dmi(h, l, c, n=14):
    up, dn = h.diff(), -l.diff()
    pdm = pd.Series(np.where((up > dn) & (up > 0), up, 0.0), index=h.index); ndm = pd.Series(np.where((dn > up) & (dn > 0), dn, 0.0), index=h.index)
    tr = _tr(pd.DataFrame({"high": h, "low": l, "close": c})); atr = wilder(tr, n)
    dip, dim = 100 * wilder(pdm, n) / atr, 100 * wilder(ndm, n) / atr
    dx = 100 * (dip - dim).abs() / (dip + dim).replace(0, np.nan)
    return wilder(dx, n), dip, dim

def per_ticker(g: pd.DataFrame) -> pd.DataFrame:
    """g: one ticker, split-adjusted OHLC + raw volume + adj_factor + panel ORATS fields, dates ascending."""
    g = g.sort_values("trade_date").reset_index(drop=True); c, h, l, v = g.close, g.high, g.low, g.volume / g.adj_factor
    out = pd.DataFrame({"ticker": g.ticker, "trade_date": g.trade_date})
    for n in (8, 13, 20, 21, 34, 55, 89): out[f"e{n}"] = ema(c, n)
    out["s50"], out["s200"] = c.rolling(50).mean(), c.rolling(200).mean()
    atr14w = wilder(_tr(g), 14)
    out["b3u"], out["b3l"] = out.e21 + 3 * atr14w, out.e21 - 3 * atr14w                     # big3-targets-and-ma-lines.md s3
    sig = c.rolling(21).std(ddof=0); out["bb3u"], out["bb3l"] = out.e21 + 3 * sig, out.e21 - 3 * sig
    trail = c3.atr_trailing_stop(h, l, c, 9, 2.9); out["at"] = trail; out["ats"] = np.sign(c.values - trail)   # hg-atr-trailing-stops.md A3 (9 x 2.9 modified EMA)
    out["dhi"], out["dlo"] = h.rolling(21).max(), l.rolling(21).min()
    adx, dip, dim = adx_dmi(h, l, c, 14); out["adx"], out["dip"], out["dim"] = adx, dip, dim
    out["tx"] = np.where((dip > dim) & (adx > 20), 1, np.where((dim > dip) & (adx > 20), -1, 0)); out.loc[adx.isna(), "tx"] = np.nan
    av20 = v.rolling(20).mean().shift(1); out["txd"] = ((100 * (v - av20) / av20) >= 50).astype(float).where(av20.notna())
    m = ema(c, 12) - ema(c, 26); out["mc"], out["ms"] = m, ema(m, 9); out["mh"] = m - out.ms
    d = ema(c, 24) - ema(c, 52); out["b3h"] = d - ema(d, 9)
    out["va50"] = v.rolling(50).mean(); out["vadj"] = v
    hlc3 = (h + l + c) / 3
    inc = g.trade_date >= "2022-01-01"                                               # VWAPMax anchor (S9 Amendment 1)
    out["vw"] = ((hlc3 * v).where(inc, 0.0).cumsum() / v.where(inc, 0.0).cumsum()).where(inc)
    yr = g.trade_date.dt.year; out["vwy"] = (hlc3 * v).groupby(yr).cumsum() / v.groupby(yr).cumsum()   # calendar-year anchor (chart convention)
    for col in ("atm_iv_30d", "atm_iv_60d", "atm_iv_90d", "hv_20d", "hv_60d", "hv_20d_yz", "hv_60d_yz", "idio_vol_21d", "correl_spy_252d", "dollar_vol_pctile_21d", "iv_pctile_1y", "term_slope_30_90", "skew_30d", "rr25_30d", "smile_curv_30d", "iv_rv_gap_30d", "vol_of_vol_30d", "vol_spread_30d", "implied_event_move", "event_kink_days", "net_gamma_oi", "d_oi_net_1d", "borrow_30d", "n_expiries_used_30d", "atm_support_30d"):
        if col in g: out[col] = g[col].values
    for col in ("net_gamma_oi", "d_oi_net_1d"):   # LAKE_ACCESS schema note: overflow garbage (e.g. -1.29e36) — filter |x| > 1e6 before use
        if col in out: out.loc[out[col].abs() > 1e6, col] = np.nan
    return out

def ports_frame(adj: pd.DataFrame) -> pd.DataFrame:
    parts = [p.compute(adj) for p in PORTS]
    base = adj[["ticker", "trade_date"]].reset_index(drop=True)
    for p in parts:
        p = p.reset_index(drop=True); cols = [x for x in p.columns if x.startswith("c")]
        base = pd.concat([base, p[cols]], axis=1)
    return base

def walls(names: list[str]) -> pd.DataFrame:
    """Daily Call Wall / Put Wall (s2_gex.py definition) from lake/s2/gex_strikes.parquet, Zero Gamma + regime from the S2 v2 label."""
    import pyarrow.parquet as pq
    gx = pq.read_table(str(ROOT / "lake/s2/gex_strikes.parquet"), columns=["ticker", "trade_date", "strike", "call_goi", "put_goi"], filters=[("ticker", "in", names)]).to_pandas()
    gx["trade_date"] = pd.to_datetime(gx.trade_date)
    ic = gx.groupby(["ticker", "trade_date"]).call_goi.idxmax(); ip = gx.groupby(["ticker", "trade_date"]).put_goi.idxmax()
    w = pd.DataFrame({"cw": gx.loc[ic, "strike"].values, "pw": gx.loc[ip, "strike"].values}, index=ic.index).reset_index()
    tot = gx.assign(ng=gx.call_goi - gx.put_goi).groupby(["ticker", "trade_date"]).ng.sum().rename("gexsum").reset_index()
    w = w.merge(tot, on=["ticker", "trade_date"], how="left")
    rg = pd.read_parquet(ROOT / "lake/s2/s2_gamma_regime_v2.parquet", columns=["ticker", "trade_date", "zero_gamma", "regime", "dist_zg_pct"])
    rg["trade_date"] = pd.to_datetime(rg.trade_date); rg = rg[rg.ticker.isin(names)]
    return w.merge(rg, on=["ticker", "trade_date"], how="outer").rename(columns={"zero_gamma": "zg", "regime": "gr"})


def gamma_profile(names: list[str], top: int = 12, band: float = 0.12) -> dict:
    """Per (ticker, date): the strikes with the largest call gamma x OI and the largest put gamma x OI within +/- band of spot,
    as [strike, call_goi, put_goi] rows (gamma x OI in thousands). The TRACE-like side profile drawn on the replay at the current bar.
    Source: lake/s2/gex_strikes.parquet (S2 v2 producer); spot = that day's close from the S2 regime table, else the panel close."""
    import pyarrow.parquet as pq
    gx = pq.read_table(str(ROOT / "lake/s2/gex_strikes.parquet"), columns=["ticker", "trade_date", "strike", "call_goi", "put_goi"], filters=[("ticker", "in", names)]).to_pandas()
    gx["trade_date"] = pd.to_datetime(gx.trade_date)
    rg = pd.read_parquet(ROOT / "lake/s2/s2_gamma_regime_v2.parquet", columns=["ticker", "trade_date", "spot"]); rg["trade_date"] = pd.to_datetime(rg.trade_date)
    gx = gx.merge(rg, on=["ticker", "trade_date"], how="left")
    gx = gx[gx.spot.notna() & (gx.strike >= gx.spot * (1 - band)) & (gx.strike <= gx.spot * (1 + band))]
    out = {}
    for (tk, d), g in gx.groupby(["ticker", "trade_date"]):
        keep = pd.concat([g.nlargest(top, "call_goi"), g.nlargest(top, "put_goi")]).drop_duplicates("strike").sort_values("strike")
        out[(tk, d)] = [[round(float(r.strike), 2), round(float(r.call_goi) / 1000, 1), round(float(r.put_goi) / 1000, 1)] for r in keep.itertuples()]
    return out
