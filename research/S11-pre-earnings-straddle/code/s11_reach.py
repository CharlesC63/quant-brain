"""S11 — the pre-outcome checks of HYPOTHESIS §9: the spread survey (reachability against the S8 cost floor), the announcement
recovery from the IV term-structure kink, the event-rate gate, and test-spec. NO RETURN IS COMPUTED HERE.

    python s11_reach.py test-spec
    python s11_reach.py recover   --panel lake/s1_panel_v1/panel.parquet --events lake/s1_panel_v1/s1b2_events.parquet --out lake/s11/s11_events.parquet
    python s11_reach.py sample    --panel lake/s1_panel_v1/panel.parquet --n 40 --seed 7 --out lake/s11/s11_survey_dates.csv
    python s11_reach.py sql       --dates lake/s11/s11_survey_dates.csv          # the Athena CTAS statement
    python s11_reach.py athena    --dates lake/s11/s11_survey_dates.csv          # run it (workgroup primary; profile by name)
    python s11_reach.py download  --out lake/s11/s11_survey_quotes.parquet
    python s11_reach.py survey    --quotes lake/s11/s11_survey_quotes.parquet --events lake/s1_panel_v1/s1b2_events.parquet --panel P --out research/S11-pre-earnings-straddle/survey.json

Recovery (HYPOTHESIS §2): the kink is ON when event_kink_days is non-null and implied_event_move >= 3%; E = trade_date + event_kink_days
(calendar); consecutive ON days pointing at the same E form a run; d* = the run's last day (the effect is stripped after the
announcement); an event needs a run >= 2 trading days, E - d* <= 10 calendar days, and a start > 20 trading days after the
ticker's previous accepted event. Entry date = the 3rd trading day before d*; DTE at entry = E - entry (calendar) must be 4-10.

Survey (§9 (1)): on the sampled dates, for each in-universe name (close >= 10, dvol21 >= 1e7 on the date) and each listed expiry
with 4 <= dte <= 10, the same-strike pair whose call delta is nearest 0.50 (both legs ask > 0): round-trip cost as a share of the
pair's mid premium at 25% / 50% / 100% of the quoted spread, plus $1/contract/side (4 x $0.01 per share-unit). Pass <=> the median
at 50% among kink-ON names <= 3.0% of premium (the prior's gross per-event return).
"""
from __future__ import annotations
import argparse, csv, hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "S8-cross-sectional-options" / "code"))
import s8_panel as P8   # noqa: E402  BUCKET, DB, PROFILE, athena()

BUCKET, DB, PROFILE = P8.BUCKET, P8.DB, P8.PROFILE
MOVE_MIN, RUN_MIN, E_MAX_DAYS, EXCL_DAYS, LEAD = 0.03, 2, 10, 20, 3
DTE_LO, DTE_HI = 4, 10
MIN_CLOSE, MIN_DVOL = 10.0, 10_000_000.0
BLOCKS = {"train": ("2016-07-01", "2021-12-31"), "valid": ("2022-01-01", "2024-12-31"), "holdout": ("2025-01-01", "2026-06-30")}
COMMISSION = 0.01  # $ per share-unit per contract side ($1/contract)
_OPENED: list[str] = []


# ----------------------------------------------------------------------------- recovery
def recover_runs(df: pd.DataFrame) -> pd.DataFrame:
    """df: one ticker's rows sorted by trade_date with event_kink_days, implied_event_move. Returns accepted events."""
    d = df.reset_index(drop=True)
    on = d["event_kink_days"].notna() & (d["implied_event_move"] >= MOVE_MIN)
    E = d["trade_date"] + pd.to_timedelta(d["event_kink_days"].fillna(0), unit="D")
    events = []; i = 0; n = len(d); last_accept_pos = -10**9
    while i < n:
        if not on.iloc[i]:
            i += 1; continue
        j = i
        while j + 1 < n and on.iloc[j + 1] and E.iloc[j + 1] == E.iloc[i]:
            j += 1
        run_len = j - i + 1; dstar = d["trade_date"].iloc[j]; e = E.iloc[i]
        ok = run_len >= RUN_MIN and (e - dstar).days <= E_MAX_DAYS and (i - last_accept_pos) > EXCL_DAYS
        if ok:
            entry_pos = j - LEAD
            entry = d["trade_date"].iloc[entry_pos] if entry_pos >= 0 else pd.NaT
            dte_entry = (e - entry).days if entry_pos >= 0 else np.nan
            events.append(dict(ticker=d["ticker"].iloc[0], dstar=dstar, E=e, run_len=run_len, entry=entry, dte_entry=dte_entry,
                               move_at_dstar=float(d["implied_event_move"].iloc[j]), in_window=bool(entry_pos >= 0 and DTE_LO <= dte_entry <= DTE_HI)))
            last_accept_pos = i
        i = j + 1
    return pd.DataFrame(events)


def recover(panel: Path, events: Path, out: Path) -> None:
    p = pd.read_parquet(panel, columns=["ticker", "trade_date", "event_kink_days", "implied_event_move", "close"]); _OPENED.append(str(panel))
    p["trade_date"] = pd.to_datetime(p["trade_date"]); p = p.sort_values(["ticker", "trade_date"])
    ev = pd.read_parquet(events, columns=["ticker", "trade_date", "dvol21"]); _OPENED.append(str(events)); ev["trade_date"] = pd.to_datetime(ev["trade_date"])
    p = p.merge(ev, on=["ticker", "trade_date"], how="left")
    allev = pd.concat([recover_runs(g) for _, g in p.groupby("ticker", sort=False)], ignore_index=True)
    liq = p.set_index(["ticker", "trade_date"])[["close", "dvol21"]]
    allev = allev.merge(liq.rename(columns={"close": "close_entry", "dvol21": "dvol21_entry"}), left_on=["ticker", "entry"], right_index=True, how="left")
    allev["universe_entry"] = (allev["close_entry"] >= MIN_CLOSE) & (allev["dvol21_entry"] >= MIN_DVOL)
    allev["year"] = allev["dstar"].dt.year
    out.parent.mkdir(parents=True, exist_ok=True); allev.to_parquet(out, index=False)
    # event-rate gate: events per name-year over names with >= 200 panel days in the year
    days = p.assign(year=p["trade_date"].dt.year).groupby(["ticker", "year"]).size().rename("days").reset_index()
    cnt = allev.groupby(["ticker", "year"]).size().rename("events").reset_index()
    ny = days[days["days"] >= 200].merge(cnt, on=["ticker", "year"], how="left").fillna({"events": 0})
    rate = float(ny["events"].mean())
    rep = dict(events=int(len(allev)), tickers=int(allev["ticker"].nunique()), events_per_name_year=rate, gate_2_5_to_6=bool(2.5 <= rate <= 6.0),
               run_len=allev["run_len"].value_counts().sort_index().to_dict(), e_minus_dstar_days=(allev["E"] - allev["dstar"]).dt.days.value_counts().sort_index().to_dict(),
               dte_entry=allev["dte_entry"].value_counts().sort_index().to_dict(), share_in_window=float(allev["in_window"].mean()),
               share_universe_at_entry=float(allev["universe_entry"].mean()), by_year=allev.groupby("year").size().to_dict(),
               move_at_dstar_quantiles=allev["move_at_dstar"].quantile([.1, .25, .5, .75, .9]).round(4).to_dict(),
               ground_truth={t: allev[(allev["ticker"] == t) & (allev["dstar"].dt.year == y)]["dstar"].dt.strftime("%Y-%m-%d").tolist() for t, y in [("LULU", 2018), ("TSLA", 2018)]},
               traces_2021={t: allev[(allev["ticker"] == t) & (allev["dstar"].dt.year == 2021)]["dstar"].dt.strftime("%Y-%m-%d").tolist() for t in ["AAPL", "NVDA", "TSLA"]},
               hashes=dict(panel=_sha(panel), events=_sha(events), code=_sha(Path(__file__)), out=_sha(out)))
    Path(str(out) + ".meta.json").write_text(json.dumps(rep, indent=1, default=str)); print(json.dumps(rep, indent=1, default=str))


# ----------------------------------------------------------------------------- survey
def sample_dates(panel: Path, n: int, seed: int, out: Path) -> None:
    p = pd.read_parquet(panel, columns=["trade_date", "atm_iv_30d"]); _OPENED.append(str(panel)); p["trade_date"] = pd.to_datetime(p["trade_date"])
    d0, d1 = BLOCKS["train"]; ok = p[(p["trade_date"] >= d0) & (p["trade_date"] <= d1)].groupby("trade_date")["atm_iv_30d"].apply(lambda s: s.notna().mean())
    days = ok[ok > 0.5].index.sort_values(); rng = np.random.default_rng(seed); pick = np.sort(rng.choice(days, size=n, replace=False))
    out.parent.mkdir(parents=True, exist_ok=True); pd.Series(pd.to_datetime(pick).strftime("%Y-%m-%d")).to_csv(out, index=False, header=False)
    print(f"wrote {out}: {n} train dates with an IV surface, seed {seed}; first {pd.Timestamp(pick[0]).date()} last {pd.Timestamp(pick[-1]).date()}")


def sql_ctas(dates: list[str]) -> str:
    dl = ",".join(f"'{d}'" for d in dates); dd = "date_diff('day', date(trade_date), date(expir_date))"
    return (f"CREATE TABLE {DB}.s11_survey_quotes WITH (format = 'PARQUET', write_compression = 'ZSTD', external_location = '{BUCKET}/quant-brain/lake/s11_survey_quotes/', "
            f"bucketed_by = ARRAY['ticker'], bucket_count = 1) AS SELECT ticker, cast(trade_date AS date) AS trade_date, cast(expir_date AS date) AS expir_date, {dd} AS dte, "
            f"strike, option_type, bid, ask, delta, mid_iv FROM {DB}.strikes_top1500_slp WHERE b BETWEEN 0 AND 99 AND trade_date IN ({dl}) "
            f"AND {dd} BETWEEN {DTE_LO} AND {DTE_HI} AND abs(delta) BETWEEN 0.25 AND 0.75 AND option_type IN ('C', 'P')")


def download(out: Path) -> None:
    parts = out.parent / "s11_survey_parts"; parts.mkdir(parents=True, exist_ok=True)
    subprocess.check_call(["aws", "s3", "sync", f"{BUCKET}/quant-brain/lake/s11_survey_quotes/", str(parts), "--profile", PROFILE])
    files = [f for f in sorted(parts.glob("*")) if f.is_file() and not f.name.startswith(".")]
    df = pd.concat([pd.read_parquet(f) for f in files], ignore_index=True); df.to_parquet(out, index=False); print(f"wrote {out}: {len(df):,} rows; sha {_sha(out)}")


def select_pair(chain: pd.DataFrame):
    """Same-strike call/put with call delta nearest 0.50, both legs ask > 0. chain: one (ticker, date, expiry)."""
    c = chain[(chain["option_type"] == "C") & (chain["ask"] > 0)]; p = chain[(chain["option_type"] == "P") & (chain["ask"] > 0)]
    common = np.intersect1d(c["strike"].values, p["strike"].values)
    if len(common) == 0:
        return None
    c = c[c["strike"].isin(common)]; i = int(np.argmin(np.abs(c["delta"].values - 0.5))); k = float(c["strike"].iloc[i])
    cr = c[c["strike"] == k].iloc[0]; pr = p[p["strike"] == k].iloc[0]
    return dict(strike=k, c_bid=cr["bid"], c_ask=cr["ask"], p_bid=pr["bid"], p_ask=pr["ask"], c_delta=cr["delta"])


def cost_shares(c_bid, c_ask, p_bid, p_ask) -> dict:
    """Round-trip cost as a share of the pair's mid premium, entry and exit at the same quotes; plus $1/contract/side (4 sides)."""
    mid = 0.5 * (c_bid + c_ask) + 0.5 * (p_bid + p_ask); spread = (c_ask - c_bid) + (p_ask - p_bid); comm = 4 * COMMISSION
    if not np.isfinite(mid) or mid <= 0:
        return dict(mid_premium=np.nan, spread_share=np.nan, rt_25=np.nan, rt_50=np.nan, rt_100=np.nan)
    return dict(mid_premium=float(mid), spread_share=float(spread / mid), rt_25=float((0.5 * spread + comm) / mid), rt_50=float((spread + comm) / mid), rt_100=float((2 * spread + comm) / mid))


def survey(quotes: Path, events: Path, panel: Path, out: Path) -> None:
    q = pd.read_parquet(quotes); _OPENED.append(str(quotes)); q["trade_date"] = pd.to_datetime(q["trade_date"])
    ev = pd.read_parquet(events, columns=["ticker", "trade_date", "close", "dvol21"]); _OPENED.append(str(events)); ev["trade_date"] = pd.to_datetime(ev["trade_date"])
    k = pd.read_parquet(panel, columns=["ticker", "trade_date", "event_kink_days", "implied_event_move"]); _OPENED.append(str(panel)); k["trade_date"] = pd.to_datetime(k["trade_date"])
    rows = []
    for (t, d, e), g in q.groupby(["ticker", "trade_date", "expir_date"]):
        pr = select_pair(g)
        if pr is None:
            continue
        rows.append(dict(ticker=t, trade_date=d, expir_date=e, dte=int(g["dte"].iloc[0]), **pr, **cost_shares(pr["c_bid"], pr["c_ask"], pr["p_bid"], pr["p_ask"])))
    s = pd.DataFrame(rows).merge(ev, on=["ticker", "trade_date"], how="left").merge(k, on=["ticker", "trade_date"], how="left")
    s = s[(s["close"] >= MIN_CLOSE) & (s["dvol21"] >= MIN_DVOL)].copy()
    s["kink_on"] = s["event_kink_days"].notna() & (s["implied_event_move"] >= MOVE_MIN) & (s["event_kink_days"] <= DTE_HI)
    s["terc"] = s.groupby("trade_date")["dvol21"].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=["low", "mid", "high"]))
    s["year"] = s["trade_date"].dt.year
    def q5(x): return {k: float(v) for k, v in x.quantile([.1, .25, .5, .75, .9]).round(4).items()}
    on = s[s["kink_on"]]
    rep = dict(pairs=int(len(s)), names=int(s["ticker"].nunique()), dates=int(s["trade_date"].nunique()), kink_on_pairs=int(len(on)),
               premium_share_of_spot={"all": q5(s["mid_premium"] / s["close"]), "kink_on": q5(on["mid_premium"] / on["close"])},
               spread_share={"all": q5(s["spread_share"]), "kink_on": q5(on["spread_share"])},
               round_trip={r: {"all": q5(s[r]), "kink_on": q5(on[r])} for r in ("rt_25", "rt_50", "rt_100")},
               kink_on_by_tercile_rt_50={str(t): float(g["rt_50"].median()) for t, g in on.groupby("terc", observed=True)},
               kink_on_by_year_rt_50={int(y): float(g["rt_50"].median()) for y, g in on.groupby("year")},
               kink_on_by_dte_rt_50={int(y): float(g["rt_50"].median()) for y, g in on.groupby("dte")},
               gate=dict(median_rt_50_kink_on=float(on["rt_50"].median()) if len(on) else None, threshold=0.03, passes=bool(len(on) and on["rt_50"].median() <= 0.03)),
               hashes=dict(quotes=_sha(quotes), events=_sha(events), panel=_sha(panel), code=_sha(Path(__file__))))
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(json.dumps(rep, indent=1, default=str)); print(json.dumps(rep, indent=1, default=str))


# ----------------------------------------------------------------------------- test-spec (synthetic only)
def test_spec() -> None:
    results = []
    def rec(name, ok, negative=False): results.append((name, bool(ok), negative)); print(f"[{'PASS' if ok else 'FAIL'}] {'(neg) ' if negative else ''}{name}")
    days = pd.bdate_range("2021-07-01", periods=60)
    def mk(kink, move):
        return pd.DataFrame(dict(ticker="SYN", trade_date=days, event_kink_days=kink, implied_event_move=move, close=100.0))
    # a kink appears 7 days before E, counts down, disappears after d* (the AAPL pattern)
    kink = [np.nan] * 60; move = [np.nan] * 60; E = days[20] + pd.Timedelta(days=3)  # expiry Friday after d* = days[20]
    for i in range(18, 21): kink[i] = (E - days[i]).days; move[i] = 0.045
    ev = recover_runs(mk(kink, move))
    rec("recovery: d* is the run's last day and E the kinked expiry", len(ev) == 1 and ev["dstar"].iloc[0] == days[20] and ev["E"].iloc[0] == E and ev["run_len"].iloc[0] == 3)
    rec("entry is 3 trading days before d*, DTE at entry inside 4-10", ev["entry"].iloc[0] == days[17] and 4 <= ev["dte_entry"].iloc[0] <= 10 and bool(ev["in_window"].iloc[0]))
    # the NVDA pattern: the kink lingers below 3% the day after the announcement -> not part of the run
    kink2 = list(kink); move2 = list(move); kink2[21] = (E - days[21]).days; move2[21] = 0.02
    ev2 = recover_runs(mk(kink2, move2))
    rec("(negative) a lingering kink below 3% the day after is not counted: d* unchanged", len(ev2) == 1 and ev2["dstar"].iloc[0] == days[20], negative=True)
    # a kink that jumps to a later expiry without disappearing is not an event
    kink3 = [np.nan] * 60; move3 = [np.nan] * 60
    for i in range(18, 21): kink3[i] = (E - days[i]).days; move3[i] = 0.045
    E2 = E + pd.Timedelta(days=7)
    for i in range(21, 26): kink3[i] = (E2 - days[i]).days; move3[i] = 0.045
    ev3 = recover_runs(mk(kink3, move3))
    rec("(negative) a second run inside 20 trading days of an accepted event is dropped (the earlier stands)", len(ev3) == 1 and ev3["dstar"].iloc[0] == days[20], negative=True)
    kink4 = [np.nan] * 60; move4 = [np.nan] * 60; kink4[30] = 5; move4[30] = 0.05
    rec("(negative) a one-day run is excluded", len(recover_runs(mk(kink4, move4))) == 0, negative=True)
    kink5 = [np.nan] * 60; move5 = [np.nan] * 60
    for i in range(10, 13): kink5[i] = 25 - i + 10; move5[i] = 0.05   # E - d* = 23 days > 10
    rec("(negative) a run whose expiry is > 10 days past d* is excluded", len(recover_runs(mk(kink5, move5))) == 0, negative=True)
    # two genuine events 40 trading days apart both count
    kink6 = list(kink); move6 = list(move); E6 = days[55] + pd.Timedelta(days=1)
    for i in range(53, 56): kink6[i] = (E6 - days[i]).days; move6[i] = 0.04
    rec("two events > 20 trading days apart are both accepted", len(recover_runs(mk(kink6, move6))) == 2)
    # pair selection and cost arithmetic
    chain = pd.DataFrame(dict(option_type=["C", "C", "C", "P", "P", "P"], strike=[95, 100, 105, 95, 100, 105], bid=[6.0, 2.9, 0.9, 0.8, 2.7, 6.1], ask=[6.4, 3.1, 1.1, 1.0, 2.9, 6.5], delta=[0.72, 0.52, 0.28, -0.28, -0.48, -0.72]))
    pr = select_pair(chain)
    rec("pair: the nearest-0.50 call delta strike (100), not the nearest strike to spot", pr["strike"] == 100.0 and pr["c_bid"] == 2.9 and pr["p_ask"] == 2.9)
    chain2 = chain.copy(); chain2.loc[(chain2.strike == 100) & (chain2.option_type == "P"), "ask"] = 0.0
    rec("(negative) a zero-ask leg is skipped and the next common strike is taken", select_pair(chain2)["strike"] != 100.0, negative=True)
    cs = cost_shares(2.9, 3.1, 2.7, 2.9)   # mid 5.8; spread 0.4; comm 0.04
    rec("cost shares: 50% rung = (spread + comm)/mid; 25% = half the spread; touch = double", abs(cs["rt_50"] - 0.44 / 5.8) < 1e-12 and abs(cs["rt_25"] - 0.24 / 5.8) < 1e-12 and abs(cs["rt_100"] - 0.84 / 5.8) < 1e-12)
    rec("(negative) a zero-premium pair yields NaN shares, not inf", np.isnan(cost_shares(0.0, 0.0, 0.0, 0.0)["rt_50"]), negative=True)
    rec("test-spec opened no lake file", len(_OPENED) == 0)
    n_pass = sum(ok for _, ok, _ in results); n_neg = sum(1 for _, _, ng in results if ng)
    print(f"{n_pass}/{len(results)} passed, {len(results) - n_pass} failed, {n_neg} negative cases -> {'PASS' if n_pass == len(results) else 'FAIL'}")
    if n_pass != len(results):
        sys.exit(1)


def _sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("test-spec")
    r = sub.add_parser("recover"); r.add_argument("--panel", type=Path, required=True); r.add_argument("--events", type=Path, required=True); r.add_argument("--out", type=Path, required=True)
    s = sub.add_parser("sample"); s.add_argument("--panel", type=Path, required=True); s.add_argument("--n", type=int, default=40); s.add_argument("--seed", type=int, default=7); s.add_argument("--out", type=Path, required=True)
    q = sub.add_parser("sql"); q.add_argument("--dates", type=Path, required=True)
    a = sub.add_parser("athena"); a.add_argument("--dates", type=Path, required=True); a.add_argument("--out", default=f"{BUCKET}/quant-brain/athena-results/s11/")
    d = sub.add_parser("download"); d.add_argument("--out", type=Path, required=True)
    v = sub.add_parser("survey"); v.add_argument("--quotes", type=Path, required=True); v.add_argument("--events", type=Path, required=True); v.add_argument("--panel", type=Path, required=True); v.add_argument("--out", type=Path, required=True)
    ns = ap.parse_args()
    if ns.cmd == "test-spec": test_spec()
    elif ns.cmd == "recover": recover(ns.panel, ns.events, ns.out)
    elif ns.cmd == "sample": sample_dates(ns.panel, ns.n, ns.seed, ns.out)
    elif ns.cmd in ("sql", "athena"):
        dates = [l.strip() for l in open(ns.dates) if l.strip()]
        print(sql_ctas(dates)) if ns.cmd == "sql" else P8.athena(sql_ctas(dates), ns.out)
    elif ns.cmd == "download": download(ns.out)
    elif ns.cmd == "survey": survey(ns.quotes, ns.events, ns.panel, ns.out)
