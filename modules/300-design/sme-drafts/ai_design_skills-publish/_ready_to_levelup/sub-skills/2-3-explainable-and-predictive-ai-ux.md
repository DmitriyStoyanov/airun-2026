# Explainable & Predictive AI UX

**Parent skill:** [AI-Augmented Production](../skills/2-ai-augmented-production.md)
**Entry level:** Awareness

## Description

Making AI-driven decisions and AI outputs readable and actionable in the UI. This sub-skill covers three coordinated practices: explaining what the system decided and why (explainability), showing algorithmic forecasts and risk scores in clear, actionable form (predictive visualization), and designing interfaces that adapt to individual users based on recommendation engines or behavioral signals (algorithmic personalization). All three share the same core challenge — turning AI-driven behavior into UI patterns users can trust, understand, and control — and the same design toolkit: confidence indicators, factor attribution, plain-language thresholds, user controls, and progressive disclosure.

**See also:** Design patterns & guidelines — the same pattern-application discipline extended to AI-driven outputs and algorithmic decision communication. Data Visualization — applies the same data-to-visual translation craft to probabilistic model outputs.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what explainability means in a product context: the difference between a system that produces an output and one that communicates the reasoning behind that output to the user
- ability to recognize explainability patterns in existing products: "Recommended because you watched…", "This score is based on…", factor lists in credit decisions
- knowledge of what predictive outputs are: scores, forecasts, risk classifications, anomaly flags — and how they differ from static data or historical reporting
- ability to describe why displaying raw probabilities (e.g. "72.4% churn risk") is often unhelpful to non-technical users — and what alternatives (risk tiers, traffic-light indicators, plain-language thresholds) work better

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Audit three products that make AI-driven decisions (recommendation, filtering, scoring, classification) and evaluate how well each explains the decision. Rate each: no explanation / partial explanation / meaningful explanation. | On-the-job activity | Very Low |
| Find three products that display predictive or risk-scored outputs. For each, evaluate: is the prediction clearly labeled as a prediction (not a fact)? Does the user know what to do with it? Is the uncertainty communicated? | On-the-job activity | Very Low |

### Questions for self-check

- Why is a probability percentage often a poor way to explain an AI decision to a non-technical user? — Most users do not interpret probabilities intuitively. "73% confidence" conveys little actionable meaning. Plain-language explanations with specific factors ("Based on your recent searches") are more useful and more trusted.
- What is the key difference between a prediction and a fact in a UI context? — A fact describes what happened; a prediction describes what might happen. UI designs that visually treat predictions like facts — without uncertainty cues, confidence labels, or action guidance — create trust calibration problems when the model is wrong.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to design basic explainability patterns in Figma: inline factor labels, "why this?" tooltips, confidence indicators, and "based on" attribution copy
- ability to write explainability copy that is accurate, concise, and meaningful to the target user — not a technical description of the model, but a user-facing translation of the factors that drove the output
- ability to design predictive output displays: risk tier badges, forecast trend lines, anomaly alert components, and confidence range indicators
- knowledge of how to write copy for predictive states: how to label a prediction honestly, how to write a threshold explanation, and how to describe model confidence in plain language

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design an explainability pattern for a recommendation feature: an inline "why this?" label that expands to show the top three factors behind the recommendation. Create Figma frames for collapsed and expanded states, and write the copy for three different factor combinations. | On-the-job activity | Low |
| Design a risk score card component in Figma for a B2B analytics product. Include: the score with a risk tier label, a plain-language explanation of what the score means, a confidence indicator, and a recommended action. Show three states: low risk, high risk, and insufficient data. | On-the-job activity | Medium |

### Questions for self-check

- What makes explainability copy bad? — It is too technical ("based on collaborative filtering across 1,200 signals"), too vague ("customized for you"), not actionable ("generated by our AI"), or inaccurate (describing factors the model did not actually use).
- How do you visually distinguish historical data from predicted data in a chart? — Use visual encoding: dashed vs. solid lines, shaded confidence bands for the predicted range, or a clear vertical line marking "today." Always include a legend so users understand the convention.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to independently design a full explainability system for an AI product: covering all decision types, all user-facing explanation patterns, the data required from the model, and how explanations are generated and maintained
- ability to work with data science to define what explanation signals are available from the model — and to negotiate for the signals needed to support the UX design
- ability to independently design a complete predictive dashboard: multiple prediction types, confidence handling, threshold customization, anomaly alerting, and action pathways — all in a coherent information architecture
- knowledge of how to design for different user expertise levels in a predictive product: an analyst who wants model details vs. an operator who needs the action step vs. an executive who needs trend summaries
- ability to independently design a full adaptive interface system: defining the adaptation model (what adapts, based on what signals, at what cadence), all UI states, explanation patterns, and user control mechanisms
- ability to work with data science and engineering to define the data contract for adaptive components: what signals the UI requires, at what refresh rate, and how the UI degrades when signals are unavailable
- knowledge of how to design user controls for adaptive interfaces: preference settings, feedback signals (thumbs up/down, "see less of this"), and reset options that let users override the algorithm

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a complete explainability system for a feature that uses AI to rank or score users, items, or content. Define the explanation model (what signals are shown, in what format, for which decision types), create Figma frames for all patterns, and write a spec for the engineering team on what data the UI requires. | On-the-job activity | High |
| Design a multi-entity predictive dashboard for a B2B product. Include: an overview list with risk tiers, a detail view with trend history, a confidence indicator, the top contributing factors, and a recommended action. Design for both analyst and manager personas. | On-the-job activity | High |
| Design a complete adaptive feature: component system (all adaptation states), user control panel (feedback signals, preferences, reset), and explanation pattern. Annotate the Figma file with the adaptation logic and data requirements for engineering. | On-the-job activity | High |

### Questions for self-check

- What do you do when a model cannot provide a meaningful explanation for its output? — Design a graceful fallback: acknowledge that the system made a recommendation, state what goal it is optimized for, and provide a correction path. Avoid generating fabricated explanations that sound plausible but do not reflect actual model behavior.
- How do you design a predictive feature for a user population that includes both sophisticated analysts and non-technical operators? — Layer the information: surface the actionable output (risk tier, recommended action) at the top, and progressively disclose model details (confidence, contributing factors, historical trend) for users who want them.
- What data contract does an adaptive UI component need from the recommendation engine? — The model must supply the ranked or filtered content set, the signal that drove the ranking (for the explanation if needed), a confidence or freshness indicator (so the UI knows when to fall back to default), and the update cadence (so the UI does not re-render at a frequency that creates visual instability).

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define explainability design standards for a product organization — which features require explanation, what form explanations must take, and how explainability is verified before launch
- ability to set design standards for predictive interfaces across a product organization — visualization conventions, confidence communication requirements, action pathway standards, and the review process before a predictive feature ships
- ability to coach designers on the craft of both explainability (how to extract explanation signals from data science, how to write accurate non-technical copy) and predictive UX (probabilistic thinking, avoiding overconfidence in predictive displays)
- knowledge of how to connect explainability and predictive UX design to regulatory compliance: when explanation is legally required (EU AI Act Article 86, GDPR right to explanation) and what form it must take
- ability to define adaptive interface design standards for a product team: what can adapt by feature type, required spec documentation format, user control requirements, and the experimentation process for validating new adaptation rules
- knowledge of how to connect adaptive interface design to A/B testing and experimentation infrastructure — so adaptation hypotheses are validated with data before they become permanent product behavior
- ability to define a governance model for algorithmic adaptation: who approves new adaptation rules, how they are tested, and when adaptation is rolled back because it is causing user harm

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define explainability standards for a design team — required explanation depth by feature risk level, approved explanation patterns, copy writing guidelines, and the cross-functional process for agreeing on what the model can explain. | On-the-job activity | Very High |
| Define predictive interface design standards for a product team — visualization types by prediction category, confidence communication requirements, copy guidelines for predictive states, and a pre-launch checklist for predictive features. | On-the-job activity | Very High |
| Define adaptive interface design standards for a product team: what can adapt by feature type, required documentation format, user control requirements, and the experimentation process for validating new adaptation rules. | On-the-job activity | Very High |

### Questions for self-check

- How do you test whether a user actually understands an AI explanation? — Use comprehension tasks in usability research: ask users to explain in their own words what the system told them, then ask what they would do next. High rates of misinterpretation indicate the explanation pattern needs revision.
- What does recall vs. precision mean for UX design decisions in a predictive product? — High precision means the model is rarely wrong when it flags something — the UX can present flags with confidence. High recall means the model catches most real cases but may have more false positives — the UX should include a verification step before the user acts on a flag.
- What is the organizational risk of deploying adaptive interfaces without user control mechanisms? — Users who feel the interface is changing without their understanding lose trust. In some jurisdictions, profiling-based adaptation requires user consent under GDPR. Without controls, the product also cannot receive signal-level feedback that would improve the model over time.
