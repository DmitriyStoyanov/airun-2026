---
type: module-summary
module: 600-qa
track: wide
prerequisites: [10, 20, 100, 200, 300, 400, 500]
time_minutes: 45
last_reviewed: 2026-06-16
---

# Module 600 — Quality (Wide track summary)

## What this Wide track is about

There are two ways a team ships a feature. The shortcut: build it, click through it
three times, call it done — then lose a sprint when a customer hits a path nobody tried.
The workflow: write down what "working" means, test the risks, log defects a teammate can
reproduce, and ship only when the report says the risk is acceptable. This track teaches the
second way for an AI-enabled team, where AI now drafts the plan, the cases, the data, the
defect, and the report in minutes. The one durable anchor: **AI is the fast first-drafter;
you are the editor with domain context** — it drafts at volume, you own scope, severity, and
the release call. This track is for every role (not only QA), because the whole of QA fits in
one question any role can ask: *what did we test, what did we skip, and how do we know it's
good enough to ship?*

## What you'll learn

- **Write** a one-page test plan — in scope, out of scope, top three risks, entry/exit
  criteria — and challenge what a plan leaves out.
- **Write** acceptance criteria as observable behaviour and outcome, and recognise an AC that
  is a vibe in disguise.
- **Direct** AI to expand five hand-written seeds into ~20 categorised, tagged test cases,
  then force a floor of five negatives and a user-outcome check.
- **Generate** realistic, varied, PII-safe test data across locale, persona, and order shape,
  and document the masking method.
- **Log** a defect with a minimal reproducible step sequence and a severity-and-priority pair
  a teammate can act on without ten Slack messages.
- **Distinguish** a root-cause condition from a symptom, and build a guard test that stops the
  bug returning through a neighbouring case.
- **Read** a test report well enough to weigh it against a release decision, and reject a
  "more testing" backlog item by naming the input that would have caught the defect.
- **Produce** the full Monday-to-Wednesday package — plan, ~20 cases, data, defect log,
  RCA + guard test, one-page report — for your reference case in an afternoon.

## Key concepts & vocabulary

| Term | One-line meaning |
|---|---|
| Test plan | One page: what you'll test, what you won't, the top risks, and the entry/exit criteria. |
| **Acceptance criteria (AC)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`) | The conditions a feature must meet to count as done — written as observable behaviour, not vibes. |
| **Definition of Ready (DoR)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-ready`) | The checklist a story passes before testing starts: testable AC, named risk, test data and environment ready. |
| Smoke / regression / critical-path / edge | The four test buckets — "does it load?", "did anything we shipped before break?", "do the can't-ship-broken flows work?", "uncommon but consequential cases." |
| Severity vs priority | Severity = how bad the bug is when it hits; priority = how soon you fix it. They move independently. |
| RCA (root cause analysis) | Tracing a defect to the *condition* that triggered it, not the symptom the user saw. |
| **Guard test** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#guard-test`) | A test built from the root-cause condition and its variations, so the bug can't return through a neighbouring case. |
| **Traceability** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) | A bi-directional link from requirement → test cases → defects → production signals. |
| Test data | The records a test runs against — realistic, varied across the dimensions that matter, and PII-safe. |
| Anomaly detection | Alerting when a metric crosses a numeric threshold or strays from its historical baseline. |

## Core claims

1. A plan that lists "everything" tests nothing — the four questions (scope in, scope out,
   top risks, entry/exit) *are* the plan, and the plan is honest only when it names what it
   leaves out.
2. Five human seeds beat fifty AI cases: you write the seeds, AI expands them to ~20
   categorised cases in fifteen minutes, then you force at least five negatives — or the suite
   only proves the feature works on inputs that were never going to break it.
3. A test asserts a user-visible outcome, not a response shape — "returns 200 with a non-empty
   body" passes while checkout silently fails to create the order.
4. A root cause names the *condition*, not the symptom; "it is sometimes slow" is an excuse,
   and a guard test built from the condition is what stops the bug returning next sprint.
5. A test report exists to support a decision — if a leader cannot decide whether to ship from
   your one page, the report is too thin; and "more testing" is not a backlog item.
6. Testing stops at release and monitoring takes over; every alert rule names a number and a
   duration, and when the feature itself calls a model, ordinary testing is necessary but not
   sufficient — that is the Deep path.
