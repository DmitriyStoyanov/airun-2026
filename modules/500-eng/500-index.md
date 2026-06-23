---
type: role-module
module_id: 500
title: Engineering
created: 2026-05-27
last_reviewed: 2026-06-19
status: review
role_focus: [software-engineer, frontend-developer, backend-developer, full-stack-developer]
audience_wide: all
audience_deep: role_focus
prerequisites: [10, 20, 100, 200, 300, 400]
consumes_from: [200, 300, 400]
carries_forward_to: [600, 800, 900, 1000, 1111]
wide_theory_minutes: 60
wide_katas_minutes: 135
final_kata_minutes: 60
deep_theory_minutes: 265
deep_katas_minutes: 330
total_minutes_wide_only: 255
total_minutes_with_deep: 850
tags: [engineering, rule-file, context-engineering, layered-context, hot-warm-cold, agents-as-code, skills, MCP-server, hooks, CI-required-checks, spec-driven-development, greenfield-spec, brownfield-delta, REMOVED-accounting, seven-lenses, adversarial-review, pre-mortem, edge-case-hunter, independent-tests, context-isolation, session-log, PR-provenance, replay-packet, session-observability, model-tiers, subagents, CLAUDE-md, AGENTS-md, reference-cases]
---

# Module 500 — Engineering

**Focus:** Equip the whole team to recognise reliable AI-assisted engineering evidence — context layers, spec discipline, independent tests, and provenance — and equip engineers to produce it: a layered context bundle, spec-driven delivery loop, seven-lens code review, CI-enforced quality gates, and a PR that every downstream role can audit without asking the engineer to reconstruct the session.

**Deep for:** Software Engineers, Backend Developers, Frontend Developers, Full-Stack Developers, Platform Engineers.

**Total time per learner:**
- Wide path: 60 min Theory + 135 min Katas (9 × 15) + 60 min Final Kata ≈ 4h15
- Deep path (own role): + 265 min Theory + 330 min Katas (11 × 30, core path) ≈ +10h (Final Kata is universal — done once)

Every role on an AI-native team ends up acting on code that AI helped write — you schedule it, sell it, secure it, test it, deploy it, or build the next feature on top of it. To do that well you don't need to write the code, but you do need to recognise what reliable AI-assisted engineering looks like and ask for the evidence when it's missing. That is what the Wide path teaches every team member, whatever your role.

For the engineer, the shift goes deeper. The engineer is where the spec becomes running code. The L2 engineer uses AI tools and accepts output when tests turn green. The L3 engineer treats the AI workflow as a system: a layered context bundle the agent reads before every session, a spec that is the contract before any code is written, tests generated in a separate session that has never seen the implementation, and a PR that carries enough evidence for QA, Security, and the next engineer to reconstruct what happened and why. The Deep path gives engineers the ten disciplines to produce that evidence.

**Objectives**
- **Learn to do:** direct an AI coding agent through a complete feature delivery on a sandbox repo — context setup, spec, supervised implementation, independent tests, a CI-gated PR, a reviewed refactor, and a by-hand-vs-agent comparison (Wide); produce the full ten-discipline evidence chain and a CI-enforced quality gate for a real feature on your own stack (Deep)
- **Skills (role):** context engineering (hot/warm/cold layered bundle); spec-driven delivery (greenfield spec and brownfield delta with supervised agent direction); independent verification (independent test generation, seven-lens and adversarial review); CI gate authorship and PR provenance
- **Skills (tooling):** Claude Code CLI, Cursor, CLAUDE.md / AGENTS.md rule files, `/model` tier switching, subagent dispatch, Skill authoring and packaging, GitHub PRs & branch protection, GitHub Actions CI, pytest and ruff (Wide)
- **Outcome:** CLAUDE.md + layered context bundle + working CLI + independent tests + CI workflow + refactor notes + repo Q&A + by-hand-vs-agent comparison (Wide); feature spec or delta + context bundle + session log + independent tests + seven-lens review + adversarial findings + CI gate + PR provenance block (Deep); engineering role-agent spec (Final Kata)
- **Tested by:** K 5.W.1–9 (Wide kata series) + K 5.3 (Final Kata); the Deep path adds K 5.D.1–13

---

## 0 — Role Context

> **How to read this section.** Two audiences share it. If Engineering is your role, this is your own role description — read it as the L3 standard you produce against. If you take this module Wide — PROD/BA, design, architecture, QA, data, infrastructure, security, delivery, or management — read it to understand the role you collaborate with and the evidence reliable AI-assisted engineering should hand you. You are not expected to do the engineering; you are expected to recognise it.

### 0.1 — Role names and who they apply to

This module is for everyone on a delivery team. If you write, modify, or ship code as a primary work product, the Deep path is yours — it teaches you to produce the engineering evidence. Everyone else — PROD/BA, design, architecture, QA, data, infrastructure, security, delivery, or management — takes the Wide path and learns to recognise that evidence and ask for it when it is missing. Common engineering job titles (Deep):

- **Software Engineer** — writes and maintains application code across the stack; owns implementation quality and the engineering evidence that supports review.
- **Backend Developer** — owns server-side logic, APIs, data access, and service integrations.
- **Frontend Developer** — owns the client-side layer: UI components, browser interactions, and frontend performance.
- **Full-Stack Developer** — owns both layers and often coordinates the handoff between them.
- Common synonyms across firms: Application Engineer · Platform Engineer · Developer · Senior Engineer · Software Developer · Principal Engineer · Staff Engineer.

If your title varies, the test is functional. Do you spend material time writing, reviewing, or shipping code on a team that uses AI tools? If yes, this module covers you Deep — the Deep path teaches you to produce the evidence. If instead you act on code that AI helped produce without owning the implementation — you schedule it, sell it, secure it, test it, deploy it, or build on it — the Wide path covers you, and teaches you to recognise that evidence and ask for it when it is missing. On an AI-native team, every engineer — regardless of seniority or specialisation — has to understand what reliable AI-assisted work looks like so they can produce it and recognise it in review; every other role has to recognise it well enough to act on it.

### 0.2 — Role description and core duties

The engineer owns the surface between *"here is the spec and design"* and *"here is working, shippable code with evidence that it does what the spec required."* In observable verbs:

- **Builds and maintains** the layered context bundle — the hot rule file, the warm reference files, the cold archive — so every AI session starts from the team's actual conventions, not a cold guess from training data.
- **Specifies** before implementing: writes a greenfield spec with **acceptance criteria** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`), **NFRs** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#nfr`), and edge cases, or a brownfield delta with explicit ADDED / MODIFIED / REMOVED accounting.
- **Implements** in supervised or async mode, capturing rejected alternatives and discovered constraints in a session log.
- **Generates independent tests** in a context that has not seen the implementation, from the spec alone, so the test surface does not share the implementation's blind spots.
- **Reviews** AI-generated code with seven structured lenses plus at least one adversarial pass before opening a pull request.
- **Enforces** quality at the CI layer — server-side required checks that survive tool changes, not only local hooks.
- **Ships** PRs with a provenance block that links the spec, the tests, the review, and the session log so any downstream role can audit the chain without asking the engineer to reconstruct it.
- **Packages** repeatable workflows as portable Skills so the next engineer — or the next agent — can follow the same procedure without reinventing it.

What this role does *not* own: product scope (PROD/BA owns the spec; engineering implements it), the architecture record (Architects own the ADRs; engineers implement within them), QA sign-off (QA runs the eval harness against the production signal), and deployment scheduling.

### 0.3 — Main processes

The ten disciplines that structure engineering work at L3 (each maps to a section of Deep Theory):

- **Layered context engineering** — building, versioning, and refreshing the hot/warm/cold context bundle as repo reality changes (5.1).
- **Agents-as-code harnesses** — rule files, Skills, MCP servers, slash-commands, hooks, and CI required checks, each at the right scope (5.2).
- **Spec-driven development** — four-phase greenfield flow (spec → plan → tasks → implementation) and brownfield delta flow (ADDED / MODIFIED / REMOVED) with living spec discipline (5.3).
- **AI code review** — business requirements review before implementation, seven-lens review of the generated diff, and adversarial pre-mortem and edge-case-hunter passes (5.4).
- **Modernization and reverse engineering** — reading existing code, producing a delta-spec, and applying the brownfield flow to keep the REMOVED section honest (5.5).
- **Test data synthesis and independent test generation** — representative test data at the right model tier; tests generated in a context that has never seen the implementation (5.6).
- **Build, integration, and CI enforcement** — server-side required checks that survive tool changes, and the line between what belongs in a hook and what belongs in CI (5.7).
- **Database engineering discipline** — the irreversibility boundary for schema migrations and the validation protocol before any DDL runs against non-test data (5.8).
- **Application knowledge and log mining** — using the agent to answer questions about the codebase for roles that cannot read code directly (5.9).
- **Maintenance, supervision, provenance, and replay packets** — session observability, PR provenance blocks, and the replay packet that makes a failing agent run reproducible (5.10).

### 0.4 — Role in SDLC

Engineering sits **downstream of Architecture and Design** and **upstream of Quality**. The central audience contract:

| Your role | You send Engineering | You expect back |
|---|---|---|
| PROD/BA | **Spec Package** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#spec-package`): acceptance criteria, eval rubric, NFRs | Code that satisfies the ACs, with evidence the engineer can point at |
| Design | Agent-ready handoff: CONTEXT.md, SPEC.md, AI-AC, clickable prototype | An implementation that respects the spec and design constraints |
| Architecture | Architecture Context Pack: ADRs, NFR budgets, component map, dependency notes | Code and PRs that stay within the documented architectural boundaries |
| Quality | Test evidence (what was verified, under what isolation, against which spec) | Independent tests + seven-lens review findings + CI gate configuration |
| Security | Security-lens findings from code review | Security-cleared implementation with provenance tracing any sensitive decision |
| Infrastructure | Operational impact assessment (latency, throughput, infra cost) | Deployable code with operational requirements documented in the PR |

The most common upstream failure: Engineering receives a ticket without a spec, implements against the ticket, and produces code that answers a different question from the one the product team asked.

### 0.5 — How the role changed with AI (general)

Two shifts, at high level:

- **Shift 1 — AI accelerates the implementation work itself.** Code generation, refactoring, modernization, documentation, test scaffolding. This applies on every project — greenfield, brownfield, and maintenance alike. The engineer's day moves from typing code to directing the agent, loading context, and reviewing the output for gaps the agent cannot catch.
- **Shift 2 — when the agent produces the code, the engineer owns the evidence.** A change the engineer typed carries implicit provenance — the engineer's knowledge was in the code. A change the agent generated has no provenance unless the engineer builds it explicitly: spec, context, session log, review, and a PR that links all of them.

What collapsed: mechanical code authoring, boilerplate generation, first-pass test scaffolding, search-and-replace refactors. What amplified: context curation, spec quality requirements, review depth, CI gate authorship. What survived and got more valuable: judgement — what the spec actually requires, which part of the diff needs more scrutiny, and when to reject the agent's first instinct.

### 0.6 — What changed at L2 (AI-assistant)

At L2 the human still owns the implementation; AI is a copilot. Where AI assists:

- Autocomplete and code completion inside the IDE.
- Generating boilerplate, scaffolding, and test stubs from the current file context.
- Explaining unfamiliar code sections and suggesting refactors.
- Drafting first-pass implementations from a ticket description.

Stays human at L2 (the lines that do not move): **architectural decisions**, **security-sensitive code paths**, **the merge button**, and **"is this implementation correct for this specific requirement?"** A developer who uses AI only for autocomplete, explanation, and first-pass generation is operating at L2.

### 0.7 — What changed at L3 (AI-native)

At L3 the workflow restructures around a layered context system, a spec-first discipline, and a provenance chain. The role's scope expands; it does not disappear. The concrete shifts:

- **Context bundle as repo infrastructure.** The hot rule file, the warm reference files, and the cold archive are versioned alongside the code. Updates are triggered by the same events that trigger **ADR** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#adr-architecture-decision-record`) changes — not by periodic memory.
- **Spec before session.** Every non-trivial feature starts with a written spec that the agent implements against. The spec is the single source of truth the review checks against. When the spec changes, the PR carries the change.
- **Independent test generation.** Tests are produced in a session that has not seen the implementation — a structurally different starting point from "the same agent writes the code and the tests." The gap between what the tests cover and what the spec requires is the engineer's review responsibility.
- **Seven-lens review as a structured practice.** Code review is not "does this look right?" — it is seven passes, each looking for a different class of AI-generated gap (behaviour preservation, hidden assumptions, spec drift, test independence, edge cases, security surface, over-engineering).
- **CI required checks as the enforcement floor.** Controls that matter go server-side. A hook that runs on one engineer's workstation is not enforcement; a required check that blocks merge is.
- **PR provenance as the evidence package.** A PR that says "AI assisted" is not documented. A PR that links the spec, the session log, the independent tests, the seven-lens review, and the adversarial findings is the evidence package any downstream role needs to act on the change with confidence.

The Wide path teaches you to *recognise and evaluate* this evidence. The Deep path teaches you to *produce* it.

---

## 1 — Theory

| Path | File | Time |
|------|------|------|
| Wide (all learners) | [500-wide-theory.md](500-wide-theory.md) | ~60 min |
| Deep (engineers) | [500-deep-theory.md](500-deep-theory.md) | ~265 min (ten sub-sections, most layered Intermediate → Advanced → Expert) |

---

## 2 — [Materials and Links](500-materials-links.md)

Tool references (Claude Code CLI, AGENTS.md spec, GitHub Actions, pytest, ruff), internal knowledge links, optional external references, and the reference-case task menu (learner-project — the log-summariser sandbox for Wide, your own-stack repo for Deep).

---

## 3 — Practice

> **How this connects to what you built.** In the Consulting, Product, Design, and Architecture modules you took one subject — your own project, or a reference case (Meridian or Kepler) — from an opportunity through a spec, a clickable prototype, and an architecture pack. Engineering is where those become running code: the Wide series builds a small, runnable tool you can tie back to that platform, and the Deep series implements a real feature on your own stack, seeded by the Architecture Context Pack you carried forward. Keep the same subject you carried upstream; the connection is an overlay on the practice, never a hard dependency.

> **Practice rule for every kata and the Final Kata in this module:** the Wide series runs on the log-summariser CLI sandbox — all context, data, and code is AI-generated on your laptop; synthetic logs only, no real customer data, no production deployments. If you have a real backlog item that fits in ~15 min of AI-assisted work, use that instead. The Deep series runs on a real repo from your own work — or on the sandbox the Wide series produces, if you have nothing else. Stay on one repo for the full Deep series; switching mid-series breaks the carry-forward chain.

### 3.1 — [Wide Katas](500-wide-katas.md)

K 5.W.1 → K 5.W.9 (nine katas, ~135 min total; the Engineering onboarding block runs to nine 15-minute katas so the by-hand → by-agent capstone survives without overloading a single kata). **Superpower moment.** You shipped a small program end-to-end without writing code by hand — first as a supervised loop, then as an agent replay — and you can name specifically where the AI saved time and where it went wrong. Chains into a working sandbox repo with `CLAUDE.md`, `spec.md`, `src/`, `tests/`, CI workflow, refactor notes, repo Q&A, and the load-bearing `by-hand-vs-agent.md` capstone artefact.

### 3.2 — [Deep Katas](500-deep-katas.md)

K 5.D.1 → K 5.D.13 (core path: K 5.D.1–11, 11 katas; advanced extension: K 5.D.12–13). Specialist outcome: *a feature evidence chain — context bundle + spec or delta + plan + session log + independent tests + seven-lens review + adversarial findings + CI gate + PR provenance block — that any downstream role can audit cold.*

> **Scope of the Deep series.** Thirteen katas compose in five phases: infrastructure (context bundle, portable Skill, CI gate), specification (greenfield spec or brownfield delta, then task decomposition), implementation (supervised session + session log), verification (seven-lens review + adversarial pre-mortem and edge-case-hunter), and delivery (PR provenance block). Katas K 5.D.12–13 are an advanced extension covering architectural debate and replay-packet authoring.

### 3.3 — [Final Kata](500-final-kata.md)

K 5.3 — specify a runnable Engineering role-agent / Skill in a native format another teammate can load and use.

---

## 4 — Carry-Forward

Two artefacts leave this module for consumption downstream.

### 4.1 — Feature Evidence Chain

- **Artefact name:** Feature Evidence Chain.
- **Source:** Deep kata series K 5.D.1–11 — context bundle + spec or delta + plan + tasks + session log + independent tests + seven-lens review + adversarial findings + CI gate + PR provenance block. Produced on a real repo (or the log-summariser sandbox from the Wide series if no real project is available).
- **Consuming stage(s):**
  - **Quality** — consumes the independent test artefacts (spec, tests, pass/fail record) and the seven-lens review findings to drive QA verification; uses the CI gate configuration from K 5.D.3 in the QA eval harness.
  - **Security** — consumes the security-lens findings from the seven-lens review and the PR provenance block to trace security-sensitive decisions.
  - **Infrastructure & Operations** — consumes the operational impact notes from the business requirements review and the run-operational requirements in the PR.
  - **Final Assembly Line** — the Feature Evidence Chain is what Engineering's subagent produces in the end-to-end delivery scenario.
- **Format:** Markdown in the repo — `specs/<feature-id>/` (spec, audit, plan, tasks) or `changes/<change-id>/` (delta, plan, tasks); `sessions/<task-id>/session-log.md`; independent tests in the repo's own test convention; `reviews/<pr-or-task-id>/review.md`; PR body (provenance block); `.github/workflows/<gate>.yml` (CI gate).

### 4.2 — Engineering Role-Agent Spec

- **Artefact name:** Engineering Role-Agent Spec.
- **Source:** Final Kata K 5.3 (all learners; specialists add the depth sections covering the full ten-discipline harness).
- **Consuming stage(s):** **the downstream role modules (Quality through Delivery & Project Management)** load `.claude/skills/engineering/` or `.claude/agents/engineering.md` when no engineer is on the team — read in place for implementation context, not transformed. **Final Assembly Line** lists it in the agent roster a joining teammate reads.
- **Format:** a runnable Claude Skill or sub-agent, ≤ 2 pages of body, with the human-owned decisions (architecture approvals, merge button, security overrides, exception decisions on verification gates) inline as guardrails.
- **Engine guide target:** `.ai-run/guides/standards/code-quality.md`, under header `## Code-quality standards + verification evidence (from Module 500 — Engineering)`. This is the authoritative chain mapping; the spec's `<!-- chain:rules:start guide=… topic=… -->` delimiter attributes mirror it, and on any disagreement this line wins.
- **Optional stand-in override (Deep only):** `code-reviewer` — gates `code-review.final`, `code-review.check`; the spec's escalation triggers map to its verdict.

---

## 5 — Assessment

### Knowledge Check (3 retrieval-practice questions)

1. **(Wide Theory)** Name the three context layers and the primary staleness risk for each. Then describe two of the four cross-role review lenses from Block 4 (behaviour preservation, hidden assumptions, spec/ADR drift, confirmation without evidence) and explain what class of AI-generated code failure each one is designed to catch.

2. **(Deep Theory)** Explain the difference between a spec-driven greenfield flow and a brownfield delta flow. Name the one section of a brownfield delta that automated generators consistently miss, and give one concrete example of an entry that belongs there. Then explain why a hook is not a substitute for a CI required check.

3. **(Katas / Final Kata)** Walk the five-phase arc of the Deep kata series (infrastructure → specification → implementation → verification → delivery). For each phase, name the artefact it produces. Then name two decisions that the engineer must make personally in any agent-assisted delivery, regardless of what the agent proposes — and explain why those decisions cannot be delegated.

### Self-Reflection (2–3 comparison prompts against the L3 standard)

1. Open your team's current rule file (CLAUDE.md, AGENTS.md, .cursorrules, or equivalent). Pick one factual claim about the stack or conventions. Verify it against the actual codebase now — does the code match what the rule file says? If not, you have found context drift. What would the discipline look like to keep that claim current: periodic review, or coupling the update to the engineering events that change repo reality?

2. On your last AI-assisted change, where were the tests written — in the same session that produced the implementation, or in a separate session with access only to the spec and the public interface? If the same session: what class of assumptions do those tests share with the implementation, and what would an independent test catch that the current test cannot?

3. **(Specialist)** Honest check on your last agent-assisted PR: could a colleague on the opposite shift triage a production incident caused by that PR — or reconstruct the key implementation decisions — from the PR body alone, without pinging you? If not, what is the lightest-weight addition that would make the next PR self-documenting? Name the specific field of the provenance block that is missing.
