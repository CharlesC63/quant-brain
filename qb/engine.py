"""qb.engine — the deterministic evaluator. It is the only function that turns a plan into an outcome, and it
refuses to run without a ledger row (or, in the sandbox, without writing its own trial record first).

    evaluate(plan, block, study, arm=None, cid=None)      registered evaluation; needs research/<study>/TRIAL_LEDGER.md row
    evaluate(plan, block, "_sandbox", sandbox=True)       design-window evaluation; every call is appended to
                                                          lake/sandbox_trials.jsonl (the search ledger), never to RESULTS

Costs are charged per unit of notional traded at each rung in basis points per side. Archetypes:
    overnight_hold  position w_t from the signal at close t, held to open t+1; cost 2 × rung × |w_t| per night
    daily_hold      position w_t from the signal at close t; fill "open_t+1" (default): held open t+1 -> open t+2;
                    fill "close_t" (declared, with a reason): held close t -> close t+1; cost rung × |w_t − w_{t−1}|
    vol_target      w_t = clip(target_var / realized_var_window, 0, cap) × base signal; same fills as daily_hold
Universe policy (plan["universe_policy"]): "named" (ETF lists) takes every bar; "liquid_chain" zeroes the position on any
signal bar outside the per-date universe, inside an earnings window or inside a split-gap exclusion (audit 2026-09-12, F4b).
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from . import lake as L
from . import ledger as LG
from . import outcomes as O
from . import plan as P

ROOT = Path(__file__).resolve().parents[1]
SANDBOX_LOG = ROOT / "lake" / "sandbox_trials.jsonl"
RUNGS = (0.0, 0.5, 1.0)          # bp per side
HEADLINE = 0.5


def plan_hash(plan: dict) -> str:
    return hashlib.sha256(json.dumps(plan, sort_keys=True).encode()).hexdigest()[:16]


def _weights(plan: dict, g: pd.DataFrame, allow_leaky: bool) -> pd.Series:
    arch = plan["archetype"]; params = arch.get("params", {}); cap = float(params.get("cap", 1.0))
    sig = P.evaluate_graph(plan, g, allow_leaky=allow_leaky)
    if arch["type"] == "vol_target":
        rv = 252.0 * np.log(g["close"] / g["close"].shift(1)).rolling(int(params.get("window", 21)), min_periods=int(params.get("window", 21))).var(ddof=1)
        scale = (float(params.get("target_var", 0.16 ** 2)) / rv).clip(0.0, cap)
        base = sig if params.get("base") else pd.Series(1.0, index=g.index)
        return (scale * base).fillna(0.0)
    return sig.clip(-cap, cap).fillna(0.0)


def _returns(plan: dict, g: pd.DataFrame) -> pd.Series:
    if plan["archetype"]["type"] == "overnight_hold":
        return np.log(g["open"].shift(-1) / g["close"])
    if P.effective_fill(plan) == "open_t+1":
        return np.log(g["open"].shift(-2) / g["open"].shift(-1))      # decided at close t, entered at the next open, held one full day open to open
    return np.log(g["close"].shift(-1) / g["close"])


def _eligible(plan: dict, g: pd.DataFrame) -> pd.Series:
    if P.universe_policy(plan) != "liquid_chain":
        return pd.Series(True, index=g.index)
    return g["in_universe"].astype(bool) & ~g["ern_excl"].astype(bool) & ~g["gap_excl"].astype(bool)


def _net(plan: dict, w: pd.Series, r: pd.Series, rung_bp: float) -> pd.Series:
    c = rung_bp / 1e4
    if plan["archetype"]["type"] == "overnight_hold":
        return w * r - 2 * c * w.abs()
    turnover = (w - w.shift(1).fillna(0.0)).abs()
    return w * r - c * turnover


def evaluate(plan: dict, block: str, study: str, arm: str | None = None, cid: str | None = None,
             rungs: tuple[float, ...] = RUNGS, headline: float = HEADLINE, sandbox: bool = False, allow_leaky: bool = False) -> dict:
    if allow_leaky and not sandbox:
        raise PermissionError("leaky features may only be evaluated in the sandbox, and only through this engineer path")
    if sandbox:
        if study != "_sandbox":
            raise ValueError("sandbox evaluations must name the study '_sandbox'")
        SANDBOX_LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(SANDBOX_LOG, "a") as f:      # the search ledger: written BEFORE the outcome exists
            f.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "plan": plan_hash(plan), "block": block, "leaky": allow_leaky}) + "\n")
        row = None
    else:
        row = LG.require_row(study, block, arm, cid)
    errs = P.validate(plan, allow_leaky=allow_leaky)
    if errs:
        raise ValueError("plan rejected: " + " | ".join(errs))
    fill = P.effective_fill(plan); policy = P.universe_policy(plan)
    bars = L.bars(plan["universe"], block, horizon_bars=2 if fill == "open_t+1" else 1)
    per_ticker = {}
    for t, g in bars.groupby("ticker", sort=False):
        g = g.reset_index(drop=True)
        w = _weights(plan, g, allow_leaky).where(_eligible(plan, g), 0.0); r = _returns(plan, g)
        keep = g["in_block"].values & r.notna().values
        per_ticker[t] = pd.DataFrame({rg: _net(plan, w, r, rg).values[keep] for rg in rungs}, index=g["trade_date"].values[keep])
    # equal-weight across the universe on each date (a one-name universe is just that name)
    stacked = pd.concat(per_ticker, names=["ticker", "trade_date"])
    port = stacked.groupby(level="trade_date").mean().sort_index()
    out = {"study": study, "block": block, "arm": arm, "sandbox": sandbox, "plan_hash": plan_hash(plan), "ledger_row": (row.n if row else None),
           "fill": fill, "universe_policy": policy, "n_names": len(per_ticker), "rungs": {str(rg): O.summarize(port[rg]) for rg in rungs}, "headline_rung_bp": headline}
    out["headline"] = out["rungs"][str(headline)]
    out["_net_headline"] = port[headline]           # for candidate matrices / PBO; not serialised
    return out


def serialisable(res: dict) -> dict:
    return {k: v for k, v in res.items() if not k.startswith("_")}
