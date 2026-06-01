# AI-Generated Assets

**Parent skill:** [AI-Augmented Production](../skills/2-ai-augmented-production.md)
**Entry level:** Awareness

## Description

Using AI-native tools to generate **visual assets** — images, icons, illustrations, mood-board references, dummy data, and copy — and auditing the output before it enters production design files. This sub-skill covers the full generation-to-audit cycle for asset-level outputs: tool selection (Midjourney, Adobe Firefly, DALL-E, Figma AI asset features), prompt craft for visual tasks, quality judgment on AI outputs, and systematic review for artifacts, brand fit, IP risk, and accessibility implications. Generating without auditing is incomplete practice; auditing without generation fluency lacks context.

**Scope boundary:** Asset-level outputs only — individual visual elements designers place into Figma. **Full UI / screen generation** (Figma Make, Lovable, Builder.io, v0) → [2-2 AI-Generated UI Design](2-2-ai-generated-ui-design.md). **Production-connected design iteration** with AI agents linked to codebase → [4-3 Agent-Driven Design](4-3-agent-driven-design.md).

**Same-job classic counterpart:** *UX/UI Design Tools Mastery* (LevelUp) — the work is identical (tool mastery, quality judgment, production readiness) applied to AI-native asset tools and AI-generated visuals rather than traditional design software.

**Rename history (2026-05-26):** Renamed from "AI-Assisted Design Generation & Audit". Scope narrowed from "all AI generation including UI" to "visual assets only" — full-UI generation overlap with 2-3 resolved by promoting 2-3 to cover screen-level generation outright. Old card structure preserved; scope discipline clarified.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of the main categories of AI asset-generation tools: image generation (Midjourney, Adobe Firefly, DALL-E), Figma-native AI asset features (icon / illustration generation, image fill, dummy data, copy assist), and copy / content generators
- ability to recognize which asset tasks benefit from AI augmentation and which require human craft: mood-board imagery and placeholder content vs. brand-critical visual identity and signature illustration
- knowledge of what makes an AI-generated asset unsafe for production: visual artifacts (extra fingers, distorted text, unreadable detail), brand mismatch, IP / training-data provenance risk, accessibility risk (low contrast, unreadable at small sizes)
- ability to describe why AI-generated assets require human review before production use — and what the cost of skipping review is

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Use an AI image generator to create three concept images for a product landing page. Evaluate each for brand fit, technical quality, and production readiness. Document what you would need to fix before using it. | On-the-job activity | Very Low |
| Generate a set of 5 icons for a feature using Figma AI or an equivalent tool. List which match the design system style and which would need rework or full redraw. | On-the-job activity | Very Low |

### Questions for self-check

- Why can't AI-generated assets typically be used directly in a production design file without review? — AI-generated images often contain artifacts, anatomical errors, style inconsistencies, or training-data provenance risks. Asset-level quality assessment (brand fit, technical quality, IP review) is mandatory before production use.
- What is the most common failure mode of AI-generated assets in product work? — Visually plausible output that fails one of: brand alignment, accessibility (contrast, scale legibility), IP cleanliness, or technical resolution / file format. The asset looks fine in preview, fails in production context.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to use AI image / asset generation tools in a real design workflow — generating options for mood boards, concept explorations, placeholder imagery, illustrations, icons — selecting and editing outputs for use in Figma
- ability to write effective prompts for visual outputs: combining style references, subject description, composition guidance, and negative prompts to reduce unwanted elements
- ability to run a structured audit of AI-generated assets: brand fit, technical quality (artifacts, resolution, file format), accessibility (contrast, scale legibility), and IP / provenance review
- ability to document audit findings in an actionable format: a prioritized list of issues with severity, the affected asset, and the recommended fix or replacement

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Generate a set of concept illustrations for a product feature using an AI image tool. Select the best three, edit them in Figma, and write a prompt log documenting what worked and what did not. | On-the-job activity | Low |
| Run a structured asset audit on a set of 10 AI-generated assets (images / icons / illustrations) prepared for a sprint. Check brand fit, technical quality, accessibility, and IP risk. Document each finding with severity (critical / major / minor) and recommended fix. | On-the-job activity | Medium |

### Questions for self-check

- What is a "negative prompt" and when would you use it? — A negative prompt tells the AI what to exclude from the output — e.g. "no text, no watermarks, no distorted faces." It is useful when a model keeps generating unwanted elements despite positive prompt guidance.
- What does an asset-level IP / provenance check cover for AI-generated visuals? — Verifying the tool's training-data licensing terms, checking output for recognizable copyrighted elements (logos, characters, named likenesses), and confirming the project's client contract permits AI-generated assets in the deliverable category.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to build a reliable AI-assisted asset generation workflow: knowing which tools to use for which asset types, how to batch generate and curate efficiently, and how to maintain brand consistency across AI-generated outputs
- knowledge of intellectual property considerations for AI-generated visuals used in commercial products: training data provenance, licensing terms by tool, and client contractual requirements
- ability to define a structured asset audit protocol — covering brand fit, technical quality, accessibility, IP / provenance, the review sequence, and severity classification
- knowledge of how to calibrate AI asset generation appropriate for different asset categories: where AI generation saves significant time, and where AI generation creates more rework than it saves

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Build a visual asset generation workflow for a project: define which AI tools are used for which output types (illustrations / icons / mood-board / photography), document prompt templates for each category, and create a curated Figma asset library. | On-the-job activity | Medium |
| Audit a complete set of AI-generated assets prepared for a product launch (20+ assets across categories) against brand, technical, accessibility, and IP criteria. Produce a prioritized audit report and a corrected asset set with all critical issues resolved. | On-the-job activity | High |

### Questions for self-check

- How do you maintain visual consistency in a project when using AI image generation across multiple designers? — Establish shared prompt templates, a style guide for AI outputs (preferred aesthetic, color range, excluded elements), a curated reference set, and a review step before any AI-generated asset enters the design system.
- How do you decide when AI asset generation saves time vs. when it creates more work than it saves? — Track audit + correction time relative to generation time savings. If correcting AI output for a given asset category takes longer than drawing or sourcing the asset manually, AI generation was not the right approach for that category.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define team-wide standards for AI-assisted asset generation: which tools are approved, how outputs are reviewed, what documentation is required, and how quality is maintained at scale
- ability to define AI-generated asset audit standards for a design team — a documented protocol covering audit categories (brand / technical / accessibility / IP), severity thresholds, review cadence, and the decision framework for when to use AI generation vs. manual authoring or stock sourcing
- ability to coach designers on effective prompt craft for visual outputs, output evaluation, and the craft judgment needed to decide when AI is helping and when it is producing mediocrity at scale
- ability to measure the net productivity impact of AI asset generation and audit for a team — and use findings to adjust the team's AI tool strategy

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define AI-assisted asset generation standards for a design team — approved tools, quality criteria, prompt documentation requirements, IP review checklist, and a training module for designers new to AI visual tools. | On-the-job activity | Very High |
| Define AI-generated asset audit standards for a design team — a documented protocol covering all audit categories, severity definitions, required review steps before AI-generated assets enter a design file, and guidelines for when AI generation is and is not recommended by asset category. Train the team and run two audit sessions to calibrate. | On-the-job activity | Very High |

### Questions for self-check

- What does a responsible AI visual asset policy look like for a design team? — It specifies which tools are approved and why, what review is required before AI-generated assets enter deliverables, how IP and licensing are verified, what contexts are off-limits for AI generation (e.g. real people, cultural symbols), and how violations are handled.
- What does a mature AI asset generation and audit practice look like in a design team? — Designers use AI generation for well-constrained asset categories where prompts are refined and reliable. Audit is a fast, structured checklist step rather than a full redraw. Findings from audits feed back into prompt improvement. The team has clear criteria for when AI generation is beneficial and when manual or stock-sourcing work is faster.
