# Spec pointers (warm layer)

Signed spec: `spec.md` (sandbox repo), Status: Signed, sign-off "Dmitry Stoyanov, 12.12.2026". Not edited by this run.

## Proposed acceptance criteria (PROVISIONAL, not yet human-confirmed)

The spec has no AC ids. The list below is proposed per the skill's rule and is stored in full at `sessions/task-1/session-log.md` under "AC list". Until the human confirms it, tests citing these ids are counted as "proposed coverage" only.

| Group | Spec section | AC ids |
|---|---|---|
| Edge cases (9 rows) | Edge cases | AC-1 .. AC-9 |
| Normalisation (3 rules) | Normalisation rules | AC-10 .. AC-12 |
| Grouping | Grouping rule | AC-13 |
| Aggregation (3 rules) | Aggregation | AC-14 .. AC-16 |
| Outputs | Outputs | AC-17 .. AC-20 |
| CLI | CLI | AC-21 .. AC-27 |
| Inputs | Inputs | AC-28 .. AC-30 |
| Stack (non-behavioural) | CLI (Python 3.11 stdlib) | AC-31 |

Total: 31 AC ids, of which 30 are behavioural and testable from spec alone, and 1 (AC-31) is review-only.

## Section pointers
- Goal and output contract: `spec.md` Goal, Outputs.
- Input contract: `spec.md` Inputs.
- Exit code table: `spec.md` CLI, "Exit codes".
- Out of scope (do not build): live tailing, stdin/stdout, multi-file merge, number masking, fuzzy grouping, other flags, time windows, top-N, non-UTF-8 input.
