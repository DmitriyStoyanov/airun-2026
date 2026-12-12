# ci-notes — K 5.W.5 (Open a PR and survive CI)

Status: DRAFT (write mode). Details and the local pre-run are in `~/git/logsum-sandbox/docs/ci.md`.

- PR: https://github.com/DmitriyStoyanov/logsum-sandbox/pull/1 (branch `kata-5w5-ci`)
- Workflow: `.github/workflows/ci.yml` — push + pull_request, Python 3.11, `ruff check .` and `pytest -v`, no secrets/Docker, 20 lines.

## Red run
- Runs 48991995644 (push) and 48992103496 (pull_request): FAILED.
- `ruff check .`: passed (5 lint findings had been fixed locally before the first push).
- `pytest -v`: 31 failed, all `FileNotFoundError: '/home/runner/git/logsum-sandbox'`.
- Diagnosis: test bug (not code, not workflow). `tests/test_logsum.py` hardcoded `REPO = ~/git/logsum-sandbox`, which exists only on the author's machine. Origin: K 5.W.4 tests, written by a fresh subagent and never run from another path.
- Not accepted as a fix: deleting tests, skipping them, or changing the workflow's working directory.

## Fix
- `REPO = str(Path(__file__).resolve().parent.parent)` (commit ee414e8 "Fixed test path", pushed by the learner).

## Green run
- Runs 49007433495 (push) and 49007435715 (pull_request): both passed (`ruff` clean, 31 tests passed).

## Open
- `ruff` is unpinned; a new release can turn CI red without a code change.
- `docs/ci.md` in the PR still says "NOT yet pushed" (stale).
- Run 49007435715 shows the commit title of the PR's first commit, not the fix; fine, but check you are reading the right run.
- Diagnosis and fix were drafted by the tutor; learner review pending.
