# Experience Telemetry & AI Feedback

**Parent skill:** [AI Feedback Loop Design](../skills/7-ai-feedback-loop-design.md)
**Entry level:** Awareness

## Description

Designing user-facing telemetry on AI outputs — both explicit affordances (thumbs up/down widgets, ratings, correction inputs, error report buttons) and implicit behavioral signals (copy rate, regenerate clicks, edit distance, dwell time) — and routing the captured data to teams responsible for model evaluation and improvement. The combined design surface must collect rich quality and training signal without disrupting the user's primary task.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of why telemetry mechanisms are placed on AI outputs — how they differ from generic product analytics and what they contribute to model improvement
- ability to distinguish explicit affordances (deliberate user action: thumbs up/down, star ratings, correction inputs, report buttons) from implicit behavioral signals (inferred from behavior: copy rate, regenerate clicks, dwell time, edit distance)
- ability to identify where explicit feedback is absent in an AI product and explain why its absence is a gap
- knowledge of what happens to feedback and behavioral data after it is captured — how it flows into model evaluation, drift detection, or retraining pipelines

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Review three AI products (e.g. ChatGPT, Gemini, GitHub Copilot) and document both explicit and implicit telemetry each provides. For each: what explicit components are shown, when they appear, what behavioral events are tracked (regenerate, copy, edit), and what is mandatory vs. optional | On-the-job activity | Very Low |
| Sketch (pen and paper or low-fi Figma) two alternative telemetry concepts for one AI output type you work with. Compare them: which collects more specific explicit signal, which captures richer behavioral signal, which is less disruptive to the user's main task | On-the-job activity | Very Low |

### Questions for self-check

- What is the difference between explicit and implicit feedback on AI outputs? — Explicit feedback is a deliberate user action — clicking thumbs down, submitting a rating, typing a correction. Implicit feedback is inferred from behavior — whether the user kept or deleted the AI output, how quickly they moved on, whether they regenerated the response. Explicit feedback is more signal-rich per event; implicit feedback is higher volume and requires no user effort. A robust telemetry layer uses both together.
- Why does a thumbs up/down alone often produce low-quality training signal? — Binary feedback does not tell the model why the output was good or bad. A thumbs down on a code suggestion could mean: wrong language, wrong logic, correct but over-engineered, or correct but poorly formatted. Without a follow-up category or comment — or accompanying behavioral signal (did the user regenerate? edit? copy?) — the signal cannot be acted on precisely by the ML team.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to design an explicit feedback component in Figma: thumbs up/down with optional follow-up category selection and a free-text field
- ability to specify which implicit signals to track alongside the explicit component (regenerate rate, copy rate, edit distance, dwell time) and how they complement the explicit signal
- ability to design the confirmation state after a user submits feedback: acknowledgment copy, visual change to the feedback button, and optional "undo" affordance
- ability to write feedback prompt copy that is specific to the AI output type — not generic ("Was this helpful?") but targeted ("Did this summary capture the key decisions?")
- knowledge of when to show explicit feedback UI inline vs. on hover vs. after a delay, based on the user's task flow and what implicit signals are already being captured passively

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a full telemetry layer for an AI-generated email draft feature. Include: the explicit component (default state inline below the draft, hover-activated state, thumbs down expanded state with four category options, free-text optional comment, submission confirmation) AND the implicit event spec (copy event, regenerate event, edit event, dwell time threshold). Annotate the event map for the analytics team | On-the-job activity | Medium |
| A/B test two feedback prompt phrasings for the same AI feature. Write the copy for each variant, define the hypothesis (which will get higher engagement), and describe how you would measure success after two weeks in production — including both explicit response rate and implicit behavioral deltas | On-the-job activity | Low |

### Questions for self-check

- How do you decide how many follow-up categories to offer after a thumbs down? — Offer enough categories to separate the major failure modes for that specific output type — typically three to five. More than five categories increases abandonment; fewer than three produces data too coarse to act on. Categories should map to actionable fix types: factual error, tone issue, format issue, missing information, irrelevant response.
- What is the risk of making explicit feedback too prominent in the UI? — Overly prominent feedback mechanisms interrupt the user's primary task and signal that the product is unreliable. Users begin rating outputs as a performance rather than a genuine signal. Explicit feedback should be present and accessible but not demanding — visible on hover or as a small secondary affordance. Implicit signals fill the volume gap without interrupting flow.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design a combined telemetry system that serves both the user's need to correct AI output and the team's need for structured signal — resolving the tension between UX simplicity and data richness
- ability to specify the unified data schema covering explicit feedback events AND implicit behavioral events: what fields are captured, what is mandatory vs. optional, how they map to model evaluation categories
- ability to design telemetry UI and tracking that adapts based on the user's engagement history — reducing explicit prompts for users who rarely provide feedback, increasing reliance on implicit signal capture
- ability to run a usability test on the telemetry layer to measure whether users understand explicit affordances and whether implicit tracking captures intended behaviors without surveillance discomfort

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design an adaptive telemetry system for an AI writing assistant. Define: the default explicit component, the expanded state for engaged users (additional category options and comment), the suppressed state for users who have provided ten or more ratings, the triggered state when the AI detects a potential error (proactive feedback request), AND the implicit event schema (regenerate, copy, edit, accept, abandon) with thresholds. Write the unified data schema for downstream analytics | On-the-job activity | High |
| Design a high-stakes telemetry flow for an AI output in a regulated context (e.g. AI-generated legal clause or medical recommendation). The flow must capture: the specific issue, the user's correction, the user's confidence in their correction, the context in which the AI output appeared, AND the implicit signal of whether the user kept or rewrote the output. Ensure the explicit flow adds no more than three user actions to the primary task | On-the-job activity | Medium |

### Questions for self-check

- How do you design telemetry that collects data useful for model retraining without becoming a data-entry burden? — Design for the minimal structured signal the ML team needs. Use category selection (not free text) for the first level of explicit specificity. Reserve free text for an optional enrichment step. Use interaction data (regenerate clicks, copy rate, edit distance) to supplement explicit feedback at high volume. The goal is a lightweight explicit signal combined with rich behavioral data, not a comprehensive survey.
- What should the handoff specification for a telemetry component include beyond the visual design? — The explicit event triggered by each user action, the implicit events captured passively, the fields per event, which fields are required vs. optional, null handling when a user clicks thumbs down and closes without submitting a category, retention period for raw data, the endpoint each event is routed to, and the privacy/consent layer for behavioral tracking.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to design the telemetry data architecture for a product: define the taxonomy of feedback categories, the unified event schema (explicit + implicit), routing from UI to ML pipeline, and governance of how signals are used in retraining
- ability to evaluate a product's telemetry coverage — what percentage of AI outputs are covered by explicit and implicit instrumentation, response rates, data quality — and produce an improvement roadmap
- ability to set standards for telemetry across a product or organization, including placement rules, copy guidelines, behavioral tracking ethics, and data quality requirements
- ability to coach teams on designing telemetry systems that are simultaneously user-friendly, scientifically valid as training signal, and compliant with privacy expectations

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design the telemetry taxonomy for a product with five AI feature types (generated text, ranked results, predicted values, image generation, automated decisions). For each: define the explicit feedback categories, the implicit behavioral events tracked, the unified data schema, the mapping to model evaluation metrics, and the quality threshold for including signals in retraining | On-the-job activity | Very High |
| Audit the telemetry system for an existing AI product. Measure: explicit feedback coverage (% of AI outputs with a feedback affordance), response rate (% of users who submit feedback), implicit tracking completeness (% of expected behavioral events captured), and data quality (% of submissions with actionable signal beyond binary). Produce a prioritized improvement plan | On-the-job activity | High |

### Questions for self-check

- What is the relationship between telemetry design and the quality of RLHF / fine-tuning training data? — The telemetry UI determines the quality and specificity of the signal used for training. A binary thumbs up/down produces preference pairs but no ranking signal. A well-designed comparison UI (showing two outputs and asking the user to select the better one) produces richer preference data. Implicit signals (regenerate rate, edit distance) supplement explicit signal at scale. The designer must understand what signal format the ML team needs and design the telemetry layer to collect it.
- How do you evaluate whether a telemetry system is working? — Measure four things: response rate (are users submitting explicit feedback? are implicit events firing?), signal quality (are submissions actionable — do they include category or correction data?), distribution (is signal spread across output types or concentrated in edge cases?), and impact (has the ML team used the signal in a retraining cycle and measured a quality improvement?). A telemetry system that collects data no one acts on has zero value.

---

**Consolidation history (2026-05-15):** This sub-skill consolidates two former sub-skills that shared the same user-facing telemetry work: former 7-1 Explicit AI Feedback UI + 7-3 Implicit AI Behavioral Tracking. Both produced the same artifact (annotated UI frame + event spec), used the same toolchain (Figma + analytics platform), and were typically performed together in the same product sprint. Level Descriptions merged from former 7-1 with implicit-signal integration; semantic rewrite pending review. Old cards preserved at [`40_Archive/sub-skills-archives/20260515-skill-7-consolidation/`](../../../40_Archive/sub-skills-archives/20260515-skill-7-consolidation/).
