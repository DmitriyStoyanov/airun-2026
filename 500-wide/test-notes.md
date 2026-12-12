# K 5.W.4 — test notes

Tests: `~/git/logsum-sandbox/tests/test_logsum.py` (31 test cases, 29 functions; one parametrized). Not committed.

## Isolation method
- Tests were written by a fresh Haiku subagent (write mode, by the tutor, not by the learner).
- It received only `spec.md` with the "Implementation notes" section cut off (copy: `/tmp/w4/spec-only.md`)
  and was forbidden to open `src/` or any other sandbox file. It did not run the tests.
- Weak points: isolation is by instruction, not enforced (the subagent's tool log was not audited line by line);
  same model family as the implementation author (the tutor), the kata says a different family is better.
  The test file imports no implementation helpers; CLI is called by subprocess only.

## Run
`pytest -v` in a venv outside the repo (`/tmp/w4/venv`, pytest only; nothing added to the repo).
First run: 30 passed, 1 failed. After the fix: 31 passed.

## Decision on the failure
`test_quoted_fields_with_commas_newlines_and_quotes` expected the message `disk full, retrying\nnode 3`.
Spec, Normalisation rules, `message`: "collapse every internal run of whitespace to one space",
so the group key is `disk full, retrying node 3`. **Verdict: test bug** (the test author forgot that a
newline is whitespace). The assertion was fixed to match the spec; implementation untouched.
The implementation agreed with the spec here.

## Open / not covered
- No implementation bug found, and none of the open gap fills from `spec.md` Implementation notes
  (BOM, blank line, non-UTF-8, output write error = exit 1) are tested: they are not in the spec.
- Exit code 1 (unexpected error) untested: the spec defines no trigger.
- Warning wording is not in the spec; tests only check one stderr line containing the count.
- `test_unreadable_input_file_exits_2` uses chmod 0 (skipped as root).
- Learner has not read the tests; no mutation check (break the code, see tests fail) was done.
- pytest not installed in the sandbox itself; ruff not run.
