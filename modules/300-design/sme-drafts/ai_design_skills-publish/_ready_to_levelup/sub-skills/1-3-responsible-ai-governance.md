# Responsible AI Governance

**Parent skill:** [AI Literacy and Ethics](../skills/1-ai-literacy-and-ethics.md)
**Entry level:** Advanced

## Description

Setting up organization-wide standards, policies, and review processes for safe and compliant AI use. This sub-skill brings together internal governance (cross-team ethical standards, Red Teaming, review checkpoints) and external regulatory compliance (EU AI Act, GDPR, audit trails, human oversight). Primarily owned by AI Experience Architects and compliance-focused leads — designers at Practitioner level contribute by implementing known requirements; Architects define the frameworks others follow.

**See also:** DesignOps Consulting — extends organizational standardization to AI ethics and governance. Inclusive Design — the same discipline of translating external standards into concrete UX patterns (WCAG → accessible design) applied to AI regulatory requirements (EU AI Act → disclosure and oversight UX).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what AI governance means in an organizational context: who is responsible for AI safety decisions, how those decisions are reviewed, and what processes exist for escalation
- ability to recognize high-risk AI systems as defined by the EU AI Act (Annex III categories) and describe what additional obligations apply to them
- knowledge of how GDPR applies to AI features: consent, purpose limitation, the right to explanation, and data subject rights
- ability to describe what an AI audit trail is and why organizations must maintain one for certain AI-powered decisions

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Read the EU AI Act Annex III and identify three system categories that apply to products in your current project domain. List one UX obligation that each category requires. | On-the-job activity | Low |
| Review your organization's AI governance documentation and identify who owns AI safety decisions, what the escalation path is, and where UX design fits in the compliance review chain. | On-the-job activity | Low |

### Questions for self-check

- What is a high-risk AI system under the EU AI Act? — Systems listed in Annex III that affect significant individual rights: recruitment, credit scoring, medical decisions, education, law enforcement. High-risk systems require human oversight mechanisms, transparency, explainability, and audit trail capabilities.
- What does GDPR require when an AI system makes a consequential decision about a user? — Under Article 22, users have the right not to be subject to solely automated decisions that produce legal or similarly significant effects. When AI is involved in such decisions, the product must provide meaningful human oversight and a way for users to contest the decision.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to identify which regulatory requirements apply to a specific AI feature and translate them into UX obligations — with support from legal or compliance specialists
- ability to contribute to governance documentation: compliance checklists, ethical review records, design decisions that affect regulatory standing
- knowledge of what a PII masking standard requires for AI-generated content pipelines handling personal data
- ability to design disclosure UX patterns that satisfy EU AI Act transparency requirements for specific feature categories

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| For one AI feature in your project, map the applicable regulations (EU AI Act, GDPR) to specific UX decisions. Produce a compliance annotation document: what each regulatory requirement means for the UI, copy, and user controls. | On-the-job activity | Medium |
| Draft a PII handling checklist for an AI content pipeline on your project: what data is processed, where it goes, how it is masked or anonymized, and what the user is told. | On-the-job activity | Low |

### Questions for self-check

- What does the EU AI Act require from a UX perspective for high-risk AI systems? — High-risk systems must provide human oversight mechanisms, clear disclosure of AI involvement, explainability of decisions affecting users, and audit trail capabilities. The UX must make these requirements legible and accessible to users.
- When is a designer responsible for regulatory compliance, and when should they escalate to legal? — Designers are responsible for translating known regulatory requirements into compliant UX patterns. They should escalate when the regulatory classification of a feature is unclear, when legal has not yet reviewed the feature, or when a design decision would require legal interpretation to assess its compliance.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to independently design and implement cross-team AI governance processes: ethical review checkpoints, design standards, and accountability frameworks
- ability to design and run Red Teaming sessions to discover bias, safety, or privacy vulnerabilities in AI products before release
- ability to create or review PII masking standards for AI-generated content pipelines, ensuring compliance with GDPR and EU AI Act
- knowledge of how to build audit-ready design documentation: what must be recorded, in what format, for which stakeholders, and with what retention policy

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design and facilitate a Red Teaming session for an AI product feature: prepare attack scenarios, run the session with the team, and document findings with UX mitigations. | On-the-job activity | Very High |
| Create or review a PII masking standard for AI-generated content pipelines on a project, ensuring compliance with applicable regulation (GDPR, EU AI Act). | On-the-job activity | High |

### Questions for self-check

- What is Red Teaming in the context of AI UX? — Red Teaming is a structured adversarial exercise where designers intentionally try to break or misuse an AI feature to discover vulnerabilities — bias, harmful outputs, privacy leaks — before real users encounter them.
- What makes a governance process audit-ready vs. a governance process that exists on paper only? — An audit-ready process produces artifacts: written records of ethical reviews, sign-off documentation, design decisions with their regulatory rationale, and escalation logs. A process that exists on paper only has no artifact trail — it cannot be verified after the fact.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to establish cross-team standards for AI disclosure, risk classification, and ethical review processes at the organizational level
- ability to ensure AI experiences comply with EU AI Act, GDPR, and other applicable regulatory frameworks — and to coach teams on implementing compliance in design
- ability to define portfolio-level AI governance architecture: how governance decisions are made, reviewed, escalated, and documented across multiple product teams
- ability to connect design governance practice to organizational legal, regulatory, and external auditing processes

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define an organizational AI governance framework for a design function: risk classification taxonomy, required review gates per risk tier, escalation criteria, and how design governance connects to legal and compliance teams. | On-the-job activity | Very High |
| Conduct a cross-portfolio AI compliance audit: review three AI features against EU AI Act and GDPR requirements, identify gaps, and produce a remediation roadmap with owners and timelines. | On-the-job activity | High |

### Questions for self-check

- What distinguishes an AI governance framework from a design guidelines document? — A framework defines decision rights (who decides what), accountability structures (who is responsible when something goes wrong), review processes (what must be reviewed before shipping), and escalation paths (when does design need legal sign-off). A guidelines document describes best practices but does not enforce accountability.
- How do you coach designers on identifying regulatory exposure before legal reviews the design? — Teach them the classification signals: is this a high-risk AI system category? Does it make consequential automated decisions about users? Does it process sensitive personal data? If any of these are true, regulatory obligations apply and the team should not wait for legal to flag them.

---

## Related Company Skills

- **[Ethics of AI](https://levelup.epam.com/skill/externalUserId=4060741400383826258&skillId=7770000000002754762&skillLevelId=7770000000000001001)** — covers moral philosophy, policy, and legal dimensions of AI ethics. Ours covers the design-practice layer: accountability in design decisions and cross-team governance standards for AI experiences.
- **[AI Governance](https://levelup.epam.com/skill/externalUserId=4060741400383826258&skillId=7770000000002755790&skillLevelId=7770000000000001001)** — covers enterprise decision rights, policies, oversight, and audit frameworks. Ours covers the designer's contribution: setting cross-product UX standards for safe, compliant AI.
- **[Regulation of AI](https://levelup.epam.com/skill/externalUserId=4060741400383826258&skillId=7770000000002754763&skillLevelId=7770000000000001001)** — covers legal frameworks, policy, and liability from a legal/governance perspective. Ours covers designing compliant interfaces: EU AI Act-aligned UX patterns, GDPR consent flows, and audit-ready design documentation.
