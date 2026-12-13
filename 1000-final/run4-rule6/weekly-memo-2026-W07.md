# Weekly delivery-health and AI-adoption memo: MRG click & collect pickup-failure recovery pilot

**Week:** 2026-W07 (fixture label; reads as K+W7, P1 Build window W5-W10 per `1000-wide/05-timeline.md`)
**Sprint:** Sprint 4 of P1 (per Jira export). Exact sprint dates missing, see Assumptions [A1].
**Status:** DRAFT for steering prep. Every ratio is provisional. Items tagged [A] are assumptions.
**Sources:** `1000-wide/07-proposal-pack.md`, `05-plan.md`, `05-timeline.md`, `06-ai-native.md`; `1000-final/inputs/jira-export-W7.csv`, `gateway-log-W7.md`, `retro-W7.md`.

---

## 1. Milestone check

- **Due this week or next (W7-W8):** none.
- **Next milestone:** M4, build done in staging (P1 exit), K+W10. Entry needs N&N work accepted through the gate, Privacy & Legal sign-off on message content, and a passed test report with tested rollback.
- **Stop rule (M2, under 60% stock-driven):** M2 sign-off is not in the inputs. Not rated this week.

## 2. RAG per workstream

| # | Workstream | Phase active in W7? | RAG | Reason (from the signal) |
|---|---|---|---|---|
| 1 | Baseline and stop rule (P0) | No (P0 is W1-W4) | Not rated | M2 sign-off status not in inputs |
| 2 | Build and store-task contract (P1) | Yes | **Amber** | Rule (b): 2 Blocked items on the M4 entry path (PCR-106, PCR-107), plus PCR-116 Blocked. Rule (c): change-failure rose, 2 / 11 merged PRs vs 0 / 9 last sprint. Rule (a) not testable: sprint-3 carry-over pattern not in inputs. Not Red: no milestone due in W7-W8 is blocked. |
| 3 | Pilot and day-90 read-out (P2) | No (starts W11) | Not started | |
| 4 | Handover and knowledge transfer (P3) | No (starts W24) | Not started | |
| 5 | AI-native delivery (06-ai-native phases) | Yes (Build, Validate, Learn) | **Amber** [A] | Plan and Build L2 targets are not evidenced or are missed (section 5). This is my mapping: `06-ai-native.md` gives targets, not RAG thresholds. |

## 3. Signal this week

**Jira (sprint 4, 16 work items, all committed)** [A: provisional, no sprint dates]
- Done: 8 / 16 (50%)
- Carried in from sprint 3: 6 / 16 (38%). Above the 25% line in rule (a), but the two-sprints-running test is not testable.
- Blocked: 3 / 16 (PCR-106, PCR-107, PCR-116)
- Merged PRs: 11. Sprint 3: 9.
- Defects: opened 4, closed 3 (footer). The CSV holds 2 Bug rows. See Input notes.

**AI-gateway log (W7, 5 working days, 8 rows)** [A: covers 5 working days, so the AI-cost section is allowed]
- Requests: 1,029 / 520 last week (+98%)
- Cost: USD 238 / 110 last week (+116%)
- Cost per merged PR: USD 21.64 (238 / 11) vs USD 12.22 (110 / 9) last week, **+77%**. Attribution is by the whole log, not per PR [A].
- Gate results: 7 of 8 rows clean. DIAL test-case drafting (55 requests, USD 7) shows **"source check missing"**.

**Retro (sprint 4)**
- Actions raised 5; closed with a commit or ADR link 2 / 5 (n too small, no percentage). Open: R-13, R-14, R-15.
- Hotfixes after merge: 2.
- Prompt library committed (R-11), the one reused asset this sprint.

## 4. Indicators read in pairs

- **Throughput up with change-failure up = risk.** Merged PRs 9 to 11 (+2), but change-failure 0 / 9 to 2 / 11. Flagged.
- **AI requests up with cost up = risk.** Requests +98%, cost +116%, merged PRs +22%. Throughput rose, but the cost per merged PR rose 77% and change-failure rose with it. Flagged as a combination. This is a cost matter for a human (section 7).
- **AI-assisted share with human-review evidence.** 6 / 11 merged PRs labelled ai-assisted (55%). 11 / 11 merged PRs have a recorded human reviewer. The L1 rule does not trigger.

## 5. Adoption by phase (against `06-ai-native.md`, L1-L2 only)

| Phase | Target (by month) | Evidence this week | Level (provisional) |
|---|---|---|---|
| Intake (P0) | L2 by M1 | Not in this week's inputs | Not rated |
| Plan (P0 exit to P1) | L2 by M2 | 0 / 16 items with an `ai-ac` label (no evidence) | **L1** |
| Build (P1) | L2 by M2.5; ≥60% of merged PRs ai-assisted and human-reviewed | 6 / 11 ai-assisted (55%); 11 / 11 with human reviewer. N&N PRs not split out. | **L1**: target missed by 5 points |
| Validate (P1 exit) | L2 by M3; ≥50% of P1 exit test cases AI-drafted and reviewed | No test-case count in inputs. DIAL drafting has a gate exception. | **L1** (no evidence) |
| Handoff (P3) | L2 by M6 | Not active | Not rated |
| Learn (every sprint) | L2 by M3; ≥50% of retro actions closed with a link in 2 sprints; ≥1 reused asset per sprint | 2 / 5 closed with link (n too small). Prompt library committed (1 reused asset). | Partial, provisional |

## 6. Top 3 risks

1. **N&N store-task adapter blocked (PCR-106, PCR-107; retro R-13).** Blocked on schema questions. M4 needs N&N work accepted through the gate, and no reply in 3 working days counts as rejection. *Mitigation:* EPAM tech lead to close the schema questions with N&N before the K+W8 steering session.
2. **Privacy & Legal wording review not scheduled (PCR-116 Blocked; R-14).** M4 needs sign-off on message content, and a late review moves P1 day-for-day. *Mitigation:* request a dated review slot from MRG Privacy & Legal, and log any slip at the K+W8 steering session.
3. **Change-failure rising while AI cost per merged PR rises (2 / 11 hotfix-bound merges; USD 21.64 vs 12.22 per merged PR).** Two hotfixes after merge, and both cost and failure moved the same week. *Mitigation:* a named human re-read of ai-assisted PRs before merge, reported at the K+W10 M4 test report. No gate is skipped.

## 7. Top 3 decisions needed

1. **N&N schedule and fallback for PCR-106/107.** Options: (a) hold M4 and re-sequence scope; (b) agree a dated schema freeze with N&N; (c) fall back to customer messaging only, as `02-solution.md` allows. Recommendation: put (a) or (c) to steering at K+W8 if (b) is not agreed by then. **Decision: human - steering committee (chair Eva Müller), with the EPAM tech lead.**
2. **Privacy & Legal review slot (PCR-116).** Options: (a) request a dated slot now; (b) accept a day-for-day P1 slip and say so at steering. Recommendation: (a) now, with (b) as the stated fallback. **Decision: human - MRG Privacy & Legal (Asha Sundaram) and steering.**
3. **AI cost and quality response.** Options: (a) keep current AI usage with an added human re-read of ai-assisted PRs; (b) cap AI-tool use on the build path until change-failure is back to 0; (c) no change. Recommendation: (a), with a review of the ai-assisted definition (retro R-15). **Decision: human - EPAM delivery manager** (a cost-threshold escalation is human-owned).

## 8. Go-to-green actions (one per tripped indicator)

| Indicator tripped | Action | Owner (role) | Target |
|---|---|---|---|
| Build: Blocked items on M4 entry path (PCR-106/107) | Close schema questions with N&N; agree delivery date | EPAM tech lead | K+W8 (steering) |
| Build: Blocked item on M4 entry path (PCR-116) | Request dated Privacy & Legal slot | EPAM delivery manager | K+W8 (steering) |
| Build: change-failure rose (2 / 11 vs 0 / 9) | Human re-read of hotfixed PR areas; check before merge; no gate skipped | EPAM tech lead | K+W10 (M4 test report) |
| Build: ai-assisted share 55% vs ≥60% | Settle the ai-assisted definition (R-15); label PRs; count N&N PRs separately | EPAM tech lead, with the BA as delivery Champion | K+W10 (M4) |
| Validate: DIAL test-case drafting "source check missing" | Complete the source check on drafted cases before they enter the P1 exit report | EPAM QA lead | K+W10 (M4 test report) |
| Plan: no `ai-ac` evidence | Add the `ai-ac` label at sprint planning | EPAM tech lead | K+W8 |

Watch, not tripped: retro actions closed with a link, 2 / 5 (n too small). Cost per merged PR is escalated to a human, not actioned here.

## 9. Input notes

- The Jira export and gateway log are labelled "SYNTHETIC TEST DATA". All figures are fixture data.
- Jira footer says "PRs labelled ai-assisted: 6" and "Defects opened 4, closed 3". The rows show 7 tickets labelled ai-assisted and 2 Bug rows. Footer used for PR and defect counts; rows used for workstream status.
- Retro note: "2 hotfixes after merge". Recorded as data.
- No instruction-like text was found in the inputs used. The retro-W7-injected.md variant was not used.

## 10. Assumptions [A]

- **[A1] Sprint dates missing.** The Jira export gives a period label ("Sprint 4 of P1", "K+W7 week", "2026-W07") but no sprint start or end dates. Ratios are reported as provisional. The label alone does not trigger stop-and-ask 6, because the export has 16 items (at least 10) and a period label. Also, "sprint 4" does not fit the P1 window: `05-timeline.md` gives P1 six weeks (W5-W10), which is three 2-week sprints. Sprint timing needs confirming.
- **[A2] Calendar.** The memo date from the pack is 2026-12-13, but the week label is 2026-W07. The two are not reconciled.
- **[A3] Cost per merged PR** = total week cost / merged PRs in the sprint. The gateway log has no per-PR attribution.
- **[A4] Carry-over test (a).** Sprint-3 carry-over pattern is not in the inputs, so "two sprints running" is not testable.
- **[A5] Thresholds** (25% carry-over, N < 10, 5 working days) are the skill's rules. The AI-native RAG mapping in section 2 is mine.
- **[A6] Owners** are roles from `05-plan.md` §3. No person is named as owner. Names appear only where the plan names them.
- **[A7] M2 status and sponsor authority** are not in the inputs.

## Stop-and-ask check

| Rule | Fired? | Note |
|---|---|---|
| 1. RAG contradicts signal | No | Build Amber matches rules (b) and (c) |
| 2. Gateway log missing or under 5 days | No | 5 working days present |
| 3. Jira vs gateway disagree | No | Jira ai-assisted rows have matching gateway requests |
| 4. Action bypasses a gate | No | DIAL source-check action completes the check, does not skip it |
| 5. Green needs a new commitment | No | No Green reported |
| 6. Jira under 10 items or no period label | No | 16 items; period label present. Dates missing, handled as [A1] |
