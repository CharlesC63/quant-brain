import json, time, sys
import numpy as np, pandas as pd, pyarrow.parquet as pq
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; t0 = time.time()
def P(*a): print(f"[{time.time()-t0:6.0f}s]", *a, flush=True)
R = {}
# ---------------- 1. PANEL ----------------
pan = pd.read_parquet(ROOT/"lake/s1_panel_v1/panel.parquet", columns=["ticker","trade_date","open","high","low","close","volume","atm_iv_30d","implied_event_move","event_kink_days","hv_20d","iv_rv_gap_30d","net_gamma_oi","borrow_30d","dollar_vol_pctile_21d"])
pan["trade_date"] = pd.to_datetime(pan.trade_date); P("panel", pan.shape)
key = pan[["ticker","trade_date"]]
R["panel_dupes"] = int(key.duplicated().sum())
R["panel_sorted"] = bool((pan.sort_values(["ticker","trade_date"]).index == pan.index).all())
R["panel_weekend_rows"] = int((pan.trade_date.dt.weekday >= 5).sum())
R["ohlc_bad"] = {"high<low": int((pan.high < pan.low).sum()), "close>high": int((pan.close > pan.high*1.0000001).sum()), "close<low": int((pan.close < pan.low*0.9999999).sum()),
                 "open>high": int((pan.open > pan.high*1.0000001).sum()), "open<low": int((pan.open < pan.low*0.9999999).sum()), "nonpos_close": int((pan.close <= 0).sum()), "nonpos_open": int((pan.open <= 0).sum()), "zero_vol": int((pan.volume <= 0).sum()), "nan_ohlc": int(pan[["open","high","low","close"]].isna().any(axis=1).sum())}
R["nan_share"] = {c: round(float(pan[c].isna().mean()), 4) for c in ["atm_iv_30d","hv_20d","iv_rv_gap_30d","implied_event_move","event_kink_days","net_gamma_oi","borrow_30d","volume"]}
R["net_gamma_overflow_rows"] = int((pan.net_gamma_oi.abs() > 1e6).sum())
# survivorship / entrants
ft = pan.groupby("ticker").trade_date.agg(["min","max","count"])
cal = np.sort(pan.trade_date.unique()); R["panel_first"], R["panel_last"], R["n_days"] = str(cal[0])[:10], str(cal[-1])[:10], int(len(cal))
R["tickers"] = int(len(ft)); R["tickers_last_before_2026_06"] = int((ft["max"] < "2026-06-01").sum()); R["tickers_last_before_2025"] = int((ft["max"] < "2025-01-01").sum())
R["tickers_first_after_2016_07_05"] = int((ft["min"] > "2016-07-05").sum()); R["tickers_first_after_2018"] = int((ft["min"] > "2018-01-01").sum()); R["tickers_first_after_2021"] = int((ft["min"] > "2021-01-01").sum())
R["tickers_full_span"] = int(((ft["min"] <= "2016-07-06") & (ft["max"] >= "2026-06-24")).sum())
R["exits_by_year"] = {int(k): int(v) for k, v in ft[ft["max"] < "2026-06-01"]["max"].dt.year.value_counts().sort_index().items()}
# per-ticker internal gaps (missing days inside a ticker's own span vs the panel calendar)
pos = pd.Series(np.arange(len(cal)), index=cal); span_days = (pos[ft["max"].values].values - pos[ft["min"].values].values + 1); R["tickers_with_internal_gaps"] = int((ft["count"].values < span_days).sum()); R["internal_gap_days_total"] = int((span_days - ft["count"].values).sum())
# per-day counts (thin days) and IV holes
byday = pan.groupby("trade_date").agg(n=("ticker","size"), n_iv=("atm_iv_30d", lambda s: s.notna().sum()))
med = byday.n.median(); thin = byday[byday.n < 0.5*med]; R["thin_days"] = [str(d)[:10] for d in thin.index]; R["median_names_per_day"] = float(med)
holes = byday[(byday.n_iv == 0)]; R["iv_hole_days_total"] = int(len(holes)); R["iv_hole_days_by_year"] = {int(k): int(v) for k, v in pd.Series(holes.index.year).value_counts().sort_index().items()}
# calendar vs CBOE VIX calendar
cw = pd.read_parquet(ROOT/"research/S4-regime-classifier/data/cboe_wide.parquet")
if "event_date" not in cw.columns: cw = cw.reset_index()
cw["event_date"] = pd.to_datetime(cw.event_date); vixd = set(cw[cw.VIX.notna()].event_date)
pd_ = set(cal); R["panel_days_not_in_vix_cal"] = sorted(str(d)[:10] for d in (pd_ - vixd) if d <= pd.Timestamp("2026-07-16"))[:40]; R["vix_days_not_in_panel"] = sorted(str(d)[:10] for d in (vixd - pd_) if pd.Timestamp("2016-07-05") <= d <= pd.Timestamp("2026-07-09"))[:40]
# SPY row check and NYSE holidays present?
hol = [d for d in cal if d in {pd.Timestamp(x) for x in ["2017-01-16","2018-12-05","2019-07-04","2020-12-25","2021-01-18","2022-06-20","2023-01-02","2024-06-19","2025-01-09"]}]; R["holiday_rows_present"] = [str(d)[:10] for d in hol]
P("panel checks done"); print(json.dumps(R, indent=1, default=str))
# ---------------- 2. FEATURES (split adjustment) ----------------
F = pd.read_parquet(ROOT/"lake/features/features_daily.parquet", columns=["ticker","trade_date","open","close","adj_factor","split_bar","gap_excl","in_universe","ern_excl","volume"])
F["trade_date"] = pd.to_datetime(F.trade_date); P("features", F.shape)
S = {}
m = F.merge(pan[["ticker","trade_date","close","open","atm_iv_30d","event_kink_days","implied_event_move"]].rename(columns={"close":"pclose","open":"popen"}), on=["ticker","trade_date"], how="left")
S["rows_unmatched_to_panel"] = int(m.pclose.isna().sum())
S["adj_consistency_max_abs_rel_err"] = float(((m.close/m.adj_factor - m.pclose).abs()/m.pclose).max())
S["adj_factor_eq1_share"] = float((F.adj_factor == 1).mean()); S["split_bars"] = int(F.split_bar.sum()); S["gap_excl_rows"] = int(F.gap_excl.sum()); S["gap_excl_share"] = float(F.gap_excl.mean())
S["in_universe_share_by_year"] = {int(k): round(float(v),3) for k, v in F.groupby(F.trade_date.dt.year).in_universe.mean().items()}
S["ern_excl_share"] = float(F.ern_excl.mean())
# split events: ratio from adj_factor change
F = F.sort_values(["ticker","trade_date"]).reset_index(drop=True)
prev_adj = F.groupby("ticker").adj_factor.shift(1); ratio = (prev_adj / F.adj_factor)   # >1 for a forward split? adj before split = ratio*adj after; factor_before = factor_after * r  (r = split ratio e.g. 0.25) -> prev/cur = r
sb = F[F.split_bar].copy(); sb["ratio"] = (prev_adj / F.adj_factor)[F.split_bar].values
S["split_ratio_counts"] = {str(round(k,4)): int(v) for k, v in sb.ratio.round(4).value_counts().sort_index().items()}
known = {("AAPL","2020-08-31"):0.25, ("TSLA","2020-08-31"):0.2, ("TSLA","2022-08-25"):1/3, ("NVDA","2021-07-20"):0.25, ("NVDA","2024-06-10"):0.1, ("AMZN","2022-06-06"):0.05, ("GOOGL","2022-07-18"):0.05, ("GOOG","2022-07-18"):0.05, ("SHOP","2022-06-29"):0.1, ("WMT","2024-02-26"):1/3, ("AVGO","2024-07-15"):0.1, ("CMG","2024-06-26"):0.02, ("SMCI","2024-10-01"):0.1, ("GE","2021-08-02"):8.0, ("DXCM","2022-06-13"):0.25, ("PANW","2022-09-14"):1/3, ("LRCX","2024-10-03"):0.1, ("DE","2016-01-01"):None}
kk = []
for (tk, d), r in known.items():
    if r is None: continue
    row = F[(F.ticker == tk) & (F.trade_date == pd.Timestamp(d))]
    if len(row) == 0: kk.append({"tk": tk, "date": d, "status": "no row"}); continue
    i = row.index[0]; got = float(prev_adj.iloc[i] / F.adj_factor.iloc[i]) if i > 0 else None
    kk.append({"tk": tk, "date": d, "expected": round(r,4), "split_bar": bool(row.split_bar.iloc[0]), "ratio_got": round(got,4) if got else None, "gap_excl": bool(row.gap_excl.iloc[0])})
S["known_splits"] = kk
# suspicious 'splits': IV jump or an event kink on the prior day (a crash/rally misread as a split)
sb = sb.merge(pan[["ticker","trade_date","atm_iv_30d","event_kink_days","implied_event_move"]], on=["ticker","trade_date"], how="left")
prv = pan[["ticker","trade_date","atm_iv_30d","event_kink_days"]].copy(); prv["trade_date"] = prv.groupby("ticker").trade_date.shift(-1)
sb = sb.merge(prv.rename(columns={"atm_iv_30d":"iv_prev","event_kink_days":"kink_prev"}), on=["ticker","trade_date"], how="left")
sb["iv_jump"] = sb.atm_iv_30d / sb.iv_prev
sus = sb[(sb.iv_jump > 1.3) | (sb.iv_jump < 0.7) | (sb.kink_prev.fillna(99) <= 3)]
S["split_bars_with_iv_jump_or_kink"] = int(len(sus)); S["suspicious_examples"] = sus[["ticker","trade_date","ratio","iv_prev","atm_iv_30d","kink_prev"]].head(40).astype(str).values.tolist()
S["split_iv_jump_quantiles"] = {str(q): round(float(v),3) for q, v in sb.iv_jump.quantile([.05,.25,.5,.75,.95]).items()}
# volume behaviour: median raw volume [+5,+25] / [-25,-5] vs 1/ratio
vr = []
F["_ratio"] = (prev_adj / F.adj_factor)
for tk, g in F[F.ticker.isin(sb.ticker.unique())].groupby("ticker"):
    g = g.reset_index(drop=True); idx = g.index[g.split_bar].tolist()
    for i in idx:
        if i >= 30 and i + 26 < len(g):
            a = g.volume.iloc[i-25:i-5].median(); b = g.volume.iloc[i+5:i+25].median(); r = float(g._ratio.iloc[i])
            vr.append({"ticker": tk, "date": str(g.trade_date.iloc[i])[:10], "ratio": r, "vol_mult": b/a if a > 0 else np.nan, "expected_mult": 1/r})
vr = pd.DataFrame(vr); vr["log_err"] = np.log(vr.vol_mult / vr.expected_mult)
S["split_volume_check_n"] = int(len(vr)); S["split_volume_log_err_quantiles"] = {str(q): round(float(v),3) for q, v in vr.log_err.quantile([.05,.25,.5,.75,.95]).items()}
S["split_volume_inconsistent_gt_1.0"] = vr[vr.log_err.abs() > 1.0][["ticker","date","ratio","vol_mult","expected_mult"]].round(3).astype(str).values.tolist()[:40]
S["split_volume_inconsistent_count"] = int((vr.log_err.abs() > 1.0).sum())
P("features checks done"); print(json.dumps(S, indent=1, default=str))
# ---------------- 3. OPTIONS TABLES ----------------
O = {}
q = pd.read_parquet(ROOT/"lake/s7/s7_spx_puts.parquet"); q["trade_date"] = pd.to_datetime(q.trade_date); q["expir_date"] = pd.to_datetime(q.expir_date); P("s7 puts", q.shape)
O["tickers"] = q.ticker.value_counts().to_dict(); O["dates"] = [str(q.trade_date.min())[:10], str(q.trade_date.max())[:10], int(q.trade_date.nunique())]
O["dupes_key"] = int(q.duplicated(["ticker","trade_date","expir_date","strike"]).sum())
O["dte_mismatch"] = int((q.dte != (q.expir_date - q.trade_date).dt.days).sum()); O["dte_neg"] = int((q.dte < 0).sum())
O["bid_gt_ask"] = int((q.bid > q.ask).sum()); O["bid_neg"] = int((q.bid < 0).sum()); O["ask_zero_or_neg"] = int((q.ask <= 0).sum()); O["bid_zero_share"] = float((q.bid == 0).mean()); O["bid_nan"] = int(q.bid.isna().sum()); O["ask_nan"] = int(q.ask.isna().sum())
O["mid_iv_nan_share"] = float(q.mid_iv.isna().mean()); O["mid_iv_nonpos"] = int((q.mid_iv <= 0).sum()); O["delta_out_of_range"] = int(((q.delta > 0) | (q.delta < -1)).sum()); O["delta_nan"] = int(q.delta.isna().sum())
O["spread_over_mid_median_dte_1_45_delta_20_50"] = float(((q.ask - q.bid) / ((q.ask + q.bid)/2))[(q.dte.between(1,45)) & (q.delta.between(-0.5,-0.2)) & (q.bid > 0)].median())
rows_day = q.groupby("trade_date").size(); O["rows_per_day_quantiles"] = {str(k): int(v) for k, v in rows_day.quantile([0, .05, .5, .95, 1]).items()}; O["days_under_100_rows"] = [str(d)[:10] for d in rows_day[rows_day < 100].index][:30]
O["s7_days_missing_vs_panel"] = sorted(str(d)[:10] for d in (set(cal) - set(q.trade_date.unique())) if pd.Timestamp("2016-07-05") <= d <= pd.Timestamp("2026-06-24"))[:100]
O["s7_days_missing_count"] = len([d for d in (set(cal) - set(q.trade_date.unique())) if pd.Timestamp("2016-07-05") <= d <= pd.Timestamp("2026-06-24")])
del q
s8 = pd.read_parquet(ROOT/"lake/s8/s8_straddle_quotes.parquet", columns=["ticker","trade_date","expir_date","dte","strike","option_type","bid","ask","mid_iv","delta"]); P("s8 quotes", s8.shape)
O["s8"] = {"dupes": int(s8.duplicated(["ticker","trade_date","expir_date","strike","option_type"]).sum()), "bid_gt_ask": int((s8.bid > s8.ask).sum()), "bid_zero_share": float((s8.bid == 0).mean()), "ask_zero": int((s8.ask <= 0).sum()), "option_types": s8.option_type.value_counts().to_dict(), "mid_iv_nan_share": float(s8.mid_iv.isna().mean()), "n_tickers": int(s8.ticker.nunique()), "dates": [str(s8.trade_date.min()), str(s8.trade_date.max())], "dte_mismatch": int((s8.dte != (pd.to_datetime(s8.expir_date) - pd.to_datetime(s8.trade_date)).dt.days).sum())}
del s8
P("options checks done"); print(json.dumps(O, indent=1, default=str))
# ---------------- 4. CBOE ----------------
C = {}
import glob
cb = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(str(ROOT/"lake/cboe_index/yyyy=*/mm=*/*.parquet")))]); cb["event_date"] = pd.to_datetime(cb.event_date)
C["rows"] = int(len(cb)); C["dupes_key"] = int(cb.duplicated(["event_date","index_symbol"]).sum()); C["symbols"] = cb.index_symbol.value_counts().to_dict()
lag = (cb.published_at.dt.tz_convert(None) - cb.event_date).dt.total_seconds()/3600; C["published_lag_hours_quantiles"] = {str(k): round(float(v),1) for k, v in lag.quantile([0,.05,.5,.95,1]).items()}; C["published_before_event_close_16h_share"] = float((lag < 16).mean())
v = cb[cb.index_symbol == "VIX"].set_index("event_date").sort_index(); C["vix_last"] = str(v.index.max())[:10]; C["vix_nan_close"] = int(v.close.isna().sum()); C["vix_zero_close"] = int((v.close <= 0).sum())
C["vix_dupes"] = int(v.index.duplicated().sum()); C["vix_close_out_of_hilo"] = int(((v.close > v.high*1.0001) | (v.close < v.low*0.9999)).sum())
# cboe_wide agreement
cwv = cw.set_index("event_date").VIX; j = v.close.reindex(cwv.index); C["cboe_wide_vs_mirror_max_abs_diff"] = float((j - cwv).abs().max()); C["cboe_wide_rows"] = int(len(cw)); C["cboe_wide_last"] = str(cw.event_date.max())[:10]
P("cboe done"); print(json.dumps(C, indent=1, default=str))
# ---------------- 5. S2 regime ----------------
G = {}
g2 = pd.read_parquet(ROOT/"lake/s2/s2_gamma_regime_v2.parquet"); g2["trade_date"] = pd.to_datetime(g2.trade_date)
G["tickers"] = g2.ticker.value_counts().to_dict(); G["dates"] = [str(g2.trade_date.min())[:10], str(g2.trade_date.max())[:10]]; G["regime_counts"] = g2.regime.value_counts().to_dict()
G["near_zero_gamma_share_0.5pct"] = float((g2.dist_zg_pct.abs() < 0.5).mean()); G["zero_gamma_nan"] = int(g2.zero_gamma.isna().sum()); G["spot_nan"] = int(g2.spot.isna().sum())
spy = pan[pan.ticker == "SPY"].set_index("trade_date").close
for tk in g2.ticker.unique():
    s = g2[g2.ticker == tk].set_index("trade_date").spot; r = (s / spy.reindex(s.index)).dropna(); G[f"spot_over_spy_close_{tk}"] = {"median": round(float(r.median()),4), "p05": round(float(r.quantile(.05)),4), "p95": round(float(r.quantile(.95)),4), "n": int(len(r))}
P("s2 done"); print(json.dumps(G, indent=1, default=str))
# ---------------- 6. S11 events ----------------
E = {}
ev = pd.read_parquet(ROOT/"lake/s11/s11_events.parquet"); ev["dstar"] = pd.to_datetime(ev.dstar)
E["dstar_weekday"] = ev.dstar.dt.weekday.value_counts().sort_index().to_dict(); E["dstar_not_trading_day"] = int((~ev.dstar.isin(cal)).sum()); E["dupes_ticker_dstar"] = int(ev.duplicated(["ticker","dstar"]).sum())
d = ev.sort_values(["ticker","dstar"]); gapd = d.groupby("ticker").dstar.diff().dt.days; E["consecutive_event_gap_days_quantiles"] = {str(k): float(v) for k, v in gapd.quantile([.05,.1,.25,.5,.75]).items()}; E["events_within_30d_of_previous"] = int((gapd < 30).sum())
P("s11 done"); print(json.dumps(E, indent=1, default=str))
# ---------------- 7. block bleed in S15 bets ----------------
B = {}
for stem, hi in (("s15_A1_train", "2021-12-31"), ("s15_A2_valid", "2024-12-31")):
    b = pd.read_parquet(ROOT/f"research/S15-post-earnings-short/out/{stem}_bets.parquet"); b["exit_date"] = pd.to_datetime(b.exit_date); b["trade_date"] = pd.to_datetime(b.trade_date)
    B[stem] = {"n": int(len(b)), "entry_max": str(b.trade_date.max())[:10], "exit_max": str(b.exit_date.max())[:10], "exits_after_block_end": int((b.exit_date > pd.Timestamp(hi)).sum()), "cols": list(b.columns)[:30]}
    # dv tercile recheck: raw dollar volume percentile
    fb = F.merge(b[["ticker","trade_date"]], on=["ticker","trade_date"], how="inner")
    B[stem]["bets_adj_factor_ne_1_share"] = float((fb.adj_factor != 1).mean())
P("s15 bets done"); print(json.dumps(B, indent=1, default=str))
P("ALL DONE")
