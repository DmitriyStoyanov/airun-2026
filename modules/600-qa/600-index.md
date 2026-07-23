---
type: role-module
module_id: 600
title: Quality
created: 2026-05-27
last_reviewed: 2026-07-12
status: review
role_focus: [functional-qa, test-automation-engineer]
audience_wide: all
audience_deep: role_focus
prerequisites: [10, 20, 100, 200, 300, 400, 500]
consumes_from: [200, 300, 400, 500]
carries_forward_to: [700, 800, 1000, 1111]
wide_theory_minutes: 50
wide_katas_minutes: 90
final_kata_minutes: 60
deep_theory_minutes: 180
deep_katas_minutes: 180
total_minutes_wide_only: 200
total_minutes_with_deep: 560
tags: [quality, qa, evaluation, llm-as-judge, red-team, drift, bias]
---

# Module 600 — Quality

**Focus:** Quality at L3 is not a final gate before release. It is a continuous system — **rubric** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#rubric`), golden set, **LLM-as-judge** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`) calibrated against a human anchor, **drift** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#drift`) monitor, **red-team** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#red-teaming`) posture, **traceability** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) spine — that runs on every code change, every prompt change, every model upgrade, and every production signal. The headline shift: AI now does the QA work that scales poorly with human hours (drafting cases, generating data, clustering defects, scoring rubrics, generating attack variants); the human owns the calibration, the thresholds, and the release call.

**Deep for:** Functional QA, Test Automation Engineer. Specialists in Performance, Security, and Data Quality testing read this module for the patterns and substitute their own checks.

**Total time per learner:**
- Wide path: 50 min Theory + ~90 min kata series + 60 min Final Kata ≈ 3.3h
- Deep path (own role): + 180 min Theory + ~180 min kata series ≈ +6h

At L2, you write test cases with AI in the loop and run an ad-hoc eval to convince the team a feature works. At L3 the eval is infrastructure: the rubric is versioned with the prompt that produced it, the golden set grows on a documented cadence as production complaints arrive, the LLM-as-judge is calibrated against a hand-graded anchor set, and the release recommendation is a structured artefact a PM signs against. This module is the design of that system for an AI-enabled SDLC — built on the universal QA disciplines you already practice (ISTQB test design, IEEE 829 / ISO/IEC/IEEE 29119-3 test documentation, the ISO/IEC 25010 product-quality model and the ISO/IEC 25019:2023 quality-in-use model) and extended for non-deterministic outputs, model drift, and the failure modes that exist for AI features only.

**Objectives**
- **Learn to do:** build a risk-based test strategy and ship a test report + improvement backlog on a real app; specialists ship an eval harness + red-team + drift-monitor suite for an AI feature.
- **Skills (role):** test planning, risk-driven case design, defect logging with RCA and guard tests, reporting.
- **Skills (tooling):** AI case expansion, Faker/Mockaroo test data, Playwright execution, LLM-as-judge calibration, OWASP LLM Top 10 (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#owasp-llm-top-10`) red-team taxonomy.
- **Outcome:** test report + improvement backlog (Wide); eval pack (rubric + golden set + judge config + red-team log + drift plan + bias spot-check) plus a runnable QA agent/skill spec (Deep + Final Kata).
- **Tested by:** the Wide artefact chain + the Deep eval/red-team suite + the Final Kata.

---

## 0 — Role Context

### 0.1 — Role names and who they apply to

Two roles carry most of the day-to-day work in this module:

- **Functional QA** — decides *what* to test. Owns the rules for "good enough", the test case list, the rubric, and the risk framing. Synonyms: Quality Engineer (QE), Test Analyst, QA Lead.
- **Test Automation Engineer** — decides *how* the checks run. Owns the automation framework, the CI integration, the eval pipeline. Synonyms: SDET (Software Development Engineer in Test), Test Architect, Quality Engineer (Automation).

Larger teams also include specialists who own a slice of quality and read this module for the patterns:

- **Performance Tester** — load, latency, throughput, model-response-time budgets.
- **Security Tester** — auth, data exposure, prompt injection, jailbreaks, sensitive-data leakage in model outputs.
- **Data Quality Specialist** — schemas, freshness, completeness, and drift in the data the product (and any AI feature) depends on.

### 0.2 — Role description and core duties

**Functional QA owns:**
- Authoring **acceptance criteria** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`) as testable behaviours (not exact strings) and rubric rules with explicit anchor descriptions.
- Designing test cases by risk; categorising into smoke, regression, critical-path, and edge buckets.
- Curating the golden set — picking real example inputs, growing the set per production signal.
- Triaging defects: severity vs priority calls, root-cause analysis, problematic-area identification.
- Writing the release recommendation that a PM signs against.

**Test Automation Engineer owns:**
- The automation framework and the CI integration that runs both deterministic tests and AI evals.
- The three-layer eval stack — code-based checks first, LLM-as-judge second, human review third.
- The healer loop (selectors, waits, data adjustments) and the retry budget per failing run.
- The monitoring wiring that surfaces production signals into Chain #4.
- Instrumentation: tracking cost, latency, pass rate, judge agreement rate per run.

### 0.3 — Main processes

QA runs five workflows. The first is the classic test cycle; the next four are the **agentic QA workflow chains** that pull AI into every step.

- **Test cycle (classic).** Plan → design → execute → report → re-test. The backbone every other workflow plugs into.
- **Chain #1 — Test design.** `req review → testability → risk → design → data → execution → defect → summary`. Starts when a requirement is ready. Ends with reviewed test cases linked to the source requirement.
- **Chain #2 — Regression.** `impact → regression → suite → execution → clustering → triage → report`. Starts when a code, prompt, or model change affects an existing feature. Ends with a triage report.
- **Chain #3 — Automation.** `review → automation → script → execution → analysis → defect`. Starts when test cases are stable enough to automate. Ends with tests running in CI on every change.
- **Chain #4 — Production feedback.** `prod signal → root cause → regression → execution → release decision`. Starts when a production signal arrives. Ends with a release recommendation.

The four chains are not independent. Chain #1 produces the test cases Chain #3 automates. Chain #3 builds the suite Chain #2 runs. Chain #2 produces the regression report Chain #4 consumes when a production signal arrives. Chain #4's targeted regression is a scoped Chain #2 applied to a live incident.

### 0.4 — Role in SDLC

QA sits at the junction of every other role. What it receives upstream and hands off downstream:

| Partner role | What they hand to QA | What QA hands back |
|---|---|---|
| **BA / PM** | User stories, acceptance criteria, risk framing | Rubric, opinion on whether to ship, release recommendation |
| **Engineering** | Code changes, the API surface, CI access | Test cases, automated checks wired into CI |
| **Design** | Personas, user flows, tone-of-voice guidelines | Persona-grounded example inputs, golden-set entries that match real user shapes |
| **Architecture** | System diagrams, NFR budgets (latency, cost, error rate) | Performance test plan, integration test scope at the seams |
| **Ops / Support** | Production signals — incidents, tickets, dashboards | New defects, regression scope for the incident, growing golden set |

If any of these handoffs is missing, QA cannot do its job. The module is **only as strong as the artefacts upstream sends in**.

### 0.5 — How the role changed with AI (general)

Manual scripting shrinks. Rubric authoring, golden-set curation, eval pipeline supervision, and judge calibration grow. AI is useful in QA when the task is **fast to draft and cheap to review** — let AI produce a first version fast, let a human approve or fix it.

Where AI helps:
- Drafting test cases, BDD scenarios, fake test data, and bug reports from a spec.
- Looking through bug reports, grouping duplicates, guessing the common cause.
- Reading an AI answer and scoring it against a rubric (LLM-as-judge).
- Looking at what code changed and suggesting which existing tests to re-run.
- Summarising a long test run into a short release recommendation.

Where AI does not help (yet) — firmly human-owned:
- Acceptance criteria — what "good enough" means for this feature.
- Risk assessment — how strict the rubric and the gate should be.
- Release decision — does this ship?
- Edge-case and high-impact reviews — a human inspects what the rubric flags.

### 0.6 — What changed at L2 (AI-assistant)

AI is a per-task assistant — it drafts the artefact in front of you, then disappears. You:
- Ask an AI chat to draft test cases from an AC; review them by hand.
- Ask an AI to draft a bug report from a session note; edit the result.
- Run a one-off eval — a handful of inputs, a hand-written prompt to a model, a quick read of the responses — to convince the team a new AI feature works.
- Maintain a golden set as a Google Doc or a folder of files; update it when the next incident reminds the team.

The artefacts exist as drafts produced session-by-session. Each session is its own context. The audit trail is whatever you remembered to save. AI saves typing time inside your day; the structure of the day does not change.

### 0.7 — What changed at L3 (AI-native)

QA is restructured around AI workers that automate the steps that scale poorly with human hours: an AC-diff agent flags requirement drift on every status change, a defect-clustering pass dedupes 50 failures into 8 unique defects, the healer loop re-runs and self-heals brittle UI tests inside CI, an LLM-as-judge scores 500 outputs against the rubric overnight, the same eval pack runs in production as the drift monitor, and a calibration loop keeps the judge honest. The human specifies, calibrates, and decides — sets the rubric, sets the budgets, sets the thresholds, signs off the release. The eval is infrastructure, not a one-off. The shape changes on every axis:

- **The rubric is versioned** with the prompt and the model version that produced it; the change log names every modification.
- **The golden set grows on a documented cadence** — every production complaint becomes a candidate entry; every adversarial finding from the red-team becomes a candidate entry.
- **The LLM-as-judge is calibrated** against a hand-graded anchor set with at least one known-bad output; the agreement rate per rule is tracked; below 85% the rule is sharpened.
- **The three-layer eval stack runs in order** — code-based checks first, LLM-as-judge second, human review third — with explicit thresholds, retry budgets, and escalation rules.
- **The drift monitor runs daily** on a slice of the golden set with numeric alert thresholds and named recall criteria; the owner is a person, not a role.
- **The red-team posture is defined** — what attack categories are in scope, who runs them, on what cadence, in a fresh session that does not have the rubric in context.
- **The release recommendation is a structured artefact** the PM signs against, naming the eval-pack version, the model version, and the residual risk.

Quality becomes a continuous system: every code change, every prompt change, every model upgrade, every production signal triggers a step in one of the four chains, and the eval pack is the evidence the release decision rests on.

---

## 1 — Theory

See [Wide Theory](600-wide-theory.md) (50 min, all learners).

See [Deep Theory](600-deep-theory.md) (180 min, role specialists).

---

## 2 — [Materials and Links](600-materials-links.md)

Templates the module uses (test plan, test cases, defect, RCA + guard test, test report; eval rubric, golden set, judge config, red-team log, drift-monitor plan, bias spot-check, QA agent spec), the AI-native QA tool table (EPAM DIAL / CodeMie, Playwright MCP, Faker / Mockaroo, Promptfoo / OpenAI Evals, OWASP LLM Top 10 — course Glossary: `./modules/000-glossary.md#owasp-llm-top-10`), internal knowledge links, an optional external-reference shelf, and the reference-case task menu (Case A — Meridian primary; Case B — Kepler secondary).

---

## 3 — Practice

> **Practice rule for every kata and the Final Kata in this module:** the Wide series runs on your
> chosen reference case — **Case A — Meridian** unless you have a live engagement (Case B — Kepler is
> the secondary). Stay on one case across all six Wide katas; switching mid-series breaks the
> carry-forward chain into the test report and Eval Pack that Modules 700, 800, and 1000 inherit.

### 3.1 — [Wide Katas](600-wide-katas.md)

K 6.W.1 → K 6.W.6 (~90 min, 15-min cap each). Superpower: *take a feature spec and ship a risk-ranked
test plan, ~20 categorised cases, realistic PII-safe data, an executed defect log, an RCA + guard test,
and a one-page report.* Chains into the Wide test report + improvement backlog.

### 3.2 — [Deep Katas](600-deep-katas.md)

K 6.D.1 → K 6.D.6 (~180 min, 30-min cap each). Specialist outcome: *an eval pack for an AI feature* —
rubric + golden set + LLM-as-judge config + red-team log + drift-monitor plan + bias spot-check.

### 3.3 — [Final Kata](600-final-kata.md)

K 6.3 — specify a runnable QA role-agent / Skill in a native format another teammate can load when no
QA specialist is on the team, with the human-owned decisions (scope, severity, the release call) inline
as guardrails.

---

## 4 — Carry-Forward

Two artefacts leave this module.

### 4.1 — Eval Pack

- **Artefact name:** Eval Pack (plus the Wide test report).
- **Source:** Wide kata series K 6.W.1–6 (test report + improvement backlog); Deep kata series K 6.D.1–6 (eval pack).
- **Artefact (Wide):** test report + improvement backlog — a 1-page rollup of coverage, pass rate, top problematic areas, a 5-item ranked improvement backlog, residual risk, and a release recommendation. Format: Markdown (`05-report.md`).
- **Artefact (Deep):** eval pack — rubric (`00-rubric.md`) + golden set (`01-golden-set.jsonl`) + LLM-as-judge configuration (`02-judge-run.md`) + red-team log (`03-red-team.md`) + drift monitor plan (`04-drift-plan.md`) + bias spot-check (`05-bias.md`). Format: a folder per AI feature, with each artefact saved as the named file.
- **Consuming stage(s):** The **Data** module consumes the Wide test report when designing data-pipeline quality checks. The **Infrastructure & Operations** module consumes the eval pack's drift-monitor plan and the production-signal wiring when standing up live monitoring. The **Delivery & Project Management** module consumes both artefacts as inputs to the release governance pack.

### 4.2 — QA Role-Agent Spec

- **Artefact name:** Role-Agent Spec.
- **Source:** Final Kata K 6.3 (all learners; specialists add the depth-add sections). A native Claude Skill or sub-agent that automates **one** QA workflow step (per the QA single-step overlay).
- **Consuming stage(s):** **the downstream roles** load `.claude/skills/qa/` or `.claude/agents/qa.md` when no QA specialist is on the team — read in place to automate one QA step (expand cases, structure defects, roll up a report, run the judge, extend the golden set, generate red-team variants), not transformed. **Final Assembly Line** lists it in the agent roster a joining teammate reads.
- **Format:** a runnable Claude Skill or sub-agent, ≤ 2 pages of body, scoped to one step, with the guardrails (human-owned decisions) inline.
- **Engine guide target:** `.ai-run/guides/quality-gates.md`, under header `## Quality gates + eval calibration (from Module 600 — Quality)`. This is the authoritative chain mapping; the spec's `<!-- chain:rules:start guide=… topic=… -->` delimiter attributes mirror it, and on any disagreement this line wins.
- **Optional stand-in override (Deep only):** `tech-lead-reviewer` overlay — gates `qa.drift`, `qa-checklist.approved`, `qa-tests.approved`; the spec's escalation triggers map to its `decision` / `confidence` / `risk_flags` verdict.

---

## 5 — Assessment

### Knowledge Check (3 retrieval-practice questions; one Wide Theory, one Deep Theory, one kata/Final-Kata)

1. **(Wide Theory)** A teammate logs a defect's root cause as *"the payment service is sometimes slow."* Explain why that is a symptom, not a root cause, and what a complete RCA must name instead. Then say what a guard test adds that re-running the original failing input does not. *(Source: Wide Theory Block 7 — "Root cause vs symptom; guard tests.")*

2. **(Deep Theory)** Name the three layers of the eval stack in the order they run, and explain why running them in that order — rather than in parallel or reversed — saves cost without losing coverage. Then explain what a calibration set containing at least one known-bad output prevents, and what goes wrong without it. *(Source: Deep Theory, Expert layer, "The eval architecture" and "Eval-of-evals — calibration.")*

3. **(Katas / Final Kata)** Walk the Wide kata chain from test plan to test report: name the artefact each of the six katas produces and how each one feeds the next. Then name two decisions in assembling the Deep eval pack that stay human-owned no matter how good the AI's draft is — and explain why each cannot be delegated. *(Source: Wide kata series K 6.W.1–6; Deep kata series "Where you still own the call.")*

### Self-Reflection (2–3 comparison prompts against the L3 standard)

Open-ended. Write a few sentences for each, grounded in your own project or team.

1. **Pick one AI feature** (real or planned) on your own project. Sketch the smallest possible eval for it: three example inputs for the golden set, three rubric rules written as **behaviours** (not vibes), and one sentence on who would be the judge (code, model, human, or a mix). If your project has no AI features yet, do the same exercise for a deterministic feature — golden set = curated regression inputs, rubric = behavioural acceptance checklist.

2. **Look at your team's last incident or hot bug.** Walk the trace chain backwards: from the production signal → to the test or eval that should have caught it → to the rubric rule or acceptance criterion → to the original spec. Where does the chain break today? What is the smallest change that would close that gap next sprint?

3. **Map your team's QA work onto the four agentic QA workflow chains.** For each of test design, regression and triage, test automation, and production feedback: name one concrete activity your team already does that fits the chain, identify which step in the chain that activity sits in, and pick one step where AI assistance would give the biggest payoff.
