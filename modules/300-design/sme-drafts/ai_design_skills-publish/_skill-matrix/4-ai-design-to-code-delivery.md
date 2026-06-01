# AI Design-to-Code Delivery

> AI Forward Workgroup definition. Reference-only — tracks the company's perspective on this skill.

**Module:** M1 — AI Tooling & Delivery
**Scope:** Product, UX Design

## Description

Shipping design as code through an AI-augmented delivery pipeline: turning design decisions into machine-readable artifacts that AI coding agents (Claude Code, Cursor, CodeMie) and developers act on without ambiguity. Four coordinated practice areas: **Agent-Ready Handoff** (machine-readable specs, AI-assisted annotations, SPEC.md/CONTEXT.md), **AI User Stories & AC** (acceptance criteria with AI-specific bounds — encoding product logic agents can parse), **Agent-Driven Design** (production-connected iteration with AI agents linked to Figma and codebase), **AI-Augmented CI/CD Workflow** (AI agent orchestration in the delivery pipeline). Closes the design → code → production loop.

**Rename history (2026-05-26):** Renamed from "Design–Dev AI Collaboration" → "AI Design-to-Code Delivery". Old name described actors; new name describes the job (artifact flow + delivery pipeline). Industry vocabulary alignment with Figma / Cursor / Anthropic "design-to-code" terminology (2026).

## Sub-skills

| Sub-skill                                                                                       | Entry Level | Description                                                                                                                              |
| ----------------------------------------------------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| [Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md)                   | Awareness   | Machine-readable specs (SPEC.md/CONTEXT.md) + AI-assisted UI annotations + state diagrams for AI coding agents. SDD practice + AI annotation tooling. *Merged with former 2-4 on 2026-05-15.* |
| [AI User Stories & Acceptance Criteria](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md) | Applied     | User stories + AC with AI-specific bounds (confidence thresholds, refusal triggers, AI behavior bounds)                                  |
| [Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md)                    | Applied     | Iterative design with AI agents (Claude Code, Cursor, CodeMie) connected to Figma via MCP and codebase via Storybook / Code Connect (Day 2 Design) |
| [AI-Augmented CI/CD Workflow](../_ready_to_levelup/sub-skills/4-4-ai-augmented-cicd-workflow.md) | Applied     | Orchestrating AI agents in delivery pipelines: AI checkpoints in CI/CD, AI agent design-to-code workflows                                 |

---

## Proficiency Levels

**Awareness:** Uses AI tools to create basic specs (design annotations and simple instructions for developers) from design files. Understands SDD principle and AI-ready AC concept. Recognizes when token / MCP pipelines and AI-augmented CI/CD are needed but doesn't configure them.

**Applied:** Authors complete SDD packages (SPEC.md + annotations + state diagrams). Writes AI-ready AC with measurable bounds. Uses existing token / MCP pipelines and AI-augmented CI/CD workflows. Participates in AI agent design-to-code on own work.

**Systemic:** Architects org-wide SDD standards. Configures token pipelines, MCP infrastructure, and AI-augmented CI/CD at infrastructure scope. Designs AI checkpoint policies adopted across multiple teams. *(Note: Systemic depth in 4-3 and 4-4 is Tier 2 AI DesignOps territory.)*

## Design Outputs

**Agent-Ready Handoff (anchor: 4-1):**
- SPEC.md per AI feature (machine-readable)
- AI-automated UI annotation set (Figma → dev)
- State diagram (machine-readable: Mermaid / BPMN)
- CONTEXT.md for AI coding agents

**AI User Stories & AC (anchor: 4-2):**
- AI-ready acceptance criteria (confidence thresholds, refusal triggers, AI behavior bounds)
- User stories with AI-specific clauses

**Agent-Driven Design (anchor: 4-3):**
- Iterative design with AI agents connected to Figma via MCP and codebase via Storybook
- AI-driven design token pipelines
- MCP context sync configuration (Figma ↔ Claude Code / Cursor integration)

**AI-Augmented CI/CD Workflow (anchor: 4-4):**
- AI-augmented CI/CD workflow definitions
- AI agent design-to-code workflow configurations
- AI checkpoint policies (pre-commit / pre-merge / pre-deploy AI review)

## Integrated Capabilities

**4-1 Agent-Ready Handoff:**
- Produces machine-readable design specs for AI-coding teams (Cursor, Copilot, Claude Code)
- Generates AI-automated UI annotations from design files
- Authors structured CONTEXT.md / SPEC.md files that constrain AI coding agents

**4-2 AI User Stories & AC:**
- Writes user stories with AI-specific behavior clauses
- Defines AI-aware acceptance criteria (confidence thresholds, refusal triggers, latency budgets)

**4-3 Agent-Driven Design:**
- Iterates on production design through CLI/IDE with AI agents
- Configures AI-driven token pipelines that sync design data with code
- Sets up MCP context sync pipelines between Figma and AI agents
- Coordinates with DesignOps on org-wide infrastructure (Tier 2 spillover)

**4-4 AI-Augmented CI/CD Workflow:**
- Designs AI checkpoints in CI/CD pipelines
- Configures AI agent design-to-code workflows
- Defines AI quality gates (pre-merge model output review, AI-generated code validation)

## Change Log

> Official reference: `40_Archive/20260511-wip-insights/_wip_skills/4-design-dev-ai-collaboration.md`.


#### Sub-skill links
*Before:* `sub-skills/...`
*After:* `../_ready_to_levelup/sub-skills/...`
*Reason:* Operational path update. Not a content change.

#### Sub-skills 4-5, 4-6, 4-7, 4-8 Entry Level
*Before:* `System` (all four)
*After:* `Applied` (all four)
*Reason:* Per K.H. decision 2026-05-12: AI Practitioner now holds basic / generalist competency. *(Superseded by row 3.)*

#### **Sub-skill consolidation 8 → 4 (2026-05-13 Skill 4 redesign)**
*Before:* **Before (8):**
  4-1 Machine-Readable Design Specs
  4-2 AI-Automated UI Annotations
  4-3 Spec-Driven Design (SDD)
  4-4 AI-Ready Acceptance Criteria
  4-5 AI-Driven Token Pipelines
  4-6 MCP Context Sync
  4-7 AI-Augmented CI/CD Workflows
  4-8 AI Agent Coding Workflows
*After:* **After (4):**
  **4-1 Spec-Driven Design (SDD)** ← former 4-1 Machine-Readable Specs (merged+renamed) + 4-2 AI-Automated UI Annotations (merged) + 4-3 SDD (promoted to anchor)
  **4-2 AI User Stories & Acceptance Criteria** ← former 4-4 AI-Ready AC (renamed + widened)
  **4-3 Agent-Driven Design** ← former 4-5 Token Pipelines + 4-6 MCP Context Sync (merged); renamed from "AI Tokens & MCP" 2026-05-25; renamed from "Agentic AI Design" 2026-05-26
  **4-4 AI-Augmented CI/CD Workflow** ← former 4-7 CI/CD Workflows (renamed, plural→singular per terminology rule) + 4-8 Agent Coding Workflows (merged)
*Reason:* Per "same job + same tool + same use case → consolidate" principle. Specs / annotations / SDD all share Markdown + Figma annotation work for AI-consumable handoff → one anchor (4-1). AC stays separate (4-2): different audience (PM/QA vs dev) and Given/When/Then format. Tokens + MCP both are static design data → AI tools pipelines (4-3). CI/CD + Agent design-to-code both are AI-agent process orchestration in the delivery loop (4-4). Cascading updates: `_documents/ai-profiles.md`, `_documents/ai-practitioner-self-assessment.md`, `_documents/ai-practitioner-growth-plan.md`, `_documents/ai-artifact-quality-rubric.md`. **Removed (purely): none** — every former sub-skill is preserved as a renamed anchor or merged into a coherent practice area.

#### **Archive relocation (2026-05-13)**
*Before:* Old 8 sub-skill cards at `_ready_to_levelup/sub-skills/_archive-2026-05-13-skill-4-consolidation/`
*After:* Moved to `40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/`
*Reason:* Keep `_ready_to_levelup/sub-skills/` clean — only active sub-skills, no archived versions mixed in (would otherwise confuse LevelUp portal export). All consolidation archives consolidated under `40_Archive/sub-skills-archives/`.

#### Summary of impact on Skill 4 scope (2026-05-13):

Net sub-skill count goes from 8 to 4. Total skill scope unchanged — same design-dev handoff practice, restructured around 4 coherent practice areas (SDD / AC / Tokens & MCP / CI-CD Workflow).

#### **4-1 renamed: Spec-Driven Design (SDD) → Agent-Ready Handoff (2026-05-15)**
*Before:* `4-1 Spec-Driven Design (SDD)` — Machine-readable specs, annotations, state diagrams, CONTEXT.md/SPEC.md for AI coding agents
*After:* `4-1 Agent-Ready Handoff` — Machine-readable specs (SPEC.md/CONTEXT.md) + AI-assisted UI annotations + state diagrams for AI coding agents. SDD stays in description as the practice methodology.
*Reason:* Merged with `2-4 Agent-Ready Handoff` (Skill 2) — same job (design-to-dev handoff via structured specs and AI-assisted annotations), same tools (Markdown + Figma annotation), same delivery moment. "Agent-Ready Handoff" names the output (what the developer receives); SDD names the practice methodology (how the designer produces it). File renamed from `4-1-spec-driven-design-sdd.md` to `4-1-agent-ready-handoff.md`. Net Skill 4 sub-skill count unchanged at 4.

#### **Skill 4 renamed: Design–Dev AI Collaboration → AI Design-to-Code Delivery (2026-05-26)**
*Before:* `4 Design–Dev AI Collaboration` — described actors (Design + Dev + AI as medium)
*After:* `4 AI Design-to-Code Delivery` — describes the job (artifact flow + delivery pipeline)
*Reason:* Per K.H. analysis 2026-05-26: old name framed the work as interpersonal collaboration, but the actual work is artifact production for the AI-coding pipeline (handoff packages, AC for agents to parse, Day 2 design in production, CI/CD AI checkpoints). New name aligns with industry vocabulary — Figma, Cursor, Anthropic all use "design-to-code" as canonical 2026 term. Skill file renamed from `4-design-dev-ai-collaboration.md` to `4-ai-design-to-code-delivery.md` (git-renamed, history preserved). Net Skill 4 sub-skill count, scope, and child skills unchanged.

#### **4-3 renamed: Agentic AI Design → Agent-Driven Design (2026-05-26)**
*Before:* `4-3 Agentic AI Design` — "agentic" is insider AI vocab
*After:* `4-3 Agent-Driven Design` — plain English naming the designer-agent relationship; parallel construction with sister sub-skill [2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md) ([AI-role]-[verb] Design form). Day 1 generative vs Day 2 agent-driven becomes obvious at scan.
*Reason:* Bundled with 2-1/2-3 rename pass on the Day 1 / Day 2 axis. File renamed from `4-3-agentic-ai-design.md` to `4-3-agent-driven-design.md` (git-renamed, history preserved). Scope unchanged.
