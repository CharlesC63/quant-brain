"""qb.ledger — the trial ledger as a table, and the run guard.

Source of truth stays the append-only ``research/<study>/TRIAL_LEDGER.md`` files. This module parses every one of them
into rows, builds a SQLite copy under ``lake/`` (gitignored, rebuilt on demand) and answers two questions the
evaluator must ask before it returns an outcome:

    require_row(study, block, arm=None, cid=None)   -> the row, or SystemExit("REFUSED ...")
    family_n(family)                                -> the family's running trial count from research/FAMILIES.json

Two ledger conventions exist in the record. Studies up to S7 and S21 write a ``cid`` such as ``S7:train:v1`` in the
last column; S13–S18 write the family charge there (``index hold 6``). Both are parsed; the last column is stored as
``tag`` and, where it matches ``<family> <n>``, also as ``family`` and ``charge``.
"""
from __future__ import annotations

import json
import re
import sqlite3
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"
FAMILIES = RESEARCH / "FAMILIES.json"
DB = ROOT / "lake" / "ledger.sqlite"
_CHARGE = re.compile(r"^(?P<family>[A-Za-z\- ]+?)\s+(?P<n>\d+)\s*$")


@dataclass(frozen=True)
class Row:
    study: str      # folder name under research/
    n: int          # row number in that ledger
    date: str
    what: str
    block: str      # train / valid / holdout / pooled / window text
    tag: str        # last column as written
    family: str | None
    charge: int | None


def _split_md_row(line: str) -> list[str]:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    return cells


def parse_ledger(path: Path) -> list[Row]:
    study = path.parent.name
    rows: list[Row] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = _split_md_row(line)
        if len(cells) < 5 or not cells[0].isdigit():
            continue
        n, date, what, block, tag = int(cells[0]), cells[1], cells[2], cells[3], cells[4]
        m = _CHARGE.match(tag)
        fam, charge = (m.group("family").strip().lower(), int(m.group("n"))) if m else (None, None)
        rows.append(Row(study, n, date, what, block, tag, fam, charge))
    return rows


def all_rows() -> list[Row]:
    out: list[Row] = []
    for p in sorted(RESEARCH.glob("*/TRIAL_LEDGER.md")):
        out.extend(parse_ledger(p))
    return out


def build_db(db: Path = DB) -> Path:
    db.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(db)
    con.execute("PRAGMA journal_mode=OFF"); con.execute("PRAGMA synchronous=OFF")   # the Desktop mount forbids unlink, so no journal files
    con.execute("DROP TABLE IF EXISTS rows")
    con.execute("CREATE TABLE rows (study TEXT, n INT, date TEXT, what TEXT, block TEXT, tag TEXT, family TEXT, charge INT)")
    con.executemany("INSERT INTO rows VALUES (?,?,?,?,?,?,?,?)", [tuple(asdict(r).values()) for r in all_rows()])
    con.execute("DROP TABLE IF EXISTS families")
    con.execute("CREATE TABLE families (family TEXT, study TEXT, trials INT, note TEXT)")
    fams = load_families()
    con.executemany("INSERT INTO families VALUES (?,?,?,?)",
                    [(f, c["study"], int(c["trials"]), c.get("note", "")) for f, spec in fams["families"].items() for c in spec["charges"]])
    con.commit(); con.close()
    return db


def load_families() -> dict:
    return json.loads(FAMILIES.read_text(encoding="utf-8"))


def family_n(family: str) -> int:
    spec = load_families()["families"][family]
    return int(sum(c["trials"] for c in spec["charges"]))


def check_families() -> list[str]:
    """Every family's charge list must sum to the count the record states (CLAUDE.md §3/§4). Returns problems."""
    fams = load_families(); problems = []
    for f, spec in fams["families"].items():
        got = sum(c["trials"] for c in spec["charges"])
        if got != spec["recorded_total"]:
            problems.append(f"{f}: charges sum to {got}, record says {spec['recorded_total']}")
    return problems


def require_row(study: str, block: str, arm: str | None = None, cid: str | None = None) -> Row:
    """Refuse unless the study's ledger carries a row for this block (and arm text / cid when given). Called by run()."""
    path = RESEARCH / study / "TRIAL_LEDGER.md"
    if not path.exists():
        sys.exit(f"REFUSED: {path} does not exist. Register the study and write the ledger row before any outcome.")
    rows = parse_ledger(path)
    cands = [r for r in rows if r.block.lower().startswith(block.lower()[:5])]
    if cid is not None:
        cands = [r for r in cands if r.tag == cid]
    if arm is not None:
        cands = [r for r in cands if re.search(rf"\b{re.escape(arm)}\b", r.what)]
    if not cands:
        want = f"block={block}" + (f", arm={arm}" if arm else "") + (f", cid={cid}" if cid else "")
        sys.exit(f"REFUSED: no TRIAL_LEDGER.md row in {study} for {want}. Write the row (arm × block, with the family charge) before the run.")
    return cands[-1]


def _cli(argv: list[str]) -> None:
    import argparse
    ap = argparse.ArgumentParser(prog="qb.ledger")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("rows"); sub.add_parser("build"); sub.add_parser("families"); sub.add_parser("check")
    r = sub.add_parser("require"); r.add_argument("--study", required=True); r.add_argument("--block", required=True); r.add_argument("--arm"); r.add_argument("--cid")
    a = ap.parse_args(argv)
    if a.cmd == "rows":
        for r in all_rows():
            print(f"{r.study:40s} #{r.n:<3d} {r.block:8s} {r.tag}")
    elif a.cmd == "build":
        print("built", build_db(), len(all_rows()), "rows")
    elif a.cmd == "families":
        for f, spec in load_families()["families"].items():
            print(f"{f:16s} N = {sum(c['trials'] for c in spec['charges']):3d}  (record {spec['recorded_total']})  {spec.get('status','')}")
    elif a.cmd == "check":
        p = check_families() ; print("\n".join(p) if p else "families OK: every charge list sums to the recorded total"); sys.exit(1 if p else 0)
    else:
        row = require_row(a.study, a.block, a.arm, a.cid); print("OK", row.study, f"#{row.n}", row.block, row.tag)


if __name__ == "__main__":
    _cli(sys.argv[1:])
