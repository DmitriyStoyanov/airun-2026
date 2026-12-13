---
opportunity: Meridian Retail Group (MRG), click & collect pickup-failure recovery pilot
date: 2026-12-13
kata: K 10.W.3 (write mode)
case: A (Meridian Retail Group)
status: DRAFT. Items tagged [A] are my assumptions, not Meridian or EPAM facts. Dmitry to confirm or change.
built_on: 1000-wide/00-rfp.md, 1000-wide/01-qualification.md, 100-final/opportunity-brief.md, modules/001-reference-cases.md §Case A
---

# Solution outline: click & collect pickup-failure recovery pilot

**Context caveat.** The RFP is our own K 10.W.1 draft, not an MRG document. The M200-M500 carry-forward packs were not used as inputs; the outline stands on the RFP, the qualification memo and the 100 brief.

## 1. Approach (one paragraph)

We build a rules-first recovery flow inside MRG's existing platform (strangler only, no downtime, SAP stays read-only ground truth). First we measure the real baseline on 12 months of Snowflake data and prove the store can receive a confirm-or-hold task. Then we build three things: a stock-confidence rule on click & collect orders, customer messages for out-of-stock and delay (refund timing stated), and a store task with an associate script. We pilot in 20 stores against matched control stores for 90 days, and hand over to the MRG product team with pairing throughout. AI is added only where it beats the rules baseline in the pilot data; the default answer is no AI. This follows the qualification memo's deal-breaker rule: price is not tied to the 70% outcome target (`01-qualification.md`, Deal-breaker).

## 2. Phases

| Phase | Entry (artefact or sign-off) | Exit (artefact or sign-off) | Duration | Owner role |
|---|---|---|---|---|
| **P0 Discovery and baseline** (T&M) | Kickoff held; Snowflake read access granted; NDA/DPA for data access signed | Baseline report on 12 months of cancellations, signed by Head of Retail Ops; stock-driven share of cancellations stated (**stop rule: under 60% = stop and re-scope with MRG**); store-channel spike result (one store, one task path, measured SAP sync latency); price for P1-P3 fixed and agreed; **event/API schema v1 signed by MRG Lead Architect and EPAM tech lead and frozen for P1; spike capped at 5 working days, results only** [patched after review concern 1] | 4 weeks [A] | EPAM delivery manager |
| **P1 Build (rules-first)** | P0 exit signed; fixed price agreed; ADR for any stack deviation approved by Lead Architect; legal basis for customer messaging confirmed by Privacy & Legal | Rules check, customer messages and store task running in staging; test report with pass on the agreed acceptance cases; rollback tested; Privacy & Legal sign-off on message content and data use; N&N deliverables accepted through the gate in §3 | 6 weeks [A] | EPAM tech lead |
| **P2 Pilot** | P1 exit signed; 20 stores and matched control stores named and agreed; go-live checklist signed by Retail Ops; baseline frozen | Day-90 review pack: pilot vs control cancellation rate, customer message outcomes, associate task completion; go / no-go recommendation signed by MRG VP Digital. A miss on the 70% target is a finding, not a payment condition | 13 weeks (90 days from pilot start) [A] | EPAM delivery manager + MRG Retail Ops |
| **P3 Handover** | P2 exit signed | Runbook, documentation and rule configuration handed to MRG product team; two pairing sessions per MRG engineer done; MRG team ships one rule change unaided; acceptance signed by Lead Architect | 4 weeks [A] | EPAM tech lead + MRG product lead |

Total about 27 weeks from kickoff [A]. The day-90 review is pilot start + 90 days, as in RFP §2. `00-rfp.md` §6 was corrected to match (K 10.W.8).

## 3. Outsourced capability: store-side task integration with N&N [A]

Assumption: EPAM has no in-house experts in MRG's store POS/OMS task channel (`01-qualification.md`, R1 and fit score 4: "needs POS/OMS work we have not scoped"). We outsource that piece to **N&N** [A: the kata's placeholder name for a sub-vendor, not a real contract]. Scope: the connector that delivers the confirm-or-hold task to the store device or POS screen and returns the associate's answer.

- **Integration.** Our team owns the contract: an event/API schema (task created, task answered, task expired) agreed in P0 and versioned in the repo. **Schema files are owned by EPAM and change only by a change request signed by the EPAM tech lead; N&N pull requests that touch them are rejected.** N&N builds only the store-side adapter behind that contract, in the shared repo, through pull requests reviewed by our tech lead. They do not touch the rules logic or customer messages.
- **Governance gate.** Nothing from N&N reaches staging without: contract tests green, a staging demo on one store device, a defect list with no open severity 1-2, and a security and data check against the MRG AI and data-handling rules. **Acceptance is a written note issued only by the EPAM tech lead and kept in the repo. No response within 3 working days counts as rejection, never as acceptance. N&N cannot invoice a milestone without the note.** [patched after review, see `02-review.md`]
- **Data.** N&N works on synthetic or masked data only, never production customer data (RFP §4, AI and data handling).
- **Commercial hold.** Payment to N&N is milestone-based on gate acceptance; 15% retained until the P2 day-90 exit, the same exit as §2 [A]. [patched after review]
- **Escalation path.** N&N delivery lead → EPAM tech lead (48 hours) → EPAM delivery manager (next business day) → EPAM account lead. MRG Lead Architect is informed of any gate failure that moves a phase exit.
- **Fallback.** If the gate fails twice or N&N cannot meet the P1 exit date, we drop to customer messaging only (UC6 in the 100 brief) and tell MRG at once; the store task moves to a later decision. This is the same fallback as qualification risk R1.

## 4. Compliance shape

**Turn-key (EPAM-delivered solution)**, reached through an RFP-led bid [A]. Why it matters: Turn-key allows EPAM pre-approved tools plus anything cleared by the EPAM Data Classification Matrix, and **PII triggers a compliance assessment and DPO sign-off** (`modules/1000-management/1000-wide-katas.md`, Compliance-shape reference). Customer messages use order and contact data, so that assessment is on the P1 entry path. The MRG tool allow-list may be stricter and wins where it is (RFP §4). Not cross-checked against the real EPAM GenAI policy and Classification Matrix; delivery lead and legal must confirm the shape.

## 5. Key assumptions (each bounded)

1. Baseline stock-driven share of counter cancellations is at least 60%. Test: P0 baseline report. Below that, stop.
2. SAP stock sync latency allows a rules check to help: at most 15 minutes delay on the pilot stores [A: number is mine]. Test: P0 spike.
3. At least 14 of 20 pilot stores can receive and answer the store task on a device they already have; stores whose devices are unconfirmed at P0 exit are excluded from the count [patched, review concern 3]. Test: P0 spike plus P1 staging demo. If not, P2 starts with messaging only in the rest.
4. Privacy & Legal answers the legal-basis question within 10 working days of the request. The first 5 working days of delay are absorbed by EPAM (priced in `04-estimate.xlsx`); every later day moves P1 day-for-day and is not an EPAM delay [patched, review concern 3].
5. MRG gives named people: 1 product lead, 1 Retail Ops contact, 1 architect, each at least 20% of their time through P2, named by P0 exit. Late naming moves P1 day-for-day and is not an EPAM delay [A; patched, review concern 3].
6. Phase 2 data (cross-channel inventory) is not needed for the pilot; the rules use the Phase 1 SAP read feed only. If it is needed, it is a priced change request and P1 exit does not move without a signed change to §2 [patched, review concern 1].

## 6. Client-side dependencies

- Snowflake read access and the 12-month cancellation data by day 5 of P0.
- Matched control stores chosen by Retail Ops before P2 entry.
- Privacy & Legal decisions: legal basis for messaging; AI-tool allow-list (does it cover DIAL or CodeMie?).
- Staging environment on the commercetools / Apollo / Kafka stack with a SAP read replica or test feed.
- Associate time for the store script walk-through in 2 stores before go-live.

## 7. Out of scope

Writing to SAP ECC; the six regional CRMs, loyalty and ML personalisation; payment flow, card data and PSD2 SCA; marketing automation; any rollout beyond the 20 pilot stores; AI models unless P2 data shows they beat the rules baseline and MRG approves it as a change.

## Not done / open

- Phase lengths, 15% retention, 15-minute latency and the 14 of 20 store threshold are my numbers.
- N&N, its area and the escalation names are placeholders. No EPAM rate card, capacity or sub-vendor list was used.
- No estimate here: K 10.W.4 and 10.W.5 build it on top of this outline.
- Compliance shape not checked against the actual EPAM GenAI policy.
- Fresh-session review done (`02-review.md`). All three concerns are now applied (concern 2 in K 10.W.3; concerns 1 and 3 in K 10.W.8, because `04-estimate.xlsx` and `05-plan.md` already assumed them). The 5-day cap and the 3-working-day rule are suggested numbers, not MRG or EPAM policy.
