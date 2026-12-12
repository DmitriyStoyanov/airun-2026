# Gaps and decisions log (cold layer)

Recorded for the evidence chain of the existing implementation (commit 5ac4f7a and refactor c1aecc5 in the sandbox repo, PR #3 merged per `git log`). These items are facts or open questions, not decisions taken by this run unless marked.

## Open questions (stop-and-ask, human to answer)

1. **AC list confirmation.** spec.md has no AC ids. Proposed list AC-1..AC-31 is in `sessions/task-1/session-log.md`. Provisional: used as-is. Needs human sign-off.
2. **Blank lines in input.** Spec says a row with fewer fields than the header is skipped and counted. A fully blank line has zero fields. Implementation ignores blank lines silently (not counted). Two readings give different stderr warning counts.
3. **Exit code for output write failure.** Spec gives exit 2 for bad usage or bad input and exit 1 for any unexpected error. An unwritable output path (for example a missing directory) is neither listed. Implementation returns exit 2 (assumption A6 in PROVENANCE.md). Two readings give different exit codes.
4. **Non-UTF-8 input.** Spec lists non-UTF-8 input as out of scope, so no exit code is specified. Implementation returns exit 2 with a message.
5. **`--min` abbreviation.** argparse accepts unambiguous prefixes of long options by default, so `--min N` works as `--min-count N`. Spec says "no other flags". Not a new flag, but the accepted spellings are wider than the spec text.
6. **Integer syntax for `--min-count`.** Python `int()` accepts `1_0`, `+2` and Unicode digits. Spec says "integer >= 1". Accepted values are wider than a strict reading.
7. **Timestamp formats.** `datetime.fromisoformat` accepts basic ISO forms such as `20261201T101530Z` and date-only values. Spec says ISO 8601 with examples only. Malformed is therefore narrower than "not ISO 8601".

## Decisions and assumptions recorded (from PROVENANCE.md, verified by inspection)

- A4: input decoded as `utf-8-sig` (BOM tolerated). Not in spec.
- A5: output written only after the whole input validates; an existing output is untouched on input error.
- A6: output-write OSError gives exit 2 (see open question 3).
- A7: extra fields beyond the header are ignored; longer rows are kept.
- A8: equal instants with different text: first occurrence in file order supplies the raw text.
- A9: header names matched after strip, case-sensitive, first duplicate wins.
- A10: same-path check uses `Path.resolve()`; hard links not detected.
- A12: fully blank lines ignored silently (see open question 2).
- A13: output line ending is `\n`.
- Empty level becomes `unknown`, and a literal `unknown` merges with it (spec-consistent, recorded because it is a visible consequence).

## Known gaps in verification

- Python 3.11 not used for any run in the sandbox history; runs were on 3.12.7. CI on 3.11 is unverified.
- Workflow YAML not parsed by any tool.
- `ruff format` not enforced in CI.
- Golden hashes in PROVENANCE.md cover exit-0 paths only.
- Exit code 1 (unexpected error) has no test in the sandbox suite that triggers it, as far as the test names show.
- Test names in `tests/` do not cite AC ids (the spec has none), so no AC-to-test map exists for the implementation-session suite.

## Decisions made by this run

- Tests for the evidence chain were written by a fresh subagent given only `spec-only/spec.md` and `spec-only/ac-list.md` (see session log for tier).
- Nothing in the sandbox repo was modified. All outputs under `/tmp/500-run1/`.
