# AI/Run Mission 2026: Build Your AI Factory — Inspirational Session #10 — Summary

**Date:** 12 August 2026 · **Session:** Inspirational Session #10 (Week 10 of AI/Run Mission 2026) · **Duration:** ~46 min (scheduled 8:30–9:15 AM ET)
**Speakers:** Maksim Ramanau (host, program org team) · Almaz Siraev (Chief Software Engineer, AI coach) · Mustafa Barak (Senior Software Engineer)
**Sources:** slide deck (PDF) + EPAM VideoPortal recording transcript

## TL;DR
Mustafa Barak walked through how to run an AI factory unattended — overnight, over a weekend, while the team is on vacation — and demonstrated a live "Overnight AI Factory" control centre that processed 14 engineering tasks with six agents on a $50 nightly budget while he was talking. His argument: the work is not building an agent that runs for eight hours, it is building a system capable of doing eight hours of work, which means writing a task contract instead of a prompt, and engineering for the failure that will happen at 03:17 — timeouts, backoff, dead-letter queues, checkpointing, idempotency, circuit breakers, heartbeats. In the hands-on block, Almaz Siraev solved the *Draft C4 L1 and L2 Diagrams* kata with GitHub Copilot CLI and showed that passing the kata's automated checks is not the same as producing a readable diagram.

## Context
This was the tenth weekly inspirational session of AI/Run Mission 2026, EPAM's company-wide bootcamp to build end-to-end, AI-native delivery systems orchestrated by humans and running in production in 2026. Week 10 sits just past the midpoint of Milestone 1 (teamwork), with just over a month left until the 15 September 2026 mid-checkpoint and interim report. Milestone 2 (teamwork and scaling) runs 16 September to November 2026, and the Grand Final winners are awarded in December 2026. The session ran in two blocks: a hands-on kata demo, then the main talk and live demo on unattended AI factories and tokenomics.

## Core message
A factory that runs while nobody is watching is a different engineering problem from an agent that runs while somebody is. When a human is in the loop, the human *is* the recovery mechanism; remove them and every failure mode you were absorbing by hand — hung tool calls, retry storms, duplicate pull requests, agents that convince themselves they succeeded — has to be designed for explicitly. So don't build one long-running agent: build a pipeline with contracts, boundaries, deterministic validation, and budgets at every level, and start it with one task type rather than a whole factory.

## Key points

**Program status**
- **15,997 bootcamp participants** are registered; **10,185 have started self-study (63.6%)**; **554 have completed the WIDE part (3.5%)**; **470 have completed the full self-study course (2.9%)**. Maksim Ramanau highlighted the 470 figure and noted **39 more participants finished since the previous session**.
- **Nearly 1,000 teams are registered and around 5,700 participants are on one**, which leaves **more than 10,000 registered participants who have not yet joined or formed a team**. Maksim Ramanau repeated that registration and self-study are only the first step — the real experience starts when you join a team.
- **AI coaches are allocated to teams of 4+ members**, with the team's self-study completion ratio a stated factor in allocation priority.
- **The revised self-study course is on LEARN.** Participants were asked to keep setting aside time for it even once delivery work dominates, and to use the material against the problems they hit while building.
- **For Milestone 1, each team submits evidence of the progress it has made toward building an AI factory.** The submission template and details come later. The strongest evidence named was a working increment that can be tested, is supported by results, and is clearly connected to the value the team is creating.

**Week #10 focus — turn your work into a working AI factory**
- Build the core workflow end to end; move beyond plans and discussions.
- Test it with representative inputs and evaluate results against the success criteria the team agreed.
- Move the solution toward production use as far as the project context allows.
- If production deployment is not yet possible, identify exactly what blocks it — technical, security, data, infrastructure, compliance, or client dependency — and start addressing those gaps.
- Show the AI coach what already works and bring concrete blockers, questions, or decisions where the team needs support.
- Maintain a consistent build–test–improve rhythm; team sessions, project work, self-study, and kata practice should all move the factory forward.

**The three-step shift: Copilot → Agent → AI Factory (Mustafa Barak)**
- **Copilot** — human → AI → human → AI, turn by turn. "I supervise every step." Interactive, fast, useful. **When you leave the room, the work stops.**
- **Agent** — goal → plan → tools → actions → result. "I delegate a task." The AI runs several steps on its own; a person is still watching, and steps in when something breaks. **This is where most teams are today.**
- **AI Factory** — backlog → orchestrator → agents → validation → artifacts, plus recovery, state, and budgets. "I delegate a pipeline of work." A system that processes a backlog in parallel while you are asleep.
- **A factory does not require 15 autonomous agents.** Mustafa Barak said EPAM has deployed these for clients in financial services, healthcare, and e-commerce, and that **sometimes it is three agents and a validation script**. The pattern scales up from there.
- **The difference is who recovers.** With a human watching, the human is the recovery mechanism, doing a lot of invisible work. Overnight, an agent fails and then — a question mark. "That question mark is the entire engineering problem we are solving."

**Make the work agent-ready: write a contract, not a prompt**
- The deck's eight contract fields: **Objective · Inputs · Tools · Constraints · Definition of Done · Validation · Budget · Failure policy.**
- The worked contrast — **not** "Improve our API", but: *Objective:* analyze inconsistent API error handling · *Input:* repository + 15 endpoints · *Tools:* repository, tests · *Constraints:* no production changes · *Definition of Done:* issues + proposed fixes · *Validation:* tests + schema · *Budget:* $2 · *Failure:* escalate after 2 attempts.
- **Inputs must be explicit** — the exact files, repositories, and endpoints, not "the payment stuff". Scoping inputs is also a tokenomics decision.
- **Success criteria must be objective** — tests pass, lint passes, build succeeds. Not "does this look good to you?"
- **Every contract needs a retry strategy, persistent state, and an escalation path** — how many retries with what backoff, whether a 3 a.m. crash restarts from scratch or from where it stopped, and under exactly what conditions a human gets woken.
- **The governing rule:** "The longer the agent runs without supervision, the less ambiguity you can afford." If you are watching, vague is fine — you course-correct. Over 8, 16, or 48 hours, vague is dangerous.

**Architecture and execution patterns**
- The mental model: **task backlog (e.g. Jira) → queue / orchestrator → workers → validator → artifact store + morning report.**
- **Sequential** — each step depends on the last (research → implement → test → review). Fragile, but necessary for dependent work; a failure stops the chain, which is often the correct behaviour.
- **Parallel** — independent tasks fan out to separate agents. This is where throughput comes from.
- **Fan-out / fan-in** — one hard question goes out to a research agent, a code agent, and a security agent in parallel, then a synthesis agent combines the results. Mustafa Barak's preferred pattern for complex problems.
- **"Don't build one agent that runs for 8 hours. Build a system capable of doing 8 hours of work."** The first gives a single point of failure and a sequential bottleneck; the second gives resilience, parallelism, and restart capability.
- **The airport analogy:** an airline doesn't have one person checking every passenger — it has check-in, then security, then gate, each stage with capacity, queues, and failure handling.

**Reliability: engineering for 03:17**
- The deck's failure scenario, all at once: **model API returns 429 · worker #3 stuck · task #17 produces invalid output · GitHub unavailable · task #22 exceeds its $3 budget.**
- **Timeouts at every level** — task, step, agent, and a whole-run deadline. Mustafa Barak has seen production systems with timeouts on LLM calls but not tool calls: an agent calls a search API, the API hangs, the agent waits an hour. **30 agents, 30 hanging tool calls, 30 hours of compute burned.**
- **Retry with exponential backoff**, not immediate retry — fail, wait 2 seconds, retry, wait 8 seconds, retry, wait 30 seconds. Immediate retries are how you get rate-limited.
- **Dead-letter queue** — failures that cannot be retried go there for human inspection. Not lost, not silently dropped.
- **Checkpointing** — an agent should restart from where it stopped. If a task completed research, created a plan, wrote the implementation, then failed during testing, the restart picks up at the test phase. He uses a simple state machine (not started → research done → plan created → implementation complete → tests running) so restarts are cheap.
- **Idempotency** — the same operation run twice should produce the same result with no side effects. It matters most for pull request creation, database writes, ticket creation, emails, and deployments. An agent that creates a PR, crashes before confirming, restarts and creates it again leaves two PRs, two on-call notifications, and cleanup work. Check before you create; use deduplication keys.
- **Circuit breakers** — if 15 consecutive tasks fail with the same error, stop processing. Something is systematically broken (API down, model unavailable, repository misconfigured) and every further task burns budget rediscovering the same failure.
- **Heartbeats and stuck-agent detection** — there is a difference between an agent that is *running* and one that is *making progress*. Log progress every N seconds; no heartbeat for five minutes on a task that should be fast means a stuck agent. Kill it and retry it — don't wait for a human to notice, because there is no human.

**Autonomy needs boundaries — the three permission tiers**
- **Safe to run autonomously:** read repositories, analyze logs, run tests, create reports, create branches. Low risk of irreversible outcomes.
- **Needs stronger controls:** create pull requests, modify tickets, update documentation. These are visible to other people, so gate them behind validation.
- **Usually human-gated:** merge to main, production deployment, delete resources, financial actions, customer communication. **Irreversible database changes should never happen unattended without explicit human approval, regardless of how confident the agent is.**
- **The principle: autonomy should increase with reversibility.** The deck lists four boundary types — permission, scope, time, and cost. Creating a branch is fully reversible, so give the agent full freedom; deploying to production is not, so a human approves.

**Never trust "I'm done" — validation**
- **An agent saying "done" is not the same as the task being done.** Mustafa Barak has seen factories where agent self-assessment was the only quality check: "the agents were very good at convincing themselves and the logs that they had succeeded. The artifacts were garbage."
- **Deterministic validation first** — tests, schema checks, linting, static analysis, rules; pass or fail. Cheap, fast, objective, and run *before* spending tokens on AI evaluation.
- **AI evaluation second, and only when deterministic checks aren't enough** — and by a *separate* evaluator agent, not the one that did the work. It asks whether the output actually solves the issue, whether it is maintainable, and whether there are suspicious changes outside the expected scope.
- **Human review last, for uncertainty and high risk.**
- **"Use AI to produce. Use deterministic systems to verify whenever possible."** When you can write a test for it, write a test. Reserve LLM evaluation for what only an LLM can assess.

**Tokenomics: optimize value, not tokens**
- **The real cost formula: model cost + tool cost + compute cost + retry cost + human review cost.** Most people track only model cost. **Retry cost can be around 30% of the bill** when tasks fail often, and human review cost is invisible until you add up engineer time — a factory whose output takes three days to review is a problem, not a saving.
- **Model routing is the single most impactful cost optimization.** His routing table: classification → the cheapest model available; summarization (small to medium) → Haiku or Gemini Flash; code generation (medium to large) → Sonnet or GPT-4; hard debugging → the best reasoning model (o1, Opus) and only when actually needed; validation → no model at all, deterministic rules first.
- **Hidden token killers:** resending the full conversation history on every call (context accumulates and cost multiplies — summarize past steps); verbose agent-to-agent messages and agents that narrate every thought in prose instead of structured data; sending entire repositories instead of retrieved context (do semantic search, send the relevant files); infinite reflection loops where an agent questions its own output indefinitely (set a maximum reflection depth).
- **Budget at every level** — the deck's cascade: **nightly $50 → workflow $10 → task $2 → retry $0.50.**
- **The deck's two-factory comparison makes the value point:**

  | | Factory A | Factory B |
  |---|---|---|
  | Cost | $8 | $25 |
  | Accepted outputs | 2 | 18 |
  | Cost per output | $4.00 | $1.39 |

  The cheaper factory is the more expensive one per unit of accepted work.

**Where to start**
- **Don't start with the full factory. Start with the contract.** Pick one task type from the backlog — something repetitive, with clear success criteria — and write its contract: inputs, constraints, validation, outputs.
- **Get one task working reliably, then scale.** The teams that got the most value from overnight factories started small and tight and got the reliability patterns right first. The teams that tried to build a full factory in a week almost always got stuck in reliability problems and spent their time fixing the factory instead of using it.

## Decisions & deadlines

| Date | What it gates |
|---|---|
| **15 September 2026** | Milestone 1 mid-checkpoint and interim report. Each team submits evidence of progress toward a working AI factory. Just over a month remained as of this session. |
| **16 September – November 2026** | Milestone 2 — teams scale and advance solutions; solutions submitted for the Grand Final. |
| **December 2026** | Grand Final; winners awarded; learnings promoted internally and externally. |
| **Next Wednesday, 19 August 2026** | Inspirational Session #11, same time (8:30–9:15 AM ET). |

The Milestone 1 submission template was announced as coming later; no date was given for it. No new deadlines were set in this session.

## Action items
- **Participants not yet on a team — join or form one now.** Find an existing team that would benefit from your skills, or bring colleagues together around your own project and register it ([team finder](https://epa.ms/ai-run-26-teams)). More than 10,000 registered participants are still unattached.
- **Teams — build the core workflow end to end this week**, test it with representative inputs, and evaluate the results against your agreed success criteria.
- **Teams — name the specific blocker to production** (technical, security, data, infrastructure, compliance, or client dependency) if you cannot deploy yet, and start closing it.
- **Teams — show your AI coach what already works** and arrive with concrete blockers, questions, or decisions that need support.
- **Teams — prepare Milestone 1 evidence:** a working increment that can be tested, is supported by results, and connects clearly to the value you are creating.
- **Participants still in self-study — keep going on LEARN**, and use the course material against the problems you hit while building.
- **Anyone building unattended automation — start with one task contract**, not a factory: one repetitive task type with objective success criteria, made reliable, then expanded.

## Notable details

**The live "Overnight AI Factory" control centre (Mustafa Barak)**
- He started the factory *before* saying a word and left it untouched for the first three minutes — everything shown happened while he was speaking.
- **14 engineering tasks** of the GitHub-issue kind a team would normally spend a day or two on: adding input validation, refactoring exception handling, finding functions without type annotations.
- **$50 allocated, ~$3 spent** at the start of the talk; **$17 spent** by the dashboard walkthrough, ~30 minutes in, with a percentage bar showing it well inside budget.
- **Six active agents, ~1.5 million tokens** consumed at that point.
- **A green pulse is the heartbeat indicator**, red if the process is stuck or crashed, and viewable from a phone or tablet. The elapsed-time counter doubles as an audit trail: at 8 a.m. you know exactly when the work began.
- **Progress cards showed 10 completed, 0 in progress, plus failures.** The progress bar counts completed *plus* failed, because failed tasks consume work — they just don't produce artifacts.
- **The model distribution panel is "your tokenomics dashboard in practice"** — Claude Haiku and GPT-4 carried the majority of the work at roughly 8,000 tokens each, while Opus took about 12,000 tokens across two tasks.
- **He has seen a run go green → yellow → red in three hours** because model routing was wrong and everything was hitting GPT-4. Having the number visible is what prevents that.
- **He flagged the run as a simulation** — 10 tasks in 30 minutes — rather than a production night.

**Failure stories he told against himself and clients**
- An agent that "cheerfully ran in circles for six hours, accomplishing nothing."
- **A client factory deployed overnight with no circuit breaker.** The repository access token had expired. The factory ran ~200 tasks, every one failing within about 30 seconds, for **$180 in API costs — completely avoidable**.
- A team taking something that works well with a human watching, deploying it overnight, and finding either a pile of failures or a bill three times higher than expected.

**Fan-out / fan-in at a financial client**
- A vulnerability assessment workflow: research, code, and security agents in parallel, then a synthesis agent. **What used to take a security team two days was done in four hours.**

**The overnight contract, stated concretely**
- Hand the system 30 GitHub issues at 18:00. Come back at 08:00 to **20 analyzed issues, 8 proposed fixes, 5 tested pull requests, and one morning report** saying what succeeded, what failed, and what needs human review. "That's the contract. That's what we are engineering here."

**Hands-on: the *Draft C4 L1 and L2 Diagrams* kata (Almaz Siraev)**
- He deliberately picked the **third kata in the architecture block** rather than the first, because it has prerequisites and because C4 diagrams are a crucial architecture artefact — a 15-minute, beginner-difficulty kata that anyone can start straight away, in any order.
- He used **GitHub Copilot CLI**, noting it gives the same experience as Claude Code and that the interface and commands felt more familiar to him.
- He had set up the **course AI tutor with its setup skill**, which tracks learning progress; it correctly reported he was in the architecture block, and he reset his progress to demo the kata fresh.
- **Working setup:** a separate folder per kata holding the two prerequisite artefacts from the earlier katas, and a separate tutor session scoped to that folder.
- **The first generated context diagram was wrong** — it mixed context and container levels, putting nine internal systems inside the enterprise boundary. A C4 context diagram shows the business context, not the system's internal parts.
- He asked the tutor to **review the diagram against the kata's own checks**, which caught the boundary problem; he pasted the issues into a fresh session, had them fixed, and the checks then passed.
- **The checks passed but the diagram was still unreadable** — clunky, with overlapping labels. So he installed a **PlantUML skill** (`skills add`) and regenerated the diagram as PlantUML instead of Mermaid; the result was clearer and carried a legend.
- **He then asked the tutor to review the rendered PNG**, not the diagram source, for visual readability — and confirmed the model was reading the image rather than the code, which was the point of the check.
- He ran out of time before the container diagram, noting it is straightforward once the prompt and instructions exist.
- **Maksim Ramanau's takeaway:** don't be put off by a complex kata — experiment, try different approaches, and use the tutor.

## Open questions / Q&A
No live Q&A was taken. Mustafa Barak finished at the top of the hour and offered to go deeper on reliability patterns, model routing, economics, or orchestration architecture, and said he had prepared a Q&A cheat sheet. Maksim Ramanau said it would be good to post that cheat sheet and that questions could be addressed after the session, then closed the meeting. Open threads the session left unresolved:

- **Where the Q&A cheat sheet will be posted** was not stated.
- **When the Milestone 1 submission template will be published** was not stated.
- **What the "Overnight AI Factory" control centre is** — an internal EPAM asset, a client deliverable, or Mustafa Barak's own demo build — and whether it is available to participants, was not stated.
- **The dashboard run was a simulation** (10 tasks in ~30 minutes), so the failure and recovery behaviour described in the talk was not demonstrated live.
- For anything not covered, participants were pointed to the program AI assistant and the org team email (see *Where to follow up*).

## Glossary
- **AI Factory** — a system that processes a backlog of work through an orchestrator and multiple agents, with validation, failure recovery, state, and cost controls, so it can run without a human watching. The third step after copilot and agent.
- **Agent** — an AI that takes a goal and runs several steps on its own (plan → tools → actions → result), with a human still supervising and correcting.
- **Copilot** — turn-by-turn human/AI interaction. Useful and fast, but the work stops the moment the human leaves.
- **Contract (task contract)** — the explicit specification an unattended task needs: objective, inputs, tools, constraints, definition of done, validation, budget, and failure policy. The alternative to a prompt.
- **Definition of Done (DoD)** — the objective, checkable conditions that mean a task is finished, as opposed to an agent asserting it is.
- **Deterministic validation** — checking output with tests, schema checks, linting, static analysis, and rules rather than with a model. Cheap, fast, objective, and run first.
- **Evaluator agent** — a separate agent that judges another agent's output. Separate because an agent grading its own work tends to pass itself.
- **Orchestrator** — the component that pulls tasks off the queue, assigns them to workers, and decides what happens next.
- **Fan-out / fan-in** — split one problem across several specialist agents in parallel, then have a synthesis agent combine their results.
- **Dead-letter queue** — where failures that cannot be retried go, so a human can inspect them instead of the failure being silently dropped.
- **Checkpointing** — persisting a task's stage so a crash resumes from the last completed stage instead of starting over.
- **Idempotency** — the property that running the same operation twice produces the same result with no duplicate side effects (two pull requests, two tickets, two emails).
- **Circuit breaker** — a rule that halts processing after N consecutive identical failures, so a systemic problem doesn't burn the whole budget rediscovering itself.
- **Heartbeat** — a periodic progress signal from a running task. Its absence distinguishes an agent that is stuck from one that is merely slow.
- **Model routing** — sending each task to the cheapest model that can do it: cheap models for classification and summarization, strong models only for hard reasoning.
- **Tokenomics** — managing the total cost of AI work (model, tools, compute, retries, and human review) against the value of the accepted outputs, rather than minimizing tokens.
- **Morning report** — the artefact an overnight run produces for its human: what succeeded, what failed, and what needs review.
- **C4 diagram** — a four-level architecture notation. Level 1 (context) shows the system in its business environment; Level 2 (container) shows the deployable parts inside it.
- **Kata** — a short, self-contained practice exercise in the self-study course, typically capped at 15 minutes for the WIDE part.
- **AI coach** — an experienced practitioner assigned to a program team (4+ members) to unblock and accelerate its factory build.
- **Milestone 1 / Milestone 2** — the two teamwork phases of the program: July–15 September 2026 (build) and 16 September–November 2026 (scale).

## Where to follow up
- **Program information and registration:**
  https://epa.ms/ai-run-2026
- **Find a team, or register your own:**
  https://epa.ms/ai-run-26-teams
- **Program AI assistant** — first stop for questions about the program:
  https://epa.ms/ai-run-mission-assistant
- **Org team** — if the assistant doesn't have the answer: OrgAIDeliveryProgram@epam.com
- **Session recording** on EPAM VideoPortal:
  https://videoportal.epam.com/video/Qa1yo2na
- **Self-study course** — the revised course is published on LEARN.
- **Next session:** Wednesday 19 August 2026 — 8:30–9:15 AM ET · 13:30–14:15 BST · 14:30–15:15 CEST · 18:00–18:45 IST.
