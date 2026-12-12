# CLAUDE.md — logsum-sandbox (hot layer)

## What this is
- Tiny CLI: `python -m src.logsum [--min-count N] INPUT.csv OUTPUT.csv`.
- Collapses a synthetic events CSV into one counted row per (level, service, message) group.
- Signed spec: `spec.md` (Status: Signed, 12.12.2026). Never edit it; never rewrite a signed rule to match code.

## Hard rules
- Python 3.11 standard library only (`csv`, `argparse`, `datetime`). No new dependency; ask first.
- Synthetic data only. Stop and ask if an input looks like real logs, names, emails or tokens.
- Layout: code in `src/`, tests in `tests/`, data in `data/`. No new top-level files.
- Exit codes: 0 success (warnings allowed), 2 bad usage or bad input, 1 unexpected error.

## Verification gates
- `ruff check .` and `pytest -q` must pass before a PR opens. Paste counts; do not claim green from memory.
- Acceptance criteria are listed in `docs/context/spec-pointers.md`. Every AC needs at least one test citing its id.
- Tests for a change are written in a fresh session given `spec.md` only (tier recorded in the session log).
- Skipping a gate (tests, lint, independent round) is an escalation, not a decision.

## Escalate, never decide
- Architecture/ADR calls, the merge button, security-sensitive decisions, scope or spec changes (including any new CLI flag), schema changes.

## Where to look
- Stack and spec pointers: `docs/context/stack.md`, `docs/context/spec-pointers.md`.
- Gaps, open questions and decisions: `docs/context/gaps-and-decisions.md` (cold).
- Session evidence: `sessions/<task>/session-log.md`.
