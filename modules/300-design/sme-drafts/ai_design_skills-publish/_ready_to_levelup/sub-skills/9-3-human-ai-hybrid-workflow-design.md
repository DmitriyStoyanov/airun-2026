# Human-AI Hybrid Workflow Design

**Parent skill:** [AI Business Strategy & Service Design](../skills/9-ai-business-strategy.md)
**Entry level:** Applied

## Description

Designing workflows where humans and AI share clear roles and control points. Human-AI Hybrid Workflow Design says who does what in each step of a process — the AI's responsibilities, the human's decision rights, the conditions that trigger a handoff in either direction, and the control points where humans can inspect, override, or stop AI actions.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what a hybrid workflow is: a business process in which AI performs defined steps and humans perform defined steps, with explicit handoff rules between them
- ability to identify the three primary human-AI division of labor models: AI automates, human reviews; AI advises, human decides; human initiates, AI executes
- ability to recognize where hybrid workflow design is appropriate vs. where full automation or full human execution is more appropriate
- knowledge of what a control point is: a designated moment in a workflow where a human reviews, approves, or overrides an AI action before it proceeds

### Practical tasks

| Task                                                                                                                                                                                                                                                                                                                             | Type                | Complexity |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- | ---------- |
| Map one business process you are familiar with (e.g. invoice approval, content review, customer onboarding). Identify five steps in the process and classify each: should this step be done by AI only, human only, or AI with human review? Write a rationale for each classification                                           | On-the-job activity | Very Low   |
| Find two real-world examples of human-AI hybrid workflows — one that works well and one that has been publicly reported as problematic (e.g. a content moderation failure, an automated hiring bias case). Compare: how the roles were divided, where control points were or were not placed, and what the design implication is | On-the-job activity | Very Low   |

### Questions for self-check

- What criteria determine whether a step in a workflow should be given to AI, to a human, or designed as a shared control point? — Key criteria: reversibility of the decision (irreversible decisions require human control), stakes of error (high-stakes errors require human review), frequency (high-volume repetitive tasks suit AI automation), ambiguity tolerance (highly ambiguous inputs require human judgment), and regulatory requirement (some decisions must by law be made or reviewed by a human).
- What is a control point and what must it provide to the human reviewer? — A control point is a designed pause in the workflow where a human can inspect the AI's action before it takes effect. For a control point to function, it must provide: the AI's proposed action, the reasoning or evidence behind it, the confidence level, the consequence of approving vs. rejecting, and a clear approve/reject interface. A control point that shows the proposed action without context is functionally unusable.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to design a hybrid workflow diagram for one business process: map each step with a role label (AI / Human / AI + Human Review), the handoff triggers, and the control points
- ability to design the control point UI: the screen a human reviewer sees when the AI has completed a step and is waiting for approval — with all context, a clear action choice, and a response time expectation
- ability to identify workflow design anti-patterns: control points added purely for compliance without enabling genuine review, automation without escalation path, and workflows that assign AI to steps requiring genuine contextual judgment
- knowledge of how to document a hybrid workflow design for engineering handoff: the decision logic for each handoff trigger and what data passes between AI and human at each control point

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a hybrid workflow for an AI-assisted content review process (e.g. AI flags potentially violating content, human reviewer decides). Create a workflow diagram showing: AI step, handoff trigger, human control point UI, approve/reject paths, and escalation path for ambiguous cases. Use FigJam or a Figma diagram | On-the-job activity | Medium |
| Design the control point UI screen for a human reviewer in the workflow above. Include: the content flagged, the AI's flag reason, the confidence level, the policy violation category the AI detected, the approve/reject action buttons, and the "escalate for second review" option. Annotate Figma with the data the AI must provide to populate each field | On-the-job activity | Low |

### Questions for self-check

- How do you design a control point that enables genuine human review rather than rubber-stamp approval? — Provide enough context to make an independent judgment: show the input the AI received, not just the AI's conclusion; show the evidence or rules the AI applied; show the confidence level and any flags the AI raised about its own certainty. Impose a light cognitive load: no more than three decisions per control point, with the highest-stakes decision as the primary action. Avoid designs where the default action (e.g. the pre-checked option) is always approval.
- What is the risk of placing too many control points in a hybrid workflow? — Excessive control points recreate the pre-automation workload while adding the overhead of reviewing AI outputs, eliminating the efficiency gain. They also train reviewers to approve quickly without reading, which degrades the quality of review over time. Control points should be placed at genuinely consequential moments — where the AI's error would cause significant harm — not at every AI action.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design a full hybrid workflow system for a complex business process: multiple AI actors, multiple human roles, dynamic handoff triggers based on confidence threshold, and a complete failure path map
- ability to run a workflow design workshop with operations, product, and ML stakeholders to agree on the division of labor and the control point placement for a new AI feature
- ability to write the functional specification for a hybrid workflow: the decision logic for each handoff trigger, the data schema at each control point, the escalation rules, and the monitoring metrics
- ability to evaluate an existing hybrid workflow for design weaknesses: control points that do not enable genuine review, handoff triggers that are miscalibrated, or AI steps that are producing excessive escalations

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a complete hybrid workflow for an AI-powered loan application review process. Define: the AI pre-screening step (eligibility scoring), the confidence-based handoff trigger (below X score goes to junior underwriter, below Y score goes to senior underwriter), the control point UI for each reviewer role, the decision audit trail requirement, and the exception path for regulatory hold | On-the-job activity | High |
| Audit an existing hybrid workflow used in production. Measure: the percentage of AI actions that trigger a human control point (escalation rate), the average review time at each control point, and the override rate (how often humans change the AI's recommendation). Identify one calibration problem and one design problem in the current workflow and propose a fix for each | On-the-job activity | Medium |

### Questions for self-check

- How do you calibrate the handoff trigger threshold in a hybrid workflow? — Start with the domain expert's judgment about what confidence level is too low to act on autonomously. Run the workflow in shadow mode (AI makes a decision, human makes a decision independently) and compare. Adjust the threshold until the AI handles the cases the expert agrees are clear-cut and escalates the cases the expert says require judgment. Revisit the threshold quarterly as the model improves or the input distribution changes.
- What should you do when a hybrid workflow audit reveals that the human override rate is very low — humans almost always accept the AI's recommendation? — Investigate whether this reflects genuine AI quality or review fatigue. Interview reviewers: are they trusting the AI because it is usually correct, or because reviewing is difficult and approving is easier? If it is the latter, redesign the control point to make meaningful review faster and more legible. If it is the former, consider raising the autonomy threshold — the workflow may have more control points than the current AI quality requires.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define the hybrid workflow design standard for a product organization: the classification criteria for AI autonomy levels, the mandatory control point coverage for each autonomy level, and the governance review process for new workflows
- ability to evaluate a portfolio of hybrid workflows for systemic design problems: over-automated decisions, control points placed at the wrong moments, and accountability gaps
- ability to translate regulatory requirements for human oversight in automated decision-making into concrete hybrid workflow design specifications
- ability to coach product and service design teams on hybrid workflow methodology and review their workflow designs against the organizational standard

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write a hybrid workflow design standard for a product organization. Define: the AI autonomy classification (Fully Automated / AI with Notification / AI with Approval Required / AI Advisory Only), the control point design requirements for each class, the governance review criteria before a workflow is changed from Approval Required to Fully Automated, and the post-launch monitoring requirements | On-the-job activity | Very High |
| Review four hybrid workflow designs submitted by product teams for approval before launch. Score each on: control point placement adequacy, handoff trigger calibration documentation, failure path completeness, and accountability clarity (is it clear who is responsible for each AI decision type?). Produce written approval or required changes for each | On-the-job activity | High |

### Questions for self-check

- What is the accountability structure of a hybrid workflow and who is responsible when a human-approved AI decision causes harm? — The human who approved the AI's action at the control point is accountable for that decision — this is the legal and ethical basis for HITL design. The organization is accountable for the quality of the control point design: did it provide the reviewer with adequate information and time to make a genuine decision? A control point that rubber-stamped an AI recommendation because the design made genuine review impossible shifts accountability back to the design team.
- How do you prevent hybrid workflows from becoming fully automated over time as teams lose confidence in the control points? — Set explicit policy: define which AI actions require permanent human control regardless of model confidence improvement, because the stakes of the decision make human accountability non-negotiable. For other control points, define the quality threshold and time period that must be demonstrated before autonomy level can be elevated, and require a formal review with documented evidence before any change. Treat de-automating (adding back a control point) as equally valid as automating, and create a safe path for operations teams to request it.
