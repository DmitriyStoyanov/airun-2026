# Learning Outcomes

---

## Theory: Wide (~162 min)

- **W1.** Distinguish AI-assisted engineering from AI-Native delivery, and explain why L3 is an operating model — not a toolset.
- **W2.** Describe the AI Factory as a reusable delivery system across the key SDLC stages, and explain why artifacts — not chats or prompts — are the unit of delivery.
- **W3.** Place any project on the AI Maturity Matrix across all 5 dimensions (AI Capabilities, Reusability, AI Champions, Performance Tracking, DAU) and articulate what L1, L2, and L3 mean in practice for each.
- **W4.** Explain the difference between individual, team, and organizational AI gains — and why the team is the primary unit of measurement in the maturity model.
- **W5.** Recognize the top anti-patterns that block progression between maturity levels — in your own role and in adjacent roles.
- **W6.** Use shared AI-Native vocabulary — agent, sub-agent, context window, evaluator, RAG, orchestration, memory, artifact, prompt caching, token budget — correctly in cross-role conversations within the bootcamp.
- **W7.** Apply token-economy reasoning to AI-Native delivery — distinguish spec spend from run spend, recognize the multi-agent multiplier, and identify L1 / L2 / L3 signals in your team's token bill.
- **W8.** Describe the AI Factory framework from EPAM's AI Run program — name the four pillars (Delivery Plan, Environment, People, Team Trajectory), explain the 3 × 3 stages-by-actors matrix that structures the Delivery Plan, name the six environment primitives (Skill / Subagent / Hook / Command / Context Files / Rule), and place a team on the eight-week ramp from kickoff to steady state.

---

## Wide Kata (~115 min)

- **WK1.** Evaluate two or more AI models on the same task and select the best fit based on explicit criteria. Artifact: **Model Selection Note** — task description, evaluation criteria, 2+ model outputs compared side by side, chosen model, and rationale in 2–3 sentences.
- **WK2.** Create a reusable prompt template for a recurring task and validate it with at least one teammate. Artifact: **Shared Prompt Template** — prompt with purpose statement, output format instruction, and variable placeholders; saved in DIAL and successfully run by at least one other person without explanation.
- **WK3.** Self-assess a real project against the AI Maturity Matrix across all 5 dimensions, identify the top gaps, and propose two concrete next steps. Artifact: **Maturity Gap Analysis** — completed 5-dimension scorecard with level placement and evidence per dimension; top 2 gaps with root cause; two-step improvement plan with owner, timeline, and success metric per step.

---

## Assessment Questions

### Knowledge-check questions

1. *(W1)* A team uses GitHub Copilot for code generation. Each developer configures it individually, prompts are not documented, and there are no metrics. What maturity level is this team at, and why?
2. *(W2)* Name three examples of artifacts the AI Factory produces at different SDLC stages. Why is "a good prompt in a chat window" not an artifact in the AI Factory sense?
3. *(W3)* A project scores: AI Capabilities L2, Reusability L1, AI Champions L1, Performance Tracking L2, DAU L2. What is the overall maturity level? Which two dimensions are the critical blockers, and why?
4. *(W3 / W4)* Why is the team — not the individual — the primary unit of measurement in the AI Maturity Model? Give an example where individual productivity is high but team-level maturity stays at L1.
5. *(W5)* Describe the "Chat as Delivery" anti-pattern. What does it look like in practice, and what does it block in the maturity model?
6. *(W6)* Explain the difference between an agent and a sub-agent. Why is a tool call not the same as a step in an agentic workflow?
7. *(W7)* A developer spends three hours in an interactive Claude Code session iterating on a refactoring task. Their `CLAUDE.md` is committed, but cache hit rate is below 20%. Name the anti-pattern at work, the maturity transition it blocks, and one specific change that would raise the cache hit rate.

### Self-reflection questions

1. *(W3)* Score your current project on the Reusability dimension. What specifically is stored under source control from your AI work? If nothing — what would be the first concrete step?
2. *(W4 / W5)* Does your project have an AI Champion? If yes — what does that person do that others don't? If no — who could take that role, and what is preventing it?
3. *(W1 / W5)* Think of the last time you used AI for a work task. Is the result reusable by a teammate without your explanation? If not — what would you do differently?
4. *(W7)* Pick one workflow on your current project that uses AI. Estimate where the tokens are spent today — spec creation or interactive runs. What would shift that distribution toward more spec spend?
