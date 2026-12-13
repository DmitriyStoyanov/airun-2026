---
opportunity: Meridian Retail Group (MRG), click & collect pickup-failure recovery pilot
date: 2026-12-13
kata: K 10.W.7 (write mode)
case: A (Meridian Retail Group)
status: DRAFT. Items tagged [A] are my assumptions, not Meridian or EPAM facts. Dmitry to confirm or change.
built_on: 1000-wide/01-qualification.md (win themes), 1000-wide/02-solution.md (phases), 1000-wide/05-plan.md (milestones, adoption table), modules/1000-management/1000-wide-theory.md (Block 5, maturity rubric)
---

# AI-native delivery section: click & collect pickup-failure recovery pilot

**What this section is about.** How the *EPAM delivery team* uses AI to run this engagement. It is not about AI in MRG's product: the RFP and `02-solution.md` §1 keep the product rules-first, and AI goes into it only if pilot data shows it beats the rules baseline.

**Caveats up front.**
- The team is not staffed yet, so there is **no measured baseline** for any phase. Every target below is a commitment to measure from kickoff, not a claim about today. Evidence for a score has to come from artefacts produced on this engagement (Theory Block 5: a self-rating is not evidence).
- Levels follow the AI-SDLC Maturity Framework thresholds as quoted in the module (`modules/1000-management/1000-wide-theory.md`, Block 5 "What gets scored"). I give a level per phase, with the dimension it is argued from. I do **not** average dimensions into one number (same section: "Do not collapse the team-level dimension profile into one average").
- No stretch to L3. The theory says most projects should aim for L2; L3 would need agents maintained as code with an automated improvement loop, and 27 weeks with a new team does not earn that.
- Tool allow-list status below is checked **only against the course Materials**, not the real EPAM GenAI policy or Data Classification Matrix, and not against MRG's allow-list (RFP open item 5, still unanswered).
- M = months from kickoff. Plan weeks map as W4 ≈ M1, W10 ≈ M2.5, W23 ≈ M5.3, W27 ≈ M6.2 (`05-plan.md` §1). All targets and percentages are [A].

## 1. Per-phase table

| SDLC phase (engagement phase) | Target maturity by month | Adoption metric (denominator) | Tooling baseline (allow-list status) | Key risk |
|---|---|---|---|---|
| **Intake** (P0, M0-M1) | **L2 by M1**. Dimension argued: AI Capabilities (>50% of deliverables made and verified with AI) | ≥ 60% of P0 intake artefacts (baseline report sections, clarification-question log, assumption register) have an AI-assisted first draft with a named human reviewer / all P0 intake artefacts produced [A] | DIAL, CodeMie: pre-approved per Materials. MRG allow-list: **unconfirmed** | MRG baseline data (cancellations, customer data) pasted into a tool that is not on MRG's list; RFP §4 allows only synthetic or masked data |
| **Plan** (P0 exit to P1 start, M1-M2) | **L2 by M2**. AI Capabilities | ≥ 70% of P1 stories have an AI-drafted acceptance criteria set, reviewed by the tech lead / stories in the P1 backlog at sprint planning [A] | DIAL, M365 Copilot: pre-approved per Materials | AC accepted without reading (AC over-trust); the stop rule (under 60% stock-driven) gets buried in generated text |
| **Build** (P1, M1.5-M2.5; P2 fixes) | **L2 by M2.5**. AI Capabilities + Reusability (shared prompts and rules in the repo) | ≥ 60% of merged PRs carry the `ai-assisted` label and a human review / all PRs merged to the shared repo in the sprint, **EPAM and N&N PRs counted separately** [A] | GitHub Copilot: pre-approved per Materials. CodeMie: pre-approved per Materials. Claude via any other route: **approval path, not confirmed** | Change failure: AI-written code in the store-task contract path that nobody read. N&N's own tooling is outside our control (`02-solution.md` §3) |
| **Validate** (P1 exit, P2, M2-M5.3) | **L2 by M3**. AI Capabilities | ≥ 50% of test cases in the P1 exit test report are AI-drafted and human-reviewed / all test cases in that report [A]. Pilot-vs-control read-outs (M6, M7 in the plan) are **not** counted: they are computed from MRG data by script | DIAL for test-case drafting; the pilot analysis runs on MRG-approved tooling only [A] | Coverage gaps: AI drafts the cases it finds easy and skips the rollback and the store-channel failure path |
| **Handoff** (P3, M5.3-M6.2) | **L1 → L2 by M6**. Reusability (assets onboarding-ready) | 100% of runbook sections and rule-configuration docs have an AI-assisted draft **and** a walk-through with the MRG product team, signed in the pairing log / all runbook sections handed over [A] | DIAL; git (no AI) for the handover repo | Stale runbooks: AI-drafted from the design, not from what was deployed. MRG team cannot run what was generated (Lena Park's worry in `05-plan.md` §3.1) |
| **Learn** (every sprint, retro-driven) | **L2 by M3**. Reusability + AI Champions (designated, per `05-plan.md` §3.3) | ≥ 50% of retro actions closed with a commit or ADR link within 2 sprints / all retro actions raised (same number as `05-plan.md` §3.2); ≥ 1 reused prompt or rule per sprint in the repo [A] | git: approved. Team prompt library in the shared repo | Retro output stays in a chat history: assets are siloed, which is L1 Reusability whatever the licences say (Theory Block 5, failure signal) |

## 2. What is not automated (human-owned)

Spec and acceptance-criteria approval (tech lead, MRG Lead Architect on ADRs); the baseline report sign-off and the stop rule under 60% (Head of Retail Ops and EPAM delivery manager, `02-solution.md` §2); customer commitments, price and any change request (`02-solution.md` §5; MRG VP Digital signs M3 and M7); the legal basis and the wording of customer messages (Privacy & Legal); N&N acceptance, which only the EPAM tech lead issues as a written note (`02-solution.md` §3); risk acceptance and the day-90 go/no-go; performance conversations with the people on the team; contract changes. AI drafts and checks; none of these is decided by a model, and every AI-drafted deliverable listed in §1 has a named human who signs it.

## 3. Measurement plan (optional step 6, one line per row) [A]

| Row | Source of truth |
|---|---|
| Intake | Jira label `ai-assisted` on P0 artefact tickets; reviewer name in the ticket |
| Plan | Jira stories with an `ai-ac` label; count at each sprint planning |
| Build | GitHub PR label `ai-assisted` (set by the author, checked by the reviewer); N&N PRs filtered by author |
| Validate | Tag column in the test-case export attached to the P1 exit report |
| Handoff | Pairing log in the handover repo (`docs/handover/`) |
| Learn | Retro action log with repo link column (`05-plan.md` §3.2); prompt library commits |
| All rows, cost | DIAL gateway log per team and per month (same mechanism as the cap in `800-wide/05-cost-estimate.md`) |

## 4. How a reviewer grades this in six months

At M3 and M6, read the Jira labels, PR labels and the pairing log. A row is **met** if its numerator/denominator reaches the target and a named artefact backs it; **missed** if not, with a gap owner and a date. A missed row is reported as a finding at steering, the same way a miss on the 70% outcome target is (`05-plan.md` §1, M7). Nothing in this section is a payment condition [A: consistent with the qualification memo's deal-breaker rule, `01-qualification.md`].

## 5. Open items (for K 10.W.8 reconciliation)

1. **AI tooling cost.** `04-estimate.xlsx` has no licence or token line (line 5 is zero by design for the product). Resolved in K 10.W.8: the delivery-team tools in §1 are treated as EPAM-internal overhead, not billed to MRG, with no line in the price [A: not confirmed with EPAM finance]. If finance disagrees, add a line to sheet 2 or cut GitHub Copilot and M365 Copilot first.
2. **MRG allow-list** (RFP open item 5): DIAL and CodeMie are only "pre-approved" on EPAM's side. If MRG's list is narrower, Intake, Plan and Validate rows change tooling.
3. **Claude** appears in no row because I could not confirm an approved route for it. Add it after the allow-list check, if wanted.
4. **EPAM GenAI policy and Data Classification Matrix** not opened. Confirm before the section commits to any number.
5. No baseline exists, so "L2 by Mx" is untested. Real evidence for Build and Validate could come from this learner's training packs (`500-wide/`, `600-wide/`), but they are a different team and a sandbox, so I did not use them as proof.
6. Metric names (`ai-assisted`, `ai-ac`, `docs/handover/`) are my labels; the real Jira and repo conventions are unknown.
7. The M500 evidence chain, M600 test report and M800 gateway logs are cited as the *type* of source (kata Input), not read for numbers.
8. Review concerns 1 and 3 and the `00-rfp.md` §6 date conflict were fixed in K 10.W.8; they do not change this section.
