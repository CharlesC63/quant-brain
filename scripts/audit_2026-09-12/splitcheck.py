"""Which detected 'splits' are really binary price events? Volume test: a true k:1 split multiplies share volume by ~k permanently;
a real +/-50-100% move does not. Then: which recorded bets (S12/S13/S14/S15 tables) hold a position across such a day."""
import glob
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
F = pd.read_parquet(ROOT/"lake/features/features_daily.parquet", columns=["ticker","trade_date","close","adj_factor","split_bar","volume"]); F["trade_date"] = pd.to_datetime(F.trade_date)
F = F.sort_values(["ticker","trade_date"]).reset_index(drop=True); F["ratio"] = F.groupby("ticker").adj_factor.shift(1) / F.adj_factor
pan = pd.read_parquet(ROOT/"lake/s1_panel_v1/panel.parquet", columns=["ticker","trade_date","close","atm_iv_30d","event_kink_days","implied_event_move"]).rename(columns={"close":"raw_close"}); pan["trade_date"] = pd.to_datetime(pan.trade_date)
rows = []
for tk, g in F[F.ticker.isin(F.ticker[F.split_bar].unique())].groupby("ticker"):
    g = g.reset_index(drop=True); p = pan[pan.ticker == tk].set_index("trade_date")
    for i in g.index[g.split_bar]:
        if i < 30 or i + 26 >= len(g): continue
        a = g.volume.iloc[i-25:i-5].median(); b = g.volume.iloc[i+5:i+25].median(); r = float(g.ratio.iloc[i]); d = g.trade_date.iloc[i]
        rows.append({"ticker": tk, "date": str(d)[:10], "ratio": round(r,4), "vol_mult": round(b/a,2) if a > 0 else np.nan, "expected": round(1/r,2),
                     "raw_close_prev": float(p.raw_close.get(g.trade_date.iloc[i-1], np.nan)), "raw_close": float(p.raw_close.get(d, np.nan)),
                     "iv_prev": float(p.atm_iv_30d.get(g.trade_date.iloc[i-1], np.nan)), "iv": float(p.atm_iv_30d.get(d, np.nan)), "kink_prev": float(p.event_kink_days.get(g.trade_date.iloc[i-1], np.nan)), "iem_prev": float(p.implied_event_move.get(g.trade_date.iloc[i-1], np.nan))})
S = pd.DataFrame(rows); S["log_err"] = np.log(S.vol_mult / S.expected)
S["verdict"] = np.where(S.log_err.abs() <= 0.7, "split-consistent", np.where(S.log_err.abs() <= 1.2, "ambiguous", "NOT a split (volume)"))
print("split bars tested", len(S)); print(S.verdict.value_counts().to_string()); print("by ratio:"); print(pd.crosstab(S.ratio, S.verdict).to_string())
bad = S[S.verdict != "split-consistent"].sort_values("log_err")
print("\n--- not split-consistent (sorted by log volume error) ---"); print(bad.to_string(index=False))
S.to_csv(str(ROOT / "sources/data-lake/split_volume_test_2026-09-12.csv"), index=False)
# bets spanning a suspicious day
sus = bad[bad.verdict == "NOT a split (volume)"]; sus_days = {(r.ticker, pd.Timestamp(r.date)) for r in sus.itertuples()}
print("\n--- recorded bet tables holding a position across a NOT-a-split day ---")
for f in sorted(glob.glob(str(ROOT/"research/S1[2-8]*/out/*_bets.parquet"))):
    b = pd.read_parquet(f, columns=["ticker","trade_date","exit_date"]); b["trade_date"] = pd.to_datetime(b.trade_date); b["exit_date"] = pd.to_datetime(b.exit_date)
    hit = 0; ex = []
    for tk, d in sus_days:
        m = b[(b.ticker == tk) & (b.trade_date < d) & (b.exit_date >= d)]
        if len(m): hit += len(m); ex.append(f"{tk}@{str(d)[:10]}:{len(m)}")
    print(Path(f).relative_to(ROOT), "bets", len(b), "spanning a misread day:", hit, ex[:12])
