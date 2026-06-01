# Conversational Happy-Path Design

**Parent skill:** [Conversational Design](../skills/5-conversational-design.md)
**Entry level:** Awareness

## Description

Designing the **happy-path conversational moments** for AI assistants, copilots, and chatbots: identifying user intents, mapping multi-turn dialogue flows, handling latency / streaming / progress UX, and crafting cold-start onboarding. These areas share the same job (flow design), the same primary tool (intent inventory + state diagram + flowchart), and the same use case (building the main conversation).

**Consolidation history (2026-05-13):** This sub-skill consolidates three former sub-skills that all shared the same conversational-construction work: former 5-1 AI Intent Mapping + 5-2 AI Conversational Flow + 5-5 AI Latency & Progress UX. Sad-path work (errors, refusal, HITL escalation, Transfer of Control) lives in [5-2 Conversational Sad-Path Design](5-2-conversational-sad-path-design.md) — separate use case. Old cards preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/).

**Rename history (2026-05-15):** Renamed from "Conversational AI Flow Design" to "Conversational Happy-Path Design" to match what the card already describes internally and to form a clean symmetric pair with 5-2 Conversational Sad-Path Design. Card content unchanged. Pre-rename snapshot at [`40_Archive/sub-skills-archives/20260515-skill-5-naming-alignment/`](../../../40_Archive/sub-skills-archives/20260515-skill-5-naming-alignment/).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what an **intent** is: a discrete user goal that can be expressed in natural language — distinct from the words the user uses
- ability to recognize the difference between an intent and an utterance ("I want to cancel my subscription" = intent; "how do I get rid of this?" = different utterance, same intent)
- knowledge of intent hierarchies: high-level intents contain child intents
- knowledge of what a **conversational turn** is and how multi-turn dialogue differs from single-prompt interaction
- ability to recognize structural elements of dialogue flow: opening, clarification, confirmation, response, error, closing
- knowledge of why **context persistence** matters: what happens when AI "forgets" what was said two turns earlier
- knowledge of why **latency UX** matters: showing progress, managing expectations, keeping user engaged during AI processing delays
- knowledge of what **cold-start design** is: the moment a user first encounters the AI; first turn, onboarding flow, expectation-setting

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Take 20 customer support messages and group them by intent — name each intent group with verb + noun label ("track order", "reset password") | On-the-job activity | Very Low |
| Transcribe a short chatbot conversation and label each message with dialogue function (greeting, clarification, response, confirmation, error, close) | On-the-job activity | Very Low |
| Identify latency UX patterns in 3 AI products (streaming text, progress indicators, skeleton states). Rate each for clarity | On-the-job activity | Low |

### Questions for self-check

- What is intent vs. entity in conversational AI? — Intent = the goal (what the user wants to do); entity = a variable within that intent the system must act on. "Cancel my subscription for next month": intent = cancel subscription, entity = next month.
- Why does turn count matter for conversational UX? — Each additional turn adds cognitive load and time cost. Well-designed flows complete tasks in minimum turns required.
- What's the difference between a guided dialogue and an open dialogue? — Guided: AI leads the conversation toward a specific outcome (slot-filling). Open: user can go anywhere; AI assembles needed info. Guided is more predictable; open feels more natural.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to conduct a **full intent discovery** for a defined product scope: analyze user research, support logs, task flows; extract and name the intent set
- ability to distinguish primary intents, sub-intents, and contextual intents
- ability to identify **intent gaps** — user goals the AI cannot handle — and document them as unresolved coverage
- ability to produce an **intent inventory** document a dev team can use to configure an AI system (≥40 intents from real source)
- ability to design a complete multi-turn dialogue flow for a single user task — happy path + at least two branch paths
- ability to design **clarification requests** that are specific ("Did you mean cancel your booking, or change it?") not generic ("I didn't understand")
- ability to design **cold-start / onboarding** conversational design: first turn, capability disclosure, expectation framing
- ability to design **latency UX**: streaming text, progress indicators, "thinking" states, timeout handling

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Analyze 50 support tickets and produce an intent inventory: intent name, example utterances, frequency, current coverage status | On-the-job activity | Medium |
| Design a full happy-path conversational flow for one user task — include flow diagram + sample dialogue script | On-the-job activity | Medium |
| Design the cold-start onboarding for an AI assistant: first-turn message, capability framing, expectation setting | On-the-job activity | Medium |
| Design latency UX for AI generation: streaming pattern + 3 progress states + timeout fallback | On-the-job activity | Low |

### Questions for self-check

- How do you distinguish high-frequency low-stakes from low-frequency high-stakes intents? — Frequency and stakes are separate dimensions. High-freq low-stakes ("check balance") benefits from smooth automation. Low-freq high-stakes ("report fraud") may require human escalation even if it rarely occurs. Both need explicit design.
- What is intent bleed? — Ambiguous utterance maps to wrong intent. "Cancel" could mean cancel booking, subscription, or in-progress action. Designing for intent bleed requires disambiguation prompts and confidence thresholds.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to independently design a complete **intent architecture** for a multi-feature AI product: tiered taxonomy, entity schema, confidence thresholds, disambiguation logic, fallback routing
- ability to design **multi-turn flows for complex tasks** with topic shifts, back-references, user corrections, conditional branches
- ability to design **context carry-over logic**: which entities and decisions the AI retains across turns; when they reset
- ability to run **intent validation** with real users — testing whether designed intent set covers natural expressions
- ability to define **training data requirements** from intent map: utterance count per intent, paraphrase variety, edge cases
- ability to test conversational flows (Wizard of Oz, prototype) to expose flow failures and context loss points
- ability to design **streaming and latency UX** at sophistication level — interruption handling, partial-result display, accuracy vs latency trade-off

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design full intent architecture for an AI customer support agent — tiered taxonomy, entity requirements per intent, confidence thresholds, escalation triggers | On-the-job activity | High |
| Design a multi-intent conversational flow that handles topic switches, user corrections, and review-of-earlier-decisions | On-the-job activity | High |
| Specify the **context state model** for a multi-turn booking flow: every piece tracked, when set, when cleared, what happens when user modifies confirmed value | On-the-job activity | High |
| Run a Wizard of Oz usability test on a conversational flow with 5 users; produce findings | On-the-job activity | Medium |

### Questions for self-check

- How do you design for user corrections mid-flow without breaking conversation? — System must accept correction at any point, update relevant state, confirm update, continue from right place. Requires distinguishing "confirmed" from "pending" values; recognizing correction utterances as distinct intent.
- When does a branching flow become too complex to maintain? — When states and transitions exceed what a team can reason about. Signs: flow diagrams requiring scrolling, inconsistent dialogue scripts across branches, no one understands the full flow. Solution: modularize into reusable dialogue modules.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to set **conversational flow design standards** for a team/platform: documentation format, naming conventions, sample dialogue requirements, handoff criteria
- ability to design **flow governance**: review process, versioning, deprecation
- ability to define **intent governance**: naming conventions, ownership, versioning, deprecation, quality review
- ability to lead dialogue design for novel / high-stakes conversational AI products
- ability to evaluate the **business impact of intent coverage gaps** at scale — escalation rate, drop-off, operational load

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define a conversational flow design standard for a product team — diagram format, sample dialogue coverage, state documentation requirements, review checklist | On-the-job activity | Very High |
| Lead conversational design for a high-stakes AI assistant (HR policy advisor, legal intake, clinical triage) — full flow architecture with documented decisions, risk flags, escalation criteria | On-the-job activity | Very High |
| Define an intent governance framework for a multi-product platform — naming, ownership, versioning, deprecation, review | On-the-job activity | Very High |
