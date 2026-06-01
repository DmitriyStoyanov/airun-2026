# AI Experience Evaluation

---

## Skill description

AI Experience Evaluation is the ability to assess how AI features behave in real user interactions — measuring trust, accuracy, over-reliance, and quality over time. The work covers running usability tests adapted for AI features, analyzing edge cases and error impacts, using synthetic personas for scale testing, and building continuous evaluation pipelines that monitor AI behavior in production. This skill is critical for any team shipping AI-powered product features.

---

## Child skills

*(Consolidated 9 → 6 sub-skills on 2026-05-13. Old cards archived to [`40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/).)*

- [8-1 AI UX Evaluation Methods](../sub-skills/8-1-ai-ux-evaluation-methods.md) — Usability testing + heuristic evaluation foundation
- [8-2 Synthetic Persona Testing](../sub-skills/8-2-synthetic-persona-testing.md) — Simulated user testing at scale; cheap pre-validation step before adversarial work
- [8-3 AI Red-Teaming & Edge Case Analysis](../sub-skills/8-3-ai-edge-case-error-analysis.md) — Edge cases + error impact testing; adversarial probing
- [8-4 AI Trust & Over-Reliance Measurement](../sub-skills/8-4-ai-trust-over-reliance-measurement.md) — Post-test trust instrumentation: calibration, over-reliance, accuracy
- [8-5 Continuous AI UX Evaluation](../sub-skills/8-5-continuous-ai-ux-evaluation.md) — Automated monitoring (**Tier 2** — AI DesignOps)
- [8-6 ML-UX Metric Alignment](../sub-skills/8-6-ml-ux-metric-alignment.md) — Cross-team metric coordination (**Tier 2** — AI Strategy Consultant)

*Reordered 2026-05-26 (Practitioner block): 8-1 methods → 8-2 synthetic cheap → 8-3 adversarial advanced → 8-4 post-test trust. Escalation logic — cheaper / wider methods first, narrower / costlier after.*

---

## Novice

> You understand why AI features require specialized testing and can observe and document AI behavior in usability sessions. No independent test design experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of why standard usability testing methods are insufficient for AI features — what additional dimensions must be tested (trust, accuracy perception, over-reliance)
- ability to observe and document unexpected AI outputs during a usability session: hallucinations, wrong answers, unexpected refusals
- ability to describe what an edge case is in an AI context and give examples relevant to the product being tested
- knowledge of what over-reliance on AI means and what behavioral signs indicate a user is trusting AI output uncritically

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Observe a usability session with an AI feature (live or recorded) and log every moment where: the AI produced unexpected output, the user was confused by AI behavior, or the user accepted AI output without verification | On-the-job activity | Very Low |
| List 5 edge cases for one AI feature on your project: inputs or situations where the AI is likely to fail, produce low-quality output, or mislead the user | On-the-job activity | Very Low |

### Questions for self-check

- Why can't you test an AI feature the same way you test a deterministic feature? — Deterministic features produce the same output for the same input every time. AI features produce probabilistic output — the same input may produce different outputs across sessions. Testing must account for output variance, edge case handling, and how users calibrate trust based on inconsistent AI behavior.
- What behavioral signs indicate a user is over-relying on AI? — They accept AI output without reading it carefully, do not question factually incorrect statements, use AI-generated content directly without editing, and show distress when the AI is unavailable. Over-reliance is a risk particularly in high-stakes domains where AI errors have serious consequences.

---

## Intermediate

> You run usability tests on AI features and document edge cases and error patterns. You can identify over-reliance risks and evaluate AI interfaces against heuristics, but still refer to frameworks when designing test plans.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to design and run a usability test adapted for an AI feature: include tasks that expose edge cases, measure trust calibration, and capture reactions to AI errors
- ability to apply AI-specific heuristics to evaluate a conversational or generative interface: assess transparency, error recovery, user control, and consistency
- ability to identify and document AI error impacts: how users respond to wrong AI outputs and what the downstream consequences are
- knowledge of how to use basic over-reliance indicators in test analysis: error acceptance rate, verification behavior, correction frequency

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design and run a usability test for one AI feature: include at least 2 tasks that expose edge cases, observe how users respond to AI errors, and measure whether users verified AI output before acting on it | On-the-job activity | Medium |
| Apply an AI UX heuristic checklist to an existing AI interface: score each heuristic, document failures with severity ratings, and recommend the top 3 improvements | On-the-job activity | Low |

### Questions for self-check

- What is an AI-specific usability heuristic that standard heuristics do not cover? — "Appropriate trust calibration": the interface should help users form accurate beliefs about what the AI can and cannot do reliably. Standard heuristics cover visibility and error recovery, but do not address whether users are correctly calibrated to trust or distrust AI output in context.
- How do you measure AI error impact in a usability test? — Introduce known errors into the AI output during the session (if ethical and safe to do so) and observe: does the user notice? Do they correct it? Do they act on it? Do they express distress? The severity of impact scales with the stakes of the domain and the invisibility of the error.

---

## Advanced

> You design evaluation frameworks for AI products and use synthetic testing to evaluate at scale. You measure over-reliance, trust, and error impact systematically.
> Maps to: **Applied**

### What you should know

- ability to design evaluation frameworks that address AI-specific quality dimensions: over-reliance, hallucination exposure, trust calibration, and interaction drop-off
- ability to use synthetic personas and simulated users to test AI features at scale — covering user segments and edge cases that would be impractical to test with real participants
- ability to measure algorithmic trust indicators: accuracy perception, consistency perception, engagement patterns, and recovery behavior after AI errors
- ability to design AI error impact tests: structured scenarios that measure how users encounter, respond to, and recover from specific AI failure types

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a synthetic persona testing protocol for one AI feature: define the persona set, the test scenarios, the evaluation criteria, and how synthetic results will be validated against real user behavior | On-the-job activity | High |
| Design an AI over-reliance measurement study: define the behavioral indicators, the test tasks, the threshold that constitutes problematic over-reliance, and the design interventions to test as mitigations | On-the-job activity | Medium |

### Questions for self-check

- What are the limitations of synthetic persona testing for AI features? — Synthetic personas do not replicate real users' emotional responses, prior AI experience, or domain expertise. They are useful for coverage (testing many scenarios quickly) but cannot replace real usability testing for trust, emotional response, and genuine over-reliance behavior. Always validate synthetic results with real user sessions.
- How do you design an intervention against AI over-reliance? — Common approaches: add friction before the user acts on AI output (e.g., a confirmation step with "have you verified this?"), show confidence levels to encourage verification, explicitly prompt users to check the answer independently in high-stakes contexts, or design the UI so AI output is positioned as a suggestion rather than an answer.

---

## Expert

> You build continuous evaluation pipelines, define AI quality metrics, and align UX evaluation with ML model performance signals.
> Maps to: **System**

### What you should know

- ability to build continuous AI UX evaluation pipelines: automated systems that monitor AI feature behavior and user interaction quality in production over time
- ability to define measurable trust indicators for an AI product: accuracy perception, consistency, engagement, and recovery behavior — tracked as ongoing metrics
- ability to collaborate with ML teams to align model performance signals with UX quality goals — ensuring that improving the model improves the user experience
- ability to define organizational standards for AI UX evaluation and train teams to apply them consistently across products

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a continuous AI UX evaluation pipeline for a live AI feature: define the metrics, data collection points, anomaly detection thresholds, review cadence, and escalation path when quality drops | On-the-job activity | Very High |
| Conduct an ML-UX metric alignment session with an ML team: map their model performance metrics (precision, recall, F1) to UX quality outcomes (trust, task success, recovery rate) and identify gaps where ML metrics do not reflect UX impact | On-the-job activity | High |

### Questions for self-check

- What is the difference between a model performance metric and a UX quality metric for AI? — A model metric (precision, recall, latency) measures technical accuracy from the system's perspective. A UX metric (trust score, task success rate, over-reliance rate) measures quality from the user's perspective. A model can have high precision but low user trust if its outputs are correct but not legible. Both are needed to evaluate AI product quality.
- What should trigger an alert in a continuous AI UX evaluation pipeline? — A significant drop in positive feedback rate, a spike in regeneration or correction rate, an increase in session abandonment at AI interaction points, a new edge case pattern emerging in user inputs, or a divergence between model confidence scores and user trust indicators.
