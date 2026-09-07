"""Universe-wide daily feature table for the assembly line and the dashboards: the S9 spec-tested ports (c2..c7) plus the S12 entry
model's per-bar columns (tier, dots, histogram, EMA21, Wilder ATR14, split adjustment) plus the ADX/DMI, 10x, MACD and Big 3 momentum
series of replay_indicators, on split-adjusted bars for every name in the panel. No outcome column. Output: lake/features/features_daily.parquet.
Run: ~/.venvs/quant-brain-py311/bin/python docs/dashboard/build_features.py"""
import hashlib, importlib, json, sys, time
from pathlib import Path
import numpy as np, pandas as pd, pyarrow.parquet as pq
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "research/S9-fire-feature-importance/code")); sys.path.insert(0, str(ROOT / "research/S12-early-squeeze-entry/code")); sys.path.insert(0, str(ROOT / "docs/dashboard"))
from replay_indicators import adx_dmi, ema, wilder
from s12_entry import _tr
t0 = time.time()
ev = pd.read_parquet(ROOT / "lake/s12/s12_entries.parquet", columns=["ticker", "trade_date", "open", "high", "low", "close", "adj_factor", "tier", "sqz_len", "fire", "hist", "ema21", "atr14", "side", "order", "fill", "fill_side", "fill_px", "in_universe", "ern_excl", "gap_excl", "split_bar"])
ev["trade_date"] = pd.to_datetime(ev.trade_date)
vol = pq.read_table(str(ROOT / "lake/s1_panel_v1/panel.parquet"), columns=["ticker", "trade_date", "volume"]).to_pandas(); vol["trade_date"] = pd.to_datetime(vol.trade_date)
ev = ev.merge(vol, on=["ticker", "trade_date"], how="left"); ev = ev.sort_values(["ticker", "trade_date"]).reset_index(drop=True); print("entries table + volume", ev.shape, f"{time.time()-t0:.0f}s", flush=True)
adj = ev[["ticker", "trade_date", "open", "high", "low", "close", "volume"]].copy()
feats = ev[["ticker", "trade_date"]].copy()
for m in ("c2_trend_structure", "c3_composite_scores", "c4_oscillators", "c5_htf_alignment", "c6_extension", "c7_volume"):
    mod = importlib.import_module(f"ports.{m}"); f = mod.compute(adj).reset_index(drop=True); assert len(f) == len(adj)
    feats = pd.concat([feats, f[[c for c in f.columns if c.startswith("c")]].reset_index(drop=True)], axis=1); print(m, f"{time.time()-t0:.0f}s", flush=True)
extra = []
for tk, g in ev.groupby("ticker", sort=False):
    c, h, l = g.close, g.high, g.low
    adx, dip, dim = adx_dmi(h, l, c, 14); tx = pd.Series(np.where((dip > dim) & (adx > 20), 1, np.where((dim > dip) & (adx > 20), -1, 0)), index=g.index).astype(float); tx[adx.isna()] = np.nan
    mc = ema(c, 12) - ema(c, 26); d = ema(c, 24) - ema(c, 52)
    extra.append(pd.DataFrame({"adx": adx, "dip": dip, "dim": dim, "tenx": tx, "macd_h": mc - ema(mc, 9), "b3_diff": d - ema(d, 9), "e8": ema(c, 8), "e13": ema(c, 13), "e34": ema(c, 34), "s50": c.rolling(50).mean(), "s200": c.rolling(200).mean()}, index=g.index))
extra = pd.concat(extra).sort_index(); out = pd.concat([ev, feats.drop(columns=["ticker", "trade_date"]), extra], axis=1)
(ROOT / "lake/features").mkdir(exist_ok=True); out.to_parquet(ROOT / "lake/features/features_daily.parquet", index=False)
meta = {"rows": int(len(out)), "columns": int(out.shape[1]), "names": int(out.ticker.nunique()), "entries_sha256": hashlib.sha256((ROOT / "lake/s12/s12_entries.parquet").read_bytes()).hexdigest()[:16], "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16], "built": str(pd.Timestamp.today().date()), "seconds": round(time.time() - t0)}
(ROOT / "lake/features/features_daily.parquet.meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps(meta))
