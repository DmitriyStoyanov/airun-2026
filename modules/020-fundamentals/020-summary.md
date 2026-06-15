---
type: module-summary
module: 020-fundamentals
track: foundation
prerequisites: [10]
time_minutes: 180
last_reviewed: 2026-06-15
---

# Module 020 — AI-Native SDLC Fundamentals — Summary

## What this section is about

In 2026, the operative question on a delivery team is not *should we use AI* or *which tools should we use* — it is *why is our team not getting the results everyone else is talking about*. This module reframes that question. The gap between teams that "use AI" and teams that deliver with AI is not the toolset; it is the operating model — who does what, what gets handed off, how performance is measured. Module 020 gives every role on a delivery team the shared vocabulary, the diagnostic, and the cost model needed before they go deep into their own role module. The durable anchor is the [AI Factory](../000-glossary.md#ai-factory): a reusable, stage-aware, artifact-driven system that runs across the SDLC and produces reviewable outputs at every step. You read this section once, with all ten roles in the room, so the conversations that follow have the same words behind them.

## What you'll learn

- Place a project on the [AI Maturity Matrix](../000-glossary.md#ai-maturity-matrix) across all five dimensions (AI Capabilities, Reusability, [AI Champions](../000-glossary.md#ai-champion), Performance Tracking, DAU) and read the team as a profile, not a single number.
- Identify which of the seven anti-patterns are active on the project today and name the maturity transition each one blocks.
- Use the ten shared vocabulary terms ([agent](../000-glossary.md#agent), [sub-agent](../000-glossary.md#subagent), [context window](../000-glossary.md#context-window), evaluator, [RAG](../000-glossary.md#rag-retrieval-augmented-generation), orchestration, [memory](../000-glossary.md#memory), artifact, prompt caching, token budget) precisely in cross-role handoffs.
- Compare AI models for a bounded task and produce a committed model-selection note that documents the choice.
- Write a reusable prompt or skill template for a recurring task and review a peer's template against the same checklist.
- Score the team on the four AI Factory pillars (Delivery Plan 3 × 3 matrix, Environment six primitives, People five role profiles, Team Trajectory 8-week ramp) and place it on the trajectory with a dated next milestone.
- Reason about token spend as spec spend versus run spend and declare a token budget per workflow.

## Key concepts & vocabulary

| Term | One-line meaning |
|------|--------------------------|
| **AI-Assisted** | A team that has AI tools and uses them ad hoc on individual tasks; prompts and gains stay with one person. |
| **AI-Native** | A team where AI is embedded in defined SDLC stages, prompts and specs are shared and versioned, and AI knowledge is distributed across roles. |
| **Software 3.0** | Karpathy's framing: programming with prompts, context, and instructions in natural language — making prompts and specs first-class software artifacts alongside Software 1.0 (explicit code) and Software 2.0 (learned weights). |
| **L1 / L2 / L3** | The three maturity levels — Assisted (exploration), Augmented (>50% of deliverables AI-assisted), Agentic (novel capabilities, agents handle sub-tasks autonomously). |
| **[AI Factory](../000-glossary.md#ai-factory)** | EPAM's operating model for AI-Native delivery: a reusable, stage-aware, artifact-driven system that applies AI across every SDLC stage. |
| **Artifact** | A reviewed, committed, versioned AI-assisted output stored in a shared location — the unit of delivery in the AI Factory. |
| **[Agent](../000-glossary.md#agent)** | An LLM that plans, acts, and decides next steps in a loop, calling tools and observing results — distinct from a single prompt-response interaction. |
| **[Sub-agent](../000-glossary.md#subagent)** | A specialist agent dispatched by an [orchestrator](../000-glossary.md#orchestrator) to handle one scoped task and return its result. |
| **[Context window](../000-glossary.md#context-window)** | The total tokens a model can see in a single interaction, including system prompt, history, retrieved docs, and tool outputs. |
| **Evaluator** | An LLM call whose job is to judge another LLM's output against defined criteria — the quality gate inside an automated pipeline. |
| **[RAG](../000-glossary.md#rag-retrieval-augmented-generation)** | Retrieval-Augmented Generation: retrieving project documents at query time and injecting them into the context so output is grounded in real data. |
| **Orchestration** | Coordinating multiple agents, tools, and data sources to complete a complex task, deciding sequence, dependencies, and routing. |
| **[Memory](../000-glossary.md#memory)** | Mechanisms by which an agent retains information across interactions — in-context, external (RAG/MCP), or encoded via fine-tuning. |
| **[Prompt caching](../000-glossary.md#prompt-prefix-caching)** | Marking a stable prefix of a request so reuse is charged at a fraction of input price (Anthropic 10%, OpenAI 50%). |
| **Token budget** | A declared upper bound on the tokens a workflow is allowed to consume — part of the spec, not part of the bill after the fact. |
| **Spec spend vs run spend** | Spec spend is the one-time human cost of authoring prompts, evaluators, and context files; run spend is the high-volume agent cost of executing them — caching and routing reshape the second. |

## Core claims

1. **L3 is an operating model, not a toolset.** Installing Copilot, Cursor, or Claude Code on every developer's machine produces a team with tools. L3 is what happens when those tools are embedded in defined processes, producing versioned artifacts, with measured outcomes, across all roles.
2. **Maturity is a profile across five dimensions, not a single average.** A team scoring 2.0 with one dimension at 1 (no Champion or no metrics) is a fragile L2 that drops to L1 the day one person rotates off; the matrix forces the conversation onto the weakest dimension instead of hiding behind the average.
3. **Artifacts — not chats or prompts — are the unit of delivery.** A chat is ephemeral, a prompt in someone's head is invisible, an artifact is permanent, reviewable, and reusable; the chain of artifacts is what makes delivery traceable across stages and team rotations.
4. **The team is the primary unit of measurement.** A team where one person is at L3 and four are at L1 is an L1 team — maturity is determined by what the team can deliver consistently, regardless of who is in the room on a given day.
5. **AI-Native delivery has a recognizable cost shape: one expensive spec, many cheap runs.** Spec spend is human-driven, full-price, low-volume; run spend is machine-driven, low-price per token (cache reads at 10%, batch at 50%), high-volume in count. Caching, model routing, and declared token budgets are how that shape is engineered — and how a team avoids the AP-6 (Babysitting the Agent) and AP-7 (Largest Model by Default) bills.
6. **Seven anti-patterns block maturity progression at predictable transitions.** Artifact Hoarding, Tool Cargo Cult, Individual Hero/Team Zero, and Chat as Delivery block L1 → L2; Anecdote as Metric, Babysitting the Agent, Largest Model by Default, and Chat as Delivery block L2 → L3. Naming the active anti-pattern on a project is more diagnostic than naming the level.
