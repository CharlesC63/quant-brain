# Python setup for the registry. Instructions for a Claude Code session on the Mac (2026-09-12)

Paste the block in §1 as the first prompt of a Claude Code session opened in `~/Desktop/quant-brain`. It installs only what the build order needs now (`docs/TOOLING_2026-09-12.md` §6, "Now, on the Mac"). Nothing here touches a broker, a vendor API, the lake, or a study.

## 1. The prompt

```
Read CLAUDE.md §6 and docs/TOOLING_2026-09-12.md §3 and §6, then do exactly this and nothing else.

1. Confirm the research venv is the one the record pins:
   ~/.venvs/quant-brain-py311/bin/python -c "import sys, pandas, numpy, pyarrow, scipy, sklearn; print(sys.version.split()[0], pandas.__version__, numpy.__version__, pyarrow.__version__, scipy.__version__, sklearn.__version__)"
   Expected: 3.11.x 2.3.3 2.2.6 25.0.1 1.17.1 1.9.0. If any of the five differs, stop and tell me; do not upgrade or downgrade them.

2. Install the additions from requirements-research.txt into that venv without touching the pinned five:
   ~/.venvs/quant-brain-py311/bin/pip install -r requirements-research.txt
   Then verify the five pins are unchanged (re-run the line in step 1). If pip changed any of them, stop and tell me.

3. Freeze what was installed so a fresh session can rebuild the environment exactly:
   ~/.venvs/quant-brain-py311/bin/pip freeze > requirements-research.lock.txt

4. Run the checks the venv now has to pass:
   ~/.venvs/quant-brain-py311/bin/python -m qb.ledger check
   ~/.venvs/quant-brain-py311/bin/python -m qb.tests.test_registry
   ~/.venvs/quant-brain-py311/bin/ruff check qb scripts
   The first two must pass. If ruff reports style findings in qb/, fix only the ones it can auto-fix (ruff check --fix) and show me the rest; do not change any logic.

5. Put the hook config in place and install the hooks. The config ships as docs/pre-commit-config.example.yaml because a remote session is not allowed to write hook files; read it, confirm every entry only runs the venv's own tools, then:
   cp docs/pre-commit-config.example.yaml .pre-commit-config.yaml
   ~/.venvs/quant-brain-py311/bin/pre-commit install
   ~/.venvs/quant-brain-py311/bin/pre-commit run --all-files
   Every hook must pass.

6. Re-run S21's spec test under the pinned venv, since it was run on 2026-09-12 under a 3.10 venv in the Cowork VM:
   ~/.venvs/quant-brain-py311/bin/python research/S21-term-structure-index-premium/code/s21_slope_premium.py test-spec
   It must reproduce S7's A1 train means (0.1163 / 0.0914 / 0.0707) and report the same event rates (246 or 249 trades, contango 92.4 %). Do NOT run `run --block train` again; the outcome is on the ledger and a re-run is not a new trial but it is also not needed.

7. Append one dated line to the "Environment" paragraph of research/S21-term-structure-index-premium/RESULTS.md Run 1 saying that test-spec reproduced under the Mac's 3.11 venv on today's date (or that it did not, with the numbers). Nothing else in that file changes.

8. Commit with this message body and the attribution trailer the repo uses:
   "Research venv: registry additions installed (pandera, duckdb, pandas-market-calendars, statsmodels, arch, hypothesis, pytest, ruff, pre-commit), lock file frozen, pre-commit hooks installed (ruff, ledger check, registry spec, no-secrets, no-Simpler-source); S21 test-spec reproduced under 3.11."

Do not install alpaca-py, tastytrade, lean, thetadata, databento or claude-agent-sdk. Do not create any other venv. Do not read or print any environment variable that looks like a token or key.
```

## 2. What each addition is for, in one line each

`pandera` puts a schema on every lake table and study output so a column that changes meaning fails loudly (the S11 expiry-versus-announcement error). `duckdb` is SQL over the parquet lake and the future ledger and journal tables, replacing the SQLite whose journal file the Desktop mount could not unlink. `pandas-market-calendars` gives the block cuts, the embargo and the calendar the S21 review note asked for (months with no entry are absent, not zero). `statsmodels` supplies Newey–West standard errors for the reported-not-fitted regressions. `arch` supplies the GARCH family for realized-vol statements. `hypothesis` property-tests the plan validator (no plan with a negative lag or a leaky feature is ever admissible). `pytest`, `ruff` and `pre-commit` are the quality gate that runs before any commit records a number.

## 3. What is deliberately not installed yet

| Package | When | Why not now |
|---|---|---|
| `alpaca-py` | week 5, the fill simulator | needs an Alpaca paper account and the options data plan first |
| `lean` | week 6, the LEAN harness | needs Docker; the harness has nothing to run until the fill simulator exists |
| `tastytrade` | never in the research venv | the discretionary desk's SDK; read-only MCP is enough for the borrow check |
| `thetadata` | only under a DG-6 ruling | requires Python 3.12; gets its own venv and an export script |
| `databento` | fill audits only | pay-per-query; not research under the freeze |
| `claude-agent-sdk` | week 11 | only if the Reader and Critic move from interactive sessions to a schedule |

## 4. If something fails

If pip resolves a version of the pinned five differently, the fix is `pip install "pandas==2.3.3" "numpy==2.2.6" "pyarrow==25.0.1" "scipy==1.17.1" "scikit-learn==1.9.0"` after the additions, then re-verify. If `arch` refuses to build a wheel on the Mac, `pip install arch --only-binary :all:` picks the prebuilt one. If pre-commit's `no-secrets` hook fires on a legitimate line (a docs mention of the variable name with no value), the regex requires a value after the name, so check what was staged before loosening it.
