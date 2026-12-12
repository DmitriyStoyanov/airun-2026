---
kata: K 5.W.2
title: logsum-sandbox — feature spec, decisions
running_case: Case A — Meridian Retail Group (service names only)
mode: write (drafted by the tutor, owner = Dmitry)
status: draft — not signed off, review pending
---

# Spec decisions

Artefact: `~/git/logsum-sandbox/spec.md` (sections as the kata's Goal: Goal, Inputs, Outputs, Normalisation
rules, Grouping rule, Aggregation, Edge cases, CLI, Out of scope). No code written; planning only.

## The 8 spec questions, answered
| # | Question | Decision in spec.md | Assumption? |
|---|---|---|---|
| 1 | Group key | (lowercased level, service, whitespace-normalised message) | choice of the draft |
| 2 | Normalisation | level strip+lower; service strip, case-sensitive; message strip+collapse, case kept, digits not masked | choice of the draft |
| 3 | Count only? | count + first_seen + last_seen | choice of the draft |
| 4 | Missing level | row kept, `unknown` | choice of the draft |
| 5 | Malformed timestamp | row kept and counted, ignored for first/last, one stderr warning | choice of the draft |
| 6 | Empty input | header only -> header-only output, exit 0; zero bytes -> exit 2 | choice of the draft |
| 7 | CLI, exit codes | two positional args; 0 / 2 / 1; output == input refused | choice of the draft |
| 8 | Out of scope | no tailing, no multi-file, no ID masking, no filters, no stdin, no deps | choice of the draft |

## Where I made a judgement call (check these first)
- Digits are not masked, so `order 17 failed` and `order 18 failed` stay separate. Simple and testable, but
  noisy on real logs. Change it if you want "similar" grouping; that is a bigger spec.
- Case is kept in `message` and `service`, folded only in `level`.
- Fewer-fields rows are skipped with a warning; malformed timestamps are kept. Different on purpose: a bad
  timestamp still proves the event happened, a broken row proves nothing.
- Naive timestamps are read as UTC; `first_seen`/`last_seen` are compared as instants, written as in source.
- Output is sorted (count desc, then keys) so tests can compare bytes.
- Overwriting the output file silently is allowed; refusing output == input is the only guard.

## Open for you
1. Read the spec as a stranger (kata step 3) and replace anything you would argue with.
2. Sign off: replace the comment under `## Signed off` with your name/initials and date. I did not sign for you.
   After sign-off, `CLAUDE.md` forbids overwriting `spec.md` without asking.
3. `spec.md` and `CLAUDE.md` are staged/uncommitted in the sandbox (no commits yet in that repo); commit under your identity.
4. The kata suggests a planning session with the 8-question prompt; this draft skipped that dialogue, so
   the "ask and answer" step is yours if you want to challenge my answers.

Carries forward to: K 5.W.3 (implement against the spec), K 5.W.4 (independent tests from the spec).
