---
type: module-summary
module: 500-eng
track: wide
prerequisites: [10, 20, 100, 200, 300, 400]
time_minutes: 60
page_budget: 1.5-a4
last_reviewed: 2026-06-18
---

# Module 500 — Engineering · Wide Summary

## In a nutshell

Two engineers run the same task with the same AI. One leaves a trail anyone can follow; the other ships a pull request that says "AI helped write this" and nothing more. That gap is the whole point of this track: **AI-assisted work is trustworthy only when someone outside the author's head can reconstruct what was checked, by whom, against what.** Engineering is where the spec becomes running code — it comes after Consulting, Product, Design, and Architecture. The Wide path is for every non-engineering role: you learn to recognise reliable AI-assisted engineering and ask for the evidence when it's missing, not to write the code yourself.

## Role Context

- **Who it's for.** All learners who do not specialise in Engineering: consultants, PMs/BAs, designers, architects, QA, data, infrastructure, security, delivery, and management.
- **What the role does.** Builds the layered context bundle, writes a spec before coding, directs the AI to implement, generates independent tests, reviews the diff, enforces quality in CI, and ships a PR that links all of it together.
- **Where it sits.** Downstream of Architecture and Design, upstream of Quality. Engineering receives the spec package, the prototype, and the architecture pack; it hands back working code plus the evidence that QA, Security, and Infrastructure act on.
- **The common failure.** Engineering gets a ticket with no spec, builds against the ticket, and ships code that answers a different question from the one the team asked.
- **L2 → L3 shift.** The L2 engineer uses AI and accepts the output when tests turn green; the L3 engineer treats the workflow as a system that produces auditable evidence — context, spec, independent tests, review, and a PR anyone can reconstruct.

## Why this matters for you

You may never write production code. But your team will ship code that AI helped produce, and you will be asked to act on it — schedule it, sell it, secure it, deploy it, test it, or design around it. This hour gives you the vocabulary to join those conversations and the questions to ask when the evidence behind a change is thin, without taking the engineer's word for everything. The same skills let you read the codebase yourself: with an approved tool you can ask "what statuses can an order have?" instead of waiting for an engineer to find out.

![Same task, same AI, two outcomes: a five-dimension comparison of the shortcut (vague context, tests in the same session, a bare PR, days to trace a break) against the workflow (context loaded first, tests from a separate session, a PR carrying context and gaps, minutes to trace).](diagrams/wide-summary-shortcut-vs-workflow.svg)

## Topic recap

The track runs in six short blocks — here's each in brief.

- **Local setup and guardrails (Block 1).** How an AI-assisted environment is set up before any AI helps: the repo (the team's code under version control), the rule file the AI reads every session, and the three context layers — hot (always loaded), warm (loaded by task), cold (loaded for history). Two guardrails frame it: use only approved tools, and start read-only when you're exploring. Warm context does the most work and is the layer that quietly goes stale.
- **AI-assisted development (Block 2).** The careful loop, in order: requirement → plan and context → code → independent tests → review → evidence. Two ideas carry it — context (what the AI can read before it starts) matters more than clever prompting, and you write a short brief before building so you have something to check the output against. Match the model tier to the task; the most capable model isn't always the right one.
- **How a change moves, and where controls run (Block 3).** A change travels as a commit on a branch, proposed in a pull request — and the PR is where the evidence of an AI-assisted change lives. Hooks run on one engineer's laptop and break when the tool changes; CI required checks run on the shared server and apply to every change, so they are the real enforcement. The evidence a PR carries scales with risk: a rename needs nothing extra, an auth or billing change needs a full provenance note.
- **Independent verification (Block 4).** A test has to be independent from the code it checks: tests written in the same session as the implementation share its blind spots and pass for the wrong reason, while tests built from the requirement in a fresh session fail when the code misses the spec. Four lenses help you read any AI-assisted change — behaviour preservation, hidden assumptions, drift from spec or architecture, and confirmation without evidence — and none needs you to read code.
- **Coding agents (Block 5).** Agents now run from a terminal and can read a repo, write code, and open PRs on their own. The first question is whether a human watched: supervised work is spot-checked, async work must be reconstructed from the evidence it leaves. A skill packages a repeatable procedure once so the agent runs it on demand; an MCP connection gives the agent live data — the codebase, a database, a ticket — instead of a pasted copy.
- **Talk to your code (Block 6).** The capability you take away: ask your own codebase grounded questions with an approved, read-only tool instead of waiting for an engineer. A trustworthy answer has a shape — scope the files, ask specifically, request `file:line` sources, and ask what couldn't be verified. An answer with no sources and no named gaps is a hypothesis to check, not a finding. Never paste secrets or client code into an unapproved tool.

![The AI-assisted engineering loop as seven steps — context, spec, implement, independent tests, four-lens review, CI required check, PR provenance — each tagged with the question the Wide path asks at that step.](diagrams/wide-summary-engineering-loop.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| PR (pull request) | The proposal to merge a branch's changes; the place reviewers and automated checks act before code lands. |
| repo (repository) | The folder of code under version control — the team's single source of truth. |
| commit | One saved snapshot of a change, with a message describing what changed and why. |
| branch | A separate line of work that doesn't affect the main code until it's reviewed and merged. |
| [spec](modules/000-glossary.md#spec-package) | The written acceptance criteria the code must satisfy — the ground truth tests are written against. |
| CI / CI/CD | Continuous Integration — automated checks that run on a shared server for every push, not on one laptop. |
| [ADR](modules/000-glossary.md#adr-architecture-decision-record) | Architecture Decision Record — a short note capturing one architectural choice and the reasoning behind it. |
| rule file | The repo-specific file an AI tool reads automatically every session (`CLAUDE.md`, `.cursorrules`, `AGENTS.md`). |

## Key takeaways

1. "Show me the context the AI had loaded" tells you more than "show me the prompt" — what the AI can read, not how the request is phrased, shapes the output.
2. Independent tests come from the requirement in a separate session; tests written beside the code only confirm what the code already does.
3. A hook on one laptop isn't enforcement — if a control matters, it lives in a server-side CI required check that blocks merge.
4. Match the evidence you ask for to what the change can break: nothing extra on a rename, a full provenance note on auth, billing, or data.
5. You can ask your own codebase questions — but trust the answer only when it cites `file:line` sources and names what it couldn't verify.
