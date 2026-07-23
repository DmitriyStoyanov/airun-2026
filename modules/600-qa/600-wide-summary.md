---
type: module-summary
module: 600-qa
track: wide
prerequisites: [10, 20, 100, 200, 300, 400, 500]
time_minutes: 50
page_budget: 1.5-2-a4
last_reviewed: 2026-07-12
---

# Module 600 — Quality · Wide Summary

## In a nutshell

Two teams ship the same feature. One clicks through it three times, sees it work, and calls it done — then loses a sprint two weeks later when a customer hits a half-paid order nobody tried. The other writes down what "working" means, tests the risks, logs reproducible defects, and ships only when the report says the risk is acceptable. That gap is the whole track. The anchor: **AI is the fast first-drafter; you are the editor with domain context.** AI turns a team-week of quality work into about two days, but the three calls that decide quality — what is in scope, how bad a defect is, and whether it ships — stay human. Quality comes after Engineering (Module 500); the Wide path is for every non-QA role.

## Role Context

- **Who it's for.** All learners who are *not* Functional QA or Test Automation Engineers — consultants, PMs/BAs, designers, architects, engineers, data, infrastructure, security, delivery, and management.
- **What the role does.** Frames risk, writes a one-page test plan, turns acceptance criteria into categorised test cases, runs them against realistic data, logs reproducible defects, traces the worst to its root-cause condition, and reports whether the risk is acceptable to ship.
- **Where it sits.** At the junction of every other role. QA receives the spec and acceptance criteria from PM/BA, personas from Design, NFR budgets from Architecture, and the PR record from Engineering; it hands back a rubric, test cases wired into CI, and a release recommendation a PM signs against.
- **The L2 → L3 shift.** The L2 tester runs a one-off eval to convince the team a feature works and the artefacts live as session-by-session drafts; the L3 tester treats the eval as infrastructure — versioned rubric, a growing golden set, a calibrated judge, and a release recommendation anyone can reconstruct.

## Why this matters for you

You may never run a test yourself. But your team ships features you have to spec, build, deploy, sell, or defend in an incident review, and this hour gives you the vocabulary and the questions to do that without taking QA's word for everything. One question runs through all of it: **what did we test, what did we skip, and how do we know it's good enough to ship?** Any role can ask it — and reading a test plan, telling a root cause from a symptom, and weighing a report against your own release decision is what lets you.

![A two-column comparison of the two ways to ship a feature: the shortcut — build it, click through three times, call it done, then lose a sprint two weeks later untangling a half-paid order — versus the workflow — write down what "working" means, test the risks, log reproducible defects, trace the worst to its root cause, and ship only when the report says the risk is acceptable; a footer notes AI compresses the team-week into about two days but leaves scope, severity, and the ship call with a human.](diagrams/wide-summary-week-to-two-days.svg)

## Topic recap

The track runs in ten short blocks — here is each in brief.

- **Risk-based test strategy (Block 1).** The one-page plan answers four questions: what is in scope, what is out and why, the top three risks, and entry/exit criteria. AI drafts it in two minutes; your job is to challenge the scope it picked. The common failure is "in scope: everything," which tests nothing — always name the downstream system the plan leaves out.
- **Requirements validation and acceptance criteria (Block 2).** Good acceptance criteria name observable behaviour and outcome ("the order is created with the paid total, inventory decrements once"), never a vibe like "checkout works." The Definition of Ready is the checklist a story passes before testing starts — clear AC, flagged risk, upstream artefacts ready.
- **Test cases (Block 3).** You write five seeds by hand; AI expands each into a happy / edge / negative trio, giving ~20 categorised, tagged cases in fifteen minutes. You force a floor of five negatives and check that cases name a user-visible outcome, not just a status code. This is the single biggest day-to-day change at L3.
- **Test data (Block 4).** Realistic, varied, PII-safe records — Faker or Mockaroo for the shape, an AI chat for persona and language variation. The dominant failure is data realistic in one dimension and identical in every other; vary locale, persona, and order shape at once, not only the ID.
- **Execution (Block 5).** An AI browser agent drives the cases through the running app and hands back a step trace. Read the trace, not the "passed" summary, and remember that "all green" hides which of the five test families — UI, API, Data, Integration, non-functional — actually ran.
- **Defects you can reproduce (Block 6).** A useful defect report has six fields every time, with steps trimmed to the minimal condition that triggers the failure. Severity (how bad it is when it hits) and priority (how soon you fix it) are independent axes and stay your call — AI drafts the entry, not the sev/pri.
- **Root cause vs symptom (Block 7).** Root cause names the condition, not the symptom — "the payment call carried no idempotency key," not "it is sometimes slow." A guard test built from that condition, plus three or four variations, stops the bug returning through a neighbouring case.
- **Test report and improvement backlog (Block 8).** The report exists to support a ship decision, in six sections — coverage, pass rate, top problem areas, a five-item ranked backlog, residual risk, and a release recommendation. "More testing" is not a backlog item; name which test, against which input, would have caught the defect.
- **Production monitoring (Block 9).** Testing stops at release; monitoring takes over with three signal classes — user-reported, system-observed, and business-metric. Every alert rule names a number and a duration. The business-metric row catches the silent regression that returns a clean 200 while quietly halving checkout completion.
- **Testing AI features — the Deep path (Block 10).** When the feature itself calls a model, ordinary testing is necessary but not sufficient, because the model can answer the same input differently each time and there is no exact output to assert. Five disciplines sit on top — rubric + golden set, LLM-as-judge, red-team, drift monitoring, and bias spot-check — taught in the Deep path.

![A flow of the QA loop: plan → acceptance criteria → cases → data → execute → defect → root cause → report → monitor, drawn as a band where AI drafts every step at volume, sitting under three human-owned gates — scope, severity and priority, and the ship decision — that AI never makes.](diagrams/wide-summary-qa-flow.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| Test plan | One page: what you'll test, what you won't, the top risks, and when testing starts and stops. |
| [Acceptance criteria (AC)](modules/000-glossary.md#acceptance-criteria) | The conditions a feature must meet to count as done — written as observable behaviour, not vibes. |
| [Definition of Ready (DoR)](modules/000-glossary.md#definition-of-ready) | The checklist a story passes before testing starts: clear AC, flagged risk, test data and environment ready. |
| Severity vs priority | Severity = how bad the bug is when it hits; priority = how soon you fix it. Independent axes. |
| RCA (root-cause analysis) | Tracing a defect back to the condition that triggered it, not the symptom the user saw. |
| [Guard test](modules/000-glossary.md#guard-test) | A test written from the root-cause condition and its variations, so the bug can't return through a neighbour. |
| CI gate | The automated checks that run on every change before it merges; the gate blocks the merge until the required suites pass. |
| [LLM-as-judge](modules/000-glossary.md#llm-as-judge) | Using one model to score another model's outputs against a rubric, so hundreds of outputs grade without a human reading each. |

## Key takeaways

1. A plan that lists "everything" tests nothing — the four questions (in scope, out of scope, top risks, entry/exit) *are* the plan, and the honest one names what it leaves out.
2. Five human seeds beat fifty AI cases: you write the seeds, AI expands them, and you force at least five negatives — or the suite only proves the feature works on inputs that were never going to break it.
3. Read the trace, not the summary — "200 tests pass" says nothing about whether the API contract changed underneath, and "all green" hides which test families actually ran.
4. Root cause names the *condition* in one sentence; "it is sometimes slow" is an excuse, not a cause, and a guard test built from the condition keeps the bug from returning through a neighbour.
5. Severity and priority are yours, the ship call is yours — AI drafts the plan, the cases, the data, the defect, and the report at volume, but scope, severity, and "does this ship?" stay human.
