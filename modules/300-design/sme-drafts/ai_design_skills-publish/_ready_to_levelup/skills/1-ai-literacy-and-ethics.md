# AI Literacy and Ethics

---

## Skill description

Understanding how AI works in products — what it can and cannot do, and what risks it introduces. This skill covers how to design for safety, fairness, privacy, and user trust. It applies to all roles and all project types: whether AI is a tool the team uses internally (Workflow AI) or a feature the product delivers to users (Product AI).

---

## Child skills

- [1-1 AI Feasibility Assessment](../sub-skills/1-1-ai-feasibility-assessment.md)
- [1-2 AI Trust & Guardrail Design](../sub-skills/1-2-ai-trust-and-guardrail-design.md)
- [1-3 Responsible AI Governance](../sub-skills/1-3-responsible-ai-governance.md)

> *Note:* Former sub-skills 1-2 (Algorithmic Risk Mapping) and 1-3 (AI Transparency & Disclosure UX) were consolidated into Skill 6 (AI Trust UX Patterns) as the UI-pattern execution layer of trust. Former sub-skills 1-1/1-4, 1-5/1-6, and 1-7/1-8 were each merged into a single focused sub-skill: capability knowledge and prioritization judgment are one skill; guardrail design and ethical practice are one skill; internal governance and external regulatory compliance are one skill. Skill 1 focuses on the knowledge, safety, and governance layer; Skill 6 owns the design-pattern execution layer.

---

## Novice

> You've studied AI concepts and understand what AI is and where it appears in products. No hands-on design experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of the difference between generative AI, predictive models, and rule-based systems, and where each typically appears in products
- ability to recognize when a product feature is AI-powered vs. deterministic logic
- ability to describe what hallucination means and give one example of when it could harm a user
- knowledge of why AI outputs require disclosure — what user trust means in an AI context

### Practical tasks

| Task                                                                                                                                                                 | Type                | Complexity |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- | ---------- |
| Review an existing AI-powered product (e.g. a chatbot or recommendation feed) and list 3 places where AI involvement is visible to the user and 3 where it is hidden | On-the-job activity | Very Low   |
| Read the project's AI tool policy and identify which tools are approved for use with client data                                                                     | On-the-job activity | Very Low   |

### Questions for self-check

- What is a hallucination in the context of an LLM? — A hallucination is when an AI model generates a plausible-sounding but factually incorrect output. It occurs because the model predicts tokens based on patterns, not truth.
- Why should AI involvement be disclosed to users? — Users need to know when AI is generating content so they can apply appropriate skepticism, especially in high-stakes contexts like medical advice, legal documents, or financial decisions.

---

## Intermediate

> You have hands-on experience identifying AI risks and adding basic disclosures in your design work, but still refer to guidelines when making decisions.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to add AI disclosure labels, watermarks, and confidence indicators to mockups following established UI patterns
- ability to identify at least 3 risk areas in a product design where AI output could mislead or harm a user
- knowledge of when to escalate an AI risk to a senior designer or compliance team vs. handle it independently
- ability to use the Domain Context Document to reduce hallucination risk when prompting AI tools

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Add AI disclosure components (label, tooltip, source badge) to an existing screen that uses AI-generated content, following the team's design system | On-the-job activity | Low |
| Complete a basic risk mapping for one AI feature: list the failure modes, who is affected, and what the UX response should be | On-the-job activity | Low |

### Questions for self-check

- What is the minimum disclosure a designer should add when a UI element displays AI-generated text? — At minimum: a visible label identifying the content as AI-generated, and a way for the user to report or correct it. The exact pattern depends on the risk level of the domain.
- What is the difference between a bias risk and a hallucination risk? — A hallucination risk is about factual accuracy — the AI invents something that isn't true. A bias risk is about fairness — the AI systematically favors or disadvantages certain groups based on patterns in training data.

---

## Advanced

> You independently translate product requirements into safe AI experiences. You make deliberate decisions about guardrails, disclosure, and risk trade-offs without needing sign-off on every choice.
> Maps to: **Applied**

### What you should know

- ability to define UX guardrails that limit harmful AI outputs for a specific domain and user group
- ability to prioritize which product features should use AI and justify that decision against business and risk criteria
- ability to design ethical AI experiences that address trust, privacy, and inclusivity without external guidance
- knowledge of how to evaluate an AI feature's risk level and select the appropriate disclosure pattern accordingly

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a complete risk-mapped feature: define guardrails, disclosure pattern, fallback state, and user control for an AI feature on a real project | On-the-job activity | High |
| Facilitate a team session to identify which proposed product features should use AI and which should not, documenting the reasoning | On-the-job activity | Medium |

### Questions for self-check

- How do you decide what level of disclosure is appropriate for an AI feature? — Match disclosure intensity to risk level: low-risk generative features (e.g. autocomplete) need a subtle label; high-risk features (e.g. medical triage, financial advice) need explicit disclosure, source attribution, and a human review option.
- What does a behavioral guardrail look like in UX terms? — A guardrail is a design constraint that prevents the AI from producing or displaying harmful output. Examples: a character limit on AI-generated copy in regulated contexts; a mandatory human-review step before AI output reaches the user; a hard-coded refusal screen when AI confidence drops below a threshold.

---

## Expert

> You set standards for responsible AI design across teams or products. You conduct risk reviews, establish governance frameworks, and coach others.
> Maps to: **System**

### What you should know

- ability to establish cross-team standards for AI disclosure, risk classification, and ethical review processes
- ability to design and run Red Teaming sessions to discover bias, safety, or privacy vulnerabilities in AI products before release
- ability to ensure AI experiences comply with EU AI Act, GDPR, and other applicable regulatory frameworks
- ability to coach designers on identifying and mitigating AI risks, and to review their work for compliance and quality

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design and facilitate a Red Teaming session for an AI product feature: prepare attack scenarios, run the session with the team, and document findings with UX mitigations | On-the-job activity | Very High |
| Create or review a PII masking standard for AI-generated content pipelines on a project, ensuring compliance with applicable regulation (GDPR, EU AI Act) | On-the-job activity | High |

### Questions for self-check

- What is Red Teaming in the context of AI UX? — Red Teaming is a structured adversarial exercise where designers intentionally try to break or misuse an AI feature to discover vulnerabilities — bias, harmful outputs, privacy leaks — before real users encounter them.
- What does the EU AI Act require from a UX perspective for high-risk AI systems? — High-risk systems (as defined in Annex III) must provide human oversight mechanisms, clear disclosure of AI involvement, explainability of decisions affecting users, and audit trail capabilities. The UX must make these requirements legible and accessible to users.
