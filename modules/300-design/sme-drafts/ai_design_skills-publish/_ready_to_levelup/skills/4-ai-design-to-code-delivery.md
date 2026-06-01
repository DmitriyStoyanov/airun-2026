# AI Design-to-Code Delivery

---

## Skill description

AI Design-to-Code Delivery is the ability to ship design as code through an AI-augmented delivery pipeline — turning design decisions into structured, machine-readable artifacts that AI coding agents (Claude Code, Cursor, CodeMie) and developers act on without ambiguity. The work covers four coordinated practices: writing SPEC.md / CONTEXT.md handoff packages, authoring AI-readable acceptance criteria that encode product logic for agents, iterating production-connected design through agents linked to Figma and the codebase via MCP / Code Connect / design tokens, and integrating AI checkpoints into CI/CD workflows. This skill closes the design → code → production loop.

**Rename history (2026-05-26):** Renamed from "Design–Dev AI Collaboration" — old name described the actors (Design + Dev + AI as medium), new name describes the job (artifact flow + delivery pipeline). Industry vocabulary alignment: Figma, Cursor, Anthropic all use "design-to-code" as canonical term in 2026.

---

## Child skills

*(Consolidated 8 → 4 sub-skills on 2026-05-13. Old cards archived to [`40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/).)*

- [4-1 Agent-Ready Handoff](../sub-skills/4-1-agent-ready-handoff.md) — Machine-readable specs (SPEC.md / CONTEXT.md) + AI-assisted UI annotations + state diagrams for AI coding agents. *Consolidates former 4-1 + 4-2 + 4-3 (SDD) + 2-4 AI-Driven Handoff (Skill 2).*
- [4-2 AI User Stories & Acceptance Criteria](../sub-skills/4-2-ai-user-stories-acceptance-criteria.md) — User stories + AC with AI-specific bounds.
- [4-3 Agent-Driven Design](../sub-skills/4-3-agent-driven-design.md) — Iterative design with AI agents connected to Figma and codebase (Day 2 Design). *Consolidates former 4-5 + 4-6; renamed from "Agentic AI Design" 2026-05-26.*
- [4-4 AI-Augmented CI/CD Workflow](../sub-skills/4-4-ai-augmented-cicd-workflow.md) — AI checkpoints + agent design-to-code workflows. *Consolidates former 4-7 + 4-8.*

---

## Novice

> You understand why handoff quality matters for AI coding tools and can produce basic structured annotations. No experience with machine-readable specs yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of how AI coding agents (Claude Code, Cursor, GitHub Copilot) consume design context and why ambiguous specs produce inconsistent code
- ability to describe the difference between a standard design handoff and a machine-readable handoff
- ability to add basic structured annotations to a Figma file: component name, state, behavior description, and accessibility note
- knowledge of what a design token is and how it connects design decisions to code

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Review a completed design handoff file and identify 3 annotations that an AI coding agent could misinterpret. Rewrite them in structured format: component name, state, expected behavior, constraints | On-the-job activity | Very Low |
| List the design tokens used in one screen (color, typography, spacing) and verify they match the coded design system | On-the-job activity | Very Low |

### Questions for self-check

- Why do AI coding agents need structured annotations rather than standard design notes? — AI agents parse text as structured input. Informal notes like "make it look nice" or "same as before" provide no machine-usable constraints. Structured annotations with explicit property names, values, and conditions give the agent unambiguous instructions it can act on.
- What is a design token and why does it matter for AI collaboration? — A design token is a named variable that stores a design decision (e.g., `color.primary = #0066CC`). When design and code share the same token definitions, AI coding agents can reference design decisions directly from the token file rather than inferring them from visual inspection.

---

## Intermediate

> You produce structured handoff documentation using AI tools and write acceptance criteria that developers and AI agents can act on, but still refer to team templates.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to use AI tools to generate accessibility annotations (a11y) and technical specifications from Figma files, and to review them for accuracy
- ability to write user stories and acceptance criteria that include AI behavior, state conditions, and edge cases in a format AI agents can parse
- knowledge of Spec-Driven Design principles: what a CONTEXT.md or SPEC.md file is and when to use one
- ability to identify which parts of a handoff are ambiguous or incomplete and correct them before developer hand-off

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Use an AI tool to generate accessibility and technical annotations for one feature screen. Review the output for accuracy, correct any errors, and document what required manual intervention | On-the-job activity | Low |
| Write AI-ready acceptance criteria for one user story: include all conditional states, edge cases, and explicit AI behavior expectations in structured format | On-the-job activity | Low |

### Questions for self-check

- What should acceptance criteria include when the feature involves AI-generated output? — They must specify: what triggers the AI output, what the expected response looks like (format, length, tone), what happens when confidence is low, what the fallback state is, and how errors are surfaced to the user.
- What is the difference between a Figma annotation and a machine-readable spec? — A Figma annotation is a visual note for human readers. A machine-readable spec is a structured text document (e.g., SPEC.md) with consistent field names, explicit values, and conditional logic that an AI coding agent or developer can parse programmatically.

---

## Advanced

> You independently design AI-ready handoff packages and write SPEC.md files that constrain AI coding agents. You make deliberate decisions about what to automate vs. specify manually.
> Maps to: **Applied**

### What you should know

- ability to write CONTEXT.md or SPEC.md files that define the intent, constraints, and component structure of a feature in a format AI coding agents can consume without ambiguity
- ability to apply Spec-Driven Development: write machine-readable specifications first, then validate that AI-generated code matches the spec
- ability to design AI-ready acceptance criteria for complex features: multi-state, conditional logic, AI fallback behavior
- ability to evaluate whether an AI-generated handoff is complete and accurate before it reaches the development team

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write a CONTEXT.md or SPEC.md for a complete feature: include component inventory, state definitions, interaction rules, AI behavior specs, and accessibility requirements | On-the-job activity | High |
| Run a Spec-Driven Development cycle for one component: write the spec, let an AI coding agent generate the code, review the output against the spec, and document the drift | On-the-job activity | Medium |

### Questions for self-check

- What is Spec-Driven Development and how does it differ from standard design handoff? — SDD is a process where a human writes a formal, machine-readable specification before any AI or human code generation happens. The spec defines the expected output precisely enough that the AI agent's output can be evaluated against it objectively. Standard handoff transfers visual and behavioral intent — SDD transfers formal constraints.
- What causes AI agent coding drift and how do you mitigate it? — Drift occurs when an AI coding agent makes assumptions to fill gaps in the specification. It compounds over multiple iterations. Mitigation: write explicit constraints (not intent), define all conditional states, include negative examples ("do NOT use X pattern"), and review AI output against spec after each generation step.

---

## Expert

> You build AI-integrated delivery pipelines and configure MCP infrastructure. You define standards for machine-readable design across the organization.
> Maps to: **System**

### What you should know

- ability to configure MCP (Model Context Protocol) pipelines that automatically sync design context from Figma to AI coding agents in real time
- ability to build and maintain AI-driven token pipelines: automated systems that keep design tokens synchronized across design tools, code repositories, and documentation
- ability to design AI-augmented CI/CD workflows with design quality checkpoints — automated validation gates that catch design drift before it reaches production
- ability to define organizational standards for machine-readable design specs and train design teams to produce them consistently

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Configure an MCP context sync pipeline for a project: connect design source (Figma or equivalent), define context update triggers, and validate that the AI agent receives current design state before generating code | On-the-job activity | Very High |
| Design an AI-augmented CI/CD workflow with at least 2 design quality checkpoints: define what is checked, what triggers a block, and who reviews flagged issues | On-the-job activity | High |

### Questions for self-check

- What does MCP do and why does it matter for design-dev collaboration? — Model Context Protocol is a standard that allows AI agents to access structured context from external tools (Figma, Confluence, GitHub) in real time. For design-dev collaboration, it means the AI coding agent always has access to the current design spec, token values, and component definitions — reducing context drift caused by stale or missing documentation.
- What should a CI/CD design quality checkpoint validate? — At minimum: component naming matches the design system, token values are not hardcoded, accessibility requirements are met (contrast, ARIA labels), and the rendered output matches the expected states defined in the spec. Checkpoints should block deployment if critical deviations are found.
