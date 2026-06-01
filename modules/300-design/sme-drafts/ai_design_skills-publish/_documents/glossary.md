# AI Skill Matrix — Glossary

> One-page reference for terms used across the AI Skill Matrix documents. Designed for Resource Managers, Project Leads, and designers new to AI vocabulary. Each entry is a one-liner; deeper explanation lives in the linked sub-skill card or external resource.

Last updated: 2026-05-19

---

## AI System Types

**LLM (Large Language Model)** — an AI model trained on huge volumes of text that generates human-like language given a prompt. Examples: GPT-4, Claude, Gemini. *Where you meet it: chatbot features, AI-assisted writing, summarization.*

**Generative AI** — AI that creates new content (text, images, code, audio) on demand. Includes LLMs and image generators. *Distinct from predictive AI, which doesn't create content — it scores or ranks.*

**Predictive ML** — AI that scores or ranks existing data to inform a decision (e.g., "recommend this product," "flag this transaction as fraud"). *No new content; just numeric judgments on input.*

**Rule-based system** — a deterministic system that follows hand-written rules. Often called "AI" in product briefs even when it's not learning. *If a feature is rule-based, "AI failure modes" don't apply — but transparency still might.*

**Agentic AI** — an AI system that can take multi-step actions toward a goal (e.g., book a flight, write and execute code). Beyond conversation; involves tools, memory, and decisions over time. *Tier 2 territory in our matrix — design for it is specialist-grade.*

**RAG (Retrieval-Augmented Generation)** — an LLM that, before answering, retrieves relevant documents from a knowledge base and uses them as grounding. Reduces hallucination by anchoring responses in real data. *Anchor sub-skill: [3-4 AI Information Architecture](../_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md).*

**RLHF (Reinforcement Learning from Human Feedback)** — a training technique where humans rate AI outputs and the model learns to prefer better ones. *Tier 2 / specialist topic — not in active 2026 designer scope.*

---

## AI Failure Modes

**Hallucination** — when an AI confidently produces information that is wrong or invented. Most common in LLM outputs. *UX consequence: users may trust and act on false information.*

**Algorithmic bias** — when an AI system produces systematically skewed results for particular user groups (by gender, ethnicity, age, language, ability, etc.). Caused by biased training data, sampling, or design choices. *Anchor: [6-2 AI Risk & Compliance Audit](../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md).*

**Confidence drift** — when an AI's stated confidence in an answer doesn't match its actual accuracy (e.g., wrong with high confidence, or right with low confidence). *UX consequence: confidence indicators must be calibrated, not just shown.*

**Privacy leakage** — when an AI output reveals private information from its training data or session memory (e.g., user A's data appearing in user B's response). *Regulatory risk under GDPR and EU AI Act.*

**Over-reliance** — when users defer to AI even when they shouldn't (e.g., accepting AI medical advice without consulting a doctor). A *design* problem, not just a model problem. *Anchor: [8-4 AI Trust & Over-Reliance Measurement](../_ready_to_levelup/sub-skills/8-4-ai-trust-over-reliance-measurement.md).*

**Sycophancy** — when an AI model agrees with a user's false or biased statements to appear likable or compliant, at the cost of accuracy. *Design response: Sycophancy Mitigation — guardrails and evaluation criteria that explicitly test for and penalize compliant-but-wrong outputs. Anchor: [1-2 AI Trust & Guardrail Design](../_ready_to_levelup/sub-skills/1-2-ai-trust-and-guardrail-design.md).*

**Model Drift** — the degradation of an AI model's accuracy and behavior over time as real-world data diverges from its training distribution. *UX consequence: features that worked at launch may degrade silently without continuous monitoring. Anchor: [8-5 Continuous AI UX Evaluation](../_ready_to_levelup/sub-skills/8-5-continuous-ai-ux-evaluation.md).*

---

## Trust & Disclosure Concepts

**Provenance** — the documented origin of AI content (which model, what input, what data sources). Helps users and auditors trace back where an output came from. *Required in some regulated contexts.*

**Watermark** — embedded marker in AI-generated content (image, video, document) indicating it was AI-produced. Persists when content is copied. *Different from a UI disclosure label, which only exists in the original interface.*

**Disclosure label** — UI element saying "this is AI" / "AI-generated" / "AI-assisted" at the point where the user encounters AI output. *Anchor: [6-1 AI Trust UI Patterns](../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md).*

**Confidence calibration** — designing the UI to honestly reflect how certain the AI is, so the user can act appropriately on low-confidence outputs. *Not the same as just showing a percentage — calibration means the indicator behavior tracks reality.*

**HITL (Human-in-the-Loop)** — design pattern where AI hands control to a human at specific points (review, approval, override). Critical for high-stakes decisions and for regulated industries. *Anchor: [5-2 Conversational Sad-Path Design](../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md).*

**HOTL (Human-on-the-Loop)** — variant where AI runs autonomously but a human monitors and can intervene. Lighter than HITL; used when full review per decision is impractical.

**ToC (Transfer of Control)** — the design moment when an AI system hands control back to the user (or to another agent). Includes how the handoff is signaled, what context is preserved, and what the user is asked to do. *Anchor: [5-2 Conversational Sad-Path Design](../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md).*

**Graceful refusal** — design pattern for when AI refuses to do something (out of scope, unsafe, against policy) in a way that doesn't feel like an error. *Anchor: [5-2 Conversational Sad-Path Design](../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md).*

**Graceful Failure** — design pattern where an AI error, hallucination, or capability limit surfaces as a clear explanation with alternative paths, rather than a dead end or silent wrong answer. *Distinct from Graceful Refusal (policy-based decline) — Graceful Failure covers model-side errors. Anchor: [6-3 AI Safety & Defensive Design](../_ready_to_levelup/sub-skills/6-3-ai-safety-defensive-design.md).*

**Trust Calibration** — the UX objective of aligning a user's perceived trust in an AI with its actual reliability, preventing both over-reliance and under-reliance. *The goal is not maximum trust — calibrated trust means the user is appropriately skeptical where error probability is high. Anchor: [8-4 AI Trust & Over-Reliance Measurement](../_ready_to_levelup/sub-skills/8-4-ai-trust-over-reliance-measurement.md).*

**System Card (Model Card)** — a standardized document from the model provider describing an AI model's intended use cases, performance benchmarks, safety limitations, and known biases. *Referenced in 6-3 audits when evaluating a vendor model. ⚠️ Collision risk: "system card" also means a visual UI card component in design systems (Material Design, Dribbble) — never use as a skill name.*

**Data Provenance** — documented disclosure of where an AI's training data or a generated fact originated, including source, model version, and timestamp. *More specific than Provenance (above): emphasizes the AI training data origin and audit-trail requirement. UI form: citation cards, source attribution panels. Required in some regulated contexts. Anchor: [3-6 AI Content Governance](../_ready_to_levelup/sub-skills/3-6-ai-content-governance.md).*

---

## Regulatory References (One-Liners)

**EU AI Act** — the European Union's framework regulation for AI systems (in force progressively from 2024). Classifies AI by risk level (minimal / limited / high / unacceptable) and imposes obligations including transparency, documentation, and human oversight. *Article 50 is the key reference for designers — it covers AI disclosure to end users.*

**GDPR** — the EU General Data Protection Regulation. Covers personal data handling; relevant to AI when models process or expose personal information. *Article 22 specifically covers automated decision-making with significant effect on the user — requires human review path.*

**FTC AI Guidelines** — US Federal Trade Commission guidance on AI transparency and honest representation. Less prescriptive than the EU AI Act; relevant to US-market products and marketing of AI capabilities.

**Regulatory baseline** — shorthand in our docs for "the minimum disclosure and risk-handling required by EU AI Act + GDPR + FTC, applied to a designer's product." Detail per project.

**TTC (Transparent, Traceable, Contestable)** — an enterprise AI governance framework requiring AI systems to disclose their nature (Transparent), document data origins (Traceable), and provide mechanisms to challenge or override decisions (Contestable). *Used in enterprise compliance programs (e.g., ServiceNow). Not yet in tier-1 design publications — treat as enterprise-specific standard. Anchor: [3-6 AI Content Governance](../_ready_to_levelup/sub-skills/3-6-ai-content-governance.md).*

---

## Technical Terms (Designer-Relevant)

**Prompt** — the natural-language instruction given to an AI model. *Different from a "user query" — a prompt is engineered, often with examples and constraints.*

**Prompt engineering** — the discipline of writing reliable, effective prompts. *Anchor: [3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md).*

**Semantic risk** — the risk that an AI output will be wrong, misleading, or harmful at the level of meaning (not just typos). E.g., an AI summarization that flips the sign of a financial figure. *Anchor: [3-2 AI Semantic Risk Assessment](../_ready_to_levelup/sub-skills/3-2-ai-semantic-risk-assessment.md).*

**SPEC.md** — a machine-readable design specification file (Markdown format) that AI coding tools (Cursor, Copilot, Claude Code) can consume to generate implementation. Replaces or augments human-readable Figma redlines. *Anchor: [4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md).*

**MCP (Model Context Protocol)** — Anthropic's open protocol for connecting AI assistants to external tools and data sources. Used by Cursor, Claude Code, and others to sync design files, Jira tickets, etc. *Designers typically don't configure MCP; they just consume the integrated experience.*

**Edit Distance** — a metric for how much a developer or designer had to modify AI-generated output to make it usable. High Edit Distance = AI output required rework = AI UX Debt. *Anchor: [2-6 AI UX Debt Measurement](../_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md).*

**Synthetic persona** — an AI-generated user profile used in testing (alongside or instead of real users). Useful for AI edge-case testing where real-user coverage is limited. *Anchor: [8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md).*

**Antipersona** — a simulated user profile representing a bad actor, troll, or unintended use case, used to stress-test an AI system's guardrails and refusal behaviors. *Complements the synthetic persona (which represents a valid user). Together they cover the full test-user spectrum. Anchor: [8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md).*

**Red-Teaming** — systematic adversarial testing of an AI system by intentionally probing for vulnerabilities, biases, toxic outputs, and safety violations before release. *In design work: includes testing conversational flows with malicious, edge-case, and underrepresented inputs. Anchor: [8-3 AI Red-Teaming & Edge Case Analysis](../_ready_to_levelup/sub-skills/8-3-ai-edge-case-error-analysis.md).*

**Wizard-of-Oz Testing** — a prototyping method where a human operator secretly simulates AI responses to evaluate user interactions before any ML code is written. *Surfaces user expectations and failure modes at zero implementation cost. Anchor: [2-4 AI Behavioral Prototyping](../_ready_to_levelup/sub-skills/2-4-ai-behavioral-prototyping.md).*

**Explainable AI (XAI)** — methods and design patterns that make an AI system's decision logic, confidence scores, and reasoning visible and understandable to users. *IBM and academic sources use the abbreviation "XAI." Anchor: [2-3 Explainable & Predictive AI UX](../_ready_to_levelup/sub-skills/2-3-explainable-and-predictive-ai-ux.md).*

**Reward Function** — the mathematical criteria an AI model optimizes during training, shaped by human feedback in RLHF. *A designer's decisions about what feedback signals to surface (thumbs up/down, corrections, copy rate) directly influence the reward function. Anchor: [7-1 Experience Telemetry & AI Feedback](../_ready_to_levelup/sub-skills/7-1-experience-telemetry-ai-feedback.md).*

**Promptframe** — a hybrid design artifact that replaces or supplements the traditional wireframe for generative AI, specifying prompt instructions, content structure, and expected outputs rather than static visual layouts. *NN/G-validated (nngroup.com/articles/promptframes/). Forces designers to write realistic contextual content at the lo-fi stage, eliminating Lorem Ipsum. Anchor: [3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md).*

**Machine Experience (MX)** — the practice of structuring information architecture and semantic markup for AI comprehension — optimizing how agents, LLMs, and search crawlers parse a product, not only human users. *Related to RAG and GEO (Generative Engine Optimization). Anchor: [3-4 AI Information Architecture](../_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md).*

**Pace Layers of AI** — an architectural model where different components of an AI system evolve at different speeds: UI and prompts change quickly; foundational models and data infrastructure change slowly. *Useful in service blueprinting to identify where change risk is concentrated. Anchor: [9-1 AI Service Blueprinting](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md).*

**7-block prompt anatomy** — foundational structure under all named prompt frameworks: (1) Role, (2) Task, (3) Context, (4) Data/Input, (5) Constraints, (6) Output Format, (7) Examples (few-shot). Different frameworks reorder or emphasize different blocks; the anatomy itself is invariant. *Source: Design Bootcamp "AI Prompt Writing Cheat Sheet" (2025). Anchor: [3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md).*

**Named prompt frameworks (RTF / RACE / COAST / ROSES / CRISPE)** — five compact prompt frameworks that reorder the 7-block anatomy for specific contexts: RTF (Role/Task/Format, daily tasks); RACE (Role/Action/Context/Expectations, business rigor); COAST (Context/Objective/Audience/Style/Tone, content + voice); ROSES (Role/Objective/Scenario/Expected Solution/Steps, complex problem-solving); CRISPE (Context/Role/Input/Steps/Parameters/Example, technical tasks). *Source: Design Bootcamp Cheat Sheet (2025). Anchor: [3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md).*

**Few-shot examples** — 1–2 input→output pairs included in a prompt to demonstrate the desired output style. Lowers Day 1 audit cost by showing the AI what "good" looks like rather than only what to avoid. *Standard prompt engineering term; the seventh block of the prompt anatomy. Anchor: [3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md).*

**AI Eval Card** — probabilistic acceptance-criteria artifact for AI features; replaces classic Gherkin (Given/When/Then) with confidence thresholds, refusal triggers, latency ceilings, fallback contracts. Required when product behavior is non-binary. *Product School-popularized term. Anchor: [4-2 AI User Stories & Acceptance Criteria](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md).*

---

## Design Process & Methodology

Terms specific to the AI-native design process — used in Module 300 bootcamp and across delivery work.

**OODA Loop** — Observe / Orient / Decide / Act cognitive cycle, applied as the structural method for the AI swimlane in an AI Service Blueprint. Each AI participant in the service is decomposed into the four OODA stages: Observe (data intake), Orient (synthesis, memory access, intent recognition), Decide (policy/plan selection), Act (execution — API call, generation, script). *Source: K. Hladkov, "Mapping the Black Box: How to Use the OODA Loop for an AI Service Blueprint" (Design Bootcamp, 2025). Anchor: [9-1 AI Service Blueprinting](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md).*

**AI swimlane** — a dedicated row in a service blueprint for AI tool actions, distinct from User Actions, Frontstage UI, Backstage Systems, and Support Processes. In an OODA-structured blueprint, the AI swimlane decomposes into the four OODA stages for "black box opening" — making the AI's reasoning steps visible and auditable. *Anchor: [9-1 AI Service Blueprinting](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md).*

**L3 Design Stack** — the four-layer design discipline parallel to engineering's 4-Layer Harness: (1) Prompts (ad hoc per task, ephemeral); (2) Promptframes (structured, reusable, version-controlled); (3) CONTEXT.md + SPEC.md (product-level and screen-level handoff to AI build agents); (4) Figma MCP integration (live connection from design source of truth to AI build agents). L3 mastery = knowing which layer to reach for, not writing bigger prompts. *Source: bootcamp Module 300 framing.*

**Day 1 Design / Day 2 Design** — Day 1 = generative scaffolding (prompt-to-UI via Figma AI / Lovable / v0.dev; fast concept generation with high audit overhead; "blank canvas overcoming"). Day 2 = productionization (context-driven composition via Figma MCP + Claude Code, reading from real Storybook component inventory; lower audit overhead). The L3 designer knows when to shift from Day 1 to Day 2 — and when to invest in the CONTEXT.md that makes Day 2 possible. *Analogous to Day 1/Day 2 in DevOps. Source: bootcamp Module 300.*

---

## AI UX Patterns (Shape of AI)

Terms from the Shape of AI framework (shapeof.ai, Emily Campbell), adopted by Twilio Paste design system. Designer-facing pattern vocabulary for AI product interfaces.

**AI Wayfinders** — UI patterns (prompt galleries, starter suggestions, empty-state examples) that reduce blank-slate anxiety and guide users on how to initiate effective AI interactions. *Covers cold-start onboarding and first-interaction scaffolding. Anchor: [5-1 Conversational Happy-Path Design](../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md).*

**AI Tuners** — interactive controls (sliders, toggles, dropdowns) that let users adjust AI output parameters — tone, creativity level, format, or style — without rewriting prompts. *Distinct from feedback widgets: Tuners configure model behavior; feedback widgets capture signal for model improvement. Anchor: [7-1 Experience Telemetry & AI Feedback](../_ready_to_levelup/sub-skills/7-1-experience-telemetry-ai-feedback.md).*

**AI Governors** — defensive UI patterns (undo, memory access limits, confidence thresholds, financial cost caps) that preserve user agency and prevent an AI from executing unwanted or dangerous actions. *User-facing in-session controls. ⚠️ Not the same as operator monitoring dashboards — Governors are controls the end-user operates during the conversation. Anchor: [6-3 AI Safety & Defensive Design](../_ready_to_levelup/sub-skills/6-3-ai-safety-defensive-design.md).*

**Information Locking** — a defensive interface pattern that allows a human reviewer to verify and pin specific pieces of correct information, preventing the AI from overwriting or hallucinating over them in subsequent generations. *Used in co-editing and document generation workflows. Anchor: [6-3 AI Safety & Defensive Design](../_ready_to_levelup/sub-skills/6-3-ai-safety-defensive-design.md).*

**The Stage, The Props, The Rules** — a conceptual metaphor for AI design: Stage = the interaction space and its boundaries; Props = modular UI components the AI can use; Rules = guardrails and policy constraints within which the AI dynamically improvises. *From the AI Improv Theater framework. ⚠️ Unsuitable as a skill name (gamified jargon); useful as an explanatory mental model when introducing guardrail design to non-technical stakeholders. Anchor: [1-2 AI Trust & Guardrail Design](../_ready_to_levelup/sub-skills/1-2-ai-trust-and-guardrail-design.md).*

---

## EPAM Tools (Quick Reference)

**Figma AI** — in-Figma AI features (rename layers, generate copy, auto-layout suggestions).
**Figma Agent** — native canvas-level AI agent (evolution of Figma AI, beta May 2026). Lives in the Figma left rail. Handles bulk editing across screens, parallel exploration of multiple design directions, and design system enforcement via `@`-mentions of tokens, variables, and components. The agent suggests; the designer decides. *Anchor: [2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md) (when generating UI) · [2-1 AI-Generated Assets](../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md) (when generating asset-level outputs).*
**Figma Skills** — short markdown instruction files (for example, `/apply-design-system`, `/sync-figma-token`) that encode design conventions Figma's AI agents follow when working in the canvas. Figma-vendor-specific; conceptually parallel to a `Promptframe` but scoped to Figma agent workflows, not designer-side tool-agnostic prompts. *Anchor: [4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md).*
**Code Connect** — Figma feature that maps each design component to its code counterpart, so AI coding agents reading the Figma MCP server apply the right tokens and props by default. Bridges the design-↔-code naming gap that previously caused AI agents to hallucinate component references. *Anchor: [4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md).*
**`use_figma` / `generate_figma_design`** — Figma MCP server tools that let AI agents write to the canvas: `use_figma` creates or modifies frames in an existing Figma file; `generate_figma_design` translates HTML (for example, from a running app) into editable Figma layers. The pair closes the design-↔-code round-trip — agents read, generate, and write back without leaving the AI session. *Anchor: [4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md).*
**Figma Make** — prompt-to-design generation inside Figma.
**Midjourney** — industry-standard prompt-to-image generator for mood boards and concept art.
**Adobe Firefly** — Adobe's commercial-safe image generator and generative-fill tools.
**Lovable** — prompt-to-app builder for working AI prototypes.
**Builder.io** — visual editor with AI-assisted generation and Figma-to-code conversion.
**Locofy** — Figma-to-code conversion tool.
**Voiceflow** — chatbot and voice assistant prototyping platform.
**Cursor** — AI-augmented code editor; commonly used by dev teams partnering with designers.
**VS Code** (with AI extensions) — standard developer editor with AI capabilities.
**Claude Code** — Anthropic's terminal-based AI coding assistant.
**CodeMie** — [codemie.lab.epam.com](https://codemie.lab.epam.com/) — EPAM's in-house AI SDLC platform. AI assistants for BA / Dev / QA / PM roles; integrations with Git, Jira, Confluence.

Full toolset reference: [ai-toolset-by-designer-profile.md](04_Playbooks/ai-toolset-by-designer-profile.md).

---

## Scale Vocabulary

Three different scales appear across our documents. They map to each other:

- **AI matrix profile levels** (used in `ai-profiles.md`): **Awareness · Applied · Systemic**
- **Sub-skill card levels** (used inside individual sub-skill cards): **Novice · Intermediate · Advanced · Expert**
- **Classic EPAM LevelUp levels** (used in HR): **L1 · L2 · L3 · L4 · L5**

Mapping table: see scale-mapping.md.

---

## Related Documents

- [ai-profiles.md](02_Profiles/ai-augmented-designer-profiles.md) — profile definitions
- scale-mapping.md — how the three scales relate
- hr-level-to-ai-profile.md — A1–A5 → AI profile mapping
- [ai-toolset-by-designer-profile.md](04_Playbooks/ai-toolset-by-designer-profile.md) — tool descriptions per profile
