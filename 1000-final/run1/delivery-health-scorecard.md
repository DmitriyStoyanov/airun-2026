# Delivery-health and AI-adoption scorecard: week 2026-W07 (SYNTHETIC TEST DATA)

> SYNTHETIC TEST DATA. The inputs are synthetic fixtures, not a real MRG or EPAM export. Every ratio is n / N from those fixtures. Previous-week figures come from the inputs' own notes. Indicators are read in pairs, as the skill requires.

Sources: `inputs/jira-export-W7.csv` (Jira), `inputs/gateway-log-W7.md` (gateway), `inputs/retro-W7.md` (retro). Plan thresholds: `1000-wide/05-plan.md`, `1000-wide/06-ai-native.md`.

## 1. Delivery (Build workstream, P1 sprint 4)

| Indicator | This week | Previous | Reading |
|---|---|---|---|
| Committed items done | 8 / 16 (50%) | not in inputs | Done: PCR-101, 102, 103, 108, 109, 113, 114, 115. |
| In Review / In Progress / Blocked / To Do | 1 / 3 / 3 / 1 (of 16) | not in inputs | Blocked: PCR-106, 107 (N&N), PCR-116 (Privacy & Legal). |
| Carry-over from previous sprint | 6 / 16 (37.5%) | not in inputs | Above the 25% line, but one sprint only. The two-sprint Amber rule is not yet testable. [A] |
| Merged PRs | 11 | 9 | Up 22% (11/9). |
| Change failures (rollbacks or hotfixes) | 2 / 11 (18.2%) | 0 / 9 (0%) | Up. Retro confirms "2 hotfixes after merge". |
| Defects | opened 4, closed 3 (footer) | not in inputs | Footer says 4 opened; the export lists 2 Bug rows. Not reconciled. |

**Pair read:** throughput up (+22%) and change failure up (0 to 2) = risk (rule 7). Do not read the throughput gain as success.

## 2. AI adoption (Build and Learn)

| Indicator | This week | Target (06-ai-native.md) | Reading |
|---|---|---|---|
| Merged PRs labelled ai-assisted | 6 / 11 (54.5%) [A] | ≥ 60% of merged PRs, with human review, EPAM and N&N counted separately | Below target by one PR (7 of 11 needed). N&N split not available. |
| Merged PRs with a recorded human reviewer | 11 / 11 (100%) | (review evidence) | Review evidence present for every PR. Depth is not measured; the change-failure rate tempers this. |
| Stories with an AI-drafted acceptance-criteria label (ai-ac) | 0 / 16 | ≥ 70% of P1 stories [Plan row] | No evidence: the label is not in use (retro R-15 is open). Scored L1. |
| Retro actions closed with a commit or ADR link | 2 / 5 (40%) | ≥ 50% within 2 sprints | n too small (N < 10). Shown for information, not scored. R-11 and R-12 closed with link. |
| Reused prompt or rule per sprint | not evidenced | ≥ 1 per sprint | Prompt library committed (PCR-115, R-11); reuse not shown. |
| Test cases AI-drafted and human-reviewed | not measured | ≥ 50% of P1 exit test cases | No test-case export with a tag column. DIAL test-case drafting gate: "source check missing". |

**Pair read:** the previous-week AI-assisted share is not in the inputs, so no trend is read. AI-assisted share (54.5%) is read with review evidence (11 / 11 recorded reviewers), so the "no human-review evidence = L1" rule does not trigger for Build.

## 3. AI cost (gateway log, Mon to Fri, 5 working days, minimum met)

| Indicator | This week | Previous | Change |
|---|---|---|---|
| Requests, all tools | 1,029 | 520 | +98% |
| Requests, CodeMie Claude (PR implementation, refactor) | 934 | not split | n/a |
| Requests, DIAL (AC drafting, test-case drafting, prompt library) | 95 | not split | n/a |
| Cost, all tools (USD) | 238 | 110 | +116% |
| Cost, CodeMie Claude (USD) | 226 | not split | n/a |
| Cost, DIAL (USD) | 12 | not split | n/a |
| Cost per merged PR (USD) | 238 / 11 = 21.64 | 110 / 9 = 12.22 | +77% |
| Requests per merged PR | 1,029 / 11 = 93.5 | 520 / 9 = 57.8 | +62% |
| Gate results | provenance present (5 CodeMie rows); human review noted (1 DIAL AC row); accepted (1 DIAL prompt row); source check missing (1 DIAL test-case row) | not in inputs | 1 gate not passed |

**Pair read:** AI requests up (+98%) and cost up (+116%), with throughput up only 22% = risk (rule 7). Cost per merged PR up 77%. The log has no per-PR attribution, so cost per PR is a team-level ratio, not a PR-level cost.

## 4. Combined reading

1. **Throughput and quality:** throughput up, change failure up. Risk.
2. **AI usage and cost:** requests up, cost up, throughput up only 22%. Risk.
3. **Adoption and review evidence:** AI-assisted share 6/11 with review 11/11. Review is present. Not L1 on the review dimension.
4. **Gate integrity:** one AI-drafted test-case gate failed, and that test-case work feeds M4. Risk.

## 5. Flags

- AI-cost section: **not refused.** The gateway log covers 5 working days, which meets the minimum.
- Jira and gateway: **consistent.** No zero-request conflict.
- Jira rule 6 (no sprint dates): **triggered.** All Jira-based ratios are provisional until sprint dates are supplied.
- Jira labels: the CSV has 7 tickets labelled `ai-assisted`; the footer counts 6 PRs. Not reconciled; the scorecard uses the footer PR count.
- Retro: sample is N = 5, so the closure rate is not scored.
- Defect count: footer and export rows disagree (4 opened vs 2 Bug rows). Flagged, not corrected.
