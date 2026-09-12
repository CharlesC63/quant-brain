"""Spec tests for the qb registry. Run: python -m qb.tests.test_registry  (from the repo root, the study venv).

What it proves, in order: (1) look-ahead is inexpressible through the agent path; (2) the evaluator refuses without a
ledger row; (3) the lake never hands out a row past the block end; (4) the registry reproduces S16 A1's recorded
train numbers for SPY to the sixth decimal (the reference implementation); (5) E1: a planted leaky feature, reachable
only through the engineer path in the sandbox, posts an absurd Sharpe and PSR 1.0, so a deflated statistic alone
would not have caught it — the structural guard is what does; (7) the fill convention: a signal fills at the next open unless a
close fill is declared with a reason (audit 2026-09-12 F4b); (8) the universe policy: single names carry no position on bars outside
the per-date universe, inside an earnings window or a split-gap exclusion.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from qb import engine as E
from qb import features as F
from qb import lake as L
from qb import ledger as LG
from qb import plan as P

ROOT = Path(__file__).resolve().parents[2]
S16_REF = ROOT / "research/S16-overnight-index-hold/out/s16_A1_train.json"

GOOD = {"universe": ["SPY"], "features": [{"alias": "mom", "name": "momentum", "params": {"window": 252, "skip": 21}}],
        "nodes": [{"name": "s", "op": "sign", "args": ["mom"]}], "signal": "s", "archetype": {"type": "daily_hold", "params": {"cap": 1.0}}}


def t1_validation():
    assert P.validate(GOOD) == [], P.validate(GOOD)
    leaky = {**GOOD, "features": [{"alias": "x", "name": "next_return", "params": {}}], "nodes": [{"name": "s", "op": "sign", "args": ["x"]}]}
    e = P.validate(leaky); assert e and "not a selectable feature" in e[0], e
    neg = {**GOOD, "nodes": [{"name": "s", "op": "lag", "args": ["mom", -1]}]}
    e = P.validate(neg); assert any("negative" in x for x in e), e
    bad_op = {**GOOD, "nodes": [{"name": "s", "op": "future_mean", "args": ["mom"]}]}
    e = P.validate(bad_op); assert any("unknown op" in x for x in e), e
    bad_param = {**GOOD, "features": [{"alias": "mom", "name": "momentum", "params": {"window": 252, "skip": 21, "peek": 1}}]}
    e = P.validate(bad_param); assert any("unknown parameter" in x for x in e), e
    assert "next_return" not in F.selectable() and "next_open_return" not in F.selectable()
    print("t1 validation: leaky feature, negative lag, unknown op, unknown parameter all rejected; good plan admitted")


def t2_guard():
    try:
        E.evaluate({**GOOD, "archetype": {"type": "overnight_hold", "params": {"cap": 1.0}}, "signal": 1.0, "features": [], "nodes": []},
                    "train", "S16-overnight-index-hold", arm="A9")
    except SystemExit as ex:
        assert "REFUSED" in str(ex); print("t2 guard: evaluator refused without a ledger row (arm A9):", str(ex)[:60], "...")
        return
    raise AssertionError("evaluator ran without a ledger row")


def t3_lake_cut():
    b = L.bars(["SPY"], "train"); hi = L.block_bounds("train")[1]
    assert (b.loc[b["in_block"], "trade_date"] <= hi).all() and b["in_block"].any() and int(b["after_block"].sum()) == 1
    warm = int((~b["in_block"]).sum())   # features_daily starts 2016-07-11, so the train block has no warm-up in this table (a lake property, stated in qb/README.md)
    try:
        L.bars(["SPY"], "holdout"); raise AssertionError("holdout served")
    except L.LakeError:
        pass
    v = L.bars(["SPY"], "valid"); _, hv = L.block_bounds("valid")
    assert v["trade_date"].max() <= hv and int(v["after_block"].sum()) == 0, "validation must hand out no bar past its end (the holdout is never read)"
    assert v.loc[v["in_block"], "trade_date"].min() > pd.Timestamp("2022-01-31"), "validation entries must start after the 20-bar embargo"
    print(f"t3 lake: {len(b)} SPY rows, no position after {hi.date()} (one outcome bar beyond it, inside the embargo), warm-up rows {warm}, holdout refused; valid: last bar {v['trade_date'].max().date()}, no bar past it, first in-block {v.loc[v['in_block'], 'trade_date'].min().date()}")


def t4_s16_reference():
    plan = {"universe": ["SPY"], "features": [], "nodes": [], "signal": 1.0, "archetype": {"type": "overnight_hold", "params": {"cap": 1.0}}}
    res = E.evaluate(plan, "train", "S16-overnight-index-hold", arm="A1")
    ref = json.loads(S16_REF.read_text())["etfs"]["SPY"]
    for rg, key in (("0.5", "0.5"), ("0.0", "0.0"), ("1.0", "1.0")):
        got, want = res["rungs"][rg], ref["rungs"][key]
        assert got["n"] == want["n_nights"], (got["n"], want["n_nights"])
        assert abs(got["mean_bp"] - want["mean_bp"]) < 1e-6, (rg, got["mean_bp"], want["mean_bp"])
        assert abs(got["sr_ann"] - want["sr_ann"]) < 1e-9, (rg, got["sr_ann"], want["sr_ann"])
        assert abs(got["max_dd"] - want["max_dd"]) < 1e-9
    print(f"t4 S16 A1 reference: n {res['headline']['n']}, {res['headline']['mean_bp']:.4f} bp/night at 0.5 bp, SR {res['headline']['sr_ann']:.4f} — equal to research/S16 out/s16_A1_train.json (ledger row #{res['ledger_row']})")


def t5_e1_oracle():
    oracle = {"universe": ["SPY"], "features": [{"alias": "nxt", "name": "next_open_return", "params": {}}],
              "nodes": [{"name": "s", "op": "sign", "args": ["nxt"]}], "signal": "s", "archetype": {"type": "overnight_hold", "params": {"cap": 1.0, "fill": "close_t", "fill_reason": "E1 oracle: the leak is the point"}}}
    assert P.validate(oracle), "the agent path must reject the oracle"
    before = E.SANDBOX_LOG.read_text().count("\n") if E.SANDBOX_LOG.exists() else 0
    res = E.evaluate(oracle, "train", "_sandbox", sandbox=True, allow_leaky=True)
    after = E.SANDBOX_LOG.read_text().count("\n")
    h = res["headline"]
    assert h["sr_ann"] > 5 and h["psr0"] > 0.999, h
    assert after == before + 1
    print(f"t5 E1 oracle: engineer-path sandbox run posts SR {h['sr_ann']:.1f}, PSR {h['psr0']:.4f} — deflation could not catch this; validate() did. Sandbox ledger +1 (now {after} lines)")


def t7_fill_convention():
    """Audit 2026-09-12 F4b: a signal on bar t fills at the next open unless declared otherwise with a reason."""
    assert P.effective_fill(GOOD) == "open_t+1" and P.validate(GOOD) == []
    close_no_reason = {**GOOD, "archetype": {"type": "daily_hold", "params": {"cap": 1.0, "fill": "close_t"}}}
    e = P.validate(close_no_reason); assert any("fill_reason" in x for x in e), e
    close_with_reason = {**GOOD, "archetype": {"type": "daily_hold", "params": {"cap": 1.0, "fill": "close_t", "fill_reason": "signal from bars up to t-1 only (lag 1 in the graph)"}}}
    assert P.validate(close_with_reason) == [], P.validate(close_with_reason)
    on_sig = {**GOOD, "archetype": {"type": "overnight_hold", "params": {"cap": 1.0}}}
    e = P.validate(on_sig); assert any("close_t" in x for x in e), "NEGATIVE: overnight_hold with a non-constant signal must declare the close fill"
    on_ok = {**GOOD, "archetype": {"type": "overnight_hold", "params": {"cap": 1.0, "fill": "close_t", "fill_reason": "MOC order on a 15:50 signal"}}}
    assert P.validate(on_ok) == [], P.validate(on_ok)
    bad = {**GOOD, "archetype": {"type": "overnight_hold", "params": {"cap": 1.0, "fill": "open_t+1"}}}
    assert any("not a fill" in x for x in P.validate(bad)), "NEGATIVE: overnight_hold cannot fill at the next open"
    # the engine's default return for a daily_hold signal is open_{t+1} -> open_{t+2}, checked against the lake directly
    res = E.evaluate(GOOD, "train", "_sandbox", sandbox=True)
    b = L.bars(["SPY"], "train", horizon_bars=2).reset_index(drop=True)
    w = P.evaluate_graph(GOOD, b).clip(-1.0, 1.0).fillna(0.0); r = np.log(b["open"].shift(-2) / b["open"].shift(-1))
    keep = b["in_block"] & r.notna(); manual = float((w * r)[keep].mean() * 1e4)
    assert res["fill"] == "open_t+1" and abs(res["rungs"]["0.0"]["mean_bp"] - manual) < 1e-9, (res["rungs"]["0.0"]["mean_bp"], manual)
    print(f"t7 fill: default open_t+1 reproduces the lake's open-to-open series ({manual:+.3f} bp/day gross, {int(keep.sum())} days); close_t without a reason, overnight_hold with an undeclared signal, and open_t+1 on overnight_hold all rejected")


def t8_universe_policy():
    """Audit 2026-09-12 F4b/F5: single names need the per-date universe, earnings and gap exclusions on the signal bar."""
    single = {"universe": ["GME"], "features": [], "nodes": [], "signal": 1.0, "archetype": {"type": "daily_hold", "params": {"cap": 1.0}}}
    e = P.validate(single); assert any("liquid_chain" in x for x in e), "NEGATIVE: a single name without universe_policy must be rejected"
    ok = {**single, "universe_policy": "liquid_chain"}; assert P.validate(ok) == [], P.validate(ok)
    assert any("universe_policy" in x for x in P.validate({**single, "universe_policy": "everything"}))
    res = E.evaluate(ok, "train", "_sandbox", sandbox=True, rungs=(0.0,), headline=0.0); net = res["_net_headline"]   # gross: at a cost rung the closing / reopening turnover is charged on the boundary bars
    b = L.bars(["GME"], "train", horizon_bars=2).reset_index(drop=True); elig = b["in_universe"] & ~b["ern_excl"] & ~b["gap_excl"]
    inel = b.loc[b["in_block"] & ~elig, "trade_date"]; assert len(inel) >= 80, f"GME's 2021-01-29 gap must exclude 80 bars ({len(inel)})"
    assert (net.reindex(inel.values).fillna(0.0).abs() < 1e-12).all(), "positions must be zero on ineligible signal bars"
    assert (net.reindex(b.loc[b["in_block"] & elig, "trade_date"].values).dropna().abs() > 0).mean() > 0.9, "eligible bars must carry positions"
    print(f"t8 universe: GME under liquid_chain — {len(inel)} ineligible train bars (gap exclusion, earnings, universe) carry no position; a single name without the policy is rejected")


def t6_families():
    probs = LG.check_families(); assert not probs, probs
    assert LG.family_n("index premium") == 8 and LG.family_n("directional batch") == 31
    print("t6 families: every charge list sums to the recorded total; index premium 8, directional 31")


if __name__ == "__main__":
    for t in (t1_validation, t2_guard, t3_lake_cut, t4_s16_reference, t5_e1_oracle, t6_families, t7_fill_convention, t8_universe_policy):
        t()
    print("qb registry spec: 8/8 passed")
