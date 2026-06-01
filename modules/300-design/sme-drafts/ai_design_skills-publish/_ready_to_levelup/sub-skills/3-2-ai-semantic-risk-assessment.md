# AI Semantic Risk Assessment

**Parent skill:** [AI Prompt Engineering for Design](../skills/3-ai-prompt-engineering-for-design.md)
**Entry level:** Awareness

## Description

Identifying risks of misaligned or misleading AI content due to semantic misunderstanding. This sub-skill covers spotting when an AI tool has produced output that is technically fluent but factually wrong, inappropriate for the context, or harmful to users — and knowing what design or review steps reduce these risks before content reaches production.

**See also:** Current State Experience Evaluation — applies the same structured evaluation discipline to AI-generated content — identifying semantic errors, factual misalignment, and context-inappropriate outputs before they reach production.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what semantic error means in AI output: content that is grammatically correct but factually wrong, misleading, or contextually inappropriate
- ability to recognize examples of semantic risk: a chatbot confidently providing wrong eligibility information, an AI summarizing a policy with omissions that change meaning
- knowledge of the difference between a hallucination (fabricated fact) and a tone mismatch (correct content delivered in the wrong register)
- ability to describe why fluent-sounding output is not the same as trustworthy output

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Review three AI-generated FAQ answers for a healthcare or financial product and mark any statements that would require fact-checking before publishing | On-the-job activity | Very Low |
| Find a published example of an AI content error (product description, chatbot response, support summary) and describe the semantic failure in one paragraph | On-the-job activity | Low |

### Questions for self-check

- What is AI hallucination and why is it a design risk? — Hallucination is when an AI generates plausible-sounding content that is factually incorrect or entirely fabricated. It is a design risk because users tend to trust fluent, confident-sounding text, making errors easy to miss and potentially harmful — especially in domains like healthcare, legal, or finance.
- Why can a semantically correct sentence still be a semantic risk? — Correctness and appropriateness are separate properties. A sentence can be factually true but contextually misleading — for example, a technically accurate statement about a product limitation framed in a way that understates risk to the user.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to conduct a basic semantic risk review of AI-generated content before it is published — checking for factual accuracy, appropriate scope, and potential for misinterpretation
- ability to identify the highest-risk content zones in a product: confirmation messages, error explanations, eligibility summaries, legal notices
- knowledge of common semantic failure patterns: scope overreach (AI answers beyond its knowledge), false precision (AI gives a specific number when none exists), context collapse (AI ignores user segment differences)
- ability to write a brief risk flag for a piece of AI content that documents what is wrong and what review step is needed

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Audit 10 AI-generated support responses from a real or sample dataset; classify each as low, medium, or high semantic risk and explain your reasoning | On-the-job activity | Low |
| For a product feature that uses AI-generated content, map the user journey and mark which touchpoints carry the highest semantic risk if the AI output is wrong | On-the-job activity | Medium |
| Write a one-page semantic risk brief for a stakeholder explaining why an AI-generated eligibility summary needs human review before shipping | On-the-job activity | Medium |

### Questions for self-check

- What makes a confirmation message a high semantic risk zone? — Confirmation messages tell users that an action has been completed or a condition has been met. If AI generates these incorrectly — confirming something that hasn't happened, or overstating what was confirmed — users take actions based on false premises. The consequences compound downstream.
- What is the difference between a semantic risk review and a copy edit? — A copy edit checks grammar, style, and readability. A semantic risk review checks whether the content is factually accurate, appropriately scoped, and unlikely to mislead the specific users who will read it in context. They are complementary, not interchangeable.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design a semantic risk review process for a product team — defining which content types require review, who performs the review, and what criteria they use
- ability to classify AI content by domain risk level and map appropriate safeguards to each level (e.g., legal disclaimer for financial summaries, factual verification gate for medical content)
- ability to write semantic risk criteria that non-expert reviewers can apply consistently — framed as observable, checkable questions rather than subjective judgments
- knowledge of how prompt engineering, retrieval-augmented generation (RAG), and output validation can each reduce semantic risk at different points in an AI pipeline

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a semantic risk classification framework for a product that uses AI-generated content across support, onboarding, and legal summary use cases — with different review requirements per tier | On-the-job activity | Medium |
| Create a semantic review checklist for a specific content type (e.g., AI-generated insurance explanation) that a content editor with no AI background can use | On-the-job activity | High |
| Propose a guardrail strategy for a conversational AI feature that operates in a regulated domain — identifying which risk controls belong in the prompt, which in post-processing, and which in human review | On-the-job activity | High |

### Questions for self-check

- How does RAG reduce semantic risk compared to a base LLM generating content from training data? — RAG grounds the AI's output in a specific, controlled document set — reducing hallucination risk because the model retrieves actual source content before generating. However, RAG shifts the risk to the quality and coverage of the retrieval index: if the relevant document isn't there, the AI may still hallucinate or stay silent inappropriately.
- When should semantic risk review be automated vs. human-performed? — Automation is appropriate for high-volume, lower-stakes content where failure is recoverable and patterns are detectable (e.g., flagging missing disclaimers). Human review is required when stakes are high, context is nuanced, or the cost of an error to a specific user is significant — such as medical eligibility or financial advice.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define and own an organization-wide semantic risk policy for AI-generated content — covering risk tiers, review gates, incident response, and continuous monitoring
- ability to advise product, legal, and compliance teams on the design implications of semantic risk in AI systems — translating technical limitations into business-readable risk exposure
- ability to evaluate AI tools and vendors on their semantic reliability characteristics — including how they handle out-of-scope queries, confidence signaling, and refusal behavior
- ability to lead post-incident analysis when AI semantic failures reach users — identifying root cause (model, prompt, data, process) and recommending systemic fixes

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write an organizational AI content risk policy covering classification tiers, mandatory review gates by domain, escalation paths, and incident logging — present to legal and product leadership for sign-off | On-the-job activity | Very High |
| Conduct a post-mortem on a real or simulated AI content incident (e.g., a chatbot gave wrong policy information to users); identify root cause at each layer and produce remediation recommendations | On-the-job activity | High |
| Evaluate three AI content generation tools against a defined set of semantic reliability criteria — produce a comparison report with a recommendation and risk trade-offs documented | On-the-job activity | High |

### Questions for self-check

- What is the designer's responsibility when a semantic risk failure reaches users — vs. the product manager's or the model vendor's? — The designer is responsible for having flagged the risk, recommended appropriate safeguards, and ensured review processes were specified in the design. PMs own the decision to ship. Vendors own model-level failure modes. In practice, all three share accountability — but the designer's role is to surface risk clearly enough that informed decisions can be made.
- How do you build an organization's capability to detect semantic risk proactively rather than reactively? — Proactive detection requires monitoring AI outputs post-launch (sampling, user feedback, error rate analysis), establishing clear criteria for what constitutes a semantic failure, and routing detected failures back to the prompt or process that produced them. It is an ongoing operational practice, not a one-time design step.
