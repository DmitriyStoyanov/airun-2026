# AI Safety & Defensive Design

**Parent skill:** [AI Trust UX Patterns](../skills/6-ai-trust-ux-patterns.md)
**Entry level:** Applied

## Description

Designing fallbacks, error recovery paths, graceful degradation, and HITL (Human-in-the-Loop) escalation for AI features. Defensive AI Design protects users when an AI system produces a low-confidence output, fails, or hits an edge case — through clear failure communication, escalation to a human where stakes require it, and a recoverable state rather than silent failure.

**Distinct from Skill 5 (Conversational Design) fallback patterns:** Skill 5 handles conversational fallbacks within a chat flow (the AI didn't understand the user's question — what does the assistant say?). This sub-skill (6-2) handles **safety-grade fallbacks** at the AI behavior layer (the AI cannot safely produce output OR the model has failed — what does the product do to protect the user?). The two patterns coexist on the same conversational interface but address different failure modes.

**Consolidation history (2026-05-12):** This sub-skill continues former [6-6 Defensive AI Design](../../../40_Archive/sub-skills-archives/2026-05-12-skill-6-consolidation/6-6-defensive-ai-design.md) under new naming. Renumbered from 6-6 to 6-2 as part of Skill 6 consolidation (8 → 3 sub-skills). Scope unchanged; "AI Safety &" prefix added to make safety-vs-conversational distinction explicit.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of why AI systems fail silently and what "graceful degradation" means in the context of AI features
- ability to identify the difference between a soft failure (AI output is uncertain or low quality) and a hard failure (AI system is unavailable or returns an error)
- ability to recognize where a human-in-the-loop checkpoint would reduce risk in an AI-driven workflow
- knowledge of what escalation paths are: the routes through which a system moves from AI handling to human handling when confidence or stakes require it
- knowledge of how confidence signals (from sub-skill 6-1 Trust UI Patterns) tie into defensive design — low confidence is often the trigger for a fallback or escalation

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Map the failure states of one AI feature you use at work. List: what happens when the AI has low confidence, what happens when it returns an error, and whether the current UI communicates these states differently or treats them the same | On-the-job activity | Very Low |
| Find two examples of AI products that handle failures poorly — no fallback message, silent errors, or user left with no path forward. Describe what a better defensive design would look like for each | On-the-job activity | Very Low |

### Questions for self-check

- What is a fallback in the context of AI design and why is it necessary? — A fallback is the experience the user receives when the AI cannot produce a reliable output. It is necessary because AI systems fail probabilistically — they cannot guarantee correct output in every case. A well-designed fallback maintains user trust by being honest about the failure, preserving the user's work, and offering a path forward without losing context.
- What is the difference between a HITL checkpoint and a fallback? — A fallback is a recovery path triggered when the AI fails or is unavailable. A HITL checkpoint is a deliberate design decision to route AI outputs through human review before they affect the user — regardless of whether the AI has failed. HITL is a governance mechanism; fallback is a failure-recovery mechanism.
- How does this sub-skill relate to confidence calibration UX (part of sub-skill 6-1)? — Confidence calibration communicates uncertainty to the user (trust UI); defensive design uses that signal to decide *what the system does* (escalate, fall back, or proceed). They are paired but distinct: confidence UI is the indicator; defensive design is the response.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to design error and low-confidence states for AI components in Figma: distinct visual treatment for "uncertain output" vs. "unavailable" vs. "failed"
- ability to write user-facing copy for AI failure states that is honest, non-technical, and gives the user a clear next step
- ability to add a simple escalation affordance to an AI feature: a "request human review" button with a defined flow for what happens after the user clicks it
- knowledge of which AI output types in your product are high-stakes enough to require a HITL checkpoint vs. which can proceed without human review

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design three failure state screens for one AI feature: (1) low confidence output, (2) system unavailable, (3) AI declined to answer (e.g. out-of-scope or safety refusal). For each, write the UI copy, define the user's next action, and annotate Figma with the triggering condition | On-the-job activity | Medium |
| Add a HITL escalation affordance to an existing AI feature screen. Define: the trigger condition for showing the escalation option, the copy on the escalation button, the confirmation state after the user requests review, and the expected wait time communication | On-the-job activity | Low |

### Questions for self-check

- How do you write honest failure copy for an AI feature without alarming users unnecessarily? — Be specific about what happened without technical detail: "We couldn't find a confident answer for this" rather than "Model inference failed." Preserve agency: tell the user what they can do next (try again, rephrase, request human review). Avoid apologies that imply the AI is unreliable generally — frame each failure as a specific limitation on this query.
- What distinguishes a well-designed low-confidence state from a standard empty state? — A low-confidence state must communicate that the AI produced a result but it is uncertain — not that nothing was returned. It should show what the AI's best answer is, signal the uncertainty visually (reduced confidence indicator from sub-skill 6-1), and offer a path to verify or escalate. An empty state implies no output; a low-confidence state implies an output that requires caution.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design a complete defensive system for a high-stakes AI feature: define confidence thresholds, the UX for each threshold band, HITL escalation triggers, the escalation queue UI for human reviewers, and the recovery flow after human resolution
- ability to specify defensive design requirements in handoff documentation and acceptance criteria so engineers implement the correct behavior for each failure mode
- ability to run a failure mode and effects analysis (FMEA) for an AI feature with a product manager and engineer: map each failure mode to its UX consequence and mitigation
- ability to test defensive patterns with real users to verify that the escalation path is understood and used correctly

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a full defensive AI system for a medical triage chatbot feature. Define: the confidence threshold bands (High / Medium / Low / Unable to assess), the UI state and user message for each band, the HITL escalation trigger and confirmation flow, the human reviewer queue screen, and the resolution notification sent back to the user | On-the-job activity | High |
| Write a FMEA table for an AI-powered contract review feature. List six failure modes (e.g. hallucinated clause, missed clause, wrong jurisdiction applied, system timeout). For each: describe the UX consequence, the severity (1–5), the defensive design response, and the acceptance test | On-the-job activity | Medium |

### Questions for self-check

- How do you determine the right confidence threshold to trigger a HITL escalation? — The threshold must be calibrated to the domain's cost of error. In medical or financial contexts, a low tolerance for mistakes means the threshold should be high — even moderate uncertainty triggers review. In low-stakes content generation, a lower threshold is acceptable. Work with the ML team to understand what confidence scores mean for this specific model, and test the threshold with domain experts before setting it in production.
- What makes a HITL escalation queue UI effective for human reviewers? — It must show the reviewer the full context that led to the escalation: the user's input, the AI's output, the confidence level, and the reason for escalation. It must allow the reviewer to act efficiently — approve, correct, or reject — without navigating away. It must close the loop with the user: show the reviewer's decision and a timestamp, so the user knows their escalation was handled.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define the defensive AI design standard for an organization: classify AI features by risk tier, specify the required defensive pattern for each tier, and establish the review process for new features
- ability to evaluate a product portfolio's defensive design posture and produce a risk register with remediation priorities
- ability to translate regulatory requirements for human oversight (EU AI Act Article 14, sector-specific regulations) into concrete defensive UX specifications
- ability to coach product teams on defensive design, lead post-incident reviews for AI failures, and drive systemic improvements across teams

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write a defensive AI design policy for a product organization. Define: the risk classification criteria for AI features (Low / Medium / High / Critical), the mandatory defensive design elements for each tier, the exception process, the review gate before launch, and the post-launch monitoring requirement | On-the-job activity | Very High |
| Lead a post-incident review for an AI feature that caused a user-facing failure in production. Facilitate the root cause analysis, identify the defensive design gap that allowed the failure to reach users, produce a remediation design, and write the retrospective document with systemic recommendations | On-the-job activity | High |

### Questions for self-check

- How do you classify an AI feature's risk tier when stakeholders disagree on severity? — Use a structured matrix: score the feature on probability of failure, reversibility of the outcome for the user, breadth of affected users, and regulatory exposure. Stakeholder disagreements usually resolve when the criteria are explicit and the scores are shown side by side. Where genuine uncertainty remains, default to the higher tier and review after six months of production data.
- What is the relationship between defensive AI design and regulatory compliance? — Defensive design is the mechanism through which regulatory requirements for human oversight, explainability, and error correction become real in the product. A regulation that requires "meaningful human oversight" is not met by a policy document — it is met by a HITL checkpoint that is designed, tested, and maintained. The designer is the person who operationalizes the regulation into a working product experience.
