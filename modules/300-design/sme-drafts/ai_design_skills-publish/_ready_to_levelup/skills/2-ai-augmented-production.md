# AI-Augmented Production

---

## Skill description

AI-Augmented Production is the ability to use AI tools to create, organize, and deliver design assets and content faster and at scale. This skill covers using AI for visual generation, automating handoff, auditing AI-generated UI, and keeping design systems consistent. It also includes knowing when NOT to use AI — defining bypass rules to prevent skill degradation. This skill applies to all project types, from individual sprint tasks to organizational design infrastructure.

---

## Child skills

*(Sub-skill 2-4 Agent-Ready Handoff merged into **4-1 Agent-Ready Handoff** on 2026-05-15 — same job as Spec-Driven Design.)*

- [2-1 AI-Generated Assets](../sub-skills/2-1-ai-generated-assets.md) — asset-level generation (images, icons, illustrations, copy) + audit
- [2-2 AI-Generated UI Design](../sub-skills/2-2-ai-generated-ui-design.md) — full-UI generation (Figma Make, Lovable, Builder.io, v0) in greenfield / disconnected mode; bridges into Day 2 via [4-3 Agent-Driven Design](../sub-skills/4-3-agent-driven-design.md)
- [2-3 Explainable & Predictive AI UX](../sub-skills/2-3-explainable-and-predictive-ai-ux.md)
- [2-4 AI Behavioral Prototyping](../sub-skills/2-4-ai-behavioral-prototyping.md)
- [2-5 AI Bypass Policies](../sub-skills/2-5-ai-bypass-policies.md) — proactive policy on when NOT to use AI to prevent Cognitive Drift
- [2-6 Design System AI Automation](../sub-skills/2-6-design-system-ai-automation.md) — AI auto-updates tokens / components / docs at scale
- [2-7 AI UX Debt Measurement](../sub-skills/2-7-ai-ux-debt-measurement.md)

*Reordered 2026-05-26: 2-2↔2-3 (tooling block first), 2-5↔2-6 (Bypass before Automation in systemic Tier 2 block — govern → automate → measure).*

---

## Novice

> You've explored AI generation tools and understand where they speed up design work. No hands-on delivery experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of which AI tools are used in visual design work (Figma AI, Midjourney, DALL-E, etc.) and what each generates
- ability to describe where in the design process AI can generate placeholders, dummy data, or layout alternatives
- ability to recognize when an AI-generated UI component looks plausible but contains logical errors or missing states
- knowledge of what AI UX Debt means — how using AI output without review creates hidden quality problems downstream

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Use Figma AI or an equivalent tool to generate dummy data and placeholder content for an existing screen. Review the output and list what needed manual correction | On-the-job activity | Very Low |
| Browse 3 AI-generated UI examples (from tools or colleagues) and identify at least 2 components that look correct but would fail in edge cases | On-the-job activity | Very Low |

### Questions for self-check

- What is AI UX Debt? — AI UX Debt is the accumulated quality deficit created when AI-generated UI is used without proper review. It includes hallucinated components, missing error states, incorrect logic, and inconsistencies with the design system that only surface during development or user testing.
- What is the difference between using AI for mood boards vs. using AI for production UI? — Mood boards are low-stakes explorations where errors have no consequences. Production UI goes to developers and users — any AI error (wrong state, missing interaction, inaccessible component) becomes a real bug. The review standard must match the stakes.

---

## Intermediate

> You use AI tools in day-to-day design tasks and can review AI output for quality, but still refer to team guidelines when auditing or making handoff decisions.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to use AI image and UI generation tools to produce assets that are usable in real sprint deliverables
- ability to conduct a basic audit of AI-generated UI: check for missing states, hallucinated components, and design system mismatches
- ability to generate accessibility annotations (a11y) and basic handoff specs using AI tools under team guidelines
- knowledge of when to escalate AI output to a senior designer for review vs. when it is safe to use directly

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Generate a set of UI components using an AI tool and run them through a structured audit checklist: missing states, accessibility, design system compliance. Document what passed and what required rework | On-the-job activity | Low |
| Use an AI tool to generate accessibility annotations for a screen you designed, then manually verify accuracy against WCAG criteria | On-the-job activity | Low |

### Questions for self-check

- What should a basic AI-generated UI audit cover? — At minimum: are all required states present (default, hover, error, empty, loading)? Does the component match the design system? Are there any inaccessible patterns (contrast, label, focus)? Does the component make logical sense in the context of the feature?
- When is it safe to use AI-generated copy directly in production UI? — Only when the domain is low-risk (no regulatory, legal, or safety implications), the copy has been reviewed for hallucinations and tone, and it passes the team's content checklist. Never use AI copy raw in regulated domains.

---

## Advanced

> You integrate AI tools confidently into production workflows. You make deliberate decisions about what to generate, what to audit, and what to do manually.
> Maps to: **Applied**

### What you should know

- ability to integrate AI generation into regular sprint workflows for visual design, handoff, and content production without creating downstream quality issues
- ability to design interfaces that make algorithmic or AI-driven decisions legible to users — confidence indicators, source attribution, adaptive controls
- ability to design interfaces that respond to personalization or predictive model outputs, including cold start and calibration flows
- ability to model AI feature behavior through behavioral prototypes that capture state transitions, fallbacks, and conditional logic

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design and deliver an AI-driven handoff package for one feature: use AI to generate annotations and specs, audit them for completeness, and hand off to development with a structured checklist | On-the-job activity | High |
| Design a predictive UI component (e.g. a recommendation card or personalized feed) that shows the algorithmic output AND gives the user a control to adjust or reset the algorithm | On-the-job activity | Medium |
| Create a behavioral prototype for an AI feature: map at least 3 conditional states (confidence high / confidence low / fallback) and document the decision rules | On-the-job activity | Medium |

### Questions for self-check

- How do you design for the "cold start" problem in a personalized interface? — When a new user has no behavioral history, the algorithm has nothing to personalize from. The design must provide an explicit calibration flow (preferences, onboarding choices) so the user seeds the model, and must communicate honestly that recommendations will improve over time.
- What makes a handoff "AI-ready" vs. a standard handoff? — An AI-ready handoff includes machine-readable annotations (structured component specs, not just visual redlines), explicit state mappings (all conditional states documented), and content that has been validated for AI consumption — so that AI coding tools can accurately interpret and implement the design without ambiguity.

---

## Expert

> You set production AI standards for the team or organization. You build automation systems, define bypass policies, and measure AI UX Debt systematically.
> Maps to: **System**

### What you should know

- ability to build and maintain Design System AI automation: auto-updating tokens, components, and documentation pipelines
- ability to define AI Bypass Policies — explicit team rules for when human manual work must replace AI generation to prevent cognitive drift and skill degradation
- ability to implement systemic AI UX Debt measurement using metrics such as Edit Distance (volume of developer corrections to AI-generated code) and track trends over time
- ability to write machine-readable design specifications (Intent Engineering) that constrain AI coding agents during UI code generation

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write and implement an AI Bypass Policy for your team: define which design tasks must always be done manually, which can be AI-assisted, and which can be fully AI-generated. Include the reasoning and review cadence | On-the-job activity | High |
| Implement a design-token update script or automation that keeps the design system in sync with AI-assisted component changes. Document the pipeline and the manual checkpoints | On-the-job activity | Very High |

### Questions for self-check

- What is an AI Bypass Policy and why is it necessary? — An AI Bypass Policy is a team document that defines which design activities must be done manually, even when AI tools are available. It is necessary because unrestricted AI use causes Cognitive Drift — designers lose the analytical ability to evaluate what the AI generates because they stop practicing the underlying skill.
- What is Edit Distance as a UX metric? — Edit Distance measures how much a developer or designer had to modify AI-generated output to make it usable. High edit distance means the AI generation required substantial rework — a signal of AI UX Debt. Tracking this over time shows whether the team's prompting quality and audit process are improving.
