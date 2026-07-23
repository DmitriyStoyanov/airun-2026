### 1.1 — Wide Theory

---

#### Why This Matters for You

Two engineers use about the same amount of AI for the same task. Both produce working code. Only one leaves evidence that another person can follow.

**The shortcut.** An engineer gives AI a vague request. The tests turn green, so the engineer opens a pull request. The description says, "AI helped write this."

The request is missing. The AI's context is missing. The test origin and human changes are missing. Two weeks later, a problem appears. The team cannot reconstruct how it entered the code.

**The workflow.** Another engineer begins with the requirement and project context. AI drafts the implementation. A separate session writes tests from the requirement.

The engineer checks the result against the spec. She records manual changes and open gaps. The pull request gives QA, Security, Infrastructure, and future engineers a trail they can audit.

The difference becomes visible across five dimensions:

| Dimension | The shortcut | The workflow |
|---|---|---|
| **Context before code** | A vague request and whatever the engineer pasted. | The rule file, architecture decisions, and acceptance criteria are loaded and recorded. |
| **Where tests come from** | The same session writes code and tests. Both share its assumptions. | A separate session writes tests from the requirement. |
| **What the PR carries** | "AI helped write this." The evidence trail ends there. | Context, requirement, test origin, human overrides, and open gaps. |
| **What review asks** | "Are the tests green?" | "What was checked, by whom, against what?" |
| **Cost when it breaks** | The team spends days reconstructing the change. | The PR evidence narrows the investigation within minutes. |

![The shortcut and the workflow compared across context, test origin, PR evidence, review, and investigation cost.](diagrams/shortcut-vs-workflow.svg)

Your role may stay outside production code. Your team will still ship code that AI helped produce. You may schedule, sell, secure, deploy, test, or design around it.

This Wide Theory gives you the vocabulary and questions to act without taking an engineer's word for everything. You can challenge thin evidence before it becomes a delivery promise or production risk.

It also gives you a capability many non-engineers leave unused: asking the codebase grounded questions through an approved AI tool. The repository stops being a black box reserved for Engineering.

That changes everyday handoffs. QA can trace a test to its requirement. Security can inspect how a sensitive path was produced. Delivery can separate reported progress from verified progress.

Repository self-service removes another delay. A PM can inspect status rules. A designer can confirm the frontend stack. Infrastructure can locate service dependencies.

Instead of waiting for someone to answer, "What statuses can an order have?", you can begin the investigation yourself. A useful answer cites its sources and exposes its gaps. Block 6 teaches that move safely.

---

#### Goal

Learn to recognise reliable AI-assisted engineering. Ask for missing evidence. Use approved tools to investigate a codebase without becoming its engineer.

---

#### Time

~60 min: ~45 min for the core theory and ~15 min for Block 6 practice.

---

#### Audience

This path is for consultants, PMs/BAs, designers, architects, QA, data, infrastructure, security, delivery, and management.

Engineers can use it as a refresher. Engineering depth lives in Deep Theory.

---

#### Prerequisites

Complete Onboarding, Fundamentals, Consulting & SME, Product Management & BA, Design & Experience, and Architecture.

Keep these upstream materials available:

- opportunity brief from Consulting & SME;
- **Spec Package** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#spec-package`);
- prototype, `CONTEXT.md`, and `SPEC.md` from Design & Experience;
- **Architecture Context Pack** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#context-pack`) with ADRs and enforceable NFRs.

These materials define intent and constraints. Engineering turns them into code and evidence.

---

#### Must Cover

> **AI-assisted work is trustworthy only when someone else can reconstruct what was checked, by whom, and against what.**

The path starts with shared language. It then follows an AI-assisted change from setup to source-backed investigation.

- **Shared vocabulary** — PR, repo, spec, CI, ADR, context, rule file, model tier, and provenance.
- **Local setup and guardrails** — repository, rule file, context layers, approved tools, and read-only access (Block 1).
- **AI-assisted development** — the mini-cycle, context before prompting, planning before building, and model tiers (Block 2).
- **How a change moves and where controls run** — commits, branches, PRs, hooks, CI, and risk-based provenance (Block 3).
- **Independent verification** — fresh-session tests and four review lenses for any role (Block 4).
- **Coding agents** — supervised and async work, Agent Skills, and MCP connections (Block 5).
- **Talk to your code** — safe, grounded repository questions with source-backed answers (Block 6).

The blocks use the terms below repeatedly. Learn their plain meaning before following the workflow.

| Term | Plain meaning |
|---|---|
| **PR** (pull request) | A proposal to merge a branch. Reviewers and automated checks act here. |
| **repo** (repository) | Code and related files under version control, usually in GitHub or GitLab. |
| **spec** (specification) | The written requirement and acceptance criteria that implementation must satisfy. |
| **CI / CI/CD** | Shared-server checks that run for repository changes. CI means Continuous Integration. |
| **ADR** | An **Architecture Decision Record** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#adr-architecture-decision-record`). It records one architectural choice and its reasoning. |
| **context** | Files, instructions, and references an AI tool can read for the task. |
| **rule file** | Persistent repository instructions for an AI tool, such as `CLAUDE.md` or `AGENTS.md`. |
| **hot / warm / cold context** | Three engineering context layers: always loaded, task-loaded, and loaded for history. |
| **model tier** | A model category based on speed, cost, and capability. |
| **supervised / async agent** | A human watches supervised work. An async agent returns completed work for later review. |
| **Agent Skill** | A reusable procedure packaged for an agent. See **Agent Skill** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#agent-skill`). |
| **MCP** | **Model Context Protocol** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#mcp-model-context-protocol`). It connects AI tools to live capabilities and data. |
| **provenance** | Evidence showing the work's sources, context, checks, and human decisions. |
| **L2 / L3** | L2 uses AI for personal productivity. L3 makes AI work auditable by other roles. |

---

#### Key Messages / Ideas

Seven messages connect the theory. Each answers one review question you can use outside Engineering.

1. **Trustworthy AI work is reconstructable.** Ask what was checked, by whom, and against what.
2. **Context is infrastructure.** Ask what the AI could read before it started.
3. **Plan before building and match the model to the task.** Ask which written intent guided the output. Check whether the model tier fits the task's risk, cost, and complexity.
4. **Hooks help; CI enforces; provenance scales with risk.** Ask whether important controls block every shared-server change. Match the evidence to the change's blast radius.
5. **Verification needs independent context.** Ask whether tests came from the requirement or the implementation session.
6. **Agent mode changes review depth; Skills and MCP shape capability.** Ask whether a human watched the work. Check which procedure and live access the agent used.
7. **Grounded answers cite sources.** Ask for files, lines, conflicts, confidence, and unverified gaps.

---

#### Structure (Per-topic context blocks)

##### Block 1 — Local Setup and Foundational Knowledge

Reliable output starts before the first prompt. The repository, rule file, context layers, and access controls shape what the AI can do safely.

###### The repository and the assistant

A *repository* stores code and related files under version control. Its history shows how the code changed. Engineering investigations often begin there.

An *AI coding assistant* can read, explain, edit, and test repository code. Its answer depends on the files and instructions it can access.

Reliable output also needs a current, relevant, and approved source.

###### The rule file

A *rule file* gives an AI tool persistent project instructions. It names the project, conventions, boundaries, and paths to deeper context.

Common names include:

- `CLAUDE.md` for Claude Code;
- `.cursorrules` or project rules for Cursor;
- `.github/copilot-instructions.md` for GitHub Copilot;
- `AGENTS.md` for several agent tools.

The filename varies. The job stays the same: give each session a short, maintained starting point.

A current rule file grounds the AI in project reality. A stale file sends the AI toward old patterns. A missing file makes each session depend on pasted context and model training.

Use the rule file as a project index. Point to deeper sources when the task needs them. This keeps the always-loaded layer focused and reduces conflicting instructions.

Maintenance matters as much as creation. Update the file when a convention, toolchain, or system boundary changes. A named owner and review trigger make that update more reliable than memory.

###### The three context layers

AI tools have limited context windows. Engineering therefore loads project knowledge in layers.

A **context layer** is a group of information loaded at a defined moment. See **Context Layer** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#context-layer`).

![Hot context loads every session, warm context loads by task, and cold context loads for history. Each layer has a different staleness risk.](diagrams/context-layers.svg)

| Layer | Loaded | Example | Failure when stale |
|---|---|---|---|
| **Hot** | Every session | Rule file | Contradictory instructions steer every task. |
| **Warm** | When relevant | Architecture or stack reference | New work follows an old system shape. |
| **Cold** | On demand | ADR archive or incident notes | Superseded history is mistaken for current policy. |

Warm context usually carries the repository's working shape. It does the most task-specific work. This also makes warm-context drift expensive.

Hot context should stay short. Hundreds of competing instructions force the AI to guess which rule applies.

A rule file with several hundred lines is a warning sign. Move task-specific detail into warm context and link to it.

Consider a team that migrates from REST to GraphQL. Its warm stack document still says REST. Three sprints later, AI keeps generating REST clients.

Every output needs human correction. A twenty-minute context refresh would have prevented that repeated cost.

The three layers solve different problems. Hot context gives every session a safe starting point. Warm context gives one task enough technical depth. Cold context preserves history without crowding current work.

Loading everything at once defeats the model. The session becomes slower, more expensive, and harder to direct. Load the smallest current set that can support the task.

###### Approved tools only

**Use approved tools for project work.** Approval should cover data handling, logging, access, retention, and contractual boundaries.

Public tools may sit outside those controls. Ask Security or your project owner when approval is uncertain.

Approval applies to both the tool and the connection. An approved assistant connected to an unapproved data source still crosses a boundary. Check which repositories, trackers, and databases the setup may access.

###### Read-only by default

Begin repository investigation with read-only access. The tool may read files, while edit, shell, database, and external-service actions stay disabled.

Escalate access only when the role, task, and environment require it. This keeps a learning question from becoming a system change.

Read-only is a starting posture. Source code can still contain confidential logic or embedded secrets. Use the same data-classification rules that apply to human access.

---

##### Block 2 — Application Development and AI Assistance

The environment provides safe context. The delivery loop then turns written intent into code, independent tests, review, and evidence.

###### The mini-cycle

The L3 engineering mini-cycle has six ordered steps:

```text
requirement → plan / context → code → independent tests → review → evidence
```

1. **Requirement** — write what the work must achieve before implementation starts.
2. **Plan and context** — choose an approach and load the relevant project sources.
3. **Code** — AI drafts the implementation while the engineer supervises or reviews.
4. **Independent tests** — a separate session writes tests from the requirement.
5. **Review** — challenge scope, assumptions, behaviour, security, and evidence.
6. **Evidence** — package the change so another role can audit it cold.

![The L3 engineering loop runs from requirement through plan, code, independent tests, review, and evidence.](diagrams/engineering-loop.svg)

Focus on spotting missing steps rather than memorising the loop. A gap early in the loop weakens every later claim.

###### The bottleneck moved

AI reduced the effort needed to produce working-looking code. Review effort remains.

The slow questions now require judgement:

- Does the implementation match the requirement?
- Did AI invent an interface contract?
- Are the tests genuinely independent?
- Can another team safely pick up the result?

The engineer's work shifts from typing toward intent, supervision, and evidence review. Generation became cheaper. Trust still has to be earned.

This shift changes planning conversations. A fast first draft can make a task look nearly complete. Review, integration, security, and evidence work may still remain.

Review the state of the evidence alongside the state of the code. "Generated" and "ready for merge" describe different workflow points.

###### Context matters more than prompting

*Prompt engineering* improves the wording of one request. *Context engineering* controls the sources and instructions available before the request.

A clever prompt cannot supply missing architecture decisions or current conventions. It also disappears when the team changes tools.

Maintained context survives across tasks and tools. A good prompt against stale context still produces stale output.

Context engineering also decides what stays outside the session. Irrelevant files create noise. Sensitive sources may exceed the tool's approved boundary. Historical records may conflict with current rules.

The engineer should be able to name the selected sources and explain why they fit the task. That explanation becomes part of the review trail.

For review, ask:

> What context did the AI have loaded?

That question reveals more than a polished prompt transcript.

###### Plan before building

Write a short brief before asking AI to build. A paragraph or focused list is enough for Wide-level review.

The brief should answer:

- What should this component do?
- Who uses it?
- Which decisions should it support?
- Which boundaries must it respect?
- What sits outside scope?

AI fills gaps with plausible guesses. Written intent makes those guesses visible and gives review a comparison point.

The plan adds another checkpoint. It turns the brief into an approach before code makes the approach expensive to change. Reviewers can challenge scope, dependencies, and architectural fit at this cheaper stage.

Watch for a spec that emerged from the code. Acceptance criteria written after implementation often describe current behaviour. They may fail to represent the original intent.

This creates a circular proof: the code defines the tests, then the tests confirm the code. The original business need disappears from the chain.

The terms connect in order. The requirement states the need. The spec makes that need implementable. Acceptance criteria define observable pass conditions.

###### The model spectrum

Model names change, but most providers offer several capability and cost tiers. The task should determine the tier.

| Tier | Characteristics | Typical use |
|---|---|---|
| **Fast / light** | Low cost and quick response | Formatting, lookups, boilerplate, first drafts |
| **Mid-range** | Balanced cost and capability | Feature work, explanation, review, refactoring |
| **Capable** | Higher cost and stronger reasoning | Complex debugging, architecture, novel ambiguity |

Claude Code commonly presents Haiku, Sonnet, and Opus families. GitHub Copilot may change or partly abstract its underlying models. Cursor lets engineers select provider models by task.

Names can change while the tiering idea survives.

The most capable model is not always the best choice. A stronger model adds little value to routine boilerplate.

A risky refactor deserves stronger reasoning. Compare the same output across two or three capability levels. Judge every result against the same pre-written quality criteria.

The cheaper tier may already satisfy the need.

The comparison only works when "good" is defined first. Otherwise the most polished answer wins, even when it misses the requirement.

Model choice also affects provenance. Record the tier or model when it materially changes cost, risk, or reproducibility. Routine drafting rarely needs a full model history.

---

##### Block 3 — Code Modification and Insights

The mini-cycle produces a change. Git and CI then make that change reviewable, enforceable, and traceable.

###### How a change moves

A *commit* is a saved snapshot with a message. A *branch* isolates a line of work from the main codebase.

A *pull request* proposes merging that branch. It shows the diff, carries review discussion, and links automated checks.

For a Wide learner, the PR is the main audit surface. This is where AI-assisted evidence either appears or goes missing.

The branch keeps unfinished work away from the main codebase. Commits divide that work into reviewable snapshots. The PR then connects those snapshots to discussion and controls.

These records answer different questions. Commits show how the implementation moved. The PR shows why the team accepted it.

###### Hooks and CI

A *hook* runs on an engineer's workstation. It can block a dangerous shell command or format an edited file.

A *CI required check* runs on a shared server. Every pull request triggers it, regardless of local tool or workstation.

The boundary is direct:

> **Hooks help locally. CI required checks enforce for the team.**

If a process says, "our hooks prevent dangerous patterns," ask one more question:

> Does a server-side required check block the same pattern?

A workstation control can disappear after a tool, version, machine, or environment change. A required check blocks merge for every contributor.

Hooks still have value. They provide fast feedback before the engineer pushes a change. Their speed improves flow, while CI supplies the shared enforcement floor.

Use both when the control benefits from early feedback and universal enforcement. Keep the server-side check authoritative when results disagree.

![Hooks run on one workstation. CI required checks run on the shared server and apply to every change.](diagrams/hooks-vs-ci-controls.svg)

###### Reading CI output

You can read a CI result without fixing its code. First identify the category and consequence.

| CI category | What it signals | Review response |
|---|---|---|
| **Failing tests** | Expected behaviour failed. | Identify the failed requirement or scenario. |
| **Lint or style** | Code breaks team conventions. | Fix before merge; usually low investigation risk. |
| **Security scan** | A vulnerability pattern appeared. | Investigate the affected path and exposure. |
| **Secret scanner** | A credential or key entered the repository. | Revoke the secret and remove it safely. |

Both security findings and formatting findings can block merge. Only one may require incident-level investigation. Read the signal before asking for a delivery date.

The check name starts the diagnosis. Open its detail, locate the failed step, and identify the affected surface. Ask Engineering or Security when the consequence remains unclear.

A green CI run has a narrow meaning. The configured checks passed for that commit. It cannot prove that those checks cover every requirement or hidden risk.

###### What an AI-assisted PR should carry

AI context and decisions stay outside commit history unless the engineer records them. The PR must carry enough evidence for the change's risk.

At minimum, ask:

- Which context and rule files did the AI use?
- Which requirement did it implement?
- Did tests come from the implementation session or a separate one?
- Where did the engineer override the AI?
- Which gaps remain incomplete, uncertain, or unverified?

The **PR provenance block** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#pr-provenance-block`) records this trail.

Evidence should grow with blast radius. This is *provenance proportional to risk*.

Blast radius means the damage a faulty change could cause. Authentication can expose accounts. Billing can charge incorrectly. Data migrations can alter many records at once.

Higher blast radius needs stronger reconstruction. Reviewers should see the original intent, AI context, independent checks, human decisions, and unresolved risk.

| Change risk | Example | Evidence to expect |
|---|---|---|
| **Low** | Variable rename, comment, formatting | Normal PR evidence is enough. |
| **Medium** | New endpoint or refactored function | Context used and verification performed. |
| **High** | Authentication, billing, data migration | Full provenance plus independent review before merge. |

A team once ships an async feature with passing tests. The PR only says, "AI assisted with implementation."

Two months later, Security finds unsafe input validation. The team needs to know whether AI introduced the pattern. Missing provenance stretches the investigation to one week.

A two-paragraph PR note would have answered the question in five minutes.

###### Your part in the change

A non-engineering role shapes quality before, during, and after implementation. You can act at three points without reading code.

**Before build:** hand Engineering written intent, acceptance criteria, relevant context, and the approval owner.

**During review:** trace the PR to the requirement. Check context, test independence, human overrides, and open uncertainty.

**At escalation:** involve Engineering when context is missing or tests share the implementation session. Escalate high-risk authentication, billing, and data changes when evidence is thin.

Your role still owns its part of the evidence. Product owns the requirement. Design owns experience constraints. Architecture owns recorded boundaries. Security owns its risk decision.

Engineering should link those inputs rather than silently reinterpret them. A missing upstream decision should return to its owner.

---

##### Block 4 — Simple Modernisation with AI

AI can modernise code quickly. The review must prove that required behaviour survived the rewrite.

###### Why independent tests matter

A test should begin from the requirement, independently from the implementation it checks.

When one session writes both code and tests, both share its assumptions. The tests may confirm the code's behaviour instead of the intended behaviour.

Imagine one person writing a crossword and then solving it immediately. They already know every answer. The puzzle cannot test their reasoning.

Independent verification breaks that loop. A separate session receives the requirement and public interface, while the implementation stays outside its context.

Separate sessions create structural independence. Correctness still needs review. The test session can misunderstand the requirement. The engineer must compare coverage with acceptance criteria and known edge cases.

The key advantage is different information. The test writer sees intent and public behaviour. Internal implementation choices stay outside its assumed truth.

![Tests from the implementation session share its blind spots. Tests from the requirement in a separate session can expose missed behaviour.](diagrams/independent-verification.svg)

Consider a payment-validation function. AI writes the function and tests together. The function accepts negative amounts.

The tests only check that a positive amount creates a payment. Everything passes. Two weeks later, a refund sends `−$100` through the faulty path.

A fresh-session test begins from the requirement. It asks what should happen when an amount is negative. That test catches the bug on day one.

The contrast is sharp. Same-session tests ask whether the implementation behaves consistently with itself. Independent tests ask whether it satisfies an external contract.

You can apply this boundary without reading the tests:

> **Independent tests come from the requirement in a fresh context, not from the session that wrote the implementation.**

###### Four review lenses

Independent tests cover one part of review. Four lenses help any role challenge the wider evidence.

| Lens | What to watch for | Failure caused by weak review |
|---|---|---|
| **Behaviour preservation** | Deleted tests, removed error handling, changed interfaces | AI removes behaviour the team still needs. |
| **Hidden assumptions** | Hardcoded values, silent defaults, unvalidated response shapes | Plausible guesses become undocumented system rules. |
| **Spec or architecture drift** | Scope growth, unapproved patterns, ADR conflicts | The change solves a different problem or breaks a recorded boundary. |
| **Confirmation without evidence** | "All criteria met" without an artefact reference | AI's self-description is accepted as proof. |

The last lens has a mechanical check: trace each claim to a specific artefact. An untraceable summary is decorative.

The lenses expose different failure classes. Behaviour review protects existing users. Assumption review finds invented rules. Drift review protects scope and architecture. Evidence review checks the claims themselves.

One pass cannot replace the others. A change may preserve behaviour while violating an ADR. It may follow the spec while relying on an unsafe silent default.

###### Which lens your role uses first

Every role can use all four lenses. Your responsibilities usually determine the first question.

| Role | First question |
|---|---|
| **PROD/BA** | Where is the written requirement, and how does the change trace to it? |
| **Design** | Which prototype and UX constraints shaped the implementation? |
| **QA** | Did tests start from the requirement in a fresh session? |
| **Architecture** | Does the change respect current ADRs and system boundaries? |
| **Security** | Which tools and data could the AI access? |
| **Infrastructure** | Which services and runtime assumptions does the change introduce? |
| **Data** | Which schema or contract does the change depend on? |
| **Delivery / management** | Which evidence supports the reported status? |

Evidence may appear in a PR, ticket, release note, QA handoff, architecture review, chat summary, or status report. The same question applies:

> What was checked, by whom, and against what?

Use the answer to choose the next action. Strong evidence can move the handoff forward. Thin evidence should trigger a focused request instead of a general demand for more documentation.

---

##### Block 5 — Working Without an IDE: Coding Agents

AI assistants now work beyond IDE plugins. *AI coding assistant* is the broad tool category. A *coding agent* can act through several steps toward an outcome.

Agents can read repositories, edit code, run checks, and open pull requests.

Their operating mode and access determine the review burden.

###### Supervised and async work

Two modes require different evidence:

| Mode | Human watching? | Review focus |
|---|---|---|
| **Supervised** | Yes, throughout | Confirm the result and recorded human judgement. |
| **Async** | Only after completion | Reconstruct the work from context, logs, checks, and output. |

In supervised work, the engineer redirects the agent while it acts. Errors can surface early.

In async work, the engineer receives a completed PR, draft, or file. Review begins cold. The output must therefore carry more evidence.

Tool names reveal little about this distinction. The same product may support an interactive terminal session and a background task. Review the operating mode, permissions, and evidence rather than the brand.

Ask first:

> Was a human watching the work happen?

The less the engineer watched, the more the PR must carry. Expect context, requirement, checks, agent decisions, and unreviewed areas.

Async work can increase throughput. It also moves judgement from the moment of action to the review of a finished result. That delay makes omissions harder to notice.

For high-blast-radius work, teams may keep execution supervised or add an explicit human gate. The mode should follow risk, reversibility, and observability.

A team uses an async agent to refactor a data-access layer. Tests pass, and the PR says, "refactored per spec."

Three weeks later, a migration exposes a removed retry mechanism. That mechanism handled transient connection failures. The requirement omitted this existing behaviour, so the generated tests missed it.

Supervision could have caught the deletion as it happened. An adversarial review could also ask which existing behaviour changed beyond the requirement.

###### Agent Skills package repeatable work

An **Agent Skill** packages a reusable procedure. The team defines the steps once and invokes them by name.

Different tools call this a skill, slash command, custom command, or workflow. The portable concept is a precise procedure with a repeatable output.

This is a practical capability threshold for non-engineers. If you keep asking for the same review, report, or data check, package the procedure once. A few careful minutes can replace repeated prompting across future tasks.

Skills suit work with a stable sequence and a checkable result. Examples include a review checklist, a data-quality report, or a standard repository investigation.

The value comes from consistency rather than novelty. Each invocation starts from the same steps, threshold, and output shape. That makes the result easier to compare and review.

The human still owns the procedure's boundaries. A packaged mistake repeats more consistently, so the team should version and review important skills.

"Analyse this data for problems" is a broad prompt. It leaves the meaning of "problem" open.

A stronger skill says:

> Check every numeric column against expected bounds. List each outlier with its row identifier. Flag any column where more than `5%` of values are outliers.

The second instruction defines scope, output, and a threshold. That shape makes repeated use more consistent.

The threshold also creates a reviewable decision. Another person can challenge `5%`, change it, or test whether the skill applied it correctly.

###### MCP connects agents to live systems

A Skill tells an agent *what procedure to follow*. MCP gives the tool live capabilities and data it may use.

An approved **MCP server** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#mcp-server`) can expose a codebase, development database, or ticket tracker.

For example, an agent may read a Jira ticket and the relevant code. It can then propose a grounded fix without manual copy-and-paste.

Live access improves freshness. Authority still depends on governance. A ticket may conflict with an accepted ADR. Code may lag behind an approved migration plan.

The agent should report those conflicts. The responsible human decides which source governs the task.

MCP access needs the Block 1 boundaries. Use approved connections, least privilege, and read-only access for investigation.

A boundary contract should define who may call the connection, which data it exposes, and which actions it permits. The MCP server transports the capability; governance controls its use.

![An Agent Skill packages a procedure. MCP connections expose current code, tickets, or development data for that procedure.](diagrams/agent-skills-mcp.svg)

---

##### Block 6 — Talk to Your Code

> **Short on time?** Spend 15 minutes here. Read the safety frame and prompt shape. Then choose one role example.

This block gives every non-specialist a practical capability. An approved AI tool can act like a fast project colleague who cites the evidence behind each answer.

You can inspect product rules, setup steps, technology choices, dependencies, and architecture without waiting for a general code walkthrough. You still validate the answer before acting on it.

Read-only access limits action. Current repository or MCP sources reduce stale-copy risk. The prompt shape makes the answer auditable.

###### Safety frame

Two boundaries matter most when the tool reads real project material.

- **Approved tools and read-only first.** Escalate permissions only for an authorised task.
- **Treat answers as fast investigation.** Validate source-backed findings before making high-impact decisions.

> ⚠️ **Never paste sensitive material into an unapproved tool.** This includes secrets, credentials, API keys, production data, client-confidential code, and personally identifiable information (PII).

Input safety depends on approved handling, regardless of answer quality. Data may be retained or logged beyond your control.

Even approved tools can miss files, merge similar components, or overlook configuration outside the repository. Ask for sources, confidence, conflicts, and gaps.

An answer may arrive in under a minute and still be wrong. Speed reduces investigation time; sources establish whether the answer deserves trust.

The repository may describe only part of the running system. Deployment configuration, managed services, feature flags, and live data can sit elsewhere. A useful answer names those blind spots.

"I could not find this in the files I read" is a useful result. It exposes the boundary of the investigation.

###### The minimum prompt shape

A grounded repository question has four parts. Each part makes the answer easier to check.

1. **Scope the source.** Name the files or folders to inspect.
2. **Ask one specific question.** State the fact or relationship you need.
3. **Request sources.** Ask for `file:line` references for every claim.
4. **Request honest gaps.** Ask what remains unverified or conflicting.

![A grounded repository prompt scopes files, asks a specific question, requests sources, and asks for unverified gaps.](diagrams/prompt-shape-repo-questions.svg)

Done this way, the answer separates evidence from inference.

Keep the first attempt narrow. One entity, rule, service, or setup path is enough. A broad question encourages a broad summary that is difficult to verify.

Use this copy-ready template:

> Read only these sources: `[files or folders]`.
>
> Answer this question: `[one specific question]`.
>
> For every claim, cite the supporting `file:line`. Separate direct evidence from inference.
>
> Return the result as `[table, checklist, runbook, or short explanation]`.
>
> Add a final section named **Gaps and conflicts**. List missing evidence, conflicting sources, assumptions, and anything you could not verify.

###### Cross-role examples

The examples below share one structure. Each scopes sources, asks for evidence, and invites uncertainty.

**Order states and transitions** — PROD/BA, Design, QA

> Read the repository rule file, relevant files under `docs/context/`, and every definition or handler for the `Order` entity.
>
> List every status an `Order` can have. Then list every valid transition between statuses, including the condition or event that triggers it.
>
> Return two tables: **Statuses** and **Transitions**. Cite `file:line` evidence for every row. Mark confidence per item. Add **Gaps and conflicts** for incomplete, duplicated, or contradictory rules.

A useful answer contains a sourced status table and transition list. Missing references mean the answer still needs validation.

Check whether transitions live in one state machine or across several handlers. Conflicting paths may expose a real product or maintenance problem.

**Run the repository locally** — any new joiner, Design, BA

> Read `README.md`, `CONTRIBUTING.md`, `package.json`, `Makefile`, `docker-compose.yml`, and environment templates where present.
>
> Give me a step-by-step local setup runbook with exact commands in execution order. Include prerequisites, required environment variables, required services, database setup, and the command that starts the application.
>
> For each service, explain how it starts and how I can confirm it is ready. Flag likely failure points and their visible symptoms. Cite each instruction to `file:line` evidence. End with **Unverified steps**.

The answer is a draft runbook. Running the commands remains the verification step. It may also expose a stale README.

Record where the run fails. The failure can reveal a missing service, undocumented environment variable, or version mismatch.

**Identify the frontend stack** — Design, PM

> Read `package.json`, the frontend README, `docs/context/stack.md`, and relevant build configuration.
>
> Identify the frontend framework and version, language, build tool, styling system, state-management approach, routing approach, test framework, and UI component library.
>
> List major dependencies under active migration or replacement. Return a table with **Area**, **Technology**, **Version**, **Evidence**, and **Confidence**. Cite the relevant `file:line` for every row. Flag conflicting or missing version evidence.

**Identify external services** — Infrastructure, Security, PM

> Read compose files, environment templates, dependency manifests, and top-level configuration. Search for every external service the application expects.
>
> List databases, caches, queues, search indexes, object stores, identity providers, and third-party APIs. Include the declared version where available.
>
> Return a table with **Service**, **Purpose**, **Required or optional**, **Where configured**, **Local startup path**, and **Evidence**. Cite `file:line` for each dependency. Flag services referenced in code but missing from local setup, plus any files that disagree.

Conflicting configuration is itself a finding. It can explain failed onboarding and deployment.

Ask which source is authoritative before turning the list into an infrastructure plan. A declared service may be optional, retired, or environment-specific.

**Describe the high-level architecture** — Architecture, Security, PM

> Read the architecture document, ADR archive, top-level README, service manifests, and repository layout.
>
> Describe the system's main components, each component's responsibility, communication paths, data stores, and external boundaries. Distinguish direct evidence from inferred structure.
>
> Return a component table and a short request or event flow. List accepted, open, and superseded architectural decisions with source references. Cite `file:line` for every claim. End with **Unverified areas and conflicting evidence**.

**Locate a business rule** — PROD/BA

> Find every implementation, validation, configuration entry, test, and documentation reference for this rule: `[describe the rule]`.
>
> Explain where the rule begins, which components apply it, and how the pieces compose at runtime. Distinguish the stated business intent from the current implementation.
>
> Return a table with **Location**, **Role in the rule**, **Observed behaviour**, and **Evidence**. Cite `file:line` for every row. Flag duplicate implementations, missing tests, and any code that conflicts with the rule as described. Leave the final product decision to the responsible human.

Two contradictory implementations are useful evidence. Bring that finding back to Engineering for resolution.

Avoid asking the tool to choose which rule is correct. Product or Engineering owns that decision, depending on whether intent or implementation is unclear.

###### Read answers critically

A useful repository answer has three signals:

- **Sources** — file or `file:line` references support each claim.
- **Honest gaps** — the answer names what its sources could not establish.
- **Conflicts stay visible** — the tool reports disagreement instead of smoothing it over.

A fluent answer without these signals is a hypothesis. Validate it before acting.

Validation can stay lightweight. Open the cited lines, compare conflicting files, or ask the owning engineer one focused question. The tool reduces investigation time while accountable judgement stays human.

---

#### Anti-Patterns

These patterns break the evidence chain at different points. The cost column shows why each deserves review attention.

| Anti-pattern | Wrong signal | Cost | Done right |
|---|---|---|---|
| **Missing or stale rule file** | Each session relies on pasted context and memory. | Output drifts by engineer and tool. | Keep a short rule file current when conventions change. |
| **Vague brief, confident output** | A polished result appears before intent is written. | The team receives a plausible answer to the wrong question. | Write a focused brief before generation. |
| **Tests beside implementation** | Green tests appear to prove correctness. | Shared blind spots survive into production. | Generate tests from the requirement in a fresh session. |
| **Async PR approved on green CI** | Passing automation substitutes for review. | Removed behaviour and silent assumptions escape. | Review async work adversarially before merge. |
| **One session generates everything** | Spec, code, tests, and review agree perfectly. | One context shares every blind spot. | Separate intent, implementation, verification, and review contexts. |
| **AI summary treated as proof** | "All criteria met" appears without a source. | Self-description replaces evidence. | Trace claims to artefacts or label them hypotheses. |
| **Hooks used as enforcement** | One workstation blocks a risky pattern. | Other tools and machines bypass the control. | Add a server-side required check. |
| **Sensitive data sent to an unapproved tool** | A useful answer makes the shortcut feel safe. | Data crosses an uncontrolled boundary. | **Keep approved-tool use as a hard boundary.** |
| **Full provenance for trivial changes** | Every rename receives a large evidence pack. | Bureaucracy trains the team to ignore provenance. | Scale evidence to blast radius. |

---

#### Outcomes

By the end of Wide Theory, you can:

- explain the purpose and staleness risk of hot, warm, and cold context;
- recognise a current rule file and ask who maintains it;
- explain why written intent should precede implementation;
- choose a model tier based on task risk, cost, and complexity;
- distinguish an Agent Skill's procedure from MCP-provided capabilities and data;
- distinguish local hooks from server-side CI required checks;
- apply behaviour, assumptions, drift, and evidence review lenses;
- explain why independent tests begin from the requirement in a fresh session;
- calibrate review depth for supervised and async agent work;
- match PR provenance depth to the change's blast radius;
- ask safe, source-backed repository questions with approved read-only tools;
- recognise useful answers through sources, honest gaps, and visible conflicts;
- enforce the hard boundary against sensitive data in unapproved tools.

![Wide Theory recap: one reconstructability principle and seven messages covering context, plans, CI, independent tests, agent review, and grounded answers.](diagrams/wide-theory-recap.svg)
