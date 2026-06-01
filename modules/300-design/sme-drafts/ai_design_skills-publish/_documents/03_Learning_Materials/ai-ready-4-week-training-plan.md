# AI-Ready Designer — 4-Week Training Plan

> A **self-paced learning roadmap** to reach AI-Ready baseline. This plan does **not** contain the training materials themselves — designers source materials through deep research, the EPAM LevelUp portal, and the on-location AI SDLC bootcamps. Self-check questions and hands-on tasks live inside the linked sub-skill cards.
>
> What this document provides: **what** to learn, **in what order**, **which skills to anchor each week**, and **what artifact** to produce by the end of each week as proof of progress.

---

## Learning Logic

The plan progresses from **classic projects** (where AI augments the designer's own workflow) to **AI-native products** (where AI is part of what the user interacts with). This sequence reflects two realities:

1. Most current EPAM projects are classic — designers benefit immediately from AI tooling in their own delivery.
2. AI-product design requires extra mental models (probabilistic behaviour, hallucination, trust signaling) that build on top of AI literacy, not in parallel.

| Week       | Focus                                                                                               | SDLC Context                                |
| ---------- | --------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| **Week 1** | Foundations: AI literacy + disclosure (Skill 1 mandatory)                                           | Universal — all project types               |
| **Week 2** | AI for the designer's own workflow on **classic projects** (Skills 2, 3, 4 optional at entry level) | Classic Feature Development + Modernization |
| **Week 3** | Theory of AI-as-product: how AI behaves, conversational and trust patterns                          | Feature Development with AI features        |
| **Week 4** | Integration: first steps on a real AI-touched project                                               | Pre-sales, Discovery, or Development phase  |

---

## Week 1 — AI Foundations (Skill 1, Mandatory)

**Goal:** Understand what AI is, where it can fail, and how to disclose its presence in a UI responsibly. This is the AI-Ready non-negotiable.

**Sub-skills to study:**
- [1-1 AI Feasibility Assessment](../../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md) — LLM vs predictive vs rule-based; where AI sits in a product
- [6-1 AI Trust UI Patterns](../../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md) — trust signals, disclosure labels, confidence UI, watermarks, AI Act / GDPR baseline
- [6-2 AI Risk & Compliance Audit](../../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md) — recognize where AI can harm users; spot bias and hallucination patterns

**Deep-research keywords:**
`AI capability spectrum`, `LLM vs predictive ML`, `hallucination examples in production`, `algorithmic harm taxonomy`, `EU AI Act disclosure requirements`, `AI labelling patterns Material Design`, `Apple HIG AI guidelines`

**Hands-on tasks (full descriptions inside the cards):**
- 1-1 Novice/Intermediate practical tasks
- 6-3 Novice practical task: review an AI product, list three biased or risky outputs and explain who is disadvantaged
- 6-1 Novice practical task: audit one existing screen, add disclosure annotations

**End-of-week artifact:** A 1-page risk and disclosure review of an AI feature (real product or your current account). Format: 3 bias risks identified · 3 disclosure patterns proposed · 1 sentence on regulatory baseline.

**Self-check:** Use the "Questions for self-check" section inside each sub-skill card (Novice + Intermediate tiers).

---

## Week 2 — AI on Classic Projects (Skills 2, 3, 4 Optional)

**Goal:** Use AI to accelerate the designer's own workflow on **classic (non-AI) projects**. AI is a tool inside Figma and the design process; the end product does not contain AI.

**Sub-skills to study:**
- [2-1 AI-Generated Assets](../../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md) — Figma AI, Midjourney, Firefly, AI plugins for asset generation in daily work; *Awareness level* — recognize brand-mismatch, IP risk, accessibility failures in AI-generated assets
- [3-1 AI Prompt Engineering](../../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md) — writing prompts for design and content tasks
- [4-1 Agent-Ready Handoff](../../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md) — generating specs and annotations with AI tools
- [4-1 Agent-Ready Handoff](../../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md) — *Awareness level* — write basic specs that downstream AI coding tools can consume

**Deep-research keywords:**
`Figma AI features 2026`, `Midjourney for UI mood boards`, `prompt patterns for designers`, `prompt engineering few-shot examples`, `Cursor for designers handoff`, `machine-readable design specs SPEC.md`, `AI design audit checklist hallucination`

**Hands-on tasks:**
- 2-1 Novice/Intermediate tasks: generate concept images and Figma AI rename audit
- 3-1 Novice/Intermediate tasks: write 5 production prompts with a documented prompt log
- 4-1 Novice/Awareness tasks: generate handoff annotations with an AI tool and review for accuracy; write a basic SPEC.md describing one component for an AI coding tool

**End-of-week artifact:** A Figma file with: (a) at least 3 AI-generated assets correctly evaluated and edited, (b) a documented prompt log, (c) a `SPEC.md` for one handed-off component. Bonus: a brief audit note where AI output failed and what you fixed.

**Self-check:** Use the "Questions for self-check" sections inside each card.

> **Important:** through Week 2 you are not designing AI features. You are using AI as a power tool inside your existing classic project work. This is the most common AI use case at EPAM in 2026 and the fastest source of value.

---

## Week 3 — AI as Part of the Product (Theory + Awareness)

**Goal:** Build the mental models needed to design **products that include AI**. Up to now AI was your tool; from now on AI may be part of what the user sees and interacts with. This shifts what you have to think about — probabilistic outputs, conversational turn-taking, trust signaling.

**Sub-skills to study:**
- [5-1 Conversational Happy-Path Design](../../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md) — *Awareness* — intent mapping + flow design for LLM-based dialogue (covers former 5-1/5-2/5-5)
- [5-2 Conversational Sad-Path Design](../../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md) — *Awareness* — how AI fails, how to design for it, and when to hand control back to the user (covers former 5-3/5-4/5-6/5-7)
- [6-1 AI Trust UI Patterns](../../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md) — *Awareness* — patterns for clear labeling at the component level
- [6-2 AI Risk & Compliance Audit](../../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md) — *Awareness* — how bias appears in AI outputs (extends Week 1's risk mapping)

**Deep-research keywords:**
`PAIR design guidelines Google`, `IBM Design for AI`, `Microsoft Responsible AI Standards`, `Conversational UX patterns chatbot 2026`, `Human-in-the-loop design`, `LLM hallucination UX patterns`, `confidence indicator UI`, `Apple AI guidelines`, `agentic systems UX overview`

**Hands-on tasks:**
- 5-1 Novice task: pick an AI feature you use; map 5 intents users have when interacting with it
- 5-3 Novice task: catalogue 5 ways the AI feature fails and propose UX recovery for each
- 6-2 Novice task: audit one AI feature's disclosure labels against EU AI Act baseline

**End-of-week artifact:** A "Designing for AI in a product" brief — 2 pages — covering intent map, error catalogue, and disclosure audit for one AI feature (real or sandboxed). Note where you would escalate to an AI Practitioner.

**Self-check:** Use the "Questions for self-check" inside each card. If you cannot answer Novice-tier questions confidently, do not advance.

> **Important:** Week 3 is **theory + recognition**, not feature delivery. You are learning to *read* AI-as-product. Owning AI feature design is the AI Practitioner level — a separate 6-9 month track.

---

## Week 4 — Integration on a Real Project

**Goal:** Apply Weeks 1-3 inside a real engagement. The goal of Week 4 is not to learn new concepts but to use what you already learned in your own project context.

**Activities:**

1. **Project audit (1 day).** Take your current account. Map: is there AI in the product? In the dev workflow? In the design tooling? Use the [SDLC view](#sdlc-quick-view) below to identify which skills you will actually use.
2. **AI-Ready checklist for the project (1 day).** Run the checklist from Week 1 (risk + disclosure) against your project's AI surface. Document gaps.
3. **Tool selection for your role (1 day).** Use [ai-toolset-by-designer-profile.md](../04_Playbooks/ai-toolset-by-designer-profile.md) to identify the AI tools relevant to your project type. Set up access. Run one real task end-to-end with at least one AI tool.
4. **Pair with an AI Practitioner mentor (1-2 days).** Shadow one handoff, one prompt log review, or one heuristic evaluation. Bring questions; do not produce deliverables alone.
5. **Final self-assessment (½ day).** Review the AI-Ready Mandatory + Optional sub-skill list in [ai-profiles.md § AI-Ready](../02_Profiles/ai-augmented-designer-profiles.md#1-ai-ready-second-designer). For each, decide: confident · partial · gap. Submit to your manager for AI-Ready badge confirmation.

**End-of-week artifact:** AI-Ready compliance review for your current project — what AI is present, what risks exist, what you can already handle vs what needs Practitioner support. One page.

**Final checkpoint:** Manager / Resource Manager review against the AI-Ready Mandatory criteria (Skill 1: 1-1 + Skill 6: 6-1, 6-2). Optional sub-skills count toward "AI-Ready+" status but are not blocking.

---

## SDLC Quick View

Which skills activate at which project phase. Adapted from the historical SDLC-skill mapping for the 2026 AI-Ready scope.

| Phase | Classic Project | AI-Native Product Project |
|---|---|---|
| **Pre-sales / Discovery** | Skill 1 (risk awareness for AI use proposal) | + Skill 5 awareness (if conversational), Skill 6 awareness |
| **Research / Analysis** | Skill 1, Skill 2 (AI for synthesis) | + Skill 8 awareness (evaluate AI behaviour patterns) |
| **Concept / Design** | Skill 2 (AI tooling), Skill 3 (prompts) | + Skill 5, Skill 6 (designing for AI behaviour) |
| **Handoff / Dev integration** | Skill 4 awareness (4-1 specs for AI dev tools) | + Skill 4 deeper, plus Skill 7 awareness (feedback UI) |
| **Testing / Validation** | Skill 1 (review for risk before launch) | + Skill 6 awareness, Skill 8 (heuristic eval) — note: Practitioner-led |
| **Post-release** | n/a | + Skill 7 awareness (feedback signals) — Practitioner-led |

**Reading the table:** AI-Ready designer participates in every column; Practitioner leads the AI-feature columns on the right.

---

## Progress Tracking

| Week | Anchor Skills | End-of-week artifact | Mandatory? |
|---|---|---|:---:|
| 1 | Skill 1 (1-1) + Skill 6 (6-1, 6-2) | Risk + disclosure 1-pager | ✓ |
| 2 | Skills 2, 3, 4 (entry level) | Figma file + prompt log + SPEC.md | optional |
| 3 | Skills 5, 6 (awareness) | "Designing for AI" brief | optional |
| 4 | Integration | Project AI-Ready compliance review | — |

**AI-Ready badge requirement:** Week 1 artifact + manager confirmation against Skill 1 self-check questions.
**AI-Ready+ (optional):** All four weeks completed with artifacts.

---

## After This Plan

- A designer ready to grow toward **AI Practitioner** continues with Skills 2, 3, 4 at full depth, then takes on Skills 5, 6, 7, 8 sub-skills on a real AI feature project. Timeline: 6–9 months on-the-job, with mentorship from an existing Practitioner or Team Lead.
- A designer staying at **AI-Ready** refreshes Week 1 sub-skills annually as regulations and disclosure patterns evolve.
- For broader on-the-job practice with the agile team (BA, dev, PM), see the on-location **AI SDLC bootcamps** — a complementary format that this self-paced plan does not duplicate.

---

## Related Documents

- [ai-profiles.md](../02_Profiles/ai-augmented-designer-profiles.md) — full profile definitions and proficiency matrix
- [ai-skills-alignment-with-levelup-skill-matrix.md](ai-skills-alignment-with-levelup-skill-matrix.md) — same-job mapping to classic LevelUp skills
- [ai-toolset-by-designer-profile.md](../04_Playbooks/ai-toolset-by-designer-profile.md) — which AI tools fit each profile and project type
- [ai-augmented-designers-capability-overview.md](../05_Sales/ai-augmented-designers-capability-overview.md) — what we tell clients about AI-Ready
