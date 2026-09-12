"""S13 — the directional assembly line (HYPOTHESIS s2 rule registry, s5 batch). Every rule builds an entry table from the universe
feature table with the same conventions (per-date universe, earnings exclusion, 20-bar lockout, next-open fill unless the taught fill is
a limit), runs the same exit battery (E1 triple barrier +1.5/-1 ATR from entry, 10 bars; E2-E4 the S12 engine's cells) and the same
statistics (S12 engine: cluster CIs, PROM, BHY, shared-sign-flip best-of-batch null), then DSR at N = 14 (AFML ch.14).
Commands: test-spec | rates | run --block train --i-have-a-ledger-row | run --block valid --i-have-frozen-variants --frozen <json>."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import norm, skew, kurtosis
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "research/S12-early-squeeze-entry/code"))
import s12_exits as X
LOCKOUT = 20; BATTERY = {"E1": "TB", "E2": (2.0, "none", 40), "E3": (2.0, "T2.5", 40), "E4": (2.0, "INFL", 40)}
RULES = ["R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8", "R9", "R10", "R11", "R12", "R13", "R14"]
PLAIN = {"R1": "21-EMA pullback outside a squeeze", "R2": "early squeeze entry, short side", "R3": "Big 3 daily signal", "R4": "Big 3 buy the dip in the zone", "R5": "Big 3 slingshot", "R6": "10x transition", "R7": "21-bar reclaim (HOLB/LOHB)", "R8": "momentum continuation", "R9": "True Momentum new cross", "R10": "HiLo Elite thrust flip", "R11": "RAF Pro scan signal", "R12": "Top / Bottom Hat fade", "R13": "weekly ideal + daily fire", "R14": "fade the fire in negative gamma"}
SQUEEZE_RULES = {"R2", "R3", "R4", "R5", "R13", "R14"}

def load_features(path: Path) -> pd.DataFrame:
    f = pd.read_parquet(path); f["trade_date"] = pd.to_datetime(f.trade_date); f = f.sort_values(["ticker", "trade_date"]).reset_index(drop=True)
    f["lr"] = np.log(f.close / f.groupby("ticker").close.shift(1)); um = f[f.in_universe].groupby("trade_date").lr.median().rename("umed"); f = f.merge(um, left_on="trade_date", right_index=True, how="left")
    mac = pd.read_parquet(ROOT / "lake/macro/macro_daily.parquet", columns=["trade_date", "gamma"]); mac["trade_date"] = pd.to_datetime(mac.trade_date); f = f.merge(mac.rename(columns={"gamma": "spy_gamma"}), on="trade_date", how="left")
    return f

def _lag(f, col, n=1): return f.groupby("ticker")[col].shift(n)

def signals(f: pd.DataFrame, rule: str) -> pd.Series:
    """Signed signal on bar t (+1 long, -1 short, 0 none) per HYPOTHESIS s2. Fill handled by entries()."""
    z = pd.Series(0.0, index=f.index); s = np.sign(f["hist"]).fillna(0)
    if rule == "R1":   # order live on non-squeeze bars, close on the histogram's side; fill through EMA21 next bar (handled in entries)
        return pd.Series(np.where((f.tier == 0) & (s != 0) & (((s > 0) & (f.close > f.ema21)) | ((s < 0) & (f.close < f.ema21))), s, 0.0), index=f.index)
    if rule == "R2": return pd.Series(np.where(f["fill"] & (f.fill_side < 0), -1.0, 0.0), index=f.index)
    if rule == "R3":
        bull = (f.tier >= 1) & (f.tenx == 1) & (f.c2_b3_stack4 == 1) & (f.adx > 20) & (f.dip > f.dim); bear = (f.tier >= 1) & (f.tenx == -1) & (f.c2_b3_stack4 == -1) & (f.adx > 20) & (f.dim > f.dip)
        sig = pd.Series(np.where(bull, 1.0, np.where(bear, -1.0, 0.0)), index=f.index); return sig.where(sig != _lag(f.assign(sig=sig), "sig"), 0.0)   # first bar the conjunction turns true
    if rule == "R4": return pd.Series(np.where((f.c3_b3_score > 14) & (f.tier >= 1) & (f.c2_zone_buy_125 == 1), 1.0, np.where((f.c3_b3_score < -14) & (f.tier >= 1) & (f.c2_zone_sell_125 == 1), -1.0, 0.0)), index=f.index)
    if rule == "R5":
        dprev = _lag(f, "b3_diff"); return pd.Series(np.where((f.tier >= 1) & (f.c3_b3_bull == 14) & (f.b3_diff < 0) & (f.b3_diff > dprev), 1.0, np.where((f.tier >= 1) & (f.c3_b3_bear == 14) & (f.b3_diff > 0) & (f.b3_diff < dprev), -1.0, 0.0)), index=f.index)
    if rule == "R6":
        y = (_lag(f, "tenx", 1) == 0) | (_lag(f, "tenx", 2) == 0) | (_lag(f, "tenx", 3) == 0); first = f.tenx != _lag(f, "tenx", 1)
        return pd.Series(np.where((f.tenx == 1) & y & first, 1.0, np.where((f.tenx == -1) & y & first, -1.0, 0.0)), index=f.index)
    if rule == "R7": return pd.Series(np.where(f.c7_mr_buy == 1, 1.0, np.where(f.c7_mr_sell == 1, -1.0, 0.0)), index=f.index)
    if rule == "R8": return pd.Series(np.where(f.c7_mc_buy == 1, 1.0, np.where(f.c7_mc_sell == 1, -1.0, 0.0)), index=f.index)
    if rule == "R9": return pd.Series(np.where(f.c4_tm_new_bull == 1, 1.0, np.where(f.c4_tm_new_bear == 1, -1.0, 0.0)), index=f.index)
    if rule == "R10":
        prev = _lag(f, "c4_hilo_thrust"); return pd.Series(np.where((f.c4_hilo_thrust == 1) & (prev != 1), 1.0, np.where((f.c4_hilo_thrust == -1) & (prev != -1), -1.0, 0.0)), index=f.index)
    if rule == "R11": return pd.Series(np.where(f.c4_raf_signal == 1, 1.0, np.where(f.c4_raf_signal == -1, -1.0, 0.0)), index=f.index)
    if rule == "R12": return pd.Series(np.where(f.c6_top_hat_d == 1, -1.0, np.where(f.c6_bottom_hat_d == 1, 1.0, 0.0)), index=f.index)
    if rule == "R13": return pd.Series(np.where(f.fire & (f.c5_w_ideal_bull == 1) & (s > 0), 1.0, np.where(f.fire & (f.c5_w_ideal_bear == 1) & (s < 0), -1.0, 0.0)), index=f.index)
    if rule == "R14": return pd.Series(np.where(f.fire & (f.spy_gamma < 0) & (s != 0), -s, 0.0), index=f.index)
    raise ValueError(rule)

def entries(f: pd.DataFrame, rule: str, block: str) -> pd.DataFrame:
    """Entry table: the signal on bar t fills at bar t+1 (next open; R1/R2 the limit through EMA21_t / the S12 fill); universe and earnings
    at the signal bar; 20-bar lockout per name on fills. Returns ticker, trade_date (= fill bar), side, px."""
    lo, hi, _ = X.block_calendar(f.trade_date.unique(), block); sig = signals(f, rule)   # embargo-aware (audit 2026-09-12, F3)
    elig = f.in_universe & ~f.ern_excl & f.atr14.notna() & (sig != 0)
    if rule == "R2":
        rows = f[elig & (f.trade_date >= lo) & (f.trade_date <= hi)]; out = pd.DataFrame({"ticker": rows.ticker.values, "trade_date": rows.trade_date.values, "side": -1.0, "px": rows.fill_px.values, "i": rows.index.values})
    else:
        sp = sig.groupby(f.ticker).shift(1).fillna(0.0); elig_prev = elig.groupby(f.ticker).shift(1).fillna(False).astype(bool); same = f.ticker == f.ticker.shift(1)
        if rule == "R1":
            lvl = _lag(f, "ema21"); fill = elig_prev & same & (((sp > 0) & (f.low < lvl)) | ((sp < 0) & (f.high > lvl))); px = np.where(sp > 0, np.minimum(f.open, lvl), np.maximum(f.open, lvl))
        else:
            fill = elig_prev & same & (sp != 0); px = f.open.values
        rows = f[fill & (f.trade_date >= lo) & (f.trade_date <= hi)]; out = pd.DataFrame({"ticker": rows.ticker.values, "trade_date": rows.trade_date.values, "side": sp[rows.index].values, "px": px[rows.index], "i": rows.index.values})
    keep, last = [], {}
    for j, (t, i) in enumerate(zip(out.ticker, out.i)):
        if t in last and (i - last[t]) <= LOCKOUT: continue
        last[t] = i; keep.append(j)
    return out.iloc[keep].drop(columns=["i"]).reset_index(drop=True)

def eval_tb(P: dict, up: float = 1.5, dn: float = 1.0, H: int = 10) -> pd.DataFrame:
    """E1: the S1b-v2 triple barrier from the entry price (target first / stop first / time, both-in-one-bar = stop), exit at the level or the open after H bars."""
    A, k0, bets = P["A"], P["k0"], P["bets"]; side = bets.side.values[:, None]; px = bets.px.values[:, None]; atr = A["atr14"][:, k0][:, None]
    h, l, o = (A[x][:, k0:] for x in ("high", "low", "open")); nb = len(bets); tgt = px + side * up * atr; stp = px - side * dn * atr
    hit_t = np.where(side > 0, h >= tgt, l <= tgt); hit_s = np.where(side > 0, l <= stp, h >= stp)
    ex_k = np.full(nb, H + 1); ex_px = o[:, H + 1].copy(); res = np.zeros(nb); done = np.zeros(nb, bool)
    for k in range(0, H + 1):
        s_ = hit_s[:, k] & ~done; t_ = hit_t[:, k] & ~done & ~s_
        ex_k[s_] = k; ex_px[s_] = stp[s_, 0]; res[s_] = -1; done |= s_; ex_k[t_] = k; ex_px[t_] = tgt[t_, 0]; res[t_] = 1; done |= t_
    ret = bets.side.values * np.log(ex_px / bets.px.values); um = A["umed"][:, k0:]; cum = np.concatenate([np.zeros((nb, 1)), np.cumsum(um[:, 1:], axis=1)], axis=1); mkt = cum[np.arange(nb), np.minimum(ex_k, cum.shape[1] - 1)]
    adj = ret - bets.side.values * mkt; fill_raw = bets.px.values / A["adj"][:, k0]
    out = pd.DataFrame({"ticker": bets.ticker.values, "trade_date": bets.trade_date.values, "side": bets.side.values, "px": bets.px.values, "exit_k": ex_k.astype(float), "exit_px": ex_px, "reason": np.where(res > 0, "target", np.where(res < 0, "stop", "time")), "ret": ret, "adj": adj, "atr_units": bets.side.values * (ex_px - bets.px.values) / atr[:, 0], "tb": res})
    out["exit_date"] = A["date"][np.arange(nb), k0 + ex_k]
    for r in X.RUNGS: out[f"adj_{int(r)}"] = adj - 2 * (r / 1e4) - 2 * X.TICK / fill_raw
    return out

def dsr(best_sr_per_bet: float, n_bets: int, trial_srs: np.ndarray, sk: float, ku: float) -> dict:
    """AFML ch.14: SR* = sqrt(V[SR_n]) * ((1-g) Z^-1(1-1/N) + g Z^-1(1-1/(N e))), DSR = PSR[SR*] with the bet series' skew and kurtosis (per-bet units)."""
    N = len(trial_srs); g = 0.5772156649; V = float(np.var(trial_srs, ddof=1)) if N > 1 else 0.0
    sr_star = np.sqrt(V) * ((1 - g) * norm.ppf(1 - 1 / N) + g * norm.ppf(1 - 1 / (N * np.e))) if N > 1 else 0.0
    denom = np.sqrt(max(1e-12, 1 - sk * best_sr_per_bet + (ku - 1) / 4 * best_sr_per_bet ** 2)); z = (best_sr_per_bet - sr_star) * np.sqrt(n_bets - 1) / denom
    return {"N": N, "sr_star_per_bet": float(sr_star), "sr_best_per_bet": float(best_sr_per_bet), "dsr": float(norm.cdf(z)), "psr0": float(norm.cdf(best_sr_per_bet * np.sqrt(n_bets - 1) / denom)), "trial_sr_var": V}

def run(features: Path, block: str, out_dir: Path, rung: float, draws: int, frozen: dict | None) -> dict:
    f = load_features(features); rules = RULES if frozen is None else [r for r in RULES if r in frozen["rules"]]
    res = {"block": block, "rung_bp": rung, "rules": {}}; series = {}; all_stats = []
    for r in rules:
        b = entries(f, r, block); P = X.build_paths(f, b, block=block) if len(b) else None   # paths frozen at the block's hard end (audit 2026-09-12, F3)
        if P is None or len(P["bets"]) < 30: res["rules"][r] = {"plain": PLAIN[r], "n": int(len(b)), "note": "fewer than 30 bets"}; print(r, "too few", len(b)); continue
        out = {"plain": PLAIN[r], "n_entries": int(len(b)), "n_paths": int(len(P["bets"])), "exits": {}}
        for e, spec in BATTERY.items():
            if frozen is not None and f"{r}|{e}" not in frozen["pairs"]: continue
            t = eval_tb(P) if spec == "TB" else X.overlap_skip(X.eval_cell(P, *spec)); st = X.cell_stats(t, rung)
            if spec == "TB": st["p_target"] = float((t.tb > 0).mean()); st["p_stop"] = float((t.tb < 0).mean())
            st["sr_per_bet"] = float(t[f"adj_{int(rung)}"].mean() / max(t[f"adj_{int(rung)}"].std(ddof=1), 1e-12)); st["skew"] = float(skew(t[f"adj_{int(rung)}"])); st["kurt"] = float(kurtosis(t[f"adj_{int(rung)}"], fisher=False))
            st["h1_single"] = bool(st["excl0_all"] and st["mean"] > 0 and st["years_pos_share"] >= 0.7 and (r == "R2" or (st["long_mean"] > 0 and st["short_mean"] > 0)))
            out["exits"][e] = st; series[(r, e)] = t; all_stats.append((r, e, st)); print(r, e, st["n"], f"{st['mean']*1e4:+.1f} bp", [round(v * 1e4, 1) for v in st["ci_month"]], "years", st["years_pos"], "L/S", round(st["long_mean"] * 1e4, 1), round(st["short_mean"] * 1e4, 1), flush=True)
        res["rules"][r] = out
    out_dir.mkdir(parents=True, exist_ok=True); stem = f"s13_{'A1' if frozen is None else 'A2'}_{block}"
    rows = [{"rule": r, "plain": PLAIN[r], "exit": e, **{k: v for k, v in s.items() if not isinstance(v, (list, dict))}} for r, e, s in all_stats]; pd.DataFrame(rows).to_csv(out_dir / f"{stem}_pairs.csv", index=False)
    if frozen is None and all_stats:
        pv = np.array([s["p_max"] if s["mean"] > 0 else 1.0 for _, _, s in all_stats]); passed = X.bhy(pv, 0.05); res["bhy_pass"] = [f"{r}|{e}" for (r, e, _), ok in zip(all_stats, passed) if ok]
        res["h1_pairs"] = [f"{r}|{e}" for r, e, s in all_stats if s["h1_single"] and s["p_month"] <= 0.05]
        res["null"] = X.max_of_grid_null({k: v for k, v in series.items()}, rung, draws); res["null"]["best"] = "|".join(max(series, key=lambda k: series[k][f"adj_{int(rung)}"].mean()))
        srs = np.array([s["sr_per_bet"] for _, _, s in all_stats]); best = max(all_stats, key=lambda x: x[2]["sr_per_bet"]); res["dsr"] = {"best_pair": f"{best[0]}|{best[1]}", **dsr(best[2]["sr_per_bet"], best[2]["n"], np.array([max(st["sr_per_bet"] for rr, _, st in all_stats if rr == r) for r in sorted({rr for rr, _, _ in all_stats})]), best[2]["skew"], best[2]["kurt"])}
        res["survivors"] = [p for p in res["h1_pairs"] if p in res["bhy_pass"]] if res["null"]["p_best"] <= 0.05 and res["dsr"]["dsr"] >= 0.95 else []
        res["verdict"] = "survivors: " + ", ".join(res["survivors"]) if res["survivors"] else "no rule passes H1 with the batch deflation"
    (out_dir / f"{stem}.json").write_text(json.dumps(res, indent=1, default=float))
    return res

def rates(features: Path, block: str = "train") -> None:
    f = load_features(features); ex = f[f.in_universe].groupby("trade_date").size().sum() / 252
    for r in RULES:
        b = entries(f, r, block); print(f"{r:4s} {PLAIN[r]:38s} entries {len(b):>7,}  long {int((b.side > 0).sum()):>6,}  short {int((b.side < 0).sum()):>6,}")

def test_spec() -> None:
    n = 60; d = pd.date_range("2021-01-04", periods=n, freq="B"); base = pd.DataFrame({"ticker": "T", "trade_date": d, "open": 100.0, "high": 100.5, "low": 99.5, "close": 100.0, "adj_factor": 1.0, "tier": 1, "sqz_len": 5, "fire": False, "hist": 1.0, "ema21": 100.0, "atr14": 1.0, "side": 1, "order": False, "fill": False, "fill_side": 0, "fill_px": np.nan, "in_universe": True, "ern_excl": False, "gap_excl": False, "split_bar": False, "tenx": 0.0, "adx": 25.0, "dip": 30.0, "dim": 10.0, "c2_b3_stack4": 1.0, "c3_b3_score": 15.0, "c3_b3_bull": 14.0, "c3_b3_bear": 0.0, "c2_zone_buy_125": 1.0, "c2_zone_sell_125": 0.0, "b3_diff": -1.0, "c7_mr_buy": 0.0, "c7_mr_sell": 0.0, "c7_mc_buy": 0.0, "c7_mc_sell": 0.0, "c4_tm_new_bull": 0.0, "c4_tm_new_bear": 0.0, "c4_hilo_thrust": 0.0, "c4_raf_signal": 0.0, "c6_top_hat_d": 0.0, "c6_bottom_hat_d": 0.0, "c5_w_ideal_bull": 0.0, "c5_w_ideal_bear": 0.0, "spy_gamma": 1.0, "lr": 0.0, "umed": 0.0}); chk = 0
    f = base.copy(); f.loc[10, "tenx"] = 1.0; f.loc[11, "tenx"] = 1.0; s = signals(f, "R3"); assert s[10] == 1 and s[11] == 0, "NEGATIVE: R3 fires only on the first bar the conjunction turns true"; chk += 1
    f2 = base.copy(); f2["tier"] = 0; assert signals(f2, "R3").abs().sum() == 0, "NEGATIVE: no Big 3 signal without a squeeze"; chk += 1
    f3 = base.copy(); f3.loc[5:7, "tenx"] = 0.0; f3.loc[8, "tenx"] = 1.0; f3.loc[9, "tenx"] = 1.0; s = signals(f3, "R6"); assert s[8] == 1 and s[9] == 0; chk += 1
    f4 = base.copy(); f4.loc[5:8, "tenx"] = -1.0; f4.loc[9, "tenx"] = 1.0; assert signals(f4, "R6")[9] == 0, "NEGATIVE: green after red (no yellow in the last 3 bars) is not a 10x transition"; chk += 1
    f5 = base.copy(); f5["b3_diff"] = -1.0; f5.loc[7, "b3_diff"] = -0.5; s = signals(f5, "R5"); assert s[7] == 1 and s[6] == 0; chk += 1
    f6 = base.copy(); f6["tier"] = 0; f6["close"] = 100.2; f6["low"] = 100.1; f6.loc[4, "low"] = 99.0; e = entries(f6, "R1", "train"); assert len(e) == 1 and e.trade_date[0] == d[4] and abs(e.px[0] - 100.0) < 1e-9, e; chk += 1   # limit fills through EMA21 at the level
    f7 = base.copy(); f7["tier"] = 0; f7["close"] = 100.2; f7["low"] = 100.1; e = entries(f7, "R1", "train"); assert len(e) == 0, "NEGATIVE: no fill when the bar never trades through the level"; chk += 1
    f8 = base.copy(); f8["fire"] = False; f8.loc[[5, 30], "fire"] = True; f8["spy_gamma"] = -1.0; e = entries(f8, "R14", "train"); assert len(e) == 2 and (e.side == -1).all() and e.trade_date[0] == d[6], e; chk += 1   # fade: opposite the +1 histogram, next open
    f9 = f8.copy(); f9.loc[[5, 8, 12], "fire"] = True; e = entries(f9, "R14", "train"); assert len(e) == 2, "NEGATIVE: the 20-bar lockout keeps one entry per window"; chk += 1
    # E1 barrier: target first at the level; both in one bar = stop
    bets = pd.DataFrame({"ticker": ["T"], "trade_date": [d[6]], "side": [1.0], "px": [100.0]}); f10 = base.copy(); f10.loc[8, "high"] = 101.6; t = eval_tb(X.build_paths(f10, bets)); assert t.tb[0] == 1 and abs(t.exit_px[0] - 101.5) < 1e-9 and t.exit_k[0] == 2; chk += 1
    f11 = base.copy(); f11.loc[8, "high"] = 101.6; f11.loc[8, "low"] = 98.9; t = eval_tb(X.build_paths(f11, bets)); assert t.tb[0] == -1, "NEGATIVE: both barriers in one bar score as the stop"; chk += 1
    d1 = dsr(0.05, 1000, np.array([0.01, 0.02, 0.05, -0.01]), 0.0, 3.0); assert 0 < d1["dsr"] < 1 and d1["sr_star_per_bet"] > 0; chk += 1
    print(f"test-spec OK: {chk} assertions (5 negative); no lake file opened")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True); sub.add_parser("test-spec")
    for name in ("rates", "run"):
        r = sub.add_parser(name); r.add_argument("--features", type=Path, default=ROOT / "lake/features/features_daily.parquet"); r.add_argument("--block", default="train"); r.add_argument("--out-dir", type=Path, default=ROOT / "research/S13-directional-assembly-line/out")
        r.add_argument("--rung", type=float, default=X.HEADLINE); r.add_argument("--draws", type=int, default=500); r.add_argument("--i-have-a-ledger-row", action="store_true"); r.add_argument("--i-have-frozen-variants", action="store_true"); r.add_argument("--frozen", type=Path)
    a = ap.parse_args()
    if a.cmd == "test-spec": test_spec(); sys.exit(0)
    if a.cmd == "rates": rates(a.features, a.block); sys.exit(0)
    if a.block == "holdout": sys.exit("refused: the holdout is opened once, by the operator, with its own ledger row")
    if not a.i_have_a_ledger_row: sys.exit("refused: write the ledger rows first (--i-have-a-ledger-row)")
    frozen = None
    if a.block == "valid":
        if not a.i_have_frozen_variants or not a.frozen: sys.exit("refused: validation needs --i-have-frozen-variants and --frozen"); 
        frozen = json.loads(a.frozen.read_text())
    run(a.features, a.block, a.out_dir, a.rung, a.draws, frozen)
