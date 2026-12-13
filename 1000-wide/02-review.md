---
kata: K 10.W.3 (write mode)
date: 2026-12-13
reviewed: 1000-wide/02-solution.md
reviewer: fresh Haiku 5.5 subagent, read only 02-solution.md, prompt = the kata's "sceptical bid-review director" prompt plus "patch wording per concern"
note: Critique text is condensed by the tutor, not verbatim. Same model family as the author; isolation is by instruction.
---

# Fresh-session review of the solution outline

## Three critiques

1. **Phase boundaries with hidden scope** (§2 P0 exit, §3 Integration, §5.6). The event/API schema is "agreed in P0" but is not in the P0 exit criteria, so N&N would start P1 on an unfrozen contract. The store-channel spike is build work inside a T&M phase with no cap. §5.6 says P1 exit "moves with the Phase 2 start (month 8)", which silently stretches the 27-week plan to about 35 weeks.
   *Suggested patch:* add to P0 exit "Event/API schema v1 signed by MRG Lead Architect and EPAM tech lead, frozen for P1; spike capped at 5 days, results only". Rewrite §5.6: Phase 2 data is a priced change request, P1 exit does not move without a signed change to §2.

2. **Governance the sub-vendor will exploit** (§3 Governance gate, Integration, Commercial hold). The acceptance note had no signatory, so silence could be read as acceptance and the milestone invoiced. N&N works in the shared repo and nothing reserved the schema files, so it could change the contract through its own PR. The 15% retention released at a "P2 day-30 check" that is not an exit in §2 (P2 exits at day 90).
   *Suggested patch:* schema files owned by EPAM; acceptance written and issued only by the EPAM tech lead; no response in 3 working days = rejection; retention released at P2 day-90 exit.

3. **Assumptions the client will dispute** (§5 items 3, 4, 5). Three named MRG people at 20% for about 4 months is unpriced and unowned. The 10-working-day Privacy & Legal turnaround is MRG's, yet P1 entry depends on it, with no remedy if it slips. Store devices are MRG's asset and unverified until P0 exit.
   *Suggested patch:* MRG names the three people by P0 exit, late = P1 moves day-for-day and is not an EPAM delay; Legal slip extends P1 day-for-day; unconfirmed devices are excluded from the 14-of-20 count.

## Weakest part and patch applied

**Weakest part: concern 2, the N&N governance plan.** The kata names this failure mode directly ("how exactly do you hold N&N accountable?"). A gate with no named acceptor is not a gate, and the retention date pointed at an event that does not exist in the plan.

**Applied in `02-solution.md` §3:**
- Schema files owned by EPAM, changed only by a change request signed by the EPAM tech lead; N&N PRs touching them rejected.
- Acceptance only by a written note from the EPAM tech lead; 3 working days of silence = rejection; no invoice without the note.
- Retention released at the P2 day-90 exit (was day-30, not in §2).

## Not applied (open, learner's call)

- Concern 1: P0 exit not yet updated with the frozen schema and the 5-day spike cap; §5.6 still says P1 exit moves with Phase 2. This one changes the timeline, so decide it before K 10.W.4 builds staffing on the phases.
- Concern 3: MRG commitments and day-for-day slip wording not added to §5/§6.
- I judge all three as valid. The 5-day cap and the 3-working-day rule are suggested numbers, not MRG or EPAM policy.
