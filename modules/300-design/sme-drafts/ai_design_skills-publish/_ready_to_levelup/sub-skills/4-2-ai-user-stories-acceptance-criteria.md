# AI User Stories & Acceptance Criteria

**Parent skill:** [AI Design-to-Code Delivery](../skills/4-ai-design-to-code-delivery.md)
**Entry level:** Applied

## Description

Writing user stories and acceptance criteria (AC) for AI features with **AI-specific bounds** that classic AC formats don't cover: confidence thresholds, refusal triggers, bias safeguards, latency budgets, disclosure compliance, feedback signal capture. Designed for PMs, BAs, and QAs to read (separate from dev-facing SPEC.md, which is sub-skill 4-1).

**Consolidation history (2026-05-13):** This sub-skill continues former 4-4 AI-Ready Acceptance Criteria under expanded name. Kept separate from SDD (sub-skill 4-1) because the artifact format (Given/When/Then), audience (PM/BA/QA), and writing moment differ from technical specs. Old card preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/).

**Anchor template:** [`_documents/templates/acceptance-criteria-ai.md`](../../_documents/06_Design_Outcome_Templates/acceptance-criteria-ai.md).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of Given/When/Then BDD format for classic acceptance criteria
- ability to recognize where classic AC fall short for AI features: no confidence bounds, no refusal triggers, no bias safeguards
- knowledge of what AI-specific AC must cover: confidence thresholds, refusal triggers, bias / fairness safeguards, latency budgets, disclosure compliance, feedback signal capture
- knowledge of "negative AC" — explicit statements of what the feature must NOT do (especially important for safety)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Read AC for an AI feature in your engagement. Identify which AI-specific clauses are missing (confidence, refusal, bias, disclosure, latency). List 3-5 additions needed | On-the-job activity | Very Low |
| Take a classic Given/When/Then AC and add 3 AI-specific clauses to it | On-the-job activity | Low |

### Questions for self-check

- Why do AI features need AC clauses that classic features don't? — Because AI is non-deterministic: outputs vary, confidence fluctuates, failure modes are probabilistic. Classic AC assume the system does what it's told. AI AC must specify confidence bands, refusal handling, and bias safeguards because these are real failure modes that classic AC misses.
- What is "negative AC" and why are they critical for AI? — Statements of what the feature must NOT do (e.g. "AI must NOT auto-send messages"). Critical for AI because the failure modes (e.g. hallucination, over-reach, training-data leak) can cause harm if not explicitly prohibited.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to write Given/When/Then AC with AI-specific clauses (confidence, refusal, bias, disclosure, latency, feedback)
- ability to author negative AC ("must NOT" statements)
- ability to write AC that QA can directly translate into test scripts
- knowledge of how to coordinate with BA on user-story-level AC vs. designer's role on AI-behavior AC

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Author ≥20 AC for one AI feature using the [acceptance-criteria-ai.md template](../../_documents/06_Design_Outcome_Templates/acceptance-criteria-ai.md). Cover all 8 AI-specific layers (confidence, refusal, bias, disclosure, latency, feedback, accessibility, negative) | On-the-job activity | Medium |
| Co-review AC with BA and QA partner; identify gaps where designer's AI-specific knowledge added value beyond classic AC | On-the-job activity | Low |

### Questions for self-check

- How do you write AC that QA can test? — Every AC needs measurable bounds: numbers, thresholds, explicit conditions. "Suggestions appear within 2s p95" is testable; "fast performance" is not.
- What's the difference between dev-facing SPEC.md (4-1) and PM/QA-facing AC (4-2)? — SPEC.md is technical implementation constraint (what the system does); AC is behavioral / acceptance constraint (what user can do). Both go into handoff bundle but serve different audiences.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to author complete AC sets for an AI feature with all AI-specific layers covered
- ability to translate risk-and-bias review findings into testable AC clauses
- ability to coordinate AC ownership with BA: designer owns AI-behavior AC; BA owns business-rule AC
- ability to validate AC are mutually consistent (no contradictions between clauses)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Author a complete AC set for an AI feature being prepared for release. Validate against risk-and-bias review, disclosure compliance requirements, and latency SLAs | On-the-job activity | High |
| Run a Three-Amigos session (designer + BA + QA) on AC review; document agreed AC and any open issues | On-the-job activity | Medium |

### Questions for self-check

- How do you handle conflicting AC clauses (e.g. latency budget vs. accuracy threshold)? — Surface the conflict explicitly to PM / engineering before AC is finalized. AC should not silently encode trade-offs that engineering must resolve at implementation time.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define AI-ready AC standards for a product organization
- ability to evolve the AC template as AI capabilities and regulatory requirements change
- ability to coach designers and BAs on the AI-behavior vs business-rule AC split

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write an AI-ready AC standard for the product organization: template, mandatory layers, review checklist, ownership model (designer vs BA vs QA) | On-the-job activity | High |

### Questions for self-check

- How does AI-ready AC differ from regular AC in terms of organizational adoption? — Requires designer + BA coordination from sprint zero (not just at sprint planning); requires explicit AI-specific layer coverage; requires negative AC review as a regular practice.
