---
type: module-summary
module: 200-pm-ba
track: wide
prerequisites: [10, 20, 100]
time_minutes: 45
page_budget: 1.5-2-a4
last_reviewed: 2026-06-18
---

# Module 200 — Product Management & BA · Wide Summary

## In a nutshell

Two teams turn the same opportunity into a spec. One writes "the output should be accurate"; the other writes "phantom-stock cancellations at pickup ≤ 2%, p95 < 1s, fallback when confidence is low." The first downstreams into three different guesses; the second into one design, one test, one eval. That gap is the whole track: **at L3 the spec is the contract humans and agents act on, and a bad spec produces fast garbage — confidently, and at scale.** Product Management & BA sits after Consulting/SME and before every build role. The Wide path is for every non-specialist — you learn to read a spec critically and push back when a handoff is thin, not to author the specialist spec yourself.

## Role Context

- **Who it's for.** Anyone not specialising in PROD/BA — consultants, designers, engineers, QAs, architects, data, infra, security, management.
- **What the role does.** Frames the product, writes the executable spec (stories, acceptance criteria, embedded eval criteria, NFRs), validates it before engineering invests, prioritises the backlog, and keeps the traceability chain intact from opportunity to production signal.
- **Where it sits.** Downstream of Consulting/SME, upstream of every build role. It receives the Opportunity Brief and hands back the spec package that Design, Architecture, Engineering, QA, Data, and Security all build and test against.
- **The L2 → L3 shift.** The L2 PROD/BA uses AI to draft stories and matrices but still owns the spec as a document; the L3 PROD/BA produces executable, evaluable, traceable artefacts — writing the eval rubric before the feature spec, and treating Decision Memory as a corpus the team consults.
- **What they don't own.** Implementation, the UI visual design, the technical architecture, and production sign-off — those belong downstream.

## Why this matters for you

You live downstream of two questions a PROD/BA answers: *are we building the right thing?* and *are we building it completely and correctly?* When the spec is ambiguous, engineers build the wrong thing, QA tests behaviours nobody wanted, and Design prototypes the wrong problem — and AI makes each of those mistakes faster. This hour gives you the vocabulary to read a spec critically, name the risks it must clear, and push back on a thin handoff before it becomes expensive work.

![Same opportunity, two specs: a four-row comparison of an ambiguous spec ("the output should be accurate", three diverging guesses, viability skipped, fast garbage at scale) against an executable spec (a falsifiable criterion with thresholds and a fallback, one design/test/eval, all four risks named, the thing the team actually meant).](diagrams/wide-summary-two-specs.svg)

## Topic recap

The track runs in seven short blocks — here's each in brief.

- **Discovery & context (Block 1).** PROD/BA never starts from a blank page — everything it produces transforms what Consulting/SME hands over. Four inputs set the constraints: organisational context, the tech-landscape brief, stakeholder mapping with a RACI, and the split of where AI helps (synthesis, aggregation) versus where humans own (problem selection, ethics, trust). The spec is only as good as the stakeholders you validate it against.
- **Product framing (Block 2).** Inputs aren't requirements yet; the translation starts with a product decision. Name the user first — a persona, a journey map, and a one-sentence job-to-be-done — then set the vision and strategy that sit *above* the spec and survive while it changes underneath. The PM proposes the product's AI capabilities; Architecture confirms feasibility.
- **The executable spec (Block 3).** A framed product becomes buildable when it's written as a spec agents can act on: acceptance criteria that name *behaviour* (not exact output for non-deterministic features), quality thresholds and NFRs as criteria, evals shipped as part of the requirements, Decision Memory for the *why*, and a traceability chain from opportunity to production signal and back. A clear criterion downstreams into one design, test, and eval; an ambiguous one into three guesses.
- **Cross-functional fluency (Block 4).** A spec is only as good as the risks it clears. Every spec must address the four SVPG risks — value, usability, feasibility, viability — and the most-skipped are viability and feasibility. This block also covers who owns the role (four configurations, each with its own failure), the Product Trio, and the audience contract with every other team.
- **The build-and-validate interface (Block 5).** PROD/BA work doesn't stop at the spec. Four gates carry it through delivery: Definition of Ready (a story missing a falsifiable AC goes back, not into the sprint), UAT-script review (covers every AC, error path, and NFR), defect triage (PROD/BA owns the priority, QA owns the fix), and release readiness with a comms pack each audience can act on.
- **How to ask AI to do PROD/BA work (Block 6).** When no PM/BA is on the team, the pattern is small and repeatable: give AI the input, name the artefact you want back, and check the one thing fluent output gets wrong. Draft an AC, synthesise scattered inputs, surface conflicts, draft a Decision Memory entry, or attack your own framing in a fresh session — and in every case AI drafts, you validate.
- **When to pull in a real PM/BA (Block 7).** Covering the role with AI has a boundary. Escalate to a specialist on a one-way-door decision, active stakeholder conflict that's political not analytical, a regulated domain where traceability is the audit evidence, an inherited goal you can't confirm is the right problem, or a non-trivial AI safety contract.

![The spec's journey as five stages on one feature — inherit context, frame the product, write the executable spec, clear the four risks, then build and ship — over a band noting AI drafts each artefact while you validate, and a footer naming the escalation triggers that stay human-owned.](diagrams/wide-summary-spec-arc.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [acceptance criterion](modules/000-glossary.md#acceptance-criteria) | A condition the feature must meet to count as done; falsifiable when a human or judge can fail it. |
| [JTBD](modules/000-glossary.md#jobs-to-be-done) | Jobs-to-be-done — the underlying job a user hires the product for, in one sentence: when [situation], I want [action], so I can [outcome]. |
| [NFR](modules/000-glossary.md#nfr) | Non-Functional Requirement — a quality target such as latency, factuality, or availability the feature must meet. |
| [LLM-as-judge](modules/000-glossary.md#llm-as-judge) | Using a language model to score whether an output meets a criterion, instead of an exact-string match. |
| [AI Eval Card](modules/000-glossary.md#ai-eval-card) | The artefact that defines how an AI feature's quality is measured — the eval criteria attached to the spec. |
| [traceability matrix](modules/000-glossary.md#traceability-matrix) | The chain linking each requirement to its design, test, eval, and production signal — and back to the opportunity. |
| [Decision Memory](modules/000-glossary.md#decision-memory) | A short record per scope call — the decision, the rationale, and the rejected alternative — so the team's reasoning compounds. |
| [Definition of Ready](modules/000-glossary.md#definition-of-ready) | The checklist a story passes before it enters a sprint: falsifiable AC, named user role, sized, eval rubric for an AI feature. |

## Key takeaways

1. Tell a falsifiable acceptance criterion ("refusal rate ≤ 5%") from an aspirational one ("works well") — only the first downstreams into a single design, test, and eval.
2. Every spec must clear all four SVPG risks before delivery starts; the ones quietly skipped are usually viability and feasibility.
3. For an AI feature, the eval is the acceptance criterion — it ships as part of the requirements, not as a QA afterthought.
4. AI drafts faster and more dangerously than ever, so fluent output is not correct output — you validate every draft, and Decision Memory keeps the *why* with the spec.
5. Covering the role with AI has a boundary: escalate on one-way doors, political stakeholder conflict, regulated domains, or a non-trivial safety contract.
