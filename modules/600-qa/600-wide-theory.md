### 1.1 — Wide Theory

This section is QA literacy for every role — what to ask, and what to own, now that AI does the drafting. AI has turned a team-week of quality work into about two days: hand it a spec on Monday and by Wednesday you have a risk-ranked plan, ~20 categorised test cases, 15 realistic data records, an executed defect log, a root-cause analysis with a guard test (the test that pins the fix in place), and a one-page report.

What AI does **not** do is make the three calls that decide quality: **what is in scope, how bad a defect is, and whether it ships.** Those stay with a human — which is what makes this *editing* work, not typing work.

You may never run a test yourself. But your team ships features you have to spec, build, deploy, sell, or defend in an incident review, and this section gives every role the vocabulary and the questions to do that without taking QA's word for everything.

One question runs through all of it:

> **What did we test, what did we skip, and how do we know it's good enough to ship?**

That is the whole of QA in one line — and any role can ask it.

---

#### Why This Matters for You

There are two ways a team ships a feature.

**The shortcut.** Someone builds it, clicks through it three times with the inputs on hand, sees it work, calls it done. The story merges. Two weeks later a customer hits a path nobody tried — a half-paid order, a delivery slot in a timezone the form mishandled — and the team spends a sprint untangling what actually shipped.

**The workflow.** Someone builds the same feature, writes down what "working" means, lists the risks worth testing, runs the cases — happy paths, edges, and the failures that lose money — logs each defect so a teammate can reproduce it, traces the worst one to the condition that caused it, and ships only when the report says the risk is acceptable. When the half-paid order shows up, it goes into the suite and the next regression catches it.

The difference is not talent. It is whether anyone on the team can say what "good" looks like and show that the feature met it.

![A two-column comparison of two ways to ship a feature: the shortcut — build it, click through three times on the inputs on hand, call it done, ship, and two weeks later lose a sprint untangling a half-paid order — versus the workflow — write down what "working" means, list the risks worth testing, run the cases and log reproducible defects, trace the worst to its root-cause condition, ship only when the report says the risk is acceptable, and feed the half-paid order into the suite so the next regression catches it.](diagrams/two-ways-to-ship.svg)

**L3** changes the *speed*, not the *judgement* — that still belongs to a human. One case sits outside this chapter: when the feature under test is *itself* an AI feature, like a chatbot or a "summarise this" button, testing it needs extra disciplines — the Deep path, Block 10.

---

#### Terms used in this section

Each term is defined in full in the course Glossary (Learn portal or curriculum repo: `./modules/000-glossary.md`).

| Term | One-line meaning |
|---|---|
| **Test plan** | One page: what you'll test, what you won't, the top risks, and when testing starts and stops. |
| **Acceptance criteria (AC)** | The conditions a feature must meet to count as done — written as observable behaviour, not vibes. |
| **Definition of Ready (DoR)** | The checklist a story passes before testing starts: clear AC, named user, sized, test data and environment ready. |
| **Smoke / regression / critical-path / edge** | Four test buckets. Smoke = "does it load?"; regression = "did anything we shipped before break?"; critical-path = "do the flows we can't ship broken still work?"; edge = "uncommon but consequential cases." |
| **CI / CI gate** | The automated checks (build, tests, lint) that run on every change before it merges — *continuous integration*; the *gate* blocks a merge until the required suites pass. |
| **Severity vs priority** | Severity = how bad the bug is when it hits. Priority = how soon you fix it. Not the same — a homepage typo is low severity, sometimes top priority. |
| **RCA** (root cause analysis) | Tracing a defect back to the *condition* that triggered it, not the symptom the user saw. |
| **Guard test** (a.k.a. regression test for a defect) | A test written from the root-cause *condition* (not only the failing input) and repeated across its variations, so the bug can't return through a neighbouring case. |
| **Traceability** | A bi-directional link from a requirement → the test cases that prove it → the defects they surfaced → the production signals that followed. |
| **Anomaly detection** | Alerting when a metric crosses a numeric threshold or strays far from its historical baseline — error rate, latency, conversion. |
| **Test data** | The records a test runs against — realistic, varied across the dimensions that matter, and PII-safe (personally identifiable information obfuscated). |

---

#### Goal

Build cross-role literacy in AI-assisted quality work. By the end you can read a one-page test plan and challenge what it leaves out, log a defect a QA partner can reproduce without ten Slack messages, tell a root cause from a symptom, and read a test report well enough to weigh it against your own release decision.

**The superpower this chapter sets up.** After Wide, you can take a feature spec on Monday morning and produce that full Monday-to-Wednesday package — the six artefacts above — work that used to take a team-week. The point is not to make you a tester; it is to show how AI rewrites what QA looks like, and what stays with you, because no model can decide it for you.

#### Time

~50 min.

#### Audience

All learners who are *not* Functional QA or Test Automation Engineers — consultants, PMs/BAs, designers, architects, engineers, data, infrastructure, security, delivery, and management. QA specialists can read this as a refresher; the depth lives in Deep Theory.

#### Prerequisites

Onboarding (010), Fundamentals (020), Consulting & SME (100), PM/BA (200), Design (300), Architecture (400), and Engineering (500) completed. Useful upstream artefacts: the spec-package from PM/BA (acceptance criteria), personas from Design (real input shapes), the Architecture Context Pack with NFR budgets from Architecture (latency, cost, error-rate limits), and the PR record from Engineering (what the code change was meant to do).

---

#### Must Cover

> **AI is the fast first-drafter; you are the editor with domain context. A team that cannot say what "good" looks like ships on a vibe — fast, and at scale.**

AI now drafts the plan, the cases, the data, the defect, the clusters, and the report in minutes, not days. The three calls it cannot make — what is in scope, how bad a defect is, and whether it ships — stay human.

> 📎 **EPAM anchor.** Run the drafting work in this section on the approved GenAI stack — **EPAM DIAL** (the EPAM-provisioned multi-model gateway, with Claude, GPT, and Gemini behind one endpoint) or **CodeMie** (`codemie-claude`). The test plan, the cases, and the report are shared delivery artefacts the EPAM GenAI policy expects to be versioned with the work — not private notes in someone's inbox.

The ten topics walk one feature through the test cycle and past release. The first eight take it from plan to report; the ninth is what happens after you ship; the tenth covers what changes when the feature is itself an AI feature.

- **Risk-based test strategy** — the one-page plan: in scope, out of scope, top-three risks, entry/exit criteria.
- **Requirements validation and acceptance criteria** — ACs that name observable behaviour, not a wish; the Definition of Ready.
- **Test cases** — five human seeds (base test scenarios you write by hand), AI-expanded into a categorised, tagged suite with a hard floor of five negatives.
- **Test data** — realistic, varied, PII-safe records that change on every axis, not only the ID.
- **Execution** — AI-browser-driven runs (agents that operate the UI under plain-English instructions and return a step trace), and the five families every "it's all green" claim hides: UI, API, Data, Integration, and Non-functional.
- **Defects you can reproduce** — the six-field report and the minimal-step reproduction sequence that turns a story into a defect.
- **Root cause vs symptom** — naming the *condition*, not the symptom, and the guard test that pins it.
- **Test report and improvement backlog** — coverage, pass rate, problem areas, and a backlog a leader can act on.
- **Production monitoring** — dashboards, logs, anomaly detection, and alert rules that name a number and a duration.
- **Testing AI features (the Deep path)** — when the system under test calls a model, ordinary testing is necessary but not enough; rubric, eval, red-team, drift, and bias are the Deep specialism.

---

#### Key Messages / Ideas

- One model runs through every block: AI proposes the plan, the cases, the data, the defect, the clusters, and the report at volume; the human owns scope, severity, and the release call.

![The L3 division of labour in QA: AI drafts at volume — test plans, test cases, test data, defect entries, defect clusters, and reports — while the human owns the judgement calls: scope (in and out), severity and priority, what gates the release, and the ship decision.](diagrams/ai-drafts-human-decides.svg)

- A plan that lists "everything" tests nothing. The four questions — scope in, scope out, top risks, entry/exit — *are* the plan. AI drafts them in two minutes; you challenge what it picked.
- Acceptance criteria name observable behaviour and outcome, never a vibe and never only an exact string. *"Checkout works"* cannot be tested; *"the order is created with the paid total and inventory decrements once"* can.
- Five human seeds beat fifty AI cases. You write the seeds; AI expands them to ~20 categorised cases in fifteen minutes; then you force at least five negatives — or the suite only proves the feature works on the inputs that were never going to break it.
- Test data that is realistic in one dimension and identical in every other passes the tests the real world fails. Vary locale, persona, and order shape, not only the ID.
- An AI browser agent runs the suite and hands back a step trace — read the *trace*, not the "passed" summary, and remember that "all green" hides which of the five test families (UI, API, Data, Integration, non-functional) actually ran.
- A defect nobody can reproduce is a story, and no engineer can write the failing test from it. Trim the reproduction steps to the minimal condition that triggers the failure. AI turns the two-paragraph rant into the six-field entry in seconds; severity and priority stay your call.
- Root cause names the *condition*, not the symptom. *"It is sometimes slow"* is an excuse; *"the payment call carried no idempotency key"* is a cause — and the guard test built from the condition stops the bug returning through a neighbour.
- "More testing" is not a backlog item. It is an admission that no one has named which test, against which input, would have caught the defect.
- A test report exists to support a decision, not to inform. If a leader cannot decide whether to ship from your one page, the report is too thin.
- Testing stops at release; monitoring takes over. Every alert rule names a number and a duration — *"if quality drops"* is not a rule.
- Every role has a different highest-impact point in quality work, and **engineers own the most**: the CI gate, the automated suite, and the guard test that lands in the same PR as the fix.
- When the feature under test is itself an AI feature, ordinary testing is necessary but not sufficient — rubric, eval, red-team, drift, and bias are the Deep path.

---

#### Structure (Per-topic context blocks)

The running example throughout this section is **FreshCart** — a fictional online grocery-delivery app with three features at different risk levels:

- **Checkout & payment** — takes the customer's money and schedules fulfilment. *High risk:* a defect loses revenue or double-charges.
- **Delivery-slot booking** — reserves a time window for store pickup or home delivery. *Medium risk:* individual mistakes are recoverable.
- **Product catalogue & descriptions** — shows items, prices, and copy. *Low risk:* reviewed before customers see it.

You do not need to memorise these. Each block reintroduces the one it leans on. FreshCart is a teaching illustration; in the katas you apply these concepts to your chosen reference case — Meridian (Case A) by default.

##### Block 1 — Risk-based test strategy in one page

Hand the spec, the risk register, and last release's defect log to an AI chat: a draft one-page test plan comes back in two minutes. Your job is to challenge the scope it picked — which risks it missed, which downstream system it left in-scope, which entry/exit numbers are too soft — not to author from a blank page. The plan is yours; the typing is not.

A useful test plan fits on one page and answers four questions. **What is in scope. What is out of scope** — and why. **The top three risks** if the in-scope work goes wrong. **Entry and exit criteria** — the conditions under which testing starts and ends.

![An annotated anatomy of the one-page test plan: four labelled rows — In scope, Out of scope and why, Top three risks, and Entry and exit criteria — with a callout for what each answers, and a footer noting what does not belong on it (every test case, a Gantt chart, every stakeholder's name).](diagrams/test-plan-one-pager.svg)

For FreshCart's checkout, a one-page plan looks like this:

> **In scope.** The cart, the payment step, the order-confirmation write, and the inventory decrement they trigger. End-to-end runs across the priority browsers and one mobile profile.
>
> **Out of scope.** The downstream payments provider (covered by their own integration tests last sprint). The marketing email sent after purchase. The warehouse-picking system.
>
> **Top three risks.** (1) Customer is charged but no order is created — direct revenue and trust loss. (2) Inventory decrements twice on a retry — overselling. (3) A partial-payment failure leaves the cart in a state the customer cannot recover from.
>
> **Entry criteria.** Build deployed to the QA environment; payment sandbox loaded with test data; last release's defect log attached.
>
> **Exit criteria.** Pass rate ≥ 95% on critical-path; zero open severity-1 defects; sign-off from the feature owner.

Notice what the plan does not contain: a list of every test case, a Gantt chart, every stakeholder's name. None of those help anyone decide whether to ship. The four questions do.

**The most common failure** at this stage is "in scope: everything." When you see that on a plan, ask which downstream system the team is *not* exercising. There is always one — the payments provider, the auth layer, the analytics pipeline. The plan is honest only when it names what it leaves out.

**For engineers:** the in-scope list is also your CI-gate scope — the suites that must pass before merge. If the plan calls checkout critical-path, the checkout suite blocks the merge.

**You own:** scope, out-of-scope, and the entry/exit numbers (pass-rate threshold, open-defect count, who signs off). Those are calls only someone with context — and skin in the release — can make. AI proposes; you decide which proposals survive contact with the actual business.

##### Block 2 — Requirements validation and acceptance criteria

Paste thirty user stories into a chat and ask the model to flag every AC that doesn't name an observable behaviour, ranked by how much rework each will cause in test. A ranked list comes back in under a minute — work that used to mean a forty-minute solo read-through by the QA lead. The list is a starting hypothesis; read into the top five and confirm.

A test that runs against an unclear requirement produces an unclear result. Good acceptance criteria name **behaviour and outcome**, not vibes. Compare:

> **Bad AC.** *"Checkout works."*
>
> **Good AC.** *"On a successful payment, the order is created with the paid total, inventory decrements exactly once, and the customer sees a confirmation that names the order number; on a declined payment, no order is created and the cart is preserved."*

The bad version cannot be tested — two engineers build two different things from it. The good version is something a test can check and a human can read at a glance.

The check before testing starts is the **Definition of Ready**. A story is ready for QA when (a) the AC names observable behaviour, not a wish; (b) the risk is flagged on the story — revenue, regulatory exposure, customer-facing or not; (c) the upstream artefacts the test plan depends on are available — the API contract, the prepared test data, the personas.

Hand a feature to QA without those three and you get back tests that score the wrong thing. The story passes, customers still hit the bug, and the post-mortem traces back to a vague AC nobody questioned at refinement.

![A before/after transformation of an acceptance criterion: the vibe version "Checkout works" (no test can check it — two engineers build two different things) becomes an observable-behaviour version naming the paid total, a single inventory decrement, the confirmation with the order number, and the declined-payment path; below, the Definition of Ready's three gates — observable behaviour named, risk flagged on the story, and upstream artefacts ready (API contract, test data, personas).](diagrams/acceptance-criteria-before-after.svg)

**Make it recurring.** Wire the audit prompt into a scheduled action — on every story status change, the agent diffs the AC against the test cases linked to the story and flags drift from testable behaviour.

**You own:** which flags become refinement blockers, and which are accepted as known soft spots.

##### Block 3 — Test cases: from seed list to AI-expanded suite

You write five **seeds** by hand — base test scenarios, the high-level business flows. AI expands each into a happy / edge / negative trio of full test cases. You ship **~20 categorised, tagged test cases in fifteen minutes — work that took a half-day before.** This is the single biggest day-to-day change in what QA looks like at L3 — the centre of gravity for the rest of this section.

The mental model again: **AI is the fast first-drafter; you are the editor with domain context.** The model has read more software and more test suites than you ever will, so it produces permutations you would not have written — but it does not know which matter for *this* feature, on *this* release, with *this* risk profile. That part lives with you.

**The workflow:**

1. Write five seeds by hand. Two happy paths, two known failure modes, one edge case. Each seed is one sentence — *"Customer adds one in-stock item, pays with a saved card, gets a confirmation that names the order number."*
2. Prompt the model: *"For each seed, generate one happy-path variation, one edge-case variation, one negative variation. Tag each with category (smoke / regression / critical-path / edge) and priority (1–4). Output as a Markdown table."*
3. Read the output. Delete the obviously wrong ones. Dedupe near-duplicates. Re-tag the ones the model mis-categorised.
4. Force the negative-count floor. If fewer than five of the survivors are negatives, prompt again: *"Generate five more negatives, each exercising a different failure mode. Include at least one partial-failure recovery case."*
5. Save the file. Move on.

Around twenty cases, fifteen minutes, one human pass. The same suite written from scratch is a half-day for a senior QA and a day for a junior.

![A two-lane swimlane of the seed-to-suite workflow: the human writes five seeds (two happy, two failures, one edge); the AI expands each into a happy/edge/negative trio tagged by category and priority; the human deletes wrong cases, dedupes, re-tags, forces at least five negatives, and saves — about twenty categorised cases in fifteen minutes.](diagrams/seed-to-suite-flow.svg)

**The failure modes have not gone away — they have moved:**

- **Happy-path bias.** AI prefers writing test cases that pass. Left alone it gives you twenty variations on "valid input, correct output." A useful suite needs at least five explicit negatives — inputs the system must reject, error states the user must see, partial failures it must recover from. Force the count in the prompt; do not hope the model finds it on its own.
- **Tests that score response shape, not user outcome.** A test that says "the page returns 200 with a non-empty body" passes when checkout silently fails to create the order. When you read AI-drafted cases, check that at least half of them name a user-visible outcome (*"the order appears in the customer's history with the paid total"*), not only a status code.
- **AI inventing requirements.** Sometimes the model writes a case for behaviour the AC did not specify and the team never agreed to ship. *"Customer can split payment across two cards"* — sounds reasonable, but only if that is in scope this release. Cross-check the survivor list against the AC and the test plan. Anything the AC did not promise gets deleted or escalated, not silently kept.

**For engineers:** these cases are the spec for the automated suite you write next. A case that names a user-visible outcome converts cleanly into an assertion; one that names only a status code does not.

**You own:** which negative cases matter for this feature (only you know the production patterns the model has not seen), the tag taxonomy, and the case that gates the release. The model drafts; you decide which drafts run.

##### Block 4 — Test data essentials

Realistic, varied, PII-safe test data — **fifteen records, ten personas, four locales — in fifteen minutes.** Faker and Mockaroo cover the *shape* of the data (valid names, emails, postcodes, order IDs). An AI chat covers the *language and persona variation* the shape generators cannot — a panicked customer, a non-native speaker mixing two languages, a typo-prone late-night order, a calm B2B buyer. The combination is the new floor; pre-AI, you got one of the two and shipped.

**The recipe:**

1. **Field shapes.** *"Give me 15 customer records as JSON: realistic names from 4 locales (IT, DE, JP, US), valid emails, valid postcodes, 3–5 prior orders each, payment-method variety across the records."* Faker / Mockaroo can also produce this; pick whichever your team uses.
2. **Behaviour variations.** *"For the delivery-slot booking feature, produce 10 booking requests, each in a distinct voice: tired parent, formal B2B buyer, non-native speaker mixing English and Italian, typo-prone, last-minute, careful planner, repeat customer, first-timer, mobile-on-the-go, accessibility-reliant. Each tagged with persona."*
3. **Combine and dedupe.** Cross the 15 records against the 10 voices to get the inputs your cases need. Drop the combinations that do not make sense (the B2B buyer is probably not a last-minute tired parent).
4. **Mask PII.** Run a single pass — *"Replace any real-looking name or email with a `fake-name-N@example.com` style; flag anything that could match a real customer."* Document the masking method in a one-line note. That note is what audit asks for; not having it is what gets cited in the breach review.

**Useful test data has three properties.** **Realistic** — it matches the shape and distribution of production data, not made-up shapes nobody hits. **Varied** — at least three or four field combinations a real user might produce, not the same record cloned ten times. **PII-safe** — names, emails, phone numbers, addresses are obfuscated; the test data does not become the next breach.

**The dominant failure mode** is data realistic in one dimension and uniform in every other: ten records with believable names and emails, but every order has the same three items, every delivery address the same city, every payment method the same card type. The tests pass because the system was never asked to handle anything else. The recipe above attacks this directly — varying language, persona, locale, and order shape at once, not one at a time.

![The three properties of useful test data as three cards — Realistic (matches the shape and distribution of production data, not made-up shapes nobody hits), Varied (three to four field combinations a real user might produce, not one record cloned ten times), and PII-safe (names, emails, phones, and addresses obfuscated so the test data doesn't become the next breach) — over the dominant failure mode: data realistic on one axis but identical on every other, fixed by varying locale, persona, and order shape at once, not only the ID.](diagrams/test-data-properties.svg)

**Tools by category.** `Faker` libraries (free, run locally) and `Mockaroo` (free tier, web-based) for shape. Any approved AI chat for persona-grounded variation, under explicit instruction to vary structure as well as values.

**You own:** which field combinations matter for this feature — only you know the production patterns worth varying — and whether the masking method satisfies your audit. AI generates the volume; you decide what counts as realistic here.

##### Block 5 — Execution: AI browser agents and the five families

An AI browser agent drives your test cases through the running app — opening pages, filling forms, asserting visible text — under plain-English instructions, and hands back a step trace you can paste into the defect log. Pre-AI, the same run needed either a hand-coded browser-automation script (Selenium) or a manual session that left no reusable trace. The agent gives you both the run and the reproduction.

**Browser-driven execution.** For UI work, AI browser agents — Claude Desktop or Cursor with the Playwright MCP (Model Context Protocol) server — operate the running app from instructions like *"open the cart, add the kettle, pay with the test card, and confirm the order number appears on the confirmation screen."* The agent navigates, captures screenshots, and reports each step. Setup is a one-time ten-minute install; the steps live in the Wide kata series → *Setup, one-time (before Kata 6.W.4)* (**600-QA:Wide:Katas**, curriculum repo: `./modules/600-qa/600-wide-katas.md`).

**Read the trace; do not trust the summary.** The agent's summary says "passed"; the step output shows the page returned a redirect and the agent stopped before the assertion ran. The trace is the evidence; the summary is a claim. Reading the steps is the new version of watching the screen.

**The five families** are a memory aid, not a formal taxonomy. In ISTQB (International Software Testing Qualifications Board) terms they mix test *layers* (UI, API, Data), a *level* (Integration), and a *type* (Non-functional). None changed by AI, and "everything is green" hides which of them actually ran:

- **UI** — clicks, layouts, screens; the customer's direct experience.
- **API** — service contracts, request/response, database side effects.
- **Data** — the records the system reads and writes.
- **Integration** — the seams between services.
- **Non-functional** — performance, accessibility, security.

![The five test families as five cards — UI, API, Data, Integration, and Non-functional — each with its scope, noting that none changed with AI and that "200 UI tests pass" says nothing about whether the API contract changed underneath.](diagrams/five-test-families.svg)

A *"200 UI tests pass"* report tells you nothing about whether the API contract changed underneath.

**For engineers:** these runs become CI jobs. A failing browser-agent run blocks the merge the same way a failing unit test does, and the step trace attaches to the defect automatically — no separate repro write-up.

**You own:** which cases run first (the priority ranking pays off when you cannot run all of them), what a borderline result means, and — with an engineer — whether a flaky run is a real defect or an environment problem. AI runs the suite at speed; you decide what the result means.

##### Block 6 — Defects you can reproduce

A bug logged as a two-paragraph Slack rant is a bug nobody can act on. Hand that rant to the model and ask it to rewrite it as a six-field defect entry, flagging any field the rant didn't capture: ten seconds later you have a structured defect and know exactly which evidence you still need. AI did not eliminate the discipline of defect logging — it eliminated the typing.

A defect that nobody else can reproduce is not a defect. It is a story. A useful defect report has **six fields, every time:**

- **Title** — a one-line summary that names the user impact, not the symptom. *"Customer charged but no order created on payment retry"* beats *"weird behaviour."*
- **Steps to reproduce** — numbered, minimal. Trim the steps until removing one more would lose the condition. If you are at ten steps, you are probably reproducing a workflow, not a condition — drill down to the specific state that triggers the failure.
- **Expected result.**
- **Actual result.**
- **Severity** — how bad it is when it hits (1 = blocker, 4 = cosmetic).
- **Priority** — how soon you fix it (1 = now, 4 = whenever).

Severity and priority are not the same. A typo on the homepage is severity 3 (minor) and sometimes priority 1 (executives noticed). A rare edge case that corrupts a customer's order is severity 1 and sometimes priority 3 (one customer per month). When the two get conflated, the wrong things ship and the wrong things get patched at midnight.

![A severity-by-priority plane: severity (1 blocker to 4 cosmetic) on the vertical axis, priority (1 now to 4 whenever) on the horizontal. A homepage typo sits at severity 3 / priority 1; a rare order-corrupting edge case at severity 1 / priority 3 — opposite corners, so the two axes move independently.](diagrams/severity-vs-priority.svg)

**For engineers:** a minimal, reproducible step sequence is what lets you write the failing test *before* the fix. If you cannot trim the steps to a condition that fits in one test setup, push the defect back until the condition is pinned down.

> When the surface under test is an AI feature, two more fields belong on the report — the exact prompt and inputs, and the model version — so the defect is reproducible after the model is swapped. That discipline, and the rest of AI-feature testing, is the Deep path (Block 10).

**You own:** severity and priority. They are judgement calls AI cannot make for you — they depend on business context (the executive who saw the typo, the customer segment hit by the rare edge case) the model has no access to. Use AI to draft the entry; do not let it assign sev/pri.

##### Block 7 — Root cause vs symptom; guard tests

One root cause often hides behind a dozen different defect titles. To surface it, give the model the last 30 defect titles and ask it to cluster them by candidate root cause — payment retry, stale inventory read, UI race, infra timeout — ranked by frequency. In two minutes you have 2–3 candidate conditions to investigate. The clusters are hypotheses, not conclusions; read into the top two and confirm or reject against the actual defects. Pattern-mining that took a senior QA an afternoon now takes ten minutes — and the afternoon goes to the confirming read.

A bug is the symptom. The root cause is the condition that made the bug possible.

When FreshCart double-charges on a retry, the *symptom* is "two charges, one order." The *root cause*: the payment call carried no idempotency key — a unique token sent with the call so a retried request counts only once. Without it, a network retry submitted the charge twice, while the order-write deduplicated on order ID and created only one order. The fix is not "add a loading spinner so the customer does not click twice" — it is an idempotency key on the payment call and a reject on any duplicate key.

The test that proves the fix worked is a **guard test** (often called a regression test for a defect in standard QA practice). It uses the original failing input *plus* three or four variations on the same condition — a different payment method, a slow network, a double-click, a retry after a timeout. If only the original input is in the test suite, the bug will return through one of the variations next sprint. Generate them from the condition: *"Generate 6 guard-test variations that exercise this condition without reusing the original failing input."* Keep the three or four that actually exercise the condition; discard the ones that drift back to the symptom.

![A vertical flow from symptom to guard test on the FreshCart double-charge: the symptom (two charges, one order) traces to the root cause (no idempotency key on the payment call, so a retry double-submits) — not a loading spinner — then to a guard test of the original input plus three to four variations on the condition, landed in the same PR as the fix.](diagrams/root-cause-to-guard-test.svg)

When a teammate writes a defect's root cause as *"a payment bug"* or *"the network was flaky,"* the RCA is not done. Ask for the *condition* in one sentence: what state of the world made this bug possible? If the answer is "the system is sometimes slow," that is not a condition — that is an excuse. The condition is always more specific.

**For engineers:** the guard test goes into the regression suite in the same PR as the fix. A fix without a guard test is a fix the next refactor will quietly undo.

**You own:** the root-cause condition, stated in one sentence, and which guard-test variations actually exercise it. AI clusters the defects and drafts the variations; naming the condition — and discarding the variations that drift back to the symptom — is your call.

##### Block 8 — Test report and improvement backlog

Once execution is done, the raw numbers still have to become a recommendation. Give the model the defect log, the pass-rate numbers, and the impact criteria, and ask for a draft report in the four-section template, plus the five-item improvement backlog ranked by those criteria. Two minutes gives you a draft; you audit the rankings, edit the wording, and the report is ready before the next standup. The typing is gone; the judgement is still yours.

The point of a test report is not to inform. It is to support a decision. A useful report has **four sections:**

- **Coverage** — what was tested and what was not, named explicitly. *"We tested checkout and the inventory decrement against 10 critical-path inputs; we did not test the marketing email or the warehouse handoff."*
- **Pass rate** — the number plus the breakdown by category. *"10/10 critical-path, 4/8 edge case, 2/3 negative."*
- **Top two problem areas** — where the defects clustered. *"Payment retries failed in 3 of the 6 retry cases; the inventory decrement double-counted in 2 of the 4 concurrent-order cases."*
- **Five-item improvement backlog** — ranked by impact, each item naming a specific change. *"Add an idempotency key to the payment call. Make the inventory decrement atomic. Add a partial-payment recovery flow. Wire the checkout suite into the merge gate. Add a concurrent-order test."*

A backlog item that says "more testing" is not a backlog item. It is a confession that no one has thought about which testing matters. Push back on it: ask which test, against which input, would have caught the specific defect. And if a leader cannot decide whether to ship from your one page, the report is too thin.

![An annotated anatomy of the four-section test report — Coverage (what was tested and what was not, named), Pass rate (the number plus the breakdown by category), Top two problem areas (where the defects clustered), and a five-item improvement backlog (ranked by impact, each item naming a specific change, not "more testing") — with a footer noting the report exists to support a ship decision and is too thin if a leader can't decide whether to ship from it.](diagrams/test-report-four-sections.svg)

**You own:** the impact criteria — what counts as high-impact for this release — and the final ordering of the backlog before it goes to engineering. The five items the model ranks high may not be the five you would ship on Monday; reorder before sending. The audit pass is fast, but it is not optional.

##### Block 9 — Production monitoring

The suite you ran before release catches the regressions you introduced. It does not catch what happens *after* you ship. Production monitoring is the other half: dashboards, logs, and anomaly detection watching the live system so a regression that escaped testing surfaces in minutes, not in a customer's tweet.

After release, things change without anyone committing code. Traffic spikes past what the test environment ever saw. A dependency degrades. A config flag flips. A third-party API slows down. None of these trigger a test run, and any of them can break a feature that passed every test last week.

**What to watch.** Production monitoring runs three signal classes side by side.

| Signal class | What it measures | What it catches |
|---|---|---|
| **User-reported** | Support tickets, complaint emails, in-app feedback | Problems customers noticed and reported |
| **System-observed** | Error rate, latency, log patterns, failed jobs (ELK, Datadog, Grafana, CloudWatch) | Outages, slowdowns, exceptions |
| **Business-metric** | Conversion, checkout completion, cart abandonment | Silent regressions that never throw an error |

A team that watches only system-observed signals misses the regression that returns a clean 200 while quietly halving checkout completion. The third row is the one that catches the bug nobody logged. One release shipped with error rate and latency flat and green for three days while checkout completion slid from 78% to 71%; the business-metric alert fired on day two, and the team rolled back a config change no exception ever caught.

**Alert rules are specific.** *"Checkout completion drops more than 5 percentage points day-over-day for two consecutive days"* is an alert rule. *"If something looks wrong, investigate"* is not. Every alert names a number and a duration. Without both, the rule is not enforceable.

**Regression in the wild.** When an alert fires, the targeted re-test is a scoped version of the release suite — the cases for the surface the metric points at — run against production or a production-like environment. The suite you built before release is the asset you reach for after it.

**What this means for your role:**

- **PMs and BAs.** The monitoring plan is in scope at release planning, not as an afterthought. "Ship it and watch it" is a strategy only if the watching is wired before the feature goes live.
- **Engineers.** You own the instrumentation — the logs, the metrics, and the alert thresholds. An alert with no owner and no runbook is noise that trains the team to ignore alerts.
- **Designers.** When you rename a flow or move an entry point, the dashboards and funnels that reference the old path go blind. Tell whoever owns the monitor before the change ships.
- **Delivery and management.** The business-metric row is yours — before sign-off, ask which conversion metric is wired, who owns its alert, and what happens when it fires out of hours.
- **Data.** The dashboards and funnels read your pipelines — a schema change blinds them the same way a renamed flow does. Tell the monitor's owner before it ships.

> When the live system includes an AI feature, a fourth signal class matters — the eval pass rate scored on sampled live traffic, which catches behaviour drift the other three cannot see (a vendor model upgrade can change behaviour with no code change). Setting that up is the Deep path (Block 10).

##### Block 10 — Testing AI features: the Deep path

Everything above is universal QA — it applies whether the feature is a checkout form or a chatbot. But when the system under test is itself an **AI feature** — a part of the product that calls a language model, like a support chatbot or a "summarise this" button — ordinary testing is necessary but not sufficient. A model can give a different answer to the same input twice, so there is no exact string to assert and no single output to diff against.

Testing an AI feature adds **five disciplines** on top of everything in this chapter:

- **Rubric + golden set** — a short list of pass/fail behaviour rules, run against a fixed set of real example inputs, because you cannot assert one exact output.
- **LLM-as-judge** — using one model to score another model's outputs against the rubric, so hundreds of outputs can be graded without a human reading each one.
- **Red-team** — deliberately trying to make the feature do what it should not (prompt injection, sensitive-data extraction), logged with the exact prompt used and the exact response received.
- **Drift monitoring** — running the eval on sampled live traffic, because a vendor model upgrade can change behaviour with no code change.
- **Bias spot-check** — holding a question constant and varying one protected attribute to check that the feature treats comparable users consistently.

![The five disciplines AI-feature testing adds on top of ordinary QA, shown as five cards labelled the Deep path: rubric plus golden set, LLM-as-judge, red-team, drift monitoring, and bias spot-check — needed because a model can answer the same input differently each time, so there is no exact output to assert.](diagrams/ai-feature-disciplines.svg)

These are the **Deep path** — taught in Deep Theory (**600-QA:Deep:Theory**, curriculum repo: `./modules/600-qa/600-deep-theory.md`) and practised in the Deep kata series (K 6.D.1–6). If your team ships an AI feature and no QA specialist is on it, that is the section to read before release.

**For every role:** the inputs you already produce feed these checks. The personas a designer writes become the bias-test variations; the acceptance criteria a BA writes become the rubric rules; the prompt an engineer ships is what the red-team attacks. A diverse, well-specified set of inputs is a quality investment, not only a design one.

---

#### Anti-Patterns

The list below names the patterns Quality sees most often. None of them is QA's to fix alone. All of them are visible to you before they reach Quality.

- **"In scope: everything."** A plan that excludes nothing tests nothing. Force one explicit out-of-scope item with a rationale, and ask which downstream system is not being exercised.
- **Acceptance criteria written as vibes.** *"Checkout works."* No test can check it and two engineers build two different things from it. Rewrite as observable behaviour and outcome.
- **A suite that is all happy path.** AI defaults to test cases that pass. Without at least five explicit negatives, the suite only confirms the feature works on the inputs that were never going to break it.
- **Tests that assert shape, not outcome.** *"Returns 200"* passes while the order silently fails to write. At least half the suite must name a user-visible outcome.
- **Defects with no reproducible step sequence.** If nobody can reproduce it, it is a story, not a defect — and no engineer can write the failing test that proves the fix.
- **"Root cause: a bug."** A restatement of the symptom. Force the *condition* in one sentence, then write a guard test from the condition, not the original failing input.
- **Backlog items that say "more testing."** Push back. Ask which test, against which input, would have caught the specific defect.
- **Handing off a spec without risk framing.** Quality cannot pick test depth without knowing what is high-impact. One sentence — *"checkout takes real money; payment retries are the risk"* — is enough.
- **Alert rules without a number or a duration.** *"If something looks wrong, investigate"* is a description of panic, not a rule. Every alert names a threshold and a time window.
- **Shipping an AI feature with only ordinary tests.** A chatbot that passes a smoke test can still invent a policy. AI features need the Deep-path disciplines (Block 10) — rubric, eval, red-team, drift, and bias — on top of everything here.

---

#### Outcomes

By the end of this chapter you can:

- **Read** a one-page test plan and name what it leaves out.
- **Write** acceptance criteria as observable behaviour and outcome; recognise an AC that is a vibe in disguise.
- **Direct** AI to expand five seeds into a categorised suite, then force the negative-count floor and the user-outcome check.
- **Generate** realistic, varied, PII-safe test data and document the generation method.
- **Log** a defect with a minimal reproducible step sequence and a severity-and-priority pair a teammate can act on without ten Slack messages.
- **Distinguish** the root-cause condition from the symptom; refuse "it is sometimes slow" as a root cause; recognise what a guard test adds over re-running the failing input.
- **Read** a test report and name what was not covered; reject a "more testing" backlog item by asking which input would have caught the defect.
- **Name** the three production signal classes — user-reported, system-observed, business-metric — and the two parts of an enforceable alert rule.
- **Locate** where each role has the most impact in quality work — and why engineers own the CI gate, the automated suite, and the guard test in the codebase.
- **Recognise** when a feature is an AI feature, and name the five Deep-path disciplines its testing needs beyond the ordinary suite.

![A recap card: the mental-model strip — AI is the fast first-drafter, you are the editor — over eleven numbered takeaway chips: the four-question plan, observable ACs, five seeds plus a negatives floor, varied data, reproducible defects, root-cause guard tests, no "more testing" backlog item, decision-supporting reports, numeric alert rules, and engineers owning the CI gate and guard test; AI features add the Deep-path disciplines.](diagrams/qa-wide-recap.svg)
