# K 5.W.9 - By-hand vs by-agent comparison

> Draft written by the tutor (write mode). Sections 1-4 are built from evidence I checked myself (marked **checked**) or the agent's own report (marked **agent-reported**). Sections 5-6 are my draft of the conclusions: they are yours to rewrite.
> This is a **supervised fallback**, not a true async agent: a fresh Haiku 5.5 subagent, plan first, you approved the plan, then it executed. The replay ran in an isolated worktree `/tmp/logsum-replay` (branch `agent-replay-5w9`, local only, not pushed). Isolation is by working tree plus instruction, same model family as the author.

## Setup of the replay

- Agent input: `CLAUDE.md` and `spec.md` (signed-off, **without** Implementation notes). No `src/`, `tests/`, CI file, or notes from the by-hand chain.
- `spec.md` on `main` already contains `--min-count` (added in K 5.W.7), so the replay covers K 5.W.2-6 **plus** the K 5.W.7 flag in one pass. The by-hand chain did them as separate katas.
- Python 3.12.7, ruff 0.17.7, pytest 9.2.0 in `/tmp/logsum-venv`. Python 3.11 (the CI version) is not installed: CI on 3.11 is **unverified** for both chains.
- Branch history: 7 local commits, one per step (`git log --oneline` in the worktree).

## What both produced

| | By hand (main, e888c86) | By agent (agent-replay-5w9, 86397da) |
|---|---|---|
| Implementation | `src/logsum.py`, 154 lines | `src/logsum.py`, 190 lines + `src/__init__.py` |
| Tests | `tests/test_logsum.py`, 45 collected | 5 test files + `conftest.py`, 40 collected |
| CI | `ci.yml`: py3.11, unpinned ruff/pytest, lint + test | `ci.yml`: py3.11, inline pins `ruff==0.17.7`, `pytest==9.2.0`, lint + test + smoke run on sample |
| Refactor | `summarise()` split into `read_header()` + `add_to_group()`, diff shown, 6 removed items logged | grouping moved out of the read loop into `read_records` / `aggregate` / `build_rows` |
| Provenance | `/tmp/min-count-provenance.md` (outside repo) | `docs/PROVENANCE.md` (in repo): commits, tool versions, 13+ assumptions, mistakes list |
| Sample data | `data/sample_events.csv` | `data/sample_events.csv` (18 lines) |

**Checked by me (re-run on the replay branch):** `pytest` 40 passed, `ruff check` clean. On `data/sample_events.csv`, with and without `--min-count 2`, the replay's output CSV is **byte-identical** to `main`'s.

## Where the agent saved time

- **Whole chain in about 5 minutes of agent work** (subagent run 313 s, plus a 30 s plan pass). **Agent-reported** per-phase times: tests+red ~1 min, implementation ~1.5, refactor with golden check ~1.5. I have no recorded wall time for the by-hand chain, so I cannot state a ratio.
- **Refactor proof:** it recorded golden hashes (153 CLI runs: sample + 50 seeded corpora x 3 `--min-count` values) before and after the refactor and got identical digests. **Agent-reported, not re-run by me.** The by-hand refactor (K 5.W.6) relied on 31 tests, ruff, and a byte-identical sample run.
- **Provenance written inside the repo, in the same pass.** By hand it was a `/tmp` file written after the fact.

## Where the agent went wrong or shorter

1. **Tests and implementation written in the same session by the same agent.** K 5.W.4 exists to prevent this ("do not test code in the same session that produced it"). The agent wrote tests first from the spec, so it is test-first, but it is not an independent check. By hand, the tests came from a separate subagent with the Implementation notes cut.
2. **Spec gaps filled silently, differently from the by-hand chain.** The agent made its own choices and listed them in the provenance (BOM, date-only timestamps, equal-instant tie, header case, blank lines, output-write failure). The visible behavioural delta: on an **output write error** the replay exits **2**; the by-hand chain's gap fill (K 5.W.3 notes) is exit **1**. **Checked by me:** wording of warnings differs and warning order differs (replay prints "skipped" before "malformed timestamp"; main prints the reverse), stdout/CSV is the same. On a non-UTF-8 input both refuse with an error message, different text.
3. **Test-row bug inside the implementation commit.** One test row pushed a group to count 2 and was fixed together with the implementation, so the history is not strictly red then green. The agent disclosed it. The by-hand chain had its own test bug (hard-coded path) that only real CI caught.
4. **Gaps the agent itself lists:** `ruff format` not enforced (5 files would be reformatted), golden proof covers exit-0 paths only, no randomized/oracle tests, workflow YAML not syntax-checked, CI on 3.11 not run.
5. **Plan deviation:** the plan said the core would be pure functions from the start; the first implementation kept grouping in the read loop. The "refactor" was therefore a real structural change, not a cosmetic one.
6. **My own limits:** I compared one sample file, `--min-count 2`, and three small edge inputs (BOM, bad UTF-8, date-only/fractional timestamps) by hand. I did not diff the two test suites case by case.

## What the agent did better

- **Pinned tool versions** in CI and added a **smoke run** step; the by-hand CI installs latest ruff/pytest unpinned (a known gap from K 5.W.5).
- **Provenance in the repo** with commits, versions, commands, exit codes and a list of its own mistakes, instead of a note in `/tmp`.
- **Golden-hash proof of "no behaviour change"** for the refactor, stronger than "tests green".
- **Commit per step**, so each phase can be diffed on its own.
- **Edge cases from the spec table, one test each**, with expected outputs hand-derived rather than generated by the code (agent-reported; I did not audit this).

## What I learned about supervised vs async (draft by the tutor, rewrite in your words)

- Async gave a complete, green, lint-clean chain quickly, and the **evidence was richer** (golden hashes, per-step commits, provenance) because the plan demanded it. The evidence is only as good as what the plan asked for.
- The agent **decided spec ambiguities on its own** and told me afterwards. In the supervised chain you made those calls (and signed the spec). Those silent calls are where the two versions diverge (exit 1 vs 2, warning order and text), not in the happy path.
- **Green tests are not enough here:** both suites are green, yet the behaviours differ on edge cases. A reviewer should ask for the assumptions list and the diff of behaviour on edge inputs, not just "tests pass".
- Independence was lost when one agent wrote both tests and code. Delegating the whole chain in one session removes the check that K 5.W.4 builds.

## What I would do differently next time (draft by the tutor, rewrite in your words)

- Give the agent the **Implementation notes / gap-fill decisions** (or ask it to stop on spec ambiguities) so the two chains are comparable and the exit-code choice is yours.
- Run **tests in a separate fresh session** even in async mode, or hand the tests to a different agent.
- Ask the plan to include **error-path golden checks**, not only exit-0 runs, and to run `ruff format --check` (or state why not).
- Run the replay in **real CI** (push the branch yourself) to close the Python 3.11 gap before trusting the comparison.
- Review the **assumptions list first**, before the code.

## Open items

- Python 3.11 / CI run for either chain: not verified.
- Golden-hash result and the agent's mistakes list are agent-reported; I did not re-run them.
- By-hand wall time was not recorded, so no time ratio is claimed.
- Worktree `/tmp/logsum-replay` and branch `agent-replay-5w9` still exist locally (nothing committed to `main`, nothing pushed). Remove with `git worktree remove /tmp/logsum-replay` when done.
