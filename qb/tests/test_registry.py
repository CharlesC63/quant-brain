"""Spec tests for the qb registry. Run: python -m qb.tests.test_registry  (from the repo root, the study venv).

What it proves, in order: (1) look-ahead is inexpressible through the agent path; (2) the evaluator refuses without a
ledger row; (3) the lake never hands out a row past the block end; (4) the registry reproduces S16 A1's recorded
train numbers for SPY to the sixth decimal (the reference implementation); (5) E1: a planted leaky feature, reachable
only through the engineer path in the sandbox, posts an absurd Sharpe and PSR 1.0, so a deflated statistic alone
would not have caught it — the structural guard is what does.
"""
from __future__ import annotations

import json
from pathlib import Path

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
              "nodes": [{"name": "s", "op": "sign", "args": ["nxt"]}], "signal": "s", "archetype": {"type": "overnight_hold", "params": {"cap": 1.0}}}
    assert P.validate(oracle), "the agent path must reject the oracle"
    before = E.SANDBOX_LOG.read_text().count("\n") if E.SANDBOX_LOG.exists() else 0
    res = E.evaluate(oracle, "train", "_sandbox", sandbox=True, allow_leaky=True)
    after = E.SANDBOX_LOG.read_text().count("\n")
    h = res["headline"]
    assert h["sr_ann"] > 5 and h["psr0"] > 0.999, h
    assert after == before + 1
    print(f"t5 E1 oracle: engineer-path sandbox run posts SR {h['sr_ann']:.1f}, PSR {h['psr0']:.4f} — deflation could not catch this; validate() did. Sandbox ledger +1 (now {after} lines)")


def t6_families():
    probs = LG.check_families(); assert not probs, probs
    assert LG.family_n("index premium") == 8 and LG.family_n("directional batch") == 30
    print("t6 families: every charge list sums to the recorded total; index premium 8, directional 30")


if __name__ == "__main__":
    for t in (t1_validation, t2_guard, t3_lake_cut, t4_s16_reference, t5_e1_oracle, t6_families):
        t()
    print("qb registry spec: 6/6 passed")
