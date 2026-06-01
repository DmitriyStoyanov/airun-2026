# Agent-Driven Design

**Parent skill:** [AI Design-to-Code Delivery](../skills/4-ai-design-to-code-delivery.md)
**Entry level:** Applied

## Description

Iterative design practice where the designer works alongside AI agents (Claude Code, Cursor, CodeMie) connected to Figma and the codebase — **Day 2 Design**. Unlike Day 1 (concept generation in Figma Make / Lovable — see [2-2 AI-Generated UI Design](2-2-ai-generated-ui-design.md)), Agent-Driven Design is production-connected iteration: the designer directs AI agents that read and write both the design file and the code, maintaining sync between them continuously.

**Enabling infrastructure:** As of 2026-05, the Figma MCP server reads and writes the canvas: agents fetch components, styles, and variables; they also create or modify frames via the `use_figma` and `generate_figma_design` tools. Code Connect maps Figma components to code components so AI agents apply the right tokens and props by default. Figma Skills — short markdown instruction files (for example, `/apply-design-system`, `/sync-figma-token`) — let teams encode design conventions that agents follow. Design tokens (W3C / Style Dictionary / Tokens Studio) bridge Figma variables and code. The designer's job is to set up these connections, keep them current, and iterate on design through CLI/IDE — not only through the Figma canvas.

**Consolidation history (2026-05-13):** This sub-skill consolidates two former sub-skills that share the same job (configuring design data → AI tool pipelines), tool (token transformers + MCP servers), and use case (Figma ↔ AI integration setup): former 4-5 AI-Driven Token Pipelines + 4-6 MCP Context Sync. Per K.H. note 2026-05-13: in practice when connecting Figma to AI, tokens / JSON / MCP are configured together. Old cards preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/).

**Rename history (2026-05-26):** Renamed from "Agentic AI Design" → "Agent-Driven Design". Parallel construction with sister sub-skill [2-2 AI-Generated UI Design](2-2-ai-generated-ui-design.md) — both use `[AI-role]-[verb] Design` form, making the pair self-explanatory at sub-skill scan (Day 1 generative vs Day 2 agent-driven). "Agentic" was insider AI vocab; "Agent-Driven" is plain English that names the relationship (designer drives design through agents).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what design tokens are: named variables (color, spacing, typography) that bridge design files and code
- knowledge of what Model Context Protocol (MCP) is: an open protocol that exposes data sources (like Figma files) to AI agents so they can read and write context without copy-paste
- knowledge that the Figma MCP server is two-way: AI agents can both read the canvas (components, styles, variables) and write to it (create or modify frames via `use_figma` and `generate_figma_design`)
- knowledge of Code Connect: Figma's feature that maps design components to code components, so AI agents apply the right tokens and props by default
- knowledge of Figma Skills: short markdown instruction files (for example, `/apply-design-system`) that encode design conventions for AI agents to follow
- ability to recognize where Figma ↔ AI sync currently fails on engagements (manual token copying, AI agents lacking design context, drift between Figma and code)
- knowledge of common token format standards (W3C Design Tokens, Style Dictionary JSON, Tokens Studio)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Audit current Figma-to-code workflow on your engagement: how do tokens travel from Figma to code? Are they manually copied, exported via plugin, or auto-synced? What does the AI coding tool see when it needs to generate UI? | On-the-job activity | Very Low |
| Read MCP server documentation for one approved AI coding tool (Claude Code, Cursor, or CodeMie). List the types of data the MCP server exposes (file contents, Figma frames, tokens) and the operations it supports (read, write). | On-the-job activity | Low |

### Questions for self-check

- Why is token sync important for AI-assisted UI generation? — AI agents generate code based on what they can see. If tokens are not in the AI's context, generated code uses hardcoded values that drift from the design system. Sync ensures every AI-generated component uses the canonical tokens.
- What changed when the Figma MCP server gained write access to the canvas? — Before write access, AI agents could only read Figma and produce code or text. With `use_figma` and `generate_figma_design`, the same agent can also create or modify frames in Figma directly. This closes the round-trip: the agent reads, generates, and writes back — all without leaving the AI session.
- What is a Figma Skill, and how is it different from a Promptframe? — A Figma Skill is a short markdown instruction file Figma's agents follow when working in the canvas (for example, `/apply-design-system`). A Promptframe is a designer-side reusable prompt artifact for any AI tool. Figma Skills are Figma-vendor-specific; Promptframes are tool-agnostic.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to consume an existing token pipeline (one the engagement's DesignOps or dev team configured): use the tokens correctly in Figma, understand how they propagate to code
- ability to use Claude Code, Cursor, or CodeMie with the Figma MCP server (one-time setup on own machine): run AI agent against a Figma file via MCP, generate code that respects design tokens, write changes back to the canvas where appropriate
- ability to author and apply a basic Figma Skill (one markdown instruction file like `/apply-design-system`) so the agent follows your team's design conventions
- ability to use Code Connect mappings when present, and to flag missing mappings to the dev team
- ability to document the project's token + MCP + Skills setup for the team (what's configured, where credentials live, how to onboard a new designer)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Configure Claude Code (or Cursor / CodeMie) on your machine with the Figma MCP server. Run an AI agent against one Figma frame to generate a React component, then use `use_figma` to write a status annotation back to the canvas. Document the setup steps for a colleague. | On-the-job activity | Medium |
| Write one Figma Skill file (for example, `/apply-design-system` for your project's design system). Run an AI agent on a generic frame; verify the Skill steers the agent to use your tokens and components instead of generic defaults. | On-the-job activity | Medium |
| Update tokens in Figma; verify they propagate through the project's pipeline (token transformer → code repo); document any drift. | On-the-job activity | Medium |

### Questions for self-check

- What happens when a token is added in Figma but the token pipeline does not pick it up? — Code references break (token does not exist in JSON output) OR AI agents generate hardcoded values. Either way, design system drift. Token pipeline configuration must be validated whenever new tokens are added.
- How is the Figma MCP server different from a Figma plugin? — A Figma plugin runs inside Figma and outputs data on demand. The MCP server runs separately, exposing Figma's data to external AI agents continuously, and (as of 2026-05) accepts writes back to the canvas. MCP is for external AI tools; plugins are for inside-Figma automation.
- When is a Figma Skill the right tool, and when is a CONTEXT.md sufficient? — A Figma Skill steers agents working inside Figma (canvas tasks like applying tokens or generating component variants). A CONTEXT.md steers AI build agents working in code (Claude Code generating React from a SPEC.md). Use both together on full-loop projects.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design a project-level token + MCP + Skills pipeline: select token format, set up auto-sync from Figma to code repo, configure MCP server for the project's AI tools, author 2–3 Figma Skills covering the project's most common design tasks
- ability to coordinate with DesignOps / dev team on Code Connect mapping coverage and token / MCP infrastructure decisions
- ability to validate AI-generated UI against the project's token system (no hardcoded values, all references via tokens) and against Figma Skill conventions
- knowledge of when project-level config is sufficient vs. when org-wide infrastructure is needed (Tier 2 DesignOps territory)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design and document a project token + MCP + Skills pipeline: token format selection, sync frequency, MCP server config, Figma Skills authored, credential management, onboarding doc for new designers. | On-the-job activity | High |
| Audit AI-generated UI across one sprint: count tokens used correctly vs hardcoded values; flag missing Code Connect mappings; produce a remediation plan. | On-the-job activity | Medium |

### Questions for self-check

- When does project-level token + MCP + Skills work become Tier 2 DesignOps territory? — When the work expands beyond one project (org-wide token system, cross-product MCP infrastructure, shared Skills library across teams, multi-team integration). Project scope = sub-skill 4-3 Applied; org scope = Tier 2 DesignOps Systemic.

---

## Expert (Tier 2 DesignOps territory)

> Designer-Practitioner has recognize / brief / integrate capability — Expert-level systemic infrastructure work is AI DesignOps.

### Practical tasks at Tier 2 (handled by DesignOps)

- Design and implement org-wide token system with auto-propagation across multiple products
- Configure organizational MCP infrastructure exposing design data to AI tools at scale
- Maintain a shared Figma Skills library across teams (versioned, reviewed, retired on schedule)
- Establish governance for token / MCP / Skills changes (versioning, deprecation, breaking change management)

**Practitioner role:** Recognize when project-scope token / MCP / Skills work hits scale limits; brief AI DesignOps with project context; integrate resulting infrastructure into engagement.
