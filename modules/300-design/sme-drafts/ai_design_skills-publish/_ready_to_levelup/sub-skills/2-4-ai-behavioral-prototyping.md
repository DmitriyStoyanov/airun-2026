# AI Behavioral Prototyping

**Parent skill:** [AI-Augmented Production](../skills/2-ai-augmented-production.md)
**Entry level:** Applied

## Description

Modeling the conditional logic, state transitions, and decision rules of an AI feature using structured prototype artifacts — so that the team can validate, communicate, and test AI behavior before implementation. This sub-skill goes beyond screen-level prototyping to show how an AI system makes decisions and how the UI responds to the full range of AI outputs.

**See also:** UX Flow Prototyping — the same prototyping discipline applied to probabilistic AI systems, where state transitions are driven by model outputs rather than deterministic user actions. [AI-Generated UI Design](2-2-ai-generated-ui-design.md) — applies behavioral prototyping to AI-generated UI states (GenUI), where AI output drives personalization logic and UI mutations.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what makes an AI feature different to prototype compared to a deterministic feature: AI outputs are probabilistic, variable in content and length, and can fail in multiple ways — all of which must be represented in the prototype
- ability to recognize the gap between a standard Figma prototype (which shows one fixed path) and what is needed for an AI feature (which has multiple output states, confidence levels, and failure modes)
- knowledge of what a state machine or decision tree is in a design context — and how it can be used to map AI output conditions to UI states
- ability to list the states a basic AI feature must represent: loading, success (high confidence), success (low confidence), null result, error, fallback, and refusal

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Take a simple AI feature brief (e.g. "the product suggests the next best action for the user"). List all the output states the UI must handle. Draw a simple decision tree on paper or in FigJam showing what condition produces each state. | On-the-job activity | Very Low |
| Review a Figma prototype of an AI feature built by another designer. Identify which states are shown and which are missing. List the missing states and describe what each would need to show. | On-the-job activity | Low |

### Questions for self-check

- Why is a standard "happy path" Figma prototype insufficient for an AI feature? — Because AI features produce a distribution of outputs — not a single correct response. The prototype must represent what the interface looks like when the AI produces a long output, a short output, a low-confidence output, no output, or an error. Each of these produces a different UX that must be designed and communicated to engineering.
- What is the value of a decision tree or state machine artifact for an AI feature? — It makes the conditional logic explicit and reviewable by the whole team — designers, engineers, and PMs can all verify that every output state has a design treatment, that transitions between states are correct, and that no decision path leads to an unhandled state.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to build an AI behavioral prototype in Figma: using variables or component states to represent different AI output conditions, and linking frames to demonstrate state transitions
- ability to produce a state diagram or behavioral specification alongside the prototype: mapping AI output conditions to UI states and documenting the transition logic
- knowledge of how to use structured data to simulate AI outputs in a prototype: creating realistic placeholder responses of varying lengths, confidence levels, and content types to test the layout
- ability to communicate the behavioral prototype to a developer: explaining what each state represents, what triggers each transition, and what data the UI needs from the AI system to render each state

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Build a Figma prototype for an AI suggestion feature that demonstrates at minimum five behavioral states: loading, high-confidence suggestion, low-confidence suggestion, no suggestion available, and AI service error. Use Figma variables or component variants to switch between states. Annotate each state with the trigger condition. | On-the-job activity | Medium |
| Produce a behavioral specification document for an AI chat feature: a table listing every input condition (user message type, AI response quality, service state) with the corresponding UI state and transition. Share with an engineer and verify their understanding. | On-the-job activity | Low |

### Questions for self-check

- How do you represent variable-length AI text outputs in a Figma prototype? — Create multiple variants of the component at different content lengths (short, medium, long, truncated with overflow) and use Figma component properties to switch between them. This lets stakeholders and developers see how the layout behaves across the realistic range of AI outputs.
- What is the minimum set of states every AI output component must have in a behavioral prototype? — Loading (AI is processing), success (AI returned a result), empty or null (AI returned nothing useful), error (AI service failed), and at least one confidence variant if the feature exposes confidence level to the user. Optional: refusal state (AI declined to respond) if applicable.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to independently build a complete behavioral prototype for a complex AI feature: covering all output states, confidence tiers, transition logic, user input variations, and integration with the broader product flow
- knowledge of how to prototype multi-turn or agentic AI behavior: representing how the interface changes as an AI agent takes sequential actions, updates its state, or requests user input mid-task
- ability to use prototyping to validate AI interaction design before implementation: running moderated or unmoderated sessions where participants interact with the prototype across multiple state scenarios
- knowledge of how to hand off a behavioral prototype to engineering: what documentation accompanies it, how the state machine maps to implementation logic, and what the developer needs to know that the prototype does not show

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Build a complete behavioral prototype for an agentic AI feature (e.g. an AI assistant that takes multi-step actions on behalf of the user). Cover: the planning phase (AI shows its intended steps), the execution phase (AI performs each step with status updates), human-in-the-loop checkpoints, error recovery, and cancellation. | On-the-job activity | High |
| Run a prototype validation session for an AI feature using the behavioral prototype. Design scenarios that force participants through low-confidence, null-result, and error states. Document how participants respond to each state and use findings to revise the design. | On-the-job activity | Medium |

### Questions for self-check

- How do you prototype an AI feature's behavior when the actual AI model is not yet available? — Use realistic simulated outputs: pre-written responses at different quality and length levels, manually triggered state transitions, and realistic delay simulation for loading states. The goal is to test the UX behavior, not the model output — so scripted simulation is sufficient and often preferable because it is controllable.
- How does behavioral prototyping differ for an agentic AI feature vs. a single-turn AI feature? — Agentic features require representing a temporal sequence: the agent plans, executes, and updates state over multiple steps. The prototype must show the planning display, progress states for each action, interruption and cancellation paths, and the final result — all as a connected flow, not isolated screens.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to define behavioral prototyping standards for a design team — what a complete AI behavioral prototype must contain, how it is structured, what documentation accompanies it, and how it connects to the engineering implementation
- ability to coach designers on the difference between surface-level and behavioral prototyping for AI features — and how to build the skill of mapping AI output distributions to UI states
- knowledge of how to integrate behavioral prototyping into the product development process: when it is produced, who reviews it, and how it is used to validate AI feature behavior before engineering build
- ability to define a behavioral testing protocol: how the team validates that an AI feature's behavior across all states is correct, consistent, and safe before launch

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define behavioral prototyping standards for a design team — a documented framework covering required states by AI feature type, prototype structure, documentation requirements, review process, and how behavioral prototypes are handed off to engineering. Run a workshop and review two prototypes against the standard. | On-the-job activity | Very High |
| Audit three AI features that shipped with behavioral design gaps (states that were not designed before launch). Document each gap, the user harm or engineering rework it caused, and what prototyping artifact would have prevented it. Produce a process recommendation. | On-the-job activity | High |

### Questions for self-check

- What does a complete behavioral prototype deliverable look like for a complex AI feature? — A Figma file with all states represented using variables or component variants, a state diagram showing transitions between states and the conditions that trigger them, a behavioral specification table for engineering, and a testing script for the prototype validation session that covers all non-happy-path states.
- How do you coach a designer who produces beautiful AI feature mock-ups but only shows the happy path? — Ask them to walk you through what happens when the AI returns nothing, returns something wrong, or returns something the user rejects. The absence of answers to those questions is the absence of a design. Help them build the habit of mapping the full output distribution before opening Figma.
