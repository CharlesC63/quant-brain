"""S8 — data layer: monthly-expiration calendar, universe, Athena extraction of straddle quotes, and the A5 panel.

Pre-registration: ../HYPOTHESIS.md (§2 formation rule, §6 data, §9 item (o)); data-mapping Amendment 1 (2026-09-05,
pre-outcome) records how the registered ORATS field vocabulary maps onto the transcoded lake (long-format strikes,
no stockPrice column; spot from the selected pair by put–call parity; exit marked on the expiring pair's own quotes).

    python s8_panel.py calendar                       # monthly expiration dates 2016-07 -> 2026-06 (3rd Friday, or the preceding trading day)
    python s8_panel.py tickers                        # the liquid_chain top-1,500 candidates (S1 rank file, identical to S1 Amendment 1)
    python s8_panel.py sql {unload,create,ctas}       # print the Athena statements (symlink manifest, external table, quotes CTAS)
    python s8_panel.py athena --sql FILE [--out PREFIX]   # run one statement via the `optionsrr` profile and poll to completion
    python s8_panel.py build --quotes lake/s8/s8_straddle_quotes.parquet --panel lake/s1_panel_v1/panel.parquet --out lake/s8/s8_a5_panel.parquet
    python s8_panel.py test-spec

Nothing here computes a return. Returns, sorts and the (o)(3) gate live in s8_portfolio.py.
"""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys, time
from datetime import date
from pathlib import Path
import numpy as np, pandas as pd

BUCKET = "s3://optionsrr-703-research-569016464204"
DB = "quant_brain"
PROFILE = "optionsrr"
RANK = Path(__file__).resolve().parents[2] / "S1-surface-compression" / "code" / "strikes_rank_2016_2026.parquet"
UNIV_TOP = 1500; MIN_CLOSE = 10.0; MIN_DVOL = 10_000_000.0; W_DVOL = 21           # liquid_chain, as S1 Amendment 1
CAL_START, CAL_END = "2016-07-01", "2026-06-30"                                     # formation span (lake edge 2026-06-24)
DTE_LO, DTE_HI = 26, 37                                                              # window that always contains the next monthly
DELTA_LO, DELTA_HI = 0.20, 0.80                                                      # |delta| band pulled at formation (ATM pair always inside)
HV_WIN, HV_MIN, SPLIT_GUARD = 252, 250, float(np.log(1.5))                              # Amendment 2: 12-month HV, >= 250 valid returns, |r| > ln 1.5 = corporate action
COLS = ["ticker", "trade_date", "expir_date", "dte", "strike", "option_type", "bid", "ask", "mid_iv", "delta", "gamma", "vega", "open_interest", "volume"]


# ----------------------------------------------------------------------------- calendar & universe
def third_fridays(start: str, end: str) -> pd.DatetimeIndex:
    return pd.date_range(start, end, freq="WOM-3FRI")

def monthly_expirations(trading_days: pd.DatetimeIndex, start: str = CAL_START, end: str = CAL_END) -> pd.DataFrame:
    """Standard monthly expiration = 3rd Friday; if that is not a trading day (Good Friday, Juneteenth) the preceding trading day.
    Returns one row per month with the formation date and the target (next monthly) expiry."""
    td = pd.DatetimeIndex(sorted(set(trading_days)))
    rows = []
    for f in third_fridays(pd.Timestamp(start) - pd.DateOffset(months=1), pd.Timestamp(end) + pd.DateOffset(months=1)):
        if f in td: d = f
        else:
            prev = td[td < f]
            if len(prev) == 0: continue
            d = prev[-1]
            if (f - d).days > 3: continue                     # not a holiday shift — calendar hole; skip
        rows.append(d)
    ex = pd.DatetimeIndex(rows)
    out = pd.DataFrame({"formation": ex[:-1], "target_expiry": ex[1:]})
    out["dte"] = (out["target_expiry"] - out["formation"]).dt.days
    out = out[(out["formation"] >= start) & (out["formation"] <= end)].reset_index(drop=True)
    return out

def hv252(pn: pd.DataFrame) -> tuple[pd.Series, int]:
    """Amendment 2: annualized std (ddof 1) of the trailing 252 close-to-close log returns per ticker from UNADJUSTED closes;
    a |log return| > ln 1.5 is a split/reverse split and is excluded; NaN unless >= 250 valid returns in the window.
    pn must be sorted by (ticker, trade_date). Returns (hv_252d aligned to pn.index, number of guarded returns)."""
    lr = np.log(pn["close"] / pn.groupby("ticker")["close"].shift(1))
    guard = lr.abs() > SPLIT_GUARD
    lr = lr.mask(guard)
    hv = lr.groupby(pn["ticker"]).transform(lambda x: x.rolling(HV_WIN, min_periods=HV_MIN).std(ddof=1)) * np.sqrt(252.0)
    return hv, int(guard.sum())

def panel_trading_days(panel: Path) -> pd.DatetimeIndex:
    td = pd.read_parquet(panel, columns=["trade_date"])["trade_date"].unique()
    return pd.DatetimeIndex(pd.to_datetime(td)).sort_values()

def top_tickers(n: int = UNIV_TOP) -> list[str]:
    r = pd.read_parquet(RANK).sort_values("rank")
    return r["ticker"].head(n).tolist()


# ----------------------------------------------------------------------------- Athena statements
def sql_unload(tickers: list[str]) -> str:
    tl = ",".join(f"'{t}'" for t in tickers)
    return (f"UNLOAD (SELECT concat('{BUCKET}/historical/', ticker, '/strikes/yyyy=', cast(yyyy AS varchar), '/mm=', lpad(cast(mm AS varchar), 2, '0'), '/', "
            f"ticker, '_strikes_', cast(yyyy AS varchar), '-', lpad(cast(mm AS varchar), 2, '0'), '.parquet') AS path, "
            f"cast(mod(crc32(to_utf8(ticker)), 100) AS integer) AS b FROM {DB}.strikes_universe WHERE ticker IN ({tl}) AND yyyy BETWEEN 2016 AND 2026) "
            f"TO '{BUCKET}/quant-brain/symlinks/strikes_top1500_p/' WITH (format = 'TEXTFILE', compression = 'NONE', partitioned_by = ARRAY['b'])")

def sql_create() -> str:
    return (f"CREATE EXTERNAL TABLE {DB}.strikes_top1500_slp (trade_date string, ticker string, expir_date string, strike double, option_type string, "
            f"bid double, ask double, mid_iv double, delta double, gamma double, theta double, vega double, open_interest bigint, volume bigint) "
            f"PARTITIONED BY (b int) ROW FORMAT SERDE 'org.apache.hadoop.hive.ql.io.parquet.serde.ParquetHiveSerDe' "
            f"STORED AS INPUTFORMAT 'org.apache.hadoop.hive.ql.io.SymlinkTextInputFormat' OUTPUTFORMAT 'org.apache.hadoop.hive.ql.io.HiveIgnoreKeyTextOutputFormat' "
            f"LOCATION '{BUCKET}/quant-brain/symlinks/strikes_top1500_p/' TBLPROPERTIES ('projection.enabled'='true', 'projection.b.type'='integer', "
            f"'projection.b.range'='0,99', 'storage.location.template'='{BUCKET}/quant-brain/symlinks/strikes_top1500_p/b=${{b}}/')")

def sql_ctas(dates: list[str]) -> str:
    dl = ",".join(f"'{d}'" for d in dates)
    dd = "date_diff('day', date(trade_date), date(expir_date))"
    return (f"CREATE TABLE {DB}.s8_straddle_quotes WITH (format = 'PARQUET', write_compression = 'ZSTD', "
            f"external_location = '{BUCKET}/quant-brain/lake/s8_straddle_quotes/', bucketed_by = ARRAY['ticker'], bucket_count = 1) AS "
            f"SELECT ticker, cast(trade_date AS date) AS trade_date, cast(expir_date AS date) AS expir_date, {dd} AS dte, strike, option_type, "
            f"bid, ask, mid_iv, delta, gamma, vega, open_interest, volume FROM {DB}.strikes_top1500_slp WHERE b BETWEEN 0 AND 99 "
            f"AND trade_date IN ({dl}) AND (({dd} BETWEEN {DTE_LO} AND {DTE_HI} AND abs(delta) BETWEEN {DELTA_LO} AND {DELTA_HI}) OR {dd} = 0)")

def athena(sql: str, out_prefix: str, poll: float = 5.0) -> dict:
    """Run one statement in workgroup `primary`, poll, return the execution record. Credentials by profile name only."""
    base = ["aws", "athena", "--profile", PROFILE, "--region", "us-east-1", "--output", "json"]
    qid = json.loads(subprocess.check_output(base + ["start-query-execution", "--query-string", sql, "--work-group", "primary",
                     "--query-execution-context", f"Database={DB}", "--result-configuration", f"OutputLocation={out_prefix}"]))["QueryExecutionId"]
    print("query", qid, flush=True)
    while True:
        q = json.loads(subprocess.check_output(base + ["get-query-execution", "--query-execution-id", qid]))["QueryExecution"]
        st = q["Status"]["State"]
        if st in ("SUCCEEDED", "FAILED", "CANCELLED"):
            s = q.get("Statistics", {})
            print(st, f"scanned {s.get('DataScannedInBytes', 0)/1e9:.2f} GB", f"{s.get('TotalExecutionTimeInMillis', 0)/1000:.0f}s", q["Status"].get("StateChangeReason", ""), flush=True)
            return q
        time.sleep(poll)


# ----------------------------------------------------------------------------- A5 panel (formation rows; no returns)
def _sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()[:16]

def select_pair(chain: pd.DataFrame, target: pd.Timestamp):
    """Same-strike call/put pair at the target expiry whose CALL delta is nearest 0.50 (HYPOTHESIS §2). Both legs must be quoted
    (ask > 0) at that strike; zero-bid legs are returned and flagged, never silently repriced. Returns None if the target expiry is absent."""
    c = chain[(chain["expir_date"] == target) & (chain["option_type"] == "C")]
    p = chain[(chain["expir_date"] == target) & (chain["option_type"] == "P")]
    if c.empty or p.empty: return None
    ks = np.intersect1d(c["strike"].values, p["strike"].values)
    if len(ks) == 0: return None
    c = c[c["strike"].isin(ks)].sort_values("strike"); p = p[p["strike"].isin(ks)].sort_values("strike")
    i = int(np.argmin(np.abs(c["delta"].values - 0.5)))
    cr = c.iloc[i]; pr = p[p["strike"] == cr["strike"]].iloc[0]
    if not (cr["ask"] > 0 and pr["ask"] > 0): return None
    return dict(strike=float(cr["strike"]), c_bid=float(cr["bid"]), c_ask=float(cr["ask"]), p_bid=float(pr["bid"]), p_ask=float(pr["ask"]),
                c_delta=float(cr["delta"]), p_delta=float(pr["delta"]), c_iv=float(cr["mid_iv"]), p_iv=float(pr["mid_iv"]),
                zero_bid=bool(cr["bid"] <= 0 or pr["bid"] <= 0), n_strikes=int(len(ks)))

def settle_pair(chain0: pd.DataFrame, strike: float):
    """Expiration-day quotes of the expiring pair at `strike` (dte = 0). Returns None if either leg is missing."""
    c = chain0[(chain0["option_type"] == "C") & np.isclose(chain0["strike"], strike)]
    p = chain0[(chain0["option_type"] == "P") & np.isclose(chain0["strike"], strike)]
    if c.empty or p.empty: return None
    c, p = c.iloc[0], p.iloc[0]
    return dict(xc_bid=float(c["bid"]), xc_ask=float(c["ask"]), xp_bid=float(p["bid"]), xp_ask=float(p["ask"]))

def build(quotes: Path, panel: Path, out: Path, cal_days: Path | None = None) -> None:
    """cal_days: panel whose trading-day list defines the expiration calendar (defaults to `panel`). The truncation test passes the
    FULL panel here: the exchange holiday calendar is public knowledge, not data, and a truncated day-list cannot see the next third Friday."""
    td = panel_trading_days(cal_days or panel)
    cal = monthly_expirations(td)
    tick = set(top_tickers())
    q = pd.read_parquet(quotes); q["trade_date"] = pd.to_datetime(q["trade_date"]); q["expir_date"] = pd.to_datetime(q["expir_date"])
    q = q[q["ticker"].isin(tick)]
    pn = pd.read_parquet(panel, columns=["ticker", "trade_date", "close", "volume", "iv_rv_gap_30d", "term_slope_30_90", "idio_vol_21d",
                                         "atm_iv_30d", "hv_20d", "event_kink_days", "implied_event_move"])
    pn["trade_date"] = pd.to_datetime(pn["trade_date"]); pn = pn[pn["ticker"].isin(tick)].sort_values(["ticker", "trade_date"])
    pn["dvol21"] = (pn["close"] * pn["volume"]).groupby(pn["ticker"]).transform(lambda s: s.rolling(W_DVOL, min_periods=W_DVOL).mean())
    pn["in_universe"] = (pn["close"] >= MIN_CLOSE) & (pn["dvol21"] >= MIN_DVOL)
    pn["hv_252d"], n_guarded = hv252(pn)
    pn["gs_logHVIV"] = np.log(pn["hv_252d"] / pn["atm_iv_30d"]).where((pn["hv_252d"] > 0) & (pn["atm_iv_30d"] > 0))   # Amendment 2 P1
    close_x = pn[["ticker", "trade_date", "close"]].rename(columns={"trade_date": "target_expiry", "close": "close_x"})   # unadjusted bar close on the expiry date (fallback mark)
    pn = pn[pn["trade_date"].isin(cal["formation"])]
    form = {d: g for d, g in q[q["dte"] > 0].groupby("trade_date")}
    expi = {d: g for d, g in q[q["dte"] == 0].groupby("trade_date")}
    rows = []; miss = dict(no_target_chain=0, no_settle_quote=0)
    for _, m in cal.iterrows():
        f, x = m["formation"], m["target_expiry"]
        names = pn[pn["trade_date"] == f]
        cf = form.get(f); cx = expi.get(x)
        if cf is None: continue
        byt = {t: g for t, g in cf.groupby("ticker")}
        bxt = {t: g for t, g in cx.groupby("ticker")} if cx is not None else {}
        for r in names.itertuples(index=False):
            ch = byt.get(r.ticker)
            if ch is None: miss["no_target_chain"] += 1; continue
            pair = select_pair(ch, x)
            if pair is None: miss["no_target_chain"] += 1; continue
            st = settle_pair(bxt.get(r.ticker, pd.DataFrame(columns=q.columns)), pair["strike"]) if r.ticker in bxt else None
            if st is None: miss["no_settle_quote"] += 1; st = dict(xc_bid=np.nan, xc_ask=np.nan, xp_bid=np.nan, xp_ask=np.nan)
            rows.append(dict(ticker=r.ticker, formation=f, target_expiry=x, dte=int((x - f).days), in_universe=bool(r.in_universe), close=r.close, dvol21=r.dvol21,
                             iv_rv_gap_30d=r.iv_rv_gap_30d, term_slope_30_90=r.term_slope_30_90, idio_vol_21d=r.idio_vol_21d, atm_iv_30d=r.atm_iv_30d, hv_20d=r.hv_20d, hv_252d=r.hv_252d, gs_logHVIV=r.gs_logHVIV,
                             event_kink_days=r.event_kink_days, implied_event_move=r.implied_event_move, **pair, **st))
    df = pd.DataFrame(rows).merge(close_x, on=["ticker", "target_expiry"], how="left")
    df["spot_pcp"] = df["strike"] + (df["c_bid"] + df["c_ask"]) / 2 - (df["p_bid"] + df["p_ask"]) / 2     # put–call parity spot (r = q = 0)
    df.to_parquet(out, index=False)
    meta = dict(quotes_sha256=_sha(quotes), panel_sha256=_sha(panel), rank_sha256=_sha(RANK), code_sha256=_sha(Path(__file__)), rows=int(len(df)),
                months=int(df["formation"].nunique()), in_universe_rows=int(df["in_universe"].sum()), dropped=miss, guarded_returns=n_guarded,
                p1_rows=int(df["gs_logHVIV"].notna().sum()), p1_first_month=str(df.loc[df["gs_logHVIV"].notna(), "formation"].min().date()), built=str(date.today()))
    Path(str(out) + ".meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps(meta, indent=1))


# ----------------------------------------------------------------------------- test-spec (item (o)(2), data layer)
def test_spec() -> None:
    # calendar: 3rd Friday; Good Friday 2022-04-15 -> Thursday 2022-04-14; Juneteenth 2026-06-19 -> 2026-06-18; DTE 28 or 35
    td = pd.bdate_range("2016-01-01", "2026-07-31").difference(pd.DatetimeIndex(["2022-04-15", "2026-06-19", "2019-04-19", "2025-04-18"]))
    cal = monthly_expirations(td)
    assert pd.Timestamp("2022-04-14") in set(cal["formation"]) and pd.Timestamp("2022-04-15") not in set(cal["formation"])
    assert pd.Timestamp("2026-06-18") in set(cal["target_expiry"])
    assert cal["dte"].between(27, 36).all(), cal["dte"].describe()
    assert cal["formation"].min() >= pd.Timestamp(CAL_START) and cal["target_expiry"].max() <= pd.Timestamp("2026-07-31")
    # pair selection: nearest 0.50 DELTA, not nearest-the-money strike; missing target chain -> None; zero-bid flagged not dropped
    T = pd.Timestamp("2021-07-16")
    def mk(rows): return pd.DataFrame(rows, columns=["expir_date", "strike", "option_type", "bid", "ask", "mid_iv", "delta"])
    ch = mk([(T, 100.0, "C", 6.0, 6.2, .3, .62), (T, 100.0, "P", 4.0, 4.2, .3, -.38), (T, 105.0, "C", 3.5, 3.7, .3, .48), (T, 105.0, "P", 6.5, 6.7, .3, -.52),
             (T, 102.0, "C", 5.0, 5.2, .3, .55), (T, 102.0, "P", 5.0, 5.2, .3, -.45)])
    sel = select_pair(ch, T); assert sel["strike"] == 105.0, sel                                   # 0.48 is nearest 0.50; 102 is nearest spot(≈102) but 0.55 is farther
    assert select_pair(ch, pd.Timestamp("2021-08-20")) is None                                    # NEGATIVE: target expiry absent -> excluded, never ranked
    ch2 = ch.copy(); ch2.loc[(ch2["strike"] == 105.0) & (ch2["option_type"] == "P"), "bid"] = 0.0
    sel2 = select_pair(ch2, T); assert sel2["zero_bid"] is True and sel2["strike"] == 105.0        # zero-bid leg flagged (counted), not repriced
    ch3 = ch.copy(); ch3 = ch3[~((ch3["strike"] == 105.0) & (ch3["option_type"] == "P"))]         # NEGATIVE: unpaired strike is not selectable
    assert select_pair(ch3, T)["strike"] == 102.0
    # settlement: expiring pair at the selected strike; missing leg -> None
    x = mk([(T, 105.0, "C", 2.10, 2.20, .5, 1.0), (T, 105.0, "P", 0.00, 0.01, .5, 0.0)])
    assert settle_pair(x, 105.0)["xc_bid"] == 2.10 and settle_pair(x, 100.0) is None
    # Amendment 2 — HV_252 construction: constant-vol closes -> sigma*sqrt(252); a split day is guarded; NaN before 250 valid returns
    rng = np.random.default_rng(11); n = 600; sig = 0.02
    lr = rng.normal(0, sig, n); px = 100 * np.exp(np.cumsum(lr)); dates = pd.bdate_range("2015-01-01", periods=n)
    pnA = pd.DataFrame(dict(ticker="A", trade_date=dates, close=px)); pnB = pnA.assign(ticker="B", close=np.where(np.arange(n) >= 400, px / 4.0, px))   # B: 4:1 split at row 400
    pn = pd.concat([pnA, pnB], ignore_index=True).sort_values(["ticker", "trade_date"]).reset_index(drop=True)
    hv, ng = hv252(pn)
    a = hv[pn["ticker"] == "A"].reset_index(drop=True); bb = hv[pn["ticker"] == "B"].reset_index(drop=True)
    assert a.iloc[:250].isna().all() and a.iloc[252:].notna().all() and abs(a.iloc[-1] / (sig * np.sqrt(252)) - 1) < 0.15
    assert ng == 1 and abs(bb.iloc[-1] / a.iloc[-1] - 1) < 0.02, (ng, a.iloc[-1], bb.iloc[-1])     # the split day is excluded: B's HV equals A's up to the one dropped return
    pnC = pnB.copy(); pnC["close"] = np.where(np.arange(n) >= 400, px / 4.0, px) ; hv_unguarded = np.log(pnC["close"] / pnC["close"].shift(1)).rolling(252, min_periods=250).std(ddof=1).iloc[-1] * np.sqrt(252)
    assert hv_unguarded > 2 * a.iloc[-1]                                                         # NEGATIVE: without the guard the split inflates HV_252 several-fold
    print("test-spec OK: 15 checks (5 negative)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("calendar"); c.add_argument("--panel", type=Path, default=Path("lake/s1_panel_v1/panel.parquet"))
    sub.add_parser("tickers")
    s = sub.add_parser("sql"); s.add_argument("which", choices=["unload", "create", "ctas"]); s.add_argument("--panel", type=Path, default=Path("lake/s1_panel_v1/panel.parquet"))
    a = sub.add_parser("athena"); a.add_argument("--sql", type=Path, required=True); a.add_argument("--out", default=f"{BUCKET}/quant-brain/athena-results/s8/")
    b = sub.add_parser("build"); b.add_argument("--quotes", type=Path, required=True); b.add_argument("--panel", type=Path, required=True); b.add_argument("--out", type=Path, required=True); b.add_argument("--calendar-panel", type=Path, default=None)
    sub.add_parser("test-spec")
    ns = ap.parse_args()
    if ns.cmd == "calendar":
        cal = monthly_expirations(panel_trading_days(ns.panel)); print(cal.to_string()); print("months", len(cal), "| dte counts", cal["dte"].value_counts().to_dict())
    elif ns.cmd == "tickers":
        t = top_tickers(); print(len(t), "tickers; first", t[:10], "| rank file", _sha(RANK))
    elif ns.cmd == "sql":
        if ns.which == "unload": print(sql_unload(top_tickers()))
        elif ns.which == "create": print(sql_create())
        else:
            cal = monthly_expirations(panel_trading_days(ns.panel)); dates = sorted(set(cal["formation"].dt.strftime("%Y-%m-%d")) | set(cal["target_expiry"].dt.strftime("%Y-%m-%d")))
            print(sql_ctas(dates))
    elif ns.cmd == "athena":
        athena(ns.sql.read_text(), ns.out)
    elif ns.cmd == "build":
        build(ns.quotes, ns.panel, ns.out, ns.calendar_panel)
    else:
        test_spec()
