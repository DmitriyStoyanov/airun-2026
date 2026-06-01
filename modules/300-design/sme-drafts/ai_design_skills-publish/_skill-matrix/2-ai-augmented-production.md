# AI-Augmented Production

> AI Forward Workgroup definition. Reference-only — tracks the company's perspective on this skill.

**Module:** M1 — AI Tooling & Delivery
**Scope:** Visual, UX, Content

## Description

AI-Augmented Production uses AI to quickly create, organize, and deliver design assets and content. It helps automate routine tasks, speed up handoff between teams, and scale workflows for any project. Designers use AI tools to generate placeholders, assemble layouts, manage publishing, and keep content consistent and up-to-date. This skill also supports making design decisions that are algorithmic (data-driven), explainable (easy to understand), and predictable (reliable for users).

## Sub-skills

| Sub-skill                                                                    | Entry Level | Description                                                                                                                        |
| ---------------------------------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| [AI-Generated Assets](../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md) | Awareness | Generating visual assets (images, icons, illustrations, copy) with AI tools — and auditing output before production use |
| [AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md) | Awareness   | Generating full UI (components, screens, multi-screen flows) with AI tools (Figma Make / Lovable / Builder.io / v0) in greenfield / disconnected mode; industry term: GenUI |
| [Explainable & Predictive AI UX](../_ready_to_levelup/sub-skills/2-3-explainable-and-predictive-ai-ux.md) | Awareness | Making AI-driven decisions and algorithmic forecasts readable, interpretable, and actionable in the UI |
| [AI Behavioral Prototyping](../_ready_to_levelup/sub-skills/2-4-ai-behavioral-prototyping.md)     | Applied     | Modeling conditional logic, state transitions, and decision rules of AI features through structured behavioral prototype artifacts |
| [AI Bypass Policies](../_ready_to_levelup/sub-skills/2-5-ai-bypass-policies.md)                   | System      | Defining when human manual work must replace AI generation to prevent skill degradation                                            |
| [Design System AI Automation](../_ready_to_levelup/sub-skills/2-6-design-system-ai-automation.md) | System     | Using AI to auto-update tokens, components, and documentation in design systems                                                    |
| [AI UX Debt Measurement](../_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md)           | System      | Implementing systemic metrics (e.g., Edit Distance) to track and prevent AI UX Debt                                                |

---

## Proficiency Levels

**Awareness:** Understands how AI can improve speed and consistency in production. Identifies opportunities to use AI for assembling layouts and managing content. Recognizes the importance of clear, explainable design outputs.

**Applied:** Integrates AI tools into production workflows. Automates handoff and repetitive tasks. Maintains consistency and quality in assets and content. Actively audits generated UI to minimize AI UX Debt (e.g., hallucinated components or missing edge cases) before development handoff.

**Systemic:** Scales automation across projects. Automates code and content checks. Updates design systems automatically. Implements systemic metrics (e.g., Edit Distance) to control and prevent AI UX Debt across the organization. Creates team guidelines defining when AI tools must be bypassed (e.g., requiring manual logic mapping before AI generation) to prevent skill degradation.

## Design Outputs

- Adaptive UI mockups
- Predictive dashboards
- Visual explanations of AI decisions
- Automated publishing flows
- Interactive controls for user input
- Team workflow guidelines (with explicit AI bypass rules)

## Integrated Capabilities

- Designs adaptive interfaces and content based on user data
- Builds dashboards and controls that explain AI-driven decisions
- Ensures design choices are transparent and reliable
- Collaborates with data teams for clear algorithmic outcomes

## Change Log

> Official reference: `40_Archive/20260511-wip-insights/_wip_skills/2-ai-augmented-production.md`.


#### Sub-skill 2-1 renamed
*Before:* `AI-Assisted Visual Design` — "Using AI tools and plugins (Figma AI, Midjourney, etc.) in day-to-day design tasks"
*After:* `AI Design Tools Mastery` — "Proficiency with AI-native design tools and plugins (Figma AI, Midjourney, Adobe Firefly, etc.) in day-to-day design tasks"
*Reason:* Aligns naming with the classic LevelUp skill **"UX/UI Design Tools Mastery"** — the same-job mapping (mastery of design tools, applied to AI-native tools instead of traditional design software). "Assisted Visual Design" framed the practice as AI being a helper; "Design Tools Mastery" frames it as the designer's craft applied to a new toolset, which matches how the classic skill is scoped.

#### Sub-skill links
*Before:* `sub-skills/...`
*After:* `../_ready_to_levelup/sub-skills/...`
*Reason:* Operational path update. Not a content change.

#### Sub-skill 2-7 Entry Level
*Before:* `Systemic`
*After:* `Applied`
*Reason:* Per K.H. decision 2026-05-12: AI Practitioner now holds basic / generalist competency in Design System AI Automation (generates component variations via Figma Make / Figma AI on project scope). Systemic depth (org-wide automation pipelines, full design system AI infrastructure) remains Tier 2 DesignOps. Entry Level shifts from Tier 2-only to Practitioner-reachable. Captured in `_documents/ai-profiles.md` and `_wip/20260512-vision-level-vs-matrix-gap-analysis.md`.

#### Sub-skill 2-9 Entry Level
*Before:* `Systemic`
*After:* `Applied`
*Reason:* Per K.H. decision 2026-05-12: AI Practitioner now tracks Edit Distance on own project as part of AI UX debt management. Org-wide metrics infrastructure remains Tier 2 DesignOps.

#### Summary of impact on Skill 2 scope:

Description, design outputs, integrated capabilities, and proficiency levels are unchanged. Sub-skill 2-1 label and description (entry 1) and 2-7 / 2-9 Entry Levels (entries 3-4) are updated. Entry Level changes do **not** modify what the sub-skills are or what they require at Systemic depth — they extend reachability downward so Practitioner-level designers can hold basic / generalist scope competency.


#### Sub-skills table — 10 rows consolidated to 8
*Before:* `2-1 AI Design Tools Mastery` (Awareness) + `2-6 AI-Generated UI Audit` (Applied)
*After:* `2-1 AI-Assisted Design Generation & Audit` (Awareness)
*Reason:* Generation without auditing is incomplete practice; auditing without generation fluency lacks context. Both sub-skills feed the same continuous workflow in AI-augmented design. Novice covers tool literacy + hallucinated component awareness; Expert covers IP considerations + team audit standards.

#### Sub-skills table — 10 rows consolidated to 8
*Before:* `2-3 Explainable AI Design` (Awareness) + `2-5 Predictive UX Design` (Applied)
*After:* `2-3 Explainable & Predictive AI UX` (Awareness)
*Reason:* Both translate probabilistic AI outputs into UI patterns users can trust and act on — the same cognitive challenge, the same design toolkit (confidence indicators, factor attribution, progressive disclosure). Merging removes a false boundary between "explaining decisions" and "displaying forecasts."

#### Sub-skills table — 10 rows consolidated to 8
*Before:* `2-10 AI Behavioral Prototyping` (Applied)
*After:* `2-5 AI Behavioral Prototyping` (Applied)
*Reason:* Renumbered after the two merges above freed slots 2-5 and 2-6. Content unchanged; cross-reference to `2-2 Generative UI (GenUI) Design` added to Description.

#### Sub-skills table — 10 rows consolidated to 8
*Before:* `2-7 Design System AI Automation`, `2-8 AI Bypass Policies`, `2-9 AI UX Debt Measurement` (System)
*After:* `2-6`, `2-7`, `2-8` (System) — same names, renumbered
*Reason:* Renumbered after consolidations above. Content unchanged. Entry Levels restored to System (entries 3-4 above had lowered 2-7 and 2-9 to Applied; that applied to the old numbering. Under the 2026-05-12 rationale, Practitioner holds basic-scope competency via deliverables — Entry Level for these three stubs stays System, which is DesignOps Tier 2 depth.)

#### Summary of 2026-05-15 consolidation:

10 → 8 sub-skills. Two merges (2-1+2-6 → new 2-1; 2-2+2-5 → new 2-2) and one renumber (2-10 → new 2-5) reduce redundancy. The three Tier 2 stubs (2-5, 2-6, 2-7 after gap-fill renumbering) remain distinct workstreams owned by AI DesignOps.

#### **2-4 Agent-Ready Handoff relocated to Skill 4 (2026-05-15)**
*Before:* `2-4 Agent-Ready Handoff` (Applied) — Generating specs, annotations, and documentation with AI tools to streamline development
*After:* (removed from Skill 2; merged into `4-1 Agent-Ready Handoff` under Skill 4 Design–Dev AI Collaboration)
*Reason:* 2-4 (AI-assisted annotation generation + spec creation) and 4-1 SDD (machine-readable SPEC.md / CONTEXT.md for AI coding agents) are the same design-to-dev handoff job using the same Figma annotation + Markdown tooling. Skill 4 is the correct home — its scope is explicitly "turning design decisions into structured instructions that AI can use." Net Skill 2 count: 8 → 7 sub-skills.

#### **Gap-fill renumbering 2-5…2-8 → 2-4…2-7 (2026-05-15)**
*Before:* `2-5 AI Behavioral Prototyping` · `2-6 Design System AI Automation` · `2-7 AI Bypass Policies` · `2-8 AI UX Debt Measurement`
*After:* `2-4 AI Behavioral Prototyping` · `2-6 Design System AI Automation` · `2-5 AI Bypass Policies` · `2-7 AI UX Debt Measurement`
*Reason:* The relocation of 2-4 Agent-Ready Handoff to Skill 4 left a gap at 2-4. The four remaining sub-skills (formerly 2-5…2-8) were shifted down by one to produce a clean 2-1…2-7 sequence. Content and Entry Levels unchanged.

#### **Sub-skills 2-1 and 2-3 renamed + re-scoped (2026-05-26)**
*Before:* `2-1 AI-Assisted Design Generation & Audit` (assets + UI generation) · `2-2 Generative UI (GenUI) Design` (full UI + runtime GenUI)
*After:* `2-1 AI-Generated Assets` (assets only) · `2-2 AI-Generated UI Design` (full UI greenfield only; runtime GenUI flagged as exposure-only AI-as-Material territory)
*Reason:* Tool overlap (Figma Make / Lovable mentioned in both 2-1 and 2-3) caused confusion about which sub-skill covers full-UI generation. Per K.H. note 2026-05-26: split on Day 1 / Day 2 axis — 2-1 = asset-level outputs, 2-3 = full-UI greenfield (Day 1), [4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md) = production-connected iteration (Day 2). New pair name `AI-Generated [Assets / UI]` is self-explanatory; industry term "GenUI" / "Generative UI" retained as synonym in 2-3 description.
