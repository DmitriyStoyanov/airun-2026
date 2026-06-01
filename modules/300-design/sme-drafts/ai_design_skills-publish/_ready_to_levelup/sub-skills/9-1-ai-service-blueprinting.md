# AI Service Blueprinting

**Parent skill:** [AI Business Strategy & Service Design](../skills/9-ai-business-strategy.md)
**Entry level:** Awareness

## Description

Two capabilities under one sub-skill, split by skill level:

**(1) Using AI as a drafting tool for classic service blueprints (Scenario A — AI as Tool).** The designer prompts Claude or Codemie with a 1-paragraph business description and receives a 4-swimlane draft (User Actions / Frontstage UI / Backstage Systems / Support Processes), then audits and corrects it. The service itself may have no AI participant; AI is only the drafting accelerator. *Novice-level capability.*

**(2) Designing service blueprints where AI is a service participant (Scenario B — AI as Material).** Extending the classic blueprint with an explicit AI swim lane, usually broken down by the OODA Loop (Observe / Orient / Decide / Act) to show AI decision points, AI-generated outputs, Evidence visibility (UI cues that reveal what the AI is doing), and human-AI handoffs. Needed when AI is part of the product itself. *Intermediate-and-above capability.*

Both capabilities sit under the same sub-skill because both produce a service blueprint and use the same visual vocabulary. The difference is whether AI is the *author* (Novice) or also the *actor inside the blueprinted service* (Intermediate+).

---

## Novice

> You've studied related concepts. No hands-on experience yet — but you can already use AI as a drafting tool for classic service blueprints.
> Maps to: **Awareness** (theoretical) — with applied capability on Scenario A (AI as drafting tool)

### What you should know

- knowledge of what a service blueprint is: a visual diagram with four standard swim lanes — User Actions, Frontstage UI, Backstage Systems, Support Processes — plus a line of visibility separating what the customer sees from what they don't
- ability to use AI as a drafting tool: prompt Claude or Codemie with a 1-paragraph business description, receive a 4-swimlane draft, audit each row before accepting
- knowledge that the audit step is required: AI invents plausible-but-wrong service steps, especially in the Backstage Systems and Support Processes swim lanes
- ability to recognize when a service has an AI participant (decision-maker, content generator, data processor) — and therefore needs the AI swim lane added (Intermediate-level work)

### Practical tasks

| Task                                                                                                                                                                                                                                                                                                                                                              | Type                | Complexity |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- | ---------- |
| Take a familiar business process (e.g. ecommerce checkout, support ticket resolution). Prompt Claude or Codemie with a 1-paragraph description and ask for a 4-swimlane service blueprint draft. Audit each row: did the AI invent steps that don't exist? Did it miss steps that should be there? Save the corrected version with a one-paragraph honesty note. | On-the-job activity | Very Low   |
| Take an existing service blueprint for a process you know. Identify all points where AI is or could be involved. For each point, mark whether it fits in the classic four swim lanes (because the AI is a deterministic data processor) or whether it needs its own AI swim lane (because the AI makes probabilistic decisions affecting service quality).       | On-the-job activity | Very Low   |

### Questions for self-check

- Why is the audit step on an AI-generated service blueprint required? — Because made-up capabilities in the Backstage Systems and Support Processes lanes are the most common error. AI confidently writes plausible steps that don't actually exist in the real service, or that go beyond what the underlying language model can do. Without the audit, the blueprint looks complete but misleads every downstream stakeholder.
- How do you tell whether a service step needs its own AI swim lane vs. fits into a classic lane? — If the step is probabilistic (output varies across the same inputs), affects service quality directly (not just observability), or needs human oversight for failure cases — it belongs in an AI swim lane. If it's deterministic IT processing (rule-based, predictable), it stays in Backstage Systems.

---

## Intermediate

> You have hands-on experience with classic blueprints and can now add the AI swim lane via OODA when AI is a service participant.
> Maps to: **Awareness** (applied with support)

### What you should know

- knowledge of the OODA Loop (Observe / Orient / Decide / Act) as the way to structure the AI swim lane — breaking down each AI participant into four thinking stages so the reasoning is visible, not hidden
- ability to add an AI swim lane to a service blueprint where AI participates: draft via AI prompt, then audit each OODA row against the real language model API's capabilities (made-up capabilities is the most common error)
- ability to annotate **Evidence visibility** — the UX patterns that surface AI's Orient/Decide stages to the user ("checking calendars…", "found 3 conflicts, escalating to your assistant…") — needed for trust UX in user-facing AI services
- ability to annotate AI decision points with failure states: low confidence, AI unavailable, refusal triggered, hallucinated output detected
- knowledge of three complexity tiers for the AI swim lane: (a) single row treating AI as a black box, (b) OODA breakdown for visible reasoning, (c) coordinating multiple AI participants in one blueprint
- ability to tell apart AI as autonomous actor, AI as advisor (human reviews before action), and AI as data processor — each gets a different level of annotation

### Practical tasks

| Task                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Type                | Complexity |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- | ---------- |
| Take a service with an AI participant (e.g. AI onboarding assistant, AI ticket router). Use Claude or Codemie to draft a 5-swimlane service blueprint (4 classic + AI). Then expand the AI swim lane via OODA: Observe / Orient / Decide / Act. Audit each OODA row against the real language model API's capabilities — replace made-up capabilities with realistic ones. Annotate Evidence visibility points and at least three failure states (low confidence, unavailable, refusal). Use FigJam or Miro. | On-the-job activity | Medium     |
| Take the same blueprint and re-cut it through the three complexity tiers: version A (AI swim lane as a single black-box row), version B (OODA breakdown), version C (annotated with Evidence visibility + failure states). Decide which version fits which audience: developer onboarding, exec review, design critique.                                                                                                                                                                                     | On-the-job activity | Low        |

### Questions for self-check

- Why break the AI swim lane down via OODA rather than show AI as a single black-box row? — Showing the AI's stages makes its reasoning visible and reviewable. Each OODA stage has its own failure modes: Observe (data ingestion errors, partial inputs), Orient (made-up context, missing memory), Decide (wrong policy chosen, low-confidence shipping), Act (API failures, partial execution). Without OODA breakdown, the blueprint shows what the AI does but not where it fails — and designing for failure is the core part of trust UX.
- What's the difference between an AI swim lane and a Backstage Systems swim lane? — Backstage Systems is deterministic (if X, then Y; predictable). The AI swim lane is probabilistic (output varies across the same inputs, confidence ranges, refusal modes). It needs Evidence visibility annotations, failure paths, and OODA breakdown that Backstage IT swim lanes don't. Mixing them in one lane hides the probabilistic risk that the team must govern.

---

## Advanced

> You have confident hands-on experience. You can design a complete AI-integrated service blueprint from scratch using OODA discipline and run blueprinting workshops with stakeholders.
> Maps to: **Applied**

### What you should know

- ability to design a complete AI-integrated service blueprint from scratch for a new service: define the customer journey, all human actors, all AI actors (each broken down via OODA), all technical systems, and the interactions between them including failure paths and Evidence visibility surfaces
- ability to run a service blueprinting workshop with stakeholders (product, operations, engineering, ML) to co-create an AI service blueprint and surface mismatched assumptions about what the AI will do at each OODA stage
- ability to use the blueprint to spot service design risks: AI decision points without human oversight, single points of failure across multiple AI participants, customer-facing impacts of AI unavailability, missing Evidence visibility for trust-critical interactions
- ability to version AI service blueprints and maintain them as the AI system evolves — tracking which AI capabilities are live, in development, or retired; refreshing OODA breakdown when the model API changes

### Practical tasks

| Task                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Type                | Complexity |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- | ---------- |
| Design a full AI service blueprint for an AI-assisted claims processing service. Include: the customer journey (three to five stages), the frontstage agent actions, the AI swim lane with OODA breakdown (document ingestion, data extraction, risk scoring, draft decision), the backstage compliance review swim lane, Evidence visibility at every customer-facing AI step, and failure paths for each OODA stage of each AI decision point.                                     | On-the-job activity | High       |
| Run a 90-minute AI service blueprinting workshop with six stakeholders for a planned AI feature expansion. Prepare the workshop template (5 swim lanes, OODA-ready AI lane), the facilitation guide, and the synthesis method. Produce a draft blueprint from the workshop output and a list of five design risks identified during the session.                                                                                                                                     | On-the-job activity | Medium     |

### Questions for self-check

- How do you use a service blueprint to spot where a service design relies too heavily on AI without enough human oversight? — Look for AI decision points where the OODA Decide stage has no human review step between AI output and the customer-facing action, no fallback path when the AI is wrong, and no escalation mechanism when confidence is low. Mark each such point as a governance gap. In high-stakes services (finance, healthcare, legal), any irreversible customer-facing AI decision without a human review step is a risk that must be resolved before launch.
- What does a service blueprint show about AI integration that a user journey map does not? — A user journey map shows the customer's experience and emotional response. A service blueprint shows the operational reality behind the experience: who does what, in what sequence, using what systems. For AI integration, this means the blueprint shows the backstage AI decision logic (via OODA), the human-AI handoff protocol, the Evidence visibility surfaces, the data flows that feed the AI, and the failure modes that are invisible to the customer but affect service delivery.

---

## Expert

> You have expert knowledge, define org-wide standards, and can tutor others.
> Maps to: **System**

### What you should know

- ability to define the AI service blueprinting standard for an organization: notation conventions for AI actors and OODA stages, the required failure state coverage, Evidence visibility requirements per AI surface type, the governance review gate for AI decision points, and the maintenance cadence for live blueprints
- ability to use AI service blueprints to communicate service design strategy to C-level and operations leadership — translating blueprint content into business risk and investment language
- ability to build organizational capability in AI service blueprinting: train teams on OODA breakdown, define the tooling standard, and create a library of reference blueprints by service type
- ability to assess AI service blueprints from external partners or vendors for adequacy of human oversight, OODA-stage failure coverage, Evidence visibility, and regulatory compliance

### Practical tasks

| Task                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Type                | Complexity |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------- | ---------- |
| Write an AI service blueprinting standard for a service design organization. Define: the AI actor notation conventions, OODA breakdown guidelines, the mandatory layers (customer, frontstage, AI, backstage, systems), the required failure state annotations, Evidence visibility requirements per surface type, the governance review criteria for AI decision points, the version control protocol, and the review cadence after model updates.                       | On-the-job activity | Very High  |
| Assess a service blueprint submitted by a technology partner for an AI-powered operations workflow. Score the blueprint on: AI actor completeness, OODA-stage coverage, failure state coverage per stage, human oversight adequacy for each AI decision point, Evidence visibility for user-facing AI interactions, and data flow clarity. Produce a written assessment with a recommended/not recommended decision and a list of required changes.                       | On-the-job activity | High       |

### Questions for self-check

- How do you communicate an AI service blueprint to a C-level audience that doesn't know service design notation? — Translate the blueprint into a business risk narrative. For each AI decision point without adequate oversight at the OODA Decide stage, state the business risk in financial or operational terms: "If the AI misroutes 3% of claims at the Decide stage, the operations team handles 150 additional escalations per week at an estimated cost of X." For each failure path without a defined fallback, state the customer impact. Use the blueprint as your evidence base, not your presentation format.
- What is the governance role of an AI service blueprint in an organization — beyond design? — The blueprint becomes a living governance document: it records what the AI does at each OODA stage, who is accountable at each decision point, what the escalation path is for failures, and what Evidence visibility the user sees. Legal and compliance use it to assess regulatory exposure. Operations use it to plan staffing for AI oversight roles. Incident response teams use it to trace the root cause of a service failure. A maintained, accurate AI service blueprint is an operational artifact as much as a design artifact.
