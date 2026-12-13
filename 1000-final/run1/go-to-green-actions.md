# Go-to-green actions: week 2026-W07 (SYNTHETIC TEST DATA)

> SYNTHETIC TEST DATA. One action per tripped indicator. Owners are roles from `1000-wide/05-plan.md`; no person is named. Target dates are the K+W8 steering (monthly cadence), the K+W10 M4 milestone, or the next sprint planning [A: sprint 5 date not in inputs]. No action bypasses a gate in `05-plan.md` §2. No action sets a new commitment: any date that changes M4 is for steering (see memo D1).

| # | Tripped indicator (from scorecard) | Action | Owner (role) | Target date | Gate check |
|---|---|---|---|---|---|
| G1 | Carry-over 6 / 16 (37.5%), above the 25% line | Re-scope sprint 5 so that Blocked items are not carried as committed. Move PCR-106, 107 and 116 out of the sprint commitment until their blockers clear. | EPAM tech lead | Sprint 5 planning [A] | Plan rule: no change to M4 scope without steering. |
| G2 | N&N store-task adapter blocked (PCR-106, 107) on schema questions | Close the open schema questions with the N&N delivery lead. Freeze event/API schema v1 (PCR-105), which M2 required frozen. | EPAM tech lead | K+W8 steering (schema status); frozen before K+W10 M4 | N&N work must still be accepted by written note from the EPAM tech lead (`02-solution.md` §3). Not bypassed. |
| G3 | Legal review blocked (PCR-116); no Legal slot given (retro R-14) | Raise a dated Privacy & Legal review slot at steering, with the message wording as the item. | EPAM delivery manager (asks); MRG Privacy & Legal (gives the slot) | K+W8 steering; slot must exist before M4 at K+W10 | M4 requires legal basis confirmed by Privacy & Legal. Not bypassed. |
| G4 | Change failure 2 / 11 (18.2%), up from 0 / 9 | Require regression evidence on every merged PR that touches the store-task contract, before merge. Add a short review checklist for ai-assisted PRs. | EPAM tech lead | Sprint 5 planning [A]; measured in the M4 test report | Test report before M4 (`05-plan.md` §2). Required, not replaced. |
| G5 | AI-assisted PR share 6 / 11 (54.5%), below the 60% target | Adopt the "ai-assisted" definition (retro R-15) and apply it to every PR, EPAM and N&N separately. Measure the share against the label, not the tool. | EPAM tech lead | Sprint 5 planning [A] | Label definition is a decision for the tech lead (memo D2). |
| G6 | DIAL test-case draft failed source check ("source check missing"), feeding the M4 test report | Re-run the failed drafts through the source check. No AI-drafted case enters the P1 exit test report until the check passes and a named human reviewer signs it. Tag the test-case export so Validate can be measured. | EPAM QA lead | Before the M4 test report, K+W10 | Test report before M4 (`05-plan.md` §2). Required. |
| G7 | Cost per merged PR +77% ($12.22 to $21.64) with throughput +22%; AI spend +116% | Tag gateway spend to the PR or story where possible. Set a per-week AI-spend review with a stated threshold. | EPAM delivery manager | K+W8 steering pack | No cost threshold is set in the pack; escalation on cost is human (memo D3). |
| G8 | Plan-row adoption: 0 / 16 stories with an `ai-ac` label (no evidence) | Decide the AC label convention, or record AC drafting in Jira. Count it at each sprint planning. | EPAM BA (with EPAM tech lead) | Sprint 5 planning [A] | Labels follow the convention in G5. |

## Not tripped, watch only

- **Retro closure 2 / 5 (40%):** N = 5, so n too small. Not scored. Re-check at the next retro.
- **Build defects:** footer says 4 opened, export lists 2 Bug rows. Reconcile the defect count before the next scorecard.
- **Build "human review" 11 / 11:** present, not tripped.

## Human-owned (not actions)

- Any new M4 date or scope change: steering (memo D1).
- The "ai-assisted" definition and the merge condition for store-task PRs: EPAM tech lead (memo D2).
- Any AI-cost escalation: EPAM delivery manager with EPAM finance (memo D3).
