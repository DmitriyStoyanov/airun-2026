# Agent-Ready Handoff

**Parent skill:** [AI Design-to-Code Delivery](../skills/4-ai-design-to-code-delivery.md)
**Entry level:** Awareness

## Description

Producing complete design-to-development handoff artifacts — machine-readable specs, UI annotations, state diagrams, and CONTEXT.md / SPEC.md files — that AI coding agents (Cursor, Claude Code, CodeMie) and human developers can read and act on without guesswork. This sub-skill covers two coordinated practices: Spec-Driven Design (SDD), which structures design output as machine-readable documentation, and the AI-assisted annotation workflow, which uses AI tools to generate, review, and deliver handoff packages efficiently. The two form a single handoff job: producing structured, verified, AI-readable design specifications that reduce handoff friction and rework.

As of 2026-05, Figma's **Code Connect** feature maps each design component to its code component, so AI coding agents reading the Figma MCP server apply the right tokens and props by default. UI annotations placed in Figma (accessibility, interaction, content notes) flow to AI agents through the MCP server. The handoff is no longer a static drop of a Figma file plus a Markdown spec — it is a live, queryable surface the build agent reads in real time. Designer responsibility: keep the annotations accurate, keep Code Connect mappings current, write the CONTEXT.md / SPEC.md pair as the agent-facing source of truth.

**Same-job classic counterpart:** *Design Handoff* (LevelUp — extended to machine-readable formats and AI-assisted annotation generation).

**Consolidation history (2026-05-13):** This sub-skill was formerly "Spec-Driven Design (SDD)" — itself a merge of three sub-skills from Skill 4 (former 4-1 Machine-Readable Design Specs + 4-2 AI-Automated UI Annotations + 4-3 Spec-Driven Design). **2026-05-15:** Merged with `2-4 AI-Driven Handoff` (Skill 2), which covered the AI-assisted annotation and workflow dimension of the same handoff job. Old cards preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what a design handoff includes: annotated Figma frames, component specs, interaction notes, spacing values, state documentation, and developer-facing copy
- knowledge of why design specs need to be machine-readable: AI coding agents and developer tools read layer names, component properties, and annotations to generate code — poorly structured files produce poor code
- ability to recognize a well-structured Figma file vs. one that is not: named layers vs. "Frame 47", auto layout vs. manual positioning, local styles vs. hardcoded values
- knowledge of what structured annotations contain: spacing tokens, interaction states, component variant names, accessibility labels, conditional logic
- knowledge of what SDD adds beyond traditional annotations: a structured Markdown file (`SPEC.md` / `CONTEXT.md`) that constrains AI agents with explicit rules, edge cases, and behavior bounds
- ability to recognize where AI can assist in handoff preparation: generating annotation text, naming layers consistently, suggesting component descriptions, and auto-generating style tokens
- knowledge of tools that support AI-assisted handoff: Figma's Dev Mode, Zeplin, Supernova, and AI plugins that annotate or document components
- ability to describe the risk of handing off AI-generated specs without review: what types of errors AI commonly introduces in annotation (incorrect layer references, missing states, wrong interaction descriptions)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Audit a Figma frame you or a colleague produced and flag five elements that would be difficult for a developer or AI agent to interpret — propose the fix for each | On-the-job activity | Very Low |
| Use a Figma AI plugin (or Dev Mode annotation feature) to generate a draft spec for a single component. Compare the output to what you would have written manually. List what is accurate, what is incomplete, and what is incorrect. | On-the-job activity | Very Low |
| Read a SPEC.md from an AI-touched project (or sample from the project's `_documents/templates/spec-md-ai-feature.md` template) and identify which sections an AI coding agent could act on vs. which require human interpretation | On-the-job activity | Low |

### Questions for self-check

- What is a design token and why does it matter for machine-readable specs? — A design token is a named variable (e.g., `color/primary/600`) representing a single design decision. It creates shared vocabulary between design and code — when a spec references a token name, a developer or AI agent resolves it to the correct value without interpretation.
- Why does Figma layer naming affect AI-assisted code generation? — Many AI coding tools and Figma plugins read layer names to infer component type, hierarchy, and intent. A layer named `Button/Primary/Default` gives the AI structural and semantic info; `Rectangle 12` gives it nothing.
- What does a complete design handoff include for an engineer working on an AI-powered feature? — Beyond the standard spec (layout, spacing, states, interactions), it should include how AI-generated content appears vs. static content, what happens in low-confidence or null-result states, and what the AI output looks like at different lengths or confidence levels.
- Why is AI-generated annotation text not safe to pass to developers without review? — AI tools generate annotation based on layer names and visible properties but do not understand design intent, business logic, or interaction nuances. They frequently describe what a component looks like, not what it does — which is what engineers actually need.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to produce a structured design spec for a single component or screen that a developer can implement and an AI coding agent can parse — including states, spacing, content rules, accessibility annotations
- ability to use Figma component properties, variants, and auto layout to expose the correct data to handoff tools
- ability to use AI tools to accelerate handoff preparation: generating first-draft annotations, structuring component documentation, and auto-naming layers — then editing outputs to meet quality standards
- ability to author a basic SPEC.md per the project template ([`_documents/templates/spec-md-ai-feature.md`](../../_documents/06_Design_Outcome_Templates/spec-md-ai-feature.md)) covering intent, state machine, AC, disclosure placement
- ability to identify which parts of a handoff package AI can generate reliably and which require human authoring (business logic, interaction intent, edge cases)
- knowledge of how to write interaction specs that are unambiguous: trigger, transition, end state, exception
- ability to annotate conditional logic in a design file — e.g., "show this state only when the user has no saved items"

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Create a fully annotated spec for a form component using design tokens for all values — test it by handing it to a developer without a verbal explanation | On-the-job activity | Low |
| Use AI assistance to produce a full component handoff spec for a form with five field types — covering all states (default, active, error, disabled), copy, validation rules, and spacing. Edit the AI draft to meet the team's spec standard, documenting what you changed. | On-the-job activity | Medium |
| Author a SPEC.md per template for one AI feature on your current engagement, with at minimum: intent map link, state machine, ≥3 failure modes, AC with confidence thresholds, disclosure placement | On-the-job activity | Medium |

### Questions for self-check

- What is the minimum information a design spec must contain for a developer to implement correctly without a follow-up conversation? — All visual states (default, hover, focus, active, disabled, error), spacing/sizing in named tokens, typography style names, content rules (character limits, truncation), accessible label text, and interaction behaviour per state.
- How do you write a conditional display rule in a design spec that is unambiguous? — State the condition in if/then structure: "If [specific condition], show [specific element]." Avoid subjective language like "when relevant" — these require the developer to make a design decision.
- How do you decide which annotations to write from scratch vs. which to generate with AI and edit? — Generate with AI anything that describes the visual structure (spacing, sizing, color tokens, component names) since AI reads these accurately from Figma properties. Write from scratch anything that requires knowledge of design intent, business rules, or user flow context that AI cannot infer from the file.
- What Figma file hygiene practices make AI-assisted annotation more accurate? — Consistent and descriptive layer names, properly structured Auto Layout, well-named variants using Figma's component properties, and clearly labeled frame and group hierarchies. AI annotation quality degrades significantly in messy or inconsistently named files.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to independently design and document a SPEC.md structure that supports AI-assisted development at the feature level — component hierarchy, responsive behaviour, content constraints, API-dependent states, AI-specific bounds
- ability to write specs structured for consumption by specific AI coding agents (Cursor reading Markdown, Claude Code following CONTEXT.md, GitHub Copilot in Storybook)
- ability to design and implement an AI-assisted handoff workflow for a team — covering file structure standards, which tools are used at which stage, quality review steps, and how developers consume the output
- ability to identify where human interpretation is still required in a spec and flag it explicitly — rather than leaving silent gaps
- ability to validate that a spec was correctly interpreted — reviewing AI-generated or developer-produced code against the original spec for fidelity
- ability to produce AI-automated UI annotations (using Figma plugins or external tools) and review them for accuracy before handoff
- ability to build AI-assisted spec templates that scale across a project — so that consistent, thorough handoff documentation is produced efficiently on every feature
- knowledge of how to handle handoff for AI-specific interaction patterns: multi-state AI outputs, streaming text, confidence indicators, and graceful degradation flows

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write a complete feature-level SPEC.md in structured Markdown for an AI coding agent to implement a filtering panel — include component breakdown, state matrix, token references, content rules, and explicit flags for any decisions that require engineering input | On-the-job activity | High |
| Review AI-generated code from a Figma-to-code tool against your original design spec; document every deviation, classify each as a spec gap or a tool limitation, and propose fixes | On-the-job activity | Medium |
| Build a reusable AI-assisted handoff template in Figma for your team — covering standard annotation sections, a component spec structure, and a token export format. Document how AI tools are used at each stage and what the review checklist requires. | On-the-job activity | High |
| Produce a full AI-assisted handoff package for a feature that includes an AI-powered component (e.g. a predictive search, a generated summary card, or an AI recommendation list). Cover all states including AI loading, fallback, and error. Deliver to engineering and iterate based on their questions. | On-the-job activity | Medium |

### Questions for self-check

- How does a machine-readable spec differ from a traditional annotated mockup? — Traditional annotated mockups are optimized for human reading (visual callouts, natural language descriptions). Machine-readable specs are optimized for programmatic parsing (consistent naming, structured syntax, referenced token names, logical condition statements mapping to code constructs).
- What does it mean to "flag a decision" in a design spec, and why is it important for AI-assisted development? — Marking a point where the designer has intentionally left a choice open — for example, "animation easing curve: TBD with engineering." Without explicit flags, AI agents and developers fill gaps with defaults that may not match design intent. Explicit flags prevent silent drift.
- How does handoff differ for an AI-powered feature vs. a static feature? — AI features require documentation of all AI output states (loading, success, error, null, low confidence), the data structure the AI returns, what triggers each state, and how the UI degrades when the AI is unavailable. Static features have deterministic states; AI features have probabilistic outputs that must be designed for across a range.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to set SDD standards for a design team or organization — covering file structure, naming conventions, annotation formats, token reference requirements, and review criteria
- ability to define handoff standards for a design organization — what a complete handoff looks like, how AI tools are used and reviewed, and how quality is verified before delivery to engineering
- ability to evaluate and select design-to-dev tooling (Figma Dev Mode, Zeplin, Supernova, custom pipelines) based on how well the toolchain parses and uses structured spec data
- ability to design the integration between a design file system and an AI-assisted development environment — including how token updates propagate, how spec changes are versioned, how AI-generated code is validated against the source spec
- ability to coach designers on the difference between specifying design intent and specifying implementation detail — and knowing which is their responsibility; and on the craft of handoff: what engineers actually need to build from a spec, and how to use AI efficiently without reducing quality
- ability to lead a handoff quality retrospective: identifying patterns of spec gaps, engineering rework caused by handoff errors, and systemic improvements to the process

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define an organization-wide SDD standard for machine-readable design output — covering Figma file structure, annotation format, SPEC.md format, token usage rules, handoff checklist | On-the-job activity | Very High |
| Design an integration workflow between Figma, a token management system, and an AI-assisted IDE so that design changes automatically propagate to a code context with version tracking | On-the-job activity | Very High |
| Run a design spec quality audit across a product area — assess spec coverage, token compliance, annotation completeness, AI parseability; produce a report with team-level recommendations | On-the-job activity | High |
| Lead a handoff retrospective after a sprint where engineering rework was caused by spec gaps. Identify root causes, propose process improvements, and redesign the handoff workflow to prevent recurrence. | On-the-job activity | High |

### Questions for self-check

- How do you build shared accountability between design and development for spec quality? — Spec quality is a shared contract: designers are accountable for completeness and clarity; developers are accountable for raising ambiguities before implementation rather than after. Expert-level practitioners establish a pre-development spec-check review where both sides confirm sufficiency before work begins.
- What is the long-term risk of not investing in SDD standards as AI-assisted development matures? — AI-generated code quality will increasingly depend on the quality of design context. Teams without structured SDD will find AI-generated code diverging from design intent at scale — producing invisible design debt that surfaces as inconsistency in the shipped product.
- What does a mature AI-assisted handoff process look like at team scale? — AI generates first drafts of all structural annotations and token documentation. Designers review and complete the intent-level and interaction-level annotations. A pre-delivery checklist verifies every state is documented. Developers have a direct channel to ask questions in Figma comments, and those questions are tracked as process improvement signals.
