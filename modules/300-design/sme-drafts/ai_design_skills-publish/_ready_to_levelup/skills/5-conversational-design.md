# Conversational Design

---

## Skill description

Conversational Design is the ability to design how users interact with AI assistants, chatbots, and autonomous agents. The work covers structuring dialogue flows, handling errors and refusals gracefully, managing AI processing delays, and designing how people stay in control on high-stakes interactions. At the advanced level, it extends to multi-agent coordination and agentic governance — designing how multiple AI systems hand off tasks to each other and how people monitor autonomous operations.

---

## Child skills

*(Consolidated 9 → 4 sub-skills on 2026-05-13 per "same job + same tool + same use case → consolidate" principle. Old cards archived to [`40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/).)*

- [5-1 Conversational Happy-Path Design](../sub-skills/5-1-conversational-happy-path-design.md) — Intent mapping + multi-turn flow + latency UX (happy-path conversational moments)
- [5-2 Conversational Sad-Path Design](../sub-skills/5-2-conversational-sad-path-design.md) — Error states + graceful refusal + HITL escalation + Transfer of Control (runtime HITL — distinct from training-time HITL in 7-3)
- [5-3 Multimodal AI Experience Design](../sub-skills/5-3-multimodal-ai-experience-design.md) — Designing experiences combining text, image, audio, and video AI inputs/outputs. *Relocated from Skill 3 (former 3-6) on 2026-05-15; renumbered from 5-5 to 5-3 on 2026-05-26 (Practitioner-tier sub-skills grouped before Tier 2 block).*
- [5-4 Agentic Governance & Monitoring](../sub-skills/5-4-agentic-governance-monitoring.md) — HOTL/HOOTL monitoring dashboards (**Tier 2** — AI Experience Architect)
- [5-5 Multi-Agent System Orchestration](../sub-skills/5-5-multi-agent-system-orchestration.md) — Multi-agent maps and services (**Tier 2** — AI Experience Architect)

---

## Novice

> You understand what conversational AI interfaces are and can describe their basic structure. No hands-on flow design experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what intents, entities, and utterances are — the basic vocabulary of conversational design
- ability to describe the structure of a simple conversational flow: user input → AI response → follow-up or resolution
- ability to recognize common error patterns in chatbot interactions: misunderstood intent, out-of-scope requests, dead-end flows
- knowledge of what a fallback state is and why every AI conversation needs one

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Map the intents for a simple FAQ chatbot (5–8 intents): list what the user wants, the expected AI response, and what happens when the AI does not understand | On-the-job activity | Very Low |
| Review a live chatbot interaction (your own or a recorded session) and identify where the flow broke down, what the user expected, and what the AI delivered instead | On-the-job activity | Very Low |

### Questions for self-check

- What is the difference between an intent and an utterance? — An intent is the goal the user is trying to achieve (e.g., "check order status"). An utterance is one specific way a user might express that intent (e.g., "where is my package?", "has my order shipped?"). Many utterances map to one intent.
- Why does every conversational flow need a fallback state? — Because no AI can handle every possible user input. A fallback state is what happens when the AI cannot match the input to a known intent. Without it, the conversation simply breaks — the user hits a dead end with no path forward.

---

## Intermediate

> You design conversational flows for real features, including error states and onboarding. You still refer to conversation design guidelines when handling edge cases.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to design a multi-turn conversational flow: a dialogue that spans more than one exchange, maintains context, and handles branching paths
- ability to design error states that are specific, helpful, and non-technical — explaining what went wrong and what the user should do next
- ability to design onboarding flows that introduce a new user to an AI assistant's capabilities and limitations
- knowledge of how to communicate AI processing delays to users without creating anxiety or confusion

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a 5-turn conversational flow for a real feature: include the happy path, one error branch (misunderstood input), and one out-of-scope refusal. Document intents, responses, and fallback logic | On-the-job activity | Low |
| Design the latency UX for an AI feature with a 3–8 second processing time: show how you communicate progress, set expectations, and handle timeout | On-the-job activity | Low |

### Questions for self-check

- What makes an AI error message effective? — It must do three things: acknowledge that something went wrong without blaming the user, explain the limitation in plain language, and offer a specific next step (try again, rephrase, contact support). Generic messages like "something went wrong" fail all three.
- How do you design for slot filling in a conversational flow? — Slot filling is when the AI needs multiple pieces of information from the user to complete a task. Design each slot as a discrete prompt, confirm collected values before proceeding, allow correction at any step, and provide examples for each required input.

---

## Advanced

> You design complete conversational systems including graceful refusals, HITL escalation, and complex multi-turn flows. You make independent decisions about when AI should hand off to a human.
> Maps to: **Applied**

### What you should know

- ability to design graceful refusal flows: constructive responses when AI cannot or should not fulfill a request, including alternatives and escalation paths
- ability to design Human-in-the-Loop (HITL) mechanisms: defining when AI must hand off to a human, how the handoff is communicated, and how the human takes over without losing context
- ability to design Transfer of Control (ToC) flows between AI systems and human agents in service or support contexts
- ability to prototype and test conversational flows with real users, identify failure patterns, and iterate on the dialogue design

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a graceful refusal flow for a sensitive domain (e.g. medical, financial, or legal): define the refusal trigger, the AI response, the alternative offered, and the escalation path to a human | On-the-job activity | High |
| Design a complete HITL flow for a support feature: define the escalation trigger (AI confidence threshold or user request), the handoff UI, context transfer to the human agent, and the return path if the human resolves and hands back | On-the-job activity | Medium |

### Questions for self-check

- What information must transfer when an AI hands off to a human agent? — At minimum: the full conversation history, the user's original intent, what the AI attempted and why it failed, any data already collected (e.g. account number, issue type), and the emotional tone of the interaction if relevant. The human agent must be able to continue without asking the user to repeat themselves.
- How do you design a graceful refusal that doesn't frustrate the user? — The refusal must explain WHY the AI cannot help (not just that it can't), offer a specific alternative (a different question, a related resource, a human agent), and never make the user feel their request was inappropriate if it was reasonable.

---

## Expert

> You architect multi-agent systems and agentic oversight frameworks. You design how autonomous AI agents coordinate, monitor each other, and hand control to humans in complex enterprise scenarios.
> Maps to: **System**

### What you should know

- ability to design multi-agent orchestration maps: defining how multiple AI systems divide tasks, communicate state, and hand off between each other
- ability to build agentic governance architectures — HOTL (Human-On-The-Loop) dashboards where humans monitor autonomous operations and intervene at anomaly points
- ability to design HOOTL (Human-Out-Of-The-Loop) systems with appropriate safeguards, rollback mechanisms, and audit trails
- ability to define the "Agentic Personality" of an AI system at architectural level: behavioral boundaries, escalation thresholds, and inter-agent authority hierarchy

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a Human-On-The-Loop monitoring dashboard for an autonomous agent: define the metrics displayed, anomaly triggers, intervention controls, and audit log requirements | On-the-job activity | Very High |
| Map a multi-agent orchestration system for a real business process (e.g. customer support, claims processing): define each agent's role, the handoff conditions, the conflict resolution logic, and the human escalation path | On-the-job activity | Very High |

### Questions for self-check

- What is the difference between HITL, HOTL, and HOOTL? — HITL (Human-In-The-Loop): a human must approve every AI action before it executes. HOTL (Human-On-The-Loop): AI acts autonomously but a human monitors in real time and can intervene. HOOTL (Human-Out-Of-The-Loop): AI acts fully autonomously with no real-time human oversight — only post-hoc audit. The right model depends on the stakes and reversibility of the AI's actions.
- What must a Transfer of Control design guarantee? — Continuity (no information is lost in the handoff), clarity (both the user and the receiving agent understand the context and next steps), speed (the handoff completes without perceptible delay), and reversibility (the system can return control to AI if the human resolves the issue and hands back).

---

## Related Company Skills

- **[Natural Language Understanding](https://levelup.epam.com/skill/externalUserId=4060741400383826258&skillId=4060741400383812246&skillLevelId=7770000000000001001)** — technical foundation for conversational interfaces: intent recognition, entity extraction, slot filling, and dialogue management. Advanced and Expert designers benefit from understanding NLU mechanics when designing intent maps and fallback hierarchies.
