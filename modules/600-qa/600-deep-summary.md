---
type: module-summary
module: 600-qa
track: deep
prerequisites: [10, 20, 100, 200, 300, 400, 500]
time_minutes: 180
page_budget: 2-3-a4
last_reviewed: 2026-06-18
---

# Module 600 — Quality · Deep summary

## In a nutshell

At L2 you write test cases with AI in the loop and run a one-off eval to convince the team a feature works. This Deep track is for the specialists who own quality as their product — Functional QA and Test Automation Engineers, plus the Performance, Security, and Data Quality testers who swap in their own checks. The durable anchor: **quality at L3 is not a final gate before release — it is a continuous system, and the eval is infrastructure**. The [rubric](../000-glossary.md#rubric) is versioned with the prompt that produced it, the [golden set](../000-glossary.md#golden-dataset) grows on a documented cadence, the [LLM-as-judge](../000-glossary.md#llm-as-judge) is calibrated against a hand-graded anchor, and the same pack runs on every change and in production. AI does the QA work that scales poorly with human hours — drafting cases, clustering defects, scoring rubrics, generating attack variants; the human owns the rubric, the thresholds, and the release call. It sits downstream of PM/BA, Design, Architecture, and Engineering, upstream of Data, Infrastructure, and Delivery. The theory runs on an Intermediate → Advanced → Expert arc.

## Role Context

- **Who it's for.** Functional QA and Test Automation Engineer specialists. Performance, Security, and Data Quality testers read for the patterns and swap their own checks for the rubric examples. Anyone running QA on a feature that calls a language model is in scope.
- **What the role does (plain verbs).** Functional QA decides *what* to test — owns acceptance criteria, the risk framing, the rubric, golden-set curation, defect triage, and the release recommendation. The Test Automation Engineer decides *how* the checks run — owns the framework, the CI integration, the three-layer eval stack, the healer loop, and the run instrumentation (cost, latency, pass rate, judge agreement).
- **Where it sits.** Downstream of every other role, at the junction of all of them. You receive user stories and ACs from BA/PM, code and CI access from Engineering, personas from Design, NFR budgets from Architecture, and production signals from Ops; you hand back the rubric, the test cases wired into CI, persona-grounded golden entries, a performance plan, new defects, and the release recommendation a PM signs against.
- **What you don't own.** The acceptance-criteria definition of "good enough" co-signs with PM/Legal; the rollback action belongs to Ops/Engineering; the release sign-off is the call you author but the PM signs against the evidence.
- **The L2 → L3 shift.** From a one-off eval that proves a feature works once to an eval pack that is versioned infrastructure — the rubric moves with the prompt, the judge is calibrated on a cadence, the same pack runs in production as the drift monitor, and every code, prompt, model, and production change triggers a step in one of four agentic workflow chains.

## Why this matters for you

The job changes from "running tests on a feature" to "running a quality system that runs tests on every feature." Non-deterministic outputs, model drift, and failure modes that exist for AI features only break the deterministic playbook: a judge inflates over weeks, a vendor point-release silently stops escalating allergy complaints, a prompt edit drops a policy-lookup tool call, and the dashboards stay green. Every discipline in this track exists to catch one of those before a customer screenshot lands in finance. The Deep theory is the design of that system — built on the universal QA disciplines you already practice (ISTQB test design, ISO/IEC/IEEE 29119-3 test documentation, the ISO/IEC 25010 and 25019:2023 quality models) and extended for the AI surface.

![Eval as a one-off (L2) versus eval as infrastructure (L3) — the same AI feature compared across the rubric, the golden set, the judge, the release decision, and what runs in production.](diagrams/deep-summary-l2-vs-l3.svg)

## Topic recap

The track runs in three layers on an Intermediate → Advanced → Expert arc — read it in chain order, not layer order. Here is each discipline in brief.

- **Test Plan & Test Strategy (Intermediate).** Two artefacts, two scopes: the Plan is per-release (objectives, approach, entry/exit criteria, changes every release); the Strategy is per-product (standards and reusable templates, changes quarterly). For AI features the Plan adds three sections — eval scope, drift-monitor plan, red-team posture — or it describes the deterministic surface and leaves the AI surface implicit.
- **Risk assessment → four knobs (Intermediate).** Two passes before any test design — project-level (regulatory, revenue, trust, safety exposure) and per-surface (blast radius). The output is a one-page table per feature where likelihood × severity sets four controls: rubric strictness, threshold height, eval cadence, and red-team depth. AI drafts the table; the scores stay human-owned because they encode business judgement.
- **Requirements review, DoR, AC-diff agent (Intermediate).** The testability check is sharper for AI features — "the bot is helpful" is not testable; a 3-rule behavioural rubric is. The **AC-diff agent** runs on every story status change, diffs the AC against the linked test cases and rubric rules, and posts mismatches before FQA looks — compressing requirements review from an hour to a ten-minute confirm.
- **Impact analysis & cross-requirement validation (Intermediate).** When a story arrives, map every component, tool call, persona path, and downstream system it touches, with an explicit test-or-skip scope per area — skipping this is how the eval scores green on the model layer while the payments API path silently breaks. Validate new requirements against existing ones in refinement, where a feature that contradicts a standing policy is cheapest to catch.
- **Test Design depth — RTM, BDD, maintenance (Intermediate).** The Requirements Traceability Matrix is the spine, with two extra AI columns — the rubric rule(s) a case exercises and the golden entries it uses; a rule with no entry is theory, an entry with no rule is noise. BDD steps gain explicit rubric verbs; orphan cases are the suite-rot signal; golden-set growth and 90-day rubric-rule retirement are the AI-specific maintenance moves; MR review replays any prompt change against the golden set.
- **Test Data — the six-family menu (Intermediate).** API, SQL, security (incl. [OWASP LLM Top 10](../000-glossary.md#owasp-llm-top-10) for chatbots and decisioners), performance, contract-testing, and PII obfuscation — each with its own coverage discipline. For AI features add persona-grounded **synthetic users** sampled from the Design persona pack. FQA writes the discipline; AI produces the volume.
- **Chain #1 — Test design (Advanced).** Trigger: a story moves to "Ready for QA". Owner: FQA. Eight steps from `req review` to `summary`, with the AC-diff agent at the front and the human design-approval gate before execution. Output: an approved checklist + rubric delta + golden-set delta, all linked to the source story in the RTM.
- **Chain #2 — Regression (Advanced).** Trigger: a code, prompt, model, or rubric change to an existing feature. The **defect-clustering** pass runs a similarity score (default 85%) that turns ~50 raw failures into ~8 unique defects; the threshold is the human-owned knob (lower over-dedups, higher under-dedups). Output: a triage report of confirmed unique defects with severity, priority, and owner.
- **Chain #3 — Automation (Advanced).** Trigger: Chain #1 cases stable on two consecutive runs. Owner: Test Automation Engineer. The **healer loop** reads a CI failure trace, identifies the likely cause (selector drift, schema rename, prompt-shifted output), proposes a fix, and re-runs — bounded by three non-negotiable budgets (selector-stability 3, schema-validation 2, eval-policy 2). Over-budget loops hide drift, relax assertions to nothing, or burn the API quota.
- **Chain #4 — Production feedback (Advanced).** Trigger: a production signal (safety-adjacent always routes here). **Eval-as-monitor** keeps the Chain #1 eval pack running in production; the **calibration loop** re-grades a judge sample by hand to keep it honest. Output: the **release recommendation** — decision / evidence / risk / conditions / signer, where the decision line and signature are never delegated.
- **Execution, defect management & reporting (Advanced).** The four chains are not independent — #1 feeds #3, #3 builds the suite #2 runs, #2's report feeds #4. Around them: eight execution types (UI, API, accessibility, integration, data, usability, security, performance) each plug into named chains; defect management runs a preliminary duplication check and the six-field template plus two AI fields; defect analysis runs six mining disciplines; reporting rolls up rubric pass rate, judge agreement, drift signals, and outstanding red-team findings.
- **Production quality monitoring (Expert).** Four signal classes feed Chain #4 — user-reported, system-observed, business-metric (the class that catches the regression that never throws an error), and the AI-only eval-observed (online rubric pass rate, LLM confidence, judge agreement). Anomaly detection runs both rules-based and learned-baseline alerts, routed separately.
- **The three-layer eval stack (Expert).** A rubric on paper does not gate releases. Three layers run *in order*: Layer 1 code-based checks (deterministic, free, milliseconds); Layer 2 LLM-as-judge (per-rule 1–5 score with reasoning, costs tokens); Layer 3 human review (three defined triggers, not a fallback). Reversing the order wastes tokens on outputs a 5ms rule could reject.
- **Golden-set design (Expert).** The set is built, not collected: five buckets, each for a reason — happy-path (baseline), edge (spec boundaries), adversarial (confirmed red-team attacks kept as regression), multilingual (the languages production speaks), sensitive (where a wrong answer is an incident). Every entry carries the input, the expected per-rule behaviour, and two tags: the rule it exercises and the source it traces from.
- **Thresholds, retries, escalation (Expert).** Three FQA-owned policies versioned with the rubric: the per-rule pass threshold, the retry policy (how many, what changes between retries, what counts as success), and the escalation policy (stricter judge, human, defect, or merge block when retries are exhausted).
- **Calibration — eval-of-evals (Expert).** The judge drifts over weeks; without calibration the false-pass rate rises silently. Weekly (high-risk) or monthly (low-risk): sample 30 scored outputs, a human re-scores by hand, agreement is computed per rule (healthy ≥ 85%), and the set always holds at least one known-bad output as the lower anchor. A drop > 5 points over two calibrations triggers a judge-prompt rewrite.
- **Red-teaming (Expert).** Negative testing under adversarial pressure: Security owns threat-payload intelligence, QA owns the repeatable run and the release evidence. AI expands Security's seed payloads into 30–50 variants; FQA picks ten to run **in a fresh session** that does not have the rubric in context, and logs the actual prompt, response, classification, mitigation, and severity per attack.
- **Drift monitoring & bias spot-check (Expert).** The drift plan names four components — daily eval subset, alert rule (numeric threshold + duration), recall criteria, owner + cadence; "if quality drops" is not an alert. The bias spot-check is a 12-prompt test that holds intent constant and varies one protected attribute on a *moderate* scenario, run per release because model upgrades change the bias surface.

![The four agentic QA chains as the L3 operating model — each with its trigger, owner, output, and AI-automation move, and the dependency order that links them.](diagrams/deep-summary-four-chains.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [Eval Pack](../000-glossary.md#eval-pack) | The six versioned files — rubric, golden set, judge config, red-team log, drift plan, bias spot-check — that carry forward. |
| [Rubric](../000-glossary.md#rubric) | The behavioural rules an output is scored against, versioned with the prompt that produced it. |
| [Golden set](../000-glossary.md#golden-dataset) | The curated input set the eval runs on, grown on a documented cadence from incidents and red-team findings. |
| [LLM-as-judge](../000-glossary.md#llm-as-judge) | A model that scores an output against the rubric rules, calibrated against a human anchor. |
| RTM | Requirements Traceability Matrix — the spine mapping requirements to test cases, rubric rules, and golden entries. |
| AC-diff agent | The Chain #1 agent that diffs a changed AC against linked cases and rubric rules on every status change. |
| Healer loop | The Chain #3 loop that reads a CI failure, proposes a script fix, and re-runs within a fixed retry budget. |
| Defect clustering | The Chain #2 similarity-scoring pass (default 85%) that dedups raw failures into unique defects. |
| [Red-team log](../000-glossary.md#red-team-log) | The release-evidence record of each adversarial attack: prompt, response, classification, mitigation, severity. |
| [Drift-monitor plan](../000-glossary.md#drift-monitor-plan) | The four-part plan — daily subset, alert rule, recall criteria, owner + cadence — that runs the pack in production. |
| [Bias spot-check](../000-glossary.md#bias-spot-check) | A 12-prompt test varying one protected attribute on a moderate scenario, run per release. |
| [OWASP LLM Top 10](../000-glossary.md#owasp-llm-top-10) | The robustness stress-test catalogue QA seeds the adversarial bucket from. |

## Key takeaways

1. The four chains — test design, regression, automation, production feedback — are the core model; every QA task maps to one, and knowing the chain tells you the trigger, the output, and the owner of each step.
2. The four AI-automation moves define L3 QA — the AC-diff agent (Chain #1), defect clustering (Chain #2), the healer loop (Chain #3), and eval-as-monitor plus the calibration loop (Chain #4); without them the team is at L2 with extra prompting.
3. The eval is versioned infrastructure — the rubric, golden set, and threshold policy live in the same repo, same commit, with a change-log entry per modification; split them and last Tuesday's CI result is unreproducible.
4. The three-layer eval stack runs in order — code checks first, judge second, human review third; reversing it wastes tokens on outputs a deterministic rule rejects in 5ms.
5. Calibration keeps the system honest — without eval-of-evals on a cadence, with a known-bad output as the lower anchor, the judge inflates and the false-pass rate climbs silently until a customer incident.
6. Numbers, not vibes — drift criteria, recall criteria, and alert rules name a threshold and a duration; severity is not priority; and the human-owned knobs (healer-loop budgets, the 85% clustering threshold, the recalibration trigger) are set, not defaulted.
7. The boundary stays human — the rubric definition, the risk score, severity, recall criteria, and the release sign-off are human-authored; the eval pack is evidence, the human signs against it, and every AI-generated artefact carries a label or the audit trail breaks.
8. Adversarial work runs in a fresh session — the context that wrote the rubric cannot run the red-team, or the red-team avoids exactly the prompts the rubric already catches.
