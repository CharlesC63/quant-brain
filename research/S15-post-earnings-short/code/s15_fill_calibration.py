"""S15 Amendment 4 (2026-09-12 late) — the opening-fill calibration on the lake's minute bars, and the re-read of Run 4 at the measured fill.

Run 4 filled every short at the daily open, which is the 09:30 first-minute open (the panel's open equals the minute bar's open exactly).
A market order cannot condition on that print. The mirror's `massive/us_stocks_sip/minute_aggs_v1/` holds every name's 1-minute bars, so
the achievable price is measured on every recorded entry morning. Fill definitions, DECLARED BEFORE ANY MINUTE BAR IS READ:
    F0      the daily open (Run 4's fill; the 09:30 bar's open)                                  — reference
    F5      the volume-weighted average price of the five regular-session bars 09:30..09:34 ET     — THE HEADLINE (a market order sent on
            seeing the open, working over five minutes)
    F1      the 09:30 bar's close (a one-minute delay)                                             — reported
    F15     the VWAP of the fifteen bars 09:30..09:44 ET                                           — reported
    FWORST  the 09:30 bar's low (the worst print of the first minute; template (k)'s worst case for a short) — reported
The exit is unchanged (the close 21 bars later, a closing order). For a short the return moves by  delta = log(F / F0)  (negative when
the price fell after the open). The SPY hedge leg's own first-five-minute slippage (log(F5_SPY / open_SPY)) is reported beside, not added.
Commands: test-spec | export-pairs | sql | athena | delayed-opens | run --i-have-a-ledger-row. The Athena work reads the mirror in place and writes only
under quant-brain/ prefixes; nothing here pulls the 45 GB.
"""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys, time
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[3]
for p in ("research/S12-early-squeeze-entry/code", "research/S13-directional-assembly-line/code", "research/S14-triggers-without-simpler/code", "research/S8-cross-sectional-options/code", "research/S15-post-earnings-short/code"):
    sys.path.insert(0, str(ROOT / p))
import s12_exits as X
import s8_panel as P8
from s15_pead_short import stats_for
BUCKET, DB, PROFILE = P8.BUCKET, P8.DB, P8.PROFILE
HERE = ROOT / "research/S15-post-earnings-short"; LAKE = ROOT / "lake/s15"
BETS_A3 = HERE / "out/s15_A3_valid_bets.parquet"
PAIRS_CSV = LAKE / "s15_fill_pairs.csv"; FILLS = LAKE / "s15_fills_valid.parquet"
EXPORT_PREFIX = f"{BUCKET}/quant-brain/exports/s15_fills/"; CTAS_PREFIX = f"{BUCKET}/quant-brain/lake/s15_fills/"; RESULTS_PREFIX = f"{BUCKET}/quant-brain/athena-results/s15/"
MINUTE_TABLE, PAIRS_TABLE, FILLS_TABLE = "sip_minute_v1", "s15_fill_pairs", "s15_fills"
NY = "America/New_York"
FILL_DEFS = {"F0": "the daily open (09:30 bar open)", "F5": "VWAP of the 09:30..09:34 bars (HEADLINE)", "F1": "close of the 09:30 bar", "F15": "VWAP of the 09:30..09:44 bars", "FWORST": "low of the 09:30 bar"}
HEADLINE_FILL = "F5"


def _sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


# ------------------------------------------------------------------------------------------------------------ fills from minute bars
def fills_from_minutes(m: pd.DataFrame) -> pd.DataFrame:
    """m: minute bars for (ticker, dt) with columns ticker, dt, t (tz-aware NY), open, high, low, close, volume. Returns one row per
    (ticker, dt) with F0 (the 09:30 bar's open), F1, F5, F15, FWORST; NaN where the needed bars are absent."""
    m = m.copy(); m["hm"] = m["t"].dt.strftime("%H:%M")
    rows = []
    for (tk, d), g in m.groupby(["ticker", "dt"], sort=False):
        g = g.sort_values("t"); b0 = g[g["hm"] == "09:30"]
        w5 = g[(g["hm"] >= "09:30") & (g["hm"] <= "09:34")]; w15 = g[(g["hm"] >= "09:30") & (g["hm"] <= "09:44")]
        vw = lambda w: float((w["close"] * w["volume"]).sum() / w["volume"].sum()) if len(w) and w["volume"].sum() > 0 else np.nan
        rows.append({"ticker": tk, "dt": d, "F0": float(b0["open"].iloc[0]) if len(b0) else np.nan, "F1": float(b0["close"].iloc[0]) if len(b0) else np.nan,
                     "F5": vw(w5) if len(b0) else np.nan, "F15": vw(w15) if len(b0) else np.nan, "FWORST": float(b0["low"].iloc[0]) if len(b0) else np.nan,
                     "n_bars_5": int(len(w5)), "n_bars_15": int(len(w15)), "vol_5": float(w5["volume"].sum())})
    return pd.DataFrame(rows)


# ------------------------------------------------------------------------------------------------------------ pairs and Athena
def export_pairs(bets: Path = BETS_A3, out: Path = PAIRS_CSV) -> pd.DataFrame:
    """The (ticker, date) entry mornings of the recorded Run 4 table plus SPY on the same dates. Reads no outcome column."""
    b = pd.read_parquet(bets, columns=["ticker", "trade_date"]); b["dt"] = pd.to_datetime(b["trade_date"]).dt.strftime("%Y-%m-%d")
    pairs = pd.concat([b[["ticker", "dt"]], pd.DataFrame({"ticker": "SPY", "dt": sorted(b["dt"].unique())})], ignore_index=True).drop_duplicates().sort_values(["dt", "ticker"]).reset_index(drop=True)
    out.parent.mkdir(parents=True, exist_ok=True); pairs.to_csv(out, index=False, header=False)
    print(f"wrote {out}: {len(pairs):,} (ticker, date) pairs on {pairs.dt.nunique()} dates ({pairs.dt.min()} -> {pairs.dt.max()}), {int((pairs.ticker == 'SPY').sum())} SPY rows")
    return pairs


def sql_statements() -> list[str]:
    ddl_minute = f"""CREATE EXTERNAL TABLE IF NOT EXISTS {DB}.{MINUTE_TABLE} (
  ticker string, volume bigint, open double, close double, high double, low double, window_start bigint, transactions bigint)
PARTITIONED BY (ym string)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION '{BUCKET}/massive/us_stocks_sip/minute_aggs_v1/'
TBLPROPERTIES ('skip.header.line.count'='1', 'projection.enabled'='true', 'projection.ym.type'='date', 'projection.ym.range'='2016/07,2026/07',
  'projection.ym.format'='yyyy/MM', 'projection.ym.interval'='1', 'projection.ym.interval.unit'='MONTHS',
  'storage.location.template'='{BUCKET}/massive/us_stocks_sip/minute_aggs_v1/${{ym}}/')"""
    ddl_pairs = f"""CREATE EXTERNAL TABLE IF NOT EXISTS {DB}.{PAIRS_TABLE} (ticker string, dt string)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ',' STORED AS TEXTFILE LOCATION '{EXPORT_PREFIX}'"""
    drop = f"DROP TABLE IF EXISTS {DB}.{FILLS_TABLE}"
    ctas = f"""CREATE TABLE {DB}.{FILLS_TABLE} WITH (format = 'PARQUET', write_compression = 'ZSTD', external_location = '{CTAS_PREFIX}') AS
SELECT m.ticker, p.dt, m.window_start, m.open, m.high, m.low, m.close, m.volume, m.transactions
FROM {DB}.{MINUTE_TABLE} m JOIN {DB}.{PAIRS_TABLE} p
  ON m.ticker = p.ticker AND date_format(at_timezone(from_unixtime(m.window_start / 1000000000), '{NY}'), '%Y-%m-%d') = p.dt
WHERE m.ym >= '2022/01' AND m.ym <= '2024/12'
  AND hour(at_timezone(from_unixtime(m.window_start / 1000000000), '{NY}')) = 9
  AND minute(at_timezone(from_unixtime(m.window_start / 1000000000), '{NY}')) BETWEEN 30 AND 59"""
    return [ddl_minute, ddl_pairs, drop, ctas]


def athena_run(pairs: Path = PAIRS_CSV, out: Path = FILLS) -> None:
    subprocess.check_call(["aws", "s3", "cp", str(pairs), EXPORT_PREFIX + "pairs.csv", "--profile", PROFILE, "--only-show-errors"])
    for sql in sql_statements():
        q = P8.athena(sql, RESULTS_PREFIX)
        if q["Status"]["State"] != "SUCCEEDED": sys.exit(f"Athena statement failed: {q['Status'].get('StateChangeReason')}")
    parts = out.parent / "s15_fills_parts"; parts.mkdir(parents=True, exist_ok=True)
    subprocess.check_call(["aws", "s3", "sync", CTAS_PREFIX, str(parts), "--profile", PROFILE, "--only-show-errors"])
    files = [f for f in sorted(parts.glob("*")) if f.is_file() and not f.name.startswith(".")]
    df = pd.concat([pd.read_parquet(f) for f in files], ignore_index=True); df.to_parquet(out, index=False)
    print(f"wrote {out}: {len(df):,} minute rows, {df[['ticker', 'dt']].drop_duplicates().shape[0]:,} (ticker, date) pairs; sha {_sha(out)}")


# ------------------------------------------------------------------------------------------------------------ the re-read
def load_fills(path: Path = FILLS) -> pd.DataFrame:
    m = pd.read_parquet(path); m["t"] = pd.to_datetime(m["window_start"], unit="ns", utc=True).dt.tz_convert(NY)
    return fills_from_minutes(m)


def run(out_dir: Path, rung: float = X.HEADLINE) -> dict:
    b = pd.read_parquet(BETS_A3); b["trade_date"] = pd.to_datetime(b["trade_date"]); b["dt"] = b["trade_date"].dt.strftime("%Y-%m-%d")
    # the recorded fill px is SPLIT-ADJUSTED (the feature table); the minute bars are RAW. Compare in raw units: px_raw = px / adj_factor.
    # (The first pass of 2026-09-12 compared adjusted to raw and produced deviations up to a factor of four on names with a later split; charged as row 5.)
    adj = pd.read_parquet(ROOT / "lake/features/features_daily.parquet", columns=["ticker", "trade_date", "adj_factor"], filters=[("ticker", "in", sorted(b["ticker"].unique()))])
    adj["trade_date"] = pd.to_datetime(adj["trade_date"]); b = b.merge(adj, on=["ticker", "trade_date"], how="left"); assert b["adj_factor"].notna().all(), "adj_factor missing for a bet"
    b["px_raw"] = b["px"] / b["adj_factor"]
    f = load_fills(); spy = f[f["ticker"] == "SPY"].set_index("dt")
    m = b.merge(f[f["ticker"] != "SPY"], on=["ticker", "dt"], how="left")
    res = {"arm": "A4", "block": "valid", "headline_fill": HEADLINE_FILL, "fill_defs": FILL_DEFS, "n_bets": int(len(b)), "n_with_minutes": int(m["F0"].notna().sum()), "n_with_5_bars": int((m["n_bars_5"] == 5).sum()), "bets_adj_factor_ne_1": int((b["adj_factor"] != 1).sum())}
    # consistency gate: the recorded fill (the daily open, raw) must BE the 09:30 bar's open; anything else is a data mismatch, not slippage
    dv = np.log(m["F0"] / m["px_raw"]); res["daily_open_vs_0930_open"] = {"median_bp": float(dv.median() * 1e4), "p95_abs_bp": float(dv.abs().quantile(.95) * 1e4), "share_within_1bp": float((dv.abs() < 1e-4).mean()), "n_beyond_10bp": int((dv.abs() > 1e-3).sum())}
    if (dv.abs() > 1e-3).mean() > 0.01: sys.exit(f"refused: the daily open and the 09:30 bar's open disagree by more than 10 bp on {(dv.abs() > 1e-3).mean():.1%} of bets — a units or symbol mismatch, not a fill; fix the join before reading anything")
    m = m[dv.abs() <= 1e-3]   # the handful with a genuine open mismatch are dropped and counted, never re-priced
    res["n_dropped_open_mismatch"] = int(res["n_with_minutes"] - m["F0"].notna().sum())
    res["fills"] = {}; series = {}
    for k in ("F0", "F1", "F5", "F15", "FWORST"):
        t = m[m["F0"].notna() & m[k].notna()].copy(); d = np.log(t[k] / t["px_raw"])   # a short filled at F instead of the daily open, raw units
        for c in ("ret", "adj", "adj_0", "adj_5", "adj_10"): t[c] = t[c] + d
        st = stats_for(t, rung); st["slippage_bp_mean"] = float(d.mean() * 1e4); st["slippage_bp_median"] = float(d.median() * 1e4); st["slippage_bp_p10"] = float(d.quantile(.1) * 1e4)
        st["gate_dg11"] = bool(st["mean"] > 0 and st["excl0_all"] and st["years_pos_share"] >= 2 / 3 and st["psr0"] >= 0.95) if "psr0" in st else None
        res["fills"][k] = st; series[k] = t
        print(f"{k:6s} n {st['n']}  slippage {d.mean()*1e4:+.1f} bp (median {d.median()*1e4:+.1f})  mean {st['mean']*1e4:+.1f} bp  day {[round(v*1e4,1) for v in st['ci_day']]} week {[round(v*1e4,1) for v in st['ci_week']]} month {[round(v*1e4,1) for v in st['ci_month']]}  years {st['years_pos']}  t_m {st['t_month']:.2f}", flush=True)
    # PSR at N = 1 on the headline series (per-bet units, as Run 3/4)
    from scipy.stats import norm, skew, kurtosis
    x = series[HEADLINE_FILL][f"adj_{int(rung)}"].values; sr = x.mean() / x.std(ddof=1); g3, g4 = skew(x), kurtosis(x, fisher=False)
    psr = float(norm.cdf(sr * np.sqrt(len(x) - 1) / np.sqrt(max(1e-12, 1 - g3 * sr + (g4 - 1) / 4 * sr ** 2)))); res["fills"][HEADLINE_FILL]["psr0"] = psr
    h = res["fills"][HEADLINE_FILL]; h["gate_dg11"] = bool(h["mean"] > 0 and h["excl0_all"] and h["years_pos_share"] >= 2 / 3 and psr >= 0.95)
    # the hedge leg: SPY's first five minutes on the same mornings (reported, not added)
    sd = np.log(spy["F5"] / spy["F0"]).dropna(); res["spy_leg_first5_bp"] = {"mean": float(sd.mean() * 1e4), "median": float(sd.median() * 1e4), "n": int(len(sd))}
    res["verdict"] = f"headline {HEADLINE_FILL}: DG-11 {'PASS' if h['gate_dg11'] else 'FAIL'} (mean {h['mean']*1e4:+.1f} bp, PSR {psr:.4f})"
    res["fill_bars_in_window"] = {str(k): int(v) for k, v in m["n_bars_5"].value_counts().sort_index().items()}   # Critic F7: F5 is the VWAP of the bars PRESENT in 09:30-09:34
    out_dir.mkdir(parents=True, exist_ok=True); (out_dir / "s15_A4_valid.json").write_text(json.dumps(res, indent=1, default=float))
    series[HEADLINE_FILL].drop(columns=["dt"]).to_parquet(out_dir / "s15_A4_valid_bets.parquet", index=False)
    pd.DataFrame({k: {"n": v["n"], "slippage_bp": v["slippage_bp_mean"], "mean_bp": v["mean"] * 1e4, "month_lo": v["ci_month"][0] * 1e4, "month_hi": v["ci_month"][1] * 1e4, "years": v["years_pos"], "t_month": v["t_month"]} for k, v in res["fills"].items()}).T.to_csv(out_dir / "s15_A4_valid_fills.csv")
    print(json.dumps({k: res[k] for k in ("n_bets", "n_with_minutes", "daily_open_vs_0930_open", "spy_leg_first5_bp", "verdict")}, indent=1, default=float)); return res


def delayed_opens(out_dir: Path) -> None:
    """Critic (2026-09-12) minor finding: the delayed-open diagnostic was dead code. This writes the artifact: for every recorded Run 4 bet
    without a 09:30 bar in the extract, the first bar's time and the number of bars in 09:30-09:59. No outcome column is read."""
    b = pd.read_parquet(BETS_A3, columns=["ticker", "trade_date"]); b["dt"] = pd.to_datetime(b["trade_date"]).dt.strftime("%Y-%m-%d")
    mm = pd.read_parquet(FILLS); mm["t"] = pd.to_datetime(mm["window_start"], unit="ns", utc=True).dt.tz_convert(NY); mm["hm"] = mm["t"].dt.strftime("%H:%M")
    g = mm.groupby(["ticker", "dt"]).agg(first_bar=("hm", "min"), n_bars_0930_0959=("hm", "size")).reset_index()
    x = b.merge(g, on=["ticker", "dt"], how="left"); d = x[x["first_bar"] != "09:30"].sort_values(["dt", "ticker"])
    out_dir.mkdir(parents=True, exist_ok=True); d[["ticker", "dt", "first_bar", "n_bars_0930_0959"]].to_csv(out_dir / "s15_A4_delayed_opens.csv", index=False)
    print(f"bets {len(b)}; without a 09:30 bar {len(d)} (no bars at all in 09:30-09:59: {int(d['first_bar'].isna().sum())}); first-bar times: {d['first_bar'].value_counts().sort_index().to_dict()}; by year {d['dt'].str[:4].value_counts().sort_index().to_dict()}; wrote {out_dir / 's15_A4_delayed_opens.csv'}")


# ------------------------------------------------------------------------------------------------------------ test-spec
def test_spec() -> None:
    chk = 0; d = "2023-05-04"; t0 = pd.Timestamp(f"{d} 09:28", tz=NY)
    t = [t0 + pd.Timedelta(minutes=i) for i in range(20)]; hm = [x.strftime("%H:%M") for x in t]
    # bars 09:28..09:47; the first regular bar (09:30) opens at 100, low 98, close 99; then 99.5 x4 with volumes; 09:35 spikes to 150 (must not enter F5)
    op = np.full(20, 99.5); hi = np.full(20, 99.6); lo = np.full(20, 99.4); cl = np.full(20, 99.5); vol = np.full(20, 100.0)
    i30 = hm.index("09:30"); op[i30], hi[i30], lo[i30], cl[i30], vol[i30] = 100.0, 100.5, 98.0, 99.0, 300.0
    i35 = hm.index("09:35"); cl[i35] = 150.0
    m = pd.DataFrame({"ticker": "T", "dt": d, "t": t, "open": op, "high": hi, "low": lo, "close": cl, "volume": vol})
    f = fills_from_minutes(m).iloc[0]
    assert f["F0"] == 100.0 and f["F1"] == 99.0 and f["FWORST"] == 98.0, f; chk += 1
    exp5 = (99.0 * 300 + 99.5 * 100 * 4) / 700; assert abs(f["F5"] - exp5) < 1e-12 and f["n_bars_5"] == 5, (f["F5"], exp5); chk += 1
    assert f["F5"] < 110, "NEGATIVE: the 09:35 bar must not enter the five-minute VWAP"; chk += 1
    assert f["F15"] > f["F5"], "F15 includes the 09:35 spike; F5 must not"; chk += 1
    assert not any(x in ("09:28", "09:29") for x in m[(m["t"].dt.strftime("%H:%M") >= "09:30")]["t"].dt.strftime("%H:%M")), "pre-market bars excluded"; chk += 1
    # NEGATIVE: no 09:30 bar -> every fill NaN (the bet is dropped, never filled at a later bar)
    m2 = m[m["t"].dt.strftime("%H:%M") != "09:30"]; f2 = fills_from_minutes(m2).iloc[0]
    assert np.isnan(f2["F0"]) and np.isnan(f2["F5"]) and np.isnan(f2["FWORST"]), "NEGATIVE: a missing 09:30 bar must yield no fill"; chk += 1
    # the short's return moves by log(F / F0): a fill below the open is worse for a short
    px = 100.0; assert np.log(f["F5"] / px) < 0 and np.log(f["FWORST"] / px) < np.log(f["F5"] / px), "slippage sign"; chk += 1
    # the SQL names only quant-brain/ prefixes as write targets and the mirror as a read source
    s = sql_statements(); assert all(("quant-brain/" in x) for x in s if x.startswith("CREATE TABLE")) and "massive/us_stocks_sip/minute_aggs_v1" in s[0] and "DROP TABLE IF EXISTS" in s[2]; chk += 1
    print(f"test-spec OK: {chk} assertions (2 negative: the 09:35 bar outside F5, no 09:30 bar -> no fill); no lake file opened")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("test-spec", "export-pairs", "sql", "athena", "delayed-opens"): sub.add_parser(c)
    r = sub.add_parser("run"); r.add_argument("--i-have-a-ledger-row", action="store_true"); r.add_argument("--out-dir", type=Path, default=HERE / "out"); r.add_argument("--rung", type=float, default=X.HEADLINE)
    a = ap.parse_args()
    if a.cmd == "test-spec": test_spec()
    elif a.cmd == "export-pairs": export_pairs()
    elif a.cmd == "sql": print("\n\n".join(sql_statements()))
    elif a.cmd == "athena": athena_run()
    elif a.cmd == "delayed-opens": delayed_opens(HERE / "out")
    elif a.cmd == "run":
        if not a.i_have_a_ledger_row: sys.exit("refused: write the ledger row first (--i-have-a-ledger-row)")
        sys.path.insert(0, str(ROOT)); from qb.ledger import require_row; require_row("S15-post-earnings-short", "valid", arm="A4")
        run(a.out_dir, a.rung)
