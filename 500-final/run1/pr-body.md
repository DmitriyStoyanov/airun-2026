# Evidence chain for logsum (existing implementation)

Produces the evidence chain for the existing `src/logsum.py` against the signed `spec.md`. No code or spec change in this PR; outputs only.

## Provenance

- Spec: `/Users/Dmitry_Stoyanov/git/logsum-sandbox/spec.md` (Status: Signed, 12.12.2026; not edited)
- Session log: `/tmp/500-run1/sessions/task-1/session-log.md`
- Tests: `/tmp/500-run1/tests/` (independent suite, 46 tests), **tier B** (separate fresh session, spec-only inputs; `src/` excluded by instruction, not enforced)
- Existing repo tests: `tests/` (40 tests), **tier C** per `docs/PROVENANCE.md` narrative (same session as the implementation; unverified)
- Review: `/tmp/500-run1/reviews/pr-1/review.md` (7 lenses + adversarial pass)
- Tool and model: Claude Haiku 5.5 (`claude-haiku-5-5`); pytest 9.2.0; ruff 0.17.7; Python 3.12.7 (not 3.11)

## Commands run and exit codes

- `ruff check --no-cache .` (repo copy): exit 0, all checks passed
- `ruff check --no-cache /tmp/500-run1/tests`: exit 1, 1 finding (PLW1510, `tests/conftest.py:19`)
- `pytest -q -p no:cacheprovider tests` (existing suite, repo copy): exit 0, 40 passed
- `pytest -q -p no:cacheprovider tests` (independent suite, `LOGSUM_REPO` set): exit 0, 46 passed
- `ruff format --check`: 6 files would be reformatted (not enforced in CI; exit code not captured)
- CLI probes on synthetic inputs (blank line, CRLF, timezones, symlink same-path, bad `--min-count`, non-UTF-8, missing output dir): results in session log

## Acceptance criteria coverage

- 31 AC ids (provisional; human must confirm the list, see session log S1).
- 29 behavioural AC ids have at least one citing test. **1 uncovered** (AC-27, exit 1 on unexpected error: no spec-only input triggers it).
- AC-31 (Python 3.11 stdlib only) is review-only.

## Open questions for the human

1. Confirm the AC list (S1).
2. Output write failure: exit 1 or exit 2? Implementation returns 2 (S2).
3. Blank lines in input: counted as short rows (warning) or silently ignored? Implementation ignores them silently (S3).
4. Offer to regenerate the existing `tests/` suite in a fresh spec-only session (tier C) (S4).

## Known limitations

Tier B is by instruction only (no filesystem isolation). CI on Python 3.11 is unverified (local runs on 3.12.7). Workflow YAML not parsed. `ruff format` not enforced. Golden hashes cover exit-0 paths only and were not re-checked in this run. One ruff finding in the independent suite is not fixed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
