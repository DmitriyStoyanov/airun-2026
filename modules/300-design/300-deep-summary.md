---
type: module-summary
module: 300-design
track: deep
prerequisites: [10, 20, 100, 200]
time_minutes: 180
page_budget: 2-3-a4
last_reviewed: 2026-06-18
---

# Module 300 — Design & Experience · Deep summary

## In a nutshell

The L2 designer uses AI to work faster — research synthesis, assets, UI concepts — while still shipping polished files. This Deep track is for the designers who now operate on AI-augmented teams, where a model can ship *inside* the product. The durable anchor: **at L3 the designer stops shipping pixels and starts shipping intent the team can build and audit — every generation step pairs with a named audit, and when AI reaches users the designer owns its trust, refusal, telemetry, and accountability surface.** You take one contained AI feature from a feasibility gate to a feedback loop. The scope is the AI Practitioner floor — feature scope, not AI-native systems, which you recognise and escalate. The theory runs on an Intermediate → Advanced → Expert arc.

## Role Context

- **Who it's for.** User experience (UX), visual, service, product, and content designers who already understand the standard discovery-to-delivery flow and now need to operate on AI-augmented teams.
- **What the role does.** Gates whether AI belongs; synthesises and audits research; writes and governs structured prompts; generates and audits assets, UI, and concepts; packages an agent-ready handoff (CONTEXT.md + SPEC.md + tokens); designs the trust, refusal, HITL, and error surface; sets telemetry and cost signals; and produces an AI risk register with named owners.
- **Where it sits.** Downstream of Product Management & BA and Architecture, upstream of Engineering and Quality. You receive JTBD, user segments, success metrics, usability ACs, and technical constraints; you hand back prototypes, an executable handoff, the six-clause AI-AC, a trust surface, and a risk register.
- **The L2 → L3 shift.** From AI-as-accelerator on your own process to owning a contained AI feature's trust, safety, telemetry, and accountability surface — generation gets cheaper, judgment gets scarcer.
- **What they don't own.** Implementation, technical architecture, sprint prioritisation, and production sign-off are downstream; AI-native systems, org-wide infrastructure, and regulated policy decisions are above the floor — you recognise and escalate them, not build them from one seat.

## Why this matters for you

If you have run delivery engagements before — discovery, wireframes, mocks, handoff — you already know the spine. AI changes what lands on your plate, when it lands, and who consumes your output. The same engagement now interleaves feasibility decisions where you push back on "add AI," concept generation that is fast but needs audit, handoff packs that coding agents read directly, and — when a model ships in the product — a trust surface, telemetry plan, and risk register design can no longer treat as someone else's work.

![AI-assisted designer versus AI-native designer compared across primary output, generation, in-product trust, handoff, operation, and accountability.](diagrams/deep-summary-l2-vs-l3.svg)

## Topic recap

The Deep theory threads AI through the familiar Frame → Investigate → Define & Validate → Develop → Evaluate spine, organised on a three-tier arc — Intermediate (scope gates and AI-accelerated production), Advanced (governance, handoff, evaluation), and Expert (trust, operation, boundary control). Here is each discipline in brief.

- **Frame — AI-driven discovery (Intermediate).** Run the two-branch feasibility gate at kickoff — can the team use AI in delivery, and can the product carry AI — then apply the Input Filter (goal, constraints, success metric, data freshness, worst-case cost) before any prompting. Synthesise research with AI but audit every claim to a source quote, tagging each finding evidence-backed or AI-inferred. A thin brief produces confident nonsense faster, so no feature enters Design on one.
- **Design — AI-augmented production (Intermediate).** Generate assets and Day-1 UI concepts only on approved tools, then audit each against brand fit, accessibility, IP / provenance, state coverage, and production design-system parity. Keep the structured prompt (reusable text) separate from the Promptframe (a wireframe with annotated screen regions). Prototype the non-happy states — loading, streaming, low-confidence, refusal, error — because a static happy path hides where trust is won or lost.
- **Define & Validate — AI context engineering and governance (Advanced).** Make AI output reproducible: write structured prompts (Role / Context / Style / Scope / Constraints), govern one versioned project prompt library reviewed by a second designer, and re-test the top prompts on a model change. Add a semantic-risk assessment, a data-readiness check, a content gate, and a named accountability line before user-facing output ships. Org-wide prompt governance and systemic content policy escalate.
- **Develop — AI design orchestration (Advanced).** Package CONTEXT.md (orientation) and SPEC.md (the build contract: components, states, tokens, linked AC, negative AC) a coding agent builds from without follow-up, and extend the AI feature story with six AI-AC clauses — confidence, refusal / fallback, latency, disclosure, feedback, negative — each with a threshold and a design refinement. Run the SPEC cargo-cult test before handoff: a SPEC that looks done but pins no decisions moves ambiguity downstream where it costs more. Direct an inherited Figma MCP + Code Connect + token pipeline by supplying clean names, not the infrastructure.
- **Evaluate & Operate — AI UX evaluation and measurement (Advanced).** Run AI-accelerated evaluation as a filter before real users: Nielsen's 10 heuristics paired with Amershi's 18 Human-AI guidelines, synthetic-persona walkthroughs tagged synthetic-sufficient or needs-real-user, and red-team probes for prompt injection, hostile input, and confident-wrong output. Audit the AI's own scorecard — it produces confident false positives and silent false negatives. Calibrate every severity score by the worst plausible outcome.
- **Conversational design (Expert).** When the product has a conversational surface, design both the happy path (prompt, response, confirmation, completion, disclosure, feedback) and the sad paths (misunderstanding, low confidence, refusal, repair, escalation). Design the repair turn before the polished demo, and give every refusal a next step and an explicit human-escalation door — no dead ends.
- **AI trust and safety UX patterns (Expert).** Build the in-product trust surface deliberately — disclosure / labelling, provenance / citation, consent, and confidence calibration — grounded in a mental-model audit of five gaps stated as sentences a user would say. Map confidence to bands that each drive a concrete UI treatment (plain → "Likely" + freshness → caveat-first → suppress), classify every AI action agent-led / confirm-then-act / human-only, design four error states each with a path, and compile a one-page AI risk register with likelihood × impact, mitigation, and a single owner.
- **AI feedback loop design (Expert).** Decide what to log before launch — confidence distribution, refusal rate, fallback hits, thumbs-down, over-reliance signals, p95 latency, and cost per interaction — and design the in-product feedback affordance that feeds them. Lay out a dashboard naming the three metrics that would make you intervene. Telemetry is a design decision, not an engineering afterthought.
- **AI business strategy and service design (Expert).** Draft and audit a feature-scope service blueprint (User Actions, Frontstage UI, Backstage Systems, Support Processes) and a human-AI hybrid workflow naming the human role and override point at each step. Recognise when a "feature" is really a broader process redesign, or when the model becomes a service participant with its own OODA loop — that is escalation territory.
- **The AI-native boundary — recognise and escalate (Expert).** Detect-and-escalate is a Day-1 requirement: when the model is the product, the interface is multimodal-first, the user supervises an autonomous system, or trust and feedback need a cross-product standard, you have crossed the floor. Write the flag-and-brief — capability gap, why it matters, what breaks if it stays unowned, who should own it — then integrate the specialist output back into your feature work.

![Deep theory arc — Intermediate, Advanced, and Expert tiers and the design disciplines under each, threading the Frame-to-Evaluate spine.](diagrams/deep-summary-arc.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [MCP (Model Context Protocol)](../000-glossary.md#mcp-model-context-protocol) | A protocol path that lets an AI tool read structured context such as a Figma file; engineers / DesignOps configure it. |
| Code Connect | The mapping between Figma components and real code components, so generated code references the right implementation. |
| UUI | EPAM's design system — the component and token library a production-connected concept must match. |
| DIAL | EPAM's multi-model surface for drafting and reviewing prompts and synthesis. |
| CodeMie / CodeMie Claude | EPAM's agent platform for agent-based design and code work. |
| design tokens | Named reusable style values the codebase ships; the agent references token names, not raw values. |
| p95 latency | The response-time ceiling 95% of users stay under; `p95 <= 2s` means at most 5% wait longer. |
| EU AI Act exposure | Risk-tiered regulatory exposure when a feature scores, ranks, or makes consequential decisions about people. |
| Amershi 18 Guidelines | Microsoft's 18 Guidelines for Human-AI Interaction — the AI-specific complement to Nielsen's heuristics. |
| [OODA loop](../000-glossary.md#ooda-loop) | Observe → Orient → Decide → Act; a way to model an AI agent's behaviour when it becomes a service participant. |
| [prompt injection](../000-glossary.md#prompt-injection) | An attack where user input or retrieved content tries to override the system's instructions; probe it with a fresh-session red team. |
| data poisoning | Corrupting the data a model learns from or reads so its output is manipulated; flag it as a security risk. |

## Key takeaways

1. Gate before generating — a `Conditional` or `No-go` verdict protects users and stops the team prototyping the wrong AI feature faster.
2. Generation always pairs with audit — assets, UI, blueprints, prompts, AC, SPECs, and dashboards each need a named audit step, or they import silent UX, accessibility, and engineering debt.
3. The trust gap is specific — "it said in stock, so I assumed it was held for me" is a finding; "users will be confused" is not.
4. All-confirm defeats the AI — reserve confirmation for costly or irreversible actions and compensate agent-led ones with logging.
5. The handoff is executable context — CONTEXT.md, SPEC.md, tokens, components, and negative AC are what the coding agent consumes; prose intent it cannot parse builds the wrong surface.
6. Risk without an owner is documentation — one role-owner per register row, and the top rows escalated to product / legal before go-live.
7. Operation starts before launch and feature scope is the floor — telemetry, cost ceiling, and intervention thresholds are designed before users meet the feature, and AI-native work is flagged-and-briefed, not built from one seat.
