# Block 1 — AI-Native vs AI-Assisted. Software 3.0. L3 as an Operating Model

⏱ 15 minutes | Learning Outcome: **W1**

---

## 1.1 Three paradigm shifts in software

In 2025, Andrej Karpathy — former Director of AI at Tesla, co-founder of OpenAI — described a framework that cuts through the noise around AI in software development. He called it **Software 3.0**.

> Source: Andrej Karpathy, "Software Is Changing (Again)", Y Combinator talk, June 2025
> https://www.youtube.com/watch?v=LCEmiRjPEtQ

The idea is direct: software has gone through three distinct programming paradigms, and we are living through the third one right now.

**Software 1.0** — explicit instructions. A developer writes deterministic code: `if X then Y`. The computer does exactly what it is told. Every behavior is hand-authored. This is the paradigm most engineers were trained in.

**Software 2.0** — learned weights. Instead of writing rules, developers write training pipelines. The behavior of the system is encoded in neural network weights, learned from data. The programmer's job shifts from writing logic to curating datasets and defining loss functions. This is the paradigm of deep learning — image recognition, recommendation systems, AlphaGo.

**Software 3.0** — natural language programs. Large language models (LLMs) are programmed with prompts, context, examples, and instructions written in natural language. The "code" is a prompt. The "compiler" is the model. The "runtime" is the context window.

![Three programming paradigms: Software 1.0 explicit instructions, Software 2.0 learned weights, Software 3.0 natural-language programs where the code is a prompt, the compiler is the model, and the runtime is the context window](diagrams/software-3-paradigms.svg)

> *"The hottest new programming language is English."* — Andrej Karpathy

This is not a metaphor. When you write a system prompt that instructs an agent to review pull requests, classify bugs, or generate test cases — you are programming. The artefact you produce is the prompt, the context, the agent configuration. These are software artefacts in the Software 3.0 sense.

Modern coding agents and their harnesses extend this further. A 500-line prompt — or a 5,000-line one — can be turned into a working system by an agent, then modified at every level (design, code, instructions retained for future runs) through additional prompts. The artefacts you accumulate this way — specs, rules, system prompts, knowledge files — start to behave like a codebase that compounds over time.

> 📖 Want to go deeper? Andrej Karpathy on the **LLM Wiki** concept — an agent-maintained markdown knowledge base that grows as you add to it, in contrast with RAG which rediscovers context on every query. A concrete example of prompts and context behaving as compounding software artefacts.
> https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f

**Why this matters for your team:** Software 3.0 does not replace Software 1.0 or 2.0. All three coexist in modern systems. But Software 3.0 introduces a new layer of programmable behavior — and teams that develop the skills to work in this layer pull ahead of those that do not.

---

## 1.2 AI-Assisted vs AI-Native — the real difference

Most teams that "use AI" are AI-Assisted. A few teams are AI-Native. The gap between them is not the tools they use — it is how they are organized.

Here is the distinction:

| # | | AI-Assisted | AI-Native |
|---|---|-------------|-----------|
| 1 | **Unit of work** | Individual task | Team pipeline |
| 2 | **AI output** | Suggestions, completions | Reviewed, committed artefacts |
| 3 | **Prompts, skills, specs** | In a shared folder or basic prompt library — not yet versioned or systematically reused | Shared, versioned, reusable |
| 4 | **Measurement** | "It feels faster" | Defined metrics, tracked per sprint |
| 5 | **AI knowledge** | Concentrated in 1–2 people | Distributed across all core roles |
| 6 | **When AI is used** | Ad hoc, when someone thinks of it | Embedded in every SDLC stage |

**A concrete example:**

*AI-Assisted team:* A senior developer uses Claude Code to generate boilerplate. It saves her 2 hours. Nobody else on the team knows which prompt she used. The next sprint, a different developer writes the same boilerplate from scratch.

*AI-Native team:* The same task is covered by a shared prompt template in the team's repository. Any developer runs it. The output is reviewed against a checklist. The artefact is committed. The time saved is logged. The prompt is improved based on output quality.

Same tool. Completely different operating model.

> 🎓 EPAM Learn: *AI.Delivery Program: Step Forward to AI-Native SDLC* — 56h facilitated program covering GenAI in SDLC, agents, RAG, production GenAI applications, and AI-Native culture. Directly addresses the operating model shift discussed above.
> https://learn.epam.com/catalog/detailsPage?id=3bcde1cf-7966-4507-8fee-fdc1df22a3cc

---

## 1.3 What "operating model" actually means

The word "model" in "operating model" is doing a lot of work. Let us be precise.

An **operating model** defines:

- **Who** does what (roles and responsibilities)
- **How** work flows from input to output (process)
- **What** is produced and handed off (artefacts)
- **How** performance is measured (metrics)

When we say **L3 is an operating model — not a toolset** — we mean:

> Installing Copilot, Cursor, Claude, or Claude Code on every developer's machine does not make you L3. It makes you a team with tools. L3 is what happens when those tools are embedded in a defined process, producing versioned artefacts, with measured outcomes, across all roles.

Think of it this way: a hospital does not become a high-performing hospital by buying the best medical equipment. It becomes one by having defined protocols, trained staff across all roles, measurement systems, and continuous improvement loops. The equipment is necessary but not sufficient.

The same logic applies to AI in software delivery.

**L3 in practice looks like this:**

- Every SDLC stage has defined AI touchpoints with expected artefact outputs
- Prompts, context files, and agent configurations are versioned in the repository
- AI Champions exist in every core role — not only engineering
- Productivity metrics are tracked and reviewed regularly
- The system improves itself: outputs feed back into prompt refinement

**L1 and L2 are stages on the path** — necessary stages, not failures. The goal of this bootcamp is to give you the understanding and tools to move your team toward L3. You will assess exactly where you are in Block 3.

> 📎 EPAM AI Maturity Program Framework: https://leap.epam.com/sp/ai-maturity-program/framework

---

### What L3 looks like as a profile

L3 is not a single skill — it is the convergence of three capability domains operating together. EPAM describes this as the **Full Stack Agentic Engineer** profile: not a new job title, but a verified capability profile.

![L3 Practitioner Profile: Full Stack Agentic Engineer](assets/l3-practitioner-profile-venn.png)
*Source: EPAM AI Run Framework*

The three domains:

- **Full Stack Software Engineer (the Foundation)** — end-to-end ownership: Data Model → API → UI. AI amplifies the scope a single engineer can cover, which makes the foundation more important, not less.
- **Agentic Tooling (going Deep)** — fluency with tools (Cursor, Windsurf, Claude Code, LangChain, LangGraph, CrewAI) and techniques (context engineering, prompt design, memory management, skills, `agents.md`). Surface-level adoption stays at "basic Copilot."
- **Delivery-as-Code (the Structure)** — structured artefacts that both humans and agents read: workflows (specify → plan → review), rules and commands, layered context (specs, system design plans), supervision architecture with human checkpoints, testing integration.

The value lives in the **center — AI-Native Workflows for a team**. Any one domain alone produces individual gains. The convergence is what transforms how a team delivers software.

You will assess where your project stands across all five maturity dimensions in **Kata 3 — Maturity Gap Analysis**.

---

## 1.4 Commodity vs Novel AI Capabilities

This distinction is critical for understanding the difference between L2 and L3 — and for making honest decisions about where your team is today.

**Commodity AI Capabilities** Proven, widely adopted features that have demonstrated clear benefits, gathered extensive user feedback, and evolved through multiple iterations. These are the approaches most practitioners know how to use effectively, supported by extensive training, best practices, and community guidance.

Examples:
- AI-assisted code completion (GitHub Copilot, Cursor, Claude Code)
- Drafting and editing documents, user stories, reports (Claude, ChatGPT)
- Generating test cases from acceptance criteria
- Summarizing meeting notes and discovery transcripts
- AI-assisted code review against defined standards

**Novel AI Capabilities** Experimental, advanced capabilities that go beyond standard practice. Not every novel feature guarantees better results immediately — but teams that adopt them earlier tend to gain productivity benefits sooner and build internal expertise that compounds over time.

Examples:
- Multi-agent workflows (orchestrator + specialist sub-agents across SDLC stages)
- Spec-driven development (agents that generate implementation from structured specs)
- Agents as code stored in version control and integrated into CI/CD
- Autonomous incident triage and runbook generation in Operate stage
- Evaluator agents that automatically assess output quality against defined criteria

**Why this distinction matters:**

| # | | Commodity | Novel |
|---|---|-----------|-------|
| 1 | **Maturity level** | L2 target | L3 target |
| 2 | **Risk** | Low — proven patterns | Higher — experimental |
| 3 | **Expected ROI** | Immediate, measurable | Delayed but compounding |
| 4 | **Team readiness** | Any team at L2 | Requires L2 foundation first |
| 5 | **Governance** | Standard review | Stronger governance required |

> The path is sequential: you cannot reliably operate Novel capabilities without first mastering Commodity ones. L2 is not a stepping stone to skip — it is the foundation L3 is built on.

---

## 📌 Recap & next

**What you covered in Block 1:** the three software paradigms (1.0 → 2.0 → 3.0) and why prompts, specs, and skills are now software artefacts in their own right; the operational difference between AI-Assisted and AI-Native teams; what "L3 as an operating model" means in concrete terms; and the Commodity vs Novel distinction that gates L2 → L3 progression.

**Next — Block 2:** the AI Factory model, the key SDLC stages where AI creates value, and the rule that ties everything together: **artefacts — not chats or prompts — are the unit of delivery**.

---

## 🔍 Check your thinking — Block 1

Before moving on, answer these:

1. In Karpathy's framework — when a BA writes a structured prompt to generate user stories from a discovery transcript, which paradigm is she working in?
2. Your team uses GitHub Copilot or Claude Code daily. Three developers love it. Two never touch it. Prompts are not shared. Is this AI-Assisted or AI-Native? What is the single biggest gap?
3. Name one Commodity AI capability your team uses today. Name one Novel capability your team could realistically target in the next 90 days.
