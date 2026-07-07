# Block 7 — The AI Factory in Depth: Four Pillars, the 3 × 3 Matrix, and the 8-Week Ramp

⏱ 15 minutes | Learning Outcome: **W8**

---

## 7.1 The AI Factory at full scope — beyond the SDLC pipeline

Block 2 introduced the AI Factory through the SDLC lens — the key stages where AI creates value, with artefacts produced at each step. That description is correct, and it is narrow. It tells you what the Factory does *inside the delivery pipeline*, but not what surrounds the pipeline that makes it work.

The full picture is the **AI Factory framework** developed within EPAM's AI Run program — a tool-agnostic operating model for AI-native delivery teams. *Tool-agnostic* is the load-bearing word: the model is designed to outlast any specific tool or vendor. The pillars stay the same; the tools rotate underneath.

> 🏛 **EPAM perspective.** The AI Factory framework is what delivery teams adopt when they move past "AI in some tasks" to "AI in the whole flow." The pillars below name the things that have to be in place for that to happen; the role tracks in the rest of the bootcamp teach how to put them in place from your specific role.

Four pillars. A 3 × 3 delivery matrix. Six environment primitives. Five role profiles on eight competencies. An eight-week ramp.

---

## 7.2 The four pillars and the questions they answer

The framework names the four pillars by the question each answers:

| # | Pillar | The question it answers |
|---|--------|--------------------------|
| 1 | **Delivery Plan** | How are features designed and shipped — from Discovery through Delivery, across Product, Dev, and QA? |
| 2 | **Environment** | Where does the factory run? Which concrete pieces are wired into the team's existing stack so agents behave consistently? |
| 3 | **People** | Who does what, at which level? Which capability shape does each role need? |
| 4 | **Team Trajectory** | How does a team get from kickoff to a self-sustaining flow — on what timeline? |

**Two things to notice.**

First — the pillars are *interdependent*, not stackable. A strong Environment with weak People is a tool deployment, not a Factory. A strong Delivery Plan without Team Trajectory ships features but does not survive team turnover. Score all four when assessing a team — never only the strongest.

Second — every pillar has a concrete shape in the framework, not a slogan. If one feels abstract above, that is the cue to read its dedicated section below.

![The four interdependent pillars of the AI Factory: Delivery Plan (a 3 by 3 stages-by-actors matrix), Environment (six primitives), People (five role profiles by eight competencies), and Team Trajectory (an eight-week ramp)](diagrams/ai-factory-pillars.svg)

---

## 7.3 Delivery Plan — three stages × three actor lenses

**Before the matrix below — one flag.** Reading *Discovery → Foundation → Delivery* as another name for the SDLC pipeline from Block 2 is a tempting shortcut. It is not the same model.

**Delivery Plan is a 3 × 3 matrix:** three stages, viewed through three actor lenses (Product/Business, Development, QA). Nine cells in total — each one a real, named workstream with deliverables and pitfalls.

| # | | Discovery | Foundation | Delivery |
|---|---|-----------|------------|----------|
| 1 | **Product / Business** | Backlog & doc scan — ticket-quality baseline | PO playbook + readiness loop | Ticket pre-flight — readiness report before work starts |
| 2 | **Development** | Repo scan + guide pack — module map, conventions, safety hooks | Calibrated factory · first PRs — sub-agents tuned, gate on every PR | SDLC factory — spec → plan → TDD → review → merge, gated |
| 3 | **QA** | Suite scan + QA guides — frameworks, fixtures, locators | First reviewed AI cases — every case reviewed before merge | Shift-left + shift-right — cases alongside dev, e2e after PR |

The per-feature delivery pipeline — spec → plan → TDD → review → merge — sits in **one cell** of this matrix: Delivery × Development. This is the cell that overlaps most directly with the SDLC pipeline view introduced in Block 2. The cell is important. It is not the whole pillar.

**Why this matters.** A team that collapses "Delivery Plan" into "SDLC pipeline" optimizes the Delivery × Development cell and leaves the other eight unowned. The framework's per-cell pitfall notes spell out the consequences in concrete terms — *"skipping the PO loop and treating bad tickets as a tooling problem"* (Product × Foundation), *"letting generated tests inflate the suite without review"* (QA × Foundation). The cells *around* the dev cell are what make the dev cell trustworthy.

---

## 7.4 Environment — six primitives the team and the agents share

The Environment pillar answers *where* the factory runs and *what concrete pieces make it consistent*. The framework defines six primitives. Every team that operates an AI Factory shares these six — by name, by purpose, by location.

| # | Primitive | What it is | Where it lives |
|---|-----------|------------|----------------|
| 1 | **Skill** | A reusable playbook that teaches the agent how to handle a specific workflow (e.g. `/tech-lead`, `/spec`) | `.claude/skills/` for Claude Code; `AGENTS.md` for Codex |
| 2 | **Subagent** | A focused AI worker dispatched to complete one well-defined task | `.claude/agents/` — Claude Code, Codex |
| 3 | **Hook** | An automatic trigger that fires a shell command at a lifecycle event (formatting, linting, bootstrap) | Claude Code `settings.json` |
| 4 | **Command** | A slash-command shortcut (`/tech-lead`, `/spec`) that loads a pre-written instruction | Claude Code, Gemini CLI |
| 5 | **Context Files / Guides** | Markdown knowledge files giving agents persistent background — domain, conventions, decisions | `.ai-run/guides/` — portable across all tools |
| 6 | **Rule** | A project-level file the agent always reads at session start; the entry point that routes tasks to the right skill or agent | `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` |

Block 2.5 introduced *context engineering* with five working categories — MD context files, system prompts, skills, tools/scripts, MCP connections. The framework's six primitives above are the same idea expressed in the AI Factory's more precise vocabulary, with explicit storage locations. Two of them (Skills, Context Files/Guides) are deliberately portable across tools; the rest are tool-specific but follow the same shape regardless of vendor.

![Environment pillar primitives: Skill, Subagent, Hook, Command, Context Files or Guides, and Rule, with the storage locations named for each](diagrams/environment-primitives.svg)

**The signal of a healthy Environment:** a new engineer joining the team on Friday should inherit all six on Monday — without copying anything from a personal folder.

---

## 7.5 The team at steady state — and how it gets there

The last two pillars work together. *People* defines the role profiles and capability shapes a mature AI-native team holds at steady state. *Team Trajectory* defines the dated path to get there.

### People — five role profiles, scored on eight competencies

The framework defines **five role profiles** with target capability shapes:

| # | Role | Aggregate target | Primary emphasis |
|---|------|------------------|-------------------|
| 1 | **AI Native Proxy PO / BA** | 28 / 40 | GenAI fluency, business validation, framing testable delivery slices |
| 2 | **AI Solution Architect** | 35 / 40 | Agentic system design, governance, reusable assets |
| 3 | **AI Native Tech Lead** | 34 / 40 | Engineering depth, quality gate, mentorship |
| 4 | **AI Native Developer** | 30 / 40 | Coding-agent practice, end-to-end vertical slices |
| 5 | **AI Native QE** | 30 / 40 | Evaluation discipline, agentic evaluators, regression loops |

Each role is scored against eight competencies: **Engineering Depth, GenAI Fluency, Coding-Agent Practice, Agentic System Design, Evaluation Discipline, Delivery Codification, Outcome Orientation, Ownership & Initiative**. Scored 1–5 per competency — capability shapes, not hiring bars.

The shape lives in the *contrast* between scores, not in the aggregate. The AI Native Tech Lead targets Engineering Depth at 5 and Agentic System Design at 4; the Proxy PO/BA targets the same Agentic System Design at 2, but Outcome Orientation and Ownership & Initiative at 5. The aggregate totals (34 vs 28) say much less about the role than the per-competency shape does.

The Factory's five roles are the **engineering-pod core** within the broader 10-track view from Block 0. Tracks outside the engineering pod (Design & Experience, Data, Infrastructure & Operations, Security, Delivery & Project Management, Consulting / SME) interact with the Factory but are not scored on this 8-competency matrix.

### Team Trajectory — eight weeks from kickoff to steady state

The framework defines a typical **8-week ramp** from kickoff to a self-sustaining flow, with four explicit milestones:

| # | Milestone | When | What is in place |
|---|-----------|------|------------------|
| 1 | **AI Factory established** | end of W2 | Toolchain wired, codebase mapped, first guides shipped, project-rules file + safety hooks + MCP connectors live |
| 2 | **First real tickets shipped end-to-end** | end of W4 | Spec → plan → review → merge running on real work; CI quality gate on every PR |
| 3 | **Full team capacity · ongoing calibration** | end of W6 | Simple, Medium, and Complex tickets flow routinely; daily calibration loop on agents and guides |
| 4 | **Ready to scale the factory approach** | end of W8 | Reusable patterns harvested; onboarding runbook ready; CI/CD AI agents in shadow / comment mode |

![The eight-week Team Trajectory: AI Factory established by week 2, first tickets shipped end-to-end by week 4, full team capacity by week 6, and ready to scale by week 8](diagrams/eight-week-ramp.svg)

The milestones map back onto the 3 × 3 matrix. The Discovery × Development cell — repo scan + guide pack — is what ships by W2. The Foundation × Development cell — calibrated factory + first PRs — is what ships by W4. The Delivery × Development cell — SDLC factory in routine operation — is what flows by W6 and stabilizes by W8. Product and QA cells fill in alongside; the trajectory foregrounds the Development column because it is the most observable signal. Same model, viewed as a calendar rather than as a grid.

**The trajectory turns abstract maturity progression into a dated plan with per-milestone signals.** Block 3's matrix tells you where the team stands today; the trajectory tells you what concrete things must be in place by when. "We will be at L2 sometime soon" is anecdote (Block 5 — AP-4). "We will hit the W4 milestone — first real tickets shipped end-to-end — by [date], owned by [name]" is a commitment with a verifiable signal.

---

## 📌 Recap & next

**What you covered in Block 7:** the AI Factory framework from EPAM's AI Run program in its full shape. Four interdependent pillars: Delivery Plan, Environment, People, Team Trajectory. Inside each, a specific structure — a 3 × 3 stages-by-actors matrix for delivery, six primitives for environment, five role profiles on eight competencies for people, an eight-week ramp with four milestones for trajectory. You also have the correction that Block 2's SDLC lens is the **entry point** view of the Factory; the wider model adds two more axes (actor lenses, environment primitives) and two more pillars (People, Team Trajectory).

**Next — Block 8:** a short wrap-up that ties together the seven load-bearing ideas of this section and hands you off to the Wide Kata, where you produce the first committed artefacts of the bootcamp.

---

## 🔍 Check your thinking — Block 7

1. Map your current project onto the 3 × 3 Delivery Plan matrix. Which of the nine cells has a named owner and a working flow today? Which cells are empty? Empty is L1; named-but-not-flowing is early L2.
2. Open the codebase you work in. Of the six Environment primitives (Skill / Subagent / Hook / Command / Context Files / Rule), how many exist under source control today? If fewer than three, what is blocking the next one?
3. Place your team on the 8-week trajectory. Which milestone are you at — W2, W4, W6, or W8? What is the named, dated next milestone, and who owns it? If you cannot name one, the Team Trajectory pillar is at L1 regardless of what the other pillars look like.
