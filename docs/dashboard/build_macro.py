"""Macro regime dataset + the 'Macro regime' section of the ledger page (docs/dashboard/quant-brain-ledger.html).
Writes lake/macro/macro_daily.parquet (+ .meta.json) so the universe-level tests can split by regime, and docs/dashboard/macro_data.js.
Sources (all ingested): CBOE index mirror (VIX, VIX3M, VVIX, SKEW); the S1 panel (ETF closes, per-date universe breadth, ORATS medians);
the S2 v2 gamma label for SPY. Regime lines: REGIME_PLAYBOOK.md s11 (VIX < 20 / 20-25 / > 25; VIX > 35 = S4 row 13), S4 vix_ratio = VIX/VIX3M > 1
= backwardation, breadth 50% line. TLT/IEF stand in for the 10-year and UUP for the dollar (not in the lake); the universe's mean 252-day
correlation to SPY is a REALIZED stand-in for COR1M (implied), labelled as such. No outcome column is read.
Run: ~/.venvs/quant-brain-py311/bin/python docs/dashboard/build_macro.py"""
import json, hashlib, glob, sys
from pathlib import Path
import numpy as np, pandas as pd, pyarrow.parquet as pq
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "research/S12-early-squeeze-entry/code"))
from s12_entry import load_vendor_splits, split_adjust
VENDOR = load_vendor_splits(ROOT / "lake/corpactions/splits.parquet")   # vendor split table (data audit 2026-09-12, F2)
ETFS = ["SPY", "QQQ", "IWM", "TLT", "IEF", "UUP", "HYG", "GLD"]
MIN_CLOSE, MIN_DVOL = 10.0, 10_000_000.0

# ---- CBOE ----
cb = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(str(ROOT / "lake/cboe_index/**/*.parquet"), recursive=True))], ignore_index=True)
cb["event_date"] = pd.to_datetime(cb.event_date); cb = cb[cb.event_date >= "2016-07-01"]
cbw = cb.pivot_table(index="event_date", columns="index_symbol", values="close").rename_axis("trade_date")
cbw["vix_ratio"] = cbw["VIX"] / cbw["VIX3M"]

# ---- panel: breadth over the per-date universe ----
cols = ["ticker", "trade_date", "open", "high", "low", "close", "volume", "atm_iv_30d", "correl_spy_252d", "iv_pctile_1y", "iv_rv_gap_30d"]
panel = pq.read_table(str(ROOT / "lake/s1_panel_v1/panel.parquet"), columns=cols).to_pandas(); panel["trade_date"] = pd.to_datetime(panel.trade_date)
parts = []
for i, (tk, g) in enumerate(panel.groupby("ticker", sort=False)):
    g = split_adjust(g.sort_values("trade_date"), VENDOR.get(tk)); c = g.close
    g["ret"] = c / c.shift(1) - 1; g["sma50"] = c.rolling(50).mean(); g["sma200"] = c.rolling(200).mean()
    g["hi252"] = c.rolling(252).max(); g["lo252"] = c.rolling(252).min()
    g["dvol21"] = (c / g.adj_factor * g.volume).rolling(21).mean(); g["raw_close"] = c / g.adj_factor
    parts.append(g[["ticker", "trade_date", "close", "volume", "adj_factor", "ret", "sma50", "sma200", "hi252", "lo252", "dvol21", "raw_close", "atm_iv_30d", "correl_spy_252d", "iv_pctile_1y", "iv_rv_gap_30d", "gap_excl"]])
    if i % 400 == 0: print("tickers", i, flush=True)
p = pd.concat(parts, ignore_index=True); del parts, panel
u = p[(p.raw_close >= MIN_CLOSE) & (p.dvol21 >= MIN_DVOL) & p.atm_iv_30d.notna() & ~p.gap_excl & p.ret.notna()].copy()
u["adv"] = u.ret > 0; u["dec"] = u.ret < 0; u["vadj"] = u.volume / u.adj_factor
u["upvol"] = u.vadj.where(u.adv, 0.0); u["dnvol"] = u.vadj.where(u.dec, 0.0)
u["ab50"] = (u.close > u.sma50).where(u.sma50.notna()); u["ab200"] = (u.close > u.sma200).where(u.sma200.notna())
u["nh"] = (u.close >= u.hi252).where(u.hi252.notna()); u["nl"] = (u.close <= u.lo252).where(u.lo252.notna())
br = u.groupby("trade_date").agg(n=("ticker", "size"), adv=("adv", "sum"), dec=("dec", "sum"), upvol=("upvol", "sum"), dnvol=("dnvol", "sum"),
                                 pct50=("ab50", "mean"), pct200=("ab200", "mean"), nh=("nh", "mean"), nl=("nl", "mean"),
                                 corr=("correl_spy_252d", "mean"), ivp=("iv_pctile_1y", "median"), ivrv=("iv_rv_gap_30d", "median"))
br["ad_line"] = (br.adv - br.dec).cumsum(); br["ad_ratio"] = br.adv / br.dec.replace(0, np.nan)
br["trin"] = (br.adv / br.dec.replace(0, np.nan)) / (br.upvol / br.dnvol.replace(0, np.nan)); br["nhnl"] = br.nh - br.nl
# ---- ETF closes (adjusted) + EMA21 ----
e = p[p.ticker.isin(ETFS)].pivot_table(index="trade_date", columns="ticker", values="close")[ETFS]
for t in ETFS: e[t + "_e21"] = e[t].ewm(span=21, adjust=False).mean()
# ---- SPY gamma regime ----
rg = pd.read_parquet(ROOT / "lake/s2/s2_gamma_regime_v2.parquet", columns=["ticker", "trade_date", "regime", "dist_zg_pct", "zero_gamma"]); rg["trade_date"] = pd.to_datetime(rg.trade_date)
rg = rg[rg.ticker == "SPY"].set_index("trade_date")[["regime", "dist_zg_pct", "zero_gamma"]].rename(columns={"regime": "gamma", "dist_zg_pct": "dist_zg", "zero_gamma": "zg"})
# ---- assemble ----
idx = pd.DatetimeIndex(sorted(set(cbw.index) | set(br.index))); idx = idx[(idx >= "2016-07-05")]
M = pd.DataFrame(index=idx).join(cbw).join(br).join(e).join(rg); M.index.name = "trade_date"
M["vix_bucket"] = pd.cut(M.VIX, [-1, 20, 25, 35, 1e9], labels=[0, 1, 2, 3]).astype(float)
(ROOT / "lake/macro").mkdir(exist_ok=True); out = ROOT / "lake/macro/macro_daily.parquet"; M.reset_index().to_parquet(out, index=False)
meta = {"rows": int(len(M)), "first": str(M.index.min().date()), "last": str(M.index.max().date()), "columns": list(M.columns),
        "panel_sha256": hashlib.sha256((ROOT / "lake/s1_panel_v1/panel.parquet").read_bytes()).hexdigest()[:16], "splits_sha256": hashlib.sha256((ROOT / "lake/corpactions/splits.parquet").read_bytes()).hexdigest()[:16], "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16],
        "universe": "per date: raw close >= $10, 21d dollar volume >= $10M, ATM IV present, not inside an 80-bar post-gap exclusion", "built": pd.Timestamp.today().strftime("%Y-%m-%d")}
Path(str(out) + ".meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps({k: meta[k] for k in ("rows", "first", "last", "built")}))
print(M[["VIX", "vix_ratio", "n", "adv", "dec", "pct50", "pct200", "trin", "corr", "gamma", "SPY"]].tail(3).round(3).to_string())
# ---- JSON for the page (2 dp for prices, 3 for ratios) ----
def col(name, d): return [None if pd.isna(v) else round(float(v), d) for v in M[name]]
data = {"dates": [d.strftime("%Y-%m-%d") for d in M.index], "series": {
    "VIX": col("VIX", 2), "VIX3M": col("VIX3M", 2), "VVIX": col("VVIX", 2), "SKEW": col("SKEW", 2), "vix_ratio": col("vix_ratio", 3),
    **{t: col(t, 2) for t in ETFS}, **{t + "_e21": col(t + "_e21", 2) for t in ETFS},
    "n": col("n", 0), "adv": col("adv", 0), "dec": col("dec", 0), "ad_line": col("ad_line", 0), "ad_ratio": col("ad_ratio", 2), "trin": col("trin", 3), "pct50": col("pct50", 3), "pct200": col("pct200", 3), "nh": col("nh", 4), "nl": col("nl", 4), "nhnl": col("nhnl", 4),
    "corr": col("corr", 3), "ivp": col("ivp", 3), "ivrv": col("ivrv", 4), "gamma": col("gamma", 0), "dist_zg": col("dist_zg", 2), "zg": col("zg", 2), "vix_bucket": col("vix_bucket", 0)},
    "meta": {"built": meta["built"], "last": meta["last"], "code_sha": meta["code_sha256"], "universe": meta["universe"]}}
js = json.dumps(data, separators=(",", ":")); (ROOT / "docs/dashboard/macro_data.js").write_text("const MACRO = " + js + ";\n"); print("macro json bytes", len(js))

# ---- inject into the ledger page ----
H = ROOT / "docs/dashboard/quant-brain-ledger.html"; h = H.read_text()
section = (ROOT / "docs/dashboard/macro_section.html").read_text()
if '<section class="panel" id="macro">' in h:   # replace the previous injection
    a = h.index('<!-- MACRO -->'); b = h.index('<!-- EVIDENCE LEDGER -->'); h = h[:a] + h[b:]
    a = h.index('<script id="macro-data">'); b = h.index('</script>', h.index('<script id="macro-js">')) + len('</script>\n'); h = h[:a] + h[b:]
assert h.count('<!-- EVIDENCE LEDGER -->') == 1
h = h.replace('<!-- EVIDENCE LEDGER -->', '<!-- MACRO -->\n' + section + '\n<!-- EVIDENCE LEDGER -->')
mjs = (ROOT / "docs/dashboard/macro_section.js").read_text()
h = h.rstrip() + '\n<script id="macro-data">const MACRO = ' + js + ';</script>\n<script id="macro-js">\n' + mjs + '\n</script>\n'
if '<a href="#macro">Macro</a>' not in h: h = h.replace('<a href="#state">State</a>', '<a href="#state">State</a><a href="#macro">Macro</a>', 1)
H.write_text(h); print("ledger bytes", H.stat().st_size)
