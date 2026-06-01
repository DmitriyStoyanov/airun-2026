# AI Trust UX Patterns

---

## Skill description

AI Trust UX Patterns is the ability to design **interface patterns** that make AI behavior transparent, accountable, and safe for users. The work covers six related jobs: spotting algorithmic risks and bias in design reviews, adding disclosure labels and source citations, designing consent flows, showing AI confidence levels, building fallback and escalation paths for high-stakes decisions, and applying regulations (EU AI Act, GDPR, FTC) at the UI-pattern level. This skill is required for any project where AI generates content or makes decisions that affect users directly.

> *Relationship to Skill 1:* Skill 1 (AI Literacy and Ethics) is the **knowledge / policy / governance** layer — what AI is, what risks exist, what regulations require, what ethics demand. Skill 6 (AI Trust UX Patterns) is the **design pattern execution** layer — the UI artifacts that make trust visible to users. A designer needs both, but the work shape is different: Skill 1 is "I know"; Skill 6 is "I design."

---

## Child skills

*(Consolidated 8 → 3 sub-skills on 2026-05-12 per "same job + same tool + same use case → consolidate" principle. Old 8 sub-skill cards archived to [`40_Archive/sub-skills-archives/2026-05-12-skill-6-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-12-skill-6-consolidation/) for reference.)*

- [6-1 AI Trust UI Patterns](../sub-skills/6-1-ai-trust-ui-patterns.md) — **AI-Ready Mandatory** (disclosure subset). User-facing transparency UI: disclosure labels, provenance / citation UI, consent flows, confidence indicators, explainability panels.
- [6-2 AI Risk & Compliance Audit](../sub-skills/6-2-ai-risk-compliance-audit.md) — **AI-Ready Mandatory** (risk-recognition subset). Algorithmic risk identification, bias review, privacy control patterns, regulatory compliance mapping.
- [6-3 AI Safety & Defensive Design](../sub-skills/6-3-ai-safety-defensive-design.md) — **AI Practitioner Applied**. Fallback flows, graceful degradation, refusal handling, HITL escalation for high-stakes AI decisions.

*Reordered 2026-05-26: 6-2 ↔ 6-3 swap. Logic: patterns → identify risks → design defenses. Both AI-Ready basic sub-skills (6-1, 6-2) now adjacent.*

---

## Novice

> You understand why AI transparency matters and can identify basic bias and disclosure issues in existing interfaces. No hands-on design of safety patterns yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what algorithmic bias is and how it can appear in AI-generated content, recommendations, or UI
- ability to recognize when an AI interface lacks required disclosure — content that appears human-generated but is AI-produced
- ability to describe what source citation means in an AI context and why it matters for user trust
- knowledge of why users need to know the confidence level of AI outputs, especially in high-stakes domains

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Review an AI-powered product interface and identify: (1) where AI involvement is disclosed, (2) where it should be disclosed but is not, and (3) one area where algorithmic bias could affect users | On-the-job activity | Very Low |
| Find 3 examples of AI disclosure patterns used in real products (labels, badges, tooltips) and compare their clarity and placement | On-the-job activity | Very Low |

### Questions for self-check

- What is algorithmic bias and how does it manifest in a UI? — Algorithmic bias occurs when an AI system produces systematically unfair outcomes for certain groups, based on skewed training data or model design. In UI it can manifest as: recommendations that exclude certain demographics, AI-generated copy that uses stereotyped language, or search results that rank certain groups differently.
- Why is a source citation important in an AI-generated response? — It allows users to verify the information independently, understand where the AI retrieved its answer, and calibrate their trust based on the credibility of the source. Without citation, users cannot distinguish reliable AI output from hallucinated content.

---

## Intermediate

> You add AI disclosure labels, citation badges, and basic bias flags to designs, following team guidelines. You can identify where safety patterns are missing but still need guidance on selecting the right pattern.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to add AI disclosure labels and source citation badges to mockups following established design system patterns
- ability to identify 3–5 potential bias risks in an AI feature being designed and flag them for review
- ability to design a basic confidence indicator: a visual signal that communicates how certain the AI is about its output
- knowledge of what a consent flow is and when it is required for an AI-powered feature

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Add a full transparency layer to one AI feature screen: disclosure label, source citation, confidence indicator, and a user control to report or correct AI output | On-the-job activity | Low |
| Conduct a bias risk review for one AI feature: list the user groups affected, the types of bias that could occur, and the UX mitigation for each | On-the-job activity | Low |

### Questions for self-check

- What is the minimum transparency a designer must add to an AI-generated content field? — A visible label indicating the content is AI-generated, and a mechanism for the user to flag or correct it. In regulated domains, source attribution and a human review option are also required.
- How do you visually communicate AI confidence without overwhelming users? — Use progressive disclosure: a simple indicator (color, icon, or percentage) visible at a glance, with detail available on demand. Avoid displaying raw confidence scores — translate them into user-meaningful language ("based on limited data" vs. "based on extensive evidence").

---

## Advanced

> You design complete safety and consent systems for AI features. You build fallbacks, escalation paths, and HITL mechanisms for high-stakes AI decisions.
> Maps to: **Applied**

### What you should know

- ability to design consent flows and transparency panels for AI-powered features: explaining what data is used, how the AI decides, and how the user can opt out
- ability to design Defensive AI patterns: fallback screens, error recovery paths, and Human-in-the-Loop escalation for high-stakes or low-confidence AI decisions
- ability to implement Confidence Calibration UX: color-coded or otherwise visualized certainty signals that help users assess when to trust AI output and when to verify
- ability to design data privacy controls: opt-out mechanisms, data deletion requests, and algorithmic transparency panels

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a complete consent and transparency flow for an AI feature that processes personal data: include the initial consent moment, the data use explanation, the opt-out path, and the ongoing transparency panel | On-the-job activity | High |
| Design a Defensive AI pattern for a high-stakes feature (e.g. medical triage, financial advice): define the confidence threshold that triggers a fallback, the fallback UI, the HITL escalation path, and the recovery flow | On-the-job activity | Medium |

### Questions for self-check

- What makes a consent flow genuinely transparent vs. a compliance checkbox? — A genuine consent flow explains in plain language: what data is used, how the AI uses it, what decisions it affects, and what changes if the user opts out. A compliance checkbox presents legal text and asks for agreement without ensuring understanding. The design goal is informed consent, not legal coverage.
- When should a Defensive AI pattern trigger? — When the AI's confidence falls below a domain-appropriate threshold, when the decision has irreversible consequences for the user, when the user's input is ambiguous, or when the domain requires human accountability by regulation. The threshold must be defined per feature, not globally.

---

## Expert

> You ensure regulatory compliance, conduct systemic bias audits, and design organizational governance frameworks for AI safety across products and teams.
> Maps to: **System**

### What you should know

- ability to ensure product UX meets EU AI Act, GDPR, and accessibility requirements — including documentation of compliance decisions
- ability to design and run systemic bias auditing processes: structured reviews of AI outputs for linguistic, visual, and demographic bias at scale
- ability to design data governance UX: privacy settings dashboards, algorithmic transparency interfaces, and user-facing audit logs
- ability to coach teams on AI safety design standards and review their work for regulatory and ethical compliance

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Conduct a systemic bias audit for an AI feature in production: define the test methodology, run the audit across demographic groups, document findings, and produce a prioritized mitigation plan | On-the-job activity | Very High |
| Review a product's AI compliance posture against EU AI Act requirements: map each high-risk requirement to the current UX, identify gaps, and produce a remediation roadmap | On-the-job activity | High |

### Questions for self-check

- What does the EU AI Act require from UX in high-risk AI systems? — Meaningful human oversight mechanisms, clear disclosure of AI involvement, explainability of AI decisions that affect users, data minimization, and an audit trail. The UX must make these requirements usable and accessible — not just present in the system architecture.
- What is the difference between a bias review and a systemic bias audit? — A bias review is a one-time check of a specific feature during design. A systemic audit is a structured, repeatable process applied across all AI outputs in a product — testing for bias across demographic groups, input types, and edge cases — with documented methodology and ongoing cadence.

---

## Related Company Skills

- **[AI Safety](https://levelup.epam.com/skill/externalUserId=4060741400383826258&skillId=7770000000002803956&skillLevelId=7770000000000001001)** — technical research on alignment, robustness, and corrigibility of AI models. Ours covers the UX manifestation of safety: trust signals, human oversight affordances, and safety patterns users interact with directly.
- **[LLM Security](https://levelup.epam.com/skill/externalUserId=4060741400383826258&skillId=7770000000002886407&skillLevelId=7770000000000001001)** — covers operational risks such as prompt injection, jailbreaking, and data leakage. These risks inform Defensive AI Design patterns and the guardrail layer of trust UX.
