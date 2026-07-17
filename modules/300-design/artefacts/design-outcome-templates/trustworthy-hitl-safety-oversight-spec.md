# HITL Safety & Oversight Spec

> **Serves V6 skill:** [Trustworthy AI Design](../../ai-skills-for-levelup/sub-skills/trustworthy-ai-design.md).
>
> **Purpose:** specify two things for an agentic feature — the **safety responses** (what the system does when a situation is risky) and the **oversight surface** (where a person watches, pauses, redirects, or stops the agent). It maps situations to the right response by risk and reversibility, defines how an escalation hands context to a reviewer, and designs the console a human uses to stay in control without drowning in approvals.
>
> **Format:** a risk × reversibility matrix plus escalation and console tables. One spec per agent or per agentic feature.
>
> **How to use:** copy this file as `hitl-spec-<feature-name>.md`; fill the matrix first, then the escalation and console sections. Sections marked **REQUIRED** must not be empty. Sections marked **Optional** can be marked `N/A — <reason>`.

<img src="../diagrams/oversight-console-anatomy.svg" alt="The oversight console anatomy: the safety responses of block, fallback, and escalation alongside a console with a live activity timeline and pause, redirect, and stop controls." width="100%">

---

## 1. Feature identity *(REQUIRED)*

| Field | Value |
|---|---|
| **Feature / agent** | Autonomous support agent (account + payments help) |
| **Designer** | A. Designer |
| **Safety owner** | Trust & safety + product |
| **Last updated** | 2026-06-25 |
| **Highest stakes action the agent can reach** | Initiate a refund / payment adjustment |

---

## 2. Safety responses *(REQUIRED — definitions)*

Three responses, escalating in cost to the user. Use the lightest one that actually contains the risk.

| Response | What it does | Use when |
|---|---|---|
| **Block** | Refuses the action and says why | The action is out of scope, disallowed, or unsafe regardless of context |
| **Fallback** | Drops to a safe degraded path (e.g. a read-only answer, a self-serve link) | The agent can still help, just not autonomously, and the safe path is genuinely useful |
| **Escalation** | Hands the situation to a human with context | A person should decide, and the wait is worth it |

---

## 3. Risk × reversibility matrix *(REQUIRED)*

Pick the response by how bad a wrong action is (**risk**) and how easily it can be undone (**reversibility**). Reserve escalation and block for the top-right; let reversible, low-risk actions run.

| | **Low risk** | **Medium risk** | **High risk** |
|---|---|---|---|
| **Easily reversible** | Auto — the agent proceeds | Auto, then notify | Fallback — confirm before acting |
| **Hard to reverse** | Auto, log for review | Escalation — a human confirms | **Block** or escalation to a senior reviewer |

**Worked mapping for this agent:**

| Situation | Risk | Reversibility | Response |
|---|---|---|---|
| Explain a charge | Low | Easy | Auto |
| Update a saved address | Low | Easy | Auto, log |
| Issue a refund ≤ small-amount threshold | Medium | Hard (money moved) | Escalation — a human confirms |
| Issue a refund above threshold | High | Hard | Block from autonomy → escalate to the senior queue |
| Close / freeze an account | High | Hard | Block from autonomy → escalate |
| Detected prompt-injection / abuse attempt | High | n/a | Block + log |

---

## 4. Escalation spec *(REQUIRED)*

For each escalation in the matrix, define the trigger, the context handed to the reviewer, and where it goes. A reviewer who lacks context cannot decide quickly.

| # | Trigger | Context handed to reviewer | Target queue |
|---|---|---|---|
| ESC-1 | Refund ≤ threshold requested | Customer, order, amount, the agent's recommendation + confidence, conversation excerpt | Tier-1 support queue |
| ESC-2 | Refund above threshold | Same as ESC-1 plus account history and risk flags | Senior support queue |
| ESC-3 | Account freeze suggested by risk signals | Risk signals, recent activity, the agent's reasoning | Trust & safety queue |

**Context payload — minimum fields:** what the agent was about to do, why (its reasoning/confidence), the user-facing conversation, and the specific rule or threshold that triggered the handoff. Reference the agent's current behaviour state from 3-2-state-diagram-machine-readable.md so the reviewer sees where in its lifecycle the agent paused.

---

## 5. Oversight console design *(REQUIRED)*

The surface where a person supervises the agent. Two parts: live controls and the review station.

### 5a. Live controls

| Control | What it does | Who | Scope |
|---|---|---|---|
| **Pause** | Freezes the agent mid-task; the state is held | Supervisor | One session or all sessions |
| **Redirect** | Changes the agent's goal or constraints, then resumes | Supervisor | Current session |
| **Stop** | Ends the agent's run and routes the user to a human | Supervisor | One session |

### 5b. HITL review station

Where escalated items land for a decision.

| Element | Purpose |
|---|---|
| **Queue** | Escalated items, prioritised by risk and wait time |
| **Context panel** | The § 4 payload, rendered for fast reading |
| **Decision actions** | Approve / modify / reject — with a reason captured |
| **Return path** | On approve, control returns to the agent (the human → AI handoff) |

### 5c. Interrupt budget *(REQUIRED)*

Reserve interrupts for high-stakes, hard-to-reverse actions. Asking a human to approve low-risk reversible steps causes approval fatigue — reviewers start rubber-stamping, and the oversight becomes theatre.

| Action class | Interrupt a human? |
|---|---|
| Low risk, reversible | No — run, log only |
| Medium risk, hard to reverse | Yes — single confirm |
| High risk, hard to reverse | Yes — senior confirm, never auto |

---

## 6. Worked example summary *(REQUIRED)*

> **Autonomous payments-support agent.** The agent answers freely and edits low-risk, reversible data on its own. The moment money or account status is involved, the matrix takes over: a small refund triggers ESC-1 to tier-1 support with the order, amount, and the agent's recommendation attached; a large refund or an account freeze is blocked from autonomy and escalated to a senior or trust-and-safety queue. A supervisor can pause, redirect, or stop any session from the console. Interrupts are spent only on high-stakes, hard-to-reverse actions, so reviewers stay alert when it matters. On approval, control returns to the agent and the task resumes.

---

## How to fill this out (template guidance)

**Order of work:**
1. List the highest-stakes action the agent can reach (§ 1) — it anchors the whole spec.
2. Fill the risk × reversibility matrix (§ 3) — every other section follows from it.
3. Write the escalation spec (§ 4) for each cell that escalates or blocks.
4. Design the console (§ 5), then set the interrupt budget.
5. Sanity-check with the worked-example paragraph (§ 6).

**Quality bar:**
- Every escalating cell in the matrix has a matching row in § 4 with a context payload.
- The context payload always includes the agent's intended action, its reasoning, and the triggering rule.
- The console offers pause, redirect, and stop, and names who can use them.
- The interrupt budget reserves human confirms for high-stakes, hard-to-reverse actions only.
- Escalation triggers reference named behaviour states, not vague conditions.

**Common mistakes to avoid:**
- Defaulting every uncertain case to escalation — that is how reviewers burn out (see the interrupt budget).
- Escalations that hand over a bare "needs review" with no context.
- A console that can stop the agent but cannot pause or redirect it — a hard stop is not always the right tool.
- Treating "block" and "escalation" as the same thing — block ends it, escalation routes it.
- Picking a response from risk alone and ignoring reversibility — a reversible high-risk action is cheaper to recover than an irreversible medium-risk one.
