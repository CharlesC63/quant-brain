"""qb.lake — the only door to the frozen research lake for registry-built strategies.

Every accessor takes a block name and refuses to return a row dated after that block's end. The holdout is not a
block this module knows about; asking for it raises. Data leaves this module already cut, so a feature or signal
built on top of it cannot see past the block by construction.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FEATURES_DAILY = ROOT / "lake/features/features_daily.parquet"      # split-adjusted OHLC, the universe feature table (S12 rebuild)
CBOE_WIDE = ROOT / "research/S4-regime-classifier/data/cboe_wide.parquet"
SPOT_S2 = ROOT / "lake/s2/s2_gamma_regime_v2.parquet"

BLOCKS = {"train": ("2016-07-01", "2021-12-31"), "valid": ("2022-01-01", "2024-12-31")}
EMBARGO_BARS = 20          # validation starts EMBARGO_BARS trading days after the train block ends (every study on features_daily)
WARMUP_BARS = 300          # rows before the block start that features may look back over (never forward)


class LakeError(RuntimeError):
    pass


def block_bounds(block: str) -> tuple[pd.Timestamp, pd.Timestamp]:
    if block not in BLOCKS:
        raise LakeError(f"unknown block {block!r}; the holdout is opened by the operator outside this module")
    lo, hi = BLOCKS[block]
    return pd.Timestamp(lo), pd.Timestamp(hi)


def bars(tickers: list[str], block: str, columns: tuple[str, ...] = ("open", "high", "low", "close", "volume", "adj_factor", "in_universe", "ern_excl", "gap_excl"), horizon_bars: int = 1) -> pd.DataFrame:
    """Daily bars for `tickers` up to the block's end plus, for train only, `horizon_bars` trading days after it inside the embargo
    window (for the outcome of a position entered on the last in-block day; never for a signal); for valid nothing past the block end
    (the holdout is never read). WARMUP_BARS of history before the start.
    Columns: ticker, trade_date, <columns>, in_block (bool), after_block (bool). No position may be dated after the `in_universe`, `ern_excl`, `gap_excl` are the feature table's per-date universe,
    earnings-window and split-gap flags (the engine applies them under universe_policy 'liquid_chain').
    block end: the engine only takes positions where in_block is true."""
    lo, hi = block_bounds(block)
    f = pd.read_parquet(FEATURES_DAILY, columns=["ticker", "trade_date", *columns], filters=[("ticker", "in", list(tickers))])
    f["trade_date"] = pd.to_datetime(f["trade_date"])
    full_cal = np.array(sorted(f["trade_date"].unique()))
    k_hi = int(np.searchsorted(full_cal, np.datetime64(hi), side="right"))
    # outcome bars past the block end: train may read into its embargo window (never beyond it); valid reads none — the holdout is
    # never read (data audit 2026-09-12, F3)
    extra = min(horizon_bars, EMBARGO_BARS) if block == "train" else 0
    hi_ext = pd.Timestamp(full_cal[min(k_hi + extra, len(full_cal)) - 1]) if len(full_cal) else hi
    f = f[f["trade_date"] <= hi_ext].sort_values(["ticker", "trade_date"]).reset_index(drop=True)
    cal = np.array(sorted(f["trade_date"].unique()))
    start_i = max(0, int(np.searchsorted(cal, np.datetime64(lo))) - WARMUP_BARS)
    f = f[f["trade_date"] >= cal[start_i]].reset_index(drop=True)
    f["in_block"] = (f["trade_date"] >= lo) & (f["trade_date"] <= hi)
    f["after_block"] = f["trade_date"] > hi
    if block == "valid":   # the embargo after train, as S15/S16/S18 apply it
        tcal = np.array(sorted(pd.read_parquet(FEATURES_DAILY, columns=["trade_date"])["trade_date"].unique()))
        k = int(np.searchsorted(tcal, np.datetime64(pd.Timestamp(BLOCKS["train"][1]))))
        first_ok = pd.Timestamp(tcal[min(k + EMBARGO_BARS, len(tcal) - 1)])
        f["in_block"] = f["in_block"] & (f["trade_date"] > first_ok)
    assert not (f["in_block"] & f["after_block"]).any()
    return f


def cboe(block: str) -> pd.DataFrame:
    """VIX, VIX3M, VVIX, SKEW closes up to the block end (index: event_date)."""
    _, hi = block_bounds(block)
    w = pd.read_parquet(CBOE_WIDE); w.index = pd.to_datetime(w.index)
    return w[w.index <= hi].sort_index()


def spot(ticker: str, block: str) -> pd.Series:
    """The 15:46 spot used by S2/S7 for `ticker`, up to the block end."""
    _, hi = block_bounds(block)
    s = pd.read_parquet(SPOT_S2, columns=["ticker", "trade_date", "spot"])
    s = s[s["ticker"] == ticker].copy(); s["trade_date"] = pd.to_datetime(s["trade_date"])
    s = s[s["trade_date"] <= hi]
    return s.set_index("trade_date")["spot"].sort_index()
