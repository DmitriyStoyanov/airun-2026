# Block 6 — Shared Vocabulary: 10 Terms

⏱ 12 minutes | Learning Outcome: **W6**

---

## Why a shared vocabulary matters

In cross-role teams, terminology drift is a silent killer. A developer says "agent" and means an autonomous LLM loop. A PM says "agent" and means a chatbot. A QA engineer says "context" and means test context. A developer says "context" and means the context window.

These are not the same things. When they are used interchangeably, conversations produce misalignment, not alignment.

The ten terms below are the minimum shared vocabulary for this bootcamp. Every role — developer, BA, QA, PM, architect, DevOps — will use these terms in Kata sessions and in cross-role conversations. Use them precisely.

---

## Term 1 — Agent

**Definition:** An agent is a system where an LLM dynamically directs its own processes and tool usage to accomplish a task, maintaining control over how it achieves its goal. Unlike a simple prompt-response interaction, an agent operates in a loop: it plans, acts, observes the result, and decides the next step.

**In plain language:** An agent does not only answer a question — it takes a sequence of actions to complete a task. It can call tools, read files, write code, run tests, and decide what to do next based on what it finds.

![Agent action loop: an agent plans, acts, observes the result, and decides the next step while using task goals, tools, and context](diagrams/agent-action-loop.svg)

**In your project:** A coding agent that reads a GitHub issue, explores the codebase, writes a fix, runs the tests, and opens a PR — that is an agent. A chatbot that answers questions about your documentation — that is not an agent.

**Contrast with:** Workflow (a predefined sequence of LLM calls) and simple prompt-response (single call, no autonomy).

> 📎 Source: Anthropic, *"Building Effective Agents"*, December 2024
> https://www.anthropic.com/engineering/building-effective-agents

> 🎓 EPAM Learn: *AI Applications Development: From API To Agents* — directly covers agent design, autonomy, and tool use.
> https://learn.epam.com/catalog/detailsPage?id=f4b88fdc-66c9-4ad0-80a5-c23c09e6ae13
>
> 🎓 EPAM Learn: *AI Engineering: Fast Track Course (self-study)* — broader path covering agentic AI engineering end-to-end.
> https://learn.epam.com/catalog/detailsPage?id=8bfba063-d405-4ebe-b1f7-9735ae9e2836

### Two emerging agent interfaces worth knowing:

**🌐 Agentic Browser** An agentic browser gives an AI agent the ability to navigate the web autonomously — clicking, scrolling, filling forms, extracting data, and interacting with web applications — as a human would. The agent uses the browser as a tool within its action loop.

**In practice:** A research agent uses an agentic browser to visit competitor pricing pages, extract structured data, and compile a comparison report — without a human touching the keyboard. Tools implementing this pattern include Claude's computer use capability and browser-use frameworks.

**Why it matters for your team:** Agentic browsers extend the agent's reach beyond APIs and structured data sources into the full web — dramatically expanding what the Discovery and Requirements stages can automate.

---

**🎙 Voice Mode with Agents** Voice mode allows team members to interact with AI agents through natural speech rather than typed prompts. Combined with agentic capabilities, this means a developer can verbally instruct an agent to explore a codebase, a BA can dictate requirements that are immediately structured and committed, or a PM can run a standup summary by speaking to an agent that pulls Jira data in real time.

**In practice:** A developer uses voice mode in Claude to navigate a large codebase hands-free while reviewing code on screen. A BA dictates interview notes post-discovery call and the agent structures them into a draft user story set.

**Why it matters for your team:** Voice mode reduces the friction of context switching — particularly useful during Build and Discovery stages where the cognitive load of switching between tools is high. It is not a replacement for structured prompts and committed artefacts — it is a faster input method for the same artefact-driven workflow.

---

## Term 2 — Sub-agent

**Definition:** A sub-agent is an agent that operates under the direction of an orchestrator agent. It receives a scoped task, executes it autonomously within that scope, and returns a result to the orchestrator.

**In plain language:** In a multi-agent system, not every agent has the full picture. A sub-agent is a specialist — it does one thing well and reports back. The orchestrator decides what to delegate and to whom.

**In your project:** An orchestrator agent receives a user story and delegates to three sub-agents: one generates test cases, one generates implementation stubs, one checks for security patterns. Each sub-agent works independently. The orchestrator assembles the results.

**Contrast with:** Orchestrator (the directing agent), worker (a simpler, non-autonomous executor).

> 📎 Source: Anthropic, *"Building Effective Agents"*, December 2024
> https://www.anthropic.com/engineering/building-effective-agents

> 🎓 EPAM Learn: *AI System Design: Core Agentic Patterns (Foundations of Agentic AI Systems)* — orchestrator–worker pattern and the seven core agentic patterns (Prompt Chaining, Routing, Parallelization, Reflection, Tool Use, Planning, Multi-Agent).
> https://learn.epam.com/catalog/detailsPage?id=1aed54d0-0413-4ba9-89fd-05b47baeacf1

---

## Term 3 — Context Window

**Definition:** The context window is the total amount of text (measured in tokens) that a model can process in a single interaction — including the system prompt, conversation history, retrieved documents, tool outputs, and the current user message.

**In plain language:** Everything the model can "see" at once. If information is not in the context window, the model does not know it exists. The context window is the model's working memory for a single interaction.

**In your project:** When a developer asks Claude Code to refactor a module, the context window contains: the system prompt, the coding standards file, the module being refactored, and the instruction. If the module is too large, it may not fit. Context engineering (Block 2) is the practice of deciding what goes into this window and what does not.

**Why it matters for teams:** Context window limits are why context files, MD documents, and MCP connections matter. You cannot give an agent everything — you have to choose what it needs to do the task well.

---

## Term 4 — Evaluator

**Definition:** An evaluator is an LLM call (or a separate agent) whose sole job is to assess the quality of another LLM's output against defined criteria, and provide structured feedback or a pass/fail decision.

**In plain language:** One model generates. Another model judges. The evaluator is the quality gate in an automated AI pipeline.

**In your project:** A code generation agent produces a module. An evaluator agent checks it against the team's coding standards, security patterns, and test coverage requirements. If it fails, the generator receives the feedback and tries again. This is the evaluator-optimizer workflow.

![Evaluator-optimizer loop: a generation agent produces output, an evaluator checks criteria, feedback returns to the generator on failure, and passing output becomes a reviewed candidate](diagrams/evaluator-optimizer-loop.svg)

**Why it matters:** Without an evaluator, AI output quality depends entirely on human review for every artefact. With an evaluator, routine quality checks are automated — human review focuses on judgment calls, not pattern matching.

> 📎 Source: Anthropic, *"Building Effective Agents"* — Evaluator-optimizer workflow
> https://www.anthropic.com/engineering/building-effective-agents

---

## Term 5 — RAG (Retrieval-Augmented Generation)

**Definition:** RAG is a technique that enhances LLM output by retrieving relevant documents from an external knowledge base at query time and injecting them into the context window before the model generates a response.

**In plain language:** Instead of relying only on what the model learned during training, RAG lets the model look things up — in your Confluence, your codebase, your architecture docs — and use that information to generate a grounded, project-specific response.

**In your project:** A BA asks an agent: "What are the existing data retention policies for this client?" Without RAG, the model guesses or says it does not know. With RAG, the agent retrieves the relevant policy documents from Confluence and generates an accurate, sourced answer.

**Why it matters:** RAG is the primary mechanism for grounding AI tools in project-specific knowledge. It is what separates generic AI output from project-aware AI output. It is also the foundation of knowledge discovery in the Discovery SDLC stage.

> 📎 Sources:
> - Wikipedia: *Retrieval-augmented generation* — https://en.wikipedia.org/wiki/Retrieval-augmented_generation
> - AWS: *What is RAG?* — https://aws.amazon.com/what-is/retrieval-augmented-generation/

> 🎓 EPAM Learn: *AI System Design: Robustness, Human Collaboration and Knowledge Integration* — three production-grade pillars including Knowledge Retrieval (RAG): pipelines, retriever + LLM components, grounding strategies.
> https://learn.epam.com/catalog/detailsPage?id=8558897a-0109-4e7c-af01-eadf28594ee3

---

## Term 6 — Orchestration

**Definition:** Orchestration is the coordination of multiple LLM calls, agents, tools, and data sources to accomplish a complex task — managing the sequence, dependencies, and flow of information between components.

**In plain language:** Orchestration is what happens above the individual agent level. The orchestrator decides: what needs to happen, in what order, which agent or tool handles each step, and how the results are assembled.

**In your project:** A Requirements orchestration workflow receives a discovery transcript and coordinates: a RAG agent that retrieves existing requirements, a generation agent that drafts new user stories, an evaluator agent that checks them against acceptance criteria templates, and a formatting agent that produces the final Jira-ready output. No single agent does all of this — orchestration connects them.

**Contrast with:** A single agent (one LLM in a loop) and a simple workflow (predefined sequence without dynamic routing).

> 📎 Source: Anthropic, *"Building Effective Agents"* — Orchestrator-workers workflow
> https://www.anthropic.com/engineering/building-effective-agents

> 🎓 EPAM Learn: *AI System Design: Core Agentic Patterns* — covers multi-agent orchestration, routing, and orchestrator–worker workflows.
> https://learn.epam.com/catalog/detailsPage?id=1aed54d0-0413-4ba9-89fd-05b47baeacf1

---

## Term 7 — Memory

**Definition:** Memory refers to the mechanisms by which an agent retains and accesses information across interactions, beyond what fits in a single context window. Memory can be in-context (within the current window), external (stored in a database or file), or encoded in the agent's configuration.

**In plain language:** A model with no memory starts fresh every conversation. Memory is what allows an agent to know what happened last sprint, what decisions were made last week, and what the team's coding standards are — without being told every time.

**Three types in practice:**

| # | Type | What it is | Example |
|---|------|-----------|---------|
| 1 | **In-context memory** | Information explicitly included in the current context window | System prompt, conversation history, retrieved docs |
| 2 | **External memory** | Information stored outside the model, retrieved via RAG or tools | Confluence pages, Git history, Jira tickets |
| 3 | **Encoded memory** | Patterns baked into the model through fine-tuning | Domain-specific model trained on your codebase |

**Why it matters for teams:** Most teams at L1 rely entirely on in-context memory — they paste context into every prompt manually. L2 teams use external memory via RAG and MCP connections. L3 teams have memory systems that update automatically as the project evolves.

> 🎓 EPAM Learn: *AI System Design: Adaptive and Contextual Intelligence* — covers agent memory, context retention, and contextual systems.
> https://learn.epam.com/catalog/detailsPage?id=f9a35eee-1e9d-4b58-9d1d-28a97be74bee

---

## Term 8 — Artefact

**Definition:** An artefact is any AI-assisted output that has been reviewed, approved, and committed to a shared, versioned location — making it a permanent, reusable, and traceable unit of delivery.

**In plain language:** A chat response is not an artefact. A prompt in your head is not an artefact. An artefact is what remains after the conversation closes — something another team member can find, review, build on, and improve.

**In your project:**

- A user story set generated by Claude, reviewed by a BA, and committed to Confluence → **artefact**
- A test plan generated by Copilot, reviewed by QA, and committed to the repository → **artefact**
- A context file (MD) describing the architecture, maintained under source control → **artefact**
- A refactored module generated by Claude Code and applied directly without review → **not an artefact**

**Why it is the unit of delivery:** Artefacts are what the AI Factory produces. They are what the next SDLC stage consumes. They are what makes AI gains measurable, transferable, and durable. Without artefacts, AI-Native delivery is indistinguishable from AI-Assisted delivery.

---

## Term 9 — Prompt Caching

**Definition:** Prompt caching is the practice of marking a stable prefix of a request — the system prompt, tool definitions, project context, large documents — so that subsequent requests reusing that prefix are charged at a fraction of the input price and processed with lower latency.

**In plain language:** The model has already "read" the unchanged part of your prompt. Caching pays once to put it in fast memory, then reads it back cheaply on every reuse.

**In your project:** A `CLAUDE.md` and tool definitions totalling 6,000 tokens are marked with a cache breakpoint. The first request writes the cache (slight overhead — Anthropic charges 1.25× input price for the 5-minute TTL); every subsequent request within the TTL pays **10%** of the normal input price (Anthropic) or **50%** (OpenAI). On agentic workflows with stable prefixes, mature teams report cache hit rates above 70% on optimized paths.

![Prompt caching mechanics: a stable prefix is marked with a cache breakpoint, the first request writes the cache at 1.25 times input price for a 5-minute TTL, and subsequent reads cost 10 percent on Anthropic or 50 percent on OpenAI](diagrams/prompt-caching-mechanics.svg)

**Why it matters:** Caching is what makes the spec-vs-run economics from Block 2.4 actually work. Without it, every run pays full input price on the same unchanged context. With it, a committed spec amortizes across thousands of cheap reads. Two operational rules: the prefix must be byte-exact (any change before the cache breakpoint invalidates the cache), and the prefix must be stable enough that the TTL is rarely missed.

> 📎 Source: Anthropic, *Prompt caching* — https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching
>
> 📎 Source: OpenAI, *Prompt Caching in the API* — https://openai.com/index/api-prompt-caching/

> 🎓 EPAM Learn: *Advanced Prompt Caching and Response Optimization* — practical course on cache breakpoints, hit rate, and cost optimization.
> https://learn.epam.com/catalog/detailsPage?id=afb14689-3d00-437e-a901-0a23d7a2a23b

---

## Term 10 — Token Budget

**Definition:** A token budget is a declared upper bound on the tokens — and therefore the cost — that a given workflow, agent, or task is allowed to consume before it stops or escalates. The budget is part of the spec, not part of the bill.

**In plain language:** Saying in advance how much an automated task is allowed to cost, the same way you would say in advance how long it is allowed to run. Without a budget, an agent can fan out subagents, retry tool calls, and expand context — and the cost surfaces only after the fact.

**In your project:** An automated PR-review workflow declares: *"budget = 50,000 tokens per PR; if exceeded, stop and request human review."* A scheduled regression eval declares: *"budget = $0.30 per test case; multi-agent fan-out disabled."* A Claude Code session declares a per-task budget. Each budget belongs in the workflow's spec, in the repository, under review.

**Why it matters:** Budgets convert token spend from an ops conversation (after the fact, at billing time) into an engineering conversation (before the fact, at spec time). Without budgets, the L2 → L3 anti-patterns from Block 5 (AP-6 Babysitting the Agent, AP-7 Largest Model by Default) have nothing to push back against. With budgets, the conversation becomes concrete: *"this workflow is at 3× its budget — what changed?"*

> 📎 Source: Anthropic engineering, *How we built our multi-agent research system*
> https://www.anthropic.com/engineering/multi-agent-research-system

---

## 6.1 Quick reference — all 10 terms

| # | Term | One-line definition |
|---|------|---------------------|
| 1 | **Agent** | An LLM that autonomously plans, acts, and decides next steps in a loop |
| 2 | **Sub-agent** | A specialist agent directed by an orchestrator to handle a scoped task |
| 3 | **Context window** | Everything the model can see in a single interaction, measured in tokens |
| 4 | **Evaluator** | An LLM that assesses another LLM's output against defined quality criteria |
| 5 | **RAG** | Retrieving external documents at query time to ground model output in real data |
| 6 | **Orchestration** | Coordinating multiple agents, tools, and data sources to complete a complex task |
| 7 | **Memory** | Mechanisms for retaining information across interactions beyond one context window |
| 8 | **Artefact** | A reviewed, committed, versioned AI output — the unit of delivery in the AI Factory |
| 9 | **Prompt caching** | Marking a stable prefix so reuse is charged at a fraction of input price |
| 10 | **Token budget** | A declared upper bound on the tokens a workflow is allowed to consume |

---

## 📌 Recap & next

**What you covered in Block 6:** the ten shared terms used across every Kata and every Deep track — agent, sub-agent, context window, evaluator, RAG, orchestration, memory, artefact, prompt caching, token budget — plus two emerging interfaces (agentic browser, voice mode) worth tracking. These are the words you will use in cross-role conversations for the rest of the program.

**Next — Block 7:** the AI Factory at full scope — four interdependent pillars (Delivery Plan, Environment, People, Team Trajectory) with a 3 × 3 stages-by-actors matrix, six environment primitives, five role profiles, and an eight-week ramp. Block 2's SDLC pipeline view becomes the entry point into a much wider model.

---

## 🔍 Check your thinking — Block 6

1. A developer asks Claude Code to write a function, reviews the output, and commits it to the repository. The session reads a 6,000-token `CLAUDE.md` from cache on every request. Which of the 10 terms apply to this interaction? Name at least four.
2. Your team's BA uses RAG to retrieve requirements from Confluence and generate a user story. The user story is reviewed and committed. Which term describes the committed user story? Which term describes the mechanism that retrieved the Confluence documents?
3. A workflow you own does not have a declared token budget. Pick one — what budget would you set, and what would the workflow do when the budget is hit?
