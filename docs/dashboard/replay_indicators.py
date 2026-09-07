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
    out = pd.concat([out, raf_display(g, adx), weekly_display(g)], axis=1)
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
        out[(tk, d)] = [[round(float(r.strike), 2), round(float(r.call_goi) / 1000), round(float(r.put_goi) / 1000)] for r in keep.itertuples()]
    return out


# ---------------------------------------------------------------------------------------------------------------------
# Display-faithful series for the panes the operator compares with thinkorswim (2026-09-07 review)
# ---------------------------------------------------------------------------------------------------------------------
def _linreg_last(x: pd.Series, n: int) -> pd.Series:
    idx = np.arange(n); xm = idx.mean(); den = ((idx - xm) ** 2).sum()
    def f(w):
        ym = w.mean(); sl = ((idx - xm) * (w - ym)).sum() / den
        return ym + sl * (n - 1 - xm)
    return x.rolling(n, min_periods=n).apply(f, raw=True)

def _tema(x: pd.Series, n: int) -> pd.Series:
    e1 = ema(x, n); e2 = ema(e1, n); e3 = ema(e2, n); return 3 * e1 - 3 * e2 + e3

def raf_display(g: pd.DataFrame, adx: pd.Series) -> pd.DataFrame:
    """ready-aim-fire.md s3.1, s3.4, s4: the three normalised stochastics, the k1/k2 cross-line events in the 'correct' regime,
    the Pro trend state (TEMA28 displaced 14 bars +/- 0.5 ATR(10)) and the ADX up-turn thrust flag."""
    h, l, c = g.high, g.low, g.close; ks = {}
    for name, (K, s_) in {"k1": (5, 3), "k2": (8, 5), "k3": (17, 5)}.items():
        lo, hi = l.rolling(K).min(), h.rolling(K).max(); rng = (hi - lo).replace(0, np.nan)
        fk = (100 * (c - lo) / rng).ffill(); fullk = fk.ewm(span=s_, adjust=False).mean()
        ks[name] = (fullk.clip(-100, 100) - 50) / 50.01
    k1, k2 = ks["k1"], ks["k2"]; k1p, k2p = k1.shift(1), k2.shift(1)
    cross = ((k2 > 0) & (k1 <= k2) & (k1p > k2p)) | ((k2 < 0) & (k1 >= k2) & (k1p < k2p))
    tavg = _tema(c, 28); savg = tavg.shift(14); band = 0.5 * wilder(_tr(g), 10)
    trend = pd.Series(np.where(l > savg + band, 1, np.where(h < savg - band, -1, 0)), index=g.index).astype(float); trend[savg.isna() | band.isna()] = np.nan
    thrust = (adx > adx.shift(1)) & (adx.shift(1) <= adx.shift(2))
    return pd.DataFrame({"rafx": cross.astype(float), "raft": trend, "rafth": thrust.astype(float).where(adx.notna())}, index=g.index)

def weekly_display(g: pd.DataFrame) -> pd.DataFrame:
    """Weekly Squeeze Ultra (squeeze-ultra.md s3 on weekly bars, L = 21) and True Momentum (true-momentum.md s3.1, Day -> Week,
    L1 = L2 = 21) as the chart DISPLAYS them (s5 aggregation semantics): a completed week's final value on every day of that week,
    the developing value on the current, incomplete week. The research ports (c4/c5) use completed weeks only; this is display."""
    d = g.trade_date; wk = d + pd.to_timedelta(4 - d.dt.weekday, unit="D")
    w = g.groupby(wk.values, sort=True).agg(open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last"))
    o, h, l, c = w.open, w.high, w.low, w.close; tr = pd.concat([h - l, (h - c.shift(1)).abs(), (l - c.shift(1)).abs()], axis=1).max(axis=1)
    e21 = c.ewm(span=21, adjust=False).mean(); bb = e21 + 2 * c.rolling(21).std(ddof=0); sh = tr.ewm(span=21, adjust=False).mean(); sma = c.rolling(21).mean()
    dd = [bb - (sma + k * sh) for k in (1.0, 1.5, 2.0)]
    tier = pd.Series(np.select([dd[0] <= 0, dd[1] <= 0, dd[2] <= 0], [3, 2, 1], default=0), index=w.index).astype(float); tier[bb.isna() | sh.isna() | sma.isna()] = np.nan
    hist = _linreg_last(c - ((h.rolling(21).max() + l.rolling(21).min()) / 2 + e21) / 2, 21)
    tm, sig = c3.tm_sig_from_closes(c.values.astype(float))
    wf = pd.DataFrame({"whv": hist, "whp": hist.shift(1), "wtd": tier, "wtm": tm, "wsig": sig}, index=w.index)
    wf["wtmp"], wf["wsigp"] = wf.wtm.shift(1), wf.wsig.shift(1)
    m = wf.reindex(wk.values); m.index = g.index
    return m



def walls_chain(names: list[str]) -> pd.DataFrame:
    """Daily levels for every replay name from the S12 chain pull (research/S12-early-squeeze-entry/code/s12_chains.py, S2's daily_levels):
    Call Wall, Put Wall, static-OI Zero Gamma, the sign of net gamma within 2% of spot, expected move from the front-month ATM straddle,
    put/call OI and volume, chain ATM IV at 7/30/60/90 days, 25-delta skew. For SPY and QQQ the S2 v2 re-priced Zero Gamma and regime
    override the static values where present."""
    d = pd.read_parquet(ROOT / "lake/s12_chains/s12_chain_daily.parquet"); d["trade_date"] = pd.to_datetime(d.trade_date); d = d[d.ticker.isin(names)]
    out = pd.DataFrame({"ticker": d.ticker, "trade_date": d.trade_date, "cw": d.call_wall, "pw": d.put_wall, "zg": d.zero_gamma, "gr": np.sign(d.net_gamma_near), "gexsum": d.net_gamma_oi,
                        "em": d.get("exp_move_pct"), "emd": d.get("straddle_dte"), "ssp": d.get("straddle_spread_pct"), "pcr": d.put_oi / d.call_oi.replace(0, np.nan), "pcv": d.put_vol / d.call_vol.replace(0, np.nan),
                        "civ7": d.get("iv_7"), "civ30": d.get("iv_30"), "civ60": d.get("iv_60"), "civ90": d.get("iv_90"), "sk25": d.get("skew25_30"), "spotc": d.spot})
    rg = pd.read_parquet(ROOT / "lake/s2/s2_gamma_regime_v2.parquet", columns=["ticker", "trade_date", "zero_gamma", "regime"]); rg["trade_date"] = pd.to_datetime(rg.trade_date); rg = rg[rg.ticker.isin(names)]
    out = out.merge(rg.rename(columns={"zero_gamma": "zg2", "regime": "gr2"}), on=["ticker", "trade_date"], how="left")
    out["zg"] = out.zg2.where(out.zg2.notna(), out.zg); out["gr"] = out.gr2.where(out.gr2.notna(), out.gr); out["gr_src"] = np.where(out.gr2.notna(), 1, 0)
    return out.drop(columns=["zg2", "gr2"])


def gamma_profile_chain(names: list[str], top: int = 8, band: float = 0.10) -> dict:
    """TRACE-style profile from the S12 chain pull for every name: the `top` largest call and put gamma x OI strikes within +/- band of spot."""
    gx = pd.read_parquet(ROOT / "lake/s12_chains/s12_chain_strikes.parquet", columns=["ticker", "trade_date", "strike", "call_goi", "put_goi", "spot"]); gx["trade_date"] = pd.to_datetime(gx.trade_date); gx = gx[gx.ticker.isin(names)]
    gx = gx[gx.spot.notna() & (gx.strike >= gx.spot * (1 - band)) & (gx.strike <= gx.spot * (1 + band))]
    out = {}
    for (tk, d), g in gx.groupby(["ticker", "trade_date"]):
        keep = pd.concat([g.nlargest(top, "call_goi"), g.nlargest(top, "put_goi")]).drop_duplicates("strike").sort_values("strike")
        out[(tk, d)] = [[round(float(r.strike), 2), round(float(r.call_goi) / 1000), round(float(r.put_goi) / 1000)] for r in keep.itertuples()]
    return out
