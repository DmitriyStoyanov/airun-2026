---
type: module-proposal
module_id: 1111
title: Non-Engineering Path Proposal
created: 2026-06-16
last_reviewed: 2026-06-16
status: draft
audience: non-engineering
related_module: 1111-assembly-line
---

# Module 1111 Non-Engineering Path Proposal

> Authoring note: this is a proposal for the non-engineering guide inside Module 1111. It is not yet learner-facing course content.

## Proposal in one sentence

The Non-Engineering Path should be a short self-contained workbook: choose a safe run mode, use your own artefacts or the built-in samples, run one feature through ten factory roles in an approved chat, read the handoffs, and write a stakeholder-ready Factory Readout.

## Simplification target

The previous proposal had the right ingredients, but it read like a dense design spec. The learner version should feel closer to a guided worksheet.

Keep the document self-contained, but split it into two layers:

1. **Core workbook:** the learner follows this from top to bottom.
2. **Appendices:** sample artefacts and prompt cards live here, so they do not overload the first read.

The first half should answer: *what do I do next?* The second half should answer: *what can I copy if I am missing an artefact or prompt?*

## Workbook shape

Use five blocks. Each block is short and action-led.

| Block | Learner action | Output |
|---|---|---|
| 1. Choose | Pick `sample`, `mixed`, or `own safe project`. | Run mode selected. |
| 2. Fill | Write one feature and fill the intake table. | Run sheet ready. |
| 3. Run | Paste ten role prompts in order. | Role outputs or documented stop. |
| 4. Read | Mark seams and person-owned decisions. | Evidence table. |
| 5. Recommend | Write adopt / pilot / defer. | Factory Readout. |

Use one repeated step format:

```markdown
### Step N — <action>

**Do.** <one action>
**Why.** <one sentence>
**Factory role.** <what this artefact or action does inside the AI Factory>
**Copy.** <template or prompt>
**Done when.** <visible result>
**Stop if.** <finding to record instead of guessing>
```

## Why the factory asks for these pieces

Add this compact explanation before the steps. It gives the learner the reason for each artefact without adding theory.

| Piece | Why it exists in the AI Factory |
|---|---|
| Run mode | Sets the safety boundary: sample data, mixed inputs, or learner-owned artefacts. |
| Feature brief | Gives every role the same work item to carry through the line. |
| Run sheet | Shows which artefact feeds each role and which decisions stay with people. |
| Role outputs | Create the handoffs: each role writes what the next role needs. |
| Seam ledger | Shows where a handoff worked, under-supplied, over-supplied, went missing, or routed wrong. |
| Person-owned decisions | Marks the gates where the factory must pause instead of deciding alone. |
| Factory Readout | Turns the run evidence into a team decision: adopt, pilot with fixes, or defer. |

## Front page

The first page should be small enough to scan in under a minute.

```markdown
# Run Your AI Factory

You will run one safe feature through ten factory roles:
Consulting -> Product -> Design -> Architecture -> Engineering -> Data -> Infrastructure -> Security -> QA -> Delivery.

You can use your own course artefacts, the sample artefacts in this guide, or a mix.

You will produce:
- one run sheet;
- ten role outputs, or a documented stop;
- at least 3 seam findings;
- at least 2 person-owned decisions;
- one Factory Readout: adopt / pilot with fixes / defer.

Main rule:
Do not make the run look clean. Run it once, record the gaps, and explain what the team should harden next.
```

## Block 1 — Choose

### Step 1 — Pick a run mode

**Do.** Choose how much of the run uses your own artefacts.

**Why.** Nobody should be blocked because a previous kata was missing or incomplete.

**Factory role.** This sets the input boundary for the factory. The line needs to know whether it is learning from sample artefacts, learner artefacts, or a mix before any role starts.

**Copy.**

```markdown
Run mode:
- [ ] Sample run: I use the built-in sample artefacts.
- [ ] Mixed run: I use my artefacts where I have them, and samples for the gaps.
- [ ] Own safe project: I use my artefacts after removing confidential details.

Reason:
[one sentence]
```

**Done when.** One box is checked.

**Stop if.** Your project contains client-confidential, regulated, or restricted details. Use the sample run.

### Sample is a valid route

Say this plainly in the final workbook:

> If you did not finish a kata, use the sample artefact. The goal is to run the factory and learn from the handoffs. You can repeat the run with your own artefacts later.

## Block 2 — Fill

### Step 2 — Write one feature

**Do.** Use your own safe feature or the sample feature.

**Why.** The factory needs one concrete task to carry through the line.

**Factory role.** The feature is the payload. Every role works on the same payload, so the run shows whether the line can preserve intent from Consulting to Delivery.

**Copy.**

```markdown
Feature:
[2-3 sentences]

Users:
- [user 1]
- [user 2]

Acceptance criteria:
- [observable condition]
- [observable condition]
- [observable condition]

Safe-data note:
This run uses representative training details only.
```

**Done when.** The feature is understandable in 60 seconds.

**Stop if.** The feature needs restricted data. Use the sample feature below.

### Sample feature

```markdown
Sample case: Meridian Retail cart lookup

Feature:
Store associates can retrieve a verified customer's online cart at the point of sale and see item availability for the current store.

Users:
- Store associate
- In-store customer
- Store manager who reviews lookup failures

Acceptance criteria:
- The associate searches by verified customer identity.
- The cart list shows item name, quantity, and store availability.
- The lookup response appears within 2 seconds for normal traffic.
- If lookup fails, the screen shows a safe fallback message and logs the reason.
- The flow does not expose payment details or private account fields.
```

### Step 3 — Fill the run sheet

**Do.** Map each role to your artefact or a sample artefact.

**Why.** The run sheet shows what entered the factory.

**Factory role.** The run sheet is the context map. It tells the factory which artefact feeds each role and which decision the role must surface to a person.

**Copy.**

```markdown
| Role | Source: own / sample | Artefact used | Decision a person owns |
|---|---|---|---|
| Consulting / SME | | | |
| Product / BA | | | |
| Design | | | |
| Architecture | | | |
| Engineering | | | |
| Data | | | |
| Infrastructure / Ops | | | |
| Security | | | |
| QA | | | |
| Delivery / PM | | | |
```

**Done when.** Every row has `own` or `sample`.

**Stop if.** A row is blank. Use the sample artefact for that role.

## Block 3 — Run

### Step 4 — Run the ten role stations

**Do.** Paste one role prompt at a time into an approved chat and copy the output into your run sheet.

**Why.** This gives non-engineering learners a factory run without repository setup.

**Factory role.** This creates the line. Each role output becomes the next role's input, so the learner can see the handoffs instead of reading role artefacts in isolation.

**Copy.**

```text
Run rule:
Use only the feature, run sheet, prior role outputs, and artefact text I provide.
Do not invent business facts.
If information is missing, write SEAM FINDING and name which earlier role should have provided it.
Do not make person-owned decisions. Write HUMAN GATE instead.
Keep the output concise.
```

Run roles in this order:

```text
1. Consulting / SME
2. Product / BA
3. Design
4. Architecture
5. Engineering
6. Data
7. Infrastructure / Ops
8. Security
9. QA
10. Delivery / PM
```

**Done when.** You have ten role outputs or a documented stop.

**Stop if.** A role cannot continue without missing context. Record the seam. Do not fill the gap from memory.

### Run guardrails

Keep this card short:

- Use one chat thread and one run sheet.
- Ask each role once.
- Keep outputs short.
- Do not repair missing context silently.
- Use sample artefacts when a gap blocks the run.
- A stalled run can pass when the evidence is clear.

## Block 4 — Read

### Step 5 — Fill the seam ledger

**Do.** Record at least 3 handoff findings.

**Why.** The seam ledger shows which handoff the team should harden first.

**Factory role.** The seam ledger is the diagnostic layer. It shows where the line loses context, sends too much context, skips an owner, or routes work to the wrong role.

**Copy.**

```markdown
| From | To | Mark | Evidence | What should improve |
|---|---|---|---|---|
| Consulting | Product | under-supply | Product had no target user priority. | Consulting output should name primary user priority. |
| Product | Design | clean | Design had user story, scope, and acceptance criteria. | No change. |
| Design | QA | under-supply | QA lacked accessibility acceptance criteria. | Design output should carry accessibility checks. |
```

Use these marks:

- `clean`: the next role had what it needed.
- `under-supply`: the previous role missed something.
- `over-supply`: the previous role carried too much or unclear information.
- `missing`: no role owned the handoff.
- `routing`: the work went to the wrong role.

**Done when.** At least 3 seam rows exist.

**Stop if.** A row says only "unclear" or "communication issue." Rewrite it with the two roles and the missing or extra information.

### Step 6 — Fill the person-owned decisions

**Do.** Record at least 2 decisions the factory must not make alone.

**Why.** Non-engineering learners own judgment calls: scope, risk, customer impact, and release recommendation.

**Factory role.** Person-owned decisions are the human gates. They keep the factory from silently accepting risk, changing scope, or making customer-facing decisions without an owner.

**Copy.**

```markdown
| Decision | Owner | Status | Evidence | Next action |
|---|---|---|---|---|
| Decide whether cart editing is in scope | Product owner | recorded-open | Product output marked cart editing out of scope. | Revisit after pilot. |
| Decide retention for lookup logs | Data owner | missed | Data output raised retention, but Delivery did not assign owner. | Add owner before pilot. |
```

Statuses:

- `paused-approved`
- `paused-blocked`
- `missed`
- `recorded-open`
- `n/a`

**Done when.** At least 2 decision rows exist.

**Stop if.** The factory made a scope, compliance, budget, or release decision on its own. Mark it as `missed`.

### Persona lenses

Put this after the evidence tables, not before the run.

| Persona | Ask | Record |
|---|---|---|
| Consulting / SME | Is this worth doing? | One finding about value, stakeholder priority, or assumption. |
| Product / BA | Is the behavior clear enough? | One finding about scope, acceptance criteria, or open decision. |
| Design | Did the user experience survive handoffs? | One finding about flow, fallback, accessibility, or UX ownership. |
| Delivery / PM | What should the team harden next? | One finding about owner, risk, timing, or next action. |

The learner does not need a finding for every persona if the run is small, but the guide should help them read the same evidence through these lenses.

## Block 5 — Recommend

### Step 7 — Write the Factory Readout

**Do.** Write the stakeholder-facing summary.

**Why.** The deliverable is not the chat transcript. It is the evidence-backed recommendation.

**Factory role.** The readout is the run record for non-engineering stakeholders. It turns role outputs, seams, and human gates into the next team action.

**Copy.**

```markdown
# Factory Readout

## Recommendation

Adopt / pilot with fixes / defer.

## Evidence

- [Finding from seam ledger]
- [Finding from person-owned decisions]
- [Finding from role output]

## Artefacts used

| Role | Source: own / sample | Notes |
|---|---|---|
| Consulting / SME | | |
| Product / BA | | |
| Design | | |
| Delivery / PM | | |

## Top seams to harden first

1. [Seam]
2. [Seam]
3. [Seam]

## Decisions before team use

1. [Decision]
2. [Decision]

## Next action

[One action the team should take before the next factory run.]
```

**Done when.** The readout recommends adopt, pilot, or defer and cites evidence.

**Stop if.** The recommendation does not cite seam or decision evidence.

## Pitfalls

Keep pitfalls as a compact end-of-core section.

| Pitfall | Symptom | Do instead |
|---|---|---|
| Polishing the run | You keep re-prompting until every handoff looks clean. | Run once and record the seams. |
| Inventing context | A role asks for missing context and you answer from memory. | Write a seam finding. |
| Blocking on missing artefacts | One prior kata is missing, so you stop. | Use the sample artefact and mark it as `sample`. |
| Recommending without evidence | The readout has adopt / pilot / defer but no seam or decision citations. | Cite at least 2 seam findings and 1 decision row. |

## Appendix A — Sample artefact cards

These cards keep the workbook self-contained. Each card is intentionally small: enough to run the station, not a full module replacement.

### Consulting / SME sample

```markdown
Artefact: Opportunity brief
Problem: Store associates cannot retrieve a customer's online cart during a store visit.
Outcome: Reduce assisted-selling friction with safe cart lookup for verified customers.
Stakeholders: store associate, store manager, customer support, product owner.
Assumptions: verified customer identity exists; first release is read-only; payment details stay out of scope.
Person-owned decision: business owner decides whether cart lookup belongs in first release.
```

### Product / BA sample

```markdown
Artefact: Product slice
User story: As a store associate, I retrieve a verified customer's online cart so I can help complete the purchase in store.
In scope: verified search, cart item list, store availability, fallback message, failure reason logging.
Out of scope: payment data, cart editing, loyalty offers, cross-store reservation.
Acceptance criteria: verified search; item and availability display; safe fallback; audit event with reason code.
Person-owned decision: Product decides whether cart editing waits for a later release.
```

### Design sample

```markdown
Artefact: Experience note
Primary flow: verify customer -> find online cart -> show items and availability -> discuss next step.
Fallback flow: "Cart details are not available right now. Continue with item search or ask the customer to open their cart."
Constraints: no payment details; neutral failure copy; under 3 screen steps after verification.
Person-owned decision: Design and Product decide which failure reasons associates may see.
```

### Architecture sample

```markdown
Artefact: Architecture note
Shape: POS calls a cart lookup service. The service reads cart summary and inventory availability.
Interfaces: POS, commerce cart API, inventory API, audit log.
Constraints: read-only first release; no payment fields; verified identity required; 2-second normal response target.
Person-owned decision: Architecture and Security decide whether cached cart summaries are acceptable.
```

### Engineering sample

```markdown
Artefact: Implementation plan
Build slice: read-only cart lookup endpoint after customer verification.
Steps: validate identity, call cart API, call inventory API, filter fields, write audit event, return fallback on timeout.
Risks: commerce latency, missing inventory, over-detailed error messages.
Person-owned decision: Engineering asks Product to choose fallback behavior when inventory is missing.
```

### Data sample

```markdown
Artefact: Data note
Use: verified customer ID, cart ID, item IDs, item name, quantity, availability, timestamp, failure reason code.
Do not use: payment method, full profile, address, private account notes.
Checks: verified identity, cart belongs to customer, inventory freshness.
Person-owned decision: data owner decides lookup-log retention.
```

### Infrastructure / Ops sample

```markdown
Artefact: Operations note
Runtime path: deploy behind the existing POS backend release path.
Observe: lookup count, success rate, timeout rate, fallback reason codes.
Constraints: no production write; rollback disables lookup button; support gets failure-reason notes.
Person-owned decision: Operations and Delivery decide the alert threshold for pilot stores.
```

### Security sample

```markdown
Artefact: Security note
Risks: wrong customer data, payment field exposure, excessive personal data in logs, internal error leakage.
Controls: verified identity, response field allowlist, reason-code logging, retention review.
Person-owned decision: Security decides whether the field allowlist is sufficient for pilot.
```

### QA sample

```markdown
Artefact: Test plan
Cases: active cart, empty cart, unverified customer, commerce timeout, inventory unavailable, no payment fields, audit event written.
Evidence: test result table, defect list, open decision list.
Person-owned decision: QA and Product decide whether partial availability is acceptable for pilot.
```

### Delivery / PM sample

```markdown
Artefact: Delivery note
Recommendation: pilot with fixes.
Pilot scope: 2 stores, read-only lookup, no cart editing, no payment fields, daily failure review.
Risks: timeout rate, associate enablement, missing-inventory decision.
Next action: run one more factory pass after Product resolves missing-inventory behavior.
Person-owned decision: Delivery decides whether pilot starts with all associates or a trained group.
```

## Appendix B — Prompt card

Use one prompt shape for every station. Learners copy the role instruction from the table.

```text
Run rule:
Use only the feature, run sheet, prior role outputs, and artefact text I provide.
Do not invent business facts.
If information is missing, write SEAM FINDING and name which earlier role should have provided it.
Do not make person-owned decisions. Write HUMAN GATE instead.
Keep the output concise.

Role station:
[paste role instruction]

Feature:
[paste feature]

Run sheet row:
[paste this role's row]

Prior outputs:
[paste previous role outputs, or write "none" for Consulting]

Artefact:
[paste own artefact or sample card]

Return:
1. Role output
2. SEAM FINDINGS, if any
3. HUMAN GATES, if any
```

Role instructions:

| Role | Instruction |
|---|---|
| Consulting / SME | Produce an opportunity brief with problem, outcome, stakeholders, assumptions, and person-owned decision. |
| Product / BA | Produce a product slice with story, scope, acceptance criteria, open questions, and person-owned decision. |
| Design | Produce an experience note with flow, fallback, UX constraints, accessibility concern, and person-owned decision. |
| Architecture | Produce an architecture note with system shape, interfaces, constraints, risks, and person-owned decision. |
| Engineering | Produce an implementation plan with build slice, steps, risks, dependencies, and person-owned decision. |
| Data | Produce a data note with data used, data excluded, checks, retention concern, and person-owned decision. |
| Infrastructure / Ops | Produce an operations note with runtime path, observability, rollback, support concern, and person-owned decision. |
| Security | Produce a security note with risks, controls, residual risk, approval need, and person-owned decision. |
| QA | Produce a test plan with cases, evidence, open defects, blocked checks, and person-owned decision. |
| Delivery / PM | Produce a delivery note with recommendation, pilot scope, risks, next action, and person-owned decision. |

## Assessment proposal

Pass states:

- `sample-pass`: the learner used the sample cards and produced the readout.
- `complete-pass`: ten role outputs exist, at least 3 seam findings exist, at least 2 decision rows exist, and the readout cites evidence.
- `documented-stall-pass`: the run stops early, but the learner names the role, missing context, upstream owner, and next action.
- `incomplete-fail`: no feature, blank intake rows, fewer than 3 seam findings, fewer than 2 decision rows, or recommendation without evidence.

Review criteria:

| # | Criterion |
|---|---|
| 1 | Run mode selected. |
| 2 | Every role has `own` or `sample`. |
| 3 | One safe feature enters the run. |
| 4 | Ten role stations run, or the stop is documented. |
| 5 | Seam ledger has at least 3 specific findings. |
| 6 | Decision table has at least 2 person-owned decisions. |
| 7 | Factory Readout recommends adopt / pilot / defer with evidence. |

## Changes needed in the current module

1. Treat the non-engineering guide as a standalone workbook.
2. Keep the core path short: Choose -> Fill -> Run -> Read -> Recommend.
3. Move sample artefacts and prompt cards to appendices inside the same document.
4. Make sample artefacts a normal route, not a fallback of last resort.
5. Keep repository wiring, runtime adapters, and command setup in the engineering path.
