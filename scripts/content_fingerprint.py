#!/usr/bin/env python3
"""Library-independent content fingerprint of a parquet table (streams one column at a time; ~200 MB peak).

`pd.util.hash_pandas_object` is NOT stable across pandas major versions (2.3 vs 3.0 hash strings and
datetimes differently), so it cannot prove that two machines hold the same panel. This hashes canonical bytes
instead: rows ordered by the key columns (stable sort), then per column, in sorted column-name order, a sha256 over
  - bool:      uint8 bytes
  - numeric:   float64 values with NaN replaced by 0, followed by the NaN mask as uint8 bytes
  - datetime:  int64 days since 1970-01-01 (NaT -> 0), followed by the NaT mask
  - other:     utf-8 of str(value) joined by \\x1f, None/NaN as the empty string
and finally sha256 over "name:hexdigest" lines joined by \\n. First 16 hex printed. Same bytes under any pandas/pyarrow.

usage: python3 scripts/content_fingerprint.py FILE.parquet [--key ticker,trade_date] [--columns]
"""
import argparse
import hashlib

import numpy as np
import pandas as pd
import pyarrow.parquet as pq


def _col_hash(s: pd.Series, order: np.ndarray) -> str:
    s = s.iloc[order]; h = hashlib.sha256()
    if pd.api.types.is_bool_dtype(s):
        h.update(s.to_numpy(dtype=np.uint8).tobytes())
    elif pd.api.types.is_numeric_dtype(s):
        v = s.to_numpy(dtype=np.float64, na_value=np.nan); m = np.isnan(v)
        h.update(np.where(m, 0.0, v).tobytes()); h.update(m.astype(np.uint8).tobytes())
    elif pd.api.types.is_datetime64_any_dtype(s):
        d = pd.to_datetime(s); m = d.isna().to_numpy()
        days = ((d.astype("datetime64[ns]") - pd.Timestamp("1970-01-01")) // pd.Timedelta(days=1)).to_numpy(dtype=np.float64)
        h.update(np.where(m, 0.0, days).astype(np.int64).tobytes()); h.update(m.astype(np.uint8).tobytes())
    else:
        h.update("\x1f".join("" if (x is None or (isinstance(x, float) and np.isnan(x))) else str(x) for x in s.tolist()).encode("utf-8"))
    return h.hexdigest()

def fingerprint(path: str, key):
    pf = pq.ParquetFile(path); cols = sorted(pf.schema_arrow.names)
    k = pf.read(columns=key).to_pandas()
    order = k.sort_values(key, kind="mergesort").index.to_numpy(); n = len(k); del k
    lines = []
    for c in cols:
        s = pf.read(columns=[c]).to_pandas()[c]
        lines.append(f"{c}:{_col_hash(s, order)}"); del s
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16], n, lines

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("file"); ap.add_argument("--key", default="ticker,trade_date"); ap.add_argument("--columns", action="store_true")
    a = ap.parse_args()
    fp, n, lines = fingerprint(a.file, a.key.split(","))
    print(f"rows {n} cols {len(lines)} content_fingerprint {fp}")
    if a.columns: print("\n".join(lines))
