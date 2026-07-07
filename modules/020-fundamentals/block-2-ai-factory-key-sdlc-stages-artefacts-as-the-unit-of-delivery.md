# Block 2 — AI Factory. Key SDLC Stages. Artefacts as the Unit of Delivery

⏱ 20 minutes | Learning Outcome: **W2, W7**

---

## ⚠️ Before you use any AI tool on a client project

Comply with EPAM and client AI policies, and use only the tools they authorize. Policies and the authorized tool list evolve — always check the current version, and confirm with your Delivery Manager when in doubt.

> 📎 **EPAM AI Management System policy:** https://policy.epam.com/pages/policies/ai-management-system
> 📎 **Authorized AI tools and learning resources (LEAP):** https://leap.epam.com

---

## 2.1 What is the AI Factory?

The term "factory" is intentional. A factory is not a collection of machines — it is a **system** with defined inputs, defined outputs, defined stages, and a continuous improvement loop. Remove any one of those elements and you have a warehouse, not a factory.

The **AI Factory** is EPAM's model for AI-Native delivery: a reusable system that applies AI across every stage of the SDLC — not only coding — and produces versioned, reviewable artefacts at each stage.

Three properties define it:

**1. Reusable** — the prompts, specs, skills, context files, agent configurations, and workflows built for one project are designed to be reused across teams, roles, and engagements. Not rebuilt from scratch every time.

**2. Stage-aware** — AI is not applied uniformly. Each SDLC stage has specific AI interventions, specific roles involved, and specific artefact outputs. What an agent does in Discovery is different from what it does in Quality.

**3. Artefact-driven** — the output of every AI interaction that matters is a committed, reviewable artefact. Not a chat log. Not a prompt in someone's memory. An artefact.

> *"How do we make AI gains repeatable, measurable, and transferable across the team?"* — The AI Factory is the answer.

> 📎 **Going wider in this section:** this block introduces the AI Factory through the SDLC pipeline lens. **Block 7** widens the view to the full AI Factory framework — four pillars (Delivery Plan, Environment, People, Team Trajectory), a 3 × 3 stages-by-actors matrix, six environment primitives, five role profiles, and an eight-week ramp. The pipeline you see in this block overlaps most directly with the Delivery × Development cell of that matrix.

The three properties are easier to see than to describe. The diagram below puts one feature's journey through the Factory on a single page — `feature.md` enters at Concept on the left and leaves as a reviewed Pull Request on the right. Read it in five horizontal bands, top to bottom.

![AI Native Delivery Flow: SDLC stages over an artefact chain, stage-specific agent fleets, and a context engine drawing on project knowledge and project data](assets/ai-native-delivery-flow.png)
*Source: EPAM AI Run Framework*

- **P/SDLC stages** (top) — the four stages a feature passes through: Concept, Requirements Elicitation & Analysis, Solution Design, Implementation & Testing. These are the stages §2.2 breaks down.
- **Assets** — the artefact each stage produces: a Concept note, then a Feature Specification, a Feature Design, a draft implementation, and finally a Pull Request. Each one is committed and reviewed before the next stage consumes it — the artefact chain of §2.3.
- **Agent fleets** — the agents working each stage: a Research Agents Fleet in Concept, a Business Analysis fleet in Requirements, an Architecture Analysis fleet in Design, IDE and CLI coding agents in Implementation. Stage-aware by design — not one assistant doing everything.
- **Context Engine** — the layer that feeds every agent the project-specific grounding it needs to produce useful output instead of generic text. This is context engineering (§2.5) drawn as plumbing.
- **Project Knowledge and Project Data** (bottom) — what the Context Engine draws on: indexed content, API data stores, skills, and agents, sitting over the systems every team already runs — architecture docs, the knowledge base (Confluence), issue tracking (Jira), SharePoint, the code repository, test management.

The human icons sit at the stage boundaries — a PO at Concept, a BA defining the specification, an architect refining the design, a reviewer approving the Pull Request — while the agents do the production work between them. That is the line the tagline draws: **humans at the boundaries, AI at the core.** The human decides and approves at each handoff; the AI does the work in between.

---

## 2.2 Key SDLC stages — where AI creates value

The AI Factory operates across the key stages of delivery. Each stage has AI interventions, expected artefact outputs, and roles that own them.

| # | Stage | AI Interventions | Example Artefacts |
|---|-------|-----------------|-------------------|
| 1 | **Discovery** | Customer intelligence, knowledge discovery, intake standardization, synthetic experimentation | Discovery brief, stakeholder interview summary, market signal report |
| 2 | **Requirements** | Requirement hardening, artefact generation, OKR traceability, user story generation from transcripts | User story set, acceptance criteria, requirements traceability matrix |
| 3 | **Build** | Implementation planning, code generation, documentation bots, AI code review, context engineering | Code modules, architecture decision records (ADRs), context files (MD), PR review checklists |
| 4 | **Quality** | AI test generation, synthetic data at scale, test cases from user stories, automated validation | Test plans, synthetic datasets, test case libraries, defect reports |
| 5 | **Release** | Validation automation, off-cycle governance, hardening sprint optimization, change documentation | Release notes, deployment checklists, rollback plans, compliance sign-offs |
| 6 | **Operate** | Incident triage, log analysis, performance monitoring, feedback loops into agent context | Incident reports, runbooks, telemetry dashboards, prompt improvement logs |

**Two things to notice in this table:**

First — AI is not only for developers. Every delivery role has AI touchpoints in the Factory: Discovery and Requirements lean on BAs and PMs, Build on engineers and architects, Quality on QAs, and so on. The Factory is cross-role by design.

Second — every stage produces **artefacts**, not conversations. A user story generated by AI and reviewed by a BA is an artefact. A test case generated from that user story and committed to the repository is an artefact. The chain of artefacts is what makes delivery traceable, reviewable, and improvable.

![The six SDLC stages — Discovery, Requirements, Build, Quality, Release, Operate — each producing committed artefacts such as a discovery brief, user stories, code and ADRs, test plans, release notes, and runbooks](diagrams/sdlc-stages-artefacts.svg)

> 🎓 EPAM Learn: *AI SDLC Foundations* — the canonical EPAM course on AI across SDLC stages.
> https://learn.epam.com/catalog/detailsPage?id=589508c9-6f0c-4680-a72c-bcf01d437c96

---

## 🔍 Spotlight: DeepSearch / Research Mode in Discovery

The Discovery stage often requires synthesizing information from multiple sources simultaneously — market research, competitor analysis, existing client documentation, prior project artefacts, and external data. This is where **DeepSearch (Research mode)** — available in tools like Claude, Perplexity, and ChatGPT — becomes a practical AI Factory capability.

**What it does:** Instead of a single prompt-response interaction, DeepSearch runs multiple searches, retrieves and cross-references sources, and synthesizes findings into a structured output — iterative reasoning across an evolving evidence base.

**In the Discovery stage:**
- A BA uses DeepSearch to synthesize competitor landscape data from 15+ sources into a structured market signal report
- A PM uses Research mode to cross-reference client documentation with industry benchmarks and produce a gap analysis
- An architect uses DeepSearch to survey existing solutions before recommending a technology approach

**The output is always an artefact** — a committed, reviewed document. DeepSearch accelerates the research phase; the human role is to validate, edit, and commit the result.

**Important:** Apply EPAM data safety rules (section above) — do not input confidential client data into external DeepSearch tools without explicit approval. Use EPAM DIAL (epa.ms/chat) where available.

---

## 2.3 Why artefacts — not chats or prompts — are the unit of delivery

This is the most important conceptual shift in AI-Native delivery. Let us be precise about what we mean.

**A chat is ephemeral.** When you close the conversation, the context is gone. Nobody else can review it, build on it, or improve it. It produced no organizational value beyond the moment.

**A prompt in your head is invisible.** It cannot be shared, versioned, or improved by the team. When you leave the project, it leaves with you.

**An artefact is permanent, reviewable, and reusable.** It lives in the repository — or in a platform shared with all team members (Confluence, Jira, DIAL, a shared agent registry). It has an author, a review history, and a version. Another team member can pick it up tomorrow. Another team can adapt it next quarter.

Here is the distinction in practice:

| # | | Chat / Prompt | Artefact |
|---|---|--------------|---------|
| 1 | **Lives in** | Browser tab, personal notes | Repository, shared system |
| 2 | **Reviewed by** | Nobody | Team member, role owner |
| 3 | **Versioned** | No | Yes |
| 4 | **Reusable** | No | Yes |
| 5 | **Measurable** | No | Yes (quality, coverage, time) |
| 6 | **Survives team change** | No | Yes |

**A concrete example across two stages:**

A BA uses Claude to generate user stories from a discovery call transcript. She reviews them, edits two, and commits the user story set to Confluence under the sprint backlog. That is an artefact.

A developer picks up one of those user stories and uses Claude Code to generate a test plan against the acceptance criteria. He reviews it, adjusts edge cases, and commits it to the repository. That is an artefact.

The BA and the developer never had the same conversation with the AI. But their artefacts are linked, traceable, and reviewable. This is not yet a full AI Factory — it is an L2 pattern, and a good first step toward one. The Factory emerges when this pattern is consistent across stages, roles, and projects.

---

## 2.4 Spec spend vs run spend — the dollar shape of artefact-driven delivery

The artefact rule is a quality argument. It is also an economic one. Once you start measuring the bill, AI-Native delivery has a recognizable shape: you spend tokens once to specify, and many times to run.

**Spec spend** is human-driven, expensive per token, but small in volume. Writing `AGENTS.md`, drafting an evaluator, defining a tool schema, designing a prompt template — a senior engineer at a keyboard, paying full input and output rates. You do it once. It goes under source control.

**Run spend** is machine-driven, cheap per token, large in volume. The same specs are read by agents thousands of times — in CI, in scheduled jobs, in background coding sessions, in production. Cache reads on Anthropic cost 10% of normal input tokens. Batch jobs run at 50% of standard prices. Multi-stage agents fan out across cached prefixes that were committed once.

The shape of a mature team's bill follows the artefact graph.

| # | | Spec spend | Run spend |
|---|---|------------|-----------|
| 1 | **Who pays the tokens** | Human at keyboard | Agent in CI / background / production |
| 2 | **Frequency** | Once per artefact | Thousands per artefact |
| 3 | **Price per token** | Full input + output | Cache reads at 10%; Batch at 50% |
| 4 | **What lowers the bill** | Reuse across teams, stable prefixes | Cache hit rate, model routing |
| 5 | **Failure signal** | Spec rewritten every sprint | Long interactive sessions where a spec should run unattended |

Two consequences for how a mature team works.

**First — the expensive interactive session is the exception, not the workflow.** A developer who spends two hours in a Claude Code chat shepherding the agent through a task that has a clear spec is paying full token rates on every turn — and re-explaining context the agent has already been told. Anthropic publishes its own baseline: across enterprise deployments, the average is around **$13 per developer per active day, $150–$250 per month, with 90% of users below $30/day**. A team consistently 3× above that number is not getting more value — it is babysitting the agent. You will see this anti-pattern again in Block 5.

**Second — multi-agent runs cost roughly 15× a single chat turn.** Anthropic's published number from its multi-agent research system: agents use about 4× the tokens of a chat; multi-agent systems about 15×. The math is unforgiving — if the marginal task value is below ~$0.50, multi-agent is wrong by construction. The justification for spending 15× is high-value, repeatable work that the cached spec amortizes across thousands of runs.

![Spec spend versus run spend, shown as key numbers: $13 average per developer per active day, cache reads at 10% of input price, batch jobs at 50%, and multi-agent runs at 15 times a single chat turn](diagrams/spec-vs-run-spend.svg)

This is why the artefacts in 2.3 matter twice over. They make AI output reviewable and reusable (the quality argument). They also reshape the cost curve from "many expensive runs" to "one expensive spec, many cheap runs" (the economic one). A team that masters one without the other is not yet operating the AI Factory — it is paying for it.

---

### Point of view: who should pay for which tokens

A practical mental model for every EPAMer deciding whether a token spend is justified — and whose budget it belongs to.

**One question cuts through most decisions:**
> *Does this token spend make me / my team more capable — or does it execute work a client is receiving value from?*

If it improves capability → EPAM bears the cost. If it delivers client work → the client bears the cost. The moment you can answer that question consistently, token spend stops being overhead and starts being a managed input.

---

**Two phases, two cost owners**

| Phase | What it covers | Who can bear the cost | Why |
|---|---|---|---|
| **AI Factory creation** | Building prompts, skills, context files, evaluators, agent configs, kata practice, research | EPAM | Capability assets that improve every future engagement — spec spend by another name |
| **AI Factory operations** | Running client deliverables: user stories for a real sprint, tests in CI, code for a production feature, reports for a client | Client (project budget) | The client receives the output — it belongs in the engagement cost model |

---

**Three rules for EPAMers**

**Rule 1 — Improve → EPAM invests.**
Research sessions, skill development, building context files, drafting reusable prompt templates, running katas — any spend that makes the team faster or better. Not directly billable, but it compresses future billable token consumption. This is the spec spend that makes the Factory worth having. Treat it as a new way of learning.

**Rule 2 — Deliver → client pays.**
Any token spend that produces an artefact the client receives, or that runs an agent on a client task, is part of the engagement cost. Model it explicitly: `tokens/call × calls/month × price/token`. It should appear in the project economics, not vanish into overhead.

**Rule 3 — Reuse is the multiplier.**
A skill or context file built under Rule 1 and reused across ten engagements under Rule 2 is the economic justification for the AI Factory. Without deliberate reuse, Rule 1 and Rule 2 are two separate cost centers with no payoff. The artefact graph is how reuse becomes visible and measurable.

---

**The failure modes**

- **Treating all tokens as overhead** — conflates capability-building (an EPAM asset) with delivery execution (a client cost). Distorts engagement economics and removes the incentive to build reusable artefacts.
- **Treating all tokens as billable** — turns learning and skill-building into a client charge, which is both contractually wrong and practically unsustainable. EPAMers who stop investing in capability because it "costs tokens" regress to L1.
- **No model at all** — the most common failure. Token spend accumulates, nobody attributes it, and the bill arrives as a surprise rather than as a managed input. This is what a gateway like EPAM DIAL is designed to prevent.

> 📎 Reference materials: Anthropic, *Manage costs effectively (Claude Code)*
> https://code.claude.com/docs/en/costs

> 📎 Reference materials: Anthropic engineering, *How we built our multi-agent research system*
> https://www.anthropic.com/engineering/multi-agent-research-system

---

## 2.5 Context engineering — the hidden foundation

Artefacts do not appear from nowhere. Behind every high-quality AI output is **context engineering**: the practice of grounding AI tools with the information they need to produce useful, project-specific results.

Context engineering includes:

- **MD context files** — structured documents that explain the codebase, architecture decisions, coding standards, and design patterns. Kept under source control. Updated continuously.
- **System prompts** — role-specific instructions that define how an agent should behave for a given task.
- **Skills** — named, packaged agentic capabilities (e.g., Claude Skills) that bundle prompt, tools, and context for a recurring task. Versioned, shared across the team, invoked on demand.
- **Tools and scripts** — automations that make SDLC steps callable from an agent (run a test, open a PR, query a dashboard, fetch a Jira ticket). The interface between the agent and the project's existing systems.
- **MCP connections** — integrations that give agents access to project knowledge: Confluence, Jira, Git history, architecture docs.

![Context engineering components: MD context files, system prompts, skills, tools and scripts, and MCP connections together ground AI tools in project-specific information](diagrams/context-engineering-components.svg)

> Without context engineering, AI tools produce generic output. With it, they produce project-specific, role-appropriate, reviewable artefacts.

This is the difference between L1 (tools installed, output variable) and L2+ (tools grounded, output consistent). Context engineering takes 2–3 months of iteration to reach a mature state on a real project. It is not a one-time setup — it evolves with the project.

> 🎓 EPAM Learn: *GenAI Enablement Playbook* — context engineering practices and grounding patterns for GenAI delivery.
> https://learn.epam.com/catalog/detailsPage?id=82a88d8b-1455-4e6c-959a-0bac72377059
>
> 🎓 EPAM Learn: *Model Context Protocol (MCP) – Simply explained* — practical introduction to MCP, the standard for connecting agents to project knowledge sources.
> https://learn.epam.com/catalog/detailsPage?id=1f4abcd7-3d6c-4db4-a071-f5e06e47908f

---

## 📌 Recap & next

**What you covered in Block 2:** the AI Factory as a reusable, stage-aware, artefact-driven system; the key SDLC stages and their AI touchpoints; why **artefacts** (not chats or prompts) are the unit of delivery; the spec-spend vs run-spend cost shape that makes AI-Native delivery economically distinctive; and context engineering as the foundation that turns generic AI output into reviewable, project-specific artefacts.

**Next — Block 3:** the AI Maturity Matrix — five dimensions, three levels, and how to read your team's profile honestly instead of hiding behind a single score.

---

## 🔍 Check your thinking — Block 2

Before moving on, answer these:

1. Your QA engineer uses Claude to generate test cases in a chat session. She does not commit them — she uses them to inform her manual testing. Is this an artefact? What would need to change to make it one?
2. Name one stage in your current project where AI is **not** being used but could be. What artefact would that stage produce?
3. A new developer joins your team. How long would it take them to understand your project's AI setup — context files, prompt templates, agent configurations? What does your answer tell you about your current maturity level?
