"""qb.plan — a strategy as a declarative, validated plan (no generated code).

    plan = {
      "universe": ["SPY"],
      "features": [{"alias": "mom", "name": "momentum", "params": {"window": 252, "skip": 21}}],
      "nodes":    [{"name": "s", "op": "sign", "args": ["mom"]}],           # ops over aliases/nodes; lag(k) needs k >= 0
      "signal":   "s",                                                       # or a constant like 1.0
      "archetype": {"type": "daily_hold", "params": {"cap": 1.0}},
    }

validate() returns a list of structured errors and an empty list means the plan is admissible: every feature is in
the selectable registry with parameters inside its schema, every node references something that exists earlier,
every lag is non-negative, the archetype and its knobs are on the allow-list. Look-ahead is inexpressible here
because the only way to see a later bar is a negative lag or a leaky feature, and both are rejected.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import features as F

OPS = {
    "const": (0, "a constant, args=[value]"), "add": (2, ""), "sub": (2, ""), "mul": (2, ""), "div": (2, ""),
    "gt": (2, ""), "lt": (2, ""), "and": (2, ""), "or": (2, ""), "not": (1, ""), "neg": (1, ""), "sign": (1, ""), "abs": (1, ""),
    "clip": (3, "args=[x, lo, hi]"), "lag": (2, "args=[x, k>=0]"), "rolling_mean": (2, "args=[x, window]"),
    "rolling_max": (2, "args=[x, window]"), "rolling_min": (2, "args=[x, window]"), "where": (3, "args=[cond, a, b]"),
}
ARCHETYPES = {
    "overnight_hold": {"cap": (float, 0.0, 3.0)},                      # position from close t to open t+1, sized by the signal (fill is close_t by nature)
    "daily_hold": {"cap": (float, 0.0, 3.0)},                          # signal at close t; fill "open_t+1" (default): open t+1 -> open t+2; "close_t": close t -> close t+1
    "vol_target": {"cap": (float, 0.0, 3.0), "target_var": (float, 1e-4, 1.0), "window": (int, 5, 500), "base": (str, "", "")},
}
# Fill convention (data audit 2026-09-12, F4b): a signal computed on bar t fills at the NEXT open unless the plan says otherwise and
# gives a reason (template (k)). overnight_hold enters at the close by definition, so a non-constant signal there must declare
# fill "close_t" with a reason (the signal has to be computable before the close). Constant signals have no information set.
FILLS = ("open_t+1", "close_t")
# Universe policy (audit F4b / F5): named ETF lists run as they are; any other name needs the per-date universe (close >= $10, 21-day
# dollar volume >= $10M, chain-bearing that day), the earnings exclusion and the split-gap exclusion applied to the signal bar.
UNIVERSE_POLICIES = ("named", "liquid_chain")
ETF_ALLOWLIST = frozenset(["SPY", "QQQ", "IWM", "TLT", "IEF", "UUP", "HYG", "GLD", "XLF", "XLK", "XLE", "XLU", "XLP", "XLY", "XLV", "XLI", "XLB", "RSP", "DIA"])


def effective_fill(plan: dict) -> str:
    arch = plan.get("archetype", {})
    if arch.get("type") == "overnight_hold": return "close_t"
    return arch.get("params", {}).get("fill", "open_t+1")


def universe_policy(plan: dict) -> str:
    return plan.get("universe_policy", "named")


def validate(plan: dict, allow_leaky: bool = False) -> list[str]:
    errs: list[str] = []
    if not isinstance(plan.get("universe"), list) or not plan["universe"]:
        errs.append("universe: a non-empty list of tickers is required")
    pol = universe_policy(plan)
    if pol not in UNIVERSE_POLICIES:
        errs.append(f"universe_policy: {pol!r} is not one of {UNIVERSE_POLICIES}")
    elif pol == "named":
        outside = [t for t in (plan.get("universe") or []) if t not in ETF_ALLOWLIST]
        if outside:
            errs.append(f"universe: {outside[:5]} are not on the ETF allow-list — single names need universe_policy 'liquid_chain' (per-date universe, earnings and gap exclusion on the signal bar)")
    names: set[str] = set()
    sel = F.selectable()
    for i, f in enumerate(plan.get("features", [])):
        alias, name, params = f.get("alias"), f.get("name"), f.get("params", {})
        if not alias or alias in names:
            errs.append(f"features[{i}]: alias missing or duplicate ({alias!r})")
        if name not in sel:
            if allow_leaky and name in F._REGISTRY:
                pass
            else:
                errs.append(f"features[{i}]: {name!r} is not a selectable feature (allowed: {sorted(sel)})"); continue
        errs += [f"features[{i}]: {e}" for e in F.validate_params(F.spec(name), params)]
        if alias: names.add(alias)
    for i, n in enumerate(plan.get("nodes", [])):
        nm, op, args = n.get("name"), n.get("op"), n.get("args", [])
        if not nm or nm in names:
            errs.append(f"nodes[{i}]: name missing or duplicate ({nm!r})"); continue
        if op not in OPS:
            errs.append(f"nodes[{i}] {nm}: unknown op {op!r} (allowed: {sorted(OPS)})"); names.add(nm); continue
        arity, _ = OPS[op]
        if op == "const":
            if len(args) != 1 or not isinstance(args[0], (int, float)) or isinstance(args[0], bool):
                errs.append(f"nodes[{i}] {nm}: const needs one numeric arg")
        else:
            if len(args) != arity:
                errs.append(f"nodes[{i}] {nm}: {op} takes {arity} args, got {len(args)}")
            for j, a in enumerate(args):
                is_num_slot = (op in ("clip",) and j > 0) or (op in ("lag", "rolling_mean", "rolling_max", "rolling_min") and j == 1)
                if is_num_slot:
                    if not isinstance(a, (int, float)) or isinstance(a, bool):
                        errs.append(f"nodes[{i}] {nm}: arg {j} must be numeric")
                    elif op == "lag" and a < 0:
                        errs.append(f"nodes[{i}] {nm}: lag {a} is negative — look-ahead is not expressible")
                    elif op.startswith("rolling") and (a < 1 or int(a) != a):
                        errs.append(f"nodes[{i}] {nm}: window must be a positive integer")
                elif isinstance(a, str):
                    if a not in names:
                        errs.append(f"nodes[{i}] {nm}: reference {a!r} not defined earlier")
                elif not isinstance(a, (int, float)) or isinstance(a, bool):
                    errs.append(f"nodes[{i}] {nm}: arg {j} must be a reference or a number")
        names.add(nm)
    sig = plan.get("signal")
    if isinstance(sig, str):
        if sig not in names:
            errs.append(f"signal: {sig!r} is not a defined feature or node")
    elif not isinstance(sig, (int, float)) or isinstance(sig, bool):
        errs.append("signal: must be a node/feature name or a number")
    arch = plan.get("archetype", {})
    if arch.get("type") not in ARCHETYPES:
        errs.append(f"archetype: unknown type {arch.get('type')!r} (allowed: {sorted(ARCHETYPES)})")
    else:
        schema = ARCHETYPES[arch["type"]]; params = arch.get("params", {})
        fill, reason = params.get("fill"), params.get("fill_reason", "")
        if fill is not None and fill not in FILLS:
            errs.append(f"archetype.fill: {fill!r} is not one of {FILLS}")
        elif arch["type"] == "overnight_hold":
            if fill == "open_t+1":
                errs.append("archetype.fill: overnight_hold enters at the close by definition; 'open_t+1' is not a fill for it")
            elif plan.get("features") and fill != "close_t":
                errs.append("archetype.fill: overnight_hold with a non-constant signal enters at the close of the signal bar — declare fill 'close_t' and a fill_reason saying why the signal is known before the close (template (k))")
            elif fill == "close_t" and not (isinstance(reason, str) and reason.strip()):
                errs.append("archetype.fill_reason: 'close_t' needs a stated reason")
        elif fill == "close_t" and not (isinstance(reason, str) and reason.strip()):
            errs.append("archetype.fill_reason: 'close_t' fills the signal bar's own close — a one-bar execution look-ahead unless the signal is known before the close; state the reason or use the default 'open_t+1' (template (k))")
        for k, v in params.items():
            if k in ("fill", "fill_reason"):
                if k == "fill_reason" and not isinstance(v, str): errs.append("archetype.fill_reason: must be a string")
                continue
            if k not in schema:
                errs.append(f"archetype.{k}: unknown knob (allowed: {sorted(schema) + ['fill', 'fill_reason']})"); continue
            typ, lo, hi = schema[k]
            if typ is str:
                if not isinstance(v, str) or (v and v not in names):
                    errs.append(f"archetype.{k}: must name a defined feature or node")
            elif not isinstance(v, (int, float)) or isinstance(v, bool) or not (lo <= v <= hi):
                errs.append(f"archetype.{k}: {v!r} not a number in [{lo}, {hi}]")
    return errs


def evaluate_graph(plan: dict, g: pd.DataFrame, allow_leaky: bool = False) -> pd.Series:
    """Compute the plan's signal for one ticker's bar frame. Assumes validate() passed."""
    env: dict[str, pd.Series] = {}
    for f in plan.get("features", []):
        env[f["alias"]] = F.compute(f["name"], g, f.get("params", {}), allow_leaky=allow_leaky)
    idx = g.index

    def val(a):
        return env[a] if isinstance(a, str) else pd.Series(float(a), index=idx)

    for n in plan.get("nodes", []):
        op, args = n["op"], n.get("args", [])
        if op == "const": r = pd.Series(float(args[0]), index=idx)
        elif op == "add": r = val(args[0]) + val(args[1])
        elif op == "sub": r = val(args[0]) - val(args[1])
        elif op == "mul": r = val(args[0]) * val(args[1])
        elif op == "div": r = val(args[0]) / val(args[1]).replace(0.0, np.nan)
        elif op == "gt": r = (val(args[0]) > val(args[1])).astype(float)
        elif op == "lt": r = (val(args[0]) < val(args[1])).astype(float)
        elif op == "and": r = ((val(args[0]) > 0) & (val(args[1]) > 0)).astype(float)
        elif op == "or": r = ((val(args[0]) > 0) | (val(args[1]) > 0)).astype(float)
        elif op == "not": r = (~(val(args[0]) > 0)).astype(float)
        elif op == "neg": r = -val(args[0])
        elif op == "sign": r = np.sign(val(args[0]))
        elif op == "abs": r = val(args[0]).abs()
        elif op == "clip": r = val(args[0]).clip(float(args[1]), float(args[2]))
        elif op == "lag": r = val(args[0]).shift(int(args[1]))
        elif op == "rolling_mean": r = val(args[0]).rolling(int(args[1]), min_periods=int(args[1])).mean()
        elif op == "rolling_max": r = val(args[0]).rolling(int(args[1]), min_periods=int(args[1])).max()
        elif op == "rolling_min": r = val(args[0]).rolling(int(args[1]), min_periods=int(args[1])).min()
        elif op == "where": r = val(args[1]).where(val(args[0]) > 0, val(args[2]))
        else: raise ValueError(op)
        env[n["name"]] = r
    sig = plan["signal"]
    return env[sig] if isinstance(sig, str) else pd.Series(float(sig), index=idx)
