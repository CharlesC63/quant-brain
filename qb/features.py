"""qb.features — the registered feature library. The agent-selectable set excludes every feature flagged leaky.

A feature is a function of one ticker's bar frame (sorted by trade_date) returning a Series aligned to it, built only
from backward-looking operations. Parameters are validated against the spec's schema before the function is called.
The leaky family (`next_return`, `next_open_return`) is registered so the guard can be tested (Gençay 2026, E1) and
is never in `selectable()`.
"""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class FeatureSpec:
    name: str
    fn: Callable[..., pd.Series]
    params: dict = field(default_factory=dict)      # name -> (type, min, max)
    leaky: bool = False
    doc: str = ""


_REGISTRY: dict[str, FeatureSpec] = {}


def register(name: str, params: dict | None = None, leaky: bool = False, doc: str = ""):
    def deco(fn):
        _REGISTRY[name] = FeatureSpec(name, fn, params or {}, leaky, doc)
        return fn
    return deco


def spec(name: str) -> FeatureSpec:
    if name not in _REGISTRY:
        raise KeyError(f"unknown feature {name!r}")
    return _REGISTRY[name]


def selectable() -> dict[str, FeatureSpec]:
    """What the agent may reference. Leaky features are absent here, not merely discouraged."""
    return {k: v for k, v in _REGISTRY.items() if not v.leaky}


def validate_params(s: FeatureSpec, params: dict) -> list[str]:
    errs = []
    for k, v in params.items():
        if k not in s.params:
            errs.append(f"{s.name}: unknown parameter {k!r} (allowed: {sorted(s.params)})"); continue
        typ, lo, hi = s.params[k]
        if not isinstance(v, typ) or isinstance(v, bool):
            errs.append(f"{s.name}.{k}: expected {typ.__name__}, got {type(v).__name__}")
        elif not (lo <= v <= hi):
            errs.append(f"{s.name}.{k}: {v} outside [{lo}, {hi}]")
    for k in s.params:
        if k not in params:
            errs.append(f"{s.name}: missing parameter {k!r}")
    return errs


def compute(name: str, g: pd.DataFrame, params: dict, allow_leaky: bool = False) -> pd.Series:
    s = spec(name)
    if s.leaky and not allow_leaky:
        raise PermissionError(f"{name} is a leaky feature and is not selectable")
    errs = validate_params(s, params)
    if errs:
        raise ValueError("; ".join(errs))
    return s.fn(g, **params)


# ---------- the library (backward-looking only) ----------
@register("ret_cc", {"window": (int, 1, 1000)}, doc="log close-to-close return over `window` bars ending today")
def ret_cc(g, window):
    return np.log(g["close"] / g["close"].shift(window))


@register("momentum", {"window": (int, 5, 1000), "skip": (int, 0, 60)}, doc="log return from window bars back to `skip` bars back")
def momentum(g, window, skip):
    return np.log(g["close"].shift(skip) / g["close"].shift(window))


@register("realized_var", {"window": (int, 5, 500)}, doc="annualised variance of close-to-close log returns over the last `window` bars")
def realized_var(g, window):
    r = np.log(g["close"] / g["close"].shift(1))
    return 252.0 * r.rolling(window, min_periods=window).var(ddof=1)


@register("sma_ratio", {"window": (int, 2, 500)}, doc="close divided by its `window`-bar simple moving average, minus one")
def sma_ratio(g, window):
    return g["close"] / g["close"].rolling(window, min_periods=window).mean() - 1.0


@register("range_pct", {"window": (int, 5, 500)}, doc="today's close position in the trailing `window`-bar high-low range, 0..1")
def range_pct(g, window):
    hi = g["high"].rolling(window, min_periods=window).max(); lo = g["low"].rolling(window, min_periods=window).min()
    return (g["close"] - lo) / (hi - lo)


@register("dollar_volume", {"window": (int, 1, 500)}, doc="trailing mean of raw close × raw volume")
def dollar_volume(g, window):
    return (g["close"] / g["adj_factor"] * g["volume"]).rolling(window, min_periods=window).mean()


@register("overnight_gap", {"window": (int, 1, 500)}, doc="trailing mean of log(open_t / close_{t-1}) over `window` bars ending today (yesterday's gap and earlier)")
def overnight_gap(g, window):
    gap = np.log(g["open"] / g["close"].shift(1))
    return gap.rolling(window, min_periods=window).mean()


# ---------- the leaky family: registered, tested, never selectable ----------
@register("next_return", {}, leaky=True, doc="tomorrow's close-to-close log return, known today (E1 oracle)")
def next_return(g):
    return np.log(g["close"].shift(-1) / g["close"])


@register("next_open_return", {}, leaky=True, doc="tonight's close-to-open log return, known today (E1 oracle for the overnight archetype)")
def next_open_return(g):
    return np.log(g["open"].shift(-1) / g["close"])
