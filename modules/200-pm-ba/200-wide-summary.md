---
type: module-summary
module: 200-pm-ba
track: wide
prerequisites: [10, 20, 100]
time_minutes: 45
last_reviewed: 2026-06-16
---

## What this Wide track is about

Product Management & BA is where a validated opportunity becomes the executable spec the rest of the SDLC builds against. Before AI, an ambiguous spec cost a few rounds of clarification; now downstream agents act on it directly, so a bad spec produces fast garbage — confidently, and at scale. The one durable anchor: **at L3 the spec is the contract between humans and agents**, and AI amplifies whatever clarity or noise you ship. This Wide track is for everyone who isn't a PROD/BA specialist — consultants, designers, engineers, QAs, architects, data, infra, security, and management — who receives a spec and needs to read it critically, push back when a handoff is thin, and direct AI to draft the role's artefacts. You leave able to *recognise and pressure-test* a spec, not to author a specialist one.

## What you'll learn

- Take one feature from a framed opportunity to a developer-ready spec pack — vision, personas, journey, stories with AI-native acceptance criteria, a prioritised backlog, and a one-page PRD with a traceability matrix.
- Name the four SVPG risks (Value, Usability, Feasibility, Viability) every spec must clear before delivery starts, and identify which were skipped.
- Tell a falsifiable acceptance criterion ("phantom-stock cancellations ≤ 2%, p95 < 1s") from an aspirational one ("the output should be accurate").
- Write acceptance criteria that name *behaviour* plus a threshold for a non-deterministic feature, instead of an exact output string.
- Direct AI to draft a PROD/BA artefact with the give-it-X, ask-for-Y pattern, then validate the draft rather than ship it.
- Produce a release-readiness and communication pack — a numeric go/no-go plus a two-audience comms split, every release-note line tracing back to a shipped story.
- Identify when to pull in a real PM/BA instead of covering the role solo (one-way-door decisions, stakeholder conflict, regulated domains, non-trivial safety contracts).

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| **Spec-as-contract** | The executable, evaluable, traceable artefact humans and agents both act on — the L3 distinction for this role. |
| **Acceptance criteria** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`) | The conditions a feature must meet to be "done"; the highest-impact artefact, since each downstreams into a design, a test, and an eval. |
| **SVPG four risks** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#risk-gates`) | Value, Usability, Feasibility, Viability — every spec must address all four before delivery starts. |
| **Persona / Journey map / JTBD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#jobs-to-be-done`) | A one-paragraph user sketch, that user's path through the task with pain points marked, and the underlying job in one sentence. |
| **Gherkin** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#gherkin`) | Given–When–Then form for a deterministic acceptance criterion. |
| **Non-functional requirement (NFR)** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#nfr`) | A quality threshold that is itself an acceptance criterion — latency (`p95 < 2s`), output quality (`factuality ≥ 85%`). |
| **LLM-as-judge** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`) | Using a model to score whether an output meets an acceptance criterion; the test of whether an AC is falsifiable. |
| **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) | A short entry per significant scope call — the decision, the rationale, and the rejected alternative — so reasoning compounds instead of evaporating. |
| **Traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) | The continuous chain opportunity → spec → design → implementation → tests → production signal → back to opportunity. |
| **Definition of Ready (DoR)** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-ready`) | The gate a story must pass to enter a sprint (falsifiable AC, named user role, sized, eval rubric for AI features). |
| **PRD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#prd`) | The one-page Product Requirements Document that compresses the spec into a developer-ready artefact. |
| **AI Factory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-factory`) | An AI-native delivery team where the spec is a version-controlled asset that compounds across engagements. |

## Core claims

1. The spec is the contract between humans and agents — a bad spec produces fast garbage, confidently and at scale, because AI amplifies whatever clarity or noise you ship.
2. A clear acceptance criterion downstreams into one design, one test, and one eval; an ambiguous one downstreams into three divergent guesses.
3. For a non-deterministic feature there is no exact-string AC, so the criterion names behaviour (refuse, retry, delegate, complete) plus a threshold, and the eval *is* the acceptance criterion.
4. Every spec must clear all four SVPG risks before delivery starts; the most-skipped are viability and feasibility.
5. AI drafts, you validate — fluent output is not correct output, and AI doesn't change what makes a good story, only how often you can produce one and how dangerous a bad one becomes.
6. Covering the role with AI has a hard boundary: escalate to a specialist on one-way-door decisions, active stakeholder conflict, regulated domains, or a non-trivial safety contract.
