### 1.1 — Wide Theory

---

#### Why This Matters for You

AI can compress a team-week of quality work into about two days.

Give it a specification on Monday. By Wednesday, the team can have:

- a risk-ranked test plan;
- about 20 reviewed test cases;
- 15 realistic test-data records;
- an executed defect log;
- a root-cause analysis with a guard test;
- a one-page test report.

Treat the time estimates in this chapter as illustrative working targets. Actual time depends on feature complexity, environment readiness, evidence quality, and the review required.

This speed changes the work. Ownership of judgement stays with people.

A human still makes the three calls that decide quality:

1. What is in scope?
2. How serious is the defect?
3. Is the remaining risk acceptable enough to ship?

Your role may sit outside Quality. You still depend on these calls. You may spec, build, deploy, sell, or defend the feature after an incident.

This chapter gives you the vocabulary and evidence questions to challenge a quality claim. It also gives you a practical capability many non-QA roles leave unused: reading a test plan and report without taking either on trust.

One question runs through the chapter:

> **What did we test, what did we skip, and how do we know it is good enough to ship?**

Any role can ask that question.

###### Two ways to ship

**The shortcut.** Someone builds a feature and clicks through it three times. The available inputs work, so the team ships.

Two weeks later, a customer finds a path nobody tried. A half-paid order remains stuck. A delivery slot uses the wrong timezone. The team loses a sprint reconstructing what happened.

**The workflow.** The team writes down what “working” means. It ranks the risks and tests happy paths, edges, and failures that lose money.

Each defect carries enough evidence for another person to reproduce it. The team traces the worst defect to its triggering condition. The release follows only when the report makes the remaining risk visible.

When the half-paid order appears, it becomes a guard test. The next regression run catches the same condition and its neighbours.

The difference is process, rather than talent. One team can define “good” and prove what it checked. The other team relies on a successful demonstration.

![A two-column comparison of two ways to ship a feature: the shortcut — build it, click through three times on the inputs on hand, call it done, ship, and two weeks later lose a sprint untangling a half-paid order — versus the workflow — write down what “working” means, list the risks worth testing, run the cases and log reproducible defects, trace the worst to its root-cause condition, ship only when the report says the risk is acceptable, and feed the half-paid order into the suite so the next regression catches it.](diagrams/two-ways-to-ship.svg)

L3 changes the speed and scale. Human judgement remains the release boundary.

One case needs extra disciplines. When the feature itself calls a model, ordinary tests cover only part of the risk. Block 10 introduces that Deep path.

---

#### Goal

Build cross-role literacy in AI-assisted quality work.

By the end, you can:

- read a one-page test plan and challenge its gaps;
- recognise acceptance criteria that can support a test;
- review an AI-expanded test suite for risk and coverage;
- log a defect another person can reproduce;
- distinguish a root-cause condition from a symptom;
- read a test report well enough to support a release decision.

The chapter also prepares one practical superpower. You can take a feature specification and review the Monday-to-Wednesday package described above.

The goal is cross-role judgement, rather than specialist test execution. AI can draft the volume. People with domain context decide which evidence matters.

Your role may keep you outside test execution. You still need to challenge what the team tested, what it skipped, and what evidence supports the release.

#### Time

~50 min: about 40 minutes for prose and tables, plus 10 minutes for diagrams and checks.

#### Audience

All learners outside Functional QA and Test Automation Engineering. This includes consultants, PMs, BAs, designers, architects, engineers, data, infrastructure, security, delivery, and management.

QA specialists can use this as a refresher. Specialist depth lives in Deep Theory.

Quality often becomes visible to non-QA roles only when something fails. By then, the missing decision may sit several handoffs upstream. A vague acceptance criterion becomes a shallow test. A shallow test becomes a confident green report. The release then transfers the hidden risk to customers and support.

Wide literacy lets you interrupt that chain earlier. You can ask whether the plan covers the risk your role introduced. You can challenge a defect report that lacks reproducible steps and supporting evidence. You can ask which production signal will reveal a silent failure.

This capability changes collaboration with QA. Instead of requesting “more testing,” you can name the behaviour, input, or boundary that needs evidence. QA keeps specialist ownership while every role improves the material entering the quality system.

#### Prerequisites

Complete Onboarding (010), Fundamentals (020), and Modules 100–500.

Bring these upstream artefacts when available:

- the **Spec Package** from PM/BA, especially its acceptance criteria;
- personas from Design, which provide realistic input shapes;
- the Architecture Context Pack, including latency, cost, and error-rate limits;
- the Engineering PR record, which says what the code change should do.

#### Must Cover

> **AI is the fast first-drafter; you are the editor with domain context. Humans own scope, severity, priority, thresholds, and the ship decision.**

The ten topics follow one feature through the quality cycle and beyond release:

- **Risk-based test strategy** — a one-page plan naming scope, exclusions, top risks, and the conditions that gate release.
- **Requirements validation and acceptance criteria** — observable behaviour that gives every later test a clear pass or fail.
- **Test cases** — five human seeds expanded by AI, then curated into happy, edge, and negative coverage.
- **Test data** — realistic, varied, personally identifiable information (PII)-safe records that change on every meaningful axis, rather than only the ID.
- **Execution** — browser-agent runs whose step traces prove which assertions actually ran.
- **Reproducible defects** — minimal steps, expected and actual results, reproduction context, evidence, severity, and priority.
- **Root cause and guard tests** — the triggering condition, plus regression variations that stop the defect returning.
- **Test report and improvement backlog** — six sections that expose coverage, failures, residual risk, and the release recommendation.
- **Production monitoring** — user, system, and business signals with numeric thresholds, durations, owners, and response paths.
- **Testing AI features** — the Deep path for rubrics, golden sets, judges, red-teaming, drift, and bias checks.

Run the drafting work on the approved GenAI stack. EPAM examples use DIAL or CodeMie (`codemie-claude`). The test plan, cases, data notes, defect log, and report are shared, version-controlled delivery artefacts. Save them with the work rather than in a private chat.

#### Terms Used in This Section

Load-bearing terms are defined here at first use. The course Glossary provides the full definitions (Learn portal or curriculum repo: `./modules/000-glossary.md`).

| Term | Plain meaning |
|---|---|
| **Test plan** | One page naming scope, exclusions, top risks, and start/stop conditions. |
| **Acceptance criteria (AC)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`) | Observable conditions a feature must meet to count as done. |
| **Definition of Ready (DoR)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-ready`) | The team-agreed checklist a story passes before testing starts. |
| **Smoke / regression / critical-path / edge** | Smoke, regression, and critical-path are non-exclusive suite tags for basic health, previous behaviour, and must-work flows. Edge marks an uncommon consequential boundary. |
| **CI gate** | A continuous integration gate: required build, test, and lint checks that block a merge when they fail. |
| **Severity / priority** | Severity measures impact. Priority measures how soon the team acts. |
| **RCA** | Root cause analysis: tracing a defect to the condition that made it possible. |
| **Guard test** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#guard-test`) | A regression test built from the root-cause condition and its variations. |
| **Traceability** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) | Links from requirement to tests, defects, and production signals, in both directions. |
| **Anomaly detection** | An alert when a metric crosses a threshold or leaves its normal range. |
| **Test data** | Realistic, varied, PII-safe records used by tests. |

---

#### Key Messages / Ideas

One division of labour governs every block:

> **AI is the fast first-drafter. You are the editor with domain context.**

AI drafts plans, cases, data, defects, clusters, and reports at volume. Humans own scope, severity, priority, thresholds, and the ship decision.

![The L3 division of labour in QA: AI drafts at volume — test plans, test cases, test data, defect entries, defect clusters, and reports — while the human owns the judgement calls: scope (in and out), severity and priority, what gates the release, and the ship decision.](diagrams/ai-drafts-human-decides.svg)

The eleven messages below match the recap card. Its footer adds the AI-feature Deep path:

1. **AI drafts at volume; humans own the judgement.** Scope, severity, priority, thresholds, and release stay human-owned.
2. **A plan that lists everything tests nothing.** Set scope through exclusions, top risks, and entry/exit criteria.
3. **Acceptance criteria describe observable behaviour.** “Checkout works” gives a test nothing to check.
4. **Five human seeds beat fifty unreviewed AI cases.** AI expands; the human curates and forces a negatives floor.
5. **Useful data varies on the dimensions real users vary.** Change locale, persona, and order shape, rather than only IDs.
6. **A defect report needs a reproduction path or sufficient evidence.** Trim its steps to the smallest known condition and preserve evidence for intermittent failures.
7. **Root cause names the condition.** A guard test covers that condition and neighbouring variations.
8. **“More testing” is not a backlog item.** Name the test and input that would have caught the defect.
9. **A report exists to support a decision, not to inform.** Expose coverage, remaining risk, and the release recommendation.
10. **Monitoring continues the quality cycle after release.** Every alert names a number and a duration.
11. **Engineers own the code-level enforcement.** CI gates, automated suites, and guard tests belong with the code change.

During execution, read the trace. A “passed” summary remains a claim until the steps show that the assertion ran.

When the feature itself calls a model, the Deep path adds rubrics, evals, red-teaming, drift, and bias checks.

---

#### Structure (Per-topic context blocks)

The running example is **FreshCart**, a fictional grocery-delivery product.

It contains three features with different risk levels:

- **Checkout and payment — high risk.** It takes money and schedules fulfilment. A defect can lose revenue or double-charge.
- **Delivery-slot booking — medium risk.** It reserves pickup or delivery time. Most mistakes are recoverable, but they disrupt a customer’s day.
- **Product catalogue and descriptions — low risk.** It shows items, prices, and copy. Review can catch many errors before customers see them.

Each block reintroduces the feature it needs. The katas apply the same concepts to your chosen reference case, with Meridian as the default.

##### Block 1 — Risk-Based Test Strategy in One Page

The thread: a specification creates many possible checks. Risk decides which checks deserve time and which ones gate release.

Give an approved AI chat the specification, risk register, and previous defect log. It can draft a one-page plan in about two minutes.

###### Copy-ready plan prompt

> **Sources:** Read the approved feature specification, risk register, previous defect log, Architecture Context Pack, and linked acceptance criteria.
>
> **Task:** Draft a one-page risk-based test plan for this release.
>
> **Required sections:** `In scope`, `Out of scope and why`, `Top three risks`, `Entry criteria`, `Exit criteria`, and `Human sign-off owner`.
>
> **Evidence rule:** Cite the source section behind every scope boundary, risk, and threshold. Mark a proposed threshold as `Draft for human approval` when the sources provide none.
>
> **Constraints:** Treat every downstream system as an explicit scope decision. Include it when the release changes its use, data, contract, configuration, or risk exposure. Otherwise, list it as out of scope and cite the existing contract or integration evidence that supports the exclusion. Keep the plan to one page. Exclude individual test cases and schedules.
>
> **Uncertainty:** End with `Missing evidence and conflicts`. List unsupported assumptions and conflicting source statements.
>
> **Human decision:** Leave final scope, risk order, exit thresholds, and release sign-off to the QA lead and feature owner.

Your job is to challenge the draft:

- Which important risk is missing?
- Which downstream system is included without a risk-based reason?
- Which excluded system lacks evidence supporting that exclusion?
- Which entry or exit number is too weak?
- Which person owns the release sign-off?

A useful plan answers four questions:

1. What is in scope?
2. What is out of scope, and why?
3. What are the top three risks?
4. What conditions start and end testing?

![An annotated anatomy of the one-page test plan: four labelled rows — In scope, Out of scope and why, Top three risks, and Entry and exit criteria — with a callout for what each answers, and a footer noting what does not belong on it: every test case, a Gantt chart, or every stakeholder’s name.](diagrams/test-plan-one-pager.svg)

###### FreshCart example

> **In scope.** Cart, payment, order-confirmation write, and inventory decrement. Run end-to-end checks across priority browsers and one mobile profile.
>
> **Out of scope.** The downstream payment provider’s internal behaviour. FreshCart still checks its own contract and sandbox integration with the provider. Also exclude the marketing email and warehouse-picking system.
>
> **Top three risks.**
> 1. The customer is charged, but the order is missing.
> 2. A retry decrements inventory twice and causes overselling.
> 3. Partial payment leaves the cart in an unrecoverable state.
>
> **Entry criteria.** Build deployed to QA; payment sandbox loaded; previous defect log attached.
>
> **Exit criteria.** Critical-path pass rate ≥ 95%; zero open severity-1 defects; feature-owner sign-off.

“In scope: everything” is the common failure. **A plan that lists everything tests nothing.**

Ask which downstream system the tests leave untouched. There is always a boundary: payment provider, authentication layer, analytics pipeline, or warehouse system.

For engineers, the in-scope critical paths are candidates for CI-gate scope. If the release plan names checkout as a required merge gate, its deterministic automated suite blocks the merge.

**Human-owned call:** scope, exclusions, risk ranking, exit threshold, and sign-off owner.

##### Block 2 — Requirements Validation and Acceptance Criteria

The thread: the plan selects risks, but acceptance criteria define the behaviour the tests can observe. Vague criteria make every later result ambiguous.

Give an approved AI tool thirty user stories. Ask it to flag criteria that lack observable behaviour and rank the likely rework.

###### Copy-ready requirements-audit prompt

> **Sources:** Read these 30 approved user stories, their acceptance criteria, linked personas, API contracts, and risk labels.
>
> **Task:** Review each story and its criteria as a set. Flag missing observable triggers and outcomes, plus failure paths or measurable boundaries where the feature and risk make them relevant. Rank findings by expected rework.
>
> **Output:** Return a table with `Story`, `Criterion`, `Missing observable element`, `Likely rework`, `Source evidence`, and `Suggested question`.
>
> **Evidence rule:** Quote the criterion and cite its story. Keep product suggestions separate from source-backed findings.
>
> **Uncertainty:** Add `Missing inputs and conflicts`. Identify stories that lack risk labels, contracts, data, or persona evidence.
>
> **Human decision:** Leave `Blocks refinement` blank. The BA, PM, and QA lead decide which findings block readiness.

The first list can arrive in under a minute. A QA lead might spend forty minutes on the initial read. The AI result is a hypothesis, so confirm the top five findings against the story and product intent.

Compare these criteria:

> **Weak AC:** “Checkout works.”
>
> **Observable AC:** “After successful payment, create the order with the paid total. Decrement inventory exactly once. Show a confirmation containing the order number. After declined payment, preserve the cart and create zero orders.”

The first version allows different interpretations. The second version names results a test can observe.

The **Definition of Ready** is the team-agreed entry gate before testing starts. In this course example, a story is ready when:

- the acceptance criteria name observable behaviour;
- the user and the risk are named, such as revenue or regulatory exposure;
- the story is sized well enough for the team to plan the required test depth;
- required inputs exist, including API contracts, prepared test data, and personas;
- the test item and agreed QA environment are ready.

Without these inputs, the tests may score the wrong behaviour. The story can pass while customers still find the bug.

![A before/after transformation of an acceptance criterion: the vague version “Checkout works” becomes an observable version naming the paid total, one inventory decrement, the order number, and the declined-payment path; below are the Definition of Ready gates used in this course example: observable behaviour, named user and risk, sufficient sizing, available upstream artefacts, and a ready test item and environment.](diagrams/acceptance-criteria-before-after.svg)

This check can become recurring work. On every story-status change, an agent can compare the criteria with linked test cases and flag drift.

**Human-owned call:** which findings block refinement and which remain accepted gaps.

##### Block 3 — Test Cases: From Seed List to AI-Expanded Suite

The thread: acceptance criteria provide the promise. Human-written seeds select the business flows, then AI expands the permutations.

This is the single biggest daily change at L3. Five human seeds, preserved as base cases, can become about 20 reviewed cases after AI adds three variations to each. The illustrative target is fifteen minutes; actual time depends on feature and review complexity. The same work may otherwise take a senior QA about half a day and a junior QA about one day.

AI has seen many test patterns. It can produce permutations a person may overlook. It lacks this release’s risk context, so a human curates the result.

###### Copy-ready expansion prompt

> **Sources:** Read the approved feature specification, acceptance criteria, one-page test plan, and the five seeds below.
>
> **Task:** Preserve each seed as one base case. For each seed, generate one happy-path variation, one edge-case variation, and one negative variation. This produces five base cases plus fifteen generated variations.
>
> **Classification:** Record `Generated variation` as `base`, `happy`, `edge`, or `negative`; this records where the draft came from, rather than its full taxonomy. Separately record `Path` as `positive` or `negative`, `Boundary` as `standard` or `edge`, and one or more relevant `Suite tags`: `smoke`, `regression`, or `critical-path`. Add priority `1` to `4`.
>
> **Outcome rule:** Every case must name a user-visible or business-visible result. A status code alone is insufficient.
>
> **Output:** Return a Markdown table with `ID`, `Seed`, `Generated variation`, `Path`, `Boundary`, `Preconditions`, `Steps`, `Expected outcome`, `Suite tags`, `Priority`, and `Source AC`.
>
> **Uncertainty:** Add `Gaps and invented assumptions`. List behaviour missing from the sources. Keep each unsupported assumption outside the test requirements.
>
> **Human decision:** Leave release-gating status blank for the feature owner or QA lead.

###### Workflow

1. Write five one-sentence seeds: two happy paths, two known failures, and one edge.
2. Keep each seed as a base case and run the expansion prompt for fifteen additional variations.
3. Delete wrong cases and deduplicate near-copies.
4. Correct path, boundary, suite tags, and priority.
5. Count the negatives. Keep at least five distinct negative cases.
6. Save the reviewed suite.

If fewer than five negatives survive, use this follow-up:

> Generate five additional negative cases. Use a different failure mode for each. Include one partial-failure recovery case. Keep the same table schema and cite the source acceptance criterion. Put any unsupported behaviour under `Gaps and invented assumptions`.

The first draft contains twenty cases: five base cases and fifteen generated variations. After review and deduplication, keep the cases that add distinct coverage; use the negative follow-up when fewer than five distinct negatives survive. The human pass is essential.

![A two-lane swimlane of the seed-to-suite workflow: the human writes five seeds and keeps them as base cases; AI adds one happy, one edge, and one negative variation per seed; the human deletes wrong cases, deduplicates, retags, forces at least five negatives, and saves the reviewed suite.](diagrams/seed-to-suite-flow.svg)

###### Three failure modes

| Failure | What it looks like | Review response |
|---|---|---|
| **Happy-path bias** | Twenty variations of valid input and correct output | Force at least five distinct negatives, including partial recovery. |
| **Shape without outcome** | A case asserts `200` and a non-empty body while the order remains missing | Require a user-visible or business-visible result. |
| **Invented requirement** | AI adds split-card payment although the release omitted it | Delete it or escalate it as a product decision. |

Check that at least half the cases name a user-visible outcome. This makes the suite easier to translate into meaningful assertions.

For engineers, the reviewed cases become input to the automated suite.

**Human-owned call:** seed choice, negative-case relevance, path, boundary, suite tags, priority, and release-gating status.

##### Block 4 — Test Data Essentials

The thread: cases describe behaviour, but data decides which parts of that behaviour the test actually reaches.

Useful data is realistic, varied, and PII-safe. AI can help produce fifteen records, ten personas, and four locales in fifteen minutes.

Use Faker (free and local) or Mockaroo (free tier in the browser) for valid shapes. Use an approved AI chat for language and persona variation. Together, they cover structure and human variation.

###### Copy-ready data prompts

**1. Field shapes**

> Produce 15 fictional customer records as JSON.
>
> Use four locales: `IT`, `DE`, `JP`, and `US`. Include syntactically valid emails and postcodes, three to five prior orders, and varied payment methods.
>
> Return a JSON array plus a short field dictionary. Use synthetic values only. Add a `generation_notes` field describing the variation strategy.

**2. Behaviour variations**

> For the delivery-slot feature, produce 10 fictional booking requests.
>
> Use these personas: tired parent, formal B2B buyer, non-native speaker mixing English and Italian, typo-prone user, last-minute user, careful planner, repeat customer, first-timer, mobile user, and accessibility-reliant user.
>
> Tag each request with its persona, locale, urgency, and expected interpretation. Keep personal details synthetic.

**3. PII safety pass**

> Review the generated records for real-looking names, emails, phone numbers, and addresses.
>
> Replace risky values with deterministic synthetic forms such as `fake-name-7@example.com`. Return the cleaned dataset and a one-paragraph masking note. List values with uncertain classification.

Cross records with personas, then remove combinations that make little sense. Document the generation and masking method.

Shape generators and language models solve different parts of the problem. Faker and Mockaroo produce valid names, dates, identifiers, and postcodes. An AI chat can vary tone, intent, mistakes, and context. Use both when the feature depends on both structure and behaviour.

The combination still needs review. A formal B2B buyer may conflict with a child account. A Japanese postcode paired with a US-only shipping method may create noise rather than useful coverage. Keep combinations that reach a meaningful rule or risk.

Review at least three or four field combinations against the feature rules. This check catches plausible individual values that form an impossible record together.

The one-paragraph masking note matters. It lets Security, Data, and audit reviewers see how the dataset became safe. “Synthetic data” is a claim; the method makes that claim reviewable.

Useful test data has three properties:

- **Realistic:** it matches production shapes and broad distributions.
- **Varied:** it changes several meaningful dimensions.
- **PII-safe:** personal identifiers are synthetic or safely obfuscated.

The dominant failure is realistic data on one axis and identical data on every other axis. Ten plausible names still provide weak coverage when every order uses the same city, items, and card type.

Vary locale, persona, and order shape together.

![The three properties of useful test data as three cards — Realistic, Varied, and PII-safe — above the dominant failure: data realistic on one axis but identical on every other, fixed by varying locale, persona, and order shape together.](diagrams/test-data-properties.svg)

**Human-owned call:** meaningful field combinations and acceptable masking evidence.

##### Block 5 — Execution: Browser Agents and the Five Families

The thread: reviewed cases and data become evidence only after execution. The trace proves what the runner actually did.

An AI browser agent can operate the running application from plain-English instructions. It opens pages, fills forms, checks visible results, and returns a step trace.

Before AI browser agents, the same work needed a scripted Selenium flow or a manual session. The first required engineering time. The second often left weak evidence.

Claude Desktop or Cursor can run Playwright through an approved Model Context Protocol (MCP) server. Setup takes about ten minutes once. Follow **600-QA:Wide:Katas — Setup, one-time (before Kata 6.W.4)** (curriculum repo: `./modules/600-qa/600-wide-katas.md`).

###### Copy-ready execution prompt

> **Environment:** Use the approved QA environment and the test account named in the runbook. Treat every other environment as out of scope.
>
> **Case:** Open the cart, add the kettle, pay with the approved test card, and verify that the confirmation page displays the order number.
>
> **Evidence:** Record every navigation, input, visible assertion, redirect, console error, screenshot, and network failure. Include timestamps.
>
> **Stop rule:** Stop before any destructive action outside the test account. Ask for human approval if the environment or account differs from the runbook.
>
> **Output:** Return `Result`, `Step trace`, `Assertions executed`, `Evidence links`, and `Unverified steps`. A final `passed` label must name the assertion that completed.

Read the trace before accepting the summary. An agent may report “passed” after a redirect prevented the final assertion.

The trace is evidence. The summary is a claim about that evidence.

This shift matters beyond QA. A designer can inspect the screen and state the agent observed. A BA can compare the asserted outcome with the acceptance criterion. An engineer can use the failed step and network record to reproduce the problem. One execution trace becomes a shared evidence surface.

###### Five test families

These families form a memory aid. They mix layers, a level, and a test type in formal International Software Testing Qualifications Board (ISTQB) language.

| Family | Main question |
|---|---|
| **UI** | Does the customer-facing screen and interaction work? |
| **API** | Does the service contract and side effect work? |
| **Data** | Did the system read and write the right records? |
| **Integration** | Did connected services exchange the right information? |
| **Non-functional** | Did performance, accessibility, and security remain inside their limits? |

![The five test families as five cards — UI, API, Data, Integration, and Non-functional — noting that “200 UI tests pass” says nothing about whether the API contract changed underneath.](diagrams/five-test-families.svg)

“Everything is green” hides which families ran. Two hundred passing UI tests provide zero evidence about a changed API contract.

For engineers, selected agent-driven flows become CI jobs only after they are saved as deterministic automated tests with explicit assertions and stable test data. A required Playwright test can then block a merge and attach its trace to a defect.

Agent-driven execution also creates a new review burden. The runner may recover from an unexpected screen in a way a scripted test would reject. It may skip a blocked assertion or interpret similar text as a match. Read recovery steps, retries, and skipped assertions with the same care as failures.

**Human-owned call:** run priority, borderline interpretation, and whether a flaky result comes from product behaviour or the environment.

##### Block 6 — Defects You Can Reproduce

The thread: execution finds a failure. A structured defect turns that observation into work another person can repeat and fix.

A two-paragraph Slack message often mixes symptoms, assumptions, and frustration. An approved AI tool can structure it in seconds and highlight missing evidence.

The discipline remains human-owned. AI removes typing, rather than the need for observation.

A useful defect report has six core fields:

1. **Title:** one line naming user impact.
2. **Steps to reproduce:** numbered and minimal.
3. **Expected result.**
4. **Actual result.**
5. **Severity:** how serious the impact is.
6. **Priority:** how soon the team should act.

It also carries two evidence sections:

- **Reproduction context:** environment, build or version, browser or device when relevant, account state, test data, timing, and reproducibility frequency.
- **Evidence:** screenshots, video, logs, traces, request IDs, and links to the execution run. Mark missing evidence explicitly.

###### Copy-ready defect prompt

> Convert the session note below into a defect report with six core fields plus reproduction context and evidence.
>
> Use these fields: `Title`, `Steps to reproduce`, `Expected result`, `Actual result`, `Severity`, and `Priority`.
>
> Add `Reproduction context` with environment, build or version, browser or device when relevant, account state, test data, timing, and reproducibility frequency.
>
> Preserve observed facts. Put interpretations under `Hypotheses`. Mark missing evidence as `Needed from reporter`.
>
> Reduce the reproduction sequence to the smallest known sequence. Keep every step until evidence shows its removal preserves the failure.
>
> Leave `Severity` and `Priority` as `Human decision required`. Offer impact questions rather than assigning either value.
>
> End with `Evidence attached` and `Evidence missing`.
>
> **Session note:** [paste the PII-safe note here]

A useful title names impact: “Customer charged but order missing after payment retry.” A report with neither a reproduction path nor sufficient evidence is not actionable yet. An intermittent or production-only failure can still be a valid defect when logs, traces, request IDs, frequency, or other evidence establish what happened.

Minimal steps matter. When removing one more step loses the condition, the sequence is small enough. Ten steps may describe a workflow rather than the trigger.

Reproducibility reduces more than typing. It removes the back-and-forth where Engineering asks for browser, account state, data, timing, and expected outcome across ten messages. A complete defect transfers the observation in one handoff.

Preserve uncertainty while structuring the report. If the reporter remembers the result but lacks a screenshot, mark the screenshot as missing. If the environment is unclear, ask for it. A polished guess creates more delay than an explicit gap.

Severity and priority are independent:

- A homepage typo may be severity 3 and priority 1 because leadership noticed it.
- A rare order-corruption case may be severity 1 and priority 3 because it affects one customer each month.

Use the shared scale consistently: severity 1 means blocker and severity 4 means cosmetic. Priority 1 means act now; priority 4 means act when capacity allows.

![A severity-by-priority plane: severity from 1 blocker to 4 cosmetic, and priority from 1 now to 4 whenever. A homepage typo sits at severity 3 and priority 1; a rare order-corrupting edge case sits at severity 1 and priority 3.](diagrams/severity-vs-priority.svg)

When the feature itself calls a model, add the exact prompt, exact response, inputs, and model version. These details make the defect reproducible after a model change.

For engineers, the minimal sequence becomes the failing test before the fix when the failure is reproducible. For intermittent failures, the evidence first guides added instrumentation or a diagnostic test that can capture the condition.

**Human-owned call:** severity and priority. Business context determines both.

##### Block 7 — Root Cause, Symptom, and Guard Test

The thread: the defect describes what happened. Root-cause analysis names the condition that allowed it, then a guard test protects that condition.

Give an approved AI tool the last 30 complete defect records. It can cluster them by candidate condition in about two minutes. If only titles are available, cluster them by symptom and do not present the result as candidate root causes.

###### Copy-ready clustering prompt

> **Sources:** Read the last 30 approved defect records, including titles, reproduction steps, evidence, and fix notes.
>
> **Task:** Cluster defects by candidate root-cause condition and frequency. Keep symptoms separate from conditions.
>
> **Output:** Return a table with `Cluster`, `Candidate condition`, `Defects`, `Frequency`, `Shared evidence`, `Conflicting evidence`, and `Confidence`.
>
> **Evidence rule:** Cite every defect ID. Quote the evidence that supports each candidate condition. Label a cluster `Title-only` when detailed evidence is absent.
>
> **Uncertainty:** Add `Alternative explanations and missing evidence`.
>
> **Human decision:** Recommend two or three candidates for investigation. Leave root-cause confirmation to the QA lead and engineer.

Possible clusters include payment retry, stale inventory read, UI race, and infrastructure timeout. The result gives two or three hypotheses to investigate.

Pattern-mining that took a senior QA an afternoon can take ten minutes. The saved afternoon goes into confirming the top two candidates against evidence.

Clustering is valuable because many symptoms can share one condition. Five checkout defects may look unrelated when titles mention a spinner, duplicate charge, timeout, stale cart, and missing confirmation. A retry condition can connect them. The cluster directs investigation and remains a hypothesis until confirmed.

A symptom is what the user saw. A root cause is the condition that made the symptom possible.

###### FreshCart double-charge

**Symptom:** two charges and one order.

**Root cause:** the payment request missed an idempotency key. This key tells the payment service to treat repeated requests as one operation. A network retry submitted the charge twice. The order write deduplicated by order ID and created one order.

A loading spinner may reduce double-clicks. The network-retry condition remains.

The fix adds an idempotency key. A repeated request with the same key and the same parameters is treated as the same operation and returns the recorded result. Reusing the key with conflicting parameters is rejected.

The **guard test** starts from that condition. It covers the original failure plus three or four meaningful variations:

- another payment method;
- a slow network;
- a double-click;
- a retry after timeout.

Use this prompt to draft candidates:

> The confirmed root-cause condition is: `[condition]`.
>
> Generate six guard-test variations that exercise this condition without copying only the original failing input.
>
> For each variation, return `Setup`, `Trigger`, `Expected invariant`, and `Why this exercises the condition`.
>
> Separate true condition variations from cases that only repeat the symptom. Cite the defect or RCA evidence used. Leave final suite selection to the QA lead and engineer.

Keep the three or four variations that truly exercise the condition.

![A vertical flow from symptom to guard test on the FreshCart double-charge: two charges and one order traces to a missing idempotency key, then to a guard test covering the original input plus three or four condition variations in the same PR as the fix.](diagrams/root-cause-to-guard-test.svg)

**“Sometimes slow” is not a condition — it is an excuse. The condition is always more specific.** Ask which state, request, dependency, or missing control made the failure possible.

For engineers, the guard test belongs in the same PR as the fix. This keeps the repair and its protection together.

**Human-owned call:** confirmed condition and final guard-test selection.

##### Block 8 — Test Report and Improvement Backlog

The thread: execution creates many results. The report compresses them into evidence for one decision: whether the remaining risk is acceptable.

Give an approved AI tool the defect log, pass rates, scope, and impact criteria. It can draft the report and rank five improvement candidates in about two minutes.

###### Copy-ready report prompt

> **Sources:** Read the approved test plan, execution results, defect log, pass rates by label, skipped-scope list, and impact criteria.
>
> **Task:** Draft a one-page test report and a five-item improvement backlog.
>
> **Required sections:** `Coverage`, `Pass rate by label`, `Top two problem areas`, `Five-item improvement backlog`, `Residual risk`, and `Release recommendation`.
>
> **Evidence rule:** Cite the run, defect, or plan entry behind every number and risk claim. Keep skipped surfaces beside the relevant pass rate.
>
> **Ranking:** For each backlog item, state customer impact, recurrence, detectability, effort, and the test or input that would have exposed the problem.
>
> **Uncertainty:** Add `Missing evidence and disputed interpretation`.
>
> **Human decision:** Label the recommendation `Draft`. Leave residual-risk acceptance, backlog order, and the ship decision to the accountable release owner.

The human audits the ranking, edits the recommendation, and signs the residual risk.

A useful report has six sections. The first four present the evidence. The last two turn that evidence into a release decision:

1. **Coverage:** tested and skipped surfaces.
2. **Pass rate:** total plus breakdown by defined label.
3. **Top two problem areas:** where failures cluster.
4. **Five-item improvement backlog:** specific changes ranked by impact.
5. **Residual risk:** what can still fail, who may be affected, and why the risk remains.
6. **Release recommendation:** ship, hold, or ship with named conditions and an accountable owner.

The report should also preserve exclusions and confidence. A high pass rate means little when the highest-risk integration was skipped. Put the skipped surface beside the number, rather than in a separate appendix.

The dimensions can overlap: one case may have `Path = negative`, `Boundary = edge`, and the `critical-path` suite tag. State the denominator for each dimension or tag and do not add overlapping counts to produce a total.

An improvement backlog converts evidence into the next engineering actions. Ranking should consider customer impact, recurrence, detectability, and effort. AI can calculate or explain a draft order. The release owner decides which risk deserves capacity first.

###### FreshCart report excerpt

> **Coverage:** Tested checkout and inventory decrement against 10 critical-path inputs. Skipped marketing email and warehouse handoff.
>
> **Pass rate:** 10/10 critical-path, 4/8 edge, and 2/3 negative.
>
> **Problem areas:** Payment retry failed in 3/6 retry cases. Concurrent orders double-counted inventory in 2/4 cases.
>
> **Improvement backlog:** Add an idempotency key. Make inventory decrement atomic. Add partial-payment recovery. Wire checkout to the merge gate. Add a concurrent-order test.
>
> **Residual risk:** Payment retries still fail in 3/6 cases. Concurrent orders still double-count inventory in 2/4 cases.
>
> **Release recommendation (draft):** Hold. Re-run both problem areas after the fixes; the feature owner signs only when the named exit criteria are met.

“More testing” names neither an action nor a decision. Ask which test and input would have caught the defect.

![An annotated anatomy of a six-section test report: Coverage, Pass rate by defined label, Top two problem areas, Five-item improvement backlog, Residual risk, and Release recommendation. The first four present evidence; the last two turn it into a ship, hold, or conditional-release decision with an accountable owner.](diagrams/test-report-six-sections.svg)

**A report exists to support a decision, not to inform.** If the recommendation remains unclear, expose the missing evidence or unresolved risk.

**Human-owned call:** impact criteria, backlog order, residual-risk statement, and release recommendation.

##### Block 9 — Production Monitoring

The thread: pre-release testing covers known conditions. Production monitoring catches changes in traffic, dependencies, configuration, and user behaviour after release.

After release, the environment changes without a code commit:

- traffic exceeds test levels;
- a dependency degrades;
- a feature flag changes;
- a third-party API slows;
- user behaviour reveals an unseen path.

Production monitoring runs three signal classes together:

The three classes answer different questions. User reports reveal felt impact, but they arrive late and unevenly. System signals reveal technical failure, but they can stay green during a valid-looking business failure. Business metrics reveal lost outcomes, but they need a product owner who understands the normal range.

Use all three because each covers another class’s blind spot.

| Signal class | What it measures | What it catches |
|---|---|---|
| **User-reported** | Tickets, complaints, and in-app feedback | Problems customers noticed and reported |
| **System-observed** | Error rate, latency, logs, and failed jobs from tools such as ELK, Datadog, Grafana, or CloudWatch | Outages, slowdowns, and exceptions |
| **Business-metric** | Conversion, completion, and abandonment | Silent regressions that return technically valid responses |

A team watching only system signals can miss a clean `200` response that quietly damages conversion.

One release kept error rate and latency green for three days. Checkout completion fell from 78% to 71%. The business alert fired on day two and exposed a configuration regression.

An enforceable alert names a number and a duration:

> Alert when checkout completion falls by more than 5 percentage points day over day for two consecutive days.

“If something looks wrong” omits the threshold, window, and response trigger.

When an alert fires, run a targeted subset of the release suite against a controlled production-like environment by default. Run checks in production only when the runbook explicitly permits them, using approved synthetic accounts, non-destructive cases, isolated test data, and a cleanup or rollback path. The pre-release suite becomes an incident-response asset.

Role ownership remains distributed:

- **PM/BA:** include the monitoring plan before release.
- **Engineering:** provide logs, metrics, alert thresholds, owners, and runbooks.
- **Design:** warn monitor owners when a flow or entry point changes.
- **Delivery/management:** confirm the business metric, owner, and out-of-hours response.
- **Data:** protect the schemas and pipelines that dashboards depend on.

When the live feature calls a model, add sampled eval pass rate as a fourth signal. A provider upgrade can change behaviour without a code change. Deep Theory covers that monitor.

**Human-owned call:** threshold, time window, owner, and response path.

##### Block 10 — Testing AI Features: The Deep Path

The thread: ordinary QA still applies to AI features. Non-deterministic outputs add risks that exact expected values cannot cover.

An **AI feature** calls a model as part of product behaviour. Examples include a support chatbot and a summarisation button.

The same input can produce different valid answers. One exact string is therefore a weak assertion.

Five extra disciplines sit above ordinary testing:

1. **Rubric and golden set:** behaviour rules run against a fixed set of representative inputs.
2. **LLM-as-judge:** one model scores another model’s output against the rubric, so hundreds of outputs can be reviewed consistently.
3. **Red-team:** a reviewer tries to trigger unsafe behaviour and records the exact prompt and response.
4. **Drift monitoring:** the eval runs on sampled live traffic and after model or prompt changes.
5. **Bias spot-check:** one protected attribute changes while the substantive question stays fixed.

![The five disciplines AI-feature testing adds above ordinary QA: rubric plus golden set, LLM-as-judge, red-team, drift monitoring, and bias spot-check.](diagrams/ai-feature-disciplines.svg)

A judge needs calibration against human-labelled examples. A red-team needs a fresh session without the rubric in context. A drift alert needs a numeric threshold and owner.

These controls solve different failure modes. The rubric defines “good” for open-ended output. The golden set makes the check repeatable. Calibration tests whether the judge applies the rubric like the human anchor. Red-teaming searches for unsafe behaviour. Drift monitoring asks whether behaviour changed after release.

Keep the boundary explicit: the model can score volume, generate attacks, and suggest clusters. Humans define rubric meaning, label the anchor examples, accept residual risk, and decide release.

These practices form the Deep path. Read **600-QA:Deep:Theory** (curriculum repo: `./modules/600-qa/600-deep-theory.md`) before releasing an AI feature without a QA specialist. The six Deep exercises are **K 6.D.1–6**.

Every role contributes inputs:

- Design personas become bias-test variations.
- BA acceptance criteria become rubric rules.
- Engineering prompts become red-team targets.
- Architecture limits become latency and cost gates.
- Production complaints become golden-set candidates.

Well-specified, diverse inputs are quality infrastructure.

**Human-owned call:** rubric meaning, calibration labels, risk threshold, escalation, and release decision.

---

#### Anti-Patterns

These patterns are visible before they reach Quality. Use the final column as a push-back question.

| Anti-pattern | Wrong signal | Cost | Done right |
|---|---|---|---|
| **“In scope: everything”** | Broad scope looks thorough | The team lacks risk priority and leaves exclusions implicit | Name one excluded system and why. |
| **Acceptance criteria as vibes** | “Checkout works” sounds concise | Tests and implementations follow different meanings | Name observable behaviour and outcome. |
| **Happy paths only** | Many passing cases look healthy | Known failure families remain untested | Keep at least five distinct negatives. |
| **Shape instead of outcome** | `200` and non-empty body look correct | The order can still be missing | Assert a user-visible or business-visible result. |
| **Defect without a reproduction path or evidence** | A long description looks detailed | Engineering cannot isolate the failure or create a guard test | Provide the smallest known trigger, reproduction context, and available evidence. |
| **Symptom presented as cause** | “The network was flaky” closes discussion | The triggering condition survives the fix | State the condition, then build a guard test. |
| **“More testing” backlog item** | General caution sounds responsible | Nobody knows what action would reduce risk | Name the test, input, and expected signal. |
| **Spec handed off without risk framing** | QA receives complete prose | Test depth drifts from business impact | Add one sentence naming the highest-impact risk. |
| **Alert without number or duration** | Monitoring appears present | The team cannot enforce or route the signal | Name threshold, window, owner, and response. |
| **AI feature with ordinary tests only** | Smoke tests pass | Unsafe, drifting, or biased behaviour remains unseen | Add rubric, eval, red-team, drift, and bias checks. |

---

#### Outcomes

By the end of this chapter, you can:

- read a one-page test plan and identify what it leaves out;
- write or challenge acceptance criteria using observable behaviour;
- direct AI to expand five human seeds into a reviewed suite;
- enforce a floor of five negative cases and a user-outcome check;
- generate realistic, varied, PII-safe test data and document its method;
- review an AI browser-agent trace instead of trusting its summary;
- log a defect with minimal reproducible steps or sufficient evidence, plus reproduction context;
- distinguish severity from priority;
- separate a root-cause condition from a symptom;
- explain how a guard test protects neighbouring variations;
- read a six-section report, identify residual risk, and reject vague backlog items;
- name the three production signal classes and the parts of an alert rule;
- locate each role’s highest-impact contribution to quality;
- recognise an AI feature and name the five Deep-path disciplines it needs.

The transferable principle is simple:

> **AI scales the draft. Humans define good, inspect the evidence, and own the release call.**

![A recap card with eleven numbered takeaways: AI drafts while humans own judgement; the four-question plan; observable acceptance criteria; five seeds and a negatives floor; varied data; reproducible defects; root-cause guard tests; specific backlog items; decision-supporting reports; numeric alerts; and engineer-owned CI gates and guard tests. A footer adds the Deep path for AI features.](diagrams/qa-wide-recap.svg)
