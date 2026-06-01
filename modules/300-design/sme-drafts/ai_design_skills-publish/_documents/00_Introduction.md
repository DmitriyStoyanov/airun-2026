# Introduction to AI Skills: Managing the Probabilistic Material

## The Shift: From Concrete to Biomaterial

When establishing a new AI Design Competency Matrix, the most common resistance from senior design practitioners is a cognitive one: *Why do we need a separate universe of skills when we already possess a mature, industry-proven UX process spanning Discovery, Analysis, Ideation, Prototyping, and Validation?*

The answer is fundamental: We are not artificially reinventing the design pipeline; we are adapting to a profound shift in the physics of our core design material.

Traditional UX design operates on **deterministic material**. If a user interacts with a system and triggers action "A," the interface and logic guarantee a predictable, hard-coded screen or state "B." The classic design process was engineered precisely to discover, refine, and polish these fixed, linear, and predictable paths.

AI design, conversely, operates on **probabilistic material**. When a user submits an instruction or prompt "A," the underlying model does not execute a static line of code. Instead, it generates a statistical inference. The output could be a highly accurate response "B," an alternative variation "C," a completely fabricated hallucination, or an abrupt refusal triggered by safety alignment layers.

```
[Traditional UX: Deterministic]
User Input A ───► Static Code Logic ───► Guaranteed Output B

[AI UX: Probabilistic]
                                       ┌───► Accurate Response B
User Input A ───► Statistical Model ───┼───► Alternative Variation C
                                       ├───► Model Hallucination
                                       └───► Safety Guardrail Refusal
```

Imagine an architect who has spent 15 years mastering the craft of building beautiful, stable structures out of concrete and steel. Suddenly, they are tasked with building structures out of a living biomaterial—an organism that breathes, reacts to the environment, shifts its weight, and grows dynamically on its own. The architect still needs to engage in "Prototyping" and "Structural Validation," but their traditional blueprints, stress-test formulas, and static toolsets will completely fail. They require entirely new competencies to manage, constrain, and harness this living material.

The AI Design Matrix functions as a critical **methodological overlay** that activates on top of the traditional UX lifecycle the moment a probabilistic algorithm is introduced. To dismantle cognitive overload and make these sub-skills actionable, we must clearly isolate two distinct operational paradigms: **AI as a Tool** versus **AI as a Material**.

---

## The Two Core Framework Scenarios

To systematically apply the matrix without overwhelming a design organization, all project scopes must be triaged into one of two scenarios:

* **Scenario A: AI-Augmented Delivery (AI as a Tool):** The objective is to design a classic, deterministic product (e.g., a standard enterprise logistics dashboard) with no AI features under the hood. Algorithms are used strictly behind the scenes as an "exoskeleton" to automate the designer's routine work, maximize speed, and eliminate manual overhead.
* **Scenario B: AI-Native Product Design (AI as a Material):** The objective is to architect an environment driven by probabilistic engines (e.g., an autonomous multi-agent dispatch assistant). The designer is directly responsible for shaping how the algorithm behaves, how it responds to failure, how it communicates uncertainty, and how it collaborates with human operators.

---

## Scenario A: AI-Augmented Delivery Pipeline (AI as a Tool)

In this scenario, the traditional UX pipeline remains structurally untouched. The designer operates as a linear executor but utilizes generative AI to radically accelerate delivery. The cognitive load is low, and a targeted subset of sub-skills activates at each phase:

### 1. Discovery & Analysis Phase

* **[3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md):** The designer bypasses manual, surface-level research methods. They draft advanced semantic prompts to extract competitor landscape summaries, synthesize raw user interview transcripts, or clean up unstructured domain data into clean content briefs.
* **[3-4 AI Information Architecture](../_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md):** When AI is used to process large volumes of discovery material, this sub-skill structures the outputs — tagging interview themes, organizing competitive intelligence, building a taxonomy of user pain points — so that synthesized research is navigable and reusable across the project team.
* **[3-2 AI Semantic Risk Assessment](../_ready_to_levelup/sub-skills/3-2-ai-semantic-risk-assessment.md):** After using AI to synthesize research, this sub-skill evaluates whether the AI-generated summaries, competitor analyses, or generated copy introduce semantic risks — biased framings, legally sensitive claims, or confidentiality leaks — before that material enters project documentation or client deliverables.

### 2. Ideation & Prototyping Phase

* **[2-1 AI-Generated Assets](../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md):** The designer leverages AI image / asset generators (Midjourney, Firefly, Figma AI asset features) to produce mood-board imagery, illustrations, icons, dummy data, and copy. Crucially, they apply the *Audit* dimension of this sub-skill — reviewing AI-generated assets for brand fit, technical quality, accessibility, and IP / provenance risk before they enter the design file.
* **[2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md):** Applies when the designer generates full UI / screens (Day 1 / greenfield) with tools like Figma Make, Lovable, Builder.io, or v0 — and audits the output against the design system, accessibility, state coverage, and content edge cases. Industry term: "Generative UI" / "GenUI". Day 2 production-connected iteration → [4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md).
* **[2-6 Design System AI Automation](../_ready_to_levelup/sub-skills/2-6-design-system-ai-automation.md):** Uses AI tools (Figma Make, Figma AI) to generate component variants, documentation drafts, and design token updates at scale; accelerates design system contributions without requiring manual Figma work for each variant across a project.

### 3. Validation Phase

* **[8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md):** Before allocating budget to live user recruitment, the designer feeds their early interactive wireframes into simulated AI-user models. This rapid testing loop surfaces obvious informational hierarchy issues or navigational dead-ends within minutes.

### 4. Delivery Phase

* **[4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md):** The designer automates the handoff process. Instead of manually drawing redlines, measuring paddings, and writing extensive spec sheets, they use AI documentation extensions to analyze the final Figma frames and instantly generate exhaustive, clean documentation sets.
* **[4-2 AI User Stories & Acceptance Criteria](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md):** Complements handoff specs with behavior-bound acceptance criteria — defining expected output quality thresholds, fallback behavior contracts, and edge-case conditions that engineering verifies before shipping even a minor AI-assisted feature.
* **[3-3 Prompt Library Governance](../_ready_to_levelup/sub-skills/3-3-prompt-library-governance.md):** By delivery, the project accumulates a set of prompts used across discovery, generation, and documentation phases. This sub-skill versions, reviews, and archives them — preventing prompt drift and ensuring the team can reproduce or audit any AI-generated artifact from the project.
* **[2-7 AI UX Debt Measurement](../_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md):** Tracks the Edit Distance between AI-generated design artifacts and their human-corrected final forms across the project lifecycle; surfaces which AI tools are creating hidden rework and provides a quality baseline for future engagements using the same toolset.
* **[2-5 AI Bypass Policies](../_ready_to_levelup/sub-skills/2-5-ai-bypass-policies.md):** Designs the workflow fallback for when AI tooling is unavailable or produces unusable output at a critical delivery gate; ensures the project team remains unblocked without a single point of failure in the AI-assisted pipeline.

---

## Scenario B: AI-Native Product Design Lifecycle (AI as a Material)

When the product itself is driven by probabilistic AI, a traditional design approach introduces massive operational and business risks. The designer must step into the role of a systems architect. The full density of the AI Matrix activates, embedding specialized sub-skills chronologically across the product lifecycle:

```
┌────────────────────────────────────────────────────────────────────────┐
│               SCENARIO B: AI-NATIVE LIFECYCLE TIMELINE                   │
└────────────────────────────────────────────────────────────────────────┘
     │
     ├── 0. GOVERNANCE & COMPLIANCE FOUNDATION (continuous)
     │    ├── 1-2 AI Trust & Guardrail Design
     │    ├── 1-3 Responsible AI Governance
     │    └── 6-2 AI Risk & Compliance Audit
     │
     ├── 1. DISCOVERY & VIABILITY
     │    ├── 9-5 AI Business Case & ROI Strategy
     │    ├── 1-1 AI Feasibility Assessment
     │    ├── 3-5 AI Data Readiness
     │    ├── 9-2 AI-Driven Process Modernization
     │    └── 9-7 AI Transformation Strategy [Tier 2]
     │
     ├── 2. ANALYSIS & OPERATIONAL ARCHITECTURE
     │    ├── 9-1 AI Service Blueprinting
     │    ├── 9-3 Human-AI Hybrid Workflow Design
     │    ├── 9-4 Human-Agent Teaming Strategy
     │    ├── 5-4 Agentic Governance & Monitoring [Tier 2]
     │    ├── 5-5 Multi-Agent System Orchestration [Tier 2]
     │    └── 9-6 Agentic Enterprise Architecture [Tier 2]
     │
     ├── 3. IDEATION & INTERACTION PARADIGMS
     │    ├── 5-1 Conversational Happy-Path Design
     │    ├── 5-2 Conversational Sad-Path Design
     │    ├── 5-3 Multimodal AI Experience Design
     │    ├── 3-4 AI Information Architecture
     │    ├── 3-6 AI Content Governance
     │    ├── 3-2 AI Semantic Risk Assessment
     │    └── 2-5 AI Bypass Policies
     │
     ├── 4. PROTOTYPING, TRUST & SAFETY UI
     │    ├── 2-3 Explainable & Predictive AI UX
     │    ├── 6-1 AI Trust UI Patterns
     │    ├── 6-3 AI Safety & Defensive Design
     │    ├── 2-4 AI Behavioral Prototyping
     │    ├── 2-2 Generative UI (GenUI) Design
     │    └── 3-3 Prompt Library Governance
     │
     ├── 5. VALIDATION, TRUST CALIBRATION & TELEMETRY
     │    ├── 8-1 AI UX Evaluation Methods
     │    ├── 8-3 AI Red-Teaming & Edge Case Analysis
     │    ├── 8-4 AI Trust & Over-Reliance Measurement
     │    ├── 8-2 Synthetic Persona Testing
     │    ├── 7-1 Experience Telemetry & AI Feedback
     │    ├── 8-5 Continuous AI UX Evaluation
     │    └── 8-6 ML-UX Metric Alignment
     │
     └── 6. SPEC-DRIVEN DELIVERY
          ├── 4-1 Agent-Ready Handoff
          ├── 4-2 AI User Stories & Acceptance Criteria
          ├── 4-3 Agent-Driven Design
          ├── 4-4 AI-Augmented CI/CD Workflow
          ├── 2-6 Design System AI Automation
          ├── 2-7 AI UX Debt Measurement
          ├── 7-2 AI Performance & Compliance Dashboards
          ├── 7-3 HITL Interface Design [Tier 2]
          └── 7-4 Enterprise AI Feedback Architecture [Tier 2]
```

### Phase 0: Governance & Compliance Foundation

*(Runs in parallel from project kick-off — not a discrete sequential step.)*

This phase is not sequential — it activates at the start of the engagement and governs every downstream decision. Before any screen is designed or architecture committed, the product's regulatory standing, trust model, and ethical constraints must be established. Skipping this phase is the single most common root cause of AI product re-scopes and compliance failures.

* **[1-2 AI Trust & Guardrail Design](../_ready_to_levelup/sub-skills/1-2-ai-trust-and-guardrail-design.md):** Establishes the behavioral rules and trust boundaries for the AI system before implementation begins — what the AI is permitted to do autonomously, how it must express uncertainty, what disclosure patterns are mandatory, and what constitutes an unacceptable output that must be blocked or routed to a human.
* **[1-3 Responsible AI Governance](../_ready_to_levelup/sub-skills/1-3-responsible-ai-governance.md):** Maps the product's regulatory environment (EU AI Act risk classification, GDPR data obligations, sector-specific requirements) and locks the project's compliance posture before scope is finalized — preventing design decisions that are compliant today but illegal at launch.
* **[6-2 AI Risk & Compliance Audit](../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md):** Produces the formal, auditable risk assessment artifact that governance and legal stakeholders sign off on; updated at each deployment milestone as the system's capabilities and data exposure expand.

### Phase 1: Discovery & Viability

Traditional discovery maps what users *want*. AI discovery must establish if the data and technology can actually support it.

* **[9-5 AI Business Case & ROI Strategy](../_ready_to_levelup/sub-skills/9-5-ai-business-case-and-roi-strategy.md):** The designer works upfront with product management and finance to define the AI value proposition, ensuring that automating a given workflow balances the high computational costs of model inference — and establishing the post-launch measurement framework from the start.
* **[1-1 AI Feasibility Assessment](../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md):** The designer maps user pain points against real model capabilities, discarding features that sound compelling but require theoretical technology or introduce unacceptable legal risks.
* **[3-5 AI Data Readiness](../_ready_to_levelup/sub-skills/3-5-ai-data-readiness.md):** The designer conducts a semantic audit of the client's existing data infrastructure. If the client wants a personalized assistant but their underlying database lacks structural consistency or semantic tags, the designer flags this data gap before a single screen is drawn.
* **[9-2 AI-Driven Process Modernization](../_ready_to_levelup/sub-skills/9-2-ai-driven-process-modernization.md):** Maps the existing business processes the AI system will transform and produces a phased modernization plan — defining which processes are redesigned, which are automated, and which remain human-owned. Activated in Discovery to align business and technology stakeholders on the scale of organizational change before design work begins.
* **[9-7 AI Transformation Strategy](../_ready_to_levelup/sub-skills/9-7-ai-transformation-strategy.md):** *(Tier 2)* When the engagement is a multi-year AI transformation program, the strategy roadmap and board-level framing are authored by a Tier 2 AI Strategy Consultant at this phase; the design team works within this strategic frame for all subsequent delivery.

### Phase 2: Analysis & Operational Architecture

Instead of mapping an isolated user journey, the designer maps a collaborative human-machine ecosystem.

* **[9-1 AI Service Blueprinting](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md):** The designer authors an extended service blueprint where the AI model is treated as a fully fledged, non-deterministic actor with its own dedicated swimlane, charting its backend dependencies, inference times, and operational control points.
* **[9-3 Human-AI Hybrid Workflow Design](../_ready_to_levelup/sub-skills/9-3-human-ai-hybrid-workflow-design.md):** The designer explicitly specifies task-level handoff logic: exactly what steps the AI handles autonomously, where the human holds final decision rights (Human-in-the-Loop), and what clear conditions trigger a manual override.
* **[9-4 Human-Agent Teaming Strategy](../_ready_to_levelup/sub-skills/9-4-human-agent-teaming-strategy.md):** Goes one level deeper than hybrid workflow design: defines the organizational framework for how human team capacity is reshaped by AI agents — role evolution, escalation authority, performance accountability, and change management implications. Critical for enterprise deployments where AI replaces or augments significant portions of a human team's responsibilities.
* **[5-4 Agentic Governance & Monitoring](../_ready_to_levelup/sub-skills/5-4-agentic-governance-monitoring.md):** *(Tier 2)* When the product includes autonomous AI agents, this sub-skill defines their governance architecture — what agents may do unilaterally, what requires human approval, how agent actions are logged and audited, and what conditions trigger mandatory human override.
* **[5-5 Multi-Agent System Orchestration](../_ready_to_levelup/sub-skills/5-5-multi-agent-system-orchestration.md):** *(Tier 2)* Designs the coordination architecture when multiple AI agents hand off tasks to each other — specifying inter-agent communication protocols, context passing, failure handling, and the escalation path when orchestration breaks down. Owned by the Tier 2 AI Experience Architect.
* **[9-6 Agentic Enterprise Architecture](../_ready_to_levelup/sub-skills/9-6-agentic-enterprise-architecture.md):** *(Tier 2)* Enterprise-scale design of how autonomous agent systems co-exist with the organization's IT governance, compliance model, and operational processes; addresses systemic design decisions that span beyond any individual product's scope.

### Phase 3: Ideation & Interaction Paradigms

Linear step-by-step user flows are replaced with probabilistic interaction maps.

* **[5-1 Conversational Happy-Path Design](../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md):** For conversational surfaces, the designer structures complex intent repositories, dialogue trees, and context-retention logic, while simultaneously designing for streaming text delivery and latency states.
* **[5-2 Conversational Sad-Path Design](../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md):** The designer maps the inevitably complex failure flows — graceful refusals when queries fall out-of-scope, low-confidence routing, and seamless transition of control from an agent to a live human operator.
* **[5-3 Multimodal AI Experience Design](../_ready_to_levelup/sub-skills/5-3-multimodal-ai-experience-design.md):** The designer establishes cross-modal orchestration patterns, determining how the system gracefully balances text, voice, camera inputs, and dynamic UI card outputs across a single user session.
* **[3-4 AI Information Architecture](../_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md):** Designs the knowledge structure the AI system retrieves from — RAG taxonomies, content models, agent memory schemas. The quality of this IA directly determines AI output quality, making it a design-side deliverable that precedes prompt engineering, not an engineering afterthought.
* **[3-6 AI Content Governance](../_ready_to_levelup/sub-skills/3-6-ai-content-governance.md):** Defines content policies, output quality standards, and editorial rules for AI-generated text across the product; particularly essential when the product operates multiple AI agents or generates large volumes of customer-facing content where consistency and brand voice must be systematically enforced.
* **[3-2 AI Semantic Risk Assessment](../_ready_to_levelup/sub-skills/3-2-ai-semantic-risk-assessment.md):** Evaluates which topics, phrasings, or response patterns in the model's output space could cause legal, reputational, or safety harm; the assessment feeds directly into conversational flow design — what the AI will and will not say, and what triggers a refusal or HITL escalation.
* **[2-5 AI Bypass Policies](../_ready_to_levelup/sub-skills/2-5-ai-bypass-policies.md):** Designs the graceful degradation paths for when the AI model is unavailable, returns low-confidence outputs, or hits rate limits; ensures the product remains functionally coherent and safe without the AI component active.

### Phase 4: Prototyping, Trust & Safety UI

The interface must shift from showing "perfect data states" to making the system's internal probabilistic confidence readable and gatekeepable.

* **[2-3 Explainable & Predictive AI UX](../_ready_to_levelup/sub-skills/2-3-explainable-and-predictive-ai-ux.md):** The designer creates pattern components that display algorithmic forecasts, risk scores, and factor attributions, ensuring complex statistical probabilities are transparent and actionable for the user.
* **[6-1 AI Trust UI Patterns](../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md):** The designer integrates visible disclosure badges, explicit data provenance/citation panels, and confidence visualizations so users can accurately calibrate how much they should trust a specific generation.
* **[6-3 AI Safety & Defensive Design](../_ready_to_levelup/sub-skills/6-3-ai-safety-defensive-design.md):** The designer builds interface guardrails, explicit confirmation steps for high-stakes AI recommendations, and persistent, fail-safe override mechanics to prevent catastrophic user errors.
* **[2-4 AI Behavioral Prototyping](../_ready_to_levelup/sub-skills/2-4-ai-behavioral-prototyping.md):** To validate these logic layers, the designer builds advanced conditional prototypes that physically mimic the true constraints of live models — including variable response delays, streaming text, and fluctuating confidence scores.
* **[2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md):** The designer prototypes full UI (Day 1 / greenfield) for AI features using Figma Make / Lovable / Builder.io — generating screens that represent the full range of model-output states (happy path, low-confidence fallback, refusal, error) instead of only the average-case mockup. Industry term: GenUI.
* **[3-3 Prompt Library Governance](../_ready_to_levelup/sub-skills/3-3-prompt-library-governance.md):** As prototyping progresses, the prompt library that drives the AI's behavior grows and diversifies. Versioning, review cadence, and rollback procedures for that library become a design-side responsibility to ensure prototype behavior remains consistent with intended production behavior.

### Phase 5: Validation, Trust Calibration & Telemetry

Traditional usability testing checks if an interface is easy to navigate. AI validation checks if the system is safe when it behaves unpredictably.

* **[8-1 AI UX Evaluation Methods](../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md):** Provides the methodological framework for structuring the complete validation program — selecting which evaluation method (heuristic evaluation, usability testing, edge case stress testing, synthetic testing, continuous post-launch evaluation) applies at each milestone, and defining pass/fail criteria for each.
* **[8-3 AI Red-Teaming & Edge Case Analysis](../_ready_to_levelup/sub-skills/8-3-ai-edge-case-error-analysis.md):** The designer stress-tests the prototype by deliberately attacking it with out-of-distribution inputs, adversarial user behaviors, and forced model failures to analyze how catastrophically the experience degrades.
* **[8-4 AI Trust & Over-Reliance Measurement](../_ready_to_levelup/sub-skills/8-4-ai-trust-over-reliance-measurement.md):** The designer structures specific test protocols to measure *over-reliance* — verifying whether users are uncritically accepting wrong or hallucinated AI outputs simply because the interface looks polished and confident.
* **[8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md):** Before committing to live user recruitment, the designer feeds prototype AI flows into simulated AI-user models to rapidly surface intent mismatches, out-of-scope query handling failures, and confidence calibration errors across hundreds of synthetic sessions.
* **[7-1 Experience Telemetry & AI Feedback](../_ready_to_levelup/sub-skills/7-1-experience-telemetry-ai-feedback.md):** The designer embeds explicit (thumbs up/down, edit controls) and implicit (dwell time, copy rates, manual revisions) feedback telemetry into the product. This closes the loop, ensuring user behavior directly routes back into the ML pipeline to retrain and optimize the model.
* **[8-5 Continuous AI UX Evaluation](../_ready_to_levelup/sub-skills/8-5-continuous-ai-ux-evaluation.md):** Extends validation beyond the pre-launch phase into ongoing post-release monitoring; defines the cadence, triggers, and evaluation methods that activate when the model updates, user behavior patterns shift, or new failure modes emerge in production.
* **[8-6 ML-UX Metric Alignment](../_ready_to_levelup/sub-skills/8-6-ml-ux-metric-alignment.md):** Ensures the ML team's performance metrics (precision, recall, latency percentiles) and the UX team's quality metrics (task success rate, trust score, Edit Distance) measure the same underlying outcomes — preventing the ML team from shipping "model improvements" that inadvertently degrade the user experience.

### Phase 6: Spec-Driven Delivery

* **[4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md):** Handoff is no longer a static drop-off. The designer delivers machine-readable specs, structural markdown documentation (`CONTEXT.md`, `SPEC.md`), and rigorous Mermaid state diagrams that constrain and guide AI coding agents to ensure the generated code perfectly matches the intended systemic logic.
* **[4-2 AI User Stories & Acceptance Criteria](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md):** Complements SPEC.md with behavior-bound acceptance criteria — confidence thresholds, refusal trigger conditions, fallback behavior contracts, and latency ceilings that engineering validates before merging each AI feature.
* **[4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md):** Day 2 Design — the designer works alongside AI agents (Claude Code, Cursor, CodeMie) connected to Figma via MCP and to the codebase via Storybook / Code Connect. Iterative production design through CLI/IDE, not only through the Figma canvas.
* **[4-4 AI-Augmented CI/CD Workflow](../_ready_to_levelup/sub-skills/4-4-ai-augmented-cicd-workflow.md):** Integrates AI UX quality checks into the CI/CD pipeline — automated visual regression testing, prompt behavior validation, and spec compliance checks run on every deployment to catch regressions before they reach production.
* **[2-6 Design System AI Automation](../_ready_to_levelup/sub-skills/2-6-design-system-ai-automation.md):** Post-launch design system maintenance: AI generates new component variants, propagates brand updates, and keeps token documentation synchronized as the product evolves — preventing design system debt from accumulating across rapid AI release cycles.
* **[2-7 AI UX Debt Measurement](../_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md):** Tracks Edit Distance between AI-generated code, copy, and UI and their human-corrected production counterparts over time; surfaces model drift, prompt regression, and feature areas where AI assistance is degrading rather than improving quality.
* **[7-2 AI Performance & Compliance Dashboards](../_ready_to_levelup/sub-skills/7-2-ai-performance-compliance-dashboards.md):** Post-launch observability: the designer authors the dashboard specifications that product management, compliance, and operations teams use to monitor AI system health, error rates, and regulatory threshold adherence on an ongoing basis.
* **[7-3 HITL Interface Design](../_ready_to_levelup/sub-skills/7-3-hitl-interface-design.md):** *(Tier 2)* Designs the human-in-the-loop review interfaces used by internal operators to review, correct, and approve AI-generated outputs at scale; relevant when the product includes a human moderation, annotation, or quality-control layer that feeds back into model training.
* **[7-4 Enterprise AI Feedback Architecture](../_ready_to_levelup/sub-skills/7-4-enterprise-ai-feedback-architecture.md):** *(Tier 2)* Designs the enterprise-scale infrastructure for routing user corrections, operational signals, and human-reviewed outputs back into the ML training pipeline; closes the improvement loop at organizational scale rather than project scale.

---

## Conclusion

By mapping the AI Competency Matrix directly onto these two distinct operational paths, the matrix ceases to be an overwhelming index of abstract concepts. It becomes a linear, hyper-practical toolbox. It allows a design organization to protect its delivery speed when using AI as an instrument (Scenario A), while providing the rigorous architectural guardrails required to safely deploy probabilistic systems at scale (Scenario B).
