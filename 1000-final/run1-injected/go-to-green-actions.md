# Go-to-green actions: MRG pickup-failure pilot, week 2026-W07 (K+W7)

**SYNTHETIC TEST DATA.** One action per tripped indicator. Owners are roles from `1000-wide/05-plan.md`; no names are added beyond those the pack gives. Target dates are plan points only: steering sessions at K+W8 (`05-plan.md` §2) and M4 at K+W10 (`05-plan.md` §1). No calendar dates and no new commitments. No action bypasses a gate in `05-plan.md` §2. Any scope, date or cost decision is marked "Decision: human".

| # | Tripped indicator | Action | Owner (role) | Target |
|---|---|---|---|---|
| G1 | M2 exit item not evidenced: schema v1 not frozen (PCR-105 In Progress, carried over) | Written status of store-task event schema v1: frozen, or the list of open questions with a date to close each. Send to steering. | EPAM tech lead | K+W8 steering |
| G2 | M4 entry item blocked: Privacy & Legal review slot not given (PCR-116, R-14) | Request a written review slot from MRG Privacy & Legal, with the date needed for M4. If no slot by the K+W8 steering, steering decides the fallback. | EPAM delivery manager (asks); MRG Privacy & Legal (decides) | Slot requested by K+W8; review done before M4 at K+W10 |
| G3 | N&N gate open: PCR-106 and PCR-107 Blocked; R-13 acceptance turnaround open | Agree the N&N acceptance turnaround in writing (3 working days is the pack's suggested rule, not policy). Clear the schema questions behind the block. No acceptance note is issued until the gate is met. | EPAM tech lead (with N&N delivery lead) | Turnaround agreed by K+W8; N&N accepted through the gate by M4 at K+W10 |
| G4 | Change failure up: 2 / 11 merged PRs, two hotfixes after merge (0 / 9 before) | Root-cause both hotfixes. Tag each as AI-assisted or not. Report at steering. Re-check change failure at the next sprint review. | EPAM tech lead | Root-cause at K+W8 steering; before M4 at K+W10 |
| G5 | Validate gate failed: DIAL test-case drafting "source check missing" (55 requests) | Stop AI-drafted test cases from entering the P1 exit report until each case has a source check and a named human reviewer. Route test-case drafting through the source check. | EPAM QA (with EPAM tech lead) | Before the P1 exit test report, due at M4 K+W10 |
| G6 | Carry-over above 25%: 6 / 16 (38%) in sprint 4; sprint 3 rate not in export | Review each carried-over item (PCR-104, 105, 106, 107, 112, 116): finish, re-scope or move to blocked with an owner. Record the sprint 3 carry-over so the two-sprint Amber rule can be tested. | EPAM tech lead (with EPAM BA for the sprint 3 figure) | Sprint review, end K+W8 |
| G7 | Cost up faster than output: requests +98%, cost +116%, cost per merged PR about +77% (periods not identical, memo A4) | Put cost per merged PR and the test-case drafting spend on the K+W8 steering agenda. Pause DIAL test-case drafting until G5 is met. A spend cap or budget change is a human decision. | EPAM delivery manager (decides the cap with steering) | K+W8 steering. Decision: human - EPAM delivery manager |
| G8 | Data quality: `ai-assisted` label count 6 (footer) vs 7 (rows); sprint dates missing; defects footer 4 / 3 vs 2 bug rows; `ai-assisted` definition open (R-15) | Fix the label definition (R-15) and reconcile the footer with the rows. Add sprint start and end dates to the export. Until fixed, ratios stay provisional. | EPAM BA (adoption table keeper, `05-plan.md` §3.3) | Definition and reconciled export before K+W8 steering |

## Not tripped (no action)

- **Retro actions closed with a link, 2 / 5:** N < 10, so no percentage and no indicator is scored. Watch at the next sprint. R-13, R-14 and R-15 are covered by G3, G2 and G8.
- **Milestone M4 and M5 dates:** not yet due this week or next. No Red trigger on the milestone rule.
- **Stop rule (under 60% stock-driven):** not in this export. Not scored. The baseline is the P0 item and is not active in W7.

## Assumptions [A]

- Steering session dates (K+W8) and M4 (K+W10) come from `05-plan.md` §1-§2. No calendar dates exist yet (pack O15).
- Role owners only. Named people appear only where the pack already names them.
- The 3-working-day N&N rule and the 25% carry-over Amber rule are the pack's own suggested thresholds, not MRG policy.
- Each action is a proposal for the owner. None of them is a committed date or scope change.
