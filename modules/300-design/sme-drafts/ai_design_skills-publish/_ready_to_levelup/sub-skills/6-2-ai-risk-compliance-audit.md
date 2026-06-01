# AI Risk & Compliance Audit

**Parent skill:** [AI Trust UX Patterns](../skills/6-ai-trust-ux-patterns.md)
**Entry level:** Awareness

## Description

Auditing AI features for algorithmic risk, bias, privacy violations, and regulatory compliance — and designing UX mitigations and documentation that surface findings to product teams and stakeholders. This sub-skill covers three coordinated audit practice areas as a single discipline:

- **Algorithmic risk & bias identification** — spotting risky or biased outputs in design reviews, structured risk-and-bias review tables (severity × user group × mitigation), cross-demographic bias audits at portfolio scale (Expert)
- **Privacy & data audit** — auditing AI features for privacy violations (PII leakage in outputs, data minimization gaps, consent gaps); designing UI controls for data opt-outs, privacy settings, and algorithmic transparency
- **Regulatory compliance mapping** — translating EU AI Act, GDPR, and FTC (US Federal Trade Commission) requirements into UX decisions; producing compliance posture maps and audit reports; coordinating with legal review before launch

All three areas share the same analytical work (assessment → documentation → recommendation) and the same toolset (audit tables, frameworks, regulatory mapping artifacts). The AI-Ready Mandatory baseline covers **basic risk recognition** in design reviews; deeper craft (Applied risk reviews, privacy controls, regulatory posture mapping) is Practitioner work; portfolio-scale audit frameworks and compliance standards are Expert / Tier 2 work.

**Same-job classic counterpart:** *Inclusive Design* (LevelUp — including the "responsible AI considerations" sub-area).

**Consolidation history (2026-05-12):** This sub-skill replaces three former sub-skills that all shared the same audit / governance work: 6-1 Algorithmic Risk & Bias Analysis · 6-7 AI Data Privacy & Transparency · 6-9 Regulatory Trust Compliance. Old cards preserved at [`40_Archive/sub-skills-archives/2026-05-12-skill-6-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-12-skill-6-consolidation/).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of the main categories of algorithmic risk: training data bias, representation bias, measurement bias, feedback loop bias, model drift, false positives / negatives, confidence drift, and privacy leakage through outputs
- ability to recognize surface-level signs of risk and bias in a product (recommendation feeds that surface only dominant demographics, autocomplete that reinforces stereotypes, AI outputs that disadvantage specific user groups)
- knowledge of what a "high-stakes decision" means in an AI context (loan approval, content moderation, medical triage) and why these require additional UX scrutiny
- ability to describe the difference between a system error (model returns wrong output once) and a systemic risk (model consistently fails for a specific group of users)
- knowledge of why algorithmic risk and compliance are UX responsibilities, not only engineering or legal — designers control how AI outputs are surfaced, filtered, and acted upon, and translate regulatory requirements into concrete interface decisions
- knowledge of the regulatory baseline for AI: EU AI Act (risk categories, Article 50 transparency, Article 14 human oversight), GDPR (Article 22 profiling, data minimization), FTC AI guidelines for the US market

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Review a live AI-powered product and list three potential algorithmic risks visible in the UI. Classify each as bias, error, or privacy risk, and note which user groups are most affected | On-the-job activity | Very Low |
| Read a design brief for an AI feature and write a list of "risk questions" you would ask the engineering or data-science team before starting design work | On-the-job activity | Low |
| Find two real-world examples of algorithmic bias reported in the press or research. For each, identify the type of bias and what UX change could have surfaced the problem earlier | On-the-job activity | Very Low |
| For a product you know, identify which regulatory regime applies (EU AI Act, GDPR, FTC, sector-specific) and what disclosure / risk-classification requirements that imposes on the UX | On-the-job activity | Low |

### Questions for self-check

- What is the difference between training data bias and feedback loop bias? — Training data bias enters when the dataset used to train the model over- or under-represents certain groups. Feedback loop bias occurs after deployment: user interactions reinforce existing model tendencies, amplifying skewed outputs over time.
- Why is algorithmic risk considered a UX responsibility, not only a data-science responsibility? — Designers control how AI outputs are surfaced, filtered, and acted upon. A design that exposes risky outputs without context, review mechanisms, or correction paths makes the risk visible and harmful to users. Designers can interrupt risk at the presentation layer even when the model itself cannot be immediately retrained.
- What does the EU AI Act consider a "high-risk" AI system, and why does this matter for design? — High-risk includes systems used in employment / education / law enforcement / essential services / biometric ID. For these, the EU AI Act requires explicit human oversight, transparency, risk management documentation, and post-market monitoring — all of which the UX must operationalize (HITL touchpoints, explainability UI, audit logs, complaint paths).

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to run a basic risk mapping exercise for an AI feature: identifying risk categories, affected user segments, and likely design implications
- ability to conduct a structured bias review for one AI feature: identify affected user groups, name the bias type, propose a UX mitigation
- ability to use a structured format (risk matrix, FMEA-style table) to document algorithmic risks so engineers and PMs can act on them
- ability to annotate design mockups with risk and bias flags in Figma comments, linking each flag to a specific output field
- ability to write a risk impact statement for a design review: who is affected, how severely, and what the mitigation is
- knowledge of which design patterns reduce the visibility of bias (diverse representation in example outputs, correction affordances, explicit confidence labels, fallback states, confirmation steps)
- ability to distinguish risks that design can partially mitigate from risks that require engineering or policy intervention
- ability to audit an AI feature for privacy gaps: PII potentially leaking through outputs, data minimization opportunities, consent flow completeness

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Select one AI feature from your current sprint. Produce a risk and bias table: list four user groups, one potential bias type per group, severity rating (Low / Medium / High), and the UX change that would reduce exposure | On-the-job activity | Low |
| Annotate a Figma screen for an AI-generated output. Add comments identifying where bias could surface and propose a visible correction affordance for each | On-the-job activity | Medium |
| Create an algorithmic risk map for a feature currently in sprint — a table listing each AI-driven decision point, the type of risk, the affected user group, likelihood, impact, and proposed UX mitigation | On-the-job activity | Low |
| Audit one AI feature for privacy gaps: list PII that could leak through outputs, evaluate data minimization, and propose privacy control patterns (opt-outs, data deletion paths, transparency panels) | On-the-job activity | Medium |

### Questions for self-check

- What is a UX mitigation for representation bias in AI-generated imagery? — Present a diverse set of example outputs during onboarding so users see that the system can generate varied representations. Add a filter or style control so users can influence output demographics. Include a correction path — a report button and feedback label — so biased outputs are flagged rather than accepted silently.
- How do you prioritize which risks to fix first? — Prioritize by the severity of harm to the affected group and the probability of the risk appearing in real use. Irreversible decisions (hiring, medical, credit) require mitigation before launch. Cosmetic biases in low-stakes contexts can be tracked and addressed in a later sprint.
- What design patterns can partially mitigate the risk of AI false positives in a user-facing feature? — Confirmation dialogs before acting on high-confidence outputs, reversible actions (undo rather than delete), visible explanations of why the AI flagged something, and an appeal path for users who believe the decision was wrong.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design and lead a structured risk-and-bias review session with a cross-functional team: define scope, select test cases, run the review, produce a prioritized mitigation plan
- ability to independently lead an algorithmic risk mapping session with engineers, PMs, legal, and researchers — and produce a risk register that informs design decisions
- ability to design UI patterns that surface model uncertainty and allow users to correct or override AI outputs that may reflect bias
- ability to translate risk findings into concrete design requirements: what states, flows, disclosures, and escape hatches must exist
- ability to write acceptance criteria for AI features that include explicit bias thresholds: what output patterns are acceptable and what triggers a block on release
- ability to identify which risks require ongoing monitoring (model drift, dataset shift) vs. which can be resolved at design time
- ability to differentiate between bias that can be addressed in UX vs. bias that requires retraining the model, and communicate this distinction to stakeholders
- ability to produce a compliance posture map for a single engagement: map relevant regulatory requirements to current product UX, identify gaps, propose remediation
- ability to design data privacy control patterns at engagement scope: opt-out mechanisms, data deletion requests, algorithmic transparency panels in coordination with sub-skill 6-1 (Trust UI Patterns)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Facilitate a risk-and-bias review session for an AI feature entering UAT. Prepare a structured review guide with 10 test cases spanning at least three demographic groups. Document findings and assign each a severity and owner | On-the-job activity | High |
| Lead a pre-launch AI risk review for a product feature. Produce a written risk register with design and engineering action items, and present findings to the product team with recommended go / no-go criteria | On-the-job activity | High |
| Design a correction affordance system for an AI output component: a report flow that captures structured feedback (output shown, user correction, demographic context) and routes it to the ML team in a format usable for retraining | On-the-job activity | Medium |
| Produce a compliance posture map for one engagement: map EU AI Act / GDPR / FTC requirements (whichever apply) to current product UX; identify gaps; propose UX changes; document for legal review | On-the-job activity | High |

### Questions for self-check

- What is the difference between a bias that UX can address and one that requires model retraining? — UX can address how biased outputs are surfaced, labeled, corrected, and acted on. If the model itself produces systematically skewed outputs across all inputs for a group, no UI change can fix the underlying cause — the training data or objective function must change. The designer's role is to make the boundary visible: document what UX mitigation achieves and what it cannot, and escalate clearly.
- How do you write an acceptance criterion for bias in an AI feature? — Specify the test group, the output type, and the threshold: for example, "AI-generated job summaries must not use gender-coded language in more than 2% of outputs across a 100-item test set." Pair each criterion with a test method so QA can verify it before release.
- How does model drift create ongoing UX risk after a product launches? — Model drift means the model's behavior changes over time as input distributions shift. A design that worked with the original model may present incorrect confidence states or handle errors incorrectly when model performance degrades — requiring UX review after each model update.
- How do you produce a compliance posture map a legal team can use? — Map each applicable regulatory requirement (article-level, e.g. EU AI Act Article 50, GDPR Article 22) to the specific UX element that addresses it. For each: state the requirement, point to the UI evidence, flag if missing or partial, propose remediation. Legal teams read this format efficiently because it mirrors how they document compliance.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to set standards for risk and bias analysis across a product portfolio: define review cadence, test methodology, and documentation requirements
- ability to design and run a systemic bias audit — a repeatable, cross-demographic evaluation of AI outputs in production — and produce a remediation roadmap
- ability to establish a team-wide algorithmic risk review process: when it runs in the product cycle, who attends, what outputs it produces
- ability to evaluate AI supplier and third-party model risk disclosures (model cards, bias statements) and translate their implications into product design requirements
- ability to produce a compliance audit report for a product portfolio: methodology, findings, remediation roadmap, audit cadence
- ability to connect design-level risk mitigations to organizational AI governance frameworks and compliance reporting
- ability to define escalation criteria: what level of risk triggers a design pause, an engineering review, or a legal hold before a feature ships
- ability to design data governance UX at portfolio scope: cross-product privacy settings, user-facing audit logs, algorithmic transparency interfaces aligned with sub-skill 6-1
- ability to coach teams on the full audit / compliance workflow and review their mitigation designs for adequacy and regulatory compliance

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a bias audit framework for a product with three or more AI features. Define: the audit methodology, test case selection criteria, demographic coverage, scoring rubric, reporting format, and remediation escalation path | On-the-job activity | Very High |
| Review a third-party AI vendor's model card or bias disclosure. Map each disclosed risk to your product's UX and produce a mitigation plan that addresses the gaps your UI must cover until the model is updated | On-the-job activity | High |
| Design and facilitate an algorithmic risk review process for a product team — including a risk template, a facilitation guide, escalation thresholds, and integration into the sprint rhythm. Train two junior designers to run it independently | On-the-job activity | Very High |
| Produce a compliance audit report for one product covering EU AI Act / GDPR / sector regulations: methodology, current posture per requirement, gap analysis, remediation roadmap, audit cadence | On-the-job activity | Very High |

### Questions for self-check

- What makes a bias audit systemic rather than ad hoc? — A systemic audit has a defined methodology applied consistently across all AI features on a regular cadence. It tests the same demographic groups, input types, and output categories each cycle, tracks changes over time, and produces a documented record auditors and regulators can inspect. An ad hoc review is a one-time check with no baseline and no repeatability.
- How do you brief a team on risk and bias analysis when they have no prior exposure? — Start with one concrete example from the product domain — a real output that is or could be biased, shown visually. Explain the harm to the specific affected user. Then walk through the review process step by step using that example. Follow with supervised practice on a low-stakes feature before asking team members to run reviews independently.
- How do you coach a junior designer who believes that "bias is an engineering problem, not a design problem"? — Show them concrete examples where UX decisions amplified or mitigated bias: how an appeal flow reduced harm from false positives, how a disclosure label prevented misuse, and how the absence of a fallback state made a biased output worse. Design does not cause bias, but it can contain or magnify it.
- What distinguishes designer-scope compliance work from legal-team compliance work? — Designer scope: translate regulatory requirements into concrete UI / UX decisions; produce evidence artifacts (compliance posture maps, audit reports) that show how design decisions satisfy requirements. Legal scope: interpret the regulation, write the official compliance statement, manage external audit. The designer is the operational layer; legal is the policy layer. Both are needed; neither replaces the other.
