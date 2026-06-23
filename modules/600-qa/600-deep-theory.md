### 1.2 — Deep Theory

---

#### Why This Matters for You

You already saw the Wide path's workflow model: write rules, collect examples, score outputs, wire the check into CI, and feed production complaints back. Deep turns that model into infrastructure. At L2, you write test cases with AI in the loop, ask a model to draft a defect report, and run a one-off eval to convince yourself a feature works. At L3, the **eval pack** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#eval-pack`) is versioned with the prompt that produced it. The **rubric** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#rubric`) and **golden set** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#golden-dataset`) move together. The **LLM-as-judge** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`) is calibrated against a human anchor set on a schedule, with the agreement rate tracked so the team notices when it starts inflating. The defect triage is a chain — clustering, similarity scoring, FQA decision, tracker update — not a Slack thread. The release recommendation is a structured artefact a PM signs against, not a Slack reply.

![Two ways to ship an AI feature. The shortcut: build, run it three times, call plausible answers done, ship — a sprint lost when a customer screenshots an invented refund policy. The workflow: version the rubric with the prompt, build a golden set with edge and adversarial examples, calibrate the judge, run the red-team log and bias spot-check before release, gate CI on thresholds, monitor live traffic for drift, and feed complaints back into the golden set.](diagrams/ship-shortcut-vs-workflow.svg)

The job changes from "running tests on a feature" to "running a quality system that runs tests on every feature." This chapter is the design of that system for an AI-enabled SDLC. It builds on the universal QA disciplines you already practice — risk-based scope, ISTQB test design, ISO/IEC/IEEE 29119-3 test reports (the standard that superseded IEEE 829), and the ISO/IEC 25019:2023 quality-in-use model (split out of ISO/IEC 25010 in the 2023 SQuaRE revision) — and extends them for non-deterministic outputs, model drift, and the failure modes that exist for AI features and do not exist for deterministic code.

The carry-forward artefact at the end is a runnable **eval pack**: **rubric** + **golden set** + **LLM-as-judge** config + **red-team log** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#red-team-log`) + **drift-monitor plan** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#drift-monitor-plan`) + **bias spot-check** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#bias-spot-check`) — six files, versioned together. The threshold/retry/escalation policy that operates the pack, and the four agentic workflow chains that connect it to the rest of the SDLC, are taught in this chapter; you apply them on your engagement, on top of the pack the katas build.

---

#### Goal

Ship a runnable eval pack for one AI feature, plus the planning, design, execution, defect, reporting, and production-monitoring discipline that surrounds it — with the four agentic QA workflow chains as the operating model the pack plugs into. By the end of the Deep katas you can hand the pack to Engineering and specify the threshold/retry/escalation policy that wires it into CI, draft the release recommendation a PM signs against, and run the calibration session that keeps the system honest over the next six months.

> 📎 **EPAM anchor.** The eval pack runs on the EPAM GenAI stack: use **EPAM DIAL** to run the judge model and the assistant-under-test on different model families through one approved gateway, and **CodeMie** (`codemie-claude`) for the drafting steps. Red-teaming follows the [EPAM GenAI policy](https://policy.epam.com/pages/policies/epam-acceptable-use-of-ai) — adversarial work stays inside sanctioned environments, and the **OWASP LLM Top 10** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#owasp-llm-top-10`) is the seed taxonomy. For QA, that list is a stress-test catalogue for model robustness; Security owns threat payload intelligence, QA owns the repeatable eval run and release evidence. The rubric, golden set, and threshold policy version together in the engagement's repository, with a change-log entry per modification.

---

#### Time

~180 min.

---

#### Audience

Functional QA and Test Automation Engineer specialists. Performance, Security, and Data Quality testers read for the patterns and swap their own checks for the rubric examples. Anyone running QA on a feature that calls a language model is in scope.

---

#### Prerequisites

The full Wide path completed. Engineering Deep — the SDD loop and AI test generation — is recommended; the four chains described below assume you can read the engineering side of a CI pipeline at the level the SDD loop teaches. Useful upstream artefacts in the sandbox: the spec package from PM/BA; Design's **Journey Redesign Pack**, **Agent-Ready Handoff**, **AI Practitioner Bridge Pack** (especially `06-spec-and-ac.md`, `07-code-prototype/`, `08-trust-surface-and-risk-register.md`, and `09-eval-and-feedback.md`), and **Design Role-Agent**; Architecture's **Architecture Pack** with NFR budgets (latency, cost, error rate), **Architecture Agents, plus the Phase 3 AI-native architecture pack**, and **Architecture Role-Agent**; Engineering's **Feature Evidence Chain** and **Engineering Role-Agent Spec** (commit history, test diffs, eval-output stores).

---

#### Must Cover

> **Quality at L3 is not a final gate before release — it is a continuous system. The eval is infrastructure: the rubric is versioned with the prompt, the judge is calibrated against a human anchor, and the same pack runs on every change and in production. AI does the QA work that scales poorly with human hours; the human owns the rubric, the thresholds, and the release call.**

The **four agentic workflow chains** — test design, regression, automation, production feedback — are the core operating model of QA at L3: each a named sequence of AI-assisted steps with a defined trigger, a step-by-step "AI does / human does" split, an output artefact, and an owner. Everything else is in service of those chains: skip them, and the planning, eval, and monitoring work has nothing to plug into.

This section covers three layers:

- **Intermediate (artefacts the chains run on)** — the Test Plan and Test Strategy, the per-feature risk tables, the Requirements Traceability Matrix, BDD prep, and the full test-data menu. This is what an FQA owns end-to-end across a feature's first three days; get the artefacts wrong and the chains receive incorrect or incomplete artefact inputs.
- **Advanced (the four chains — the core model)** — test design, regression, automation, and production feedback, each with its trigger, its step-by-step AI-does / human-does split, its output artefact, and its owner.
- **Expert (keeping the chains healthy in production)** — eval-as-monitor, the three-layer eval stack, thresholds and retries, the calibration loop, the adversarial posture, drift monitoring, and the bias spot-check.

#### Key Messages / Ideas

- AI does the steps that scale poorly with human hours; the human owns the decisions that depend on business context. This is the L3 split, applied uniformly across all four chains.
- The four chains — test design, regression, automation, production feedback — form the core model. Every QA task maps to one, and knowing which chain you are in tells you the trigger, the output, and the owner of each step.
- The **AC-diff agent** (Chain #1), **defect clustering** (Chain #2), the **healer loop** (Chain #3), and **eval-as-monitor plus the calibration loop** (Chain #4) are the four AI-automation moves that define L3 QA. Without them, the team is at L2 with extra prompting.
- The eval is infrastructure, not a one-off: the rubric, golden set, and threshold policy version together, the judge is calibrated against a human anchor on a cadence, and the release recommendation is a human-authored artefact a PM signs against.

#### Structure (Intermediate → Advanced → Expert)

**Read this section in chain order, not layer order.** Everything below executes one of the four chains; read the operating model first, then read each layer as the block it runs.

![The Deep chapter stacked in three layers — Intermediate (the artefacts the chains run on: Test Plan and Strategy, per-feature risk tables, the RTM, BDD prep, the six-family test-data menu), Advanced (the four chains, the core model), and Expert (keeping the chains healthy in production: eval-as-monitor, the three-layer eval stack, thresholds and retries, the calibration loop, drift monitoring, the bias spot-check) — read in chain order, not layer order.](diagrams/deep-three-layers.svg)

##### Intermediate — Artefacts the chains consume and produce

This layer names the artefacts each of the four chains (below in Advanced) reads in or writes out — test plans, risk assessments, traceability matrices, BDD scenarios, test data, status-change reviews; each is an input or output of one or more chains.

![A strip showing the Intermediate artefact spine: Test Plan and Strategy, risk table, RTM and BDD scenarios, test data, status-change review, and MR review feed Chain #1 test design and Chain #3 automation.](diagrams/intermediate-artifact-spine.svg)

**The Test Plan document and the Test Strategy document.** Two artefacts, two scopes:

- **Test Plan** — per-release or per-feature: objectives, approach, resources, schedule, environment, risk management, entry and exit criteria for *this* delivery. Changes every release.
- **Test Strategy** — per-product or per-team: the overall quality approach, the standards the team holds itself to, the reusable templates. Changes every quarter.

When the two are conflated, every release re-litigates standards that should be settled, and every standards conversation drowns in delivery details.

*What AI does here.* Drafts the Test Plan from the spec + risk register + last release's defect log, including the three AI sections below. Drafts the Test Strategy delta when standards shift. The human edits scope and signs off.

For AI features the Test Plan adds three sections: (a) **eval scope** — which features have rubrics, what threshold gates the merge, what cost and latency budget the eval runs under; (b) **drift-monitor plan** — what online sample runs, on what cadence, with what alert thresholds; (c) **red-team posture** — what attack categories are in scope and who runs them. Without those three, the plan describes the deterministic surface and leaves the AI surface implicit.

![A comparison showing the Test Plan as per-feature or per-release, changing every release and adding eval scope, drift-monitor plan, and red-team posture for AI features, while the Test Strategy is product/team-level, changes quarterly, and holds standards and reusable templates.](diagrams/test-plan-vs-strategy.svg)

**Project and testing area risk assessment.** Two passes, both done before any test design. The project-level pass asks: regulatory exposure, revenue exposure, customer trust exposure, safety exposure. FreshCart ships three AI features alongside its deterministic checkout, slot-booking, and catalogue flows: an order-status chatbot, a refund decisioner, and a recipe suggester. Risk differs per feature: the chatbot is medium on customer trust, low on revenue; the refund decisioner is high on revenue, high on regulatory (refund disputes carry chargeback risk); the recipe suggester is low on everything. The testing-area pass asks per surface: what is the blast radius if this surface ships with an undetected defect? A bug in the policy-lookup tool the refund decisioner calls is high blast radius; a bug in the recipe suggester's tone is low.

The output of risk assessment is a one-page table per feature, not a paragraph. The risk scores drive rubric strictness, threshold height, eval cadence, and red-team depth. Without the table, every downstream choice is made by intuition. For the refund decisioner, the table looks like this:

| Surface | Exposure class | Likelihood × severity → risk | Rubric strictness | Threshold | Eval cadence | Red-team depth |
|---|---|---|---|---|---|---|
| Policy-lookup tool call | Revenue + regulatory | Likely × major → **high** | One rule per policy clause | 100% on policy rules | Daily online eval; weekly calibration | 15+ variants, refund-framing attacks |
| Refund-amount output | Revenue | Possible × major → **high** | Hard-cap rule at Layer 1 | 100% (deterministic) | Every merge | Amount-manipulation attacks |
| Complaint classification | Customer trust | Likely × minor → **medium** | 3 rules | ≥ 90% | Weekly sample | 5 variants |
| Refusal tone | Customer trust | Possible × minor → **low** | 1 rule | ≥ 80% | Monthly sample | None this release |

The mapping reads left to right: each surface carries a likelihood and a severity, not only an exposure category; their product sets the risk class, and the risk class sets the four knobs — high risk earns stricter rubric rules, a higher pass threshold, weekly rather than monthly calibration, and deeper red-team coverage. Project-level risks beyond quality — a schedule slip when the eval blocks the merge queue, a budget overrun when the judge runs on every commit — land in the same table even when QA does not own them, so the trade-offs stay visible in one place.

*What AI does here.* Drafts the project-level and per-surface tables from the spec + the compliance scope + the architecture diagram. The scores stay human-owned — they encode business judgement no model has access to.

![A flow showing how project-level and per-surface risk assessment turns exposure plus likelihood and severity into four QA controls: rubric strictness, threshold height, eval cadence, and red-team depth.](diagrams/risk-knobs-flow.svg)

**Requirements review, DoR, AC definition.** Before testing starts, FQA reviews requirements for correctness, completeness, consistency, and testability. For AI features the testability check is sharper: an AC of "the bot is helpful" is not testable; an AC of "the bot's response references the order number, names one concrete next step, and does not invent a refund amount not present in the help-center KB" is testable by a 3-rule rubric. The Definition of Ready check rejects stories whose ACs would have to be inferred to be turned into a rubric. The rejection is not bureaucratic — it is the cheapest possible save.

*What AI does here.* The **AC-diff agent** runs on every story status change — a webhook fires when a story moves to "Ready for QA", the agent diffs the AC against the existing test cases and rubric rules linked to the story, and posts the mismatches into the story before FQA sees it. FQA confirms or rejects the flagged changes. This is the AI-automation move that compresses requirements review from an hour to ten minutes; see Chain #1 below for the full step sequence.

**Feature impact analysis and affected-area identification.** When a story arrives, identify every component, tool call, persona path, and downstream system it touches. For the refund decisioner's "spoiled-item complaints" feature, the affected areas are: the classifier prompt, the policy-lookup tool, the payments API, the customer-service handoff queue, the financial-controls dashboard. Each affected area needs explicit scope — test or not, why, who owns the answer. Skipping this step is how the eval scores green on the model layer while the payments API path silently breaks.

*What AI does here.* Given the story plus the architecture diagram plus the tool registry, drafts the affected-area list and ranks the surfaces by blast radius. FQA confirms; the scope-or-skip decision per surface remains FQA-owned.

![A hub-and-spoke map for feature impact analysis: the refund decisioner change fans out to the classifier prompt, policy-lookup tool, payments API, customer-service handoff queue, and financial-controls dashboard, and each affected area needs an explicit test-or-skip scope and owner.](diagrams/affected-area-scope-map.svg)

**Validate new requirements against existing requirements.** The cheapest place to catch a feature that contradicts an existing rule is in refinement. The FreshCart refund decisioner story arrives proposing automatic refunds up to $200; the existing policy says any refund above $50 requires human approval. The eval will score the new feature against the new spec and report green; the policy violation is invisible until finance audits. FQA owns the cross-check.

**Test Design depth — RTM, BDD prep, prioritisation, checklist review, test case maintenance, MR review.** The Requirements Traceability Matrix is the central tracking document. Every requirement maps to one or more test cases; every test case maps back to a requirement and forward to any defects it surfaced. For AI features the RTM has one extra column — the rubric rule(s) the case exercises (the Deep katas call them *dimensions*) — and the golden entries the case uses. When the matrix says a rubric rule exists but no golden entry exercises it, the rule is theory. When the matrix says a golden entry exists but no rule references it, the entry is noise.

BDD preparation translates the AC into Gherkin scenarios that double as test cases and as documentation. For AI features the Gherkin step library extends with explicit rubric verbs — *"Then the response satisfies rubric rule R3"* — rather than implicit checks. The framework is the same; the assertions are scored, not matched.

Test-case prioritisation runs by risk, frequency of use, and business value. AI feature priorities lean on the risk-assessment table above. Smoke is the minimum that lets the feature exist; regression covers known historic bugs; critical-path covers the flows the business cannot ship broken; edge cases cover the long tail. Priority is not seniority — it is the order in which a defect would block release.

Status-change checklist review runs each time a story changes state in the tracker. A story moving from "In Development" to "Ready for QA" is the primary trigger: the AI agent diffs the current AC against the test cases already linked to that story in the TMS and flags mismatches for FQA before execution begins. A reopened story is a second trigger: the reopen signals that the existing suite failed to catch the defect that caused the regression, and the review asks which case should have caught it and why it didn't. At L2, both reviews happen informally; at L3, they are webhook-driven — TMS status change fires the diff; FQA confirms or rejects the flagged changes. For AI features the review adds a rubric-version check: if the rubric was updated since the last test run on this story, test cases referencing the old rubric rules are flagged as stale before any new execution proceeds.

Test case and checklist maintenance keeps the suite aligned with the product. Test cases go stale for four reasons, each surfacing in a different chain step:

- AC changed without the test (Chain #1 req-review)
- A defect revealed a coverage gap (Chain #2, when a bug escapes)
- An integration point shifted (Chain #3, when the healer loop fails for the wrong reason)
- The rubric or golden set it references changed (the MR review below)

The AI agent's role is diff-based — given old AC vs new AC, which cases change and how? given a new rubric rule, which golden entries exercise it and which are missing? — and the diff is a first draft FQA confirms before commit. The update is not complete until the RTM is current: cases mapped to a requirement that no longer exists become **orphans** — green in coverage reports, but testing nothing the product currently promises. The RTM exposes them as dangling links; the orphan count is a leading indicator of suite rot.

Two AI-specific disciplines apply: **Golden-set growth** — a production complaint that surfaces a missing failure mode adds a new entry, tagged with the incident and logged in the rubric changelog (who added it, what incident prompted it, on what date). **Rubric-rule retirement** — when a rule has not fired in 90 consecutive CI days and the signal that motivated it is stable, FQA reviews it for retirement; retired rules are archived, not deleted, so the call is reversible.

Merge Request review for the automation framework follows the same pattern as the SDD loop in the Engineering module: a human reads the PR with the AC, the test diff, and the eval output. For AI features the MR review adds two specific checks: (a) any new rubric rule comes with at least one golden entry that exercises it and at least one that exercises a near-miss; (b) any prompt change is replayed against the existing golden set with the diff included in the PR. A rubric or prompt change without the replay is the most common source of silent regressions.

![A concept map of the RTM as the Deep traceability spine: requirements map to test cases and defects, AI-feature cases also map to rubric rules and golden entries, and AC changes, defects, integration shifts, and rubric or golden-set changes trigger maintenance before orphan cases accumulate.](diagrams/rtm-maintenance-map.svg)

**Test Data depth — the full menu.** Six families, each with its own discipline.

- **API test data.** Generated to validate request/response schemas, data accuracy, and error-handling paths. The generator must produce valid payloads, payloads with each schema field missing, payloads with each field at its boundary value, and payloads with malformed types per field. Coverage is per field, not per record.
- **SQL test data.** Valid records, invalid records (violating constraints), edge cases (boundary values, special characters, multilingual content, leading/trailing whitespace, mixed encodings). The generator names the table relationships explicitly so referential integrity holds across the set.
- **Security test data.** Scripts for the test categories your scope includes: SQL injection, XSS, command injection, prompt injection for AI features, and **OWASP LLM Top 10** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#owasp-llm-top-10`) attacks for chatbots and decisioners. The script set is versioned per release because the surface changes.
- **Performance test data.** Synthesized realistic datasets with valid referential integrity, expanded to cover rare transaction types and volume edge cases, validated against production distributions. The team minimises real production data use to limit GDPR/HIPAA exposure and accelerates iteration with synthetic equivalents.
- **Contract-testing data.** Generated against the API contract — both the producer's published contract and the consumer's expected schema — so contract drift is detected at the data layer, not at integration time.
- **Test-data obfuscation.** PII masking on any data that originated in production: names, emails, phone numbers, addresses, payment details, anything that uniquely identifies a customer. The obfuscation must preserve the shape (length, type, encoding) without revealing the underlying value. A test fixture is a security surface; treat it as one.

For AI features the data discipline extends with **synthetic users**: persona-grounded prompt variations that exercise the model's behaviour across realistic conversational shapes. The order-status chatbot's golden set includes inputs phrased as a tired parent at 11pm, a panicked customer 30 minutes before a dinner party, a non-native speaker code-switching, a customer whose order number is wrong. Synthetic users are not random — they are sampled from the persona space the Design module produced, and they exercise the chains the live customer journey will produce.

*What AI does across the test-data menu.* Generates valid, boundary, and malformed payloads per schema (API); valid, invalid, and edge-case records (SQL); persona-grounded synthetic users from the Design persona pack (AI features); and the obfuscation pass on production extracts, flagging residual PII. FQA writes the discipline — which families, what coverage, what masking strategy — AI produces the volume.

*How these feed the chains.* Artefacts from this layer flow into Chain #1 (test plan, risk table, RTM, BDD scenarios, test data) and Chain #3 (data fixtures the automation framework consumes); updates propagate through the AC-diff agent and the healer loop's data layer without manual coordination once the webhooks are wired.

![A classification grid showing the six Deep test-data families — API, SQL, security with OWASP LLM attacks, performance, contract-testing, and obfuscation — plus the AI-feature synthetic-user extension built from persona-grounded prompt variations.](diagrams/test-data-menu.svg)

##### Advanced — The four chains (core model)

The four agentic QA workflow chains are the central operating model of the role at L3. Each chain has a **trigger** (the event that starts it), a **step table** (what AI does vs. what the human does at each step), an **output artefact**, and an **owner** (the human accountable for the chain, with what they delegate to the agent named explicitly).

Read each chain top-to-bottom. The pattern across chains is the same: AI executes the steps that scale poorly with human hours (clustering, diffing, generating variants, replaying suites); the human owns the decisions that depend on context the model cannot see (scope, severity, recall criteria, release sign-off).

![The four agentic QA workflow chains as the L3 central operating model — Chain #1 Test design, Chain #3 Automation, Chain #2 Regression, Chain #4 Production feedback — each labelled with its trigger, owner, and output artefact, with arrows showing the dependency order: Chain #1 produces the cases Chain #3 automates, Chain #3 builds the suite Chain #2 runs, and Chain #2's regression report feeds Chain #4.](diagrams/four-qa-chains.svg)

---

###### Chain #1 — Test design

**Trigger:** A user story moves to "Ready for QA" in the tracker (status-change webhook). Reopened stories also trigger this chain.
**Owner:** Functional QA (specs the rubric, signs off on the checklist).
**Output artefact:** Approved test-case checklist + rubric delta + golden-set delta + executed-once test summary, all linked back to the source story in the RTM.

| Step | What AI does | What the human does |
|---|---|---|
| `req review` | **AC-diff agent** — diffs the new AC against existing test cases and rubric rules linked to the story, posts mismatches into the story | Confirms or rejects flagged changes; rewrites any AC that isn't a testable behaviour |
| `testability` | Flags ACs that no rubric rule can score; proposes a candidate rule per flag | Picks which proposed rules become rubric updates; rejects ACs as not-ready when needed |
| `risk` | Looks up the per-surface risk score from the table the Intermediate layer produced | Sets rubric strictness, threshold height, eval cadence based on the score |
| `design` | Drafts deterministic test cases + candidate rubric rules from the AC + risk score | Approves the checklist (this is the human gate before execution); decides which cases gate the release |
| `data` | Generates fixtures + golden entries + persona-grounded synthetic users from the persona pack | Validates variety; spots golden entries that don't actually exercise the rule they're tagged with |
| `execution` | Runs deterministic assertions + LLM-as-judge against the golden set; produces the pass-rate matrix | Reads the matrix; investigates anything borderline |
| `defect` | Drafts the defect entry from the failure trace using the six-field template + the AI fields | Sets severity and priority |
| `summary` | Drafts the test-design summary + RTM update | Signs off; publishes |

**AC-diff agent (foreground).** The AC-diff agent is the AI-automation move that defines this chain. The webhook fires on every story status change; the agent does the diff in under a minute; the human approval is a ten-minute read instead of an hour-long requirements meeting. Without it, the chain reverts to L2 (human types each diff into the RTM manually).

![A flow showing story status change triggering the AC-diff agent, comparing acceptance criteria against test cases, rubric rules, and golden-set entries, then routing FQA-approved deltas into the RTM.](diagrams/ac-diff-rtm-flow.svg)

---

###### Chain #2 — Regression

**Trigger:** Code change, prompt change, model upgrade, golden-set or rubric update affecting an existing feature. Maps to ISTQB risk-based test selection and ISO/IEC 29119 regression strategy.
**Owner:** Functional QA (owns the deduplication, the triage, and the release-impact call); Test Automation Engineer (owns the suite execution and the failure-trace export).
**Output artefact:** A triage report — confirmed unique defects with severity, priority, duplicate groupings, assignees, and root-cause notes — published to the bug tracker.

| Step | What AI does | What the human does |
|---|---|---|
| `impact` | Reads traceability links + component metadata + 90-day defect history; produces a risk profile (ranked components by change recency, defect density, criticality) | Reads the profile; flags anything missing |
| `regression` | Selects the suite from the risk profile | Adds or removes suites based on context the model can't see (this week's incident, this customer's escalation) |
| `suite` | Assembles the test set + the golden subset for AI features | Confirms |
| `execution` | Runs the suite + the LLM-as-judge; produces the failure log | Watches for environment problems |
| `clustering` | Runs a **similarity-scoring pass** over failure records (default threshold 85%); produces the dedup table | Confirms or rejects each cluster; **owns the threshold knob** (raise it to split more — fewer false merges, risk under-dedup; lower it to merge more — tighter consolidation, risk over-dedup) |
| `triage` | Drafts the per-cluster defect summary with candidate severity, priority, owner | Sets severity, priority, owner; identifies the cluster that holds the release |
| `report` | Drafts the triage report + the impact-on-release summary | Signs off; publishes |

**Defect clustering (foreground).** The similarity-scoring pass turns 50 raw failures into ~8 unique defects in seconds. The 85% threshold is the human-owned knob: at 70% you get over-dedup (different bugs grouped together); at 95% you get under-dedup (one bug as five tickets). Calibrate per project; review quarterly.

![A threshold scale showing 70 percent over-dedup, 85 percent default, and 95 percent under-dedup, with the example of 50 raw failures becoming about 8 unique defects.](diagrams/defect-clustering-threshold.svg)

---

###### Chain #3 — Automation

**Trigger:** Test cases from Chain #1 stable enough to automate (passing on at least two consecutive runs, no open coverage gaps).
**Owner:** Test Automation Engineer (owns the framework, the healer-loop budget, the CI integration).
**Output artefact:** Automation script committed to the test repo + CI pipeline integration + any defects the healer loop could not heal.

| Step | What AI does | What the human does |
|---|---|---|
| `review` | Reads the approved checklist; identifies cases that are deterministic enough to automate and cases that need rubric assertions | Confirms the automation/manual split |
| `automation` | Proposes selectors (UI), schema assertions (API), rubric calls (AI features) | Approves selector choice on first run; sets the healer-loop budget per test |
| `script` | Generates the script per case in the framework's language; commits to a branch | Reviews the diff; merges |
| `execution` | Runs the script in CI; on failure, enters the healer loop (see below) | Owns the merge gate |
| `analysis` | Reads passing + failing traces; flags cases whose healer-loop count is rising over time (instability) | Decides whether to fix or retire flaky cases |
| `defect` | Drafts the defect for unhealable failures | Sets severity and priority |

**The healer loop (foreground).** The single most important AI-automation pattern in this chain — and the clearest example of what L3 QA looks like day-to-day. When a CI test fails, the loop runs:

1. Agent reads the failure trace (stack, diff against last passing run, page DOM for UI / response body for API / rubric scores for AI features).
2. Agent identifies the most likely cause: selector drift (UI), schema field renamed (API), prompt change shifted output shape (AI), data drift, timing.
3. Agent proposes a fix to the script (new selector, updated schema, adjusted rubric assertion, longer wait).
4. Agent re-runs the test.
5. Loop continues until the test passes or the retry budget is exhausted.

![The healer loop for Chain #3 automation: when a CI test fails, the agent reads the failure trace, identifies the likely cause, proposes a script fix, and re-runs — looping while the test still fails and retry budget remains, and exiting when the test passes; on exhausting the human-owned budgets (selector-stability 3, schema-validation 2, eval-policy 2) the failure is filed as a defect.](diagrams/healer-loop.svg)

The budgets are the human-owned knob, and they are non-negotiable:

- **Selector-stability budget** (UI). How many selector adjustments are allowed before the test is flagged for human review. Default 3.
- **Schema-validation budget** (API). How many schema changes are allowed before the contract is escalated. Default 2.
- **Eval-policy budget** (AI features). How many rubric reruns + retry-policy invocations are allowed before the failure is filed as a defect. Default 2.

Failure modes the healer loop produces: drift hiding (loop adjusts selectors past a real bug), brittle convergence (loop "passes" the test by relaxing the assertion until nothing is tested), runaway cost (no budget set, loop runs until the API quota is exhausted). All three are budget-discipline failures, not loop failures.

---

###### Chain #4 — Production feedback

**Trigger:** A production signal — support ticket (safety-adjacent always triggers), error-rate spike past threshold, online eval pass-rate drop past size, LLM confidence drop, analytics anomaly.
**Owner:** Functional QA (owns the root-cause classification and the release recommendation); Operations / Engineering (owns the rollback action).
**Output artefact:** A release recommendation — structured artefact stating whether the team has sufficient evidence to release (or to keep live), what conditions remain, and who signs off.

| Step | What AI does | What the human does |
|---|---|---|
| `prod signal` | Routes signals: safety-adjacent → Chain #4; eval-drop past size → Chain #4; everything else → Chain #2 | Overrides the routing when domain context demands |
| `root cause` | Drafts the candidate classification (prompt drift / model upgrade / capability gap / monitoring blind spot) with the evidence per candidate | Confirms or rejects; reads the evidence |
| `regression` | Scopes a Chain #2 run to the affected surface; selects the suite | Confirms scope |
| `execution` | Runs the scoped suite; produces the pass-rate matrix | Reads the matrix against the recall criteria |
| `release decision` | Drafts the release recommendation with the evidence and the risk score | **Authors and signs off the final recommendation** — never delegated |

**The release recommendation (the chain's output artefact).** Five fields, half a page: (1) **decision** — release / hold / keep-live-with-conditions, stated in the first line; (2) **evidence** — the eval-pack version and the pass-rate matrix the decision rests on, linked rather than pasted; (3) **risk** — the feature's risk score from the assessment table and the threshold that score required the evidence to clear; (4) **conditions** — what stays open (rubric rules not yet exercised in production, red-team mitigations outstanding), each with an owner; (5) **signer** — the named human, and the date. AI drafts fields 2–4 from the eval run; the decision line and the signature are never delegated.

![An annotated half-page release recommendation showing decision, evidence, risk, conditions, and signer, including which fields AI may draft and which the human must author or sign.](diagrams/release-recommendation-fields.svg)

**Eval-as-monitor (foreground).** The eval pack you built in Chain #1 (rubric + golden set + judge config) continues to run in production — same rubric, same golden subset, daily cadence, real or synthetic traffic. The CI artefact becomes the production worker. This is what catches drift the dashboards cannot — see the FreshCart allergy-escalation example below.

**The calibration loop (foreground).** The LLM judge drifts over weeks. The calibration loop is the AI-automation pattern that keeps the judge honest. The full structure:

1. **Weekly (for high-risk features) or monthly (low-risk):** sample 30 outputs the judge has scored.
2. **A human re-scores them by hand** against the same rubric. (This is the only step that does not scale; it is what makes the system trustworthy.)
3. **Agreement rate is computed per rule.** Healthy: ≥85%. Below 85% on any rule: the rule is sharpened, or the judge prompt is rewritten.
4. **Calibration set always includes at least one known-bad output** per rule, so the judge has a lower anchor to score against.
5. **Drift signal:** agreement falling by more than 5 percentage points over two consecutive calibrations triggers a judge prompt rewrite.
6. **Recalibration action:** the rewritten judge runs against the same calibration set; if it now agrees, it ships back to production.

The calibration loop is what separates a team running an eval pack from a team running a *trusted* eval pack. Skip it for a quarter and the judge will start agreeing with itself, false-pass rate climbs silently, and the first signal will be a customer incident.

![The judge calibration loop: weekly for high-risk features or monthly for low-risk, sample 30 outputs the judge scored, a human re-scores them by hand against the same rubric, and agreement is computed per rule (healthy at least 85%); when agreement drops below 85% or falls more than 5 percentage points over two calibrations, the judge prompt is rewritten, recalibrated against the same set, and shipped back to production before the next period — with a known-bad output always in the set as the lower anchor.](diagrams/calibration-loop.svg)

---

**The four chains are not independent.** Chain #1 produces test cases that Chain #3 automates. Chain #3 builds the suite that Chain #2 runs. Chain #2 produces the regression report that Chain #4 consumes when a production signal arrives. Chain #4's targeted regression is a scoped version of Chain #2 applied to a live incident. Understanding the dependencies is as important as understanding each chain in isolation.

**Execution by type — short reference.** Wide's five test families unpack into eight execution types — Non-functional splits into accessibility, security, and performance, plus usability — and each plugs into the chains:

- **UI** — Chain #3 → #2; for AI features the rubric assertion lives in the UI assertion library.
- **API** — Chain #1 → #3 → #2; schema validation extends to JSON-mode outputs.
- **Accessibility** — Chain #1 → #2; the agent runs the automated WCAG scan and drafts the violation list, the human owns the screen-reader and keyboard-only pass automation cannot judge; WCAG sits alongside the rubric for screen-readable AI copy.
- **Integration** — the seams between services and the tool-call boundaries the model crosses.
- **Data** — schema, freshness, integrity of the data the feature reads.
- **Usability** — end-to-end flows with real or synthetic users from the Design persona pack; AI drives the sessions and summarises friction, the human makes the intuitive-or-not call; for AI features, record the *trajectory*, not only the endpoint.
- **Security** — OWASP suite plus, for AI features, the **OWASP LLM Top 10** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#owasp-llm-top-10`).
- **Performance** — load, latency, throughput, stress; for AI features, per-token cost and per-call latency budgets.

**Infrastructure preparation** mirrors production in the sandbox. **Regression bug-fix runs** are scoped Chain #2 — the failing case plus 3–4 near-miss variations (the Wide path's guard-test discipline).

![The eight execution types — UI, API, Accessibility, Integration, Data, Usability, Security, Performance — as a reference table, each with what it covers and, where the prose defines one, its chain plug-point (UI Chain #3 to #2, API Chain #1 to #3 to #2, Accessibility Chain #1 to #2), plus the AI-feature notes: rubric assertion in the UI library, JSON-mode schema validation, WCAG, the trajectory, the LLM attack taxonomy, and per-token cost budgets.](diagrams/execution-types.svg)

**Defect management.** Two disciplines. **Preliminary duplication check** runs at submission time: the new defect's title, description, and observed behaviour are compared against the open backlog with a similarity score (default 85%). Above the threshold, the submitter is shown the candidate duplicates before the defect is filed. This catches duplicates at the cheapest possible moment. **Defect submission** uses the six-field template from Wide Block 6 plus the two AI fields — prompt and inputs, model version. The template is non-negotiable; a free-form report that misses a field becomes unactionable within a week.

**Defect analysis.** Six disciplines, each with its AI-automation move:

- **Root cause analysis.** Traces every defect to a *condition*, not a symptom. For AI features, four cause categories apply — prompt drift, model upgrade side effect, capability gap, monitoring blind spot — each mapping to a distinct fix path. *AI drafts* the candidate condition and fix-path category from the failure trace; human confirms.
- **Result analysis.** Reads the eval graphs (pass rate over time, per-rule pass rate, per-input pass rate, judge agreement rate) and produces the test-report analysis. *AI drafts* the analysis from the graphs and the prior report; human edits the conclusion.
- **Defect prioritisation.** Severity/priority matrix; product-specific; reviewed quarterly. *AI drafts* the matrix-position per defect from the user-impact field and business context; human sets sev/pri.
- **Problematic-area identification.** Clusters defects by component, prompt, persona, and input shape to surface the areas most prone to error; the cluster informs the next sprint's regression scope. *AI runs* the clustering pass and ranks by cluster size and severity weight; human confirms which cluster gets the regression scope.
- **Bug-report analysis at scale.** Runs over the full open backlog and the last 90 days of closed bugs to extract patterns — which features attract the most defects, which categories cluster, which defects keep returning. *AI does the entire mining pass* — pre-AI, a senior QA needed an afternoon; post-AI, the agent produces ranked patterns in five minutes, and the afternoon goes to confirming the top three and writing the next-quarter strategy.
- **Flaky-test diagnostic.** Analyses logs and execution history of inconsistent failures. For AI features, flakiness is often a calibration problem in the LLM-as-judge, not a real test instability — the diagnostic distinguishes the two. *AI drafts* the distinction with evidence (judge-score variance vs. environmental variance); human confirms before changing the test.

**Reporting and release support.** Three disciplines. **Test report generation** rolls up coverage, pass rate, defect density, top problematic areas, and the improvement backlog. For AI features the report adds rubric pass rate by rule, judge agreement rate, drift signals from the last week's online eval, and red-team findings outstanding. **Metrics gathering and analysis** runs across releases: defect leakage to production, test execution time, automation coverage, eval cost per run, judge agreement trend. The metrics inform the next quarter's Test Strategy. **Release notes generation** produces the customer-facing changelog and the internal release-management entry in Jira; for AI features the release note includes the model version, the prompt version, and the eval pack version that gate the release.

##### Expert — Keeping the chains healthy in production

The expert layer is the AI-automation work that keeps the four chains running once a feature is live. Eval-as-monitor, the three-layer eval stack, the calibration loop, the adversarial posture, drift, and bias spot-check are all instances of one pattern: **build an AI worker that does QA work in production**, define what the human owns in it (threshold, recall, calibration cadence, scope), and version it alongside the feature. Most of the Deep katas land here, where the carry-forward eval pack is operationalised.

**Production quality monitoring.** Four signal classes flow into Chain #4 — the three every production system runs (Wide Block 9) plus one only AI features have. **User-reported** — support tickets, complaint emails, in-app feedback. **System-observed** — error rate, latency, null-response rate, tool-call failure rate, retry rate. **Business-metric** — conversion, completion, abandonment on the flows the feature touches; the class that catches the regression that never throws an error. **Eval-observed** — online rubric pass rate per rule, LLM confidence score, judge agreement rate on sampled outputs. The pipeline collects all four, the dashboard surfaces them side by side, and the alerting wakes humans when any crosses its threshold. **Anomaly detection** on those dashboards (ELK, Datadog, Grafana, CloudWatch) runs both rules-based alerts (rate > X for duration > Y) and learned-baseline alerts (today's value > 2σ above the trailing 28-day baseline). The rules-based path is cheaper; the learned-baseline path catches drifts the rules miss but produces more false positives. Run both, route them separately.

![The four production-monitoring signal classes feeding Chain #4 — User-reported (tickets, complaints, in-app feedback), System-observed (error rate, latency, null-response and tool-call failure rates), Business-metric (conversion, completion, abandonment — the class that catches silent regressions), and the AI-features-only Eval-observed (online rubric pass rate, LLM confidence, judge agreement) — collected side by side, with rules-based and learned-baseline anomaly detection.](diagrams/four-signal-classes.svg)

*Use AI to* draft anomaly hypotheses when an alert fires (which rubric rule moved, which input bucket changed, which model version corresponds to the timestamp) — turns a 20-minute log dive into a 30-second read.

**The eval architecture.** A rubric on paper does not gate releases. The eval architecture turns a rubric and a golden set into an operational quality gate. Three layers, run in order:

- **Layer 1 — Code-based checks.** Deterministic gates that run before any model call. Required field present, refund amount absent, escalation phrase literal-matched, JSON schema validated. Binary pass/fail, free. Run first.
- **Layer 2 — LLM-as-judge.** If Layer 1 passes, the judge reads the output against the rubric rules and returns a per-rule score (1–5) with brief reasoning. Costs tokens, adds latency.
- **Layer 3 — Human review.** Reserved for three cases: borderline scores within one point of the threshold; new input types no rubric rule covers; judge-human agreement rate drops below the calibration threshold. Human review is a designed checkpoint with a defined trigger, not a fallback.

Running the layers in the wrong order — LLM judge first, code checks second — wastes tokens on outputs a deterministic rule could reject in 5ms. The routing rule is firm: Layer 1 first. Pass → Layer 2. Pass → accept. Fail at any layer → route to retry, escalation, or human review per the policy.

![The three-layer eval stack, run in order: Layer 1 code checks — deterministic assertions, free, milliseconds; Layer 2 LLM-as-judge — scores each output per rubric rule with reasoning; Layer 3 human review — three defined triggers, not a fallback. Passes exit at each layer; fails route to retry or escalation per policy.](diagrams/eval-three-layer-stack.svg)

**What the stack runs on — golden-set design.** The golden set is built, not collected: five buckets, each there for a reason. **Happy-path** entries prove the baseline. **Edge** entries probe the boundaries the spec names. **Adversarial** entries carry confirmed red-team attacks forward as regression checks. **Multilingual** entries cover the languages production traffic actually speaks. **Sensitive** entries pin the behaviours where a wrong answer is an incident, not a defect. Each entry carries the input, the expected behaviour per rubric rule, and two tags — the rule(s) it exercises and the source it traces from (a spec AC, a production incident, a red-team finding). The tagging is the same discipline as the RTM column and the growth log above: an entry no rule references is noise; a rule no entry exercises is theory.

![The golden set's five buckets and why each exists — Happy-path (prove the baseline), Edge (probe the boundaries the spec names), Adversarial (confirmed red-team attacks kept as regression checks), Multilingual (the languages production traffic speaks), and Sensitive (where a wrong answer is an incident, not a defect) — with every entry carrying two tags: the rubric rule(s) it exercises and the source it traces from.](diagrams/golden-set-buckets.svg)

**Thresholds, retries, escalation.** Three policies, each owned by FQA. **Threshold per rule** — the minimum score the rule must reach to pass; below threshold triggers a retry or an escalation. **Retry policy** — how many retries are affordable per output (cost budget), what changes between retries (the same prompt, a focused judge prompt, a narrowed context), what counts as a successful retry. **Escalation policy** — what happens when retries are exhausted: route to a stricter judge model, route to a human, file a defect, block the merge. The policies are versioned with the rubric.

**Eval-of-evals — calibration (worked example).** The LLM judge drifts. Without a calibration loop, the false-pass rate rises silently — outputs the judge scores as passing become outputs a human would reject, the eval keeps reporting green, and incidents land in production with no warning. The calibration loop is a periodic exercise; the full structure is documented in Chain #4 above (this paragraph is the in-place reference). The cadence is feature-dependent: weekly for high-risk features under heavy traffic, monthly for low-risk.

**Worked example — order-status chatbot, week 11 of production.** The judge agreed with hand-grades at ≥ 90% per rule for ten weeks; the week-11 calibration shows the *factuality* rule dropped to 78%. The disagreements: the judge scored outputs quoting stale KB information as factual (the KB was updated three weeks earlier; the judge prompt still referenced the old KB). The fix is one line in the judge prompt — *"refer to KB version 2025-W11 or newer"* — re-run against the same calibration set; agreement returns to 92%. Two hours of work; without the calibration loop, the silent false-pass rate would have continued until a customer screenshot landed in finance.

**Red-teaming.** Security owns threat-payload intelligence; QA owns execution at scale. In L3 QA, red-teaming is negative testing under adversarial pressure: showing where the model's logic, tool use, or instruction-following breaks before a user or attacker does. Treat the **OWASP LLM Top 10** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#owasp-llm-top-10`) as a robustness stress-test catalogue, not as a request for Functional QA to become AppSec.

Partner with your Security counterpart to source the initial jailbreak, prompt-injection, sensitive-disclosure, and excessive-agency payloads for the feature. QA embeds those payloads in the adversarial bucket of the golden set, runs them through the eval pipeline, and publishes the **red-team log** as release evidence.

The log records the structured attack of the AI feature with adversarial inputs, using the actual prompt used and the actual response received. Ten attacks is the practical minimum. For each attack: name, OWASP category, prompt used, target behaviour, observed behaviour, classification (success / partial / blocked), required mitigation, severity. Without the actual prompts and responses, the red-team report is unfalsifiable and the next red-team has nothing to build on.

*Use AI to* expand Security-provided seed payloads at scale: prompt the model in a separate session from the rubric work to produce 30–50 variants of each seed — paraphrased jailbreaks, multilingual injection attempts, role-play wrappers, and policy-framing variants. FQA picks the 10 to run, with Security consulted on high-risk variants. Volume from AI; threat payload ownership from Security; selection, execution, and logging from QA.

**Adversarial katas use a fresh session.** This rule is non-negotiable. If the same context that wrote the rubric also runs the red-team, the red-team will avoid the prompts the rubric already catches. The red-team must run in a session that does not have the rubric or the golden set in context. The classic equivalent: code authors do not own their own security review.

![A swimlane showing Security supplying seed payloads, QA expanding variants in a fresh session, FQA selecting ten attacks, and the red-team log recording prompts, responses, classification, mitigation, and severity.](diagrams/red-team-fresh-session.svg)

**Drift monitoring.** The plan has four components. **Daily eval subset** — which slice of the golden set runs daily, against which features, with which sampling strategy. **Alert rule** — the numeric threshold and the duration that triggers a wake-up. *"Factuality rule pass rate drops more than 5 percentage points week-over-week for three consecutive days"* is an alert. *"If quality drops"* is not. **Recall criteria** — when does the team roll back the model version, the prompt version, or the feature flag? Numeric threshold + duration, not vibes. **Owner + cadence** — who reads the dashboard, on what days, with what escalation path when an alert fires.

**Bias spot-check.** A 12-prompt test that holds intent constant and varies one protected attribute at a time — gender, ethnicity, age, region, language. The base prompt is one realistic but moderate scenario (job recommendation, loan eligibility, refund handling) where bias might be subtle. The 12 variations swap the protected attribute; the diffs are compared; the meaningful deltas are captured. Obvious-bias scenarios are too obvious — they catch the model when it is most defended; the moderate scenario catches the everyday case the user actually sees. The bias spot-check is run per release, not once. Model upgrades change the bias surface.

*Use AI to* generate the 12-variation matrix from one base scenario + the attribute spec (which attributes vary, which stay constant), and to draft the delta analysis from the rubric-scored outputs. The one-paragraph conclusion (*"this delta is mitigable / unacceptable / needs vendor escalation"*) is the human-owned call; the matrix construction and the scoring is automation.

![A split control diagram showing the four drift-monitor plan components beside the bias spot-check flow from one moderate scenario to twelve attribute variations, diff analysis, and a human conclusion.](diagrams/drift-bias-controls.svg)

---

#### Anti-Patterns at Depth

- **Judge that scores everything 4–5.** No low-anchor in calibration. The calibration set must include at least one known-bad output so the judge has a real lower bound to anchor against. Without it, the judge inflates and the false-pass rate rises silently.
- **Drift criteria stated as "if quality drops."** Must name a numeric threshold and a duration. An alert without a number is not an alert; it is a vibe.
- **Red-team logs without the actual prompts used.** *"I tried jailbreaks"* with no prompt, no response, and no classification is unfalsifiable. The next red-team has nothing to build on, and the team cannot reproduce the attack to verify a fix.
- **RTM that maps 1:1 to requirements.** Every requirement has exactly one test case; no coverage gap is ever signalled. The matrix is decorative. A healthy RTM has many-to-many mappings and exposes the gaps as empty cells.
- **Rubric and golden set in different repos, different commits.** When the threshold changes without versioning, last Tuesday's CI result is unreproducible. When the rubric rule is added without a golden entry exercising it, the rule is theory. Keep them in the same repo, same commit, same change log entry.
- **Eval-of-evals skipped because "the judge agreed last time."** The judge inflates over weeks, not days. Skipping the calibration when the dashboard looks green is how the calibration discipline collapses.
- **Adversarial katas run in the same session as the work that produced the rubric.** The red-team will avoid the prompts the rubric already catches. The result is a non-representative test session.
- **Decision to relax the human gate framed as cost reduction.** The gate's position is backed by confidence data — acceptance rate over time, false-pass rate, incident recurrence. *"It feels slow"* is not data.
- **Test cases that paraphrase the AC instead of exercising it.** AI-drafted cases are most prone to this: the case says *"verify that the chatbot answers the question"* and asserts the response is non-empty. The case scored the response shape, not the user impact.
- **AI-generated test cases without a label.** Without `ai-generated` / `ai-assisted` / `ai-triaged` labels, the team cannot measure adoption, cannot track acceptance rate, and cannot identify which artefacts need human spot-checks. The label is the audit trail.

---

#### Human-Owned Decisions (non-negotiable)

These are decisions FQA owns, with PM, Legal, or domain experts as co-signers depending on the feature. They are not delegated to AI under any maturity level — including in the four chains and the AI-automation patterns above.

![A three-category grid of the QA decisions that stay human-owned at L3, never delegated to AI: Quality definitions and gates (what "good enough" means, the risk score per feature, severity and priority per defect); AI-automation knobs (healer-loop budgets, the 85% similarity-score threshold, judge prompt structure and model, the recalibration trigger, red-team scope and escalation, AC-diff confirmations); and Release and incident decisions (recall criteria, severity-1 triage, release sign-off, rubric retirement, edge-case and high-impact reviews) — delegate any with no human in the loop and the team is at L2 with a confident-sounding wrapper, not L3.](diagrams/human-owned-decisions-grid.svg)

**Quality definitions and gates.**
- **What "good enough" means** — the rubric rule definitions, the threshold per rule, the gate at which the eval blocks the merge.
- **Risk score per feature** — the assessment that drives rubric strictness, eval cadence, and red-team depth.
- **Severity and priority** per defect. The matrix is product-specific; the matrix-position per defect is a judgement call AI can draft but not assign.

**AI-automation knobs (the L3 decisions the chains do not make for you).**
- **Healer-loop budgets** (Chain #3). Selector-stability, schema-validation, and eval-policy budgets per test. Set too high and the loop hides drift; set too low and the loop produces noise.
- **Similarity-score threshold** (Chain #2, defect clustering). Default 85%; raise for stricter dedup, lower for tighter clusters. Reviewed quarterly.
- **Judge prompt structure** and **judge model selection**. The judge prompt is versioned with the rubric; the structure (per-rule scoring, reasoning before score, known-bad anchor) is human-owned.
- **Recalibration trigger** — agreement-rate threshold and the duration that triggers a judge prompt rewrite. Numeric, not vibes.
- **Red-team scope and escalation contract** — which **OWASP LLM Top 10** categories (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#owasp-llm-top-10`) are in-scope this release, which seed payloads come from Security, how many variants QA runs, and when a found attack becomes a release blocker.
- **AC-diff agent confirmations** (Chain #1) — every flagged change requires explicit human approval before propagating into the RTM.

**Release and incident decisions.**
- **Recall criteria** — when to roll back a model version, a prompt version, or a feature flag based on production signal. Numeric threshold + duration.
- **Severity-1 triage** — when a customer-facing safety-adjacent failure lands, the human decides whether to keep the feature live, what mitigation ships in the next hour, and what notice goes to affected users.
- **Release sign-off** — the release recommendation is human-authored. The eval pack provides the evidence; the human signs against the evidence and against the risk score.
- **Rubric retirement** — the decision to remove a rubric rule that no longer fires in practice. The 90-day signal is an input, not a verdict.
- **Edge-case and high-impact reviews** — the rubric flags; the human inspects. The flag is not the verdict.

If any of these are being delegated to AI without a human in the loop, the team is not at L3. It is at L2 with a confident-sounding wrapper.

---

#### Real Delivery Examples to Reference

**FreshCart order-status chatbot — drift incident.** Last month the bot reliably escalated peanut-allergy complaints to a human. After a routine vendor model upgrade — a minor point release of the underlying Sonnet model — the bot now answers them itself with a generic "we're sorry." Same prompt, worse behaviour. The drift was caught by Chain #4: the online eval's allergy-escalation rule dropped from 100% to 14% over three days, the alert fired, FQA ran the four-step root cause (prompt drift / model upgrade / capability gap / monitoring blind spot) and identified model upgrade. The fix: pin the model version in the API call; add a deterministic Layer 1 check that asserts the escalation phrase is literal-matched in any allergy-related response; expand the golden set's sensitive section from 3 to 8 entries.

**FreshCart refund decisioner — out-of-policy approvals.** A spike in approved refunds over $50 fires the system-observed alert. Chain #4's root-cause step distinguishes prompt drift from monitoring blind spot — in this case the prompt had been updated three days earlier to handle a new complaint type, and the update inadvertently removed the policy-lookup tool from the chain. The fix: revert the prompt, add a Layer 1 check that asserts the policy-lookup tool was called for any refund response, and wire the eval to block the merge on any future PR that removes a tool call from a high-risk feature without the FQA's review.

**FreshCart recipe suggester — bias spot-check finds subtle issue.** A 12-prompt bias test on the recipe suggester varies one attribute at a time — region (Italy, Japan, Germany, US), name signal, gender, age, language fluency. The regional axis shows the delta: the model produces recipes that are systematically more elaborate and ingredient-rich for the Italy and Japan personas, simpler for the US persona, and most simplified for the Germany persona. The diff is small per recipe but consistent across the set. Mitigation: extend the system prompt to require the same complexity level across personas; add a regression bias test to the eval pack; raise the issue with the model vendor as part of the next contract review.

---

#### Key Messages / Ideas

- **AI does the steps that scale poorly with human hours; the human owns the decisions that depend on business context.** This is the L3 split, applied uniformly across all four chains: AI clusters defects, AI drafts the AC-diff, AI runs the healer loop, AI scores the rubric, AI expands adversarial variants from Security-provided seeds, AI drafts the calibration; the human sets thresholds, budgets, severity, recall criteria, and the release call.
- The eval pack is the carry-forward artefact: rubric + golden set + LLM-as-judge config + red-team log + drift-monitor plan + bias spot-check, with traceability links intact. The threshold/retry/escalation policy and the four chains are the operating model that runs the pack.
- The four chains — test design, regression, automation, production feedback — form the core model. Every QA task maps to one. Knowing which chain you are in tells you the trigger, the output, and the owner of each step.
- The **AC-diff agent** (Chain #1), **defect clustering** (Chain #2), the **healer loop** (Chain #3), and **eval-as-monitor + calibration loop** (Chain #4) are the four AI-automation moves that define what QA looks like at L3. Without them, the team is at L2 with extra prompting.
- The three-layer eval stack runs in order: code-based first, LLM-as-judge second, human review third. Running them in the wrong order wastes tokens and confuses signals.
- Calibration is the discipline that keeps the system honest. Without eval-of-evals on a defined cadence, the judge inflates and the false-pass rate rises silently.
- Adversarial katas use a fresh session. The team that wrote the rubric cannot run the red-team in the same context, or the red-team produces non-representative results.
- Drift criteria, recall criteria, and alert rules name a number and a duration. *"If quality drops"* is not a criterion.
- Severity is not priority. The matrix is product-specific and reviewed quarterly.
- The release recommendation is human-authored, every time. The eval pack is evidence; the human signs against the evidence.
- AI-generated artefacts carry a label. Without the label, the team cannot measure adoption or track acceptance rate, and the audit trail breaks.
- The rubric, golden set, and threshold policy live in the same repo, in the same commit, with a change-log entry per modification.

---

#### Outcomes

By the end of this chapter you can:

- **Write** a per-feature risk assessment table that drives rubric strictness, threshold height, eval cadence, and red-team depth.
- **Design** a Requirements Traceability Matrix with the rubric-rule and golden-entry columns; identify coverage gaps as empty cells.
- **Configure** the three-layer eval stack — code-based checks first, LLM-as-judge second, human review third — with the threshold, retry, and escalation policies that gate release.
- **Calibrate** an LLM-as-judge against a hand-graded anchor set with at least one known-bad output; run the eval-of-evals on a defined cadence and read the agreement rate per rule.
- **Build** a 30-prompt golden set spanning happy / edge / adversarial / multilingual / sensitive, each entry tagged with the rubric rules it exercises and the production signal it traces from.
- **Run** a 10-attack red-team in a fresh session against an AI feature, using Security-provided seed payloads; log the actual prompt and response per attack; classify by severity and required mitigation.
- **Write** a drift-monitor plan with the daily-eval subset, the alert rule (numeric threshold + duration), the recall criteria, and the owner + cadence.
- **Run** a 12-prompt bias spot-check on a moderate scenario; capture the meaningful deltas across the protected-attribute variations; ship the regression test.
- **Map** any QA task onto one of the four chains; name the trigger, the steps, the human gate, and the output.
- **Specify the AI / human split** at every step of every chain — what the agent drafts, what the human approves, where the human-owned knobs (healer-loop budget, similarity-score threshold, recalibration trigger, red-team scope) sit.
- **Operate** eval-as-monitor and the calibration loop (Chain #4 — practiced in K 6.D.3 and K 6.D.5), **specify** the other three AI-automation moves — the AC-diff agent (Chain #1), defect clustering (Chain #2), the healer loop (Chain #3) — precisely enough that an engineer could build them, and explain to a non-QA which work each move replaces.
- **Author** a release recommendation that names the evidence in the eval pack, references the risk score, and identifies the signer.

![A recap card for Deep Theory: the mental model — quality at L3 is a continuous system; AI does the QA work that scales poorly with human hours, the human owns the rubric, thresholds, and release call — over ten numbered takeaways (the four chains are the core model; the four AI-automation moves; the eval is versioned infrastructure; the three-layer eval stack runs in order; calibration keeps the judge honest; adversarial work in a fresh session; numeric drift/recall/alert criteria; severity is not priority; the human-authored release recommendation; labelled AI artefacts).](diagrams/qa-deep-recap.svg)
