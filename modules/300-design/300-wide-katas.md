---
type: kata-series
series_id: 3.W
module_id: 300
title: Wide kata series — redesign a journey from evidence into an agent-ready handoff
created: 2026-05-27
last_reviewed: 2026-07-03
status: review
persona: non-role-learner
reference_case: A
superpower_moment: "I took a real user journey, gathered evidence on where it breaks, ran a workshop to redesign it, built a clickable prototype of the fix, and packaged it so an AI coding agent could build it — checking first whether AI even belonged."
end_to_end_artefact_folder: artefacts/300-wide/
tool_surface: [1, 6, 7]
mechanic_surface: [markdown, diagram, spreadsheet, prototype]
input_surface: [text, image, table]
output_surface: [markdown, diagram, spreadsheet, code]
katas: [3.W.1, 3.W.2, 3.W.3, 3.W.4, 3.W.5, 3.W.6, 3.W.7, 3.W.8]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Turn lived evidence into a feasibility-gated journey redesign. You will frame the job, decide whether AI belongs, map the broken journey, run a workshop, and choose one change. Then you will write AI-aware acceptance criteria, build a rough prototype, package the handoff, and draft a validation plan.

*Persona:* non-role-learner — anyone who works with a designer, or has to cover a small design gap when a designer is absent.

*Superpower moment:* By the end, you can show where the journey breaks, what changed, how the AI behaves when unsure, and how the team will know it worked. You also have an agent-ready pack a coding agent can build from. Each kata is hard-capped at ~15 minutes.

*Reference case:* Use a real AI feature from your project if you have one. Otherwise use **Case A — Meridian** from the course **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`). The worked chain uses one Meridian feature: the **cross-channel availability / click-&-collect assistant**. It tells a shopper whether an item is really on the shelf at a nearby store before they reserve it and drive over. Stay on one feature across all eight katas, so the artefacts compound.

*Artefact folder (curriculum repo):* `./modules/300-design/artefacts/300-wide/` — output examples live there. The `_fallbacks/` subfolder has worked samples for the katas later steps depend on.

> **How to read this series.**
>
> Each kata title starts with a verb. Treat the verb as the action. Read each kata as **produce vs consume**. The **Goal** names the file you produce. The **Input** names the file you consume from an earlier kata.
>
> You can join the series mid-way. If you skipped an earlier kata, use the YAML `dependency_fallback` path and the nearby **Fallback** note. That sample gives you a runnable input, then your new output rejoins the chain.
>
> The outputs vary on purpose: Markdown, diagram-as-code, spreadsheet, prototype, and agent-ready spec files. Two katas require a **fresh AI session**: K 3.W.2 for heuristic review and K 3.W.4 for the synthesis challenge. Critique the work in a new session, so the model does not defend its own draft.

> **Default tool.**
>
> Use **CodeMie** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#codemie`) or **DIAL** on EPAM work. Outside EPAM, use Claude, ChatGPT, Gemini, v0, Lovable, Claude Artifacts, or a spreadsheet tool where the kata names them. The workflow matters more than the brand of tool. Across the series, the rule is simple: AI drafts; you validate.

> **Production warning.**
>
> These katas are practice scaffolds. Ground and adjust them before using them in a production setup. Ungrounded prompts can produce unpredictable and unverified results.

The chain builds two connected packs. Keep every file in the same folder.

| Kata | Output | What it proves |
|---|---|---|
| K 3.W.1 | `00-jtbd-feasibility.md` | The user job is real, and the two AI gates have a verdict. |
| K 3.W.2 | `01-journey-map.md` + `01-heuristics.md` | The broken moment is backed by journey evidence and a heuristic check. |
| K 3.W.3 | `02-workshop.md` | The workshop closes one named decision instead of producing loose ideas. |
| K 3.W.4 | `03-synthesis.xlsx` + `03-decision.md` | One change wins by impact × effort and survives attack. |
| K 3.W.5 | `04-ai-ac.md` | The chosen change has testable AI-specific AC. |
| K 3.W.6 | `05-mockup.html` or photos | The flow shows happy path, low confidence, and fallback. |
| K 3.W.7 | `06-context.md` + `06-spec.md` | The handoff is structured enough for an AI coding agent. |
| K 3.W.8 | `07-validation-plan.md` + `07-narrative.md` | The redesign has task-based validation and one numeric outcome. |

---

##### Kata K 3.W.1 — Frame the job and gate the AI

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** write a **Jobs-To-Be-Done (JTBD)** statement (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#jobs-to-be-done`) and run a two-branch AI feasibility gate.

**Tools, cost, and access**
- Primary tool: any text or Markdown editor. The feasibility checklist is supplied below.
- Optional: DIAL, CodeMie Claude, Claude, or ChatGPT to critique the JTBD.
- If AI access is unavailable, complete the kata by hand from the brief below.

**Challenge.** Two questions come before any screen design. First, is the job a real user outcome? Second, does AI belong here? Many AI features fail by month 3 because nobody asked the gate questions in month 1. The next failure is faster delivery of the wrong job.

**Input.** The condensed Meridian brief below. This kata is the series root.

> **Meridian availability assistant — brief.** Meridian Retail Group is an omnichannel retailer with 1,400 stores in 22 countries. It loses ~7% of click-&-collect orders to cancellation at pickup because online stock differs from shelf reality. This is “phantom stock.” The proposed feature is an **AI availability assistant** on the product page. It estimates whether an item is really collectable at a nearby store, using the SAP inventory sync and store-level signals, so the shopper avoids a wasted trip. **Data:** non-PII stock and store metadata go to the AI; customer identity and order history stay out of the AI path. **Tools policy:** EPAM CodeMie is pre-approved; third-party AI tools, such as Claude / GPT / Gemini, are permitted for delivery with anonymised inputs. **Open gates:** SAP sync latency is 15–30 min, so stock can be stale. GDPR/CCPA apply to any personalised surface. EU AI Act high-risk classification is not expected, but remains unconfirmed.

**Goal.** Create `00-jtbd-feasibility.md` with:

- one JTBD statement for the availability assistant;
- the marked two-branch feasibility checklist;
- a Yes / Conditional / No verdict for each branch;
- one-line rationale per verdict;
- the approved tool list for the rest of the series.

**Superpower moment.** Before anyone designs a screen, you can say whether an AI feature should exist, and on what conditions.

**Steps.**
1. Write the JTBD: `When [situation], I want [motivation], so I can [outcome].`
2. Name the user as the click-&-collect shopper. The store associate is outside this kata's scope.
3. Mark each checklist row with one of the three verdicts from the brief.
4. Write one verdict line per branch.
5. Add the approved tool list for the rest of the series.
6. Optional: paste the JTBD into a fresh chat and ask for the hidden solution-assumption. Tighten the outcome clause.

```text
Branch 1 — AI IN THE PROCESS (us using AI to design/deliver)        Y / C / N
  - Client permits AI tools for delivery?
  - Sensitive data kept out of AI inputs?
  - Approved toolset named?
Branch 2 — AI IN THE PRODUCT (the availability assistant itself)    Y / C / N
  - Stock data ready and fresh enough for the promise we'd make?
  - Regulatory framework clear (GDPR/CCPA; AI Act class)?
  - Worst case understood: who is harmed if the estimate is wrong?
```

> **L2 method of work.** Use the team's shared JTBD structured prompt and feasibility checklist. Fill the project-specific fields. Let AI critique the outcome clause. The JTBD and verdict should land in under 10 minutes.
>
> **L3 method of work.** A feature-brief agent reads `feature-brief.md` and produces `00-jtbd-feasibility.md` as a PR. Your job is to review the outcome clause, correct the verdict if needed, and merge. You start from a draft, not a blank document.

**Tips.**
- If the JTBD says *“I want a stock widget,”* rewrite it as the user's outcome.
- If the client already asked for AI, still run both gates. The request is evidence, not the verdict.
- Keep Branch 1 and Branch 2 separate. They carry different permissions, data, and risks.

**Outcome.** A JTBD and feasibility verdict that tells the team whether to proceed and on what conditions. This carries into every later kata.

<details>
<summary><b>Sample JTBD + verdict</b> — draft yours first</summary>

```text
JTBD: When I need an item today and a Meridian store is nearby, I want to know
      it is actually collectable there right now, so I can pick it up on my way
      without risking a wasted trip.
User: the click-&-collect shopper (not the store associate).

Branch 1 (AI in process): Conditional — CodeMie pre-approved; third-party AI
  only with anonymised inputs. Approved toolset: CodeMie Claude, Claude, v0/Lovable.
Branch 2 (AI in product): Conditional — stock data is 15–30 min stale, so we can
  estimate ("likely") but MUST NOT promise exact units or guarantee a hold; GDPR/CCPA
  apply only if the surface personalises; worst case is a confident false promise →
  wasted trip → churn, which the design must mitigate through confidence + fallback.
```

</details>

---

##### Kata K 3.W.2 — Walk and map the journey with evidence

```yaml
kata_id: 3.W.2
consumes_from: [3.W.1]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.1.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** capture a journey map from lived evidence, tag emotion, and run a **Nielsen heuristic** review (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#nielsens-10-heuristics`).

**Tools, cost, and access**
- Primary tools: a real comparable click-&-collect service, or the supplied journey below.
- Vision review: DIAL with a vision model, Claude, or ChatGPT.
- Map format: Markdown table. Mermaid is optional for a visual.
- If screenshots are unavailable, use the supplied screen list. The discipline is the map plus the review.

**Challenge.** A journey map without emotion is only a flowchart. It shows steps, but it hides where the redesign should happen. Phantom stock hurts at the counter, when the shopper discovers the item is missing. Evidence-led mapping puts the redesign on that moment.

**Input.** `00-jtbd-feasibility.md` from K 3.W.1.

> **Fallback:** use the supplied journey below.
>
> **Supplied journey — click-&-collect today.** Search item online → product page shows “In stock” → reserve for store pickup → drive to store → associate checks shelf → item is missing → cancellation + refund offered. Screens to review: product page availability label, reservation confirmation, pickup-counter email.

**Goal.** Create two files:

- `01-journey-map.md` — a table of the click-&-collect steps. Each row has action, emotion, up to 3 frustrations, and `Drop-off?`. Mark the single drop-off step for the whole journey. Optional: add a Mermaid `flowchart`.
- `01-heuristics.md` — a heuristic review. Each finding names the violated heuristic and quotes the screen element.

![Journey map anatomy: the five zones — actor, phases, actions, emotions, and opportunities — laid over the click-and-collect shopper journey from search to resolution, with the worst-emotion step marked as the redesign target](diagrams/journey-map-anatomy.svg)

**Superpower moment.** You can point to the exact moment a journey breaks and prove it with evidence.

**Steps.**
1. Walk the journey end to end. Use a real retailer or the supplied journey.
2. For each step, record action, emotion, and up to 3 frustrations.
3. Mark the one step where the user gives up. This is the drop-off for the whole journey.
4. Save the table to `01-journey-map.md`.
5. In a **fresh AI session**, feed 3–5 screenshots or screen descriptions with Nielsen's 10 heuristics. Ask for violations.
6. Keep only findings where you can name the heuristic and quote the screen element. Save them to `01-heuristics.md`.

> **L2 method of work.** Use the team's shared journey-map scaffold and Nielsen review prompt. The map template enforces five zones: actor, phases, actions, emotions, and opportunities. A missing emotion field is flagged in the PR checklist.
>
> **L3 method of work.** A journey-mapping agent reads the brief and generates the journey-map table plus a heuristic scorecard. CI validates that each step has an emotion. Your job is to audit each heuristic finding as confirmed or discarded, then merge.

**Tips.**
- Map what happens today, including cancellation. Avoid mapping the ideal journey.
- If the heuristic review agrees with everything, require a heuristic name and quoted element.
- If the map has steps but no emotion, it will point to the wrong redesign target.

**Outcome.** An evidence-backed journey map and heuristic review that pinpoint where to intervene. They feed the workshop.

---

##### Kata K 3.W.3 — Prepare and run a generative workshop

```yaml
kata_id: 3.W.3
consumes_from: [3.W.2]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.2.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** turn journey frustrations into a runnable workshop that closes one decision, then open the solution space with How-Might-We framing.

**Tools, cost, and access**
- Primary tool: DIAL, CodeMie Claude, Claude, or ChatGPT, plus Markdown.
- Optional: Miro or FigJam free tier.
- Fallback: run solo with AI if teammates are unavailable.

**Challenge.** A workshop with no decision is a meeting. The fastest way to waste eight people is to “align on availability” while the real decision stays unnamed. This kata names the decision first, then opens the solution space around it.

![Workshop diverge-converge structure: frustrations expand into ten How-Might-We questions and three ideas per theme during divergence, then converge through a scored impact-by-effort matrix to one decided change with a named owner; the rule is to name the decision before booking the room](diagrams/workshop-diverge-converge.svg)

**Input.** `01-journey-map.md` and `01-heuristics.md` from K 3.W.2.

> **Fallback:** use the supplied frustrations below.
>
> **Pre-built workshop skeleton.** Goal: decide **[the one decision]**. Decision-owner: **Sarah Chen (Head of CX)**. Participants: CX, Retail Ops (**David Park**), one regional GM (**Marco Rossi**), and an engineering lead. Timeboxes: 5m frame · 15m diverge (HMW + ideas) · 10m converge. Out of scope: pricing, loyalty.
>
> **Fallback frustrations:** “In stock” label is binary and wrong; stock uncertainty is invisible; cancellation happens *after* the drive; alternative stores are missing.

**Goal.** Create `02-workshop.md` with:

- the one decision to close;
- named decision-owner;
- goals and tasks split into decide vs explore;
- timeboxes;
- participants;
- 10 How-Might-We questions clustered into 3 themes;
- 3 ideas per theme.

**Superpower moment.** A vague *“let's improve this”* becomes a workshop that can close a real decision.

**Steps.**
1. Name the one decision the workshop must close. Example: *“Do we show estimated availability with a confidence cue, or hide it until a store confirms?”*
2. Write the decision-owner.
3. Fill the skeleton: goals, tasks, timeboxes, participants, and out-of-scope.
4. Generate 10 How-Might-We questions from the frustrations.
5. Cluster them into 3 themes.
6. Write 3 solution ideas per theme. Diverge now; judge later.

> **L2 method of work.** Use the team's shared workshop template and HMW prompt. Any team member can run a solo + AI workshop from the template in 15 minutes. The HMW quality check asks whether the question names a user moment rather than a feature.
>
> **L3 method of work.** A workshop-prep agent reads the journey frustrations and generates the HMW set plus clustered workshop plan as a PR. Your job is to validate that the decision is real and the HMWs name user moments. Then merge and run.

**Tips.**
- If the workshop closes no decision, name the call before booking the room.
- If an HMW restates a feature, rewrite it around the user's moment.
- Keep judging out of the ideation step. Convergence comes in K 3.W.4.

**Outcome.** A runnable workshop plan and divergent idea set anchored to one decision. They feed synthesis.

> **Cap note.** This kata folds workshop prep and run into 15 minutes by supplying the skeleton. If learner testing overruns, split it into K 3.W.3a prepare and K 3.W.3b run. Then fold the K 3.W.8 narrative into validation to stay within eight katas.

---

##### Kata K 3.W.4 — Synthesise and decide the change

```yaml
kata_id: 3.W.4
consumes_from: [3.W.3]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.3.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** converge a divergent idea set into a ranked shortlist and one decided change.

**Tools, cost, and access**
- Primary tool: DIAL, CodeMie Claude, Claude, or ChatGPT, plus Google Sheets or Excel.
- If a spreadsheet is unavailable, use a Markdown table.

**Challenge.** Divergence is cheap. Convergence is where teams flinch. The trap is shipping the loudest idea, or scoring impact while ignoring effort. This kata makes the decision explicit and traceable.

**Input.** `02-workshop.md` from K 3.W.3.

> **Fallback idea set:** (1) confidence-graded label — “Likely in stock — confirmed 12 min ago”; (2) “reserve and we'll confirm in 10 min” hold; (3) show 3 nearby stores ranked by confidence; (4) hide availability until store confirms; (5) live associate shelf-check request.

**Goal.** Create two files:

- `03-synthesis.xlsx` — ideas clustered and scored impact × effort, 1–5 each;
- `03-decision.md` — the chosen change, one-paragraph rationale versus the runner-up, and the owner.

**Superpower moment.** You can defend why one redesign won, with a score and rationale rather than the loudest voice.

**Steps.**
1. Cluster and de-duplicate the ideas.
2. Score each idea on impact × effort, 1–5 each.
3. In a **fresh AI session**, ask the model to challenge your top pick: *“What would make this fail?”*
4. Keep or revise the top pick after the challenge.
5. Write the decision: chosen change, rationale versus the runner-up, and owner (**Sarah Chen**).
6. Save `03-synthesis.xlsx` and `03-decision.md`.

> **L2 method of work.** Use the team's shared scoring matrix and synthesis prompt. The decision rationale follows a standard format: chosen change, rationale, runner-up, owner.
>
> **L3 method of work.** A synthesis agent reads the HMW idea set, scores each idea using project criteria, and opens a PR with the ranked matrix and a recommended top pick. Your job is to challenge the top pick, decide, and merge with rationale.

**Tips.**
- If the score and decision disagree, explain the override.
- A 5-impact / 5-effort idea is valuable, but it is a big bet rather than a quick win.
- Add a named owner. An unowned decision stalls.

**Outcome.** One decided change with a defensible rationale. It feeds the AI-AC, prototype, and validation plan.

---

##### Kata K 3.W.5 — Write AI-aware acceptance criteria

```yaml
kata_id: 3.W.5
consumes_from: [3.W.4]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.4.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** extend the decided change into a user story and six testable AI-specific acceptance-criteria clauses.

**Tools, cost, and access**
- Primary tool: any text or Markdown editor.
- Optional: DIAL, CodeMie Claude, Claude, or ChatGPT to pressure-test each clause.

**Challenge.** AI features need acceptance criteria that classic features often skip. For the availability assistant, the costliest failure is a confident false promise. The negative AC, confidence clause, and fallback clause separate a useful feature from a churn engine.

**Input.** `03-decision.md` from K 3.W.4.

> **Fallback:** use the decided change in the answer key below.

**Goal.** Create `04-ai-ac.md` with:

- a user story for the decided change;
- six AI-specific AC clauses: confidence, refusal / fallback, latency, disclosure, feedback, negative AC;
- a number, threshold, or observable condition in each clause.

**Superpower moment.** You can write how an AI feature must behave when it is unsure, in terms QA can test.

**Steps.**
1. Write the user story for the decided change: `As a shopper, I want … so that …`.
2. Read the 4 supplied base AC below.
3. Fill one testable clause per AI dimension: confidence, refusal/fallback, latency, disclosure, feedback, negative.
4. Compare with the answer key.
5. Tighten any clause that is hard to falsify.
6. Save `04-ai-ac.md`.

```text
BASE AC (supplied)
  AC1. WHEN a product has store stock data, THEN the product page shows an
       availability indicator per nearby store.
  AC2. WHEN no store within range has the item, THEN show "Not collectable
       nearby" + a delivery option.
  AC3. WHEN stock data is missing for a store, THEN omit that store (don't guess).
  AC4. WHEN the user taps a store, THEN show last-confirmed time + distance.

AI-SPECIFIC AC (fill one testable clause each)
  AI-AC1 (confidence): ___
  AI-AC2 (refusal/fallback): ___
  AI-AC3 (latency): ___
  AI-AC4 (disclosure): ___
  AI-AC5 (feedback): ___
  AI-AC6 (negative AC): ___
```

> **L2 method of work.** Use the team's shared six-clause AI-AC template: confidence, refusal, latency, disclosure, feedback, negative AC. Every AI feature story gets an AI-AC draft before **Three-Amigos review**. That is a short review with Product / BA, Engineering, and QA. They check that the story, AC, edge cases, and tests agree before build starts. Clauses without a threshold are flagged in the PR checklist.
>
> **L3 method of work.** An AC agent reads the user story and decided change, generates all six AI-AC clauses with thresholds, and opens a PR. CI validates that each clause has a measurable threshold. Your job is to tighten weak thresholds, run the Three-Amigos review, and merge.

**Tips.**
- If an AC says *“the estimate should be accurate,”* add the observable threshold.
- Keep the negative AC. The worst AI failures are the behaviours nobody forbade.
- Phrase each AC as observable behaviour rather than opinion.

**Outcome.** Six testable AI-AC for the decided change. They feed the prototype and handoff.

<details>
<summary><b>Sample AI-AC for the availability assistant</b> — draft yours first</summary>

```text
AI-AC1 (confidence): WHEN stock-confidence < 0.7, THEN label "Likely in stock"
  (not "In stock") and show the last-confirmed time inline.
AI-AC2 (refusal/fallback): WHEN the SAP sync for a store is > 30 min stale OR
  the signal is missing, THEN show "Can't confirm right now — call the store"
  + the store phone, and suppress the green in-stock state.
AI-AC3 (latency): The availability indicator resolves within 1.5 s (p95);
  > 1.5 s shows a skeleton; a 4 s timeout triggers AI-AC2.
AI-AC4 (disclosure): The indicator carries an "Estimated from store data" label;
  tapping it shows how recent the data is and that it's not a guarantee.
AI-AC5 (feedback): "Was this accurate?" appears on the pickup-confirmation screen;
  a "wrong at pickup" report is logged with store + SKU (stock-keeping unit) + timestamp.
AI-AC6 (negative AC): The assistant MUST NOT state an exact unit count, promise a
  guaranteed hold, or show a green "In stock" state below 0.7 confidence.
```

</details>

---

##### Kata K 3.W.6 — Build the lo-fi prototype

```yaml
kata_id: 3.W.6
consumes_from: [3.W.4, 3.W.5]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.5.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** vibe-code a 3-screen clickable mockup of the decided change. **Vibe-code** here means generating a rough working UI from a plain-language prompt, then editing it by inspection. Include low-confidence and fallback states.

**Tools, cost, and access**
- Primary tools: EPAM-approved Figma AI (Make) or CodeMie Claude.
- Alternatives: [v0](https://v0.dev), [Lovable](https://lovable.dev), Claude Artifacts, or pen + paper + photos.
- Claude Artifacts needs no account. v0 and Lovable use Google/GitHub sign-in.

**Challenge.** A prototype that only shows the green *“in stock”* state hides the point of the feature. The value is in how it behaves when the AI is unsure. Keep it rough. The outcome is *“demonstrates the change,”* rather than visual polish.

**Input.** `03-decision.md` and `04-ai-ac.md`.

> **Fallback:** use the decided change in the K 3.W.5 answer key.

**Goal.** Create `05-mockup.html` or photos. The prototype is a clickable 3-screen flow:

1. product page with availability indicator;
2. reserve / confirm;
3. pickup confirmation.

It must show the confidence cue and fallback state from K 3.W.5, not only the happy path.

**Superpower moment.** You can show how the fix behaves when the AI is unsure, not only when it works.

**Steps.**
1. Take the decided change and its AI-AC.
2. Prompt the prototype tool for a rough, unbranded 3-screen flow.
3. Require the low-confidence label and the *“can't confirm — call the store”* fallback to appear.
4. Iterate until the flow is clickable.
5. Save the URL, HTML, or photos as `05-mockup.html` / photos.

> **L2 method of work.** Use the team's shared lo-fi screen-prompt library. It has one structured prompt per screen type: availability card, confirmation, and error state. More than 70% of initial prototype screens are AI-generated before designer composition. “Rough, no branding” is a required prompt constraint.
>
> **L3 method of work.** A prototype generation agent reads the `SPEC.md` slice and generates a 3-screen clickable prototype draft. Your job is to audit four criteria: AC coverage, emotion-led flow, error states present, and correct confidence cue. Then adjust and merge.

**Tips.**
- Tools add polish by default. Keep the prototype ugly, so people critique the flow.
- Include low-confidence and fallback states. They are the whole feature.
- Stop at three rough screens. One perfect screen teaches less.

**Outcome.** A clickable lo-fi prototype of the redesigned moment. It feeds the handoff and validation plan.

---

##### Kata K 3.W.7 — Package the agent-ready handoff

```yaml
kata_id: 3.W.7
consumes_from: [3.W.5, 3.W.6]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.6.sample.md
```

**Time:** ~15 min | **Difficulty:** Advanced
**Audience:** all learners — see-and-do; specialists go production-grade in the Deep series
**Micro-skill:** tie at least 3 AI-AC to components, variants, tokens, placement, and visual gates. Then package `CONTEXT.md` and `SPEC.md` for an AI coding agent.

**Tools, cost, and access**
- Primary tool: any text or Markdown editor. Skeletons are supplied below.
- Optional: CodeMie Claude or DIAL to draft `CONTEXT.md` / `SPEC.md` from your inputs. You audit the result.

**Challenge.** Behaviour-level AC tell a developer *what* should happen. The handoff says *which component, which state, which token, and where*. Prose written for a human loses nuance when an AI agent consumes it. Structured fields survive.

**Input.** `04-ai-ac.md` and `05-mockup.html` / photos.

> **Fallback:** use the K 3.W.5 answer key plus the prototype description.

**Goal.** Create:

- `06-context.md` — a **CONTEXT.md** file (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#contextmd`);
- `06-spec.md` — a **SPEC.md** file (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#specmd`).

Together, they form an agent-ready handoff with at least 3 AI-AC refined to component / variant / token / placement / visual gate. The pack must pass the six-point Definition of Handoff Done.

**Superpower moment.** You can hand an AI coding agent enough context to build the feature without a follow-up question.

**Steps.**
1. Refine 3 AI-AC to design specifics using the 6-slot template below.
2. Fill `06-context.md`: feature in one sentence, user, technical environment, hard constraints, out-of-scope, related artefacts.
3. Fill `06-spec.md`: at least 2 components, states, design tokens, linked AC, and asset references.
4. Run the six-point Definition of Handoff Done.
5. Fix any failed checkbox before “shipping.”

```text
AI-AC refinement template (6 slots)
  Component · Variant · Color token · Typography · Placement · Visual gate

Definition of Handoff Done — all 6 must pass
  [ ] User story + base AC present
  [ ] ≥ 3 AI-AC refined to component / variant / token / placement / visual gate
  [ ] CONTEXT.md covers feature + audience + environment + constraints + out-of-scope
  [ ] SPEC.md lists ≥ 2 components with states + token references
  [ ] Asset / data reference explicit and resolvable
  [ ] Negative AC ("must NOT") carried into SPEC.md
```

> **L2 method of work.** Use the team's shared `CONTEXT.md` and `SPEC.md` templates. Every handoff follows the same structure. The Definition-of-Handoff-Done checklist gates the drop. Design tokens are committed in machine-readable format, rather than locked in a Figma file.
>
> **L3 method of work.** A handoff agent reads the design spec and tokens, generates `CONTEXT.md` + `SPEC.md` as a PR, and runs a completeness check. Missing required fields block the merge. Your job is to review, approve, and verify that the coding agent can consume the pack without follow-up questions.

**Tips.**
- Write for the agent as well as the human. Structured fields survive better than prose nuance.
- Carry the negative AC into `SPEC.md`. The agent does what is written.
- Give every asset or data reference a path or description.

**Outcome.** The **Agent-Ready Handoff** (Module 300 index carry-forward §4.2 — **300-DESIGN:Index**, curriculum repo: `./modules/300-design/300-index.md#42--agent-ready-handoff-wide`): `CONTEXT.md` + `SPEC.md` + refined AI-AC.

<details>
<summary><b>Sample refinement + CONTEXT.md / SPEC.md skeleton</b></summary>

```text
AI-AC1 (confidence) — design refinement:
  Component: AvailabilityIndicator   Variant: likely (confidence < 0.7)
  Color token: color.text.warning-muted   Typography: typography.label.s
  Placement: inline, right of the store name on the product page
  Visual gate: WHEN confidence < 0.7 → label "Likely in stock" + show
               last-confirmed time; the green "In stock" state is suppressed.

# CONTEXT.md — Availability assistant
## Feature in one sentence
An AI availability indicator estimates whether an item is collectable at a
nearby Meridian store, with confidence, a freshness label, and a no-confirm fallback.
## Who uses it → click-&-collect shoppers on the product page.
## Technical environment → React + design tokens; SAP inventory sync (15–30 min);
   estimate computed server-side; non-PII data only.
## Hard constraints → must not guarantee a hold; GDPR/CCPA on any personalised surface.
## Out of scope → reservation holds, loyalty, pricing.
## Related artifacts → SPEC.md, 04-ai-ac.md, 05-mockup.html

# SPEC.md — Availability assistant
## Components → AvailabilityIndicator (states: in-stock / likely / cannot-confirm /
   loading), StoreList (ranked by confidence + distance).
## Linked AC → AI-AC1/2/4 refined above; AI-AC6 (negative) carried verbatim.
## Tokens → color.text.warning-muted, typography.label.s, spacing.sm.
```

</details>

---

##### Kata K 3.W.8 — Draft the validation plan and narrative

```yaml
kata_id: 3.W.8
consumes_from: [3.W.4, 3.W.6]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.6.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** draft a 5-question task-based usability test plan and a 1-page narrative with benefit, cost, and outcome metric.

**Tools, cost, and access**
- Primary tool: DIAL, CodeMie Claude, Claude, or ChatGPT, plus Markdown.
- If AI access is unavailable, write the tasks and narrative by hand.

**Challenge.** A redesign without validation is a guess with better production values. Test the user's task instead of asking for preference. The narrative also needs one number, so the team can tell later whether the redesign worked.

**Input.** `03-decision.md` and `05-mockup.html` / photos.

> **Fallback:** use the decided change in the K 3.W.5 answer key.

**Goal.** Create two files:

- `07-validation-plan.md` — 5 usability questions phrased as tasks;
- `07-narrative.md` — a 1-pager with benefit, engineering cost, design cost, content cost, and one expected outcome metric with a number.

**Superpower moment.** You can prove a redesign worked with a task-based test and one number to move.

**Steps.**
1. Write 5 usability questions as tasks. Example: *“Show me how you'd check whether this item is collectable at a store near you today.”*
2. Include at least one low-confidence or fallback task.
3. Draft the 1-pager: benefit, engineering cost, design cost, content cost, expected outcome metric.
4. Put one number on the outcome. Example: cut click-&-collect cancellation from 7% to < 3%.
5. Save `07-validation-plan.md` and `07-narrative.md`.

> **L2 method of work.** Use the team's shared validation plan template: 5 task-based questions, success metrics, risk list. AI drafts the plan from the AC set. The designer tightens task phrasing. Opinion questions are flagged in the PR checklist.
>
> **L3 method of work.** A validation agent reads the AC set and prototype spec, then generates the validation plan as a PR. CI validates that all test questions start with “show me how you'd…” rather than preference phrasing. Your job is to review the tasks for real-world grounding, adjust, and merge.

**Tips.**
- Convert opinion prompts into tasks.
- Add a number to the outcome. *“Improve the experience”* cannot be validated.
- Include the happy path and the low-confidence / fallback path.

**Outcome.** A validation plan and narrative that complete the **Journey Redesign Pack** (Module 300 index carry-forward §4.1 — **300-DESIGN:Index**, curriculum repo: `./modules/300-design/300-index.md#41--journey-redesign-pack-wide`).

---

> **Series total: ~120 min** across eight 15-minute katas. You leave with a **Journey Redesign Pack** (journey map + workshop decision + clickable prototype + validation plan + narrative) and an **Agent-Ready Handoff** (AI-AC + `CONTEXT.md` + `SPEC.md`). Both use the same Meridian feature. Both are ready to hand to Architecture, Engineering, and QA through the Module 300 index carry-forward map (§4 — **300-DESIGN:Index**, curriculum repo: `./modules/300-design/300-index.md#4--carry-forward`).
