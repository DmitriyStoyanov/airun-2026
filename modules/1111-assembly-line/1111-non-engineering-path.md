---
type: assembly-path
module_id: 1111
title: "Final Assembly Line - Non-Engineering Path"
created: 2026-06-16
last_reviewed: 2026-06-16
status: draft
audience: non-engineering
time_minutes: 85
tags:
  - assembly-line
  - ai-factory
  - non-engineering
  - workbook
  - factory-readout
---

# Final Assembly Line - Non-Engineering Path

You run one feature through a small AI Factory and inspect what happened from non-engineering roles: Consulting / SME, Product / BA, Design, and Delivery / PM.

This path is for learners who need to see whether a factory run is worth trusting, where it gets stuck, and what a team should improve next. You do not need to write code. You do need to make clear judgments and keep evidence.

**Time:** 85 minutes
**Output:** one Factory Readout with a recommendation: `adopt`, `pilot with fixes`, or `defer`.

## Start Here

An AI Factory takes delivery artefacts, passes them through role stations, and turns them into a build-ready delivery package. This workbook gives you one small version of that factory.

The factory is not trying to hide gaps. It is trying to expose them early, while the team can still decide what to clarify, what to trust, and what to harden.

Use one document or one chat thread for the whole run. Name it:

```text
my-factory-run
```

Your run is valid if you use your own artefacts, the sample artefacts in this workbook, or a mix of both.

### Run Battle Card

| Item | What it means |
| --- | --- |
| Goal | Run one feature through the factory and inspect the result through non-engineering lenses. |
| Who uses it | Consulting / SME, Product / BA, Design, Delivery / PM, or any learner who did not finish every earlier kata. |
| Input | One feature, role artefacts, and any missing pieces filled from the sample pack below. |
| Output | Seam ledger, person-owned decisions, persona findings, and Factory Readout. |
| Main rule | Do one pass per role. Record gaps instead of polishing them away. |

### Three Run Modes

| Mode | Use when | Pass result |
| --- | --- | --- |
| `sample run` | You do not have usable artefacts from earlier modules. | `sample-pass` |
| `mixed run` | You have some artefacts and need the sample pack for missing ones. | `documented-stall-pass` or `complete-pass` |
| `own artefacts run` | You have safe artefacts from your own project. | `complete-pass` or `documented-stall-pass` |

Sample artefacts are a first-class route. They are not a downgrade. The goal is that every learner runs the factory, sees the handoffs, and writes a recommendation based on evidence.

### Run Profile

Pick one profile before you start. This keeps the run small and safe.

| Profile | Choose it when | Rule for the whole run |
| --- | --- | --- |
| `Training / sample` | You are learning the method or do not have prior artefacts. | Use the sample feature and sample artefacts. |
| `Own safe project` | Your artefacts contain no restricted, confidential, client, personal, or production-sensitive data. | Use your artefacts and replace anything sensitive with neutral wording. |
| `Sensitive / unclear` | You are not sure whether the artefacts are safe to paste into an AI tool. | Use the sample pack. Do not paste the unclear artefacts. |

![Decision tree for choosing the Training / sample, Own safe project, or Sensitive / unclear run profile, all leading to a valid evidence-based run.](diagrams/run-profile-chooser.svg)

## How The Factory Uses Each Piece

This table is the map for the whole workbook. If a step feels administrative, come back here and check what role it plays in the factory.

| Piece | Why the factory needs it |
| --- | --- |
| Run mode | Prevents a missing artefact from blocking the learner. The factory needs a complete enough input, not a perfect history. |
| Run profile | Protects sensitive information and sets the depth of the run before any prompt is used. |
| Feature description | Gives every role the same target. Without it, role outputs optimize for different products. |
| Artefact list | Shows which inputs are real and which are sampled. This makes the run auditable. |
| Role prompts | Simulate the station-by-station factory flow. Each station transforms the previous context. |
| Seam ledger | Captures where the handoff between roles is weak, missing, or risky. The factory improves at seams. |
| Person-owned decisions | Separates AI-drafted content from decisions a human must own. This keeps accountability visible. |
| Factory Readout | Turns the run into a recommendation the team can act on. |

![Hub-and-spoke map showing how run mode, run profile, feature description, artefact list, role prompts, seam ledger, person-owned decisions, and Factory Readout each serve the AI Factory run.](diagrams/factory-pieces-map.svg)

## Flow At A Glance

| Block | Time | What you produce |
| --- | ---: | --- |
| 1. Choose | 5 min | Run mode and run profile |
| 2. Fill | 15 min | Feature sheet and artefact sheet |
| 3. Run | 30 min | Ten role-station outputs |
| 4. Read | 20 min | Seam ledger, human decisions, persona findings |
| 5. Recommend | 15 min | Factory Readout |

![Five-step non-engineering factory run map showing Choose, Fill, Run, Read, and Recommend as one small honest pass.](diagrams/non-engineering-run-map.svg)

Keep the run small and honest:

- Use one chat thread or one run document.
- Run one pass per role.
- Ask for short outputs.
- Do not re-prompt until the output looks clean.
- Stop and record a seam when context is missing.
- Cite seams and human gates in the recommendation.

## Block 1 - Choose

### Step 1 - Pick Your Mode And Profile

**What you do.** Copy this block into `my-factory-run` and fill it in.

```markdown
## 1. Run Setup

Run mode:
Run profile:
Feature source:
Artefact source:
Anything I will not paste into AI tools:
```

**Why.** The factory needs to know whether it is running on training material, your safe project, or a protected substitute. This prevents unsafe input and removes the shame of missing artefacts.

**Factory role.** This creates the factory boundary: what can enter, what must stay out, and how much trust to place in the result.

**Done when.** You have one run mode and one run profile.

**Stop if.** You are unsure whether your own artefacts are safe. Switch to `Training / sample`.

## Block 2 - Fill

### Step 2 - Describe One Feature

**What you do.** Choose one feature. Use your own safe feature or this sample.

```markdown
## 2. Feature Description

Feature name: Trial Plan Upgrade
Audience: A workspace admin on a trial plan
Problem: The admin wants to upgrade to a paid plan before the trial expires.
Desired outcome: The admin selects a plan, confirms billing details, and sees the workspace upgraded.
Out of scope: Enterprise procurement, custom pricing, invoice correction, tax exemption review.
Success signal: At least 70% of eligible trial admins who start the upgrade flow finish it without support contact.
```

**Why.** Every station needs the same target. A short feature description keeps Consulting, Product, Design, Delivery, QA, and Engineering from solving different problems.

**Factory role.** This is the shared work order for the factory.

**Done when.** The feature has an audience, problem, desired outcome, out-of-scope items, and success signal.

**Stop if.** The feature contains sensitive data. Replace it with the sample.

### Step 3 - Fill The Artefact Sheet

**What you do.** Copy this sheet and mark each artefact as `own`, `sample`, or `missing`.

```markdown
## 3. Artefact Sheet

| Role | Artefact source | Notes |
| --- | --- | --- |
| Consulting / SME |  |  |
| Product / BA |  |  |
| UX Research |  |  |
| Visual Design |  |  |
| Architecture |  |  |
| Data |  |  |
| Development |  |  |
| QA |  |  |
| DevOps / Platform |  |  |
| Delivery / PM |  |  |
```

If you do not have an artefact, use the sample card from Appendix A.

**Why.** The factory needs to know which context is earned from earlier work and which context is provided for training. This makes later findings fair.

**Factory role.** This becomes the provenance record for the run: where each station got its input.

**Done when.** Every role has `own`, `sample`, or `missing`.

**Stop if.** More than three roles are `missing`. Change those rows to `sample` and use Appendix A.

## Block 3 - Run

### Step 4 - Run Ten Role Stations

**What you do.** Run the stations in this order. For each station, paste the role prompt from Appendix B, then paste the relevant artefact card from Appendix A or your own safe artefact.

| Order | Station | Output you ask for |
| ---: | --- | --- |
| 1 | Consulting / SME | Business fit and value concern |
| 2 | Product / BA | Behavior, acceptance criteria, open questions |
| 3 | UX Research | User risk and validation signal |
| 4 | Visual Design | Experience handoff and design risk |
| 5 | Architecture | System boundary and technical constraint |
| 6 | Data | Data event, metric, or analytics concern |
| 7 | Development | Build slice and implementation dependency |
| 8 | QA | Test focus and failure mode |
| 9 | DevOps / Platform | Release, environment, or operational concern |
| 10 | Delivery / PM | Plan, dependency, and decision summary |

![Two-row role-station flow showing one feature moving through Consulting / SME, Product / BA, UX Research, Visual Design, Architecture, Data, Development, QA, DevOps / Platform, and Delivery / PM.](diagrams/role-station-flow.svg)

Use this instruction at the top of every station:

```text
Run one pass only. Keep the output short.
If context is missing, do not invent it. Mark it as a seam.
Separate AI-draft suggestions from decisions a person must own.
```

**Why.** The factory is a chain of role transformations. Each station adds a view that the next station can use or challenge.

**Factory role.** This creates the assembly line itself: one feature moving through role-owned stations.

**Done when.** You have one short output from all ten stations.

**Stop if.** A station cannot continue without invented context. Record a seam and move to the next station.

## Block 4 - Read

### Step 5 - Write The Seam Ledger

**What you do.** Review the ten station outputs and fill this ledger.

```markdown
## 4. Seam Ledger

| Seam | What did not transfer cleanly? | Evidence | Impact | Next action |
| --- | --- | --- | --- | --- |
| Consulting -> Product |  |  |  |  |
| Product -> Research |  |  |  |  |
| Research -> Design |  |  |  |  |
| Design -> Architecture |  |  |  |  |
| Architecture -> Data |  |  |  |  |
| Data -> Development |  |  |  |  |
| Development -> QA |  |  |  |  |
| QA -> DevOps |  |  |  |  |
| DevOps -> Delivery |  |  |  |  |
```

**Why.** AI Factory quality improves at handoffs. A seam is a place where one role's output is not clear enough for the next role to act safely.

**Factory role.** This turns vague concern into a repair list for the factory.

**Done when.** You have at least three seams or a written note that no major seam was found.

**Stop if.** You are tempted to rewrite station outputs to make the factory look better. Keep the evidence as it is.

### Step 6 - Mark Person-Owned Decisions

**What you do.** Fill the decision table.

```markdown
## 5. Person-Owned Decisions

| Decision | Owner role | Why AI should not decide this alone | Evidence needed | Status |
| --- | --- | --- | --- | --- |
|  |  |  |  | open |
|  |  |  |  | open |
|  |  |  |  | open |
```

Use these examples if you need a starting point:

| Decision | Owner role | Why AI should not decide this alone |
| --- | --- | --- |
| Is the upgrade flow worth building now? | Consulting / SME or Product | It depends on business priority and opportunity cost. |
| Which users are eligible for the flow? | Product / BA | Eligibility affects revenue, support, and customer trust. |
| Is the experience acceptable without more research? | Design or Research | It affects user confidence and conversion risk. |
| What release risk can the team accept? | Delivery / PM | It depends on timeline, dependencies, and team capacity. |

**Why.** The factory can draft, compare, and expose gaps. It cannot own business accountability, user trust, or delivery commitments.

**Factory role.** This defines the human gates: decisions that must be made by people before the work moves forward.

**Done when.** You have at least three person-owned decisions.

**Stop if.** Your recommendation has no human-owned decision. Add one before continuing.

### Step 7 - Inspect Through Persona Lenses

**What you do.** Pick all four lenses and write one finding for each.

| Lens | Question | What to inspect | Finding format |
| --- | --- | --- | --- |
| Consulting / SME | Is this worth doing? | Value, audience, priority, risk of solving the wrong problem. | `I would / would not pursue this because... Evidence: ...` |
| Product / BA | Is the behavior clear enough? | User flow, rules, acceptance criteria, open questions. | `The next product clarification is... Evidence: ...` |
| Design | Did the user experience survive handoffs? | User intent, friction, copy, states, research assumptions. | `The experience risk is... Evidence: ...` |
| Delivery / PM | What should the team harden next? | Dependencies, ownership, sequencing, release risk. | `The next hardening move is... Evidence: ...` |

![Two-by-two grid of the four non-engineering inspection lenses: Consulting / SME, Product / BA, Design, and Delivery / PM, each with its guiding question.](diagrams/persona-lens-cards.svg)

**Why.** Non-engineering roles decide whether a factory run is usable, not only whether it produced many outputs.

**Factory role.** These lenses turn role outputs into inspection criteria.

**Done when.** You have four findings, one per lens.

**Stop if.** A finding has no evidence. Link it to a seam, station output, or person-owned decision.

## Block 5 - Recommend

### Step 8 - Write The Factory Readout

**What you do.** Copy this template and fill it in.

```markdown
## 6. Factory Readout

Feature:
Run mode:
Run profile:
Recommendation: adopt / pilot with fixes / defer

One-sentence reason:

Evidence:
- Seam:
- Human gate:
- Strongest station output:
- Weakest station output:

Persona findings:
- Consulting / SME:
- Product / BA:
- Design:
- Delivery / PM:

Next three actions:
1.
2.
3.

Pass result: sample-pass / documented-stall-pass / complete-pass
```

![Evidence flow showing seam, human gate, station output, and persona finding feeding the Factory Readout before it produces adopt, pilot with fixes, or defer.](diagrams/readout-evidence-gate.svg)

Use this rule for the recommendation:

| Recommendation | Use when |
| --- | --- |
| `adopt` | The run produces coherent outputs, seams are manageable, and human gates are known. |
| `pilot with fixes` | The run is useful, but one to three seams must be repaired before using it on real delivery. |
| `defer` | The run depends on invented context, unsafe input, or unresolved decisions that change the feature. |

**Why.** The factory run is not complete until someone can act on it. The readout turns observations into a decision.

**Factory role.** This is the non-engineering quality gate for the factory.

**Done when.** Your recommendation cites at least one seam and one human gate.

**Stop if.** The recommendation sounds positive but does not cite evidence. Go back to Block 4.

## Pitfalls

### Pitfall 1 - You Try To Make The Run Perfect

**Symptom.** You keep re-prompting until every station sounds confident.

**Why it hurts.** The factory loses the signals it needs to improve.

**Do this instead.** Run one pass per role and record the weak handoff.

### Pitfall 2 - You Invent Missing Context

**Symptom.** You fill gaps with assumptions because the output looks incomplete.

**Why it hurts.** The readout becomes fiction, and the next role may trust it.

**Do this instead.** Mark the gap as a seam and assign a next action.

### Pitfall 3 - You Skip Sample Artefacts And Block Yourself

**Symptom.** You stop because one earlier kata artefact is missing.

**Why it hurts.** The point of this module is to experience the factory flow end to end.

**Do this instead.** Use the sample card and mark the source as `sample`.

### Pitfall 4 - You Recommend Without Evidence

**Symptom.** The readout says `adopt` or `pilot with fixes`, but does not cite a seam or human gate.

**Why it hurts.** The team cannot tell whether the recommendation came from the run or from preference.

**Do this instead.** Add one seam, one human gate, and one station output as evidence.

## Appendix A - Sample Artefact Pack

Use these cards when you do not have your own safe artefact for a role.

### Consulting / SME Card

```markdown
Business goal: Increase paid conversion from trial workspaces.
User group: Workspace admins who invited at least two teammates during trial.
Opportunity: Upgrade intent is highest after collaboration starts.
Concern: A forced payment prompt may reduce trust if the admin does not understand plan limits.
Decision needed: Should the team optimize for immediate conversion or a guided plan comparison?
```

### Product / BA Card

```markdown
User story: As a trial workspace admin, I want to upgrade to a paid plan so my team can keep using the workspace after trial.
Acceptance criteria:
- Admin sees available plans.
- Admin selects one plan.
- Admin confirms billing details.
- System shows upgrade confirmation.
- Workspace status changes from trial to paid.
Open question: What happens if payment authorization fails?
```

### UX Research Card

```markdown
Research assumption: Trial admins are willing to upgrade when they understand what changes after payment.
Risk: Users may fear losing work or being charged unexpectedly.
Validation signal: Admin can explain the selected plan and billing timing after reading the upgrade screen.
Suggested check: Five-user comprehension test on plan selection and confirmation copy.
```

### Visual Design Card

```markdown
Experience goal: Make the upgrade path feel clear and reversible until final confirmation.
Key screens:
- Plan comparison
- Billing details
- Confirmation
Design risk: Pricing, renewal timing, and workspace impact may compete for attention.
Handoff need: Empty, loading, error, and payment-failed states.
```

### Architecture Card

```markdown
System boundary: Billing service owns plan change and payment confirmation.
Product app owns plan display and upgrade flow.
Constraint: Workspace status must not change until billing confirms payment.
Integration concern: Plan catalog data must match billing configuration.
Decision needed: Which service is source of truth for plan eligibility?
```

### Data Card

```markdown
Metric: Trial-to-paid upgrade completion rate.
Event candidates:
- upgrade_viewed
- plan_selected
- billing_submitted
- payment_confirmed
- upgrade_completed
Data concern: A failed payment should not count as completed upgrade.
Open question: Which users are eligible for denominator?
```

### Development Card

```markdown
Build slice:
- Render plan options.
- Submit selected plan and billing details.
- Handle payment success and failure.
- Update workspace status after billing confirmation.
Dependency: Billing API contract and plan catalog endpoint.
Implementation risk: UI may show paid state before backend confirmation.
```

### QA Card

```markdown
Primary test focus:
- Successful upgrade
- Payment failure
- Plan catalog unavailable
- User without admin permission
- Trial already expired
Failure mode: Workspace marked paid without confirmed payment.
Evidence needed: Test log for successful and failed payment paths.
```

### DevOps / Platform Card

```markdown
Release concern: Billing integration requires environment configuration.
Operational need: Alert on payment confirmation errors and plan catalog failures.
Rollback concern: A partial rollback can leave UI and billing state inconsistent.
Environment need: Staging test account with payment sandbox enabled.
```

### Delivery / PM Card

```markdown
Plan assumption: The team can deliver a narrow upgrade flow before expanding plan management.
Dependency list:
- Billing API contract
- Plan catalog source of truth
- Design states
- QA sandbox path
Delivery risk: Open eligibility rules may delay acceptance criteria.
Decision needed: Does the first release include payment failure recovery or support handoff only?
```

## Appendix B - Role Prompt Card

Use this prompt for each role station. Replace bracketed text before sending.

```text
You are the [ROLE] station in a small AI Factory run.

Feature:
[PASTE FEATURE DESCRIPTION]

Run mode:
[PASTE RUN MODE]

Run profile:
[PASTE RUN PROFILE]

Artefact for this station:
[PASTE OWN OR SAMPLE ARTEFACT]

Task:
1. Produce the requested station output in 5 bullets or fewer.
2. Mark any missing context as "Seam".
3. Mark any decision a person must own as "Human gate".
4. Do not invent facts.
5. Keep the output practical for the next station.
```

Use these station tasks:

| Role | Replace `[ROLE]` with | Requested station output |
| --- | --- | --- |
| Consulting / SME | Consulting / SME | Business fit, value concern, decision needed |
| Product / BA | Product / BA | Behavior summary, acceptance criteria risk, open question |
| UX Research | UX Research | User risk, validation signal, research assumption |
| Visual Design | Visual Design | Experience handoff, missing state, design risk |
| Architecture | Architecture | System boundary, constraint, source-of-truth concern |
| Data | Data | Metric, event concern, denominator question |
| Development | Development | Build slice, dependency, implementation risk |
| QA | QA | Test focus, failure mode, evidence needed |
| DevOps / Platform | DevOps / Platform | Environment, release, and rollback concern |
| Delivery / PM | Delivery / PM | Plan risk, dependency, recommendation input |

## Assessment

You pass this path when your `my-factory-run` contains:

- Run mode and run profile.
- Feature description.
- Artefact sheet with `own`, `sample`, or `missing` for every role.
- Ten role-station outputs.
- Seam ledger.
- At least three person-owned decisions.
- Four persona findings.
- Factory Readout with one recommendation.

Use the pass result that matches your run:

| Pass result | Use when |
| --- | --- |
| `sample-pass` | You completed the run with sample artefacts and wrote a Factory Readout. |
| `documented-stall-pass` | You found a blocking seam or human gate and documented it with next action. |
| `complete-pass` | You completed the run with own or mixed artefacts and wrote an evidence-based recommendation. |

The most important check: your recommendation must cite evidence from the run. A clean-looking readout with no seam or human gate is not complete.
