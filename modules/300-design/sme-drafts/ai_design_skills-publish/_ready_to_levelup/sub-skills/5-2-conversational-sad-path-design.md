# Conversational Sad-Path Design

**Parent skill:** [Conversational Design](../skills/5-conversational-design.md)
**Entry level:** Awareness

## Description

Designing the **sad-path conversational moments** — error states, graceful refusal, Human-in-the-Loop (HITL) escalation, and Transfer of Control (ToC) between AI and human or between AI and specialist-AI. All four areas share the same job (designing handoff and recovery), the same primary tool (copy library + state machine + escalation flow), and the same use case (failure or handoff moments in a conversation).

**Consolidation history (2026-05-13):** This sub-skill consolidates four former sub-skills that all shared the same sad-path conversational work: former 5-3 AI Error State Design + 5-4 AI Graceful Refusal Design + 5-6 Human-in-the-Loop (HITL) Design + 5-7 AI Transfer of Control (ToC). Happy-path conversational construction lives in [5-1 Conversational Happy-Path Design](5-1-conversational-happy-path-design.md). Old cards preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/).

**Rename history (2026-05-15):** Renamed from "Conversational Error & HITL Design" to "Conversational Sad-Path Design" to accurately reflect the four-pattern scope (error states · graceful refusal · HITL escalation · Transfer of Control) instead of highlighting only two patterns in the name. Forms a clean symmetric pair with 5-1 Conversational Happy-Path Design. Card content unchanged. Pre-rename snapshot at [`40_Archive/sub-skills-archives/20260515-skill-5-naming-alignment/`](../../../40_Archive/sub-skills-archives/20260515-skill-5-naming-alignment/).

**Note on HITL terminology:** This sub-skill covers **runtime HITL** — humans taking over a live conversation when AI cannot continue (escalation to a human agent or specialist-AI). Distinct from **training-time HITL** covered in [7-3 HITL Interface Design](7-3-hitl-interface-design.md), where humans rate or annotate outputs offline to improve the model.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of main categories of AI conversational error: low-confidence match, no intent match (out-of-scope), system/API failure, missing required information
- ability to recognize **poor error state design**: generic "I didn't understand that", repeated failures with no escalation, errors that blame the user
- knowledge of the difference between **graceful refusal** (AI politely declines for safety / scope / policy reasons) and **error** (system failed technically)
- knowledge of **HITL checkpoint** vs. **fallback**: HITL is intentional routing through human review; fallback is recovery from AI failure
- knowledge of **Transfer of Control (ToC)**: moment a conversation moves from AI to human agent (or specialist-AI, or back); includes context-passing, wait management, agent context
- ability to describe what information a human agent needs at handoff to continue without asking the user to repeat themselves

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Collect 3 chatbot error responses from real products; rate each on clarity, tone, recovery path | On-the-job activity | Very Low |
| Find a chatbot that escalates to human; document the handoff: what triggers it, what user sees, wait time, whether agent has context | On-the-job activity | Very Low |
| Rewrite a generic chatbot error ("Sorry, I didn't understand") into 3 variants: out-of-scope, technical failure, missing info | On-the-job activity | Low |

### Questions for self-check

- Why should AI error messages avoid the word "understand"? — Implies the user was unclear, shifts blame. AI's failure to match an intent is a system limitation, not a user communication failure.
- What is a looping error state? — Same failure repeats with no new path. Users experience as trapped — cannot complete goal, cannot exit. Trust drops sharply after 2 repeats.
- Why does context loss at handoff damage trust disproportionately? — Users who escalate are already frustrated. Repeating to human agent signals the AI interaction was wasted. Trust rarely recovers from this sequence.
- What's a warm vs cold handoff? — Warm: context + conversation summary + relevant data transferred to agent before/during transition; agent continues without user repeating. Cold: user just routed to human; agent starts from scratch.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to design a **complete error state set**: no-match, low-confidence, missing slot, out-of-scope, technical failure
- ability to write **error copy** that is specific, brand-aligned, offers concrete next step — not generic retry
- ability to write **graceful refusal copy**: ≥10 patterns categorized by trigger (PII / legal / safety / capability limit / quota); each includes "why" explanation + next-step
- ability to design **HITL escalation affordance**: trigger condition, button copy, confirmation state, wait time communication
- ability to design **AI-to-human handoff flow**: trigger, user-facing message, wait state, context summary spec, agent opening message
- ability to design **handoff context summary**: what AI captures (conversation history, intents, entities, sentiment, actions taken)
- ability to design the **reverse direction**: AI re-entry after human resolved part of issue

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a complete error state library for one chatbot: 5 error types with copy, behaviour, recovery, escalation threshold | On-the-job activity | Medium |
| Author a graceful refusal copy library: ≥10 patterns categorized by trigger (PII, legal, safety, capability limit) with rationale + next-step | On-the-job activity | Medium |
| Design full ToC flow for an insurance claims chatbot: trigger conditions, user-facing handoff message, context summary, queue wait UX, agent opening | On-the-job activity | Medium |
| Map escalation logic for billing chatbot: at what point (errors, error type, user signal) conversation routes to human | On-the-job activity | Medium |

### Questions for self-check

- Low-confidence response vs no-match error? — Low-confidence: AI has probable interpretation but uncertain; design surfaces uncertainty + asks confirmation. No-match: no plausible interpretation; design redirects, doesn't guess.
- What should user-facing handoff message contain? — Acknowledgment that AI cannot fully help, confirmation human agent connecting, honest wait time estimate, expectation framing. NOT: minimizing apologies, vague reassurances, technical explanations.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design **multi-layer error handling architecture**: detection, classification, response selection, escalation routing, logging for post-analysis
- ability to write error state specs engineering can implement as conditional logic — trigger conditions as system state parameters, not natural language
- ability to analyze error logs from live AI to identify high-frequency failure patterns and produce design improvements
- ability to design **multi-direction ToC system**: AI-to-human, human-to-AI, AI-to-specialist-AI — with context preservation, role clarity, user continuity
- ability to design **ToC trigger logic as configurable system** — parameters tunable post-launch, not hardcoded
- ability to design **agent desktop experience** at handoff alongside user-facing — context format, conversation history display, action options, hand-back protocol
- ability to instrument and measure **ToC quality**: handoff frequency, context completeness, agent pickup time, post-handoff satisfaction, re-escalation rate

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design the error handling architecture for a multi-intent AI assistant — decision tree from error detection to resolution, confidence thresholds, retry limits, escalation paths | On-the-job activity | High |
| Design a multi-direction ToC system for enterprise AI assistant (HR + IT + Facilities queries) — AI↔human↔specialist-AI handoffs with context preservation across all transitions | On-the-job activity | High |
| Design the human agent desktop view at handoff: layout, context summary format, conversation history, action options (resolve / hand back / escalate), hand-back protocol | On-the-job activity | High |
| Define ToC quality metrics framework: KPIs, what each measures, how each collected | On-the-job activity | Medium |

### Questions for self-check

- How do you design ToC trigger logic to avoid under-escalation AND over-escalation? — Calibrate against real data: which failure types actually required human, at what point in conversation? Specify parameters as configurable thresholds, not hardcoded rules; tunable post-launch.
- Design decisions affecting agent's ability to continue after handoff? — Quality of context summary, recency of conversation history, clarity of what AI already tried, user emotional state, recommended next step. Handoff experience design extends into agent tooling, not just user interface.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define **error state design standards** for a conversational AI platform: error taxonomy, copy tone guidelines, escalation policy, confidence threshold defaults, quality review criteria
- ability to define **ToC design standards** for a platform: trigger taxonomy, context schema, agent desktop requirements, user communication guidelines, quality measurement framework
- ability to establish **error monitoring and triage processes** connecting design, engineering, operations
- ability to advise leadership on **business implications of ToC**: handoff frequency cost trade-offs, SLA implications of queue design, regulatory requirements for human oversight
- ability to lead **post-incident design reviews** for error state failures with significant user impact

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define error state design standard for a conversational AI product suite | On-the-job activity | Very High |
| Define organization-wide ToC design standard: trigger taxonomy, context schema, user communication guidelines per handoff type, agent desktop requirements, quality KPIs, governance | On-the-job activity | Very High |
| Lead ToC design for regulated conversational AI product (healthcare triage, financial advice, legal intake): complete spec including compliance checkpoints, audit trail, escalation policy | On-the-job activity | Very High |
| Establish ongoing error triage process: how logs sampled and reviewed, who owns each error class, SLA for design changes | On-the-job activity | High |
