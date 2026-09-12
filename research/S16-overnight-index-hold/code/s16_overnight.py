"""S16 — the overnight index hold (HYPOTHESIS s2): long SPY / QQQ / IWM from every close to the next open, flat during the session.
A1 plain (one unit every night); A2 volatility-managed (Moreira-Muir 2017: weight w_t = min(c / sigma2_t, CAP) with sigma2_t the trailing
21-bar variance of close-to-close log returns known at the close, c set on train so the managed series has the plain series' standard
deviation, frozen for validation). Costs 0 / 0.5 / 1.0 bp per side (headline 0.5) times the notional traded. Benchmarks: buy-and-hold
(close-to-close) and the session (open-to-close) on the same days. SPY is the primary series; QQQ and IWM are reported beside it.
Commands: test-spec | rates | truncate-test | run --arm A1|A2 --block train|valid --i-have-a-ledger-row [--frozen-c C]. Holdout refused."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import norm, skew, kurtosis
from scipy.optimize import brentq
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "research/S12-early-squeeze-entry/code")); import s12_exits as X
ETFS = ["SPY", "QQQ", "IWM"]; PRIMARY = "SPY"; RUNGS = (0.0, 0.5, 1.0); HEADLINE = 0.5; WINDOW = 21; CAP = 1.5; EMBARGO = 20

def load(features: Path) -> pd.DataFrame:
    f = pd.read_parquet(features, columns=["ticker", "trade_date", "open", "close", "adj_factor"], filters=[("ticker", "in", ETFS)])
    f["trade_date"] = pd.to_datetime(f.trade_date); return f.sort_values(["ticker", "trade_date"]).reset_index(drop=True)

def series(f: pd.DataFrame) -> pd.DataFrame:
    """Per ETF and day t: r_on = log(open[t+1] / close[t]) (the position), r_id = log(close[t] / open[t]) (the session),
    r_cc = log(close[t] / close[t-1]) (buy-and-hold), sigma2 = variance of r_cc over the 21 bars ending at t (known at the close)."""
    g = f.groupby("ticker", sort=False); o = f.copy()
    o["next_open"] = g.open.shift(-1); o["r_on"] = np.log(o.next_open / o.close); o["r_id"] = np.log(o.close / o.open); o["r_cc"] = np.log(o.close / g.close.shift(1))
    o["sigma2"] = o.groupby("ticker").r_cc.rolling(WINDOW, min_periods=WINDOW).var(ddof=1).reset_index(level=0, drop=True)
    return o

def block_rows(s: pd.DataFrame, block: str) -> pd.DataFrame:
    lo, hi = X.BLOCKS[block]; r = s[(s.trade_date >= lo) & (s.trade_date <= hi) & s.r_on.notna()]
    if block == "valid":   # 20-bar embargo after the train block, as every study on this feature table
        cal = np.array(sorted(s.trade_date.unique())); k = np.searchsorted(cal, np.datetime64(pd.Timestamp(X.BLOCKS["train"][1]))); r = r[r.trade_date > cal[min(k + EMBARGO, len(cal) - 1)]]
    return r.reset_index(drop=True)

def weights(r: pd.DataFrame, c: float) -> np.ndarray:
    w = np.minimum(c / r.sigma2.values, CAP); return np.where(np.isfinite(w), w, 0.0)

def solve_c(r: pd.DataFrame) -> float:
    """c such that std(w * r_on) = std(r_on) on the block (Moreira-Muir's normalisation); w capped at CAP."""
    tgt = float(r.r_on.std(ddof=1)); fn = lambda c: float((weights(r, c) * r.r_on.values).std(ddof=1)) - tgt
    lo, hi = 1e-8, 1.0
    if fn(hi) < 0: return hi   # cap binds everywhere: the managed series cannot reach the target std
    return float(brentq(fn, lo, hi, xtol=1e-12))

def ann_sr(x: np.ndarray) -> float: return float(x.mean() / max(x.std(ddof=1), 1e-12) * np.sqrt(252.0))

def month_block_boot(fn, r: pd.DataFrame, n_boot: int = 2000, seed: int = 7):
    """Resample calendar months with replacement, recompute fn on the concatenated draw; percentile CI and two-sided p at zero."""
    mo = pd.to_datetime(r.trade_date).dt.strftime("%Y-%m").values; codes, uniq = pd.factorize(mo); groups = [np.where(codes == i)[0] for i in range(len(uniq))]
    rng = np.random.default_rng(seed); vals = np.empty(n_boot)
    for b in range(n_boot):
        pick = rng.integers(0, len(groups), size=len(groups)); idx = np.concatenate([groups[i] for i in pick]); vals[b] = fn(r.iloc[idx])
    lo, hi = np.percentile(vals, [2.5, 97.5]); p = 2 * min((vals <= 0).mean(), (vals >= 0).mean()); return float(lo), float(hi), float(p)

def max_dd(x: np.ndarray) -> float:
    c = np.cumsum(x); return float((c - np.maximum.accumulate(c)).min())

def evaluate(r: pd.DataFrame, w: np.ndarray, rung: float, label: str) -> dict:
    """Net per-night return of the (possibly weighted) overnight position; benchmarks on the same days."""
    net = w * r.r_on.values - 2 * (rung / 1e4) * np.abs(w); d = pd.to_datetime(r.trade_date); yrs = pd.Series(net).groupby(d.dt.year.values).mean()
    ci_m = X.cluster_ci(net, d.dt.strftime("%Y-%m").values); ci_w = X.cluster_ci(net, d.dt.strftime("%G-%V").values); ci_iid = X.cluster_ci(net, np.arange(len(net)))
    out = {"label": label, "n_nights": int(len(net)), "mean_bp": float(net.mean() * 1e4), "raw_mean_bp": float((w * r.r_on.values).mean() * 1e4), "sd_bp": float(net.std(ddof=1) * 1e4),
           "ci_month_bp": [ci_m[0] * 1e4, ci_m[1] * 1e4], "ci_week_bp": [ci_w[0] * 1e4, ci_w[1] * 1e4], "ci_iid_bp": [ci_iid[0] * 1e4, ci_iid[1] * 1e4], "p_month": ci_m[2], "p_week": ci_w[2],
           "t_month": float(net.mean() / max((ci_m[1] - ci_m[0]) / 3.92, 1e-12)), "excl0_month_week": bool(ci_m[0] > 0 and ci_w[0] > 0), "years_pos": f"{int((yrs > 0).sum())}/{len(yrs)}", "years_pos_share": float((yrs > 0).mean()),
           "sr_ann": ann_sr(net), "sr_per_night": float(net.mean() / max(net.std(ddof=1), 1e-12)), "skew": float(skew(net)), "kurt": float(kurtosis(net, fisher=False)), "max_dd": max_dd(net), "total_log": float(net.sum()),
           "mean_w": float(np.mean(w)), "max_w": float(np.max(w)), "share_capped": float(np.mean(w >= CAP - 1e-12)), "prom": X.prom(net), "hit": float((net > 0).mean())}
    return out

def benchmarks(r: pd.DataFrame) -> dict:
    cc = r.r_cc.values; idd = r.r_id.values; on = r.r_on.values
    return {"buy_hold": {"mean_bp": float(np.nanmean(cc) * 1e4), "sr_ann": ann_sr(cc[~np.isnan(cc)]), "max_dd": max_dd(np.nan_to_num(cc)), "total_log": float(np.nansum(cc))},
            "session": {"mean_bp": float(idd.mean() * 1e4), "sr_ann": ann_sr(idd), "total_log": float(idd.sum())}, "overnight_raw": {"mean_bp": float(on.mean() * 1e4), "sr_ann": ann_sr(on), "total_log": float(on.sum())},
            "var_share_overnight": float(on.var() / max(cc[~np.isnan(cc)].var(), 1e-18))}

def run(features: Path, arm: str, block: str, out_dir: Path, rung: float, frozen_c: dict | None, primary: str = PRIMARY) -> dict:
    s = series(load(features)); res = {"arm": arm, "block": block, "rung_bp": rung, "window": WINDOW, "cap": CAP, "primary": primary, "etfs": {}}
    for t in ETFS:
        r = block_rows(s[s.ticker == t], block); e = {"benchmarks": benchmarks(r)}
        if arm == "A1":
            w = np.ones(len(r)); e["rungs"] = {str(k): evaluate(r, w, k, "plain") for k in RUNGS}; head = e["rungs"][str(rung)]
            e["sr_diff_on_minus_bh"] = dict(zip(("lo", "hi", "p"), month_block_boot(lambda q: ann_sr(q.r_on.values - 2 * rung / 1e4) - ann_sr(np.nan_to_num(q.r_cc.values)), r)))
            e["sr_diff_on_minus_bh"]["point"] = head["sr_ann"] - e["benchmarks"]["buy_hold"]["sr_ann"]
            e["h1a"] = bool(head["mean_bp"] > 0 and head["excl0_month_week"] and head["years_pos_share"] >= 0.7 and head["t_month"] >= 3.0); e["h1b"] = bool(e["sr_diff_on_minus_bh"]["point"] > 0 and e["sr_diff_on_minus_bh"]["lo"] > 0)
            e["h1"] = bool(e["h1a"] and e["h1b"])
        else:
            if block == "train": c = solve_c(r)
            else:
                if frozen_c is None or t not in frozen_c: sys.exit("refused: validation needs the frozen train c per ETF (--frozen-c)")
                c = float(frozen_c[t])
            w = weights(r, c); wp = np.ones(len(r)); e["c"] = c; e["rungs"] = {str(k): evaluate(r, w, k, "vol-managed") for k in RUNGS}; e["plain_same_days"] = evaluate(r, wp, rung, "plain"); head = e["rungs"][str(rung)]
            def diff(q):
                wq = weights(q, c); return ann_sr(wq * q.r_on.values - 2 * rung / 1e4 * np.abs(wq)) - ann_sr(q.r_on.values - 2 * rung / 1e4)
            e["sr_diff_managed_minus_plain"] = dict(zip(("lo", "hi", "p"), month_block_boot(diff, r))); e["sr_diff_managed_minus_plain"]["point"] = head["sr_ann"] - e["plain_same_days"]["sr_ann"]
            net_m = w * r.r_on.values - 2 * rung / 1e4 * np.abs(w); net_p = r.r_on.values - 2 * rung / 1e4; beta = float(np.cov(net_m, net_p)[0, 1] / net_p.var(ddof=1)); alpha = float(net_m.mean() - beta * net_p.mean())
            def alpha_fn(q):
                wq = weights(q, c); m_ = wq * q.r_on.values - 2 * rung / 1e4 * np.abs(wq); p_ = q.r_on.values - 2 * rung / 1e4; b_ = np.cov(m_, p_)[0, 1] / p_.var(ddof=1); return (m_.mean() - b_ * p_.mean()) * 1e4
            e["mm_alpha"] = {"alpha_bp_per_night": alpha * 1e4, "beta": beta, **dict(zip(("lo", "hi", "p"), month_block_boot(alpha_fn, r)))}
            e["h2"] = bool(head["mean_bp"] > 0 and e["sr_diff_managed_minus_plain"]["point"] > 0 and e["sr_diff_managed_minus_plain"]["lo"] > 0)
        res["etfs"][t] = e; print(t, arm, block, json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in head.items() if k in ("n_nights", "mean_bp", "raw_mean_bp", "sr_ann", "years_pos", "t_month", "max_dd", "mean_w")}), "bh SR", round(e["benchmarks"]["buy_hold"]["sr_ann"], 3), "session bp", round(e["benchmarks"]["session"]["mean_bp"], 2), flush=True)
    p = res["etfs"][primary]; head = p["rungs"][str(rung)]
    # deflation. SPY primary (the registration): index-hold family N = 3 — S14's T10, A1, A2 on the same SPY quantity. Any other primary (Amendment 1: a
    # selection among the three ETFs after S16's train run): N = 3 with V from the THREE ETFs' per-night Sharpes at the headline — the selection null.
    if primary == PRIMARY: prior = [p["benchmarks"]["overnight_raw"]["sr_ann"] / np.sqrt(252.0)]; own = head["sr_per_night"]; srs = np.array(prior + [own] + ([res["etfs"][PRIMARY]["plain_same_days"]["sr_per_night"]] if arm == "A2" else []))
    else: own = head["sr_per_night"]; srs = np.array([res["etfs"][t]["rungs"][str(rung)]["sr_per_night"] for t in ETFS])
    N = 3; g = 0.5772156649; V = float(np.var(srs, ddof=1)); sr_star = np.sqrt(V) * ((1 - g) * norm.ppf(1 - 1 / N) + g * norm.ppf(1 - 1 / (N * np.e)))
    den = np.sqrt(max(1e-12, 1 - head["skew"] * own + (head["kurt"] - 1) / 4 * own ** 2)); n = head["n_nights"]
    res["dsr"] = {"family": "index hold", "N": N, "form": "registration (T10, A1, A2)" if primary == PRIMARY else "selection among the three ETFs (Amendment 1)", "trial_srs_per_night": srs.tolist(), "sr_star_per_night": float(sr_star), "dsr": float(norm.cdf((own - sr_star) * np.sqrt(n - 1) / den)), "psr0": float(norm.cdf(own * np.sqrt(n - 1) / den))}
    # DG-11 form of the gate (Amendment 1): mean > 0, month and week intervals excluding zero, >= 70 % of years (>= 2 of 3 on validation), no t floor; H1b / the Sharpe difference reported
    yrs_ok = head["years_pos_share"] >= (2 / 3 - 1e-9 if block == "valid" else 0.7); p["dg11_gate"] = bool(head["mean_bp"] > 0 and head["excl0_month_week"] and yrs_ok)
    res["verdict"] = (f"H1 {'holds' if p.get('h1') else 'fails'} on {primary} (H1a {p.get('h1a')}, H1b {p.get('h1b')})" if arm == "A1" else f"H2 {'holds' if p.get('h2') else 'fails'} on {primary}") + f"; DG-11 gate {'holds' if p['dg11_gate'] else 'fails'}; DSR {res['dsr']['dsr']:.3f} ({res['dsr']['form']})"
    if arm == "A2": res["frozen_c"] = {t: res["etfs"][t]["c"] for t in ETFS}
    out_dir.mkdir(parents=True, exist_ok=True); stem = f"s16_{arm}_{block}" + ("" if primary == PRIMARY else f"_{primary}"); (out_dir / f"{stem}.json").write_text(json.dumps(res, indent=1, default=float)); print(res["verdict"]); return res

def rates(features: Path, block: str) -> None:
    s = series(load(features))
    for t in ETFS:
        r = block_rows(s[s.ticker == t], block); print(f"{t}: {block} nights {len(r):,} ({r.trade_date.min().date()} → {r.trade_date.max().date()}), sigma2 available on {r.sigma2.notna().mean():.1%}; one position every night, long only")

def truncate_test(features: Path) -> None:
    s = series(load(features)); cut = s.trade_date.sort_values().unique()[-60]; s2 = series(load(features)[lambda d: d.trade_date < cut])
    a = s[(s.ticker == PRIMARY) & (s.trade_date < cut - pd.Timedelta(days=5))][["trade_date", "r_on", "sigma2"]].reset_index(drop=True); b = s2[(s2.ticker == PRIMARY) & (s2.trade_date < cut - pd.Timedelta(days=5))][["trade_date", "r_on", "sigma2"]].reset_index(drop=True)
    ok = len(a) == len(b) and np.allclose(a.r_on.fillna(-9).values, b.r_on.fillna(-9).values) and np.allclose(a.sigma2.fillna(-9).values, b.sigma2.fillna(-9).values); print("truncate-test", "PASS" if ok else "FAIL", len(a), len(b)); sys.exit(0 if ok else 1)

def test_spec() -> None:
    n = 300; d = pd.date_range("2016-07-01", periods=n, freq="B"); rng = np.random.default_rng(11); chk = 0
    c = 100 + np.cumsum(rng.normal(0, 0.5, n)); o = c + rng.normal(0, 0.3, n)
    f = pd.DataFrame({"ticker": "SPY", "trade_date": d, "open": o, "close": c, "adj_factor": 1.0}); s = series(f)
    # 1. the overnight return is log(next open / close); 2. NEGATIVE: the last day has no next open and carries no position
    assert abs(s.r_on[10] - np.log(o[11] / c[10])) < 1e-12 and abs(s.r_id[10] - np.log(c[10] / o[10])) < 1e-12; chk += 1
    assert np.isnan(s.r_on.iloc[-1]) and len(block_rows(s, "train")) == n - 1, "NEGATIVE: no position on the last bar"; chk += 1
    # 3. NEGATIVE: sigma2 needs 21 bars -> the first 21 rows carry no weight
    r = block_rows(s, "train"); w = weights(r, 1e-4); assert (w[:WINDOW] == 0).all() and (w[WINDOW:] > 0).all(), "NEGATIVE: no weight before 21 bars"; chk += 1
    # 4. the cap binds when variance is tiny
    r2 = r.copy(); r2["sigma2"] = 1e-12; assert (weights(r2, 1e-4) == CAP).all(); chk += 1
    # 5. c reproduces the plain series' std (or the cap binds everywhere)
    cc = solve_c(r); wm = weights(r, cc); assert abs((wm * r.r_on.values).std(ddof=1) - r.r_on.std(ddof=1)) < 1e-6 or (wm == CAP).all(); chk += 1
    # 6. cost: 0.5 bp per side x 2 legs x |w|
    e1 = evaluate(r, np.ones(len(r)), 0.5, "x"); e0 = evaluate(r, np.ones(len(r)), 0.0, "x"); assert abs((e0["mean_bp"] - e1["mean_bp"]) - 1.0) < 1e-9; chk += 1
    e2 = evaluate(r, np.full(len(r), 1.5), 0.5, "x"); assert abs((1.5 * e0["mean_bp"] - e2["mean_bp"]) - 1.5) < 1e-9; chk += 1
    # 7. the validation embargo: the first validation night is > 20 bars after 2021-12-31
    d2 = pd.date_range("2021-11-01", periods=120, freq="B"); f2 = pd.DataFrame({"ticker": "SPY", "trade_date": d2, "open": 100.0, "close": 100.0, "adj_factor": 1.0}); v = block_rows(series(f2), "valid")
    cal = np.array(sorted(d2)); k = np.searchsorted(cal, np.datetime64(pd.Timestamp("2021-12-31"))); assert v.trade_date.min() > cal[k + EMBARGO], "NEGATIVE: embargo"; chk += 1
    print(f"test-spec OK: {chk} assertions (3 negative); no lake file opened")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True); sub.add_parser("test-spec")
    for name in ("rates", "run", "truncate-test"):
        r = sub.add_parser(name); r.add_argument("--features", type=Path, default=ROOT / "lake/features/features_daily.parquet"); r.add_argument("--block", default="train"); r.add_argument("--arm", choices=("A1", "A2"), default="A1")
        r.add_argument("--out-dir", type=Path, default=ROOT / "research/S16-overnight-index-hold/out"); r.add_argument("--rung", type=float, default=HEADLINE); r.add_argument("--frozen-c", type=str, default=None); r.add_argument("--primary", choices=tuple(ETFS), default=PRIMARY); r.add_argument("--i-have-a-ledger-row", action="store_true")
    a = ap.parse_args()
    if a.cmd == "test-spec": test_spec(); sys.exit(0)
    if a.cmd == "truncate-test": truncate_test(a.features)
    if a.block == "holdout": sys.exit("refused: the holdout is opened once, by the operator, with its own ledger row")
    if a.cmd == "rates": rates(a.features, a.block); sys.exit(0)
    if not a.i_have_a_ledger_row: sys.exit("refused: write the ledger row first (--i-have-a-ledger-row)")
    sys.path.insert(0, str(ROOT)); from qb.ledger import require_row; require_row("S16-overnight-index-hold", a.block, arm=a.arm)   # 2026-09-12: the row itself is checked, not the flag
    run(a.features, a.arm, a.block, a.out_dir, a.rung, json.loads(a.frozen_c) if a.frozen_c else None, a.primary)
