# AI Skills Alignment with LevelUp Skill Matrix

This document maps classic LevelUp design skills to their **same-job AI counterparts** — pairs where the classic skill and the AI skill (or sub-skill) perform the same work, differing only in tool or context. The intent is to help a designer see: *when I do classic X, I can also do AI X — it is the same job, evolved for AI products.*

The mapping is strict. Only direct same-job matches are included. Skills with no precise AI equivalent are intentionally omitted to keep the table useful rather than visually overloaded.

---

## Mapping Table

| Classic Skill | AI Skill or sub-skills | Reason (english) |
|---|---|---|
| **Conversational UX** | 5-1 Conversational Happy-Path Design; 5-2 Conversational Sad-Path Design (includes error states, HITL, graceful refusal, ToC) | Same job — designing dialogue-based interfaces (chatbots, voice assistants). The classic skill covers chatbot flows; the AI sub-skills detail the same work for LLM-based dialogue: intent identification, conversational flow, error states, refusal patterns, and human-in-the-loop handoff. |
| **Design Handoff** *(Design Ops → Design Processes)* | 4-1 Agent-Ready Handoff | Same job — transferring design mockups to development with annotations, documentation, and digital assets. Agent-Ready Handoff performs exactly this work, but generates specs/annotations through AI tools instead of manually. |
| **Heuristics Evaluation** *(UX Design → Design Evaluation)* | 8-3 AI UX Heuristic Evaluation | Same job — applying a checklist of heuristics to evaluate an interface. The AI version adapts the same method to algorithmic interfaces by adding AI-specific heuristics (hallucination, over-reliance, confidence calibration). |
| **Moderative Usability Testing / Unmoderated Tests** *(UX Design → Design Evaluation)* | 8-1 AI Interaction Usability Testing | Same job — standard usability test with users to surface interaction problems. The AI version is the same method adapted to AI-driven features (handoff, refusal, varied outputs). |
| **Work with UX Debt** *(Design Ops → Design Processes)* | 2-7 AI UX Debt Measurement | Same job — advocate for, track, and manage accumulated UX debt (postponed UX improvements). The AI version applies systematic metrics (e.g., Edit Distance) to the same debt-tracking process. |
| **Service map / blueprint** *(UX Design → Experience Mapping)* | 9-1 AI Service Blueprinting | Same job — creating service blueprints that show the relationships between people, props, and processes around customer touchpoints. AI Service Blueprinting does exactly the same, but includes AI actors alongside humans and systems. |
| **Business Value Identification** *(User Research / Design Research)* | 9-5 AI Business Case & ROI Strategy | Same job — identifying zones of business growth via Business Model Canvas, Value Proposition Canvas, Business Value Canvas, and market research. The AI sub-skill covers the full business-value lifecycle: upfront discovery (impact mapping, business case development, value proposition design) through post-implementation ROI measurement. |
| **Design Information Architecture** | 3-4 AI Information Architecture | Same job — organizing and structuring information for usability and findability through taxonomies, labels, and hierarchies. The AI version applies the same discipline to AI retrieval systems (RAG knowledge bases, agent memory schemas) — same artifact (taxonomy/IA), different consumer (retrieval system instead of human navigation). |
| **Inclusive Design** *(Design Foundations — including the "responsible AI considerations" explicitly listed in the classic description)* | 6-1 Algorithmic Bias Analysis | Same job — ensuring equity, accessibility, and absence of bias for diverse user groups. The classic description directly includes "responsible AI considerations"; the AI sub-skill performs exactly this work — identifying biased AI outputs (Novice/Intermediate) through systemic auditing at scale (Expert), all within one consolidated skill. |
| **UX/UI design tools mastery** *(Design Foundations)* | 2-1 AI-Generated Assets | Same job — design tool mastery (tool awareness, selection criteria, quality judgment). The AI version applies the same discipline to AI-native asset-generation tools (Figma AI, Midjourney, Adobe Firefly, DALL-E). |
| **UX Flow Prototyping** *(UX Design)* | 2-4 AI Behavioral Prototyping | Same job — building a preliminary, testable model before full development. UX Flow Prototyping captures a deterministic user flow; AI Behavioral Prototyping captures conditional logic, state transitions, and decision trees of an AI feature — both produce a validation artifact for interface behavior prior to code. |
| **AI in Design** *(Design Ops — classic skill literally defined as "use of AI in design")* | Skill 2: AI-Augmented Production (full skill) | This is literally the same discipline. The classic "AI in Design" is defined as "use of AI technology and techniques in the field of design." Skill 2 (AI-Augmented Production) details this practice through concrete sub-skills (AI Design Tools Mastery, AI-Generated UI Audit, Design System AI Automation, AI UX Debt Measurement, etc.). |
| **Design System Foundations** + **Design System Strategy** *(Visual Design)* | 2-5 Design System AI Automation | Same job — creating, maintaining, and scaling a design system. AI Automation does the same work with tokens, components, and documentation, but automated through AI. |
| **Integration with Development Processes** *(Design Ops)* | Skill 4: AI Design-to-Code Delivery (full skill) | Same job — shipping design as code through the SDLC. Skill 4 covers the artifact-flow + delivery-pipeline practice; its 4 sub-skills (Agent-Ready Handoff, AI User Stories & AC, Agent-Driven Design, AI-Augmented CI/CD Workflow) cover the full design → code → production loop. Clean full-skill match. |
| **Current State Experience Evaluation** *(Design Research)* | Skill 8: AI Experience Evaluation (full skill) | Same job — collecting data and insights about user experience through a set of evaluation methods. The classic CSE uses heuristic evaluation, audit, journey/service mapping, benchmarks; Skill 8 is the same toolkit (usability testing, heuristic eval, edge cases, error impact, synthetic personas, trust measurement, continuous evaluation, ML-UX metric alignment), adapted to AI-driven experiences. All 6 sub-skills of Skill 8 are evaluation methods. |
| **HCI AI** *(User Research → Domain Research — classic skill explicitly marked "we need to remove it with our AI skills")* | Skills 1–9 (full AI matrix) | The classic source directly states this skill is to be replaced by the AI skills. HCI AI is a general skill of "applying HCI principles to AI systems" — fully covered by the AI matrix, which details this discipline across 9 macro-skills. |

---

## Notes on Strictness

The mapping deliberately excludes:

- **Evolution / coverage relationships** (e.g., UX Writing → AI Prompt Engineering): these are related, but the *job* differs — UX Writing produces copy for human readers, Prompt Engineering produces instructions for an AI tool. Different audience, different deliverable.
- **Adjacent or aspirational pairings** (e.g., AI-Value Prioritization mapped to UX Strategy): not same-job, only same-area.
- **AI-native skills with no classic equivalent** (e.g., most of Skill 7 AI Feedback Loop Design, AI Trust UX Patterns sub-skills like Confidence Calibration, Defensive AI Design): these have no classic counterpart that performs the same job.

If a designer reading this table sees their classic skill listed, they can be confident the AI counterpart is performing the same kind of work. If their classic skill is not listed, it means no AI skill in the current matrix performs the same job — either the classic skill remains unchanged in AI contexts (e.g., User Definition, Qualitative Methods, soft skills) or the AI matrix has not yet introduced an equivalent practice.

---

## Structural Changes Following This Alignment (2026-05-11)

After this mapping was finalized, four AI sub-skill changes were applied to reduce naming distance and excess granularity:

- **Renamed** `2-1 AI-Assisted Visual Design` → `2-1 AI Design Tools Mastery` — name now mirrors classic *UX/UI Design Tools Mastery*; the work is the same craft (tool selection, fluency, quality judgment) applied to AI-native tools.
- **Renamed** `3-7 RAG Knowledge Taxonomy` → `3-7 AI Information Architecture` — removed ML jargon (RAG); the work is information architecture for an AI retrieval consumer, not a separate discipline. *(Subsequently renumbered to 3-3 in the 2026-05-15 Skill 3 consolidation — former 3-3 AI Semantic Frameworks merged into this sub-skill; consolidated card now lives at [3-4 AI Information Architecture](../../_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md).)*
- **Merged** `6-8 Systemic Bias Auditing` into `6-1 Algorithmic Bias Analysis` (absorbed as Expert level) — same skill at two proficiency depths, not two separate competencies.
- **Merged** `9-2 AI Business Impact Mapping` + `9-3 AI Business Case Development` + `9-9 AI Value Proposition Design` → `9-5 AI Business Case & ROI Strategy` — one skill covering all three Canvas-style upfront discovery artifacts, matching how the classic *Business Value Identification* is scoped as a single skill that uses multiple canvases.
