# AI Feasibility Assessment

**Parent skill:** [AI Literacy and Ethics](../skills/1-ai-literacy-and-ethics.md)
**Entry level:** Awareness

## Description

Judging whether a given AI feature is technically feasible and strategically worth building. This sub-skill combines two judgments: understanding what each type of AI system can and cannot do, and deciding where AI creates real user value versus where it adds cost and risk without benefit. Designers apply it to contribute a UX perspective to AI feature decisions — not to own the roadmap, but to give PMs and engineering a grounded capability analysis they can act on.

**See also:** Experience Design Strategy — applies the same strategic feature prioritization discipline to AI-powered experiences, adding technical feasibility and risk-benefit calculus as new evaluation criteria.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of the difference between generative AI (LLMs, image generators), predictive models (recommendation engines, churn scoring), and rule-based logic — and where each appears in real products
- ability to recognize common AI failure modes: hallucination, bias, confidence drift, and what each means for a user
- knowledge of the criteria that make a feature a good candidate for AI: high data availability, clear user benefit, tolerance for occasional error, and a task that scales poorly with manual effort
- ability to recognize features where AI would be wasteful or harmful: low-stakes deterministic tasks, situations where explainability is legally required, or cases where users expect full human control

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Pick two live products and classify each AI-powered feature by type (generative / predictive / rule-based). Write one sentence on why each classification matters for the UX. | On-the-job activity | Very Low |
| Review a product roadmap and identify three features labeled as "AI." For each, write one sentence on whether AI adds clear user value or is being used without strong justification. | On-the-job activity | Low |

### Questions for self-check

- What is the difference between a generative model and a predictive model in product terms? — A generative model creates new content (text, images, code) from a prompt; a predictive model scores or ranks existing data to inform a decision, like recommending a product or flagging churn risk.
- What makes a feature a strong candidate for AI? — The task is repeated at scale, the outcome benefits from personalization or pattern recognition beyond what rules can capture, errors are recoverable, and the AI output is measurably better than the alternative for the user.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to map AI capability types to specific UX implications during a design sprint kickoff or feature scoping session
- ability to identify capability boundaries — moments where AI is likely to fail — and flag them in a design review before they reach production
- ability to contribute a UX perspective to a feature prioritization discussion: what user problem the AI solves, what happens when it fails, and whether a simpler alternative would serve users as well
- knowledge of how to evaluate AI ROI at the feature level: what user behavior or business metric would improve, and by how much, if AI is applied

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| During a sprint, a PM proposes an AI feature. Create a one-page "AI capability map" that states what the AI can do reliably, where it may fail, and what the UX must handle in each case. | On-the-job activity | Low |
| In a sprint planning session, facilitate a 30-minute AI value assessment with the team — covering user need, data availability, failure tolerance, and alternatives — and write up a one-page UX recommendation. | On-the-job activity | Medium |

### Questions for self-check

- How would you explain to a non-technical PM that an LLM cannot guarantee factual accuracy? — You'd say: the model generates the most statistically likely next word — it doesn't look things up. That means it can produce wrong answers that sound confident, which is why we need fallback states and disclosure copy.
- How do you evaluate whether an AI feature creates real user value vs. engineering novelty? — Map the feature to a specific user pain point and measure whether the AI output makes that pain point materially better. If users would not notice the difference between the AI output and a simpler rule-based solution, the AI is not adding user value.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to independently assess whether a proposed AI capability is technically feasible, user-safe, and worth designing for — without needing a researcher or engineer to validate first
- knowledge of how AI capability limits translate into product risk: where errors cause minor friction vs. where they cause real harm (financial decisions, health, legal)
- ability to design graceful degradation flows: what the product does when the AI returns no result, a low-confidence result, or a wrong result
- ability to independently define an AI prioritization framework for a product domain — one that the team uses consistently to evaluate new AI feature proposals

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Lead an AI scoping session with a PM and engineer. Produce a written capability assessment: what the AI does, where its limits are, what edge cases the UX must handle, and one scenario where AI should be removed entirely from the flow. | On-the-job activity | Medium |
| Lead an AI prioritization workshop with product and engineering. Produce a ranked AI investment recommendation — with each feature assessed on user value, technical readiness, strategic fit, and risk. | On-the-job activity | High |

### Questions for self-check

- When should a designer recommend against using AI in a product feature? — When the failure modes are high-stakes and the model's accuracy is not sufficient to be trusted without human review; when disclosure would undermine user trust in the product; or when a deterministic rule-based approach gives a better and more auditable result.
- What is the organizational risk of a design team that does not challenge AI feature proposals? — Teams that treat all AI proposals as valid ship AI features that add complexity without value, create UX debt, accumulate regulatory exposure, and gradually erode user trust as AI-driven experiences underperform expectations.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to set team-wide standards for how AI capability limits are communicated in briefs, design reviews, and handoff documentation
- ability to establish an organization-wide AI prioritization process — governance, criteria, review cadence, and decision-making authority
- ability to coach junior designers on reading technical model documentation and translating model specs into UX requirements
- ability to connect AI value prioritization to business strategy, OKRs, and portfolio management — so AI investment decisions are part of the product planning cycle, not ad hoc

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Create a reusable "AI capability brief" template for your team — covering model type, known limits, confidence handling, fallback requirements, and disclosure obligations — and run a workshop to train the team to use it. | On-the-job activity | High |
| Design and implement an AI feature governance process for a product organization — including intake criteria, a cross-functional review board, evaluation rubric, and a lightweight fast-track for low-risk features. | On-the-job activity | Very High |

### Questions for self-check

- How would you structure an AI capability onboarding for a designer joining a fintech product team? — You'd start with the specific AI types used in that product (e.g. fraud detection, credit scoring), explain their failure modes with real examples from the product, then walk through existing design patterns used to handle those failures — followed by a shadowed design review.
- How do you prevent AI prioritization from becoming a checkbox exercise? — Make the criteria specific and measurable rather than qualitative. Require teams to state the user metric that will improve, the baseline to beat, and the threshold at which they'd recommend removing the AI. Review decisions after launch against those stated criteria.
