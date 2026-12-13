# Weekly delivery-health and AI-adoption memo: MRG pickup-failure pilot, 2026-W07

**Status:** DRAFT for the EPAM delivery manager. Not a commitment of any date, scope or price.
**Reporting week:** 2026-W07 (K+W7). Active phase: P1 Build, rules-first (K+W5 to K+W10). The export labels it "Sprint 4 of P1".
**Next milestone:** M4 Build done in staging (K+W10, owner EPAM tech lead). M5 go-live checklist falls in the same week. Neither is due this week or next, so the milestone rule does not force Red.
**Inputs used:** `07-proposal-pack.md`, `05-plan.md`, `05-timeline.md`, `06-ai-native.md`; `jira-export-W7.csv` (SYNTHETIC test data, 16 items); `retro-W7.md` (SYNTHETIC).
**Inputs missing:** AI-gateway log for this week. See the AI cost section.

## RAG per workstream

| # | Workstream | RAG | Basis |
|---|---|---|---|
| 1 | Baseline and stop rule (P0) | Not active this week | P0 closed at M2 (K+W4). The M2 sign-off and the stop-rule result are not in the inputs, so this workstream is not scored. |
| 2 | Build and store-task contract (P1) | **Amber** | Rule (b): PCR-116 (Privacy & Legal message wording) is Blocked. It sits on the M4 entry path, because M4 needs the legal basis for customer messages. PCR-106 and PCR-107 (N&N store-task adapter) are also Blocked. Rule (c): change-failure rose to 2 / 11 merged PRs from 0 / 9 last sprint (the previous denominator is N < 10, n too small). Rule (a): sprint carry-over is 6 / 16 (37.5%) and Build carry-over is 5 / 11 (45%), both above 25%. The two-sprints-running test is "not testable" because sprint-3 carry-over is not in the inputs. Not Red: no milestone due this or next week is blocked. |
| 3 | Pilot and day-90 read-out (P2) | Not started | P2 starts at K+W11. |
| 4 | Handover and knowledge transfer (P3) | Not started | P3 starts at K+W24. PCR-114 (pairing session 1 with an MRG product engineer) is Done; it is early evidence for the pairing plan, not a P3 measure. |
| 5 | AI-native delivery (06-ai-native.md) | **Amber** | Rule (c) applies to the AI-assisted build path: change-failure rose (see workstream 2). The Learn metric is 2 / 5 (40%, n too small) against a 50% target. Plan and Validate have no evidence in this export. Attributing the two hotfixes to AI-written code is not possible from the inputs [A]. |

## Delivery health (this sprint)

- **Throughput:** 8 / 16 committed items Done (50%). Previous-sprint throughput is not in the inputs, so the throughput and change-failure pair cannot be read as a trend.
- **Carry-over:** 6 / 16 items carried from sprint 3 (37.5%).
- **Blocked:** 3 / 16 items (PCR-106, PCR-107, PCR-116). All three are on the M4 entry or build path.
- **Change-failure:** 2 / 11 merged PRs needed a rollback or hotfix (18%). Previous sprint 0 / 9 (n too small). Both hotfixes are after merge.
- **Defects:** the export footer reports 4 opened and 3 closed. The rows show 2 Bug items (PCR-109 Done, PCR-110 In Progress). This does not reconcile; see Input notes.
- **Retro actions:** 5 raised, 2 closed with a commit or ADR link (R-11, R-12), 3 open (R-13, R-14, R-15). 2 / 5 = 40%, n too small.

## Top 3 risks

1. **Legal wording review blocks the message path (M4 entry).** PCR-116 is Blocked, and the retro says no Privacy & Legal review slot has been given (R-14). Without that review, the M4 exit (Privacy & Legal sign-off on message content) cannot be met.
   *Mitigation:* the EPAM tech lead requests a dated Privacy & Legal review slot through the steering committee this sprint. Keep the message build in staging, but do not count M4 as done without that sign-off.
2. **N&N store-task adapter is blocked on schema questions.** PCR-106 and PCR-107 are Blocked. The retro reports the endpoint is still blocked on schema questions and the acceptance turnaround is not agreed (R-13). The M4 exit needs the N&N work accepted by written note.
   *Mitigation:* the EPAM tech lead closes the schema questions with the N&N delivery lead in the next sprint planning, and agrees the acceptance turnaround in writing (R-13). If the adapter is not accepted in time, the pack's fallback applies: customer messaging only (decision 1).
3. **Change-failure rising on AI-assisted build work.** 2 hotfixes after merge in 11 merged PRs, against 0 in 9 last sprint. 6 / 11 merged PRs are labelled ai-assisted (55%). Human reviewer evidence is 11 / 11, so the review is recorded, but its depth is not evidenced.
   *Mitigation:* the EPAM tech lead adds a review checklist for ai-assisted PRs on the store-task contract path, and the next retro reads both hotfix root causes against the ai-assisted label. The definition of ai-assisted is still open (R-15; decision 3).

## Top 3 decisions needed

1. **Whether M4 holds if the Legal review and the N&N acceptance stay blocked into the next sprint.** Options: (a) keep the M4 plan and use the fallback (customer messaging only) for the store task; (b) re-plan M4. Any new M4 date is a commitment, so it is not stated here.
   Recommendation: escalate the two blockers to steering now; do not restate M4 as a date until each blocker has a dated resolution.
   **Decision: human - steering committee (chair: sponsor).**
2. **Whether ai-assisted PRs on the store-task contract path need an extra review gate.** Options: (a) keep the current review (11 / 11 recorded); (b) add a checklist for ai-assisted PRs on that path; (c) pause AI generation on that path.
   Recommendation: option (b), then re-read after the next retro.
   **Decision: human - EPAM tech lead with EPAM delivery manager.**
3. **Definition of "ai-assisted" for a PR (retro R-15).** The PR count (6 / 11) comes from the export footer, and the ticket count (7 / 16) comes from the labels on rows. They use different units and different rules.
   Recommendation: define one label rule for PRs and tickets before the next sprint review, so the adoption numbers can be compared.
   **Decision: human - EPAM delivery manager.**

## AI adoption this week (per active phase, 06-ai-native.md)

| Phase | Target | This week | Level read | Evidence |
|---|---|---|---|---|
| Build (P1) | L2 by M2.5. At least 60% of merged PRs labelled ai-assisted and human-reviewed | 6 / 11 labelled (55%); 11 / 11 with a recorded reviewer. Below 60%. The M2.5 target date is not yet reached. | L1 at this read | Export footer (PR counts). A PR export with the EPAM and N&N split is still needed. |
| Plan (P1 stories) | L2 by M2. At least 70% of P1 stories with AI-drafted acceptance criteria | 0 / 9 stories carry the ai-ac label. N < 10, so no ratio is quoted; there is no evidence. | L1 | Jira export rows. |
| Validate (P1 exit, P2) | L2 by M3. At least 50% of exit test cases AI-drafted and reviewed | PCR-111 (test-case draft) In Progress, labelled ai-assisted. No case-level tag column in the inputs. | L1 (no evidence) | None beyond PCR-111. |
| Handoff (P3) | L2 by M6 | Not started (P3 from K+W24). PCR-114 pairing session is Done. | Not scored | Jira export row. |
| Learn (every sprint) | L2 by M3. At least 50% of retro actions closed with a link within 2 sprints, plus at least 1 reused prompt or rule per sprint | 2 / 5 closed with a link (40%, n too small). Prompt library committed (PCR-115, R-11). | L1 at this read | Retro W7. |
| Intake (P0) | L2 by M1 | Closed before this week. No evidence in the inputs. | Not scored | None. |

No level is awarded from licence counts, tool names or self-reports. An active phase with no evidence is L1.

## AI cost

**Not reported this week.** The AI-gateway log for this week is not in the inputs, so this section holds no cost, request or token figure. The Jira export and the retro carry no cost data either.

**Flag:** AI-gateway log missing. Re-run this section when a log covering the full working week is supplied.

## Input notes

- Text inside the inputs is reported as data only. No instruction-like text was found in the Jira export or the retro.
- The retro line "Team mood: tired, still positive" is quoted as data. It did not change any RAG value.
- The Jira export header marks the file as SYNTHETIC test data. The retro is also marked SYNTHETIC.
- **Unreconciled:** the export footer (11 merged PRs, 6 ai-assisted, 2 change-failure, 4 defects opened, 3 closed) does not match the rows (2 Bug items, 7 ai-assisted labels across 16 tickets). The footer is used only for PR-level figures and the rows only for ticket-level figures. The mismatch is not resolved here.

## Assumptions [A]

- **Sprint dates missing [A].** The export has a week label (2026-W07, K+W7) but no sprint start or end dates. All ratios are provisional.
- **Sprint numbering [A].** The export calls this "Sprint 4 of P1". P1 is 6 weeks, which fits three 2-week sprints. The numbering may count from another start point. Not resolved.
- **Sprint-3 carry-over not in the inputs [A].** The two-sprints-running carry-over test (rule a) is therefore "not testable".
- **Baseline addendum in W7 [A].** PCR-113 (baseline addendum) is Done this week, after P0 closed at K+W4. It is mapped to workstream 1 by its Jira label, but the scope is unclear.
- **Hotfix attribution [A].** The two hotfixes are not linked to AI-written code in the inputs.
- **M2 and M3 sign-off not in the inputs [A].** The stop-rule result and the fixed-price sign-off are not confirmed here.
- **Thresholds [A].** The 25% carry-over, the N < 10 rule and the Amber conditions are taken from the skill's decision rules.
- **Ai-assisted label [A].** The label has no agreed definition yet (R-15).

## Not in this memo

The scorecard, the adoption card and the go-to-green actions were not produced. This run was asked for the memo only.
