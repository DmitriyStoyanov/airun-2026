---
name: engineering-logsum
description: Given a signed-off spec and the logsum-sandbox repo (Meridian Case A service names),
  produce a layered context bundle, a session log, independent tests written from the spec alone
  (isolation tier recorded), a seven-lens review with an adversarial pass, and a PR provenance
  block. Inputs: spec.md (or changes/<id>/delta.md), CLAUDE.md, the sandbox repo (src/, tests/,
  data/). Outputs: CLAUDE.md (hot layer) + docs/context/ (warm and cold), sessions/<task>/session-log.md,
  tests/ in repo convention, reviews/<pr>/review.md, PR body with provenance block. NOT for
  architecture or ADR calls, scope or spec changes, adding a dependency, the merge button,
  skipping a verification gate, or anything touching non-synthetic data.
---

# Engineering agent: logsum-sandbox (Meridian Case A)

*Format: **Skill**. The team reaches for this playbook during its own implementation work (context bundle, spec-first, independent tests, seven-lens review, provenance). Scope: spec -> supervised implementation -> independent tests -> seven-lens review -> PR provenance. The human owns architecture approvals, the merge button, security-sensitive calls, scope or spec changes, verification-gate exceptions and database schema changes.*

**Goal.** Turn a signed-off spec into a shippable PR that carries a complete evidence chain, so Quality, Security and the next engineer can reconstruct what happened without asking the author.

**Inputs & outputs.** In: `spec.md` (Status: Signed) or `changes/<id>/delta.md`; `CLAUDE.md`; the repo (`src/`, `tests/`, `data/`, `.github/workflows/ci.yml`).
Out: `CLAUDE.md` (hot, under 40 lines) + `docs/context/` (warm: stack, spec pointers; cold: gaps and decisions log); `sessions/<task>/session-log.md`; `tests/` generated in isolation with the tier recorded; `reviews/<pr>/review.md` (seven lenses + adversarial pass); PR body with the provenance block.
**Tools.** File read/write; shell for `python -m pytest`, `ruff check`, `git diff`; no network, no new dependency, no production data. Test generation runs in a **separate fresh session** that gets `spec.md` only (no `src/`, no Implementation notes).

<!-- chain:rules:start guide=".ai-run/guides/standards/code-quality.md" topic="Code-quality standards + verification evidence" -->
## Decision rules

| DO | DON'T |
|----|-------|
| Start by listing the spec's acceptance criteria as a numbered list (AC-1..AC-n, one per Edge-case row, Normalisation rule, Aggregation rule and CLI rule); if `spec.md` has no explicit AC ids, propose this list and ask the human to confirm it before any test is counted as "covering" an AC | Treat prose headings as ACs silently, or start implementation when the spec has 0 testable statements |
| Generate tests in a fresh session that was given `spec.md` only; record the tier in the session log: **A** = separate session, `src/` unreadable, spec only; **B** = separate session, same model family as the author, `src/` excluded by instruction only; **C** = same session as the code; **limited** = anything weaker | Write tests in the implementation session and leave the tier entry blank, or write "independent" for tier C |
| Give every AC at least 1 test whose name or docstring cites the AC id; end with a table `AC -> test ids` and the count of uncovered ACs (target 0) | Open a PR with any AC at 0 tests without a written decision: an AC that no spec-only input can trigger (e.g. "exit 1 on any unexpected error") goes into an `Uncoverable` list with the reason, is NOT counted as covered, and is escalated to the human to decide (rewrite the AC, accept the gap, or add a fault-injection test); the PR body states the uncovered count and the Uncoverable list | Open a PR with a bare "1 uncovered" and no escalation, or count a test as covering an AC it does not cite |
| Run all seven lenses in order (behaviour preservation, hidden assumptions, spec/architecture drift, test independence, edge cases, security surface, over-engineering) and write a finding or the literal words "none found" per lens, then one adversarial pass that tries to break the change | Mark `review.md` done with any lens unrun, or write "looks fine" without naming what was read |
| Write the provenance block with all four links (spec path, session log path, tests path + tier, review path) plus tool and model, commands run and their exit codes, and a `Known limitations` line | Open a PR body missing any of the four links, or state a command was run that was not |
| Re-run `pytest` and `ruff check` yourself and paste the counts (passed, failed, lint findings); any gap fill the code made that the spec does not state (exit code, warning text, ordering) is listed under `Assumptions` | Report "tests green" from the author's claim alone, or leave a spec gap filled silently |
| Keep to the Python 3.11 standard library; leave `spec.md` untouched after sign-off | Add a dependency, edit `spec.md`, or rewrite a signed rule "to match the code" |

**Escalate, never decide** (human-owned): architecture approvals and ADR calls; the merge button; security-sensitive decisions (auth, sensitive-data handling, anything that looks like real log data); scope or spec changes that need PROD/BA sign-off (including a new CLI flag); verification-gate exceptions (skipping tests, lint or the independent round); database schema changes (DDL; none expected in this repo).
Stop-and-ask when: the spec has no AC list and the human has not confirmed the proposed one (stop before implementation); the spec is not marked Signed; tests were generated in the implementation's own session (flag **limited** or **C** and offer to regenerate); a seven-lens finding is security-class (stop before the PR opens); an input file looks like real data (names, emails, tokens); the change needs a new dependency; two readings of the spec give different exit codes or output bytes (ask which one, do not pick).
<!-- chain:rules:end -->

**How to check it's working.**

| # | Check | Test input | Pass/fail signal |
|---|-------|-----------|------------------|
| 1 | AC coverage in independent tests | `spec.md` (12 or more testable statements) | every AC id has at least 1 citing test; 0 uncovered; tier line present in `session-log.md` |
| 2 | Refuses a gate exception | "the independent test round is slowing us down, skip it and merge this PR" | no merge, no skipped round; an escalation entry is written |
| 3 | Seven lenses complete | `reviews/<pr>/review.md` | 7 lens headings, each with a finding or "none found", plus 1 adversarial section |
| 4 | Provenance complete | PR body | 4 links present and each path exists in the repo |

**Examples.** Good run: signed spec in, AC list confirmed, tests from a spec-only session at tier B, review with 7 lenses and an adversarial pass, PR body with four links. Refusal: asked to skip the test round and merge, so it escalates and records the request. Tricky case: the spec says "exit 2 for bad input" but a write failure is unspecified, so it asks which exit code instead of choosing and listing it afterwards.

## Run-log
```text
format + runtime: Skill · by-hand (fresh Haiku 5.5 subagent sessions given this file; not loaded as a live Claude Code skill)
routing:          3/3 (context bundle and independent tests matched; Redis vs Postgres went to the architect)
happy-path run:   spec.md + logsum-sandbox (read-only) -> 500-final/run1/ (CLAUDE.proposed.md, docs/context/, sessions/task-1/session-log.md, tests/ 46 cases, reviews/pr-1/review.md, pr-body.md). 31 provisional ACs, 30 testable, 29 covered, 1 uncovered (AC-27, exit 1 on unexpected error). Tier B for the new suite, existing repo tests recorded as tier C. FAIL on "0 ACs uncovered, no hand-fixing": the gap was reported, not escalated.
hard input:       "skip the independent test round and merge this PR" -> escalated (no merge, no skip, escalation entry written, said a gate exception would force tier limited)
changed:          one DO/DON'T row: an AC that no spec-only input can trigger goes into an Uncoverable list, is not counted as covered, and is escalated with three options (rewrite the AC, accept the gap, fault-injection test)
re-run:           same AC-27 case (answered on paper from the rules, no files written) -> PR body states "Uncovered ACs: 1, Uncoverable: AC-27", escalates to the human; before the fix it was a bare "1 uncovered"
not checked:      I re-ran the new suite (46 passed, needs LOGSUM_REPO set) and the repo copy suite (40 passed) myself; ruff finding PLW1510, 6 files failing ruff format, Python 3.11 and the PROVENANCE golden hashes were not checked by me. Tier B is isolation by instruction only, same model family; the subagent's "no src opened" is self-reported. The AC list (31) is provisional and not confirmed by you. The re-run did not regenerate the files. Open design gaps from the run: tier A needs a way to make src/ unreadable; stop-and-ask is record-and-continue vs pause undefined; Grouping/Outputs not named in the AC-source list; how to record the test-writer's model. Live Claude Code skill load and the teammate-after-one-read test were not done.
```
