"""S1b — TTM squeeze fire: event table, directional outcomes, base rates.
Pre-registration: ../HYPOTHESIS.md (2026-09-03). Reuses the S1 panel and universe.

    python s1b_fire.py build   --panel panel.parquet --rank strikes_rank.parquet --out s1b_events.parquet
    python s1b_fire.py analyze --events s1b_events.parquet --block train|valid|holdout
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

ANN = np.sqrt(252.0)
HS = (5, 10, 20)
LOCKOUT = 20
MIN_SQZ = 3
UNIV_TOP, MIN_CLOSE, MIN_DVOL, W_DVOL = 1500, 10.0, 10_000_000.0, 21
BLOCKS = {"train": ("2016-07-01", "2021-12-31"), "valid": ("2022-01-01", "2024-12-31"), "holdout": ("2025-01-01", "2026-06-30")}
TB_UP, TB_DN, TB_H = 1.5, 1.0, 10   # triple barrier in ATR-14 from the entry open


def _tr(g):
    pc = g["close"].shift(1)
    return pd.concat([g["high"] - g["low"], (g["high"] - pc).abs(), (g["low"] - pc).abs()], axis=1).max(axis=1)


def _linreg_last(x: pd.Series, n: int = 20) -> pd.Series:
    """Endpoint value of the n-bar OLS line (thinkorswim Inertia / TTM momentum)."""
    idx = np.arange(n)
    xm = idx.mean()
    denom = ((idx - xm) ** 2).sum()

    def f(w):
        ym = w.mean()
        slope = ((idx - xm) * (w - ym)).sum() / denom
        return ym + slope * (n - 1 - xm)
    return x.rolling(n, min_periods=n).apply(f, raw=True)


def per_ticker(g: pd.DataFrame) -> pd.DataFrame:
    g = g.sort_values("trade_date").copy()
    c, h, l, o = g["close"], g["high"], g["low"], g["open"]
    tr = _tr(g)
    g["atr14"] = tr.rolling(14, min_periods=14).mean()
    sd20 = c.rolling(20).std(ddof=0)
    atr20 = tr.rolling(20).mean()
    g["bbkc"] = (2 * 2.0 * sd20) / (2 * 1.5 * atr20)
    on = (g["bbkc"] < 1.0)
    # consecutive squeeze-on length
    grp = (~on).cumsum()
    g["sqz_len"] = on.groupby(grp).cumsum().where(on, 0)
    prev_len = g["sqz_len"].shift(1).fillna(0)
    g["fire"] = (~on) & (prev_len >= MIN_SQZ)
    g["sqz_len_at_fire"] = prev_len.where(g["fire"], np.nan)
    # TTM momentum
    don_mid = (h.rolling(20).max() + l.rolling(20).min()) / 2
    delta = c - (don_mid + c.rolling(20).mean()) / 2
    g["mom"] = _linreg_last(delta, 20)
    g["mom_atr"] = g["mom"] / g["atr14"]
    # EMA stack (Squeeze Ultra ideal filter without the tier condition)
    e8, e13, e21 = (c.ewm(span=s, adjust=False).mean() for s in (8, 13, 21))
    g["stack_bull"] = (e8 > e13) & (e13 > e21) & (e13 > e13.shift(1)) & (e21 > e21.shift(1))
    g["stack_bear"] = (e8 < e13) & (e13 < e21) & (e13 < e13.shift(1)) & (e21 < e21.shift(1))
    g["dvol21"] = (c * g["volume"]).rolling(W_DVOL, min_periods=W_DVOL).mean()
    g["hv_ratio"] = g["hv_20d"] / g["hv_60d"]
    # forward outcomes from next open
    nxt_open = o.shift(-1)
    for hh in HS:
        g[f"ret{hh}"] = np.log(c.shift(-hh) / nxt_open)
    # path stats over TB_H bars from next open (bars t+1 .. t+TB_H)
    hi = h[::-1].rolling(TB_H, min_periods=TB_H).max()[::-1].shift(-1)
    lo = l[::-1].rolling(TB_H, min_periods=TB_H).min()[::-1].shift(-1)
    g["mfe_up"] = (hi - nxt_open) / g["atr14"]     # for bull fires
    g["mae_up"] = (nxt_open - lo) / g["atr14"]
    # triple barrier first-touch: need bar-by-bar scan; store arrays for vectorised scan later
    hv = h.values; lv = l.values; ov = nxt_open.values; av = g["atr14"].values
    n = len(g)
    first = np.full(n, np.nan)   # +1 upper first, -1 lower first, 0 time
    for i in np.where(g["fire"].values)[0]:
        if i + TB_H >= n or np.isnan(av[i]) or np.isnan(ov[i]):
            continue
        d = 1.0 if g["mom"].values[i] > 0 else -1.0 if g["mom"].values[i] < 0 else 0.0
        if d == 0:
            continue
        up = ov[i] + d * TB_UP * av[i]
        dn = ov[i] - d * TB_DN * av[i]
        res = 0.0
        for k in range(i + 1, i + 1 + TB_H):
            hit_up = hv[k] >= up if d > 0 else lv[k] <= up
            hit_dn = lv[k] <= dn if d > 0 else hv[k] >= dn
            if hit_up and hit_dn:      # both in one bar: conservative → loss
                res = -1.0; break
            if hit_dn:
                res = -1.0; break
            if hit_up:
                res = 1.0; break
        first[i] = res
    g["tb"] = first
    return g


def build(panel_path: Path, rank_path: Path, out_path: Path) -> None:
    need = ["ticker", "trade_date", "open", "high", "low", "close", "volume", "hv_20d", "hv_60d", "atm_iv_30d",
            "iv_pctile_1y", "term_slope_30_90", "implied_event_move", "event_kink_days"]
    panel = pd.read_parquet(panel_path, columns=need)
    panel["trade_date"] = pd.to_datetime(panel["trade_date"])
    keep = ["ticker", "trade_date", "open", "close", "atr14", "bbkc", "sqz_len", "fire", "sqz_len_at_fire", "mom", "mom_atr",
            "stack_bull", "stack_bear", "dvol21", "hv_ratio", "atm_iv_30d", "iv_pctile_1y", "term_slope_30_90",
            "implied_event_move", "event_kink_days", "mfe_up", "mae_up", "tb"] + [f"ret{h}" for h in HS]
    parts = []
    for i, (_, g) in enumerate(panel.groupby("ticker", sort=False)):
        f = per_ticker(g)[keep]
        num = f.columns.difference(["ticker", "trade_date", "fire", "stack_bull", "stack_bear"])
        f[num] = f[num].astype("float32")
        parts.append(f)
        if i % 250 == 0:
            print("tickers done:", i, flush=True)
    del panel
    df = pd.concat(parts, ignore_index=True); del parts
    top = set(pd.read_parquet(rank_path).sort_values("n_rows", ascending=False)["ticker"].head(UNIV_TOP))
    df["in_universe"] = (df["close"] >= MIN_CLOSE) & (df["dvol21"] >= MIN_DVOL) & df["ticker"].isin(top)
    df["ern_excl"] = (df["event_kink_days"].fillna(999) <= (TB_H + 5)) & (df["implied_event_move"].fillna(0) >= 0.03)
    df["dir"] = np.sign(df["mom"]).astype("float32")
    # same-day universe medians of the forward returns (detrending benchmark)
    u = df[df["in_universe"]]
    for hh in HS:
        med = u.groupby("trade_date")[f"ret{hh}"].median().rename(f"umed{hh}")
        df = df.merge(med, left_on="trade_date", right_index=True, how="left")
    # breadth: share of universe names firing that day
    br = u.groupby("trade_date")["fire"].mean().rename("breadth")
    df = df.merge(br, left_on="trade_date", right_index=True, how="left")
    df.to_parquet(out_path, index=False)
    meta = {"panel_sha256": _sha(panel_path), "code_sha256": _sha(Path(__file__)), "rows": int(len(df)),
            "fires_total": int(df["fire"].sum()), "built": str(date.today())}
    Path(str(out_path) + ".meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps(meta, indent=1))


def lockout(df: pd.DataFrame, flag: pd.Series) -> pd.Series:
    ev = np.zeros(len(df), dtype=bool)
    for _, idx in df.groupby("ticker").indices.items():
        last = -10**9
        b = flag.values[idx]
        for j, f in enumerate(b):
            if f and (j - last) > LOCKOUT:
                ev[idx[j]] = True; last = j
    return pd.Series(ev, index=df.index)


def bboot(daily: np.ndarray, block: int, n_boot: int = 1000, seed: int = 7, stat=np.median):
    x = np.asarray(daily, float); x = x[~np.isnan(x)]; n = len(x)
    if n < 3 * block:
        return (np.nan, np.nan)
    rng = np.random.default_rng(seed); nb = int(np.ceil(n / block)); out = np.empty(n_boot)
    for k in range(n_boot):
        st = rng.integers(0, n - block + 1, size=nb)
        out[k] = stat(x[(st[:, None] + np.arange(block)[None, :]).ravel()[:n]])
    return (float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5)))


def analyze(events_path: Path, block: str, frozen: bool) -> None:
    if block == "holdout" and not frozen:
        sys.exit("holdout closed: pass --i-have-frozen-variants and log the trial")
    df = pd.read_parquet(events_path)
    d0, d1 = BLOCKS[block]
    df = df[(df["trade_date"] >= d0) & (df["trade_date"] <= d1)].copy()
    df["year"] = df["trade_date"].dt.year
    for hh in HS:
        df[f"adj{hh}"] = df["dir"] * (df[f"ret{hh}"] - df[f"umed{hh}"])
        df[f"raw{hh}"] = df["dir"] * df[f"ret{hh}"]
        df[f"em{hh}"] = df[f"raw{hh}"] / (df["atm_iv_30d"] * np.sqrt(hh / 252))
    base = df["in_universe"] & ~df["ern_excl"] & (df["dir"] != 0)
    arms = {
        "F1": base & df["fire"],
        "F2": base & df["fire"] & (((df["dir"] > 0) & df["stack_bull"]) | ((df["dir"] < 0) & df["stack_bear"])),
        "F3": base & df["fire"] & (df["sqz_len_at_fire"] >= 6),
        "ctl_universe": base,
        "ctl_sqz_on_nofire": base & (df["sqz_len"] >= MIN_SQZ) & ~df["fire"],
        "ctl_F1_vs_stack": base & df["fire"] & (((df["dir"] > 0) & df["stack_bear"]) | ((df["dir"] < 0) & df["stack_bull"])),
    }
    rows = []
    for name, flag in arms.items():
        sel = lockout(df, flag) if name.startswith("F") else flag
        for side, s in [("all", df[sel]), ("bull", df[sel & (df["dir"] > 0)]), ("bear", df[sel & (df["dir"] < 0)])]:
            if len(s) == 0:
                continue
            r = {"arm": name, "side": side, "n": len(s), "tickers": s["ticker"].nunique()}
            for hh in HS:
                a = s.dropna(subset=[f"adj{hh}"])
                daily = a.groupby("trade_date")[f"adj{hh}"].median()
                lo, hi = bboot(daily.values, hh)
                yrs = a.groupby("year")[f"adj{hh}"].median()
                r[f"adj{hh}_med_bp"] = 1e4 * a[f"adj{hh}"].median()
                r[f"adj{hh}_ci_bp"] = f"[{1e4*lo:+.0f},{1e4*hi:+.0f}]"
                r[f"adj{hh}_yrs+"] = f"{int((yrs > 0).sum())}/{len(yrs)}"
                r[f"raw{hh}_med_bp"] = 1e4 * a[f"raw{hh}"].median()
                r[f"em{hh}_med"] = a[f"em{hh}"].median()
            t = s.dropna(subset=["tb"]) if name.startswith("F") else s[s["fire"]].dropna(subset=["tb"])
            if len(t):
                r["tb_up"] = (t["tb"] > 0).mean(); r["tb_dn"] = (t["tb"] < 0).mean(); r["tb_time"] = (t["tb"] == 0).mean()
                # expectancy in ATR: +1.5 / -1.0 / time exit at raw 10-day return in ATR (approx: ret10*open/atr)
                time_pay = (t["raw10"] * t["open"] / t["atr14"]).where(t["tb"] == 0, 0.0)
                r["tb_exp_atr"] = float((TB_UP * (t["tb"] > 0) - TB_DN * (t["tb"] < 0) + time_pay).mean())
            rows.append(r)
    res = pd.DataFrame(rows)
    pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40)
    print(f"== S1b fire — block={block} {d0}..{d1}")
    cols = ["arm", "side", "n", "tickers", "adj10_med_bp", "adj10_ci_bp", "adj10_yrs+", "adj20_med_bp", "adj20_ci_bp", "adj20_yrs+",
            "adj5_med_bp", "raw10_med_bp", "em10_med", "tb_up", "tb_dn", "tb_time", "tb_exp_atr"]
    print(res[[c for c in cols if c in res.columns]].to_string(index=False, float_format=lambda v: f"{v:.3f}"))
    out = events_path.parent / f"s1b_results_{block}.csv"; res.to_csv(out, index=False); print("written", out)


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--panel", type=Path, required=True); b.add_argument("--rank", type=Path, required=True); b.add_argument("--out", type=Path, required=True)
    a = sub.add_parser("analyze"); a.add_argument("--events", type=Path, required=True); a.add_argument("--block", choices=BLOCKS, default="train"); a.add_argument("--i-have-frozen-variants", action="store_true")
    ns = ap.parse_args()
    build(ns.panel, ns.rank, ns.out) if ns.cmd == "build" else analyze(ns.events, ns.block, ns.i_have_frozen_variants)
