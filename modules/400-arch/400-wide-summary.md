---
type: module-summary
module: 400-arch
track: wide
prerequisites: [10, 20, 100, 200, 300]
time_minutes: 50
page_budget: 1.5-a4
last_reviewed: 2026-07-12
---

# Module 400 — Architecture · Wide Summary

## In a nutshell

Architecture is where an ambiguous problem becomes a defensible structure — and in AI-native delivery, the diagrams, decisions, and budgets an architect produces are also the materials your AI tools read before they help. It sits after Consulting, Product, and Design and before Engineering: it takes in the redesigned journey and the requirements and hands back the structure the build runs against. The one idea to carry: **architecture produces the materials your AI tools consume — context, diagrams, decisions, budgets — and if it's not in the repo in a structured format, it doesn't exist for an agent.** A constraint stuck in someone's head, a PNG in last month's slides, or a wiki page nobody reopens is invisible to a tool, so the tool guesses. The Wide path is for every non-architect role: learn to recognise these materials and ask for the missing one, not to draw the architecture yourself.

## Role Context

- **Who it's for.** All learners — every role that consumes an architect's materials: consultants, PMs/BAs, designers, engineers, QA, data, infrastructure, security, delivery, and management.
- **What the role does.** Mines context into structured constraints, generates genuinely different options before committing, chooses one with evidence and records it as an ADR, structures the solution (C4 diagrams, integration contracts), sets measurable NFR budgets, and stress-tests the design with a pre-mortem.
- **Where it sits.** Downstream of Design and PROD/BA, upstream of Engineering. It receives the redesigned journey, the agent-ready handoff, and the requirements; it hands back the C4 pack, the decisions, and the budgets that the build, the test plan, and the deployment all run against.
- **What they don't own.** Final ownership of production code, the sprint backlog, or production sign-off — those sit downstream in Engineering. Architects are often hands-on in the code every day; the carve-out is about where accountability sits, not staying out of the repo.
- **The L2 → L3 shift.** The L2 architect uses AI to draw diagrams and draft ADRs but still owns every decision in documents humans read once; the L3 architect makes decisions agent-readable constraints (an ADR a coding agent can't quietly reverse) and ships automation agents that run the role's recurring work.

## Why this matters for you

Architecture is what AI agents are worst at — it needs long-range coherence and reasoning about constraints nobody wrote down — yet those artefacts are the most undersupplied, so structuring them is where your AI tools gain the most accuracy. Every time you ask a tool to generate code, draft a test, or propose a design, it fills the gaps from whatever context it can see, and a missing or broken material is why the output drifts. You don't need to become an architect. You need to recognise these materials, know what "good" looks like, and tell an architect what you need and why.

![An architect's four materials in two forms side by side — discovery, solution structure, decisions, and NFR budgets shown first as their traditional form a tool can't read (tribal knowledge, PNGs in slides, a wiki page, "should be fast") and then as their AI-native form in the repo (a four-layer context pack, diagrams-as-code plus boundary contracts, an ADR with an Agent-Readable Summary, a number with an enforcement chain).](diagrams/wide-summary-materials-trad-vs-native.svg)

## Topic recap

The track runs in four short blocks plus the tool that produces them — here's each in brief.

- **Discovery (Block 1).** The architect's first job: surface what the team knows but never wrote down into a four-layer context pack — business, product, engineering, regulatory — that an agent can read. Implicit constraints are the biggest risk to AI-assisted delivery, and the quality test is whether an agent could ingest the artefact directly and produce measurably better output. Discovery also produces a challenge list and a current-state map; without the challenge list, the pack is a description, not a diagnosis.
- **Solution structure (Block 2).** How the system's parts relate, written as diagrams-as-code (C4 in the repo) instead of PNGs in slides, so agents can parse, diff, and update them. Integration boundaries become explicit contracts — MCP gives an agent its reach, a Skill gives it a repeatable procedure — instead of "ask Team B." A prior decision sits above all of it: pick the simplest feature shape that fits (standard service, automation, workflow, or agent).
- **Decisions / ADRs (Block 3).** A decision record captures what was decided, why, and what was rejected, living in the repo as markdown rather than a wiki page. The line that matters is the Agent-Readable Summary — it turns a document for humans into a constraint a tool applies, so the AI stops re-proposing options the team already rejected. Accepted ADRs are never edited; a new ADR supersedes them.
- **NFR definition and enforcement (Block 4).** "Should be fast" becomes a complete requirement: metric or invariant, target, conditions, and enforcement across five families — latency, cost, quality, reliability, and security & compliance. Cost and quality already exist in software architecture; AI makes per-request cost and statistically evaluated output quality first-class operating constraints.
- **EPAM Technology Copilot (implementation example).** Technology Copilot is one implementation path for mining and drafting the module's five materials from existing project documents. It generates four linked context sets — Business, Product, Architecture, and Engineering — and exposes them through an MCP server as the access mechanism. A separate boundary contract governs roles, permissions, data scope, rate limits, ownership, and escalation. The tool drafts; the architect reviews, corrects, and decides.

![The four materials in the order an architect produces them — Discovery (→ context pack and challenge list) feeds Solution structure (→ C4 and boundary contracts), which feeds Decisions/ADRs (→ constraints with Agent-Readable Summaries), which feeds NFR budgets (→ numbers with an enforcement chain); all four land in the repo, where every downstream role's AI tools read them.](diagrams/wide-summary-materials-flow.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| C4 model | A four-level way to draw a system — context, containers, components, code; L1–L2 carry the everyday communication. |
| [ADR](modules/000-glossary.md#adr-architecture-decision-record) | Architecture Decision Record — a short note capturing one decision, its reasoning, and the alternatives that were rejected. |
| ADL | Architecture Decision Log — the full collection of a project's ADRs, its decision audit trail. |
| [NFR](modules/000-glossary.md#nfr) | Non-Functional Requirement — a quality target (speed, cost, reliability, security) the system must meet. |
| [MCP](modules/000-glossary.md#mcp-model-context-protocol) | Model Context Protocol — the standard by which an AI tool discovers and uses external tools and data ("USB-C for AI tools"). |
| [Agent Skill](modules/000-glossary.md#agent-skill) | A reusable procedure packaged as a `SKILL.md` an agent loads on demand when a task matches it. |
| [fitness function](modules/000-glossary.md#fitness-function) | An automated check that tests whether the system still meets a budget, run in CI. |
| pre-mortem | A fresh-session adversarial review that tries to break a design before production does. |

## Key takeaways

1. Discovery comes before diagrams — mine the constraints that shape a design before drawing it, or the design unravels the first time a hidden constraint surfaces.
2. The test for any architecture material: could an AI agent ingest it directly and produce measurably better output? If not, it isn't structured enough to count.
3. A decision becomes a constraint only when it carries an Agent-Readable Summary; without one, your AI tools keep re-proposing options the team already rejected.
4. A budget is a number with an enforcement chain — written budget → fitness function → CI gate. Miss any link and the budget is fiction.
5. Pick the simplest feature shape that fits; reaching for an agent — or worse, multi-agent — is a choice to justify, not a default.
