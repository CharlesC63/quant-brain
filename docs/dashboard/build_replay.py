"""Builds docs/dashboard/squeeze-replay.html from lake/s12/s12_entries.parquet (split-adjusted bars, S12 entry model), the S9 Simpler
ports and the S2 gamma tables (replay_indicators.py), and the template docs/dashboard/squeeze-replay.template.html. Five names,
2019-01-01 -> lake edge. No outcome is computed or shown. Run: ~/.venvs/quant-brain-py311/bin/python docs/dashboard/build_replay.py"""
import json, hashlib, sys
from pathlib import Path
import numpy as np, pandas as pd, pyarrow.parquet as pq
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "docs/dashboard")); sys.path.insert(0, str(ROOT / "research/S12-early-squeeze-entry/code"))
from s12_entry import _tr, L, STOP_ATR, split_adjust, load_vendor_splits
import replay_indicators as RI
NAMES = ["SPY", "QQQ", "AAPL", "NVDA", "TSLA"]; WALL_NAMES = NAMES; START = "2019-01-01"
ev = pd.read_parquet(ROOT / "lake/s12/s12_entries.parquet"); ev = ev[ev.ticker.isin(NAMES)].copy(); ev["trade_date"] = pd.to_datetime(ev.trade_date)
panel = pq.read_table(str(ROOT / "lake/s1_panel_v1/panel.parquet"), filters=[("ticker", "in", NAMES)]).to_pandas(); panel["trade_date"] = pd.to_datetime(panel.trade_date)
VENDOR = load_vendor_splits(ROOT / "lake/corpactions/splits.parquet")
adj = pd.concat([split_adjust(g.sort_values("trade_date"), VENDOR.get(tk)) for tk, g in panel.groupby("ticker")], ignore_index=True)
ind = pd.concat([RI.per_ticker(g) for _, g in adj.groupby("ticker")], ignore_index=True)
pf = RI.ports_frame(adj); wl = RI.walls_chain(WALL_NAMES); gp = RI.gamma_profile_chain(WALL_NAMES, top=6, band=0.10)
mac = pd.read_parquet(ROOT / "lake/macro/macro_daily.parquet", columns=["trade_date", "vix_bucket", "vix_ratio", "gamma", "VIX", "pct50", "ivp"]); mac["trade_date"] = pd.to_datetime(mac.trade_date); mac = mac.set_index("trade_date")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]
R = lambda v, d=2: None if pd.isna(v) else round(float(v), d)
MAP = {  # json key: (frame, column, decimals)
    "e8": ("i", "e8", 2), "e13": ("i", "e13", 2), "e20": ("i", "e20", 2), "e34": ("i", "e34", 2), "e55": ("i", "e55", 2), "e89": ("i", "e89", 2), "s50": ("i", "s50", 2), "s200": ("i", "s200", 2),
    "at": ("i", "at", 2), "ats": ("i", "ats", 0), "dhi": ("i", "dhi", 2), "dlo": ("i", "dlo", 2),
    "adx": ("i", "adx", 1), "dip": ("i", "dip", 1), "dim": ("i", "dim", 1), "tx": ("i", "tx", 0), "txd": ("i", "txd", 0), "mc": ("i", "mc", 3), "ms": ("i", "ms", 3), "mh": ("i", "mh", 3), "b3h": ("i", "b3h", 3),
    "va": ("i", "va50", 0), "vadj": ("i", "vadj", 0), "vw": ("i", "vw", 2), "vwy": ("i", "vwy", 2),
    "iv30": ("i", "atm_iv_30d", 4), "hv20": ("i", "hv_20d", 4), "hv60": ("i", "hv_60d", 4), "ivp": ("i", "iv_pctile_1y", 3), "ts": ("i", "term_slope_30_90", 4), "sk": ("i", "skew_30d", 4),
    "iem": ("i", "implied_event_move", 4), "ekd": ("i", "event_kink_days", 0), "ng": ("i", "net_gamma_oi", 0),
    "iv60": ("i", "atm_iv_60d", 4), "iv90": ("i", "atm_iv_90d", 4), "rr": ("i", "rr25_30d", 4), "smc": ("i", "smile_curv_30d", 4), "ivrv": ("i", "iv_rv_gap_30d", 4), "vov": ("i", "vol_of_vol_30d", 4), "vsp": ("i", "vol_spread_30d", 4),
    "hv20yz": ("i", "hv_20d_yz", 4), "hv60yz": ("i", "hv_60d_yz", 4), "idio": ("i", "idio_vol_21d", 4), "cor": ("i", "correl_spy_252d", 3), "dvp": ("i", "dollar_vol_pctile_21d", 3), "doi": ("i", "d_oi_net_1d", 0), "brw": ("i", "borrow_30d", 4), "nexp": ("i", "n_expiries_used_30d", 0), "atms": ("i", "atm_support_30d", 3),
    "mrb": ("p", "c7_mr_buy", 0), "mrs": ("p", "c7_mr_sell", 0), "rv": ("p", "c7_relvol50", 2), "th": ("p", "c6_top_hat_d", 0), "bh": ("p", "c6_bottom_hat_d", 0), "thm": ("p", "c6_top_hat", 0), "bhm": ("p", "c6_bottom_hat", 0),
    "rf": ("p", "c4_raf_fisher", 3), "rs": ("p", "c4_raf_stage", 0), "rfi": ("p", "c4_raf_fire", 0), "rx": ("p", "c4_raf_extreme", 0), "tm": ("p", "c4_tm_level", 2), "tsg": ("p", "c4_tm_sig", 2), "tmd": ("p", "c4_tm_trend_dir", 0),
    "hd": ("p", "c4_hilo_slowd", 2), "ht": ("p", "c4_hilo_thrust", 0), "b3b": ("p", "c3_b3_bull", 0), "b3r": ("p", "c3_b3_bear", 0), "b3s": ("p", "c3_b3_score", 0), "b3t": ("p", "c3_b3_trend_lbl", 0), "b3st": ("p", "c3_b3_structure_lbl", 0), "b3m": ("p", "c3_b3_momentum_lbl", 0),
    "tms": ("p", "c3_tms_total", 0), "wt": ("p", "c5_w_tier", 0), "wh": ("p", "c5_w_hist_state", 0), "wib": ("p", "c5_w_ideal_bull", 0), "wibr": ("p", "c5_w_ideal_bear", 0),
    "srp": ("p", "c5_sr_sumP", 0), "srn": ("p", "c5_sr_sumN", 0), "trp": ("p", "c5_tr_sumP", 0), "trn": ("p", "c5_tr_sumN", 0),
    "rafx": ("i", "rafx", 0), "raft": ("i", "raft", 0), "rafth": ("i", "rafth", 0), "whv": ("i", "whv", 3), "whp": ("i", "whp", 3), "wtd": ("i", "wtd", 0), "wtm": ("i", "wtm", 2), "wsig": ("i", "wsig", 2), "wtmp": ("i", "wtmp", 2), "wsigp": ("i", "wsigp", 2),
    "cw": ("w", "cw", 2), "pw": ("w", "pw", 2), "zg": ("w", "zg", 2), "gr": ("w", "gr", 0), "grs": ("w", "gr_src", 0), "gex": ("w", "gexsum", 0), "em": ("w", "em", 2), "emd": ("w", "emd", 0), "ssp": ("w", "ssp", 1), "pcr": ("w", "pcr", 2), "pcv": ("w", "pcv", 2),
    "civ7": ("w", "civ7", 3), "civ30": ("w", "civ30", 3), "sk25": ("w", "sk25", 3),
}
out = {"meta": {"tickers": NAMES, "wall_names": WALL_NAMES, "window": [START, str(ev.trade_date.max().date())], "L": L, "stop_atr": STOP_ATR, "min_dots": 3,
                "entries_sha": sha(ROOT / "lake/s12/s12_entries.parquet"), "code_sha": sha(ROOT / "research/S12-early-squeeze-entry/code/s12_entry.py"), "indicators_sha": sha(ROOT / "docs/dashboard/replay_indicators.py"),
                "orats_edge": "2026-06-24", "chains_sha": sha(ROOT / "lake/s12_chains/s12_chain_daily.parquet"), "built": pd.Timestamp.today().strftime("%Y-%m-%d")}, "tickers": {}}
for tk in NAMES:
    g = ev[ev.ticker == tk].sort_values("trade_date").reset_index(drop=True)
    i_ = ind[ind.ticker == tk].sort_values("trade_date").reset_index(drop=True); p_ = pf[pf.ticker == tk].sort_values("trade_date").reset_index(drop=True)
    assert (i_.trade_date.values == g.trade_date.values).all() and (p_.trade_date.values == g.trade_date.values).all()
    w_ = wl[wl.ticker == tk].set_index("trade_date") if tk in WALL_NAMES else None
    tr = _tr(g); sma_tr = tr.rolling(L).mean(); bb_sig = 2 * g.close.rolling(L).std(ddof=0)
    kc15u, kc15l, kc25u, kc25l = g.ema21 + 1.5 * sma_tr, g.ema21 - 1.5 * sma_tr, g.ema21 + 2.5 * sma_tr, g.ema21 - 2.5 * sma_tr
    a15u, a15l = g.ema21 + 1.5 * g.atr14, g.ema21 - 1.5 * g.atr14; stop_lo, stop_hi = g.ema21 - STOP_ATR * g.atr14, g.ema21 + STOP_ATR * g.atr14
    idx = np.where(g.trade_date >= START)[0]; i0 = int(idx[0]); bars = []
    for i in idx:
        b = g.iloc[i]; d = b.trade_date
        row = {"d": d.strftime("%Y-%m-%d"), "o": round(b.open, 2), "h": round(b.high, 2), "l": round(b.low, 2), "c": round(b.close, 2), "ema": R(b.ema21),
               "kc15u": R(kc15u[i]), "kc15l": R(kc15l[i]), "bbu": R(b.ema21 + bb_sig[i]), "bbl": R(b.ema21 - bb_sig[i]), "atr": R(b.atr14, 3),
               "tier": None if b.tier < 0 else int(b.tier), "sqz": int(b.sqz_len), "hist": R(b["hist"], 3), "side": int(b.side), "ord": bool(b.order), "fire": bool(b.fire),
               "univ": bool(b.in_universe), "ern": bool(b.ern_excl), "split": bool(b.split_bar), "gapx": bool(b.gap_excl)}
        for k, (fr, col, dec) in MAP.items():
            if fr == "i": row[k] = R(i_.at[i, col], dec)
            elif fr == "p": row[k] = R(p_.at[i, col], dec)
            elif w_ is not None and d in w_.index: row[k] = R(w_.at[d, col], dec)
        if tk in WALL_NAMES and (tk, d) in gp: row["gp"] = gp[(tk, d)]
        if d in mac.index:
            mr = mac.loc[d]; row["vb"] = R(mr.vix_bucket, 0); row["vixl"] = R(mr.VIX, 2); row["tbk"] = None if pd.isna(mr.vix_ratio) else int(mr.vix_ratio > 1); row["sg"] = R(mr.gamma, 0); row["bp50"] = R(mr.pct50, 3); row["uivp"] = R(mr.ivp, 3)
        bars.append({k: v for k, v in row.items() if v is not None or k in ("tier", "hist", "ema")})
    fills = []
    for i in idx[g.fill.values[idx]]:
        b = g.iloc[i]
        fills.append({"i": int(i - i0), "side": int(b.fill_side), "px": round(float(b.fill_px), 2), "level": round(float(b.fill_level), 2), "gap": bool(b.gap_fill),
                      "dots": int(b.dots_at_order), "tier": int(b.tier_at_order), "elig": bool(g.in_universe.iloc[i - 1] and not g.ern_excl.iloc[i - 1])})
    out["tickers"][tk] = {"bars": bars, "fills": fills, "n_fills": len(fills), "n_fires": int(g.fire.values[idx].sum()), "has_walls": tk in WALL_NAMES}
    print(tk, "bars", len(bars), "fills", len(fills), "fires", out["tickers"][tk]["n_fires"], "walls", tk in WALL_NAMES)
data = json.dumps(out, separators=(",", ":"))
(ROOT / "docs/dashboard/replay_data.js").write_text("const REPLAY = " + data + ";\n")
tpl = (ROOT / "docs/dashboard/squeeze-replay.template.html").read_text(); assert tpl.count("/*REPLAY_DATA*/") == 1
(ROOT / "docs/dashboard/squeeze-replay.html").write_text(tpl.replace("/*REPLAY_DATA*/", "const REPLAY = " + data + ";"))
print("html bytes", (ROOT / "docs/dashboard/squeeze-replay.html").stat().st_size, "| data sha", hashlib.sha256(data.encode()).hexdigest()[:16])
