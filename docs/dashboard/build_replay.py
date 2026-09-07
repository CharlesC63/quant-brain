"""Builds docs/dashboard/squeeze-replay.html from lake/s12/s12_entries.parquet (split-adjusted bars, S12 entry model) and the
template docs/dashboard/squeeze-replay.template.html. Five names, 2019-01-01 -> lake edge. No outcome is computed or shown:
bands, dots, histogram, the 21-EMA order and its fills, and the operator's 2-ATR stop band only.
Run: ~/.venvs/quant-brain-py311/bin/python docs/dashboard/build_replay.py"""
import json, hashlib, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, "research/S12-early-squeeze-entry/code"); from s12_entry import _tr, L, STOP_ATR
NAMES = ["SPY", "QQQ", "AAPL", "NVDA", "TSLA"]; START = "2019-01-01"
ev = pd.read_parquet("lake/s12/s12_entries.parquet"); ev = ev[ev.ticker.isin(NAMES)].copy(); ev["trade_date"] = pd.to_datetime(ev.trade_date)
meta_code = hashlib.sha256(Path("research/S12-early-squeeze-entry/code/s12_entry.py").read_bytes()).hexdigest()[:16]
r2 = lambda s: [None if pd.isna(v) else round(float(v), 2) for v in s]
out = {"meta": {"tickers": NAMES, "window": [START, str(ev.trade_date.max().date())], "L": L, "stop_atr": STOP_ATR, "min_dots": 3,
                "entries_sha": hashlib.sha256(Path("lake/s12/s12_entries.parquet").read_bytes()).hexdigest()[:16], "code_sha": meta_code,
                "bands": {"kc": "EMA21 basis ± k · SMA21(true range), k = 1.5 and 2.5 — thinkorswim KeltnerChannels(1.5, 21, EMA) form (htf-helpers-layup.md, top-hat.md)",
                          "kcA": "EMA21 ± 1.5 · Wilder ATR(14) — the course's 'normal range' arithmetic (course notes §A), shown in the panel for comparison",
                          "stop": "EMA21 ∓ 2 · Wilder ATR(14) — the operator's stop (2026-09-06)", "bb": "EMA21 ± 2σ21 (spec §3)"}}, "tickers": {}}
for tk in NAMES:
    g = ev[ev.ticker == tk].sort_values("trade_date").reset_index(drop=True)
    tr = _tr(g); sma_tr = tr.rolling(L).mean(); bb_sig = 2 * g.close.rolling(L).std(ddof=0)
    kc15u, kc15l = g.ema21 + 1.5 * sma_tr, g.ema21 - 1.5 * sma_tr; kc25u, kc25l = g.ema21 + 2.5 * sma_tr, g.ema21 - 2.5 * sma_tr
    a15u, a15l = g.ema21 + 1.5 * g.atr14, g.ema21 - 1.5 * g.atr14
    stop_lo, stop_hi = g.ema21 - STOP_ATR * g.atr14, g.ema21 + STOP_ATR * g.atr14
    w = g.trade_date >= START; idx = np.where(w)[0]; i0 = int(idx[0])
    bars = []
    for i in idx:
        b = g.iloc[i]
        bars.append({"d": b.trade_date.strftime("%Y-%m-%d"), "o": round(b.open, 2), "h": round(b.high, 2), "l": round(b.low, 2), "c": round(b.close, 2),
                     "ema": r2([b.ema21])[0], "kc15u": r2([kc15u[i]])[0], "kc15l": r2([kc15l[i]])[0], "kc25u": r2([kc25u[i]])[0], "kc25l": r2([kc25l[i]])[0],
                     "a15u": r2([a15u[i]])[0], "a15l": r2([a15l[i]])[0], "bbu": r2([b.ema21 + bb_sig[i]])[0], "bbl": r2([b.ema21 - bb_sig[i]])[0],
                     "stlo": r2([stop_lo[i]])[0], "sthi": r2([stop_hi[i]])[0], "atr": None if pd.isna(b.atr14) else round(float(b.atr14), 3),
                     "tier": None if b.tier < 0 else int(b.tier), "sqz": int(b.sqz_len), "hist": None if pd.isna(b["hist"]) else round(float(b["hist"]), 3),
                     "side": int(b.side), "ord": bool(b.order), "fire": bool(b.fire), "univ": bool(b.in_universe), "ern": bool(b.ern_excl), "split": bool(b.split_bar), "gapx": bool(b.gap_excl)})
    fills = []
    for i in idx[g.fill.values[idx]]:
        b = g.iloc[i]
        fills.append({"i": int(i - i0), "side": int(b.fill_side), "px": round(float(b.fill_px), 2), "level": round(float(b.fill_level), 2), "gap": bool(b.gap_fill),
                      "dots": int(b.dots_at_order), "tier": int(b.tier_at_order), "elig": bool(g.in_universe.iloc[i - 1] and not g.ern_excl.iloc[i - 1])})
    out["tickers"][tk] = {"bars": bars, "fills": fills, "n_fills": len(fills), "n_fires": int(g.fire.values[idx].sum())}
    print(tk, "bars", len(bars), "fills", len(fills), "fires", out["tickers"][tk]["n_fires"], "splits adjusted", int(g.split_bar.values[idx].sum()))
data = json.dumps(out, separators=(",", ":"))
Path("docs/dashboard/replay_data.js").write_text("const REPLAY = " + data + ";\n")
tpl = Path("docs/dashboard/squeeze-replay.template.html").read_text()
assert tpl.count("/*REPLAY_DATA*/") == 1
Path("docs/dashboard/squeeze-replay.html").write_text(tpl.replace("/*REPLAY_DATA*/", "const REPLAY = " + data + ";"))
print("html bytes", Path("docs/dashboard/squeeze-replay.html").stat().st_size, "| data sha", hashlib.sha256(data.encode()).hexdigest()[:16])
