### 1.1 — Wide Theory

---

#### Why This Matters for You

Two engineers run the same AI-assisted task and use about the same amount of AI. The difference that matters comes afterward: can anyone outside that engineer's head tell what happened — what the AI was told, what was checked, against what? One way leaves that trail. The other doesn't.

**The shortcut.** An engineer opens an AI tool, asks it to build a feature, accepts the result when the tests turn green, and pushes a pull request that says "AI helped write this" — nothing more. No link to the requirement, no record of what the AI was told, no note on what was checked. The change merges. Two weeks later a problem surfaces and nobody can reconstruct what happened.

**The workflow.** A different engineer treats the same task as a system. Before the AI writes anything, she loads the context: the team's coding conventions, the architecture decisions, the acceptance criteria. She generates the implementation, then generates the tests in a separate session so they don't inherit the code's assumptions. She reviews the result against the spec, names what she changed by hand, and opens a pull request the next person — QA, security, infrastructure, a future engineer — can audit.

Same task, same amount of AI. Read it down two columns:

| Dimension | The shortcut | The workflow |
|---|---|---|
| **Context before code** | A vague request. The AI works from training data plus whatever was pasted in. | The engineer loads the rule file, the architecture docs, and the acceptance criteria. The context is on record. |
| **Where tests come from** | The AI writes the tests in the same session as the code, so they share its assumptions. | Tests are written in a separate session from the requirement, so they fail when the code misses the spec. |
| **What the PR carries** | "AI helped write this." No record of what the AI was told, what was checked, or what the engineer changed. | The context loaded, the requirement linked, where the tests came from, the engineer's overrides, and the open gaps. |
| **What review asks** | "Do the tests pass?" Yes — approve. | "What was checked, by whom, against what?" The evidence is on record. |
| **Cost when it breaks** | A problem surfaces weeks later; the investigation takes days because nobody knows what happened. | The evidence is in the PR; the investigation takes minutes. |

![The shortcut versus the workflow: five dimensions showing how evidence trails differ between vague AI use and a disciplined AI-assisted process.](diagrams/shortcut-vs-workflow.svg)

You may not write production code yourself. But your team will ship code that AI helped produce, and you will be asked to act on it: schedule it, sell it, secure it, deploy it, test it, design around it. This sixty minutes gives you the vocabulary and the questions to do that without writing code or taking the engineer's word for everything.

The same skills also let you read code. Approved AI tools can answer grounded questions about a repository for any role on the team — a capability most non-engineers leave unused in 2026. You no longer wait for an engineer to find the answer to "what statuses can an order have?" — if your organisation has set up access, you can ask the codebase yourself. Block 6, still in this Wide path, covers how to do that safely and what a useful answer looks like.

---

#### Goal

Build cross-role literacy in AI-assisted engineering: enough vocabulary to join design and delivery conversations, enough discipline to notice when evidence is missing, and enough practical skill to ask your codebase questions directly with approved tools.

---

#### Time

~60 min.

---

#### Audience

All learners who do not specialise in Engineering: consultants, PMs/BAs, designers, architects, QA, data, infrastructure, security, delivery, and management. Engineers can read it as a refresher; the depth is in the Deep Theory.

---

#### Prerequisites

The Onboarding and Fundamentals modules, plus Consulting & SME, Product Management & BA, Design & Experience, and Architecture completed. These artefacts should be available in the sandbox: opportunity brief (Consulting & SME), spec-package (Product Management & BA), prototype (Design & Experience), and Architecture Context Pack with NFR budgets (Architecture).

---

#### Must Cover

> **AI-assisted work is only trustworthy if someone outside the author's head can reconstruct what happened — what was checked, by whom, against what.**

Seven topics: the shared vocabulary first, then the five areas of AI-assisted engineering every role acts on, and finally the one capability you take away and use yourself.

- **Shared vocabulary** — the terms the blocks lean on: PR, repo, spec, CI, ADR, context, rule file, model tier, and the rest (the glossary below).
- **Local setup and guardrails** — how an AI-assisted environment is configured: the repo, the rule file, the three context layers, and the approved-tools and read-only rules (Block 1).
- **AI-assisted development** — the careful loop: the engineering mini-cycle, why context beats prompting, planning before building, and matching the model tier to the task (Block 2).
- **How a change moves, and where controls run** — commits, branches, and PRs; hooks versus CI required checks; reading CI output; and what an AI-assisted PR should carry (Block 3).
- **Independent verification** — why tests must come from the requirement, not the session that wrote the code, and the four lenses for reading any AI-assisted change (Block 4).
- **Coding agents** — supervised versus async work, and what skills and MCP connections let an agent do (Block 5).
- **Talk to your code** — asking your own codebase grounded, source-backed questions safely, and telling a useful answer from a decorative one (Block 6).

A short glossary first, so the blocks below read without surprise. Each term is defined here and in the canonical **glossary** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md`), and italicised on first use in the blocks.

| Term | One-line meaning |
|---|---|
| **PR** (pull request) | The unit of work Engineering submits for review before it merges into the main codebase. |
| **repo** (repository) | The folder of code under version control, usually in GitHub or GitLab. |
| **spec** (specification) | The written acceptance criteria the code must satisfy. The ground truth tests are written against. |
| **CI** / **CI/CD** | Continuous Integration / Continuous Deployment — automated checks that run on every push to the repo. Runs on a shared server, not on one person's laptop. |
| **ADR** | Architecture Decision Record — a short document capturing one architectural choice and the reasoning behind it. |
| **context** | The set of files, instructions, and reference material an AI tool reads before it writes code or answers a question. |
| **rule file** | A repo-specific instruction file an AI tool reads automatically when opened in the repo. Names vary by tool: `CLAUDE.md`, `.cursorrules`, `copilot-instructions.md`, `AGENTS.md`. |
| **hot / warm / cold context** | The three layers of context Engineering maintains — always loaded, loaded when relevant, loaded on demand. |
| **model tier** | A category of AI model defined by speed, cost, and capability. Every major provider offers a fast/cheap tier, a mid-range tier, and a capable/slower tier. |
| **supervised vs async agent** | Two modes of AI work. Supervised: a human watches each step. Async: the AI works in the background and returns a result for review afterwards. |
| **skill** | A packaged procedure an AI agent follows on demand. Defined once, invoked repeatedly. Different tools use different names: slash command, custom command, workflow. |
| **MCP** (Model Context Protocol) | A standard way to connect an AI tool to a live system — a codebase, a database, a ticket tracker — so it reads current data instead of a pasted copy. |
| **provenance** | The record of where work came from and how it was produced — model, context, verification, human decisions. |
| **L2 / L3** | Course maturity levels. L2 uses AI as personal productivity. L3 treats AI work as evidence-producing so other roles can audit it. |

---

#### Key Messages / Ideas

- **Trustworthy AI work is reconstructable by someone else.** The shared vocabulary — PR, repo, spec, CI, context, rule file, model tier, provenance — exists so any role can tell what was checked, by whom, against what, without taking the author's word for it.
- **Context is infrastructure, not a prompt.** What the AI has loaded before it starts — the rule file, the three context layers, the approved-tools and read-only guardrails — shapes its output more than how the request is phrased.
- **Plan before you build, and match the model to the task.** A brief written first gives you something to check the output against, and the right model tier is the one the task needs, not always the most capable one.
- **Hooks help, CI required checks enforce — and provenance scales with risk.** A control on one workstation breaks when someone switches tools; a control on the shared server applies to every change, and the PR carries evidence in proportion to what the change can break.
- **Independent verification is workflow, not a tool feature.** Tests generated in the same session as the implementation share its blind spots. The question is who wrote the tests against what, not which framework was used.
- **Supervised vs async changes how the work is reviewed, and skills and MCP set what an agent can do.** A human watching throughout is reviewed differently from a result that landed cold; a skill packages a procedure once, an MCP connection gives the agent something live to act on.
- **Source-backed answers, not fluent ones.** A useful repo answer cites files and lines, names what it could not verify, and flags conflicting evidence. A confident summary with no sources is a hypothesis, not a finding.

---

#### Structure (Per-topic context blocks)

##### Block 1 — Local Setup and Foundational Knowledge

For a non-engineer, the first thing to know is not how to write code — it is how the working environment is set up and what guardrails exist before any AI starts helping.

###### What a repo and an assistant are

Most AI-assisted engineering happens inside a *repository* (repo): a folder of code under version control, and the single source of truth for everything the team has built. Changes flow through it, history lives in it, and when something breaks the investigation starts there.

An *AI coding assistant* connects to the repo and helps engineers write, read, modify, and understand code. It reads project files before it starts — and what it reads, or doesn't, determines how useful its output is.

###### The rule file

Every AI coding assistant supports a way to give it persistent project instructions: what the project is, the conventions the team follows, what to avoid, and where to find more context. The names differ — `CLAUDE.md` in Claude Code, `.cursorrules` in Cursor, `copilot-instructions.md` in GitHub Copilot, `AGENTS.md` in some multi-agent setups — but the concept is one short, maintained file the AI reads automatically every session.

The practical implication is direct. A well-maintained rule file means the AI works with the project's real constraints. No rule file, or one not updated in months, means the AI is guessing from training data plus whatever the engineer pasted in — a quality and a security concern at once.

###### The three layers of context

AI tools do not hold all project knowledge in memory. Good teams organise it in three layers so every session stays fast and focused: *hot context* loads automatically, *warm context* loads when the task calls for it, and *cold context* loads on demand for history.

![The three context layers — hot (loaded every session), warm (loaded by task), and cold (loaded on demand) — with the staleness risk each carries.](diagrams/context-layers.svg)

| Layer | Loaded | Example | Staleness risk |
|---|---|---|---|
| Hot | Every session, automatically | Rule file (`CLAUDE.md`, `.cursorrules`) | Contradicts the actual repo |
| Warm | When relevant, by task | Architecture doc, stack reference | Drifts from current state |
| Cold | On demand, for history | ADR archive, incident notes | Accumulates obsolete records |

**Two things to notice.** First, *warm context does the most work* of the three — it carries the repo's real shape (the stack, the patterns, the architecture) without bloating every session, which is why a stale warm file is the failure mode teams discover weeks later. Second, *hot context is short by design* — a rule file that runs to several hundred lines turns contradictory, the AI has to guess which rule applies, and short-and-focused beats long-and-comprehensive every time.

**A common failure.** A team migrates its backend API from REST to GraphQL but never updates the warm context file, which still says REST. Three sprints later the AI is still generating REST clients for new integrations — every wrong output a human catch and a correction that a twenty-minute refresh of the stack document would have prevented.

###### Approved tools only

Use only tools your organisation has approved. Approved tools are configured to respect data boundaries, log access, and stay within the agreements your security and legal teams have made. Public chat tools without an enterprise contract are usually not approved — pasting code into them sends that code outside the organisation's control. If you are unsure whether a tool is approved, ask before using it on real work.

###### Read-only by default

When exploring a codebase to answer a question, prefer a read-only configuration. Many AI tools can be set to read files without being able to edit them, run shell commands, query live databases, or call external services. Start there, and escalate to actions only when your role and the environment require it.

---

##### Block 2 — Application Development and AI Assistance

The L3 engineering loop names what careful AI-assisted development looks like, in order. You do not need to memorise the steps — you need to recognise when one is missing.

###### The mini-cycle

```
requirement → plan / context → code → independent tests → review → evidence
```

1. **Requirement** — what the work should accomplish, written down before any AI is involved.
2. **Plan and context** — the engineer works out the approach and loads the relevant context files before asking the AI to write anything. A good prompt against thin context still produces thin output.
3. **Code** — the AI generates the implementation; the engineer stays involved, reviewing each step or the result depending on the mode.
4. **Independent tests** — written or generated in a separate session, against the requirement, not the implementation (Block 4 explains why).
5. **Review** — the implementation is challenged before it ships: what did the AI quietly change, and what did it assume that nobody verified?
6. **Evidence** — the change is packaged so the next person can understand what was built, why, and what was checked.

![The L3 engineering loop as six ordered steps: requirement, plan and context, code, independent tests, review, and evidence.](diagrams/engineering-loop.svg)

###### The bottleneck has moved

For most of software's history, writing code was the slow part, and AI has cut that cost sharply. The new slow part is reviewing AI output with judgement: does this match the requirement, did the AI invent an interface contract, are these tests genuinely independent, is this ready for another team to pick up?

The work is shifting from "AI writes code" toward "engineers define intent, supervise it, and review evidence." The cost of producing a working-*looking* result has dropped; the cost of *trusting* that result has not dropped with it.

###### Context matters more than prompting

*Prompt engineering* — crafting the right phrasing for a request — is a real skill, but not the durable one. A clever prompt does not constrain the AI to the team's architectural decisions, does not convey the project's conventions, and does not survive a tool change.

The durable practice is *context engineering*: deciding what the AI can access before it starts. The same holds when you ask the codebase a question yourself — the files you point the tool at largely set how good the answer is. A good prompt against bad context produces bad output; a reasonable prompt against well-structured context often produces something useful.

For your role, that changes the question to ask in a review. "Show me what context the AI had loaded" tells you more than "show me the prompt." A team with no maintained context is one where every session starts from training data plus whatever the engineer pasted in.

###### Plan before you build

The most reliable discipline is writing down what you want before asking the AI to build it — not a formal specification; a paragraph or a list is enough. What should this component do? Who uses it? What decisions should it support? What should it not do?

This matters for two reasons. The AI fills every gap in your brief with a plausible, usually-unverified guess, so a vague brief produces a confident-looking result built on a dozen silent decisions. And a written brief gives you something to check the output against — without it, the only question available is "does this look right?", and AI output almost always looks right on the surface.

Watch for the spec that emerged from the code: acceptance criteria written after seeing the AI's output describe what the code does, not what the team wanted, and tests written against them check the implementation, not the intent.

###### The model spectrum

Every major AI provider offers models at multiple price and capability points. The names differ by provider; the structure is consistent across all of them.

| Tier | Characteristics | When to use |
|---|---|---|
| Fast / light | Low cost, quick response, handles routine tasks well | Drafting, formatting, simple lookups, first-pass generation |
| Mid-range | Balanced cost and capability, covers most daily engineering work | Feature implementation, code review, explanation, refactoring |
| Capable | Higher cost, stronger reasoning, slower response | Architectural decisions, complex debugging, novel or ambiguous problems |

In Claude Code these tiers are Haiku, Sonnet, and Opus. GitHub Copilot changes and partly abstracts the underlying models over time; in Cursor the engineer selects a provider model per task. The specific names change; the tiered structure does not.

**Two things to notice.** First, *the right model for a task is not always the most capable one* — generating boilerplate on a capable model spends money without improving the result, while a high-risk refactor that hides removed error-handling is exactly where the stronger reasoning earns its cost. Second, *comparing outputs across tiers forces you to define "good" before you see the results* — generate the same output at two or three capability levels, judge them against what you actually need, and the cheaper model is often already enough.

---

##### Block 3 — Code Modification and Insights

###### How changes move through a codebase

A *commit* is a saved snapshot of a change, with a message describing what changed and why. A *branch* is a separate line of work that does not affect the main codebase until it is reviewed and approved for merge. A *pull request* (PR) is the proposal to merge a branch: it shows what changed, carries the review conversation, and links to the automated checks that ran.

For non-engineers, the PR is the primary audit surface — where the evidence of an AI-assisted change lives, or fails to.

###### Hooks and CI: where controls actually run

AI tools can run local guardrails called *hooks* — scripts that fire automatically at points in a session, to block a dangerous shell command before it executes, say, or format a file after the AI edits it. Hooks run on the engineer's workstation.

*CI required checks* are different: they run on a shared server, and every pull request triggers them regardless of which AI tool, which workstation, or which local hooks produced the change. They are the enforced gate, not the convenience layer.

So when a process document says "our hooks prevent dangerous patterns," the question is: "Are those patterns also blocked by a server-side check?" If yes, the team has enforcement. If no, it has a layer that silently breaks the moment someone switches tools, upgrades their environment, or works from a different machine. You do not need to read code to apply this — it is a question about where the control lives, not how it is written.

![Hooks run on the engineer's workstation and break when the tool changes; CI required checks run on the shared server and apply to every change regardless of tool.](diagrams/hooks-vs-ci-controls.svg)

###### Interpreting CI output

You do not need to fix a failing CI check to read one. The categories to recognise:

- *Failing tests* — the code does not do what was expected.
- *Linting / style* — the code violates the team's formatting or quality conventions.
- *Security scan* — a known vulnerability pattern was detected.
- *Secret scanner* — a credential or API key appears to have been committed.

When CI blocks a PR, the question is not "when will this be fixed?" but "what does the failure tell us?" A security-scan finding on an AI-assisted change deserves more attention than a formatting warning. Both block merge; only one requires investigation.

###### What a PR should carry

AI assistance needs more explicit documentation than purely human-authored work, because the AI's reasoning, context, and decisions do not land in the commit history on their own. At minimum, an AI-assisted PR should answer:

- What context did the AI have? Which rule file, which reference documents?
- What was the requirement it worked against?
- How were the tests produced — in the same session as the code, or separately?
- Where did the engineer override the AI or apply independent judgement?
- What is incomplete, uncertain, or not verified?

The depth scales with risk. *Provenance proportional to risk* is the discipline: match the evidence you ask for to what the change can break.

| Change risk | Examples | Evidence to expect |
|---|---|---|
| Low | Renamed variable, comment fix, formatting | None beyond the normal PR; do not demand a package. |
| Medium | New API endpoint, refactored function | A note on the context the AI had and what was verified. |
| High / high blast radius | Authentication, billing, data migration | Full provenance block plus independent review before merge. |

**A failure pattern.** An engineer ships a feature with an async AI agent: clean PR, passing tests, a summary that says "AI assisted with implementation." Two months later a security engineer finds an unsafe pattern in an input-validation path and needs to know whether it was copied from existing code or introduced by the AI. With no provenance note and no record of the AI's context, the investigation takes a week — a two-paragraph note on the original PR would have answered it in five minutes.

###### Your part in an AI-assisted change

You do not write the code, but you shape its quality at three points. Each is a question you can ask without reading a line of the implementation.

**What to hand the engineer before they build.** A written requirement (one paragraph or a list), not a vague brief; the relevant context (the rule-file name, any architecture or stack reference); the acceptance criteria; and the approval gate — who reviews the PR. Clear inputs produce clearer evidence; a vague brief produces confident-looking wrong output.

**What to read back in the pull request.** Does the description name which context the AI had? Can you trace the change back to the requirement? Were the tests written in a fresh session or alongside the code? Did the engineer name what they changed by hand? Does the description say "done", or does it name what is still uncertain?

**When to escalate to Engineering.** Review the PR yourself if you can answer those questions and the CI checks pass. Pull in an engineer when the context is missing, the tests are not independent, or the change touches authentication, billing, or data access without detailed evidence.

---

##### Block 4 — Simple Modernization with AI

When you ask AI to modernise code, the hard part is not the rewrite — it is confirming the code still does what it did before. AI is fast at refactoring and modernising existing code, and that speed creates a specific risk: it rewrites what it can see and quietly removes what it judges unnecessary, including behaviour the team depends on. Catching that is what independent tests are for.

###### Why independent tests matter

A test has to be independent from the thing it tests. When one AI writes both the implementation and the tests in a single session, the tests encode the same assumptions the implementation made — they pass not because the code is correct but because they check what the code happens to do.

Imagine asking one person to write a crossword puzzle and then immediately solve it. They will not use the puzzle to check their reasoning — they will use their reasoning to solve the puzzle, and succeed because they already know the answers. The puzzle tests nothing.

Independent verification breaks the loop: tests are written or generated in a separate session, against the requirement, not against the code. A test built from acceptance criteria fails when the implementation does not meet them, even when the implementation is internally consistent.

![Why test independence matters: a single session writing both code and tests shares blind spots, while tests written from the requirement in a separate session fail when the code misses the spec.](diagrams/independent-verification.svg)

Here is the trap in practice. An AI writes a payment-validation function and its tests in one session. The implementation has a bug: it accepts negative amounts. The test suite passes anyway, because the AI tested "a positive amount creates a payment" and never "a negative amount is rejected." The function looks ready. Two weeks later a refund flow passes through −$100 and the bug surfaces in production. A fresh-session test — one that started from "what should happen when the amount is negative?" instead of from the code — would have caught it on day one.

You do not need to read the tests to apply this. The question is: were these tests written from the requirement in a fresh context, or generated alongside the implementation?

###### Four review lenses

When reading any AI-assisted change — a PR description, a QA handoff, a release note, a status update — four questions help you spot weak evidence. None of them needs code literacy.

| Lens | What to watch for | What the AI did wrong |
|---|---|---|
| **Behaviour preservation** | Tests deleted or weakened, error handling removed, interfaces changed where the spec did not ask | "Simplified" adjacent code that looked unnecessary, removing behaviour the team relied on |
| **Hidden assumptions** | Hardcoded values that should be configurable, response shapes never validated, silent defaults, error handling for cases nobody specified | Filled gaps with plausible guesses that nobody verified |
| **Drift from spec or architecture** | Technology choices against a recorded decision, patterns against team conventions, scope beyond the original ticket | Solved an adjacent problem it noticed because it looked related |
| **Confirmation without evidence** | "All acceptance criteria met" or "tests cover all edge cases" with nothing specific to point at | Wrote a summary describing its own implementation as good |

The check behind the last lens is the most mechanical: can you trace every claim to a specific artefact? If not, the summary is decorative.

###### Which lens your role leans on

The four lenses apply across roles, but your role shapes which one you reach for first. None of these questions requires reading code — they are questions about process and evidence, and every role on the team can ask them.

| Role | Question to ask |
|---|---|
| PROD/BA | "Was there a written requirement? Where in the change can I trace it?" |
| Designer | "Were the UX constraints from the prototype respected? Which frontend framework does this assume?" |
| QA | "Were the tests written from the requirement in a fresh session, or alongside the implementation?" |
| Architect | "Does this contradict any documented architectural decision? Were those decisions in the AI's context?" |
| Security | "What tool access did the AI have? What does the change touch that is security-sensitive?" |
| Infrastructure | "What services does the change require? Are they in the CI environment?" |
| Data | "What schema or contract does the change depend on? Was that documented?" |
| Delivery / management | "Can the engineer point me at the evidence behind the status, or is the status the evidence?" |

You will not always be reading a pull request. The evidence may surface in a ticket update, a release note, a QA handoff, an architecture review, a chat summary, or a status report. The question is the same shape every time: what was checked, by whom, against what.

---

##### Block 5 — Working Without an IDE — Coding Agents

AI coding assistants started as IDE plugins. They have since grown into standalone agents: programs you run from a terminal or a chat interface that can read a repo, write code, run checks, and open pull requests without a human watching every step.

###### Supervised vs async

There are two fundamentally different modes, and they demand different kinds of review.

| Mode | Human watching? | Review focus |
|---|---|---|
| Supervised | Yes, throughout | Spot-check the result; engineer's judgement is on record |
| Async | No, until done | Reconstruct from evidence; trust depends entirely on what is documented |

In a *supervised* session the engineer watches each step, accepts or rejects each change, and redirects when the agent goes wrong — mistakes are caught early and the judgement is on record. In an *async* session the agent works in the background and the engineer returns to a finished result — a pull request, a draft, a file — that the reviewer must reconstruct from the evidence in the output.

The distinction matters more than the tool name, and most major AI coding tools support both modes. When you want to calibrate how closely to review a change, the first question is: was a human watching the work happen? Async produces more output per unit of engineer time — and more opaque output with it. The less the engineer watched, the more the PR has to carry: the context loaded, the requirement it worked against, the checks that ran, and the places where the agent made decisions the engineer did not review.

**A failure pattern.** A team uses an async agent to refactor a data-access layer. The agent finishes, the tests pass, the PR says "refactored per spec," and the reviewing engineer approves because the tests are green and the summary reads right. Three weeks later a database migration reveals that the agent silently removed a retry mechanism that handled transient connection failures — logic that was never in the requirement and never tested. A supervised workflow would have shown the engineer the moment the retry logic disappeared; an adversarial review of the async PR would have asked "what behaviour did this change that the requirement does not describe?" Either one catches the missing retry before merge.

###### Skills: packaging repeatable work

When you ask the AI the same kind of thing over and over, you can teach it the answer once. That packaged procedure is a *skill* — also called a custom command, slash command, or workflow depending on the tool. You invoke it by name and the agent runs the defined steps without you re-explaining them.

The concept is provider-agnostic. In Claude Code, skills are markdown files the agent reads when invoked; other tools use a custom instruction set, a saved workflow, or a named command — same pattern: define the procedure once, invoke it repeatedly.

For non-engineers, skills are a practical capability threshold. If you keep asking the AI to perform the same type of task — finding a certain category of problem in data, generating a specific type of report, running a standard review checklist — that task is a candidate for packaging: a few minutes to define it precisely, and the agent follows it on demand after that, without re-prompting.

Specificity is what makes a skill reliable. "Analyse this data for problems" is a prompt. "Check every numeric column for values outside the expected range, list each outlier with its row identifier and the expected bounds, and flag any column where more than 5% of values are outliers" is a skill candidate — repeatable, precise, and producing consistent output you can act on.

###### MCP: connecting agents to your systems

A skill tells the agent *what to do*; an MCP server gives it *something live to act on*. MCP — the Model Context Protocol — is a standard way to connect an AI tool to a real system, so it reads current data instead of a copy you pasted in. With the right connections an agent can read the actual codebase, query a development database, or pull a ticket straight from the tracker. It might read a Jira ticket through a tracker MCP and the relevant code through a codebase MCP, then propose a fix grounded in both — no copy-paste, every source current. For your role, MCP is why an async agent's answers can be trusted to reflect today's system rather than last month's snapshot — and, because it grants live access, why the approved-tool and read-only rules from Block 1 matter most exactly here.

![What a skill and an MCP server each give a coding agent: a skill packages the procedure to follow (what to do), while MCP connections supply live data from the codebase, development database, and ticket tracker (something to act on), producing a fix grounded in current sources.](diagrams/agent-skills-mcp.svg)

---

##### Block 6 — Talk to Your Code

> **Short on time?** This section runs ~15 minutes on its own. Read the safety frame and "the minimum prompt shape" in full — those carry the core moves — and skim the cross-role examples for the ones that match your role.

This is the practical capability every non-specialist takes away from the section. An approved AI tool reading your repo with the right access is like a colleague who finishes your sentences but can cite every word they are quoting — it answers grounded questions about a codebase for any role on the team. Two things make it safe now: the read-only configuration from Block 1, and the MCP connections from Block 5 that let the tool read current code rather than a stale paste. The prompt shape below is what makes the answer trustworthy.

Before the mechanics, the safety frame. Two of these rules you already met in Block 1 — they matter most here, where you are pointing a tool at real code:

- **Approved tools and read-only first.** Use only the tools your organisation has cleared, and start in a read-only configuration when you are exploring to learn (both covered in Block 1). Escalate to actions only when your role and the environment allow it.

> ⚠️ Never paste sensitive material into an unapproved tool. This includes secrets, credentials, API keys, production data, client-confidential code, and personally identifiable information. The fact that a tool answered usefully when you pasted something in does not mean it was safe to paste. Some of that material may have been retained, logged, or used in ways you cannot reverse.

- **Treat AI answers about a repo as fast investigation, not guaranteed truth.** An approved tool reading an up-to-date repo can often answer in under a minute where a meeting would have taken longer — real value. But it can also confidently describe code that no longer exists, conflate two similar components, miss a configuration that lives outside the repo, or give a clean answer when the real one is "it depends." Ask for sources, ask for confidence, and ask what was not verified. Absence of evidence — "I could not find this in the files I read" — is itself a useful finding.

**The minimum prompt shape for grounded repo questions** has four parts:

1. **Tell the tool where to look.** Name the specific files or folders to read instead of the whole repo — scoped context produces a scoped, checkable answer.
2. **Ask the question clearly.** The more specific the question, the more specific the answer. "What statuses can an Order have?" gets you further than "tell me about Orders."
3. **Ask for sources.** Request `file:line` references for every claim. Without sources, the tool is working from inference, and you cannot tell which parts to trust.
4. **Ask for honesty.** Request a "what I could not verify" or "where the evidence is weak" section, so the answer tells you its own limits.

![The four-part prompt shape for grounded repo questions: scope the files, ask specifically, request sources, and ask for honesty about what's unverified — producing an auditable answer.](diagrams/prompt-shape-repo-questions.svg)

Done this way, the answer becomes auditable: you can see which parts are well-grounded and which are guesses.

###### Cross-role examples

**"What statuses can an Order have, and which transitions are valid?"** (PROD/BA, designer, QA)

> Read the rule file, any warm context files under `docs/context/`, and locate the `Order` entity in the codebase. List every status an `Order` can have, with the file and line where each is defined. List the valid status transitions, with the same source references. Mark your confidence per item. Flag any status or transition where the evidence is incomplete.

A useful answer is a table of statuses with file references, a transition list, and a note where the tool could not establish a transition rule from code. If the answer comes back with no file references, the tool is working from inference or training data — push back and ask for sources.

**"How do I run this repo locally?"** (anyone joining the project, designer evaluating a prototype, BA preparing a demo)

> Read the `README.md`, any `CONTRIBUTING.md`, and setup files such as `package.json`, `Makefile`, or `docker-compose.yml`. Walk me through running the project locally, step by step, with the exact commands. List required services (databases, queues, caches) and how they are started. Flag anywhere setup might fail and what the symptom would look like. State your confidence and what you could not verify.

The tool may catch a stale README, or may not. Treat the answer as a draft to validate, not a guaranteed runbook.

**"What is the frontend stack?"** (designer, PM)

> Read `package.json`, any frontend `README`, and `docs/context/stack.md` if it exists. Tell me the frontend framework and version, the styling system, the state-management approach, the UI component library if any, and any major dependencies under active migration. Quote the relevant lines from `package.json` for each.

**"What database does this project expect, and does it need other services?"** (infrastructure, security, PM)

> Read `docker-compose.yml`, any environment file templates, and the top-level config. List every external service the application talks to: database (with version), caches, queues, search indexes, third-party APIs. For each, name where the dependency is declared and whether it is required or optional. Flag anything where the source files disagree.

This question often surfaces useful surprises: a service declared in one config file but absent from another, or referenced in code but in neither, is the kind of mismatch that derails an onboarding or a deployment.

**"What is the high-level architecture?"** (architect, security, PM, new joiner)

> Read the architecture document if it exists, any recorded decisions archive, and the top-level `README.md`. Describe the high-level architecture: main components, how they communicate, key external boundaries. List any open architectural decisions and any that have been superseded. State what you could not verify.

**"Where is this business rule defined?"** (PROD/BA tracking down a behaviour)

> Find every place the rule "[describe the rule]" is implemented or referenced in this codebase. Give me file and line references. If the rule is split across multiple files, describe how it is composed. Flag any place where the implementation seems to disagree with the rule as I described it.

A grounded answer here is often more useful than asking the engineer who shipped the feature months ago, because the codebase is the source of truth. It can also catch divergence: two implementations of the same rule that contradict each other is itself a finding to bring back to Engineering.

###### Reading the answers critically

A useful AI answer about a repo has three signals:

- **Sources.** Specific `file:line` or `file` references for every claim.
- **Honest gaps.** A section that names what the tool could not establish from the files it read.
- **Conflicting evidence flagged, not smoothed over.** When two files disagree about the same fact, you want to know.

When an answer has none of these — confident summary, no sources, no gaps — treat it as a working hypothesis to validate, not a finding to act on.

---

#### Anti-Patterns

**No rule file, or a stale one.** *Wrongdoing:* the team does not maintain a rule file, or has not updated it in months. *Cost:* the AI defaults to training data plus whatever the engineer pasted in, so every session starts from zero and results vary by who prompted and what they remembered — a missing context investment, not an AI limitation. *Done right:* update the rule file whenever a convention changes, and keep it short by design so contradictions stay visible.

**Vague brief, confident output.** *Wrongdoing:* asking the AI to "build a dashboard for the sales team" without saying what decisions it should support, what data it uses, or what good looks like. *Cost:* a plausible-looking result that may answer a question nobody asked, with the vagueness invisible in the output. *Done right:* a one-paragraph brief written first, so there is something concrete to check the output against.

**Tests generated alongside the implementation.** *Wrongdoing:* the implementation and the tests share one session, one context, and one set of assumptions. *Cost:* the tests describe what the code does, not whether it does what was needed. *Done right:* tests written in a separate session from the requirement, so they fail when the code misses the spec.

**Async PRs approved because "the checks are green."** *Wrongdoing:* approving an unsupervised change on a passing CI run alone. *Cost:* green CI confirms the automated gates passed — not behaviour preservation, spec compliance, or hidden assumptions. *Done right:* an adversarial review before merge, by a human or by an AI working from independent context.

**One AI session generates everything.** *Wrongdoing:* spec, code, tests, and review all produced in sequence in the same session. *Cost:* every step shares the same context and the same blind spots. *Done right:* break the single-thread dependency — that is exactly why each step of the engineering loop exists.

**Treating an AI summary as proof of correctness.** *Wrongdoing:* accepting "all acceptance criteria met" as evidence. *Cost:* the AI that wrote the implementation can also describe it as good, and a confident summary with no file references and no named gaps is the default output, not a finding. *Done right:* trace every claim to a specific artefact, or treat the summary as decorative.

**"Our hooks prevent X" without a server-side fallback.** *Wrongdoing:* relying on a workstation hook to enforce something that matters. *Cost:* hook behaviour depends on the tool version and the machine, so a pattern blocked on one laptop is unblocked on the CI server. *Done right:* if the pattern matters, enforce it with a server-side required check.

**Pasting sensitive material into unapproved tools to "quickly check something."** *Wrongdoing:* sending secrets, client code, or production data into a tool outside the approved set. *Cost:* the helpful answer is no evidence the paste was safe, and once the boundary is crossed it cannot be uncrossed. *Done right:* keep to approved tools as a hard boundary.

**Demanding full provenance on every trivial change.** *Wrongdoing:* requiring a full evidence package on a variable rename or a comment fix. *Cost:* over-documenting trivial changes trains the team to treat provenance as bureaucracy — and then skip it on the changes that matter. *Done right:* provenance proportional to risk.

---

#### Outcomes

By the end of Wide Theory, the non-specialist can:

- **Explain** what a rule file is, why it matters, and what happens when one is absent or stale.
- **Describe** the three context layers — hot, warm, cold — and the staleness risk of each.
- **State** why writing a brief before asking the AI to build anything produces better, more auditable output.
- **Identify** the model tier appropriate for a given type of task, and explain why comparing outputs across tiers is a useful evaluation technique.
- **Define** what a skill is, describe one scenario where packaging a repeatable task as a skill would save time, and explain in plain terms what an MCP connection lets an agent do.
- **Distinguish** a hook (workstation convenience) from a CI required check (server-side enforcement), without needing to read either one.
- **Apply** the four cross-role review lenses — behaviour preservation, hidden assumptions, drift from spec or architecture, confirmation without evidence — when reading an AI-assisted change, ticket update, QA handoff, or status report.
- **Explain** in plain language why verification must be independent from generation: the tests need to come from the requirement, not from the same session that wrote the code.
- **Contrast** supervised and async AI workflows, and ask the right first question — was a human watching — when calibrating how closely to review a change.
- **Ask** safe, source-backed repo questions using approved AI tools, and recognise a useful answer (sources, honest gaps, conflicting evidence flagged) from a decorative one (confident summary, no references).
- **Apply** safety rules for repo self-service: approved tools only, read-only first, no sensitive material into unapproved tools, AI answers treated as fast investigation rather than guaranteed truth.
- **Match** provenance depth to change risk, without demanding a full evidence package on every small fix or accepting "AI assisted" as documentation on a major change.

![Wide Theory recap card: the one principle — AI-assisted work is trustworthy only if someone outside the author's head can reconstruct what was checked, by whom, against what — above the seven key messages rendered as numbered takeaways.](diagrams/wide-theory-recap.svg)
