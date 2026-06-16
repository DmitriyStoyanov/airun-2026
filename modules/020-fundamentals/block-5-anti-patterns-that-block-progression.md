# Block 5 — Anti-Patterns That Block Progression

⏱ 13 minutes | Learning Outcome: **W5**

---

## 5.1 Why anti-patterns are equally important as best practices

Best practices tell you what to do when everything is going well. Anti-patterns tell you why things are not going well when you are already trying.

Every team in this bootcamp is already using AI tools. The question is not whether to adopt AI — it is why the gains are not compounding the way they should. In almost every case, the answer is one or more of the seven anti-patterns below.

Each anti-pattern has three properties:

- **What it looks like** — the observable signal
- **Why it happens** — the root cause
- **What it blocks** — which maturity transition it prevents

> 📎 The anti-patterns below map to the maturity transitions tracked by the EPAM AI Maturity Program Framework (see Block 3 and this module's **Materials and Links**). Each one is named by the dimension it blocks.

---

## AP-1 — Artefact Hoarding (Prompts, Skills, Agents, Specs)

> *"I have a great prompt / skill / agent for that — let me find it in my notes."*

**What it looks like:** Reusable AI artefacts — prompts, skills, agent configurations, specs, evaluator definitions — live in someone's personal notes, browser bookmarks, Notion pages, local Claude/Cursor folder, or memory. They are never committed to a shared location. When someone asks "how did you do that?", the answer is a Slack message with a pasted blob — not a link to a shared resource. The artefact format does not matter; the hoarding pattern is the same.

**Why it happens:** These artefacts feel personal. They took time to develop and tune. Sharing them feels like giving away a competitive advantage within the team. Sometimes it is inertia — nobody set up a shared location for skills or agents, so everyone defaulted to personal storage.

**What it blocks:**

- Reusability stays at L1 (Siloed)
- New team members cannot onboard to AI workflows
- Individual gains never become team gains
- When the person leaves, the knowledge leaves

**The fix:** Every AI artefact that has been used more than once — prompt, skill, agent config, spec — belongs in the team repository or a shared platform with version control. Not in a personal Google Doc, not in a Claude project only one person can see. This is a process decision, not a tooling decision.

---

## AP-2 — Tool Cargo Cult

> *"We have Copilot, Cursor, Claude, and Claude Code licenses for everyone. Why aren't we seeing results?"*

**What it looks like:** The team has purchased and installed AI tools across all roles. Licenses are active. Usage is low or inconsistent. There are no shared prompts, no context files, no defined AI touchpoints per SDLC stage. The tools exist. The practice does not.

**Why it happens:** Tool procurement is visible and measurable — it shows up in a budget line. Practice development is invisible and slow — it requires Champion time, process design, and iteration. Organizations default to what they can point to.

**What it blocks:**

- AI Capabilities stays at L1 (Assisted) despite tooling investment
- DAU stays low — tools are available but not embedded in workflow
- No artefacts are produced — tools are used for ad hoc tasks only
- Leadership sees no ROI and questions the investment

**The fix:** Tools are necessary but not sufficient. For every tool deployed, define: which SDLC stage does it apply to, which role owns it, what artefact does it produce, and how is that artefact reviewed. Without these four answers, the tool will not be used consistently.

> **Companion principle — stay fluent across tools.** AP-2 is the trap of buying tools and waiting for results. The opposite trap is locking into one toolchain and missing the gains the next generation brings. The frontier shifts every 3–6 months: a model that was state of the art last quarter is a default option now, and an agent harness that was experimental is now in routine use. Effective teams are **deliberately flexible**: they keep an active "what changed recently" review, run small experiments with new tools on contained tasks, and switch defaults when the evidence is there. The skill is not allegiance to a particular tool — it is the ability to evaluate, adopt, and retire tools faster than the market does. This is also why your team's shared artefacts should be portable across tools where possible: the prompt, spec, or skill outlives any individual IDE or agent runner.

---

## AP-3 — Individual Hero, Team Zero

> *"Ask Sarah — she knows all the AI stuff."*

**What it looks like:** One person on the team is significantly more advanced in AI than everyone else. They build the prompts, configure the agents, and produce the best AI-assisted output. The rest of the team watches, occasionally asks for help, and waits for Sarah to review their AI-generated work.

**Why it happens:** AI Champions emerge organically before they are designated formally. The enthusiast fills the vacuum. The team unconsciously delegates all AI responsibility to that person. The Champion, often unaware, becomes a bottleneck.

**What it blocks:**

- AI Champions stays at L1 (Sporadic) — one enthusiast, no mandate, no network
- DAU stays low for non-Champion team members
- Team gains are entirely dependent on one person's availability
- When the Champion rotates off, the team drops to near-zero AI capability

**The fix:** The Champion's job is not to do AI for the team — it is to make the team capable of doing AI without the Champion. This means running internal workshops, documenting workflows, reviewing others' AI output, and building the shared infrastructure that survives their absence. A Champion who has not made themselves partially redundant within 90 days is not functioning as a Champion.

---

## AP-4 — Anecdote as Metric

> *"Everyone says AI is saving them a ton of time."*

**What it looks like:** AI adoption is reported through stories, not data. Sprint retrospectives include positive comments about AI tools. The delivery manager reports "strong AI adoption" to the client. When asked for specifics — hours saved, defect reduction, velocity change — nobody has numbers. The data source is surveys or conversations, not system telemetry.

**Why it happens:** Defining and tracking AI productivity metrics is hard. It requires agreement on what to measure, integration with existing tracking systems (Jira, Git, CI/CD), and discipline to review the data regularly. Collecting anecdotes is easy. The team takes the path of least resistance.

**What it blocks:**

- Performance Tracking stays at L1 (Partial)
- No progression to L2 or L3 is possible without defined metrics
- Leadership and client conversations about AI ROI cannot be had
- The team cannot identify which AI interventions are working and which are not

**The fix:** Start with two system-grounded metrics — not surveys. Examples: PR cycle time (before/after AI code review), test coverage percentage (before/after AI test generation), story points delivered per sprint (rolling 8-week average). These come from tools already in use. No new instrumentation required. Review them in every sprint retrospective.

---

## AP-5 — Chat as Delivery

> *"I asked Claude and it gave me a great answer — I'll just use that."*

**What it looks like:** AI output is consumed directly in the chat interface and applied without review, commitment, or documentation. A developer asks Claude Code to refactor a module and applies the output without review. A BA asks Claude to generate acceptance criteria and pastes them directly into Jira without editing. The chat session closes. The context is gone. No artefact exists.

**Why it happens:** Chat interfaces are frictionless. The output looks good. Adding a review step and committing an artefact feels like overhead — especially under sprint pressure. The team optimizes for speed in the moment at the cost of quality and traceability over time.

**What it blocks:**

- AI output is never reviewed — quality is unknown and untracked
- No artefact is produced — the gain is invisible to the team and the client
- Context is lost — the next person to work on the same problem starts from zero
- Performance Tracking is impossible — there is nothing to measure

**The fix:** Every AI interaction that produces something used in delivery must produce a committed artefact. The rule is one line: if you used AI output in your work, it needs to exist somewhere reviewable. This does not mean committing every chat log — it means the output that mattered gets extracted, reviewed, and stored. The review step is not overhead — it is the quality gate that makes AI output trustworthy.

---

## AP-6 — Babysitting the Agent

> *"I'll just sit with it — it's faster than writing a spec."*

**What it looks like:** A developer spends a long interactive Claude Code, Cursor, or Copilot session — often hours — accepting and rejecting suggestions on a task that has a clear spec or could run as a non-interactive background job. The same context gets re-explained every turn. Cache prefixes invalidate on every long pause. Tool outputs accumulate in the context window and are re-read every step. The session bill quietly climbs.

**Why it happens:** Writing a spec feels like overhead. Chat feels productive — suggestions are flowing, so the work appears to be moving. The cost is invisible in the moment; it shows up days later on a billing dashboard nobody routinely reads.

**What it blocks:**

- AI Capabilities cannot reach L3 — the operating mode is interactive, not agentic
- Cache hit rate stays low — pauses >5 minutes invalidate the cached prefix at cache-write cost
- Cost-per-artefact is unmeasurable — the same task costs 10× depending on developer style
- Leadership cannot justify L3 tooling — bills look high without throughput to match

**The fix:** Force the spec first. Use plan mode (Anthropic's "explore, plan, code, commit" pattern) or a spec-driven flow (GitHub Spec Kit: `specify` → `plan` → `tasks` → `implement`). Once a plan exists, run it non-interactively. Reserve interactive sessions for genuine exploration where the answer space is unknown — not as a substitute for specification.

---

## AP-7 — Largest Model by Default

> *"It's working — why would I switch models?"*

**What it looks like:** The team's default model is the flagship — Opus, GPT-5.4 — used for renaming variables, formatting JSON, classifying log lines, and other routine tasks. No routing logic. No per-workflow model declaration. The IDE default is whatever it shipped with, and nobody changes it.

**Why it happens:** Vendor UIs default to flagship models. "If it's working, don't change it" is a reasonable engineering instinct applied to the wrong variable. Setting up a router feels like premature optimization — until the bill arrives, and 70% of the spend is on tasks the smallest tier would have handled.

**What it blocks:**

- AI Capabilities stays at L2 — the team has tools but no cost-aware practice around them
- Performance Tracking conversations collapse into "we use the best model" — no per-task ROI
- Routine high-volume work consumes the budget that should fund L3 experimentation
- The team cannot demonstrate cost-aware delivery to the client — the per-task cost is 3–5× what it needs to be

**The fix:** Declare the model in the spec, not in the IDE default. Routine classification and short edits → smallest viable model (Haiku-tier output is 5× cheaper than Opus-tier; on most production traffic the practical quality gap is small). Coding and refactoring → mid-tier (Sonnet-class). Novel reasoning, debugging across systems, multi-step planning → flagship. Implement routing in the agent config, not in developer habit.

---

## 5.2 Anti-pattern map — where each one hits

| # | Anti-pattern | Primary dimension blocked | Maturity transition prevented |
|---|-------------|--------------------------|-------------------------------|
| 1 | AP-1: Artefact Hoarding (Prompts, Skills, Agents, Specs) | Reusability | L1 → L2 |
| 2 | AP-2: Tool Cargo Cult | AI Capabilities + DAU | L1 → L2 |
| 3 | AP-3: Individual Hero, Team Zero | AI Champions | L1 → L2 |
| 4 | AP-4: Anecdote as Metric | Performance Tracking | L2 → L3 |
| 5 | AP-5: Chat as Delivery | Reusability + Performance Tracking | L1 → L2 and L2 → L3 |
| 6 | AP-6: Babysitting the Agent | AI Capabilities + Performance Tracking | L2 → L3 |
| 7 | AP-7: Largest Model by Default | AI Capabilities + Performance Tracking | L2 → L3 |

**Notice the pattern:** AP-1, AP-2, AP-3, and AP-5 all block the L1 → L2 transition. This is where most teams are stuck. AP-4, AP-5, AP-6, and AP-7 block the L2 → L3 transition — teams that have shared tooling and a Champion but cannot prove their gains or shape their token bill. The last two are the ones that show up first in a cost review, and last in a retrospective.

![The seven anti-patterns mapped to the maturity transition each blocks: AP-1, AP-2, AP-3 block L1 to L2; AP-4, AP-6, AP-7 block L2 to L3; AP-5 Chat as Delivery blocks both](diagrams/anti-patterns-map.svg)

---

## 📌 Recap & next

**What you covered in Block 5:** seven anti-patterns mapped to the maturity transitions they block — AP-1 Artefact Hoarding, AP-2 Tool Cargo Cult (with the companion principle of staying fluent across tools), AP-3 Individual Hero/Team Zero, AP-4 Anecdote as Metric, AP-5 Chat as Delivery, AP-6 Babysitting the Agent, AP-7 Largest Model by Default; and the pattern that AP-1/2/3/5 block L1 → L2 while AP-4/5/6/7 block L2 → L3.

**Next — Block 6:** the ten shared vocabulary terms every role on an AI-Native team needs to use precisely — the foundation for cross-role conversations and the Kata work that follows.

---

## 🔍 Check your thinking — Block 5

1. Which of the seven anti-patterns is most present on your current project? Be specific — what is the observable signal you are seeing?
2. AP-3 (Individual Hero, Team Zero) — is this always the Champion's fault? Who else on the team shares responsibility for this pattern?
3. AP-6 (Babysitting the Agent) — think of the last interactive AI session that ran longer than an hour. What specifically would have had to be in a committed spec for that session to have run unattended?
