"""Audit of S15's recorded bet tables (no new trial): (1) how much of the per-bet return accrues on the fill bar itself (open->close of
the gap day, which a market-on-open order cannot condition on) vs after it; (2) the dollar-volume tercile labels recomputed with RAW
dollar volume (S15's prep used split-ADJUSTED close x raw volume for dv_pct, understating pre-split dollar volume)."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/"research/S12-early-squeeze-entry/code"))
import s12_exits as X

F = pd.read_parquet(ROOT/"lake/features/features_daily.parquet", columns=["ticker","trade_date","open","close","adj_factor","volume","in_universe"]); F["trade_date"] = pd.to_datetime(F.trade_date)
F = F.sort_values(["ticker","trade_date"]).reset_index(drop=True)
g = F.groupby("ticker", sort=False)
F["dv21_adj"] = (F.close * F.volume).groupby(F.ticker).rolling(21, min_periods=15).mean().reset_index(level=0, drop=True)          # what S15 prep used
F["dv21_raw"] = (F.close / F.adj_factor * F.volume).groupby(F.ticker).rolling(21, min_periods=15).mean().reset_index(level=0, drop=True)   # correct
u = F[F.in_universe]
F["pct_adj"] = u.groupby("trade_date").dv21_adj.rank(pct=True).reindex(F.index); F["pct_raw"] = u.groupby("trade_date").dv21_raw.rank(pct=True).reindex(F.index)
out = {}
for stem in ("s15_A1_train", "s15_A2_valid"):
    b = pd.read_parquet(ROOT/f"research/S15-post-earnings-short/out/{stem}_bets.parquet"); b["trade_date"] = pd.to_datetime(b.trade_date)
    m = b.merge(F[["ticker","trade_date","open","close","adj_factor","pct_adj","pct_raw"]], on=["ticker","trade_date"], how="left")
    assert (np.abs(m.open - m.px) < 1e-9).all(), "fill px is not the fill-bar open"
    m["r_day1"] = -np.log(m.close / m.open)              # short: gain if the close is below the open of the gap day
    m["r_rest"] = m.ret - m.r_day1                        # the rest of the hold (raw, undetrended)
    lab = lambda p: pd.cut(p, [0, 1/3, 2/3, 1.0001], labels=["illiquid","mid","liquid"])
    m["terc_adj"] = lab(m.pct_adj); m["terc_raw"] = lab(m.pct_raw)
    res = {"n": len(m), "raw_mean_bp": float(m.ret.mean()*1e4), "day1_open_to_close_bp": float(m.r_day1.mean()*1e4), "after_day1_bp": float(m.r_rest.mean()*1e4),
           "headline_adj5_b3_bp": float(m.adj_5.mean()*1e4), "share_bets_adj_factor_ne_1": float((m.adj_factor != 1).mean()),
           "tercile_changed_share": float((m.terc_adj.astype(str) != m.terc_raw.astype(str)).mean()),
           "crosstab": pd.crosstab(m.terc_adj, m.terc_raw).to_dict(),
           "terc_means_adj5_ORIGINAL": {str(k): [len(v), round(float(v.adj_5.mean()*1e4),1)] for k, v in m.groupby("terc_adj", observed=True)},
           "terc_means_adj5_RAWDV": {str(k): [len(v), round(float(v.adj_5.mean()*1e4),1), [round(x*1e4,1) for x in X.cluster_ci(v.adj_5.values, v.trade_date.dt.strftime("%Y-%m").values)[:2]]] for k, v in m.groupby("terc_raw", observed=True)},
           "day1_share_of_adj5_by_terc_raw": {str(k): round(float(v.r_day1.mean()/max(abs(v.adj_5.mean()),1e-9)),2) for k, v in m.groupby("terc_raw", observed=True)},
           # sensitivity: what if the fill were the fill-bar CLOSE instead of its open (a bound on 'you cannot trade the opening print')?
           "adj5_if_filled_at_day1_close_bp": float((m.adj_5 - m.r_day1).mean()*1e4),
           "adj5_if_filled_at_day1_close_month_ci_bp": [round(x*1e4,1) for x in X.cluster_ci((m.adj_5 - m.r_day1).values, m.trade_date.dt.strftime("%Y-%m").values)[:2]],
           "adj5_if_filled_at_day1_midpoint_bp": float((m.adj_5 - 0.5*m.r_day1).mean()*1e4),
           "adj5_if_filled_at_day1_midpoint_month_ci_bp": [round(x*1e4,1) for x in X.cluster_ci((m.adj_5 - 0.5*m.r_day1).values, m.trade_date.dt.strftime("%Y-%m").values)[:2]]}
    out[stem] = res
print(json.dumps(out, indent=1, default=str))
