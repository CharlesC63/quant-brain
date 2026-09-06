"""S1b-v2 — the squeeze fire AS TAUGHT: Squeeze Ultra tier -> 0 (green dot) after >= 3 in-squeeze bars of ANY tier.
Pre-registration: ../HYPOTHESIS.md (2026-09-04). Event encoding implements indicators/squeeze-ultra.md s3 verbatim (L=21).
Everything downstream of the event (universe, earnings proxy, lockout, outcomes, bootstrap) is identical to S1b.

    python s1b2_fire.py test-spec
    python s1b2_fire.py build   --panel P --rank R --out E [--end-cut 60 --sample 100 --seed 7]
    python s1b2_fire.py rates   --events E
    python s1b2_fire.py truncate-test --panel P --rank R --events E
    python s1b2_fire.py analyze --events E --block train|valid|holdout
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
L = 21               # Squeeze Ultra daily length (spec s2: 13 intraday, 21 daily+)
KC_K = (1.0, 1.5, 2.0)
BB_N = 2.0           # Bollinger multiplier (spec s3: 2.0); exposed as a constant 2026-09-06 for S10, default unchanged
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
    # ---- Squeeze Ultra bands, spec s3 verbatim (EMA-basis Bollinger; SMA-basis Keltner, EMA-smoothed TR) ----
    ema = c.ewm(span=L, adjust=False).mean()
    bb_up = ema + BB_N * c.rolling(L).std(ddof=0)         # population sigma: logged choice (HYPOTHESIS s2)
    shift = tr.ewm(span=L, adjust=False).mean()
    sma = c.rolling(L).mean()
    d10, d15, d20 = (bb_up - (sma + k * shift) for k in KC_K)
    tier = pd.Series(np.select([d10 <= 0, d15 <= 0, d20 <= 0], [3, 2, 1], default=0), index=g.index).astype("int8")
    tier[bb_up.isna() | shift.isna() | sma.isna()] = -1   # warm-up: undefined, never an event
    g["tier"] = tier
    on = tier >= 1                                     # OPERATOR RULING 2026-09-04: black dot is in squeeze
    grp = (~on).cumsum()
    g["sqz_len"] = on.groupby(grp).cumsum().where(on, 0)
    prev_len = g["sqz_len"].shift(1).fillna(0)
    prev_tier = tier.shift(1).fillna(-1)
    g["fire"] = (tier == 0) & (prev_tier >= 1) & (prev_len >= MIN_SQZ)
    g["downgrade_rb"] = (tier == 1) & (prev_tier >= 2)   # the event S1b actually tested (red/orange -> black): control
    g["sqz_len_at_fire"] = prev_len.where(g["fire"], np.nan)
    g["tier_from"] = prev_tier.where(g["fire"], np.nan)
    run_id = grp.where(on)
    g["tier_max"] = tier.astype(float).where(on).groupby(run_id).cummax().shift(1).where(g["fire"], np.nan)
    g["n_red"] = (tier >= 2).astype(int).where(on).groupby(run_id).cumsum().shift(1).where(g["fire"], np.nan)
    # TTM momentum, spec s3 (EMA basis, length L)
    don_mid = (h.rolling(L).max() + l.rolling(L).min()) / 2
    delta = c - (don_mid + ema) / 2
    g["mom"] = _linreg_last(delta, L)
    g["mom_atr"] = g["mom"] / g["atr14"]
    # stack, spec s3 (bear side carries the close <= SMA50 test)
    e8, e13, e21 = (c.ewm(span=s, adjust=False).mean() for s in (8, 13, 21))
    sma50 = c.rolling(50).mean()
    g["stack_bull"] = (e8 > e13) & (e13 > e21) & (e13 > e13.shift(1)) & (e21 > e21.shift(1))
    g["stack_bear"] = (e8 < e13) & (e13 < e21) & (c <= sma50) & (e13 < e13.shift(1)) & (e21 < e21.shift(1))
    ib = ((tier == 2) & g["stack_bull"]).astype(float).where(on).groupby(run_id).cummax().shift(1).fillna(0) > 0
    ibr = ((tier == 2) & g["stack_bear"]).astype(float).where(on).groupby(run_id).cummax().shift(1).fillna(0) > 0
    g["ideal_in_run"] = g["fire"] & (((g["mom"] > 0) & ib) | ((g["mom"] < 0) & ibr))
    g["bbkc"] = d15   # schema compatibility only: Delta_1.5 in price units, NOT S1b's ratio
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


def build(panel_path: Path, rank_path: Path, out_path: Path, end_cut: int = 0, sample: int = 0, seed: int = 7) -> None:
    need = ["ticker", "trade_date", "open", "high", "low", "close", "volume", "hv_20d", "hv_60d", "atm_iv_30d",
            "iv_pctile_1y", "term_slope_30_90", "implied_event_move", "event_kink_days"]
    panel = pd.read_parquet(panel_path, columns=need)
    panel["trade_date"] = pd.to_datetime(panel["trade_date"])
    if sample:
        rng = np.random.default_rng(seed)
        keep_t = rng.choice(np.sort(panel["ticker"].unique()), size=sample, replace=False)
        panel = panel[panel["ticker"].isin(keep_t)]
    if end_cut:   # truncation look-ahead test: drop the last `end_cut` trading days of INPUT data
        days = np.sort(panel["trade_date"].unique())
        panel = panel[panel["trade_date"] <= days[-end_cut - 1]]
    keep = ["ticker", "trade_date", "open", "close", "atr14", "bbkc", "tier", "sqz_len", "fire", "downgrade_rb", "sqz_len_at_fire", "tier_from", "tier_max", "n_red", "ideal_in_run", "mom", "mom_atr",
            "stack_bull", "stack_bear", "dvol21", "hv_ratio", "atm_iv_30d", "iv_pctile_1y", "term_slope_30_90",
            "implied_event_move", "event_kink_days", "mfe_up", "mae_up", "tb"] + [f"ret{h}" for h in HS]
    parts = []
    for i, (_, g) in enumerate(panel.groupby("ticker", sort=False)):
        f = per_ticker(g)[keep]
        num = f.columns.difference(["ticker", "trade_date", "fire", "downgrade_rb", "ideal_in_run", "stack_bull", "stack_bear", "tier"])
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


def cboot(s: pd.DataFrame, col: str, unit: str, n_boot: int = 1000, seed: int = 7):
    """Cluster bootstrap of the pooled median: resample clusters (entry-date / ISO-week / month) with replacement."""
    d = s["trade_date"]
    key = {"day": d.dt.strftime("%Y-%m-%d"), "week": d.dt.strftime("%G-W%V"), "month": d.dt.strftime("%Y-%m")}[unit]
    groups = [v.values for _, v in s[col].groupby(key.values)]
    if len(groups) < 10:
        return (np.nan, np.nan)
    rng = np.random.default_rng(seed); out = np.empty(n_boot); G = len(groups)
    for k in range(n_boot):
        pick = rng.integers(0, G, size=G)
        out[k] = np.nanmedian(np.concatenate([groups[i] for i in pick]))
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
        "F3": base & df["fire"] & df["ideal_in_run"],
        "ctl_universe": base,
        "ctl_sqz_on_nofire": base & (df["sqz_len"] >= MIN_SQZ) & ~df["fire"],
        "ctl_S1b_downgrade": base & df["downgrade_rb"],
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
                if hh == 10:   # HORIZON_AND_FEASIBILITY rule: three clustering units side by side
                    for unit in ("day", "week", "month"):
                        clo, chi = cboot(a, "adj10", unit)
                        r[f"adj10_ci_{unit}"] = f"[{1e4*clo:+.0f},{1e4*chi:+.0f}]"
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
    print(f"== S1b-v2 taught fire — block={block} {d0}..{d1}")
    cols = ["arm", "side", "n", "tickers", "adj10_med_bp", "adj10_ci_bp", "adj10_ci_day", "adj10_ci_week", "adj10_ci_month", "adj10_yrs+", "adj20_med_bp", "adj20_ci_bp", "adj20_yrs+",
            "adj5_med_bp", "raw10_med_bp", "em10_med", "tb_up", "tb_dn", "tb_time", "tb_exp_atr"]
    print(res[[c for c in cols if c in res.columns]].to_string(index=False, float_format=lambda v: f"{v:.3f}"))
    out = events_path.parent / f"s1b2_results_{block}.csv"; res.to_csv(out, index=False); print("written", out)


def test_spec() -> None:
    """Conformance gate 1 (HYPOTHESIS s2b): the tier classifier and fire rule against indicators/squeeze-ultra.md s3."""
    rng = np.random.default_rng(0); n = 400
    # regime-switch synthetic prices: quiet -> noisy -> quiet -> noisy, so bands cross every tier boundary
    vol = np.where((np.arange(n) // 60) % 2 == 0, 0.002, 0.03)
    c = 100 * np.exp(np.cumsum(rng.normal(0, vol)))
    g = pd.DataFrame({"trade_date": pd.date_range("2020-01-01", periods=n, freq="B"), "open": c, "high": c * (1 + vol), "low": c * (1 - vol), "close": c,
                      "volume": 1e6, "hv_20d": 0.2, "hv_60d": 0.2, "atm_iv_30d": 0.2, "iv_pctile_1y": 0.5, "term_slope_30_90": 0, "implied_event_move": 0, "event_kink_days": 999})
    r = per_ticker(g)
    # recompute the deltas independently and check the tier table
    ema = g["close"].ewm(span=L, adjust=False).mean(); bb = ema + 2 * g["close"].rolling(L).std(ddof=0)
    pc = g["close"].shift(1); tr = pd.concat([g["high"] - g["low"], (g["high"] - pc).abs(), (g["low"] - pc).abs()], axis=1).max(axis=1)
    sh = tr.ewm(span=L, adjust=False).mean(); sma = g["close"].rolling(L).mean()
    d = {k: bb - (sma + k * sh) for k in KC_K}
    ok = r["tier"] >= 0
    assert ((r["tier"] == 3) == (d[1.0] <= 0))[ok].all(), "tier 3 != Delta_1.0 <= 0"
    assert ((r["tier"] >= 2) == (d[1.5] <= 0))[ok].all(), "tier>=2 != Delta_1.5 <= 0"
    assert ((r["tier"] >= 1) == (d[2.0] <= 0))[ok].all(), "tier>=1 != Delta_2.0 <= 0"
    t3 = r["tier"] == 3
    assert (d[1.5][t3] <= 0).all() and (d[2.0][t3] <= 0).all(), "nesting 3 => 2 => 1 violated"
    f = r["fire"]; pt = r["tier"].shift(1)
    assert (r.loc[f, "tier"] == 0).all(), "fire must land on tier 0"
    assert (pt[f] >= 1).all(), "fire must come from a squeeze tier"
    assert (r["sqz_len"].shift(1)[f] >= MIN_SQZ).all(), "fire needs >= MIN_SQZ in-squeeze bars"
    rb = (r["tier"] == 1) & (pt >= 2)
    assert not (rb & f).any(), "a red->black downgrade must NOT be a fire (this was S1b's error)"
    assert (r["downgrade_rb"] == rb).all()
    # a black-only run (never red) that releases IS a fire under the operator ruling
    print(f"test-spec OK: bars={n} tiers={r['tier'].value_counts().sort_index().to_dict()} fires={int(f.sum())} "
          f"fires_from_black_only_runs={int((r['tier_max'][f] == 1).sum())} downgrades_rb={int(rb.sum())}")


def rates(events_path: Path) -> None:
    """Conformance gate 2 (HYPOTHESIS s2b): fires per name-year, overall / by tier_from / by block; plus the taught-chart comparison slots."""
    df = pd.read_parquet(events_path, columns=["ticker", "trade_date", "fire", "downgrade_rb", "tier_from", "tier_max", "in_universe", "ern_excl", "dir", "tier"])
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    ex = df[df["tier"] >= 0].groupby("ticker").size().sum() / 252.0
    print(f"exposure (defined bars) {ex:,.0f} name-years, {df['ticker'].nunique()} names")
    print(f"tier shares: {df.loc[df['tier']>=0,'tier'].value_counts(normalize=True).sort_index().round(3).to_dict()}")
    f = df[df["fire"]]
    print(f"FIRES {len(f):,}  = {len(f)/ex:.2f} per name-year   |  S1b-style red->black downgrades {int(df['downgrade_rb'].sum()):,} = {df['downgrade_rb'].sum()/ex:.2f}")
    print("by tier_from:", f["tier_from"].value_counts().sort_index().to_dict(), " by tier_max:", f["tier_max"].value_counts().sort_index().to_dict())
    for lo, hi, lbl in [(*BLOCKS["train"], "train"), (*BLOCKS["valid"], "valid"), (*BLOCKS["holdout"], "holdout")]:
        m = (df["trade_date"] >= lo) & (df["trade_date"] <= hi); s = df[m]
        exb = s[s["tier"] >= 0].groupby("ticker").size().sum() / 252.0
        f1 = s["fire"] & s["in_universe"] & ~s["ern_excl"] & (s["dir"] != 0)
        print(f"  {lbl:8s} fires={int(s['fire'].sum()):>7,} ({s['fire'].sum()/exb:4.2f}/ny)  F1 pre-lockout={int(f1.sum()):>6,}")
    print("OPERATOR GATE (pending): count green-dot fires on 5 named tickers over one calendar year on the live ToS daily chart; compare with:")
    for tk in ["SPY", "QQQ", "AAPL", "TSLA", "NVDA"]:
        s = f[(f["ticker"] == tk) & (f["trade_date"].dt.year == 2025)]
        print(f"   {tk} 2025: {len(s)} fires  " + ", ".join(s["trade_date"].dt.strftime("%m-%d")))


def truncate_test(panel_path: Path, rank_path: Path, events_path: Path, sample: int = 100, cut: int = 60) -> None:
    """Conformance gate 3 / template (l): rebuild on data ending `cut` days earlier; surviving fire rows must be identical."""
    tmp = events_path.parent / "_trunc_events.parquet"
    build(panel_path, rank_path, tmp, end_cut=cut, sample=sample)
    a = pd.read_parquet(events_path, columns=["ticker", "trade_date", "fire", "tier", "mom"]); b = pd.read_parquet(tmp, columns=["ticker", "trade_date", "fire", "tier", "mom"])
    a["trade_date"] = pd.to_datetime(a["trade_date"]); b["trade_date"] = pd.to_datetime(b["trade_date"])
    a = a[a["ticker"].isin(b["ticker"].unique()) & (a["trade_date"] <= b["trade_date"].max())]
    m = a.merge(b, on=["ticker", "trade_date"], suffixes=("_full", "_cut"))
    bad = m[(m["fire_full"] != m["fire_cut"]) | (m["tier_full"] != m["tier_cut"]) | ((m["mom_full"] - m["mom_cut"]).abs() > 1e-6)]
    print(f"truncate-test: {len(m):,} overlapping bars on {m['ticker'].nunique()} tickers; mismatches={len(bad)}  -> {'PASS' if len(bad)==0 else 'FAIL'}")
    if len(bad): print(bad.head(20).to_string())
    tmp.unlink(missing_ok=True)


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--panel", type=Path, required=True); b.add_argument("--rank", type=Path, required=True); b.add_argument("--out", type=Path, required=True)
    b.add_argument("--end-cut", type=int, default=0); b.add_argument("--sample", type=int, default=0); b.add_argument("--seed", type=int, default=7)
    sub.add_parser("test-spec")
    r = sub.add_parser("rates"); r.add_argument("--events", type=Path, required=True)
    tt = sub.add_parser("truncate-test"); tt.add_argument("--panel", type=Path, required=True); tt.add_argument("--rank", type=Path, required=True); tt.add_argument("--events", type=Path, required=True)
    a = sub.add_parser("analyze"); a.add_argument("--events", type=Path, required=True); a.add_argument("--block", choices=BLOCKS, default="train"); a.add_argument("--i-have-frozen-variants", action="store_true")
    ns = ap.parse_args()
    if ns.cmd == "build": build(ns.panel, ns.rank, ns.out, ns.end_cut, ns.sample, ns.seed)
    elif ns.cmd == "test-spec": test_spec()
    elif ns.cmd == "rates": rates(ns.events)
    elif ns.cmd == "truncate-test": truncate_test(ns.panel, ns.rank, ns.events)
    else: analyze(ns.events, ns.block, ns.i_have_frozen_variants)
