### 1.1 — Wide Theory

---

#### Why This Matters for You

Two engineers use about the same amount of AI for the same task. Both produce working code. Only one leaves evidence another person can follow.

**The shortcut.** An engineer gives AI a vague request. Tests turn green, so the engineer opens a pull request (PR). Its description says, "AI helped write this." The request, context, test origin, and human changes are missing. When a problem appears, the team cannot reconstruct how it entered the code.

**The workflow.** Another engineer starts from the requirement and project context. AI drafts the implementation. A separate session writes tests from the requirement. The engineer checks the result against the specification (spec), records manual changes, and names open gaps. The PR gives every downstream role an evidence trail.

The difference becomes visible across five dimensions:

| Dimension | The shortcut | The workflow |
|---|---|---|
| **Context before code** | A vague request and whatever the engineer pasted. | The rule file, architecture decisions, and acceptance criteria are loaded and recorded. |
| **Where tests come from** | The same session writes code and tests. Both share its assumptions. | A separate session writes tests from the requirement. |
| **What the PR carries** | "AI helped write this." The evidence trail ends there. | Context, requirement, test origin, human overrides, and open gaps. |
| **What review asks** | "Are the tests green?" | "What was checked, by whom, against what?" |
| **Cost when it breaks** | The team spends days reconstructing the change. | The PR evidence narrows the investigation within minutes. |

![The shortcut and the workflow compared across context, test origin, PR evidence, review, and investigation cost.](diagrams/shortcut-vs-workflow.svg)

Your role may stay outside production code. You may still schedule, sell, secure, deploy, test, or design around code that AI helped produce.

This Wide Theory gives you two practical moves. First, challenge thin engineering evidence before it becomes a delivery promise or production risk. Second, ask the codebase grounded questions through an approved tool instead of treating the repository as a black box.

QA can trace a test to its requirement. Security can inspect how a sensitive path was produced. A PM can inspect order-status rules. Infrastructure can locate service dependencies. In each case, a useful answer cites its sources and exposes its gaps.

---

#### Goal

After this Wide Theory, you can recognise reliable AI-assisted engineering, ask for missing evidence, and investigate a codebase safely without becoming its engineer.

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
- **Architecture Context Pack** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#context-pack`) with **Architecture Decision Records** (ADRs; course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#adr-architecture-decision-record`) and enforceable non-functional requirements (NFRs).

These materials define intent and constraints. Engineering turns them into code and evidence.

---

#### Must Cover

> **AI-assisted work is trustworthy only when someone else can reconstruct what was checked, by whom, and against what.**

The six blocks follow one AI-assisted change from safe setup to source-backed investigation.

- **Local setup and guardrails** — repository, rule file, context layers, approved tools, and read-only access.
- **AI-assisted development** — the mini-cycle, context before prompting, planning before building, and model tiers.
- **How a change moves and where controls run** — commits, branches, PRs, hooks, Continuous Integration (CI), and risk-based provenance.
- **Independent verification** — fresh-session tests and four review lenses for any role.
- **Coding agents** — supervised and async work, reusable procedures, governed live access, and human gates.
- **Talk to your code** — safe, grounded repository questions with source-backed answers.

Here, **provenance** means evidence showing the work's sources, context, checks, and human decisions.

---

#### Key Messages / Ideas

Six messages connect the theory. Each gives you one review move outside Engineering.

1. **Trustworthy AI work is reconstructable.** Ask what was checked, by whom, and against what.
2. **Context, written intent, and model choice shape the result before code exists.** Ask what the AI could read, which plan guided it, and whether the model tier fits the task.
3. **Hooks help; CI enforces; provenance scales with risk.** Ask which controls block every shared-server change and whether the evidence matches the blast radius.
4. **Verification needs independent context.** Ask whether tests came from the requirement or from the implementation session.
5. **Agent mode changes review depth; procedure and access shape capability.** Ask who watched the work, which reusable procedure ran, and which live systems the agent could reach.
6. **Grounded repository answers cite sources and expose gaps.** Ask for files, lines, conflicts, confidence, and unverified areas.

---

#### Structure (Per-topic context blocks)

Each block starts with the working model. It then names the evidence, failure signal, ownership boundary, and handoff.

##### Block 1 — Local Setup and Foundational Knowledge

Reliable output starts before the first prompt. The repository, rule file, context layers, and access controls shape what the AI can do safely.

###### The repository and the assistant

A **repository** stores code and related files under version control. Its history shows how the code changed. An AI coding assistant can read, explain, edit, and test that material, but its answer depends on the sources and instructions it can access.

###### The rule file

A *rule file* gives an AI tool persistent project instructions. It names the project, conventions, boundaries, and paths to deeper context.

Common names include:

- `CLAUDE.md` for Claude Code;
- `.cursorrules` or project rules for Cursor;
- `.github/copilot-instructions.md` for GitHub Copilot;
- `AGENTS.md` for several agent tools.

The filename varies. The job stays the same: give each session a short, maintained starting point. Use the rule file as an index and point to deeper sources for task-specific detail.

A stale rule file sends every session toward old patterns. Name an owner and a review trigger for changes to conventions, toolchains, or system boundaries.

###### The three context layers

AI tools have limited context windows. Engineering therefore loads project knowledge in layers.

A **context layer** is a group of information loaded at a defined moment. See **Context Layer** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#context-layer`).

![Hot context loads every session, warm context loads by task, and cold context loads for history. Each layer has a different staleness risk.](diagrams/context-layers.svg)

| Layer | Loaded | Example | Failure when stale |
|---|---|---|---|
| **Hot** | Every session | Rule file | Contradictory instructions steer every task. |
| **Warm** | When relevant | Architecture or stack reference | New work follows an old system shape. |
| **Cold** | On demand | ADR archive or incident notes | Superseded history is mistaken for current policy. |

Hot context gives every session a safe starting point. Warm context supplies task-specific depth. Cold context preserves history without crowding current work.

Warm-context drift is especially expensive. If a stack document still says REST after a GraphQL migration, AI will keep generating the wrong client pattern until someone corrects the source.

Keep hot context short and load the smallest current set that supports the task. Loading everything adds noise, cost, and conflicting instructions.

###### Approved tools only

**Use approved tools for project work.** Approval covers data handling, logging, access, retention, and contractual boundaries. It applies to both the assistant and each repository, tracker, database, or Model Context Protocol connection it can reach.

Ask Security or the project owner when approval is unclear.

###### Read-only by default

Begin repository investigation with read-only access. Keep edit, shell, database, and external-service actions disabled until an authorised task needs them.

Read-only limits action, not exposure. Source code can still contain confidential logic or embedded secrets, so normal data-classification rules still apply.

> 📎 **Architecture and Security → Engineering:** Keep rule files, ADRs, access boundaries, and approved connections current before an AI session starts.

---

##### Block 2 — Application Development and AI Assistance

The environment provides safe context. The delivery loop then turns written intent into code, independent tests, review, and evidence.

| Level | Engineering operating model | Evidence boundary |
|---|---|---|
| **L1 — At Risk** | Work is mostly manual and context stays with individuals. | Another role reconstructs the change through meetings and memory. |
| **L2 — Baseline** | Individuals use AI to draft code, tests, or explanations. | Evidence may exist, but it remains person-bound or tool-bound. |
| **L3 — Frontier** | Governed workflows or agents use reusable context, independent checks, and explicit human gates. | Another role can audit the change from durable artefacts. |

No single practice proves L3. A current rule file, an agent, or green CI is one marker inside the shared operating model.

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

The engineer's work shifts from typing toward intent, supervision, and evidence review. A fast first draft may still need integration, security, and evidence work.

Review the state of the evidence beside the state of the code. "Generated" and "ready for merge" describe different workflow points.

###### Context matters more than prompting

*Prompt engineering* improves the wording of one request. *Context engineering* controls the sources and instructions available before the request.

A clever prompt cannot supply missing architecture decisions or current conventions. Maintained context survives across tasks and tools; prompt wording does not.

Context engineering also decides what stays outside the session. Irrelevant files create noise, sensitive sources may cross an approval boundary, and historical records may conflict with current rules.

The engineer should name the selected sources and explain why they fit the task. That explanation belongs in the review trail.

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

AI fills gaps with plausible guesses. Written intent makes those guesses visible. The plan adds a cheaper checkpoint where reviewers can challenge scope, dependencies, and architectural fit.

Watch for a spec that emerged from the code. Acceptance criteria written after implementation often describe current behaviour instead of the original intent.

This creates a circular proof: the code defines the tests, then the tests confirm the code. The original business need disappears from the chain.

The terms connect in order. The requirement states the need. The spec makes that need implementable. Acceptance criteria define observable pass conditions.

###### The model spectrum

Model names change, but the task should still determine the capability and cost tier.

| Tier | Characteristics | Typical use |
|---|---|---|
| **Fast / light** | Low cost and quick response | Formatting, lookups, boilerplate, first drafts |
| **Mid-range** | Balanced cost and capability | Feature work, explanation, review, refactoring |
| **Capable** | Higher cost and stronger reasoning | Complex debugging, architecture, novel ambiguity |

The most capable model is not always the best choice. Routine boilerplate may fit a fast tier; a risky refactor deserves stronger reasoning.

For an uncertain choice, compare two tiers against the same pre-written quality criteria. The cheaper tier may already satisfy the need.

The comparison only works when "good" is defined first. Otherwise the most polished answer wins, even when it misses the requirement.

Model choice also affects provenance. Record the tier or model when it materially changes cost, risk, or reproducibility. Routine drafting rarely needs a full model history.

> 📎 **Product, Design, and Architecture → Engineering:** Written intent and current constraints enter before code. Engineering returns an implementation tied to those sources.

---

##### Block 3 — Code Modification and Insights

The mini-cycle produces a change. Git and CI then make that change reviewable, enforceable, and traceable.

###### How a change moves

A **commit** is a saved snapshot with a message. A **branch** isolates unfinished work from the main codebase. A **pull request** proposes merging that branch and connects the diff to review discussion and automated checks.

For a Wide learner, the PR is the main audit surface. Commits show how the implementation moved; the PR shows why the team accepted it.

###### Hooks and CI

A *hook* runs on an engineer's workstation. It can block a dangerous shell command or format an edited file.

A *CI required check* runs on a shared server. Every pull request triggers it, regardless of local tool or workstation.

The boundary is direct:

> **Hooks help locally. CI required checks enforce for the team.**

If a process says, "our hooks prevent dangerous patterns," ask one more question:

> Does a server-side required check block the same pattern?

A workstation control can disappear after a tool, version, machine, or environment change. Hooks still provide fast local feedback, while CI supplies the shared enforcement floor.

Use both when a control benefits from early feedback and universal enforcement. Keep the server-side check authoritative when results disagree.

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
| **Low** | Variable rename, comment, formatting | A short PR note covering the minimum questions above. |
| **Medium** | New endpoint or refactored function | Source references and verification details for the minimum questions above. |
| **High** | Authentication, billing, data migration | The complete trail — original intent, AI context, independent checks, human decisions, and unresolved risk — plus independent review before merge. |

If Security later finds unsafe input validation, a bare "AI assisted" note cannot show which context, decision, or edit introduced the pattern. A short provenance block narrows that investigation.

###### Your part in the change

A non-engineering role shapes quality before, during, and after implementation. You can act at three points without reading code.

**Before build:** hand Engineering written intent, acceptance criteria, relevant context, and the approval owner.

**During review:** trace the PR to the requirement. Check context, test independence, human overrides, and open uncertainty.

**At escalation:** involve Engineering when context is missing or tests share the implementation session. Escalate high-risk authentication, billing, and data changes when evidence is thin.

Your role still owns its part of the evidence. Product owns the requirement, Design owns experience constraints, Architecture owns recorded boundaries, and Security owns its risk decision.

Engineering links those inputs rather than silently reinterpreting them. A missing upstream decision returns to its owner.

> 📎 **Engineering → QA, Security, Infrastructure, and Delivery:** The PR carries the requirement, context, checks, human overrides, and unresolved risk into downstream review.

---

##### Block 4 — Independent Verification and Review

AI can change code quickly. Review must prove that the result still satisfies the requirement and preserves behaviour the team needs.

###### Why independent tests matter

A test should begin from the requirement, independently from the implementation it checks.

When one session writes both code and tests, both share its assumptions. The tests may confirm current behaviour instead of intended behaviour.

Independent verification breaks that loop. A separate session receives the requirement and public interface, while implementation details stay outside its context.

Separate sessions create structural independence, not automatic correctness. The engineer still compares coverage with acceptance criteria and known edge cases.

![Tests from the implementation session share its blind spots. Tests from the requirement in a separate session can expose missed behaviour.](diagrams/independent-verification.svg)

Consider a payment-validation function. AI writes the function and tests together. The function accepts negative amounts.

The tests only check that a positive amount creates a payment. Everything passes. Two weeks later, a refund sends `−$100` through the faulty path.

A fresh-session test begins from the requirement. It asks what should happen when an amount is negative. That test catches the bug on day one.

Same-session tests ask whether the implementation behaves consistently with itself. Independent tests ask whether it satisfies an external contract.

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

Each lens exposes a different failure class. A change may preserve behaviour while violating an ADR, or follow the spec while relying on an unsafe silent default.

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

Use the answer to choose the next action. Strong evidence moves the handoff forward. Thin evidence triggers a focused request instead of a general demand for more documentation.

> 📎 **Engineering → QA:** Independent tests and the four review lenses turn implementation claims into evidence QA can challenge without sharing the coding session's assumptions.

---

##### Block 5 — Review Coding Agents by Mode, Procedure, and Access

An **AI coding assistant** is the broad tool category. A **coding agent** can act through several steps: read a repository, edit code, run checks, and open a PR. Its operating mode, procedure, and access determine the review burden.

###### Supervised and async work

Two modes require different evidence:

| Mode | Human watching? | Review focus |
|---|---|---|
| **Supervised** | Yes, throughout | Confirm the result and recorded human judgement. |
| **Async** | Only after completion | Reconstruct the work from context, logs, checks, and output. |

In supervised work, the engineer redirects the agent while it acts. In async work, review starts from a completed PR, draft, or file, so the output must carry more evidence.

The same product may support both modes. Review the operating mode, permissions, and evidence rather than the brand.

Ask first:

> Was a human watching the work happen?

The less the engineer watched, the more the PR must carry. Expect context, requirement, checks, agent decisions, and unreviewed areas.

Async work moves judgement from the moment of action to review of a finished result. For high-blast-radius work, keep execution supervised or add an explicit human gate. Choose the mode from risk, reversibility, and observability.

For example, an async refactor can remove an undocumented retry mechanism while every generated test still passes. The reviewer must ask which existing behaviour changed beyond the requirement.

###### Agent Skills package repeatable work

An **Agent Skill** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#agent-skill`) packages a reusable procedure. Different tools may call it a skill, slash command, custom command, or workflow.

Skills fit work with a stable sequence and a checkable result, such as a review checklist, data-quality report, or repository investigation. Each invocation starts from the same steps, threshold, and output shape.

Consistency also repeats mistakes. Version and review important Skills, and keep their boundaries human-owned.

"Analyse this data for problems" is a broad prompt. It leaves the meaning of "problem" open.

A stronger skill says:

> Check every numeric column against expected bounds. List each outlier with its row identifier. Flag any column where more than `5%` of values are outliers.

The second instruction defines scope, output, and a reviewable threshold. Another person can challenge `5%` or test whether the Skill applied it correctly.

###### MCP connects agents to live systems

A Skill tells an agent *what procedure to follow*. Model Context Protocol (MCP) gives the tool live capabilities and data it may use.

An approved **MCP server** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#mcp-server`) can expose a codebase, development database, or ticket tracker.

An agent may read a ticket and relevant code, then propose a grounded fix without manual copy-and-paste. Live access improves freshness, but a ticket may conflict with an accepted ADR or migration plan.

The agent reports the conflict. The responsible human decides which source governs the task.

MCP access needs the boundaries from Local Setup and Foundational Knowledge. Use approved connections, least privilege, and read-only access for investigation.

A boundary contract names who may call the connection, which data it exposes, and which actions it permits. The MCP server transports the capability; governance controls its use.

![An Agent Skill packages a procedure. MCP connections expose current code, tickets, or development data for that procedure.](diagrams/agent-skills-mcp.svg)

> 📎 **Security and Infrastructure ↔ Engineering:** Agent review includes operating mode, approved procedure, permissions, live connections, and the human gate for high-risk work.

---

##### Block 6 — Talk to Your Code

> **Short on time?** Spend 15 minutes here. Read the safety frame and prompt shape. Then choose one role question.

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

###### Choose a role question

Start from one decision your role needs to make. Do not ask for a general repository summary.

| # | Role | Focused question | Start with | Useful output |
|---|---|---|---|---|
| 1 | **PROD / BA, Design, QA** | Which order states and transitions exist? | Rule file, context docs, entity definitions, handlers | Sourced status and transition tables |
| 2 | **New joiner, Design, BA** | How does this repository run locally? | `README.md`, `CONTRIBUTING.md`, manifests, compose files | Command-ordered runbook with unverified steps |
| 3 | **Design, PM** | Which frontend stack and versions are active? | Package manifest, frontend README, build configuration | Technology table with migration conflicts |
| 4 | **Infrastructure, Security, PM** | Which external services does the application require? | Compose files, environment templates, manifests, configuration | Dependency table with local startup paths |
| 5 | **Architecture, Security, PM** | What are the components and system boundaries? | Architecture docs, ADRs, manifests, repository layout | Component table and one request or event flow |
| 6 | **PROD / BA** | Where is one business rule implemented? | Code, tests, validation, configuration, documentation | Location table with duplicates and conflicts |

Read only the copy-ready prompt that matches your question.

**Order states and transitions — PROD/BA, Design, QA**

> Read the repository rule file, relevant files under `docs/context/`, and every definition or handler for the `Order` entity.
>
> List every status an `Order` can have and every valid transition. Include the condition or event that triggers each transition.
>
> Return **Statuses** and **Transitions** tables. Cite `file:line` evidence for every row. Mark confidence and add **Gaps and conflicts** for incomplete, duplicated, or contradictory rules.

A useful answer contains sourced rows rather than one fluent summary. Check whether transitions live in one state machine or across several handlers.

**Run the repository locally — New joiner, Design, BA**

> Read `README.md`, `CONTRIBUTING.md`, `package.json`, `Makefile`, `docker-compose.yml`, and environment templates where present.
>
> Give me a step-by-step local setup runbook with exact commands in execution order. Include prerequisites, required environment variables, required services, database setup, and the command that starts the application.
>
> For each service, explain how it starts and how I can confirm it is ready. Flag likely failure points, their visible symptoms, and any conflicting instructions. Cite each instruction to `file:line` evidence. End with **Unverified steps**.

The answer is a draft runbook. Running the commands remains the verification step. Record where the run fails: the failure can reveal a missing service, undocumented environment variable, or version mismatch.

**Identify the frontend stack — Design, PM**

> Read `package.json`, the frontend README, `docs/context/stack.md`, and relevant build configuration.
>
> Identify the frontend framework and version, language, build tool, styling system, state-management approach, routing approach, test framework, and UI component library.
>
> List major dependencies under active migration or replacement. Return a table with **Area**, **Technology**, **Version**, **Evidence**, and **Confidence**. Cite the relevant `file:line` for every row. Flag conflicting or missing version evidence.

**Identify external services — Infrastructure, Security, PM**

> Read compose files, environment templates, dependency manifests, and top-level configuration. Search for every external service the application expects.
>
> List databases, caches, queues, search indexes, object stores, identity providers, and third-party APIs. Include the declared version where available.
>
> Return a table with **Service**, **Purpose**, **Required or optional**, **Where configured**, **Local startup path**, and **Evidence**. Cite `file:line` for each dependency. Flag services referenced in code but missing from local setup, plus any files that disagree.

Conflicting configuration is itself a finding. Ask which source is authoritative before turning the list into an infrastructure plan; a declared service may be optional, retired, or environment-specific.

**Describe the high-level architecture — Architecture, Security, PM**

> Read the architecture document, ADR archive, top-level README, service manifests, and repository layout.
>
> Describe the system's main components, each component's responsibility, communication paths, data stores, and external boundaries. Distinguish direct evidence from inferred structure.
>
> Return a component table and a short request or event flow. List accepted, open, and superseded architectural decisions with source references. Cite `file:line` for every claim. End with **Unverified areas and conflicting evidence**.

**Locate a business rule — PROD/BA**

> Find every implementation, validation, configuration entry, test, and documentation reference for this rule: `[describe the rule]`.
>
> Explain where the rule begins, which components apply it, and how the pieces compose at runtime. Distinguish the stated business intent from the current implementation.
>
> Return a table with **Location**, **Role in the rule**, **Observed behaviour**, and **Evidence**. Cite `file:line` for every row. Flag duplicate implementations, missing tests, and any code that conflicts with the rule as described. Leave the final product decision to the responsible human.

Conflicting sources are a finding, not a reason for the tool to choose a winner. Bring the conflict to Product, Engineering, Architecture, or Security according to who owns the decision.

###### Read answers critically

A useful repository answer has three signals:

- **Sources** — file or `file:line` references support each claim.
- **Honest gaps** — the answer names what its sources could not establish.
- **Conflicts stay visible** — the tool reports disagreement instead of smoothing it over.

A fluent answer without these signals is a hypothesis. Validate it before acting.

Validation can stay lightweight. Open the cited lines, compare conflicting files, or ask the owning engineer one focused question. The tool reduces investigation time while accountable judgement stays human.

> 📎 **Every role ↔ Engineering:** Use approved read-only investigation to narrow the question. Return source-backed findings and leave code changes and final technical calls with their accountable owners.

---

#### Pressure-Test One Change

Use one current or recent PR across all six questions:

- Which rule, context, requirement, and plan did the AI use?
- Which model tier was selected, and did the choice match the task's risk and complexity?
- Which controls ran locally, which ran in CI, and what provenance matches the blast radius?
- Did independent tests begin from the requirement in a fresh context?
- Was agent work supervised or async, and which Skills, connections, permissions, and human gates shaped it?
- Can a reader verify every important claim from cited sources and named gaps?

The first weak answer shows where reconstruction will fail.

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

![Wide Theory recap: one reconstructability principle and six review moves covering context and intent, CI and provenance, independent tests, agent review, and grounded repository answers.](diagrams/wide-theory-recap.svg)

---

#### Next Step — Run the Engineering Evidence Chain

Use one private sandbox repository across Katas K 5.W.1–K 5.W.9. You will set up context, write a specification, implement, generate independent tests, configure CI, review refactor and async agent work, and ask grounded code questions.

Keep one case across the chain and save it under `./modules/500-eng/artefacts/500-wide/`. The final comparison, `by-hand-vs-agent.md`, names where the agent saved time, where it missed context, and which evidence a reviewer needs.

> 📎 **Engineering → Quality:** Carry the specification, implementation, independent tests, CI evidence, and reconstruction notes into downstream verification.

If another role can trace the change without reconstructing it in a meeting, the engineering evidence chain is working.
