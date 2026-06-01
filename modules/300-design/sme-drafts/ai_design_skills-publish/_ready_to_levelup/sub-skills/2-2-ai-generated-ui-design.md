# AI-Generated UI Design

**Parent skill:** [AI-Augmented Production](../skills/2-ai-augmented-production.md)
**Entry level:** Awareness

## Description

Generating full UI — components, screens, multi-screen flows — using AI tools (Figma Make, Lovable, Builder.io, v0) in **greenfield / disconnected mode**: the output is not bound to a production codebase, the design is exploratory or concept-stage, and the workflow is designer-driven. Industry shorthand: "Generative UI" or "GenUI". This sub-skill covers prompting these tools for full-interface output, auditing generated screens against design system / accessibility / state-coverage / interaction-logic criteria, and deciding when AI-generated UI is production-bridgeable vs. when it should stay as a concept artifact.

**Scope boundary:** Disconnected / greenfield generation of full UI. **Asset-level generation** (images, icons, copy) → [2-1 AI-Generated Assets](2-1-ai-generated-assets.md). **Production-connected design iteration** with AI agents linked to the real codebase via Figma MCP / Code Connect (Day 2 Design) → [4-3 Agent-Driven Design](../../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md).

**See also:** **Runtime GenUI** — designing products where end users see AI-generated UI at runtime (Claude artifacts, ChatGPT canvas, intent-driven workflows) — is an AI-as-Material design challenge that draws on this sub-skill plus [Skill 6 AI Trust UX Patterns](../skills/6-ai-trust-ux-patterns.md) and [Skill 7 AI Feedback Loop Design](../skills/7-ai-feedback-loop-design.md). Practitioner / Scenario B territory; outside the L3 boost scope of this sub-skill. [AI Behavioral Prototyping](2-4-ai-behavioral-prototyping.md) — uses AI-generated interfaces as the substrate for behavioral prototyping of AI-driven features.

**Rename history (2026-05-26):** Renamed from "Generative UI (GenUI) Design" → "AI-Generated UI Design". Industry term "GenUI" / "Generative UI" retained as synonym in description (NN/G canonical, Vercel v0 / Figma Make / Lovable all use it). New name parallels sister sub-skill [2-1 AI-Generated Assets](2-1-ai-generated-assets.md) — together they form the `AI-Generated [Assets / UI]` pair, axis = what unit AI generates. Day 1 vs Day 2 split with [4-3 Agent-Driven Design](../../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md) clarified.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what AI-Generated UI (Generative UI / GenUI) means in design-time use: AI generates full UI components, screens, or multi-screen flows from a designer prompt, in a tool disconnected from production codebase (Figma Make, Lovable, Builder.io, v0)
- ability to recognize the two-modality distinction: **design-time AI-Generated UI** (designer drives generation, output is exploratory / concept-stage — this sub-skill) vs **runtime GenUI** (end users see AI-generated UI in shipped products — AI-as-Material territory, exposure-only here)
- knowledge of the difference between AI-Generated UI (AI creates new interface structure) and adaptive UI (AI selects or reorders existing components based on user data)
- ability to describe the UX risks of AI-generated interfaces: design system violations, inaccessible components, missing states, visual inconsistencies, layouts that break at edge-case content lengths

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Use Figma Make or Builder.io to generate 3 UI components from a brief. For each: does it match the design system? What would need fixing before use? Rate: production-ready / needs minor fix / needs major rework. | On-the-job activity | Very Low |
| Find 2 products that use Generative UI. For each: what triggers generation, what does the user see, and what are the visible limitations? | On-the-job activity | Very Low |

### Questions for self-check

- What is the difference between AI-Generated UI and a personalized interface? — AI-Generated UI creates new interface structure from a model (new layout, new components); personalization selects or reorders existing components based on user data. Generation creates; personalization selects.
- Why is design system compliance a particular risk in AI-Generated UI? — The model generates visually plausible output that may deviate from spacing, typography, color, and component rules. Generated output requires audit before use even when it looks correct at a glance.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to use GenUI tools (Figma Make, Builder.io, Lovable) to generate UI prototypes from a design brief
- ability to audit generated UI output systematically: design system compliance, accessibility, state coverage, content edge cases
- ability to write effective GenUI prompts: including design system constraints, accessibility requirements, content specifications, and required state coverage
- knowledge of when AI-generated UI is production-ready vs needs rework vs should be designed from scratch
- ability to document GenUI output in a design spec: what was generated, what was manually corrected, and why

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Generate a complete screen (form + error states + empty state) using Figma Make or equivalent. Audit the output against your design system. Document: what was production-ready, what required correction, what had to be rebuilt. | On-the-job activity | Medium |
| Write a GenUI prompt template for a specific product context that reliably produces on-brand, accessible output with correct state coverage. Test it 3 times with varied content inputs and document how stable the output is. | On-the-job activity | Low |

### Questions for self-check

- How do you decide when to use GenUI vs designing from scratch? — Use GenUI when speed matters over perfection, for early-stage exploration, or for well-defined component patterns the model handles well. Design from scratch when interaction logic is complex, content is sensitive, or when generated output consistently requires more rework than building clean.
- What makes a GenUI prompt effective? — It specifies: component type and layout constraints, design system tokens (colors, spacing, typography), required states (default, error, empty, loading), content constraints (character limits, edge cases), and accessibility requirements.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design design-time AI-Generated UI workflows that produce consistent, quality output at scale: defining the prompt templates, constraints, and guard rails that make generated UI safe and predictable as an exploration / concept asset
- ability to design the human-AI review workflow for AI-Generated UI: what generated output is bridgeable into production design files, what requires manual redesign, what should be discarded
- ability to build an AI-Generated UI audit framework: what categories to check (design system, accessibility, states, content), severity levels, and acceptance criteria
- ability to work with engineering to define the boundary between designer-authored components and AI-generated variations bridged from concept into production (handoff to [4-3 Agent-Driven Design](../../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md) at the Day 1 → Day 2 transition)
- *(exposure-level — AI-as-Material territory)* knowledge of intent-driven UI patterns where end users see AI-generated UI at runtime; full Practitioner-grade design lives in [Skill 6 AI Trust UX Patterns](../skills/6-ai-trust-ux-patterns.md) + [Skill 7 AI Feedback Loop Design](../skills/7-ai-feedback-loop-design.md)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design an AI-Generated UI quality review framework for a project's design phase: audit categories, severity levels, acceptance criteria for bridging into production design files, and escalation path when generated output fails. | On-the-job activity | High |
| Run one Day 1 → Day 2 bridge cycle: take an AI-Generated UI concept from Figma Make / Lovable, audit and clean it, then hand off the bridgeable parts to [4-3 Agent-Driven Design](../../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md) workflow. Document what bridged cleanly vs what required full redesign. | On-the-job activity | High |

### Questions for self-check

- What does a production-bridgeable AI-Generated UI review process look like? — Automated layer: design system token check, accessibility scan, required state presence. Manual designer layer: interaction logic correctness, brand voice in copy, edge-case content rendering, responsive behavior. Gate: no Critical accessibility failures; all required states present; no major design system violations.
- How do you design for AI-Generated UI failure? — Define what happens when generation fails to produce usable output (fallback to manual design from components), when generation is partially usable (designer salvages the bridgeable parts, redesigns the rest), and when generation produces unsafe or low-quality output (rejection with documented rationale for prompt improvement).

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define GenUI quality and governance standards for a product organization: which features can use generated UI, what review process is required, what acceptance criteria apply per risk level
- ability to set organizational standards for GenUI tool usage: which tools are approved, what training is required, what output review is mandatory before production use
- knowledge of how GenUI intersects with design system governance: how to version design system briefs for AI consumption, how to keep generated output aligned as the design system evolves
- ability to coach designers on working effectively with GenUI tools: prompt engineering craft, audit methodology, and when not to use GenUI

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define GenUI governance standards for a design organization: approved tools, mandatory review checklist, acceptance criteria by risk level (low-stakes marketing vs high-stakes product UI), escalation process for contested output. | On-the-job activity | Very High |
| Lead a GenUI adoption workshop for a design team new to AI generation tools: cover prompt engineering basics, output audit methodology, and when to use vs not use GenUI. Produce a team playbook as the deliverable. | On-the-job activity | High |

### Questions for self-check

- How do you keep GenUI output aligned as your design system evolves? — Maintain a design system brief injected into every generation prompt; version this brief alongside the design system; audit generated output samples after each design system update to catch regressions; define a re-prompting protocol when the brief changes.
- What is the organizational risk of adopting GenUI without governance? — Teams use different tools and prompting approaches, producing inconsistent output. Generated UI reaches production without audit, introducing accessibility failures and design system violations. No shared review criteria means quality depends entirely on individual judgment — making GenUI adoption unsustainable at scale.
