# Stack (warm layer)

Source: `CLAUDE.md`, `spec.md`, `.github/workflows/ci.yml`, `.gitignore`, `docs/PROVENANCE.md` (in the sandbox repo, read-only).

| Item | Value | Evidence |
|---|---|---|
| Language | Python 3.11 (declared) | `spec.md` CLI section; `ci.yml` `python-version: "3.11"` |
| Interpreter used for local runs in this session | Python 3.12.7 (not 3.11) | `/tmp/logsum-venv/bin/python -I -c ...` |
| Standard library | `csv`, `argparse`, `datetime`, `sys`, `pathlib` | `src/logsum.py` imports |
| Lint | ruff 0.17.7 (pinned in CI) | `ci.yml` install step; local `ruff --version` = 0.17.7 |
| Tests | pytest 9.2.0 (pinned in CI) | `ci.yml`; local `pytest --version` = 9.2.0 |
| CI | `ruff check --no-cache .`, `pytest -q -p no:cacheprovider`, smoke run on `data/sample_events.csv` | `.github/workflows/ci.yml` |
| Data | `data/sample_events.csv`, 17 data rows, synthetic (`trace_id` column present, extra column ignored by design) | file inspected |
| Third-party libraries | none | `spec.md` Out of scope; `CLAUDE.md` |

Not in this repo: pandas, any CSV third-party library, any network calls, any database.

Note: ruff format is not enforced by CI. `ruff format --check` reports 6 files would be reformatted (observed in this run).
