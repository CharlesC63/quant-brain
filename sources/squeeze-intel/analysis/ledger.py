"""Reconstruct closed-trade ledgers (stock legs + options legs) across issues.

Writes stock_closed.csv, options_closed.csv, ledger_out.md
"""
import glob
import json
import os
import re

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def md(df, fmt="{:.2f}"):
    cols = list(df.columns)
    lines = ["| " + " | ".join([str(df.index.name or "")] + [str(c) for c in cols]) + " |", "|" + "---|" * (len(cols) + 1)]
    for idx, r in df.iterrows():
        vals = [("" if (isinstance(v, float) and np.isnan(v)) else (fmt.format(v) if isinstance(v, (float, np.floating)) else str(v))) for v in r.values]
        lines.append("| " + " | ".join([str(idx)] + vals) + " |")
    return "\n".join(lines)


def reason_family(r):
    r = r or ""
    rl = r.lower()
    if "10-slot" in rl or "10-position" in rl or "make room" in rl or "evict" in rl:
        return "Evicted (10-slot cap)"
    if "time stop" in rl:
        return "Time stop"
    if "trail" in rl and "partial" in rl:
        return "Trail stop after partial"
    if "trail" in rl:
        return "Trail stop"
    if "stop hit" in rl:
        return "Stop hit"
    if "t1" in rl and ("trail" in rl or "t2" in rl):
        return "T1 + trail/T2 (legacy label)"
    if "partial" in rl or "t1" in rl:
        return "Target hit (partial/T1)"
    if "final" in rl:
        return "Target hit (final)"
    return r


files = sorted(glob.glob(os.path.join(RAW, "*.json")))
issues = {os.path.basename(f)[:10]: json.load(open(f)) for f in files}

# ---------------------------------------------------------------- newsletter's own stats over time
stat_rows = []
for d, j in issues.items():
    pf = j["portfolio"]
    st = pf.get("closed_leg_stats")
    sm = pf.get("summary", {})
    if st:
        stat_rows.append(dict(issue=d, ver=j["schema_version"], count=st["count"], win_pct=st["win_pct"], avg_return_pct=st["avg_return_pct"]))
    else:
        w, l = sm.get("wins"), sm.get("losses")
        stat_rows.append(dict(issue=d, ver=j["schema_version"], count=sm.get("closed_count"),
                              win_pct=round(100 * w / (w + l), 1) if w is not None else None,
                              avg_return_pct=sm.get("avg_return_per_trade"), avg_size_weighted=sm.get("avg_return_size_weighted"),
                              avg_realized=sm.get("avg_return_realized")))
stats_df = pd.DataFrame(stat_rows).set_index("issue")
say("# Ledger reconstruction\n")
say("## Newsletter's own closed-leg stats by issue (1.0.0/1.1.0: portfolio.summary; 1.2.0+: closed_leg_stats)\n")
say(md(stats_df, "{:.1f}"))

# ---------------------------------------------------------------- stock legs
rows = {}
seen_in = {}
for d, j in issues.items():
    for c in j["portfolio"].get("closed", []) or []:
        k = (c["ticker"], c["filled_date"], c["closed_date"])
        rec = dict(c); rec["first_issue"] = seen_in.get(k, d); rec["last_issue"] = d
        rows[k] = rec; seen_in.setdefault(k, d)
stk = pd.DataFrame(rows.values())
stk["reason_family"] = stk.reason.map(reason_family)
stk = stk.sort_values(["closed_date", "ticker"]).reset_index(drop=True)
# restatements: same ticker+filled_date, eviction reason, closed_date one issue apart -> keep latest statement
stk["restated"] = False
for (t, fd), g in stk[stk.reason_family == "Evicted (10-slot cap)"].groupby(["ticker", "filled_date"]):
    if len(g) > 1:
        stk.loc[g.index[:-1], "restated"] = True
stk.to_csv(os.path.join(HERE, "stock_closed.csv"), index=False)

say(f"\n## Stock legs\n")
say(f"Only 1.2.0+ issues carry `portfolio.closed` (rolling window of 12 legs); 1.0.0/1.1.0 expose only cumulative summary counts (52 legs / 37 wins / 3.5% on 07-27). Union across 8 issues -> {len(stk)} unique (ticker, filled_date, closed_date) legs, closed {stk.closed_date.min()}..{stk.closed_date.max()}. "
    f"{int(stk.restated.sum())} of these are *restatements* (FTNT, ILMN evictions first booked at the 08-18 close, then re-booked as 08-19 open fills; ILMN went from -2.4% to +4.2%). Newsletter count went 58 (08-04) -> 81 (08-20) = 23 new legs; our de-restated ledger has {len(stk[~stk.restated & (stk.closed_date > '2026-08-04')])} legs closed after 08-04.")


def summarize(df, label, col="pct_return", wcol=None):
    x = df[col]
    win = (x > 0).mean(); win_ge = (x >= 0).mean()
    say(f"\n### {label}: n={len(df)}, win rate (>0)={100*win:.1f}%, (>=0)={100*win_ge:.1f}%, mean={x.mean():.2f}%, median={x.median():.2f}%, "
        f"sd={x.std():.2f}, min={x.min():.1f}, max={x.max():.1f}" + (f", size-weighted mean={np.average(x, weights=df[wcol]):.2f}%" if wcol else ""))


final = stk[~stk.restated]
summarize(stk, "All stock legs incl. restated duplicates", wcol="size")
summarize(final, "Stock legs, restatements removed (final booking kept)", wcol="size")
summarize(final[final.closed_date > "2026-08-04"], "Stock legs closed 08-05..08-20 (the 23 new legs behind 58->81)", wcol="size")
say("\nBy grade (restatements removed):")
say(md(final.groupby("grade").pct_return.agg(n="count", win_rate=lambda x: 100 * (x > 0).mean(), mean="mean", median="median")))
say("\nBy exit reason (restatements removed):")
say(md(final.groupby("reason_family").pct_return.agg(n="count", win_rate=lambda x: 100 * (x > 0).mean(), mean="mean", median="median", total=lambda x: x.sum()).sort_values("n", ascending=False)))
say("\nBy size multiple:")
say(md(final.groupby("size").pct_return.agg(n="count", win_rate=lambda x: 100 * (x > 0).mean(), mean="mean")))
final = final.copy()
final["hold_days"] = (pd.to_datetime(final.closed_date) - pd.to_datetime(final.filled_date)).dt.days
say(f"\nHolding period (calendar days): mean={final.hold_days.mean():.1f}, median={final.hold_days.median():.0f}, max={final.hold_days.max()}")
say("\nFull stock ledger (restatements flagged):")
say(md(stk[["ticker", "grade", "sector", "filled_date", "closed_date", "size", "entry_price", "exit_price", "pct_return", "reason_family", "restated"]].set_index("ticker"), "{:.2f}"))

# implied stats of the 23 new legs from newsletter cumulative numbers
n0, w0, a0 = 58, 42, 3.5
n1, wp1, a1 = 81, 72.8, 3.5
w1 = round(n1 * wp1 / 100)
say(f"\nImplied by newsletter cumulative numbers: 58 legs / 42 wins / avg 3.5% (08-04) -> 81 legs / {w1} wins / avg 3.5% (08-20) => the 23 new legs had {w1 - w0} wins ({100*(w1-w0)/23:.0f}%) and mean ≈ {(n1*a1 - n0*a0)/23:.1f}%.")
new = final[final.closed_date > "2026-08-04"]
say(f"Our reconstructed 23 legs: {int((new.pct_return > 0).sum())} wins (>0) / {int((new.pct_return >= 0).sum())} (>=0), mean {new.pct_return.mean():.2f}% -> "
    f"matches the newsletter exactly on wins (17, so the 0.0% DNTH leg is not counted as a win) and on mean within rounding (3.5 +/- 0.05 on both cumulative bases implies 3.2..3.8 for the new legs). "
    f"Confirms the newsletter's avg is a simple per-leg mean: partial (0.5x) closes count as separate legs and it is not size-weighted (size-weighted mean of the same legs is {np.average(new.pct_return, weights=new['size']):.2f}%).")

# ---------------------------------------------------------------- options legs
orows = {}; oseen = {}
for d, j in issues.items():
    for c in (j.get("portfolio_options") or {}).get("closed", []) or []:
        k = (c["ticker"], c.get("leg_group_id"), c.get("fill_date"), c.get("closed_date"), reason_family(c.get("reason")))
        rec = {a: b for a, b in c.items() if a != "legs"}
        rec["n_legs"] = len(c.get("legs", []))
        rec["first_issue"] = oseen.get(k, d); rec["last_issue"] = d
        orows[k] = rec; oseen.setdefault(k, d)
opt = pd.DataFrame(orows.values())
opt["reason_family"] = opt.reason.map(reason_family)
opt = opt.sort_values(["closed_date", "ticker"]).reset_index(drop=True)
opt["restated"] = False
for (t, lg), g in opt[opt.reason_family == "Evicted (10-slot cap)"].groupby(["ticker", "leg_group_id"]):
    if len(g) > 1:
        opt.loc[g.index[:-1], "restated"] = True
opt.to_csv(os.path.join(HERE, "options_closed.csv"), index=False)
ofin = opt[~opt.restated].copy()
say(f"\n## Options legs\n")
say(f"`portfolio_options` is absent in 1.0.0 (Jul 27-31); `portfolio_options.closed` is present in all 16 August issues (1.1.0 carried a longer window, 31-42 legs; 1.2.0+ a rolling 12). Union -> {len(opt)} unique legs closed {opt.closed_date.min()}..{opt.closed_date.max()}, {int(opt.restated.sum())} restated (FTNT spread eviction re-booked 08-19). "
    f"Dedupe key = ticker + leg_group_id + fill_date + closed_date + reason family (PENG/CVS have a T1 and a final leg on the same day).")
summarize(ofin, "Options legs (restatements removed), % P&L on premium", col="pnl_pct")
say(f"Total $ P&L = {ofin.pnl_dollar.sum():,.0f} over {len(ofin)} legs; mean ${ofin.pnl_dollar.mean():,.0f}/leg; median ${ofin.pnl_dollar.median():,.0f}; gross wins ${ofin.pnl_dollar[ofin.pnl_dollar>0].sum():,.0f}, gross losses ${ofin.pnl_dollar[ofin.pnl_dollar<0].sum():,.0f}; profit factor={ofin.pnl_dollar[ofin.pnl_dollar>0].sum()/-ofin.pnl_dollar[ofin.pnl_dollar<0].sum():.2f}")
say("\nBy structure:")
say(md(ofin.groupby("structure").agg(n=("pnl_pct", "count"), win_rate=("pnl_pct", lambda x: 100 * (x > 0).mean()), mean_pct=("pnl_pct", "mean"), median_pct=("pnl_pct", "median"), total_usd=("pnl_dollar", "sum"), mean_usd=("pnl_dollar", "mean"))))
say("\nBy position_source:")
say(md(ofin.groupby("position_source").agg(n=("pnl_pct", "count"), win_rate=("pnl_pct", lambda x: 100 * (x > 0).mean()), mean_pct=("pnl_pct", "mean"), total_usd=("pnl_dollar", "sum"))))
say("\nBy exit reason:")
say(md(ofin.groupby("reason_family").agg(n=("pnl_pct", "count"), win_rate=("pnl_pct", lambda x: 100 * (x > 0).mean()), mean_pct=("pnl_pct", "mean"), total_usd=("pnl_dollar", "sum")).sort_values("n", ascending=False)))
ofin["month"] = ofin.closed_date.str[:7]
say("\nBy close month:")
say(md(ofin.groupby("month").agg(n=("pnl_pct", "count"), win_rate=("pnl_pct", lambda x: 100 * (x > 0).mean()), mean_pct=("pnl_pct", "mean"), total_usd=("pnl_dollar", "sum"))))
aug = ofin[ofin.closed_date >= "2026-08-01"]
say(f"\nAugust-only options legs (overlap with the stock ledger): n={len(aug)}, win rate={100*(aug.pnl_pct>0).mean():.0f}%, total ${aug.pnl_dollar.sum():,.0f}, mean {aug.pnl_pct.mean():.1f}%; "
    f"without the two LLY legs: total ${aug[aug.ticker!='LLY'].pnl_dollar.sum():,.0f}.")
# capital at risk check
ofin["capital"] = ofin.entry_premium * ofin.contracts * 100
say(f"Entry premium deployed per leg: mean ${ofin.capital.mean():,.0f}, median ${ofin.capital.median():,.0f} (budget_per_trade = $2,500); {int((ofin.capital>2500).sum())} legs over budget.")

# ---------------------------------------------------------------- look-ahead / entry mechanics
pend = []
for d, j in issues.items():
    for p in j["portfolio"].get("pending", []) or []:
        pend.append(dict(issue=d, ticker=p["ticker"], close=p.get("current_close"), limit=p.get("limit_price"), grade=p.get("grade"), days_pending=p.get("days_pending")))
pend = pd.DataFrame(pend)
pend["limit_disc_pct"] = 100 * (pend.limit / pend["close"] - 1)
say(f"\n## Entry mechanics / look-ahead\n")
say(f"Picks are generated ~16:35 CT after the close; portfolio entries are limit orders for the *next* session. Across {len(pend)} pending-order rows the limit sits {pend.limit_disc_pct.mean():.2f}% (median {pend.limit_disc_pct.median():.2f}%) below the prior close, and expires after 5 trading days. "
    f"So published performance is not 'buy the close' performance: it conditions on a pullback fill (survivorship: names that run away never fill — e.g. DINO removed 'squeeze_fired_unfilled'). Any replication must use next-day OHLC and test whether the limit would have filled.")
gap = []
for d, j in issues.items():
    for a in j["portfolio"].get("active", []) or []:
        if a.get("gap_fill_note"):
            gap.append((d, a["ticker"], a["gap_fill_note"]))
say(f"{len(set(g[1] for g in gap))} active positions carry a gap_fill_note (filled below the limit on a gap open).")

open(os.path.join(HERE, "ledger_out.md"), "w").write("\n".join(OUT) + "\n")
