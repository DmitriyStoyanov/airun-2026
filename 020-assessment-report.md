# Module 020 — Assessment Report

**Learner:** Dmitry Stoyanov — Tech Lead DevOps
**Project:** 1599-BURB-SUP
**Date:** 2026-12-12
**Source of questions:** `modules/020-fundamentals/learning-outcomes.md` (Assessment Questions)

---

## Part A — Knowledge Check

### 1. (W1) Maturity level of a Copilot team

**Question:** A team uses GitHub Copilot for code generation. Each developer configures it individually, prompts are not documented, and there are no metrics. What maturity level is this team at, and why?

**Answer:** **L1 ("At Risk")**. AI is used, but individually, with siloed prompts (Reusability L1), no metrics (Performance Tracking L1) and ad-hoc usage (Capabilities L1).

---

### 2. (W2) AI Factory artefacts

**Question:** Name three examples of artefacts the AI Factory produces at different SDLC stages. Why is "a good prompt in a chat window" not an artefact in the AI Factory sense?

**Answer:**

| SDLC stage | Artefact |
|---|---|
| Requirements | User story set with acceptance criteria |
| Build | Code and ADRs |
| Quality | Test plan |

A chat prompt is not an artefact because it is not reviewed, versioned, shared or reusable, and it leaves with its author.

---

### 3. (W3) Overall level and critical blockers

**Question:** A project scores: AI Capabilities L2, Reusability L1, AI Champions L1, Performance Tracking L2, DAU L2. What is the overall maturity level? Which two dimensions are the critical blockers, and why?

**Answer:**

- **Overall level:** the average is (2 + 1 + 1 + 2 + 2) / 5 = **1.6**, so **L1**.
- **Critical blockers:** **Reusability** and **AI Champions**.
  - Knowledge stays siloed.
  - Without a Champion with a mandate, the project cannot realistically move from L1 to L2.

---

### 4. (W3 / W4) Team as the unit of measurement

**Question:** Why is the team — not the individual — the primary unit of measurement in the AI Maturity Model? Give an example where individual productivity is high but team-level maturity stays at L1.

**Answer:** Maturity is measured by what the team delivers consistently, not by its best member ("one L3 plus four L1 is an L1 team").

*Example:* a senior developer works 3× faster with personal prompts that nobody else has, there are no metrics, and the gain disappears when they go on leave.

---

### 5. (W5) "Chat as Delivery" anti-pattern

**Question:** Describe the "Chat as Delivery" anti-pattern. What does it look like in practice, and what does it block in the maturity model?

**Answer:**

- **What it is:** AI output goes into work straight from the chat, with no review or commit and no artefact left behind.
- **What it blocks:** Reusability and Performance Tracking, and so both the L1 → L2 and L2 → L3 transitions.

---

### 6. (W6) Agent vs sub-agent, tool call vs workflow step

**Question:** Explain the difference between an agent and a sub-agent. Why is a tool call not the same as a step in an agentic workflow?

**Answer:**

- **Agent:** runs its own plan → act → observe loop.
- **Sub-agent:** an agent that an orchestrator gives a scoped task and that returns a result to it.
- **Tool call vs workflow step:** a tool call is one action inside the loop, while a workflow step is a unit of orchestrated flow. *(My inference, since the curriculum doesn't state this directly.)*

---

### 7. (W7) Token economy and cache hit rate

**Question:** A developer spends three hours in an interactive Claude Code session iterating on a refactoring task. Their `CLAUDE.md` is committed, but cache hit rate is below 20%. Name the anti-pattern at work, the maturity transition it blocks, and one specific change that would raise the cache hit rate.

**Answer:**

- **Anti-pattern:** AP-6 "Babysitting the Agent".
- **Blocks:** the L2 → L3 transition.
- **Change:** write the spec or plan first and run it non-interactively, so the stable prefix isn't invalidated by pauses over 5 minutes or by edits to `CLAUDE.md`.

---

## Part B — Self-Reflection

### 1. (W3) Reusability: what is under source control?

**Question:** Score your current project on the Reusability dimension. What specifically is stored under source control from your AI work? If nothing — what would be the first concrete step?

**Answer:** **L2.**

- Agents live in team repositories with a named owner; changes go through MRs reviewed by another engineer before merge (upstream-update agent, 2 users).
- The MR-review assistant (~5 users) keeps its history and corrections in CodeMie.
- The investigation agent is used by many people.
- Improvement is a manual feedback loop with regular reviews; there is no eval and no automatic improvement loop, so not L3.

---

### 2. (W4 / W5) AI Champion

**Question:** Does your project have an AI Champion? If yes — what does that person do that others don't? If no — who could take that role, and what is preventing it?

**Answer:** Yes, there are 7 AI Champions on the project. They provide capability for the project by sharing knowledge on how to work with AI, drive adoption, drive improvements, and more.

---

### 3. (W1 / W5) Reusability of my last AI work result

**Question:** Think of the last time you used AI for a work task. Is the result reusable by a teammate without your explanation? If not — what would you do differently?

**Answer:** Yes. In my last work I created a skill for updating self-hosted GitLab that other team members can use again if it is required. It is reusable because it is also documented how to use it.

---

### 4. (W7) Where the tokens are spent

**Question:** Pick one workflow on your current project that uses AI. Estimate where the tokens are spent today — spec creation or interactive runs. What would shift that distribution toward more spec spend?

**Answer:** Interactive runs. For MR Infrastructure Code Review, we often trigger the already created CodeMie assistant, which tells users what is required to fix or approve the MR.

---

## Tutor feedback

To be added after grading against `modules/` (narrative only, cited).
