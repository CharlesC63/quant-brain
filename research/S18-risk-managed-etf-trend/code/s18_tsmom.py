"""S18 — risk-managed time-series momentum on the 19-ETF set (HYPOTHESIS s2). At the last trading day of each month, per ETF: the
sign of the 252-bar return (Moskowitz-Ooi-Pedersen 2012), scaled to a 10 % annualized volatility target by the trailing 60-bar realized
volatility, capped at 2x per asset; positions filled at the next trading day's open and held to the following month's first open; the
book is the equal average of the 19 positions. Benchmarks with the same construction and months: B1 vol-scaled long-only (no sign),
B2 unscaled sign (S14's T8 object), B3 equal-weight buy-and-hold. Costs 0 / 0.5 / 1.0 bp per side on the turnover |dw|. Statistics
on the monthly series: iid and 3-month-block bootstraps of the mean, annualized Sharpe, paired Sharpe differences, years, drawdown.
Commands: test-spec | rates | truncate-test | run --block train|valid|pooled --i-have-a-ledger-row. Holdout refused."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import skew, kurtosis
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "research/S12-early-squeeze-entry/code")); import s12_exits as X
ETFS = ["SPY", "QQQ", "IWM", "TLT", "IEF", "UUP", "HYG", "GLD", "XLF", "XLK", "XLE", "XLU", "XLP", "XLY", "XLV", "XLI", "XLB", "RSP", "DIA"]
CORE8 = ["SPY", "QQQ", "IWM", "TLT", "IEF", "UUP", "HYG", "GLD"]
LOOKBACK = 252; VOL_WIN = 60; SIGMA_T = 0.10; W_CAP = 2.0; RUNGS = (0.0, 0.5, 1.0); HEADLINE = 0.5; EMBARGO = 20
BLOCKS = {**X.BLOCKS, "pooled": (X.BLOCKS["train"][0], X.BLOCKS["valid"][1])}

def load(features: Path) -> pd.DataFrame:
    f = pd.read_parquet(features, columns=["ticker", "trade_date", "open", "close", "adj_factor"], filters=[("ticker", "in", ETFS)])
    f["trade_date"] = pd.to_datetime(f.trade_date); return f.sort_values(["ticker", "trade_date"]).reset_index(drop=True)

def panel(f: pd.DataFrame) -> dict:
    """Wide frames on the common trading calendar: open, close; per-ETF r252 (simple) and sigma (annualized, 60-bar) known at each close."""
    o = f.pivot(index="trade_date", columns="ticker", values="open")[ETFS]; c = f.pivot(index="trade_date", columns="ticker", values="close")[ETFS]
    lr = np.log(c / c.shift(1)); r252 = c / c.shift(LOOKBACK) - 1; sig = lr.rolling(VOL_WIN, min_periods=VOL_WIN).std(ddof=1) * np.sqrt(252.0)
    cal = pd.Series(o.index); mend = cal[cal.dt.to_period("M") != cal.dt.to_period("M").shift(-1)].values   # last trading day of each month
    mfirst = cal[cal.dt.to_period("M") != cal.dt.to_period("M").shift(1)].values                            # first trading day of each month
    return {"open": o, "close": c, "r252": r252, "sigma": sig, "mend": mend, "mfirst": mfirst}

def weights(P: dict, kind: str) -> pd.DataFrame:
    """Rows = month-end signal dates; columns = ETFs. kind: 'tsmom' (sign x vol-scale), 'B1' (vol-scale, long), 'B2' (sign), 'B3' (1)."""
    r = P["r252"].loc[P["mend"]]; s = P["sigma"].loc[P["mend"]]; sign = np.sign(r).where(r.notna(), 0.0); scale = (SIGMA_T / s).clip(upper=W_CAP).where(s.notna(), 0.0)
    if kind == "tsmom": w = sign * scale
    elif kind == "B1": w = scale
    elif kind == "B2": w = sign
    elif kind == "B3": w = pd.DataFrame(1.0, index=r.index, columns=r.columns)
    else: raise ValueError(kind)
    return w.fillna(0.0)

def monthly(P: dict, w: pd.DataFrame, block: str, rung: float) -> pd.DataFrame:
    """One row per held month: entry = the first open after the signal month-end, exit = the next month's first open; net of |dw| x rung."""
    lo, hi = BLOCKS[block]; o = P["open"]; mf = pd.DatetimeIndex(P["mfirst"]); rows = []; prev = pd.Series(0.0, index=ETFS)
    for d in w.index:
        nxt = mf[mf > d]
        if len(nxt) < 2: break
        e0, e1 = nxt[0], nxt[1]
        if not (pd.Timestamp(lo) <= e0 <= pd.Timestamp(hi)): prev = w.loc[d] if e0 < pd.Timestamp(lo) else prev; continue
        if block == "valid" and e0 <= pd.Timestamp(X.BLOCKS["train"][1]) + pd.Timedelta(days=int(EMBARGO * 1.5)): prev = w.loc[d]; continue   # embargo ~20 bars
        wi = w.loc[d]
        if float(wi.abs().sum()) == 0.0: prev = wi; continue   # no position (no full lookback yet): the month is not held and not counted
        ret = (o.loc[e1] / o.loc[e0] - 1.0)   # simple return per asset over the held month
        gross = float((wi * ret).mean()); turn = float((wi - prev).abs().mean()); net = gross - turn * rung / 1e4
        rows.append({"signal": d, "entry": e0, "exit": e1, "gross": gross, "turnover": turn, "net": net, "gross_lev": float(wi.abs().mean()), **{f"c_{t}": float(wi[t] * ret[t]) / len(ETFS) for t in ETFS}})
        prev = wi
    return pd.DataFrame(rows)

def ann_sr(x: np.ndarray) -> float: return float(x.mean() / max(x.std(ddof=1), 1e-12) * np.sqrt(12.0))
def max_dd(x: np.ndarray) -> float:
    c = np.cumsum(np.log1p(x)); return float((c - np.maximum.accumulate(c)).min())

def boot_mean(x: np.ndarray, block: int = 1, n_boot: int = 5000, seed: int = 7):
    rng = np.random.default_rng(seed); n = len(x); vals = np.empty(n_boot)
    for b in range(n_boot):
        if block == 1: idx = rng.integers(0, n, size=n)
        else:
            starts = rng.integers(0, n, size=int(np.ceil(n / block))); idx = np.concatenate([np.arange(s, s + block) % n for s in starts])[:n]
        vals[b] = x[idx].mean()
    lo, hi = np.percentile(vals, [2.5, 97.5]); p = 2 * min((vals <= 0).mean(), (vals >= 0).mean()); return float(lo), float(hi), float(p)

def boot_sr_diff(a: np.ndarray, b: np.ndarray, n_boot: int = 5000, seed: int = 7):
    rng = np.random.default_rng(seed); n = len(a); vals = np.empty(n_boot)
    for k in range(n_boot):
        idx = rng.integers(0, n, size=n); vals[k] = ann_sr(a[idx]) - ann_sr(b[idx])
    lo, hi = np.percentile(vals, [2.5, 97.5]); p = 2 * min((vals <= 0).mean(), (vals >= 0).mean()); return float(lo), float(hi), float(p)

def stats(m: pd.DataFrame, col: str = "net") -> dict:
    x = m[col].values; yrs = m.groupby(pd.to_datetime(m.entry).dt.year)[col].sum(); ci = boot_mean(x); ci3 = boot_mean(x, block=3)
    return {"n_months": int(len(x)), "mean_bp": float(x.mean() * 1e4), "sd_bp": float(x.std(ddof=1) * 1e4), "sr_ann": ann_sr(x), "ci_iid_bp": [ci[0] * 1e4, ci[1] * 1e4], "p_iid": ci[2], "ci_block3_bp": [ci3[0] * 1e4, ci3[1] * 1e4], "p_block3": ci3[2],
            "excl0_both": bool(ci[0] > 0 and ci3[0] > 0), "years_pos": f"{int((yrs > 0).sum())}/{len(yrs)}", "years_pos_share": float((yrs > 0).mean()), "years": {int(k): float(v) for k, v in yrs.items()},
            "max_dd": max_dd(x), "hit": float((x > 0).mean()), "skew": float(skew(x)), "kurt": float(kurtosis(x, fisher=False)), "total": float(np.expm1(np.log1p(x).sum())), "gross_lev": float(m.gross_lev.mean()), "turnover": float(m.turnover.mean())}

def run(features: Path, block: str, out_dir: Path, rung: float) -> dict:
    P = panel(load(features)); res = {"block": block, "rung_bp": rung, "params": {"lookback": LOOKBACK, "vol_win": VOL_WIN, "sigma_t": SIGMA_T, "w_cap": W_CAP}}
    W = {k: weights(P, k) for k in ("tsmom", "B1", "B2", "B3")}; M = {k: monthly(P, W[k], block, rung) for k in W}
    res["tsmom"] = {str(r): stats(monthly(P, W["tsmom"], block, r)) for r in RUNGS}; head = res["tsmom"][str(rung)]
    res["benchmarks"] = {k: stats(M[k]) for k in ("B1", "B2", "B3")}
    res["sr_diff"] = {k: dict(zip(("lo", "hi", "p"), boot_sr_diff(M["tsmom"].net.values, M[k].net.values))) | {"point": head["sr_ann"] - res["benchmarks"][k]["sr_ann"]} for k in ("B1", "B2", "B3")}
    contrib = {t: float(M["tsmom"][f"c_{t}"].sum() * 1e4) for t in ETFS}; res["contrib_bp_total"] = contrib
    core = M["tsmom"][[f"c_{t}" for t in CORE8]].sum(axis=1) * len(ETFS) / len(CORE8); mc = M["tsmom"].copy(); mc["net"] = core - mc.turnover * rung / 1e4; res["core8_descriptive"] = stats(mc)
    yrs_needed = {"train": 0.7, "valid": 2 / 3 - 1e-9, "pooled": 0.7}[block]
    res["h1"] = {"mean_pos": head["mean_bp"] > 0, "excl0_both": head["excl0_both"], "sr_ge_0.5": head["sr_ann"] >= 0.5, "years": head["years_pos_share"] >= yrs_needed}
    res["h1"]["pass"] = all(res["h1"].values()); res["verdict"] = f"H1 {'holds' if res['h1']['pass'] else 'fails'} on {block}: mean {head['mean_bp']:+.1f} bp/month, SR {head['sr_ann']:.2f}, iid CI {[round(v, 1) for v in head['ci_iid_bp']]}, years {head['years_pos']}; vs B1 {res['sr_diff']['B1']['point']:+.2f} [{res['sr_diff']['B1']['lo']:+.2f}, {res['sr_diff']['B1']['hi']:+.2f}]"
    out_dir.mkdir(parents=True, exist_ok=True); stem = f"s18_{block}"; M["tsmom"].to_csv(out_dir / f"{stem}_months.csv", index=False); (out_dir / f"{stem}.json").write_text(json.dumps(res, indent=1, default=float))
    print(res["verdict"]); print("benchmarks SR:", {k: round(v["sr_ann"], 3) for k, v in res["benchmarks"].items()}, "| DD tsmom", round(head["max_dd"], 3), "B1", round(res["benchmarks"]["B1"]["max_dd"], 3), "B3", round(res["benchmarks"]["B3"]["max_dd"], 3)); return res

def rates(features: Path, block: str) -> None:
    P = panel(load(features)); w = weights(P, "tsmom"); m = monthly(P, w, block, HEADLINE)
    print(f"{block}: held months {len(m)} ({m.entry.min().date()} → {m.exit.max().date()}); first signal with a full 252-bar lookback {w.index[(w != 0).any(axis=1)].min().date()}; mean |w| per asset {m.gross_lev.mean():.2f}; mean turnover {m.turnover.mean():.3f}; long share {(w.loc[m.signal] > 0).values.mean():.2f}")
    print("years:", m.groupby(pd.to_datetime(m.entry).dt.year).size().to_dict())

def truncate_test(features: Path) -> None:
    f = load(features); cut = f.trade_date.sort_values().unique()[-60]; a = weights(panel(f), "tsmom"); b = weights(panel(f[f.trade_date < cut]), "tsmom")
    a = a[a.index < cut - pd.Timedelta(days=40)]; b = b[b.index < cut - pd.Timedelta(days=40)]; ok = a.shape == b.shape and np.allclose(a.values, b.values); print("truncate-test", "PASS" if ok else "FAIL", a.shape, b.shape); sys.exit(0 if ok else 1)

def test_spec() -> None:
    n = 700; d = pd.date_range("2016-07-01", periods=n, freq="B"); rng = np.random.default_rng(3); chk = 0
    def mk(tk, drift, vol):
        c = 100 * np.exp(np.cumsum(rng.normal(drift, vol, n))); return pd.DataFrame({"ticker": tk, "trade_date": d, "open": c, "close": c, "adj_factor": 1.0})
    frames = [mk("SPY", 0.001, 0.01), mk("TLT", -0.001, 0.01), mk("GLD", 0.0, 0.02)] + [mk(t, 0.0003, 0.01) for t in ETFS if t not in ("SPY", "TLT", "GLD")]
    P = panel(pd.concat(frames, ignore_index=True)); w = weights(P, "tsmom"); last = w.index[-1]
    # 1. signs: the up-drifting asset is long, the down-drifting short
    assert w.loc[last, "SPY"] > 0 and w.loc[last, "TLT"] < 0; chk += 1
    # 2. NEGATIVE: before 252 bars exist there is no position
    early = w.index[w.index < d[LOOKBACK]]; assert (w.loc[early].abs().sum(axis=1) == 0).all(), "NEGATIVE: no position without a 252-bar lookback"; chk += 1
    # 3. vol scaling: the 2x-vol asset carries about half the weight of a 1x-vol asset; the cap binds when vol is tiny
    assert 0.35 < abs(w.loc[last, "GLD"]) / abs(w.loc[last, "SPY"]) < 0.65, abs(w.loc[last, "GLD"]) / abs(w.loc[last, "SPY"]); chk += 1
    P2 = dict(P); P2["sigma"] = P["sigma"] * 0.0 + 0.01; w2 = weights(P2, "tsmom"); assert (w2.loc[last].abs() == W_CAP).all(); chk += 1
    # 4. NEGATIVE: signal rows are month-ends only
    assert all(pd.Timestamp(x) in set(P["mend"]) for x in w.index) and len(w) == len(P["mend"]), "NEGATIVE: signals only at month-ends"; chk += 1
    # 5. monthly return and cost arithmetic on the last two held months (train block covers the synthetic span)
    m = monthly(P, w, "train", 0.5); i = len(m) - 1; sig = m.signal[i]; e0, e1 = m.entry[i], m.exit[i]; wi = w.loc[sig]; ret = P["open"].loc[e1] / P["open"].loc[e0] - 1
    assert abs(m.gross[i] - (wi * ret).mean()) < 1e-12 and abs(m.net[i] - (m.gross[i] - m.turnover[i] * 0.5 / 1e4)) < 1e-15; chk += 1
    prevw = w.loc[m.signal[i - 1]]; assert abs(m.turnover[i] - (wi - prevw).abs().mean()) < 1e-12; chk += 1
    # 6. benchmarks: B1 has no short, B2 has unit weights, B3 is 1
    assert (weights(P, "B1") >= 0).all().all() and (weights(P, "B2").loc[last].abs() == 1).all() and (weights(P, "B3") == 1).all().all(); chk += 1
    # 7. NEGATIVE: a month whose exit lies beyond the data is not held
    assert m.exit.max() <= d[-1]; chk += 1
    print(f"test-spec OK: {chk} assertions (3 negative); no lake file opened")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True); sub.add_parser("test-spec")
    for name in ("rates", "run", "truncate-test"):
        r = sub.add_parser(name); r.add_argument("--features", type=Path, default=ROOT / "lake/features/features_daily.parquet"); r.add_argument("--block", default="train", choices=("train", "valid", "pooled", "holdout"))
        r.add_argument("--out-dir", type=Path, default=ROOT / "research/S18-risk-managed-etf-trend/out"); r.add_argument("--rung", type=float, default=HEADLINE); r.add_argument("--i-have-a-ledger-row", action="store_true")
    a = ap.parse_args()
    if a.cmd == "test-spec": test_spec(); sys.exit(0)
    if a.cmd == "truncate-test": truncate_test(a.features)
    if a.block == "holdout": sys.exit("refused: the holdout is opened once, by the operator, with its own ledger row")
    if a.cmd == "rates": rates(a.features, a.block); sys.exit(0)
    if not a.i_have_a_ledger_row: sys.exit("refused: write the ledger row first (--i-have-a-ledger-row)")
    sys.path.insert(0, str(ROOT)); from qb.ledger import require_row; require_row("S18-risk-managed-etf-trend", a.block)   # 2026-09-12: the row itself is checked, not the flag
    run(a.features, a.block, a.out_dir, a.rung)
