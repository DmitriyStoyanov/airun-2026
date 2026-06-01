# AI-Augmented CI/CD Workflow

**Parent skill:** [AI Design-to-Code Delivery](../skills/4-ai-design-to-code-delivery.md)
**Entry level:** Applied

## Description

Coordinating **AI agents in the delivery pipeline**: AI checkpoints in CI/CD (continuous integration / continuous deployment) workflows — pre-commit, pre-merge, pre-deploy AI review steps — and AI agent design-to-code workflows that translate Figma input into shipped code. Dynamic-process integration practice — making AI agents part of the live delivery loop.

**Consolidation history (2026-05-13):** This sub-skill consolidates two former sub-skills that share the same job (AI agent process design in delivery), tool (CI/CD platforms + AI agents), and use case (production workflow integration): former 4-7 AI-Augmented CI/CD Workflows + 4-8 AI Agent Coding Workflows (renamed to "AI Agent Design-to-Code Workflow" for clarity per K.H. note 2026-05-13). Old cards preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-4-consolidation/).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what CI/CD is: continuous integration / continuous delivery — automated pipelines that build, test, deploy code on every change
- knowledge of what an AI checkpoint in CI/CD is: a step in the pipeline where an AI tool reviews or generates code (e.g. AI-generated test stubs, AI code review, AI accessibility scan)
- knowledge of what an AI agent design-to-code workflow is: an AI agent (Claude Code, Cursor, GitHub Copilot) that takes a Figma file or SPEC.md as input and produces working code as output
- ability to recognize where AI agents are currently used vs. could be used in your engagement's delivery flow

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Map the current delivery flow on your engagement: where do AI agents touch the pipeline? Where are designs translated to code? Where are AI checkpoints (or could be)? | On-the-job activity | Very Low |
| Read GitHub Actions / GitLab CI documentation on AI-augmented workflows. List 3 places where AI checkpoints could be added to a typical pipeline | On-the-job activity | Low |

### Questions for self-check

- Why add AI checkpoints to CI/CD instead of running AI tools manually? — Automation: AI checkpoints run on every change, every PR. Manual runs are inconsistent. Also: blockers — if AI checkpoint fails, the merge is blocked, preventing bad code from reaching main.
- What does an AI agent need to translate design to code reliably? — Structured input (SPEC.md, machine-readable Figma file), token context (sub-skill 4-3), and acceptance criteria (sub-skill 4-2). Without these, the agent guesses.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to participate in AI-augmented CI/CD workflow on own work: trigger AI agents per spec, review AI-generated output, validate against AC
- ability to configure an AI agent design-to-code workflow for own design feature: provide SPEC.md + Figma file + tokens (via MCP) to the agent; run it; validate output
- ability to document outcomes: what AI agent produced, where it succeeded, where designer / dev rework was needed
- ability to coordinate with dev team on CI/CD checkpoint definitions

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Run an AI agent (Claude Code or Cursor) end-to-end on one design feature: SPEC.md + Figma context → working component code. Document time, output quality, rework needed | On-the-job activity | Medium |
| Propose 2-3 AI checkpoints for your engagement's CI/CD pipeline (e.g. design system compliance scan, a11y review, copy review). Document trigger conditions and pass/fail criteria | On-the-job activity | Medium |

### Questions for self-check

- What's the right balance between AI-generated code and human review in design-to-code workflows? — AI generates first draft; designer + dev review for design fidelity, AC compliance, edge cases; iterate. Never ship AI output without human review for an AI feature in user-facing context.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design AI agent design-to-code workflows for one engagement: which agent for which task, trigger conditions, validation steps, escalation when agent fails
- ability to define AI checkpoint policies for one engagement's CI/CD: when AI reviews, what blocks merge, what's advisory only
- ability to measure AI agent workflow quality: success rate, rework rate, time savings, Edit Distance trends (sub-skill 2-7)
- knowledge of when engagement-scope work hits scale limits and Tier 2 DesignOps takes over

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design the AI agent workflow for one engagement: which tools handle which tasks (Cursor for component code, Claude Code for SPEC parsing, Copilot for test gen), trigger logic, validation gates, escalation paths | On-the-job activity | High |
| Define AI checkpoint policy for engagement CI/CD: 3-5 AI checkpoints with explicit trigger / pass / fail / escalation criteria; coordinate with dev lead on implementation | On-the-job activity | High |

### Questions for self-check

- How do you know an AI agent workflow is working well? — Edit Distance trend (sub-skill 2-7) declines or holds steady, acceptance rate climbs, dev rework time decreases. Track over sprints.

---

## Expert (Tier 2 DesignOps territory)

> Designer-Practitioner has recognize/brief/integrate capability — Expert-level org-wide CI/CD AI integration is AI DesignOps.

### Practical tasks at Tier 2 (handled by DesignOps)

- Architect cross-team AI-augmented CI/CD platform with shared agent definitions, shared checkpoint policies, observability dashboards
- Design AI agent governance for multi-product organization: agent versioning, prompt library integration, validation infrastructure
- Establish org-wide AI workflow metrics framework: success rates, drift detection, ROI tracking

**Practitioner role:** Recognize when engagement-scope AI workflow needs org-scale infrastructure; brief AI DesignOps; integrate resulting platform into engagement.
