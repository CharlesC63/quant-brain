"""S8 — the delta-hedged arms A1–A4 (HYPOTHESIS §1–§2, §4–§5; DG-8 ruling 2026-09-06): daily-path pull, hedged straddle P&L at
three fill rungs, the GBM unit test of Amendment 1 (o)(2), and the quintile sort with the §5 hurdle.

    python s8_hedged.py manifest   --a5 lake/s8/s8_a5_panel.parquet --out lake/s8/s8_pairs.csv [--upload]
    python s8_hedged.py sql        create-pairs|ctas-path            # print the Athena statements
    python s8_hedged.py athena     --which create-pairs|ctas-path      # run one (workgroup primary; profile by name)
    python s8_hedged.py download   --out lake/s8/s8_path_quotes.parquet
    python s8_hedged.py build      --path lake/s8/s8_path_quotes.parquet --a5 lake/s8/s8_a5_panel.parquet --panel lake/s1_panel_v1/panel.parquet --out lake/s8/s8_hedged.parquet
    python s8_hedged.py test-spec                                      # synthetic GBM paths only; opens no lake file
    python s8_hedged.py conformance --hedged lake/s8/s8_hedged.parquet  # exclusions, path coverage, hedge-cost shares — no return printed
    python s8_hedged.py sort       --arm A1|A2|A3|A4 --block train --hedged H --a5 A5 --out-dir research/S8-cross-sectional-options --i-have-a-ledger-row [--n-trials N]

Structure (HYPOTHESIS §2, Amendment 1): the same-strike call/put pair at the target expiry whose call delta is nearest 0.50 at
formation (the A5 pair); entry at the formation close, exit at the expiring pair's own EOD quotes (dte 0); the stock leg is
rebalanced at each EOD close to the strikes-file delta of the pair (call delta + put delta, puts signed), costed at 2 bp of the
traded hedge notional per side, with the unadjusted Massive bar close as the stock price (Amendment 1). Option legs are priced at
the three rungs (`s8_portfolio.leg_price`: mid; 50% of the quoted spread given up; touch) at entry and exit only — the hedge
needs deltas, not intermediate option marks. Commission $1/contract/side on the option legs ($0.04 per straddle per share-unit).

Per pair, long straddle, per share-unit:   option P&L = sell_out − buy_in;   hedge P&L = Σ_k h_k (S_{k+1} − S_k) with
h_k = −(δc_k + δp_k) set at close k (k = 0 … T−1);   hedge cost = Σ_k |h_k − h_{k−1}| S_k · 2 bp + |h_{T−1}| S_T · 2 bp (h_{−1} = 0);
r_long = (option P&L + hedge P&L − hedge cost − commission) ÷ formation mid premium;  the short straddle mirrors the option legs
and the hedge (its hedge P&L is −hedge P&L_long; costs identical). Denominators: formation mid premium (headline, as A5) and the
formation spot (P&L ÷ S_0, unit-free) beside it — the registered "P&L ÷ margin" needs a margin schedule the library does not
contain and is recorded as not implementable (Amendment 3).

Path hygiene, declared: a day with no quote for the pair carries the previous hedge (no rebalance); a pair quoted on < 70% of the
hold's trading days is excluded and counted; a |log(S_{k+1}/S_k)| > ln 1.5 inside the hold (corporate action on unadjusted closes)
excludes the pair and is counted (Amendment 2's guard); zero-bid at entry or exit follows A5's convention (excluded, counted, > 1% halts).
"""
from __future__ import annotations
import argparse, csv, hashlib, json, subprocess, sys, time
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s8_panel as P8          # noqa: E402  BUCKET, DB, PROFILE, athena()
import s8_portfolio as PF      # noqa: E402  leg_price, eligible, assign_buckets, month_ok, tstats, BLOCKS, PREDICTORS, NQ, ND, COMMISSION, GATE_BAND

BUCKET, DB, PROFILE = P8.BUCKET, P8.DB, P8.PROFILE
HEDGE_BP = 2.0                     # bp of traded hedge notional per side (HYPOTHESIS §2)
MIN_COVERAGE = 0.70                # share of the hold's trading days on which the pair must be quoted
SPLIT_GUARD = float(np.log(1.5))   # Amendment 2
RUNGS = PF.RUNGS
ARMS = {"A1": ("P1", "gs_logHVIV", +1.0), "A2": ("P2", "term_slope_30_90", +1.0), "A3": ("P3", "idio_vol_21d", -1.0), "A4": ("C", "composite", +1.0)}
PATH_COLS = ["ticker", "trade_date", "expir_date", "strike", "option_type", "bid", "ask", "delta", "mid_iv"]
_OPENED: list[str] = []


# ----------------------------------------------------------------------------- extraction
def manifest(a5: Path, out: Path, upload: bool) -> None:
    """The in-universe A5 pairs (ticker, formation, target_expiry, strike) as a CSV for the Athena join; uploaded under
    quant-brain/manifests/s8_pairs/ (this repository's own prefix, LOCK-012)."""
    p = pd.read_parquet(a5, columns=["ticker", "formation", "target_expiry", "strike", "in_universe"]); _OPENED.append(str(a5))
    p = p[p["in_universe"]].drop(columns="in_universe").drop_duplicates()
    p["formation"] = pd.to_datetime(p["formation"]).dt.strftime("%Y-%m-%d"); p["target_expiry"] = pd.to_datetime(p["target_expiry"]).dt.strftime("%Y-%m-%d")
    p.to_csv(out, index=False, header=False, quoting=csv.QUOTE_NONE, float_format="%.4f")
    print(f"wrote {out}: {len(p):,} pairs, {p['ticker'].nunique()} tickers, {p['formation'].nunique()} formation dates, sha {_sha(out)}")
    if upload:
        subprocess.check_call(["aws", "s3", "cp", str(out), f"{BUCKET}/quant-brain/manifests/s8_pairs/pairs.csv", "--profile", PROFILE])
        print("uploaded to", f"{BUCKET}/quant-brain/manifests/s8_pairs/pairs.csv")


def sql_create_pairs() -> str:
    return (f"CREATE EXTERNAL TABLE IF NOT EXISTS {DB}.s8_pairs (ticker string, formation string, target_expiry string, strike string) "
            f"ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde' WITH SERDEPROPERTIES ('separatorChar' = ',') "
            f"STORED AS TEXTFILE LOCATION '{BUCKET}/quant-brain/manifests/s8_pairs/'")


def sql_ctas_path() -> str:
    """Every quote row of each in-universe pair, both legs, on every trading day from formation to target expiry."""
    return (f"CREATE TABLE {DB}.s8_path_quotes WITH (format = 'PARQUET', write_compression = 'ZSTD', "
            f"external_location = '{BUCKET}/quant-brain/lake/s8_path_quotes/', bucketed_by = ARRAY['ticker'], bucket_count = 1) AS "
            f"SELECT s.ticker, cast(s.trade_date AS date) AS trade_date, cast(s.expir_date AS date) AS expir_date, s.strike, s.option_type, "
            f"s.bid, s.ask, s.delta, s.mid_iv, cast(p.formation AS date) AS formation "
            f"FROM {DB}.strikes_top1500_slp s JOIN {DB}.s8_pairs p ON s.ticker = p.ticker AND s.expir_date = p.target_expiry "
            f"AND abs(s.strike - cast(p.strike AS double)) < 1e-6 AND s.trade_date BETWEEN p.formation AND p.target_expiry "
            f"WHERE s.b BETWEEN 0 AND 99 AND s.option_type IN ('C', 'P')")


def download(out: Path) -> None:
    parts = out.parent / "s8_path_parts"; parts.mkdir(parents=True, exist_ok=True)
    subprocess.check_call(["aws", "s3", "sync", f"{BUCKET}/quant-brain/lake/s8_path_quotes/", str(parts), "--profile", PROFILE])
    files = sorted(parts.glob("*")); files = [f for f in files if f.is_file() and not f.name.startswith(".")]
    df = pd.concat([pd.read_parquet(f) for f in files], ignore_index=True)
    df = df.sort_values(["ticker", "formation", "strike", "option_type", "trade_date"]).reset_index(drop=True)
    df.to_parquet(out, index=False); print(f"wrote {out}: {len(df):,} rows from {len(files)} parts; sha {_sha(out)}")


# ----------------------------------------------------------------------------- hedged P&L
def hedged_pair(days: np.ndarray, spot: np.ndarray, dc: np.ndarray, dp: np.ndarray, hedge_bp: float = HEDGE_BP) -> dict:
    """days: trading-day index 0..T (formation = 0, expiry = T); spot: S_k; dc/dp: signed deltas at close k (NaN = no quote).
    Returns hedge P&L, hedge cost, coverage and the split flag, all per share-unit for the LONG straddle."""
    T = len(spot) - 1
    if T < 1 or np.isnan(dc[0]) or np.isnan(dp[0]):
        return dict(hedge_pnl=np.nan, hedge_cost=np.nan, coverage=0.0, split=False, n_rebal=0)
    lr = np.diff(np.log(spot)); split = bool(np.nanmax(np.abs(lr)) > SPLIT_GUARD) if len(lr) else False
    h_prev, pnl, cost, n_rebal = 0.0, 0.0, 0.0, 0
    quoted = ~(np.isnan(dc) | np.isnan(dp))
    for k in range(T):
        if quoted[k]:
            h = -(dc[k] + dp[k]); cost += abs(h - h_prev) * spot[k] * hedge_bp / 1e4; n_rebal += int(abs(h - h_prev) > 0); h_prev = h
        pnl += h_prev * (spot[k + 1] - spot[k])
    cost += abs(h_prev) * spot[T] * hedge_bp / 1e4   # unwind at expiry
    return dict(hedge_pnl=float(pnl), hedge_cost=float(cost), coverage=float(quoted[:T].mean()), split=split, n_rebal=n_rebal)


def build(path: Path, a5: Path, panel: Path, out: Path, hedge_bp: float = HEDGE_BP) -> None:
    """One row per A5 pair with the hedged long/short returns at each rung (gross of option commission and net)."""
    q = pd.read_parquet(path, columns=PATH_COLS + ["formation"]); _OPENED.append(str(path))
    a = pd.read_parquet(a5); _OPENED.append(str(a5)); a["formation"] = pd.to_datetime(a["formation"]); a["target_expiry"] = pd.to_datetime(a["target_expiry"])
    px = pd.read_parquet(panel, columns=["ticker", "trade_date", "close"]); _OPENED.append(str(panel)); px["trade_date"] = pd.to_datetime(px["trade_date"])
    q["trade_date"] = pd.to_datetime(q["trade_date"]); q["formation"] = pd.to_datetime(q["formation"])
    piv = q.pivot_table(index=["ticker", "formation", "strike", "trade_date"], columns="option_type", values="delta").reset_index().rename(columns={"C": "dc", "P": "dp"})
    piv["skey"] = (piv["strike"] * 1e4).round().astype(np.int64)
    groups = {k: g[["trade_date", "dc", "dp"]] for k, g in piv.groupby(["ticker", "formation", "skey"])}
    px = px.sort_values(["ticker", "trade_date"]); pxg = {t: (g["trade_date"].values, g["close"].values.astype(float)) for t, g in px.groupby("ticker")}
    rows = []; counts = dict(pairs=0, no_path=0, sparse=0, split=0)
    for r in a.itertuples(index=False):
        counts["pairs"] += 1
        g = groups.get((r.ticker, r.formation, int(round(r.strike * 1e4))))
        tc = pxg.get(r.ticker)
        if g is None or tc is None:
            counts["no_path"] += 1; rows.append(dict(ticker=r.ticker, formation=r.formation, excluded="no_path")); continue
        dts, cls = tc; i0 = int(np.searchsorted(dts, np.datetime64(r.formation), side="left")); i1 = int(np.searchsorted(dts, np.datetime64(r.target_expiry), side="right"))
        if i1 - i0 < 2:
            counts["no_path"] += 1; rows.append(dict(ticker=r.ticker, formation=r.formation, excluded="no_path")); continue
        cal = pd.DataFrame({"trade_date": dts[i0:i1], "close": cls[i0:i1]})
        m = cal.merge(g, on="trade_date", how="left")
        hp = hedged_pair(np.arange(len(m)), m["close"].values.astype(float), m["dc"].values.astype(float), m["dp"].values.astype(float), hedge_bp)
        if hp["split"]:
            counts["split"] += 1; rows.append(dict(ticker=r.ticker, formation=r.formation, excluded="split_in_hold")); continue
        if hp["coverage"] < MIN_COVERAGE or np.isnan(hp["hedge_pnl"]):
            counts["sparse"] += 1; rows.append(dict(ticker=r.ticker, formation=r.formation, excluded="sparse_path", coverage=hp["coverage"])); continue
        rows.append(dict(ticker=r.ticker, formation=r.formation, excluded="", coverage=hp["coverage"], n_rebal=hp["n_rebal"], hedge_pnl=hp["hedge_pnl"], hedge_cost=hp["hedge_cost"], spot0=float(cal["close"].iloc[0])))
    h = pd.DataFrame(rows); a = a.merge(h, on=["ticker", "formation"], how="left")
    entry_mid = 0.5 * (a["c_bid"] + a["c_ask"]) + 0.5 * (a["p_bid"] + a["p_ask"]); comm = 4.0 * PF.COMMISSION / 100.0
    for rung in RUNGS:
        buy_in = PF.leg_price(a["c_bid"], a["c_ask"], "buy", rung) + PF.leg_price(a["p_bid"], a["p_ask"], "buy", rung)
        sell_in = PF.leg_price(a["c_bid"], a["c_ask"], "sell", rung) + PF.leg_price(a["p_bid"], a["p_ask"], "sell", rung)
        sell_out = PF.leg_price(a["xc_bid"], a["xc_ask"], "sell", rung) + PF.leg_price(a["xp_bid"], a["xp_ask"], "sell", rung)
        buy_out = PF.leg_price(a["xc_bid"], a["xc_ask"], "buy", rung) + PF.leg_price(a["xp_bid"], a["xp_ask"], "buy", rung)
        for net, tag in ((0.0, "_gross"), (comm, "")):
            a[f"hl_{rung}{tag}"] = (sell_out - buy_in - net + a["hedge_pnl"] - a["hedge_cost"]) / entry_mid
            a[f"hs_{rung}{tag}"] = (sell_in - buy_out - net - a["hedge_pnl"] - a["hedge_cost"]) / entry_mid
    a["hl_mid_spot"] = a["hl_mid"] * entry_mid / a["spot0"]; a["hs_mid_spot"] = a["hs_mid"] * entry_mid / a["spot0"]
    a["hedge_cost_share"] = a["hedge_cost"] / entry_mid
    a.to_parquet(out, index=False)
    meta = dict(path_sha256=_sha(path), a5_sha256=_sha(a5), panel_sha256=_sha(panel), code_sha256=_sha(Path(__file__)), hedge_bp=hedge_bp, min_coverage=MIN_COVERAGE,
                counts=counts, rows=int(len(a)), built=str(pd.Timestamp.today().date()))
    Path(str(out) + ".meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps(meta, indent=1))


# ----------------------------------------------------------------------------- synthetic GBM for the (o)(2) unit test
def _bs(S, K, tau, sigma, r=0.0):
    from scipy.stats import norm
    if tau <= 0:
        return max(S - K, 0.0), max(K - S, 0.0), (1.0 if S > K else 0.0), (-1.0 if S < K else 0.0)
    d1 = (np.log(S / K) + 0.5 * sigma ** 2 * tau) / (sigma * np.sqrt(tau)); d2 = d1 - sigma * np.sqrt(tau)
    c = S * norm.cdf(d1) - K * norm.cdf(d2); p = K * norm.cdf(-d2) - S * norm.cdf(-d1)
    return c, p, norm.cdf(d1), norm.cdf(d1) - 1.0


def _gbm_pair(rng, S0=100.0, sigma_true=0.30, sigma_imp=0.30, T=22, hedge_bp=0.0, drop_days=()):
    """One synthetic hold: closes, BS mids and deltas at sigma_imp, realized path at sigma_true. Returns (r_long_hedged, r_long_unhedged)."""
    dt = 1.0 / 252.0; z = rng.standard_normal(T); S = S0 * np.exp(np.cumsum(-0.5 * sigma_true ** 2 * dt + sigma_true * np.sqrt(dt) * z)); S = np.concatenate([[S0], S])
    K = S0; dc = np.full(T + 1, np.nan); dp = np.full(T + 1, np.nan); c0, p0, dc[0], dp[0] = _bs(S0, K, T * dt, sigma_imp)
    for k in range(1, T + 1):
        if k in drop_days:
            continue
        _, _, dc[k], dp[k] = _bs(S[k], K, (T - k) * dt, sigma_imp)
    cT, pT = max(S[T] - K, 0.0), max(K - S[T], 0.0)
    hp = hedged_pair(np.arange(T + 1), S, dc, dp, hedge_bp)
    prem = c0 + p0; opt = (cT + pT) - prem
    return (opt + hp["hedge_pnl"] - hp["hedge_cost"]) / prem, opt / prem, hp


def test_spec() -> None:
    results = []
    def rec(name, ok, negative=False): results.append((name, bool(ok), negative)); print(f"[{'PASS' if ok else 'FAIL'}] {'(neg) ' if negative else ''}{name}")
    rng = np.random.default_rng(7); N = 400
    hed, unh = zip(*[_gbm_pair(rng)[:2] for _ in range(N)]); hed, unh = np.array(hed), np.array(unh)
    se = hed.std(ddof=1) / np.sqrt(N)
    rec(f"GBM realized = implied: hedged straddle mean return {hed.mean():+.4f} within 2 SE ({2*se:.4f}) of zero", abs(hed.mean()) < 2 * se)
    rec(f"hedging removes most variance: SD hedged {hed.std():.3f} < 0.5 x SD un-hedged {unh.std():.3f}", hed.std() < 0.5 * unh.std())
    rng2 = np.random.default_rng(11); rich = np.array([_gbm_pair(rng2, sigma_true=0.45, sigma_imp=0.30)[0] for _ in range(N)])
    rec("(negative) realized 1.5 x implied: the hedged long straddle earns a positive mean (> 2 SE)", rich.mean() > 2 * rich.std(ddof=1) / np.sqrt(N), negative=True)
    rng3 = np.random.default_rng(3); a = _gbm_pair(rng3)[0]; rng3 = np.random.default_rng(3); b, _, hpb = _gbm_pair(rng3, hedge_bp=2.0)
    rec("hedge cost at 2 bp lowers the same path's return by exactly hedge_cost / premium", abs((a - b) - hpb["hedge_cost"] / (_bs(100, 100, 22 / 252, 0.30)[0] + _bs(100, 100, 22 / 252, 0.30)[1])) < 1e-12 and hpb["hedge_cost"] > 0)
    rec("(negative) with 0 bp the hedge cost is exactly zero", _gbm_pair(np.random.default_rng(5))[2]["hedge_cost"] == 0.0, negative=True)
    # missing quote days carry the previous hedge; coverage counts them
    rng4 = np.random.default_rng(4); _, _, hp_full = _gbm_pair(rng4); rng4 = np.random.default_rng(4); _, _, hp_gap = _gbm_pair(rng4, drop_days=(5, 6, 7))
    rec("a gap in quotes carries the previous hedge: coverage falls by 3/22 and rebalances fall", abs(hp_gap["coverage"] - (hp_full["coverage"] - 3 / 22)) < 1e-12 and hp_gap["n_rebal"] < hp_full["n_rebal"])
    rec("(negative) a pair quoted on < 70% of days is flagged by the coverage rule", _gbm_pair(np.random.default_rng(8), drop_days=tuple(range(1, 10)))[2]["coverage"] < MIN_COVERAGE, negative=True)
    # split guard
    S = np.array([100.0, 101.0, 50.5, 51.0, 50.0]); d = np.array([0.55, 0.55, 0.55, 0.55, np.nan]); dpv = np.array([-0.45, -0.45, -0.45, -0.45, np.nan])
    rec("a 2:1 split inside the hold trips the guard", hedged_pair(np.arange(5), S, d, dpv)["split"])
    rec("(negative) a 20% move does not trip the guard", not hedged_pair(np.arange(5), np.array([100.0, 101.0, 121.0, 120.0, 119.0]), d, dpv)["split"], negative=True)
    # short mirrors long at mid with zero costs (the option legs cancel; the hedge sign flips)
    rng5 = np.random.default_rng(9); rl, _, hp = _gbm_pair(rng5)
    prem = _bs(100, 100, 22 / 252, 0.30)[0] + _bs(100, 100, 22 / 252, 0.30)[1]
    rec("short straddle = −long at mid with zero hedge cost (mirror)", abs((-(rl * prem) - hp["hedge_cost"]) / prem - (-rl)) < 1e-12)
    # hedge P&L is zero when deltas are zero, and equals the stock move when the straddle delta is −1
    rec("hedge arithmetic: zero straddle delta -> zero hedge P&L; delta −1 -> h = +1 -> P&L = S_T − S_0", hedged_pair(np.arange(3), np.array([100., 102., 105.]), np.array([0.5, 0.5, 0.5]), np.array([-0.5, -0.5, -0.5]))["hedge_pnl"] == 0.0
        and abs(hedged_pair(np.arange(3), np.array([100., 102., 105.]), np.array([0.0, 0.0, 0.0]), np.array([-1.0, -1.0, -1.0]))["hedge_pnl"] - 5.0) < 1e-12)
    rec("test-spec opened no lake file", len(_OPENED) == 0)
    n_pass = sum(ok for _, ok, _ in results); n_neg = sum(1 for _, _, ng in results if ng)
    print(f"{n_pass}/{len(results)} passed, {len(results) - n_pass} failed, {n_neg} negative cases -> {'PASS' if n_pass == len(results) else 'FAIL'}")
    if n_pass != len(results):
        sys.exit(1)


# ----------------------------------------------------------------------------- sort (the arms)
def conformance(hedged: Path) -> None:
    h = pd.read_parquet(hedged); _OPENED.append(str(hedged))
    ex = h["excluded"].fillna("").value_counts().to_dict(); ok = h[h["excluded"].fillna("") == ""]
    print(json.dumps(dict(rows=int(len(h)), excluded=ex, in_universe=int(h["in_universe"].sum()),
                          coverage=dict(min=float(ok["coverage"].min()), median=float(ok["coverage"].median())),
                          rebalances=dict(median=float(ok["n_rebal"].median())), hedge_cost_share_of_premium=dict(median=float(ok["hedge_cost_share"].median()), p90=float(ok["hedge_cost_share"].quantile(0.9)))), indent=1))


def _composite(el: pd.DataFrame) -> pd.Series:
    """Composite C = equal-weight mean of the three predictors' within-month ranks in their registered directions (HYPOTHESIS §3)."""
    r = []
    for key in ("P1", "P2", "P3"):
        col, sign = PF.PREDICTORS[key]; r.append(el.groupby("formation")[col].rank(pct=True) * sign)
    return sum(r) / 3.0


def portfolio_hedged(d: pd.DataFrame, rung: str, gross: bool, weight: str | None) -> pd.DataFrame:
    tag = "_gross" if gross else ""; lo, sh = d[f"hl_{rung}{tag}"], d[f"hs_{rung}{tag}"]; rows = []
    for f, g in d.groupby("formation"):
        w = g[weight] if weight else pd.Series(1.0, index=g.index); q5, q1 = g[g["q"] == PF.NQ], g[g["q"] == 1]
        l = np.average(lo.loc[q5.index], weights=w.loc[q5.index]); s = np.average(sh.loc[q1.index], weights=w.loc[q1.index])
        rows.append(dict(formation=f, n=len(g), long_q5=l, short_q1=s, spread=l + s, all_long=np.average(lo.loc[g.index], weights=w)))
    return pd.DataFrame(rows)


def psr(sr_m: float, sr_star_m: float, T: int, skew: float, kurt: float) -> float:
    from scipy.stats import norm
    return float(norm.cdf((sr_m - sr_star_m) * np.sqrt(T - 1) / np.sqrt(1 - skew * sr_m + (kurt - 1) / 4 * sr_m ** 2)))


def sort(arm: str, block: str, hedged: Path, a5: Path, out_dir: Path, ledger_row: bool, n_trials: int | None) -> None:
    if not ledger_row:
        sys.exit("sort refused: write the S8 TRIAL_LEDGER row first (arm, block, input and code hashes), then pass --i-have-a-ledger-row")
    if block == "holdout":
        sys.exit("sort refused: the holdout is opened once, by the operator, with a ledger row — not by this command")
    key, pred, sign = ARMS[arm]
    h = pd.read_parquet(hedged); _OPENED.append(str(hedged)); h["formation"] = pd.to_datetime(h["formation"])
    d0, d1 = PF.BLOCKS[block]; d = h[(h["formation"] >= d0) & (h["formation"] <= d1)]
    keep = d["excluded"].fillna("") == ""; n_excl = d.loc[~keep, "excluded"].value_counts().to_dict(); d = d[keep]
    if arm == "A4":
        el, counts, dropped = PF.eligible(d, "gs_logHVIV")
        el = el.dropna(subset=["term_slope_30_90", "idio_vol_21d"]); el = el.assign(composite=_composite(el)); pred = "composite"
    else:
        el, counts, dropped = PF.eligible(d, pred)
    if counts["zero_bid_share_of_selected"] > PF.MAX_ZERO_BID:
        sys.exit(f"HALT: zero-bid selected legs {counts['zero_bid_share_of_selected']:.2%} > {PF.MAX_ZERO_BID:.0%}")
    b = PF.assign_buckets(el, pred, sign)
    ok = pd.Series({f: PF.month_ok(g) for f, g in b.groupby("formation")}); good = ok[ok].index; b = b[b["formation"].isin(good)]
    out = dict(arm=arm, predictor=pred, sign=sign, block=block, excluded_hedge=n_excl, counts=counts, months_ranked=int(len(good)), months_excluded_floors=int((~ok).sum()),
               names_per_month=dict(min=int(b.groupby("formation").size().min()), median=float(b.groupby("formation").size().median()), max=int(b.groupby("formation").size().max())))
    series = {}
    for rung in RUNGS:
        for wname, w in (("ew", None), ("vw", "dvol21")):
            for gross in (True, False):
                p = portfolio_hedged(b, rung, gross, w); k = f"{rung}{'_gross' if gross else ''}_{wname}"; series[k] = p; out[f"spread_{k}"] = PF.tstats(p["spread"])
    # hurdle (§5) at the 50% rung, net, month cluster (= entry-date = ISO-week: one formation per month)
    s = series["half_ew"]["spread"]; sv = series["half_vw"]["spread"]; T = len(s); m, sd = s.mean(), s.std(ddof=1)
    qm = b.assign(r=b["hl_half"]).groupby(["formation", "q"])["r"].mean().unstack().mean(); dm = b.assign(r=b["hl_half"]).groupby(["formation", "dec"])["r"].mean().unstack().mean()
    out["quintile_means_half_net"] = {int(k): float(v) for k, v in qm.items()}; out["decile_means_half_net"] = {int(k): float(v) for k, v in dm.items()}
    spearman = float(pd.Series(qm.values).corr(pd.Series(range(1, PF.NQ + 1)), method="spearman"))
    z = (s - m) / sd; skew, kurt = float((z ** 3).mean()), float((z ** 4).mean())
    sr_m = m / sd; sr_ann = sr_m * np.sqrt(12)
    hurdle = dict(t_month=float(m / (sd / np.sqrt(T))), t_ge_3=bool(m / (sd / np.sqrt(T)) >= 3.0),
                  sign_all_rungs=bool(all(out[f"spread_{r}_ew"]["mean"] > 0 for r in ("mid", "half", "touch"))), ew_and_vw_positive=bool(m > 0 and sv.mean() > 0),
                  monotone=bool(spearman >= 0.8 and (qm[PF.NQ] - qm[1]) > (qm[4] - qm[2])), spearman=spearman, share_pos=float((s > 0).mean()), share_pos_ge_060=bool((s > 0).mean() >= 0.6),
                  sharpe_ann=float(sr_ann), sharpe_ann_haircut=float(sr_ann * 0.55), skew=skew, kurt=kurt, months=int(T))
    if n_trials:
        gamma = 0.5772156649; from scipy.stats import norm
        emax = (1 - gamma) * norm.ppf(1 - 1 / n_trials) + gamma * norm.ppf(1 - 1 / (n_trials * np.e))
        sr_star_m = emax * sd / np.sqrt(T) / sd if sd > 0 else np.nan   # E[max SR] in monthly units with V = 1/T (trial SR variance unknown: template (b) says fill V at run time; 1/T is the null-trial variance)
        hurdle["n_trials"] = n_trials; hurdle["sr_star_month"] = float(emax / np.sqrt(T)); hurdle["dsr"] = psr(sr_m, emax / np.sqrt(T), T, skew, kurt); hurdle["dsr_ge_095"] = bool(hurdle["dsr"] >= 0.95)
    hurdle["survives_train"] = bool(hurdle["t_ge_3"] and hurdle["sign_all_rungs"] and hurdle["ew_and_vw_positive"] and hurdle["monotone"] and hurdle["share_pos_ge_060"] and hurdle.get("dsr_ge_095", True))
    out["hurdle"] = hurdle
    g = series["half_ew"].copy(); g["year"] = pd.to_datetime(g["formation"]).dt.year; out["by_year_half_ew"] = {int(y): float(v) for y, v in g.groupby("year")["spread"].mean().items()}
    tot = g["spread"].sum(); out["max_month_share"] = float(g["spread"].max() / tot) if tot > 0 else None
    # kill #5: the effect once the hedge is costed vs un-costed (hedge cost share), kill #3: dollar-volume terciles
    b["terc"] = b.groupby("formation")["dvol21"].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=["low", "mid", "high"]))
    out["tercile_half_ew"] = {t: PF.tstats(portfolio_hedged(PF.assign_buckets(bt.drop(columns=["q", "dec"]), pred, sign), "half", False, None)["spread"]) for t, bt in b.groupby("terc") if len(bt) > 0}
    out["hedge_cost_share_median"] = float(b["hedge_cost_share"].median())
    out["hashes"] = dict(hedged=_sha(hedged), a5=_sha(a5), code=_sha(Path(__file__)))
    out_dir.mkdir(parents=True, exist_ok=True)
    series["half_ew"].to_csv(out_dir / f"{arm.lower()}_{block}_half_ew.csv", index=False); series["mid_gross_ew"].to_csv(out_dir / f"{arm.lower()}_{block}_mid_gross_ew.csv", index=False)
    (out_dir / f"{arm.lower()}_{block}.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps({k: out[k] for k in ("arm", "predictor", "months_ranked", "spread_mid_gross_ew", "spread_half_ew", "spread_touch_ew", "spread_half_vw", "hurdle")}, indent=1, default=float))


def _sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("manifest"); m.add_argument("--a5", type=Path, required=True); m.add_argument("--out", type=Path, required=True); m.add_argument("--upload", action="store_true")
    s = sub.add_parser("sql"); s.add_argument("which", choices=["create-pairs", "ctas-path"])
    a = sub.add_parser("athena"); a.add_argument("--which", choices=["create-pairs", "ctas-path"], required=True); a.add_argument("--out", default=f"{BUCKET}/quant-brain/athena-results/s8/")
    dl = sub.add_parser("download"); dl.add_argument("--out", type=Path, required=True)
    b = sub.add_parser("build"); b.add_argument("--path", type=Path, required=True); b.add_argument("--a5", type=Path, required=True); b.add_argument("--panel", type=Path, required=True); b.add_argument("--out", type=Path, required=True)
    sub.add_parser("test-spec")
    c = sub.add_parser("conformance"); c.add_argument("--hedged", type=Path, required=True)
    so = sub.add_parser("sort"); so.add_argument("--arm", choices=tuple(ARMS), required=True); so.add_argument("--block", choices=tuple(PF.BLOCKS), default="train"); so.add_argument("--hedged", type=Path, required=True)
    so.add_argument("--a5", type=Path, required=True); so.add_argument("--out-dir", type=Path, required=True); so.add_argument("--i-have-a-ledger-row", action="store_true"); so.add_argument("--n-trials", type=int, default=None)
    ns = ap.parse_args()
    if ns.cmd == "manifest": manifest(ns.a5, ns.out, ns.upload)
    elif ns.cmd == "sql": print(sql_create_pairs() if ns.which == "create-pairs" else sql_ctas_path())
    elif ns.cmd == "athena": P8.athena(sql_create_pairs() if ns.which == "create-pairs" else sql_ctas_path(), ns.out)
    elif ns.cmd == "download": download(ns.out)
    elif ns.cmd == "build": build(ns.path, ns.a5, ns.panel, ns.out)
    elif ns.cmd == "test-spec": test_spec()
    elif ns.cmd == "conformance": conformance(ns.hedged)
    elif ns.cmd == "sort": sort(ns.arm, ns.block, ns.hedged, ns.a5, ns.out_dir, ns.i_have_a_ledger_row, ns.n_trials)
