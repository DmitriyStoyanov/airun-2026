---
type: kata-series
series_id: 1.D
module_id: 100
title: Deep kata series — ATX transformation pack for one bounded function
created: 2026-05-25
last_reviewed: 2026-06-24
status: review
persona: role-specialist
reference_case: learner-project
superpower_moment: In eight 30-minute katas you walk the EPAM Agentic Transformation Framework Blueprint end-to-end on one bounded function — cognitive-load map, five-archetype redesign, six-factor viability, a Forward-Deployed prototype brief, falsifiable metrics, a self-financing roadmap, and a TCO business case — ending with a transformation pack a CIO can act on.
end_to_end_artefact_folder: artefacts/100-deep/
tool_surface: [1, 2, 5, 7]
mechanic_surface: [markdown, diagram, spreadsheet, slide-deck]
input_surface: [text, table, diagram]
output_surface: [markdown, spreadsheet, slide-deck, diagram]
katas: [1.D.1, 1.D.2, 1.D.3, 1.D.4, 1.D.5, 1.D.6, 1.D.7, 1.D.8]
---

### 3.2 — Deep kata series (role specialists only)

*Goal:* Produce a CIO-ready ATX transformation pack for one bounded function — a scoped baseline, a compact current-state assessment, an ATX cognitive-load map and five-archetype redesign, a six-factor viability read, a Forward-Deployed prototype brief, falsifiable metrics with leading/lagging pairs, a self-financing pilot-scale-embed roadmap, and a TCO-and-value-capture business case.

*Persona:* role-specialist. A practising consultant or SME who owns a client function's transformation and has to defend the redesign to a CIO.

*Superpower moment:* By the end of the eight Deep katas you hold the pack that takes a CIO conversation from "AI sounds interesting" to a costed, governed, self-financing transformation plan for one real function — the eval-shaped business case, not a slide about one. Each kata is hard-capped at ~30 minutes.

*Reference case:* learner-project — scope a real bounded function from your engagement; if you have none, take a function on **Case A — Meridian** or **Case B — Kepler** from the course **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`) and **stay on it across all eight katas** so the artefacts compound into one transformation pack.

*Artefact folder (curriculum repo):* `./modules/100-consulting-sme/artefacts/100-deep/` — you can find output examples there.

*No real project or data?* Every Deep kata's input has a ready sample in `./modules/100-consulting-sme/artefacts/100-deep/_fallbacks/`. Start K 1.D.1 from `1.D.1.sample.md` and follow the chain — each kata's *Input fallback* line below names the file to use if you skipped or are missing a prior artefact.

> *How to read every kata in this block.* The eight katas walk the EPAM Agentic Transformation Framework (ATX) Blueprint end-to-end on one function — cognitive-load mapping → delegation → viability → prototype → metrics → roadmap → business case. The output mechanic varies (Markdown, a process diagram, a spreadsheet TCO model, a slide pack). The full method for the depth moves — sigma calibration, self-financing waves, token-economics levers — lives in Deep Theory; the katas practise them on your own function.
>
> *Default tool.* Every drafting and analysis step runs on any general AI chat — ChatGPT or Claude (free tier), or **[EPAM CodeMie](https://codemie.lab.epam.com/chats)** on EPAM engagements. The skill is the ATX workflow, not the tool.
>
> *ATX skill support.* The ATX skill package lives in the curriculum repo at `./modules/100-consulting-sme/atx-skill/`; installation notes live at `./modules/100-consulting-sme/atx-skill/atx/README.md`. The skill was developed by Antonio Di Marzo. In Codex, import `atx.zip` or install the `atx/` plugin folder; in Claude Code, import `atx.skill` or copy `atx/skills/atx/` into your skills directory and call `/atx`; in Cursor or another coding agent, attach `atx/skills/atx/SKILL.md` plus the relevant `atx/skills/atx/references/atx-*.md` file as context.
>
> *How to use it in these katas.* Use the skill as a reference assistant and reviewer, not as the decision-maker. Give it your current kata artefact, ask for the relevant ATX structure or critique, then reconcile the output yourself. You still approve scope, human-owned gates, feasibility scores, and business-case assumptions.

| # | Deep kata | ATX skill mode | Reference file | Use it for |
|---|---|---|---|---|
| 1 | K 1.D.1–K 1.D.2 | Assessment | `atx/skills/atx/references/atx-assessment.md` | Function scoping, lived-work discovery, pain-point inventory, cognitive-load inputs. |
| 2 | K 1.D.3 | Assessment + Use Case Scoring | `atx/skills/atx/references/atx-assessment.md`; `atx/skills/atx/references/atx-scoring.md` | Cognitive Load Map, delegation suitability, five-archetype classification, suitability gate. |
| 3 | K 1.D.4 | Use Case Scoring + Economics | `atx/skills/atx/references/atx-scoring.md`; `atx/skills/atx/references/atx-economics.md` | Feasibility blockers, TCO viability, pursue / defer / drop logic. |
| 4 | K 1.D.5 | Agent Mapping | `atx/skills/atx/references/atx-agent-mapping.md` | Prototype scope, data/system inventory, autonomy boundary, governance guardrails. |
| 5 | K 1.D.6–K 1.D.7 | Agent Mapping + Economics | `atx/skills/atx/references/atx-agent-mapping.md`; `atx/skills/atx/references/atx-economics.md` | Metrics, calibration targets, roadmap sequencing, reuse and compounding logic. |
| 6 | K 1.D.8 | Economics | `atx/skills/atx/references/atx-economics.md` | Token economics, TCO model, sensitivity, value capture, self-financing argument. |

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 1.D.1 — Pick and scope a bounded function with baseline KPIs

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** role specialists
**Micro-skill:** scoping a bounded function with today's volume, FTEs, and baseline Key Performance Indicators (KPIs).

**Tools, cost, and access**
- Any text editor + ChatGPT / Claude (free or paid tier); EPAM CodeMie on EPAM engagements
- Public benchmark sources (Gartner, Forrester, McKinsey) for fallback data

**Challenge.** Picking a function the learner has never touched leads to generic answers and a useless transformation pack. The L3 move is to scope tight enough that real data — or named public benchmarks — anchor every number.

**Input.** Your engagement context, or Reference Case A / B.
> Input fallback — no real project? Use `./modules/100-consulting-sme/artefacts/100-deep/_fallbacks/1.D.1.sample.md` as your scoped function and adapt it. (Dependency-fallback rule.)

**Goal.** A one-screen `00-function.md` (5 sections) containing: function name and boundary · today's volume (cases/transactions/tickets per period) · FTEs and roles involved · 3–5 baseline KPIs with numbers · process flow in one paragraph.

**Superpower moment.** Anyone can read your one-screen function frame and know exactly which work you're about to redesign, at what volume, and against which baseline numbers.

**AI speed/scale moment.** AI drafts the eight must-answer scoping questions and proposes public-benchmark ranges in seconds, so your time goes to choosing the function boundary and checking the numbers against reality.

**Steps.**
1. Choose a bounded function (Tier-1 IT support · AP invoice processing · sales-quote generation · claims first-notice-of-loss · merchandising allocation). Narrow until you can describe it in one paragraph.
2. Use AI to elicit volume / FTE / KPI questions: *"For [function], list the top 8 questions I should be able to answer before redesigning the function."*
3. Fill answers from real data if you have it; otherwise from named public benchmarks (Gartner service-desk standards, Forrester AP-automation benchmarks, etc.). Mark each number with its source.
4. Capture today's process in a one-paragraph narrative (no swimlane diagram yet — that's Kata K 1.D.2).
5. Save.

**Human-owned call.** Which function to scope, and whether each baseline number is real or a flagged estimate.

**Tips:**
- If the function is *"customer service,"* you have not bounded — narrow to *"Tier-1 IT support tickets in EMEA, voice channel, 9-to-5 weekdays."*
- If the volume number is *"high"* or *"significant,"* you've failed the discipline — find or estimate a number, mark unverified explicitly.
- If you can't name the baseline KPIs (FCR, AHT, NPS, SLA attainment, cost-per-ticket), you don't know the function well enough — start with the function the SME team knows best.
- If every number is from a 2019 industry report, the baseline is stale — find at least one 2023+ source.

**Outcome.** You have a tightly scoped function with quantified baseline — the substrate the rest of the Deep series builds on.

---

##### Kata K 1.D.2 — Write a compact Current State Assessment

```yaml
kata_id: 1.D.2
consumes_from: 1.D.1
dependency_fallback: artefacts/100-deep/_fallbacks/1.D.1.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** role specialists
**Micro-skill:** producing a ~600–900-word Current State Assessment (CSA) covering process / pain points / gaps / tooling / data / org, with named KPI deficit per gap.

**Tools, cost, and access**
- Claude or ChatGPT (free tier); EPAM CodeMie on EPAM engagements
- draw.io (free) or Whimsical (free tier) for the process map

**Challenge.** AI gives vague gaps (*"low automation"*) that don't tell anyone what to do. The L3 cut is **named KPI deficit per gap** — every gap is anchored to a specific number it costs per quarter.

**Input.** `00-function.md` from Kata K 1.D.1.
> Input fallback — if you skipped K 1.D.1, use `./modules/100-consulting-sme/artefacts/100-deep/_fallbacks/1.D.1.sample.md`. (Dependency-fallback rule.)

**Goal.** `01-csa.md` (~600–900 words, 6 sections) containing: process flow (with a process diagram exported from draw.io / Whimsical) · pain points cross-checked against industry benchmarks · tooling / data / org gaps · named KPI deficit per gap (e.g., *"no auto-categorisation → AHT 18 min vs benchmark 11 min → costs ~€350k/quarter"*).

**Superpower moment.** You hold a compact current-state read where every gap names the KPI it dents and what it costs per quarter — the number that makes a CFO listen.

**AI speed/scale moment.** AI generates the pain-point and gap inventory with benchmark citations across the whole function at once, freeing you to attach the named KPI deficit and per-quarter cost to each.

**Steps.**
1. Extract the process flow from `00-function.md` as a swimlane diagram. Save the diagram (export PNG).
2. Ask the assistant: *"For [function] at [scale], what are the 5 most common pain points and 5 most common gaps (tooling, data, organisational)? Cite industry benchmarks where applicable."*
3. For each pain point and gap, write one line naming the **specific KPI deficit** (which KPI is below benchmark, by how much, costing how much per quarter).
4. Trim to ~900 words.

**Human-owned call.** Which gaps are real and what each costs per quarter — the deficit number is your call, not the model's.

**Tips:**
- If a gap reads *"low AI maturity"* or *"manual process,"* it's not actionable — name the specific KPI deficit it produces.
- If every gap is *"insufficient automation,"* you've described the symptom — name the specific automated step that's missing.
- If you skip the cost-per-quarter quantification, the CSA reads as a complaint list — the cost number is what gets attention from a CFO.
- If the process diagram has more than 12 boxes, you've over-modelled — collapse to the steps that matter.

**Outcome.** You have a compact CSA (~600–900 words) with a process diagram and named KPI deficits — the artefact ATX redesign operates on.

**Links.**
- [draw.io](https://www.draw.io/) — free diagramming
- [Whimsical](https://whimsical.com/) — free tier sufficient

---

##### Kata K 1.D.3 — Apply the Agentic Transformation Framework to every task

```yaml
kata_id: 1.D.3
consumes_from: 1.D.2
dependency_fallback: artefacts/100-deep/_fallbacks/1.D.2.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** role specialists
**Micro-skill:** scoring each task in the function on the 8 cognitive-load dimensions and assigning one of the **five canonical delegation archetypes** (Human Only · Human-led + Automation Support · Human-led + Agent Support · Agent-led + Human Oversight · Fully Agentic), with rationale per task and explicit human-owned decision gates.

**Tools, cost, and access**
- Claude or ChatGPT (free tier); EPAM CodeMie on EPAM engagements
- Markdown editor (Sheets / Excel optional for a colour-coded matrix)

**Challenge.** AI over-classifies tasks toward *Fully Agentic* — fluency biases the classifier toward optimism. The L3 cut is to (a) score each task on the 8 canonical cognitive-load dimensions *before* assigning an archetype, and (b) cross-check archetype assignments against the human-owned-decisions list — reclassify 10–20% of overly-aggressive assignments down a band. The five archetypes are *stable operating modes — design choices, not maturity levels.* Collapsing them to three (agent-led / agent-assisted / human-only) hides the most useful intermediate states (especially *Human-led + Automation Support* vs *Human-led + Agent Support*, and *Agent-led + Human Oversight* vs *Fully Agentic*).

**Input.** `01-csa.md` from Kata K 1.D.2 (the process flow gives the task inventory).
> Input fallback — if you skipped K 1.D.2, use `./modules/100-consulting-sme/artefacts/100-deep/_fallbacks/1.D.2.sample.md`. (Dependency-fallback rule.)

**Goal.** `02-atx-redesign.md` containing: task inventory · 8-dimension cognitive load scores per task · canonical 5-archetype assignment per task · one-line rationale per archetype · redesigned workflow with explicit agent-human handoffs · marked human-owned decision gates (the canonical list in §1.2 Deep Theory — *Human-Owned Decisions*) · final paragraph summarising the shift in delegation across all five archetypes.

**Superpower moment.** You can show a CIO exactly which tasks an agent should run, which stay human, and why — task by task, not as a hand-wave.

**AI speed/scale moment.** AI scores every task across the eight cognitive-load dimensions and proposes an archetype per task in one pass, turning a day of classification into minutes you spend cross-checking.

**Steps.**
1. Inventory the function's tasks from the process flow in Kata K 1.D.2 (typically 8–15 tasks).
2. For each task, score the **8 canonical cognitive-load dimensions** (H/M/L): Cognitive Load · Input Structure · Decision Determinism · Exception Frequency · Turn-Taking Degree · Latency Constraint · Compliance/Risk Sensitivity · Tool/API Availability. This is the *Cognitive Load Map* — the canonical pre-classification artefact.
3. Assign each task to one of the **five canonical archetypes** with a one-line rationale: *Human Only* (tacit knowledge, ethics, irreversibility — ≥3 dimensions at Low suitability) · *Human-led + Automation Support* (rule-bound; tools accelerate; judgment stays human) · *Human-led + Agent Support* (complex analysis; agent provides synthesis/recommendations; human decides) · *Agent-led + Human Oversight* (high-volume structured decisions; supervision mandatory) · *Fully Agentic* (all dimensions Medium-High; reversible; well-governed).
4. Cross-check the *Fully Agentic* and *Agent-led + Human Oversight* assignments against the human-owned-decisions list (problem framing · ethical decisions · final acceptance · stakeholder commitments). Reclassify 10–20% of overly-aggressive assignments down a band.
5. Redesign the workflow: explicit agent-human handoffs at each transition, mark the human-owned decision gates.
6. Save with a one-paragraph summary naming the change in delegation across all five archetypes (*"function moves from 100% human-led to: 20% Fully Agentic · 25% Agent-led + Human Oversight · 25% Human-led + Agent Support · 20% Human-led + Automation Support · 10% Human Only"*).

**Human-owned call.** The final archetype per task and the 10–20% to reclassify down — the model biases toward *Fully Agentic*, and the human-owned gates are yours to defend.

**Tips:**
- If you collapse to 3 categories (agent-led / agent-assisted / human-only), you've lost the most useful intermediate states. The 5-archetype split exists because *Human-led + Automation Support* and *Human-led + Agent Support* have very different design implications (one is RPA-shaped, the other is co-pilot-shaped); same for the two agent-led variants.
- If more than 70% of tasks classify as *Fully Agentic* or *Agent-led + Human Oversight*, you've over-classified — cross-check against the human-owned-decisions list.
- If you can't articulate why a task is *Human-led + Agent Support* rather than *Agent-led + Human Oversight*, your distinction is fuzzy — name the human judgment that stays load-bearing in the loop.
- If you skip the 8-dimension Cognitive Load Map and jump straight to archetype assignment, you've graded on intuition — the dimensions are what make the assignment defensible to a CIO.
- If the redesigned workflow has no human-owned decision gates, you've automated something that should stay human — the ethical / scope / final-acceptance gates always survive ATX.
- If the rationale per task is *"AI can do this,"* you've graded on capability not appropriateness — the question is *should* it, not *can* it.

**Outcome.** You have a defensible ATX-classified workflow with the canonical 5-archetype shape, 8-dimension Cognitive Load Map per task, and explicit human gates — the redesign that the feasibility and metrics katas evaluate.

**Links.**
- ATX framework references in the course **Glossary** (Learn portal or curriculum repo: `./modules/000-glossary.md`)
- Human-Owned Decisions (non-negotiable) — this module's Deep Theory (**100-CONSULTING-SME:Deep:Theory**, curriculum repo: `./modules/100-consulting-sme/100-deep-theory.md#human-owned-decisions-non-negotiable`)

---

##### Kata K 1.D.4 — Score the agentic redesign across six canonical feasibility factors

```yaml
kata_id: 1.D.4
consumes_from: 1.D.3
dependency_fallback: artefacts/100-deep/_fallbacks/1.D.3.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** role specialists
**Micro-skill:** scoring an agentic redesign across the six canonical feasibility factors from the Agentic Transformation Framework (data availability · system integration feasibility · compliance risk · context stability · organisational readiness · TCO viability) with defensible rationale and explicit blockers.

**Tools, cost, and access**
- Claude or ChatGPT (free tier); EPAM CodeMie on EPAM engagements
- Markdown editor

**Challenge.** Scores cluster at 3–4 (safe middle) when graders avoid commitment. The L3 cut is **at least 2 extreme scores (1 or 5)** with defensible rationale — middle scores reveal nothing. The six canonical factors come from the ATX assessment phase; together they answer *"is this opportunity operationally feasible at the required volume and reliability?"*

**Input.** `02-atx-redesign.md` from Kata K 1.D.3.
> Input fallback — if you skipped K 1.D.3, use `./modules/100-consulting-sme/artefacts/100-deep/_fallbacks/1.D.3.sample.md`. (Dependency-fallback rule.)

**Goal.** `03-viability.md` containing the canonical 6-factor rubric applied to the redesign: **data availability · system integration feasibility · compliance risk · context stability · organisational readiness · TCO viability**. Each scored 1–5 with 2–3 sentences of evidence-based rationale. The 1–2 factors blocking the case are identified, with mitigation proposed for each.

**Superpower moment.** You hand a CIO a six-factor read that says plainly whether this redesign is operationally real — and names the one factor most likely to block it.

**AI speed/scale moment.** AI drafts evidence-based rationale for all six feasibility factors at once, leaving you the time to force the extreme scores and name the binding blocker.

**Steps.**
1. State the 6-factor rubric at the top of the file with brief definitions per factor: data availability (is required data accessible and clean?) · system integration feasibility (APIs, connectors, or reasonable build effort?) · compliance risk (EU AI Act, GDPR, sector regulation red flags?) · context stability (does the domain change frequently; is policy/ontology stable enough that grounding doesn't decay weekly?) · organisational readiness (change-management capacity, HITL tolerance, leadership buy-in, named adoption owner?) · TCO viability (does a quick token-cost × volume × HITL estimate close?).
2. Score each factor 1–5 with 2–3 sentences of rationale per score. **Force at least 2 scores at 1 or 5.**
3. Identify the 1–2 factors where the score is blocking the case (low score on a load-bearing factor).
4. Propose mitigation for each blocker — one sentence per mitigation, named owner if possible.
5. Save with a one-line verdict at the top: *pursue / pursue with mitigation / defer / drop*, citing the binding factor.

**Human-owned call.** The score on each factor and which one or two are blocking — the pursue / defer / drop verdict is yours.

**Tips:**
- Strategic fit and business viability live *upstream* in the opportunity brief (§1.2 Intermediate's 14-field brief), not in this feasibility rubric. If a learner tries to score them here, redirect to the brief.
- If every score is 3 or 4, you've graded on safety — push at least two to extremes with rationale.
- If system integration is 5 because *"APIs exist,"* check whether you mean demo-feasible or operationally-feasible. They're different scores.
- If data availability is 4 without naming what *unavailability* would look like, you haven't graded the factor — describe the data state that would push it to 1.
- If context stability is 5 because *"the domain seems stable,"* check the regulatory pipeline and the customer-behaviour signal; both can move the score to 2 within 6 months.
- If mitigation is *"address concerns,"* you've skipped the work — name the specific action and named owner.

**Outcome.** You have a 6-factor canonical feasibility assessment with explicit blockers and proposed mitigations — the artefact that lets a CIO see whether the redesign is operationally real.

**Links.**
- [Marty Cagan — four risks framework](https://www.svpg.com/four-big-risks/)

---

##### Kata K 1.D.5 — Write a prototype brief for the dominant residual risk (and optionally vibe-code it)

```yaml
kata_id: 1.D.5
consumes_from: 1.D.4
dependency_fallback: artefacts/100-deep/_fallbacks/1.D.4.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** role specialists
**Micro-skill:** framing a Forward-Deployed prototype that tests the binding factor from the viability assessment against a pre-registered falsification criterion — the consultant's framing deliverable, not the build.

**Tools, cost, and access**
- Claude or ChatGPT (free tier); EPAM CodeMie on EPAM engagements
- Markdown editor
- *(Optional stretch only)* an AI coding agent — Claude Code, Cursor, Replit, or v0 — plus a sample or real dataset

**Challenge.** Viability tells you which factor blocks the case; it doesn't de-risk it. The canonical move is a thin Forward-Deployed prototype that tests the binding factor on real data against a pre-set falsification criterion. But the consultant's deliverable is the *brief*, not the build — **Consulting/SME owns the framing** (which risk, what data, what falsifies it, in what timebox, under what guardrails); **Design and Engineering own the keyboard.** A brief that says *"build a prototype"* with no falsification criterion isn't a brief; it's a wish.

**Input.** `03-viability.md` from Kata K 1.D.4 (the 1–2 blocking factors and the verdict). Fallback: take the lowest-scoring viability factor and treat it as the dominant residual risk.
> Input fallback — if you skipped K 1.D.4, use `./modules/100-consulting-sme/artefacts/100-deep/_fallbacks/1.D.4.sample.md`. (Dependency-fallback rule.)

**Goal.** `04-prototype-brief.md` — a one-page brief with the seven canonical fields (from Deep Theory §Advanced — *Forward Deployed Engineering as discovery*): **claim** (the assumption the prototype tests, tied to the binding factor) · **data** (the real or sample dataset, named, with how access is obtained) · **platform** (where it runs — client environment / sandbox) · **minimum behaviour** (the smallest thing that counts as a working test) · **falsification criterion** (the measured result that would kill the bet — a number and a comparison) · **timebox** (days, not weeks) · **Responsible-AI guardrails** (data class, what the prototype must not do).

**Superpower moment.** An engineer who has never met you could build the right throwaway prototype from your brief — and would know which result kills the idea.

**AI speed/scale moment.** An AI coding agent can vibe-code a throwaway prototype from your brief in twenty minutes, turning *"is this framing buildable?"* into a same-session test rather than a sprint.

**Steps.**
1. Name the dominant residual risk from `03-viability.md` — the binding factor the verdict flagged. If two factors block, pick the one a prototype can actually test (usually feasibility or value; rarely compliance).
2. Write the **claim** as a falsifiable sentence: *"On [real data], an agent can [behaviour] at [accuracy / throughput] — and if it can't hit [threshold], the opportunity's [factor] gate fails."*
3. Fill the remaining six fields. The falsification criterion is the load-bearing one: a number and a comparison, pre-registered *before* any code is written.
4. Mark the handoff explicitly: the consultant owns all seven fields; name where Design / Engineering pick up the build. Name the human-owned decision gate (per §1.2 Deep Theory — *Human-Owned Decisions*) that survives even if the prototype succeeds.
5. Save. The brief is done when an engineer who has never met you could build the right prototype from it — and would know which result kills the idea.
6. *(Optional stretch — the L3 "is this framing real?" check.)* Hand your own brief to an AI coding agent (Claude Code, Cursor, Replit, v0) and vibe-code a throwaway prototype on sample data, timeboxed to 20 minutes. You are **not** shipping it — you are testing whether the brief is buildable *as written*. If the agent can't start without asking three clarifying questions, the brief has three holes. Note what broke, tighten the brief, and discard the code. The brief is good when an agent (or an engineer) can act on it without you in the room.

**Human-owned call.** The falsification criterion — the number and comparison that kills the bet — and the boundary that you own framing while Design and Engineering own the build.

**Tips:**
- If the brief has no falsification criterion, it's a demo request, not a discovery instrument — name the number that would kill the bet.
- If the *data* field says *"a representative sample,"* you've dodged the hard part — name the actual dataset, its owner, and how you get access. Data access is usually the real timebox.
- If you start specifying frameworks, model choice, or code structure, the role boundary broke — that's Engineering's call. The brief stops at behaviour and falsification.
- If a *"successful"* prototype wouldn't change the viability verdict, you prototyped the wrong risk — point it at the binding factor, not the convenient one.
- If the timebox is in weeks, it's a project, not a prototype — Forward-Deployed prototypes run in days; a multi-week build belongs in the roadmap, not the discovery loop.

**Outcome.** You have a one-page prototype brief that targets the binding factor with a pre-registered falsification criterion — the artefact Design or Engineering can build from, and the evidence the metrics, roadmap, and business-case katas downstream lean on. This is the `prototype-brief.md` the opportunity brief lists as a supporting artefact.

**Links.**
- [Palantir — Forward Deployed Engineering](https://www.palantir.com/)
- [Vibe coding — overview](https://en.wikipedia.org/wiki/Vibe_coding) — for the optional vibe-code stretch.

---

##### Kata K 1.D.6 — Write three falsifiable hypotheses with leading-and-lagging metrics

```yaml
kata_id: 1.D.6
consumes_from: 1.D.2, 1.D.3, 1.D.5
dependency_fallback: artefacts/100-deep/_fallbacks/1.D.5.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** role specialists
**Micro-skill:** writing 2–3 falsifiable hypotheses with leading + lagging metrics and one experiment plan per hypothesis.

**Tools, cost, and access**
- Claude or ChatGPT (free tier); EPAM CodeMie on EPAM engagements
- Markdown editor

**Challenge.** *"AI improves speed"* is not a hypothesis. The L3 cut is **verb + measurable threshold + horizon** in every hypothesis, with explicit leading and lagging metrics.

**Input.** `01-csa.md` (baseline KPIs), `02-atx-redesign.md` (which tasks ATX moved), and — where a prototype was run — `04-prototype-brief.md` from Kata K 1.D.5 (the validated / falsified evidence on the binding factor).
> Input fallback — if you skipped earlier katas, use `./modules/100-consulting-sme/artefacts/100-deep/_fallbacks/1.D.2.sample.md`, `1.D.3.sample.md`, and `1.D.5.sample.md` for the baseline, redesign, and prototype inputs. (Dependency-fallback rule.)

**Goal.** `05-metrics-hypotheses.md` containing: 2–3 hypotheses (each in the form *"AI [action] [metric] by [threshold] within [horizon]"*) · leading metrics that predict each lagging KPI · one sketched experiment per hypothesis (treatment / control / measurement cadence) · a mock-environment calibration target per hypothesis.

**Superpower moment.** You hold two or three claims a team could actually prove wrong — each with the number, the horizon, and the experiment that would settle it.

**AI speed/scale moment.** AI proposes leading-and-lagging metric pairs and an experiment sketch for each hypothesis at once, freeing you to set the sigma calibration target and the pass/fail threshold.

**Steps.**
1. Derive lagging KPIs from the CSA baseline (the KPIs that move slowly but indicate value — cost-per-ticket, Net Promoter Score (NPS), First Contact Resolution (FCR)).
2. Derive leading indicators that predict each lagging KPI (the signals that move first — agent draft-acceptance rate, AI usage by ticket type, sampled accuracy on a gold set).
3. Write 2–3 hypotheses as *"AI [action] reduces/improves [lagging KPI] by [threshold] within [horizon]"*. Example: *"AI reduces ticket Time-To-Resolution (TTR) by 30% on Tier-1 incidents within 90 days."*
4. Sketch one experiment per hypothesis: treatment group, control group (or before/after if randomisation infeasible), measurement cadence, pass/fail threshold pre-defined.
5. Mark which hypothesis is the dominant one for the business case.
6. For each hypothesis, add a mock-environment calibration target before calling it testable: the required accuracy at the cost-per-case budget, and whether the operating point needs narrow sigma (regulated, high-volume structured) or wide sigma (creative, low-stakes). The full Sigma-engineering method — mock environments, the five calibration metrics, the tuning levers — is in Deep Theory (Expert — Sigma engineering / Calibration).

**Human-owned call.** The measurable threshold, the horizon, and which hypothesis is dominant for the business case.

**Tips:**
- A hypothesis without a sigma calibration target is unfalsifiable in production — name the mock environment and the operating-point target before claiming the hypothesis is testable.
- If a hypothesis has no number, it's a wish — reject any sentence without a measurable threshold.
- If the horizon is *"long-term,"* you've ducked the question — name 30 / 60 / 90 / 180 days.
- If leading metrics are missing, the team won't notice the hypothesis failing until the lagging KPI moves — name at least one leading indicator per hypothesis.
- If the experiment has no control group and no defended quasi-experimental design, the result will not be defensible — at minimum, name the comparison.

**Outcome.** You have 2–3 falsifiable hypotheses with leading and lagging metrics and named experiments — the eval-shaped foundation of the business case.

---

##### Kata K 1.D.7 — Build a pilot-scale-embed roadmap with RACI deltas

```yaml
kata_id: 1.D.7
consumes_from: 1.D.4, 1.D.6
dependency_fallback: artefacts/100-deep/_fallbacks/1.D.6.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** role specialists
**Micro-skill:** producing a pilot → scale → embed roadmap with explicit RACI (Responsible / Accountable / Consulted / Informed) deltas vs current state and governance touchpoints per phase.

**Tools, cost, and access**
- Claude or ChatGPT (free tier); EPAM CodeMie on EPAM engagements
- Whimsical (free tier) or Miro (free tier) for the visual export
- Markdown editor for the narrative

**Challenge.** AI roadmaps skip change management. The L3 cut is to name **what the steering committee will reject in this phase** per phase — surfacing the political reality before it surfaces uninvited.

**Input.** `03-viability.md` and `05-metrics-hypotheses.md`.
> Input fallback — if you skipped earlier katas, use `./modules/100-consulting-sme/artefacts/100-deep/_fallbacks/1.D.4.sample.md` and `1.D.6.sample.md`. (Dependency-fallback rule.)

**Goal.** `06-roadmap.md` (+ one-page visual export) containing three phases (pilot · scale · embed) with: entry / exit criteria per phase · RACI delta table vs current state · governance touchpoints (which committee approves what) · one line per phase on *"what the steering committee will reject in this phase."*

**Superpower moment.** A CIO can see the whole transformation as three funded phases — who owns what, what each gate must clear, and what the steering committee will push back on.

**AI speed/scale moment.** AI drafts the three-phase structure, RACI delta, and governance touchpoints across the whole roadmap quickly, so your time goes to the political friction and the self-financing chain.

**Steps.**
1. Define the three phases. For each, name entry criteria (what must be true to enter) and exit criteria (what must be true to leave).
2. Build the RACI delta: who was responsible / accountable / consulted / informed before, who is now? Show changes only.
3. Name governance touchpoints per phase: steering committee, risk committee, change advisory board, security review.
4. For each phase, write one line on what the steering committee will reject — and how the phase addresses it.
5. Export the roadmap as a one-page visual (Whimsical or Miro), markdown narrative beside it.
6. Add the self-financing logic the L3 roadmap needs: show Wave 1's highest-ROI, lowest-integration use cases funding Wave 2, and build an Integration Reuse Matrix marking each shared asset (CRM read API, RAG/KB pipeline, auth/identity, eval harness) **Build** or **Reuse** across waves. The full wave method — payback ≤ 12 months on Wave 1, Wave 2 funded by Wave 1 saving plus build-cost reduction from reuse — is in Deep Theory (Expert — self-financing roadmap / compounding).

**Human-owned call.** The entry/exit gates, what the steering committee will reject per phase, and the Wave-1-funds-Wave-2 logic.

**Tips:**
- A roadmap that doesn't show Wave 1 paying for Wave 2 is a wish-list, not a self-financing roadmap — the L3 cut is the explicit funding chain from one wave to the next.
- If the Integration Reuse Matrix has no shared assets (every wave builds from scratch), the compounding thesis is broken — the same agents will keep costing the same to build.
- If phases have no entry / exit criteria, they're slides not gates — name them.
- If the RACI delta has no changes, the roadmap doesn't transform anything — re-examine.
- If governance touchpoints are missing, the roadmap will surprise the team — name the committee that has to sign off at each transition.
- If you skip the *"what will the steering committee reject"* line, you've assumed political alignment that doesn't exist — name the friction.

**Outcome.** You have a phased roadmap with RACI deltas and political friction surfaced — the artefact that lets the CIO see the transformation operationally.

**Links.**
- [Whimsical roadmaps](https://whimsical.com/roadmap)
- [Miro roadmap templates](https://miro.com/templates/roadmap/)

---

##### Kata K 1.D.8 — Produce a TCO-and-value-capture business case

```yaml
kata_id: 1.D.8
consumes_from: 1.D.1, 1.D.2, 1.D.3, 1.D.4, 1.D.5, 1.D.6, 1.D.7
dependency_fallback: artefacts/100-deep/_fallbacks/1.D.7.sample.md
```

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** role specialists
**Micro-skill:** producing a Total Cost of Ownership (TCO) + value capture + sensitivity business case for an agentic transformation, rendered as a 5-slide exec pack with a 1-page summary.

**Tools, cost, and access**
- Claude or ChatGPT (free tier) for narrative drafting; EPAM CodeMie on EPAM engagements
- Google Sheets (free) for TCO model
- Gamma or Google Slides (free) for the 5-slide pack

**Challenge.** TCO commonly misses change-management cost (training, governance overhead, communication, transition support). The L3 cut forces a **change-management line item per phase** with a named cost.

**Input.** Everything from Katas K 1.D.1 → K 1.D.7.
> Input fallback — if you skipped earlier katas, use the matching `1.D.<n>.sample.md` files in `./modules/100-consulting-sme/artefacts/100-deep/_fallbacks/` for any inputs you're missing. (Dependency-fallback rule.)

**Goal.** `07-business-case.pdf` (5-slide exec pack) + `07-business-case-summary.md` (1-page summary) containing: TCO across 3-year horizon with named assumption sources · value capture vs CSA baseline with eval-shaped measurement · sensitivity table on top-2 risks (move ±20% on top-2 drivers from Kata K 1.W.7 sensitivity) · change-management cost line per phase from Kata K 1.D.7.

**Superpower moment.** You walk into the boardroom with a five-slide case that shows the money — total cost, value captured, and the sensitivity that says how wrong it could be.

**AI speed/scale moment.** AI builds the TCO table, computes payback, and runs the ±20% sensitivity recompute across scenarios in seconds — hours of spreadsheet work — leaving you to validate every number's source.

**Steps.**
1. Build TCO in Sheets: capex (implementation, integration, model fine-tuning) + opex (inference, monitoring, support, governance) + **change-management cost per phase** (training, communication, transition support). 3-year horizon. Name a source benchmark per number, and name the model tier and expected tokens-per-case envelope behind the inference line — the six token-economics levers (context size, model tier, caching, retrieval precision, prompt compression, reasoning strategy) are in Deep Theory (Expert — token economics as a governance instrument).
2. Compute value capture vs CSA baseline. Use the eval-shaped measurement method from Kata K 1.D.6.
3. Build the sensitivity table: top-2 drivers from the ROI sketch, ±20% movement, recompute payback period and Net Present Value (NPV) per scenario.
4. Render 5-slide pack: *(1)* context + problem · *(2)* ATX redesign at a glance · *(3)* TCO with change-management line · *(4)* value capture with eval-shaped metric · *(5)* sensitivity + ask.
5. Write the 1-page summary (`07-business-case-summary.md`) for the asynchronous read.

**Human-owned call.** The model tier and tokens-per-case envelope behind the inference line, the change-management cost per phase, and whether every number carries a real source.

**Tips:**
- If the TCO model doesn't name a model tier and an expected tokens-per-case envelope, it's a guess — name them alongside the numbers; token economics is a governance instrument, not a footnote.
- If the TCO has no change-management line, you've underestimated by 15–30% — name the cost per phase, even if rough.
- If TCO numbers have no source, you've reproduced the Kata K 1.W.7 failure mode at higher stakes — every number gets a source.
- If the 5-slide pack exceeds 30 words per slide, the discipline broke — cut. Use the speaker notes for the longer text.
- If the *ask* slide doesn't name people / budget / timeline, the business case has no ask.

**Outcome.** You have a 5-slide business case + 1-page summary with TCO, value capture, sensitivity, and change-management cost — **the Deep series complete: a CIO-ready transformation pack.**

**Links.**
- [Gamma — AI presentation generation](https://gamma.app/)

---
