---
type: module-summary
module: 400-arch
track: wide
prerequisites: [10, 20, 100, 200, 300]
time_minutes: 50
last_reviewed: 2026-06-15
---

# Module 400 — Architecture (Wide) — Summary

## What this Wide track is about

Architecture is the role that produces the materials the rest of the team — and its AI tools — read every day: the context that frames the work, the diagrams that show the system shape, the decisions that constrain it, and the budgets that say what "good enough" means. In AI-native delivery those materials stop being slide decks for humans and become structured text in the repo that an AI agent can parse on every invocation. The durable anchor is one sentence: *if it's not in the repo in a structured format, it doesn't exist for an agent*. This Wide track is for every non-architect on the team — engineers, QA, PMs, BAs, designers, data, security, infra, delivery, management — who consumes an architect's output and now needs to recognise the AI-native version of each material, spot when one is missing, and ask for it in the form the team's tools can use. You also drive an AI assistant through the full architectural workflow once on Meridian — from mining context through to a fresh-session pre-mortem — so you experience what good looks like end to end.

## What you'll learn

- Mine a project brief into a four-layer context pack (business, product, engineering, regulatory) and surface the implicit assumptions the brief never states.
- Generate three genuinely-different architectural options for a load-bearing decision and reject the look-alikes an AI passes off as alternatives.
- Draft Mermaid C4 L1 and L2 diagrams in the repo, plus a runtime sequence diagram, a dependency graph, and one integration contract for a critical cross-channel flow.
- Score options against constraints, choose one with evidence, and author ADRs whose Agent-Readable Summary stops a coding agent quietly reversing the decision.
- Place design patterns on the diagram with a named trade-off per pattern, instead of reciting a generic catalog.
- Write seven NFR budgets across five families (latency, cost, quality, reliability, security & compliance), each tied to a container and a CI test approach.
- Run a fresh-session adversarial pre-mortem on the design — 10× load, hostile inputs, partner outage — and either patch each weak point or accept the risk with a named owner.
- Identify which of the four AI-feature shapes (standard service, automation, workflow, agent) actually fits, instead of defaulting to "agent."
- Articulate to an architect what specific material your role's AI tool needs, in what format, and why.

## Key concepts & vocabulary

| Term | One-line meaning |
|------|--------------------------|
| **[Context Pack](../000-glossary.md#context-pack)** | The structured set of constraints, dependencies, and assumptions an AI agent (and a new joiner) needs before it can help — the architect's first deliverable. |
| **Four-layer context document** | The split that turns a brief into agent-readable text — business, product, engineering, and regulatory — each feeding a specific downstream role's AI tool. |
| **Diagram-as-code** | A diagram written as text (Mermaid, D2, PlantUML) that lives in the repo next to the system, parsable and updatable by an AI agent — the AI-native replacement for PNGs in slide decks. |
| **C4 model** | A four-zoom-level convention (L1 system context, L2 containers, L3 components, L4 code) for diagramming software architecture; L1 and L2 are the all-learner levels. |
| **Integration boundary contract** | An explicit specification of where one system or agent ends and another begins — what it can access, what's off-limits, who owns it — the AI-native replacement for "ask Team B." |
| **[MCP (Model Context Protocol)](../000-glossary.md#mcp-model-context-protocol)** | The emerging "USB-C for AI tools" standard that defines how agents discover and use external tools and context; per-server scoping (read-only vs write, rate limits) is where boundaries get expressed. |
| **[Agent Skill](../000-glossary.md#agent-skill)** | A reusable instruction pack (a folder with a `SKILL.md`) the agent loads on demand for a recurring procedure — the *how-to* counterpart to MCP's *capabilities and data*. |
| **AI-feature shape** | The four-rung escalation ladder for designing an AI feature — standard service, automation, workflow, agent — picked simplest-first, with multi-agent treated as a smell to justify. |
| **[ADR (Architecture Decision Record)](../000-glossary.md#adr-architecture-decision-record)** | A short structured markdown file capturing what was decided, why, and what alternatives were rejected — accepted ADRs are immutable and superseded by new ones, never edited. |
| **Agent-Readable Summary** | One or two sentences inside an ADR written specifically so an AI tool parses and applies the constraint — the line that turns a wiki page into a guardrail. |
| **[NFR](../000-glossary.md#nfr) budget** | A concrete number with units (e.g., "p95 < 1500ms in the EU including PSD2 SCA") that defines how fast, cheap, reliable, or compliant a feature must be — never "should be fast." |
| **Five NFR families** | Latency, cost, quality, reliability, and security & compliance — cost and quality are new for AI features; security & compliance is the family teams most often state as prose instead of a number. |
| **[Fitness Function](../000-glossary.md#fitness-function)** | An automated check (CI gate or runtime alert) that validates whether a budget still holds — without one, the budget is a wish. |
| **EPAM Technology Copilot** | EPAM's tool that mines an engagement's existing inputs (RFP, requirements, transcripts, docs) and generates four context sets (business, product, architecture, engineering) exposed via one MCP server every role's AI tool can read. |
| **Adversarial review (fresh-session pre-mortem)** | A stress-test of an architecture pack run in a *fresh* AI session that has never seen the design rationale — the only way to escape the design's own blind spots before production runs the experiment for you. |

## Core claims

1. **Architecture produces the materials your AI tools consume.** Context, diagrams, decisions, and budgets that live in slide decks, wikis, or someone's head are invisible to an AI agent — and the tool produces garbage in their absence.
2. **Discovery comes before any diagram.** Drawing the first idea the AI proposes skips the actual architectural job — generating real options and choosing one with evidence — and inherits the AI's default instead of a defended decision.
3. **Diagrams-as-code beat PNGs because agents can parse, diff, and update them.** A Mermaid C4 pair in the repo is current; a Visio screenshot in last month's deck is not — and a vision model reading a screenshot can't be trusted to diff or edit it.
4. **A decision is only an agent-readable constraint when it carries an Agent-Readable Summary.** Without that line, a coding agent will quietly re-propose the option the team already rejected, and the wiki page nobody reopens won't stop it.
5. **A budget is a number with an enforcement chain — anything else is a wish.** "Should be fast" with no fitness function and no CI gate is fiction; AI features add cost and quality as budget families because their output is non-deterministic and their bills are variable.
6. **Pick the simplest shape that fits.** Most of a system is still plain code; an automation or a workflow usually beats an agent, and *multi*-agent is a choice to justify, not a default — and the shape itself is an ADR.
7. **You break the design on purpose, in a fresh session, before production breaks it for you.** Same-session reviews defend the design that produced them; only an adversarial pre-mortem with no shared context surfaces the load, hostile-input, and partner-outage failures that matter.
