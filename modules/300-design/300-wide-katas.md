---
type: kata-series
series_id: 3.W
module_id: 300
title: Wide kata series — redesign a journey from evidence into an agent-ready handoff
created: 2026-05-27
last_reviewed: 2026-06-24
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

> *Goal:* turn lived evidence into a feasibility-gated, workshop-driven journey redesign — delivered as a clickable lo-fi prototype plus an agent-ready recommendation pack, all on one Meridian feature.
>
> *Superpower moment:* "I took a real user journey, gathered evidence on where it breaks, ran a workshop to redesign it, built a clickable prototype of the fix, and packaged it so an AI coding agent could build it — checking first whether AI even belonged." Anyone — not only a designer — can read the result and see *what* breaks for the user, *what* we changed, *how it behaves when the AI is unsure*, and *how we'll know it worked*.
>
> *Persona:* non-role-learner — anyone on the team who collaborates with a designer (or stands in for one) on AI-native work.
>
> *Reference case:* Case A — Meridian (the cross-channel availability / click-&-collect assistant). Hold it constant across all eight katas.
>
> *Artefact folder (curriculum repo):* `./modules/300-design/artefacts/300-wide/` — you create one file per kata here as you go (each kata's **Goal** names it), and you can find worked output examples there. The `_fallbacks/` subfolder holds worked samples of the katas later ones build on — read one *after* drafting your own, or drop it in as a ready-made input if you join the series mid-way.
>
> *How to read every kata.* Each title starts with a verb. Each kata is hard-capped at ~15 minutes — when a step runs long, stop and use the supplied template. Read each kata as **produce vs consume**: the **Goal** is the file you *produce* (save it to the artefact folder above), and the **Input** is what you *consume* from the previous kata — with a **Fallback** sample so you can join mid-series without the previous file. Two katas (K 3.W.2 heuristic review, K 3.W.4 synthesis) include an adversarial AI step — run it in a **fresh AI session**, never the one that produced the work.
>
> *Pick your subject once.* Use a real AI feature from your project if you have one; otherwise run on **Reference Cases** — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md`). The whole series anchors on one Meridian feature: the **cross-channel availability / click-&-collect assistant** — the AI surface that tells a shopper whether an item is really on the shelf at a nearby store before they reserve it and drive over. Stay on it across all eight katas so the artefacts compound.

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 3.W.1 — Frame the job & gate the AI

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** writing a Jobs-To-Be-Done statement for the feature **and** running a two-branch AI-feasibility gate to a Yes / Conditional / No verdict.

**Tools, cost, and access.**
- Primary tool: any text / Markdown editor — free; the feasibility checklist below is pre-built (you only mark it).
- Optional: an EPAM-approved AI — DIAL (chat) or CodeMie Claude (coding agent, used conversationally) — or Claude / ChatGPT, to critique your JTBD.
- If you have no AI access: the kata completes by hand from the brief below.

**Challenge.** Two questions decide whether this feature should exist before anyone designs it: is the *job* real (an outcome, not a feature), and does AI *belong* here at all? The most common reason an AI feature fails by month 3 is that nobody asked the gate questions at month 1 — and the second most common is that the team built a faster solution to the wrong job.

**Input.** The condensed Meridian brief below. This kata is the series root — nothing feeds it. (Using your own feature? Swap in its one-paragraph brief.)

> **Meridian availability assistant — brief.** Meridian Retail Group (omnichannel retail, 1,400 stores, 22 countries) loses ~7% of "click & collect" orders to cancellation at pickup because online stock doesn't match the shelf ("phantom stock"). The proposed feature: an **AI availability assistant** on the product page that estimates whether an item is really collectable at a nearby store, from the SAP (the retailer's ERP) inventory sync + store-level signals, so the shopper doesn't drive over for nothing. **Data:** non-PII stock + store metadata to the AI; customer identity / order history stay out of the AI path. **Tools policy:** EPAM CodeMie pre-approved; third-party AI (Claude / GPT / Gemini) permitted for delivery with anonymised inputs. **Open gates:** SAP sync latency is 15–30 min (stock can be stale); GDPR/CCPA apply to any personalised surface; no EU AI Act high-risk classification expected, but unconfirmed.

**Goal.** A `00-jtbd-feasibility.md` holding (a) one JTBD statement for the availability assistant, (b) the marked two-branch feasibility checklist, and (c) a Yes / Conditional / No verdict per branch with a one-line rationale and an approved-tools list the next katas run on.

**Superpower moment.** You can tell — before anyone designs a screen — whether an AI feature should exist at all, and on what conditions.

**Steps.**
1. Write the JTBD: *"When [situation], I want [motivation], so I can [outcome]."* Name who the user is (the click-&-collect shopper — not the store associate).
2. Mark each row of the two-branch checklist below **Yes / Conditional / No** from the brief.
3. Write the verdict: one line per branch + the approved-tools list for the rest of the series.
4. (Optional) Paste your JTBD into a fresh chat AI and ask it to find the hidden solution-assumption; tighten the outcome clause.

```
Branch 1 — AI IN THE PROCESS (us using AI to design/deliver)        Y / C / N
  - Client permits AI tools for delivery?
  - Sensitive data kept out of AI inputs?
  - Approved toolset named?
Branch 2 — AI IN THE PRODUCT (the availability assistant itself)    Y / C / N
  - Stock data ready + fresh enough for the promise we'd make?
  - Regulatory framework clear (GDPR/CCPA; AI-Act class)?
  - Worst-case understood (who's harmed if the estimate is wrong)?
```

> **L2 method of work:** The team's shared JTBD structured prompt + pre-built feasibility checklist template are in the team repo. You fill in the project-specific fields; the AI critiques your outcome clause. JTBD + verdict lands in under 10 minutes.
>
> **L3 method of work:** A feature-brief agent reads `feature-brief.md` and produces `00-jtbd-feasibility.md` as a PR. Your job: review the outcome clause for solution-masquerade, correct the verdict if needed, merge. No blank document.

**Tips:**
- JTBD names a solution ("I want a stock widget") instead of an outcome ("…so I don't drive to the store for nothing").
- Skipping the gate because "the client already asked for it" — they may not have asked the gate questions.
- Conflating Branch 1 and Branch 2 — they carry separate permissions, data, and risks; mark them separately.

**Outcome.** A JTBD + feasibility verdict that tells the team whether to proceed and on what conditions. Carries into every later kata.

<details>
<summary><b>Sample JTBD + verdict</b> (don't peek before you've drafted your own)</summary>

```
JTBD: When I need an item today and a Meridian store is nearby, I want to know
      it's actually collectable there right now, so I can pick it up on my way
      without risking a wasted trip.
User: the click-&-collect shopper (not the store associate).

Branch 1 (AI in process): Conditional — CodeMie pre-approved; third-party AI
  only with anonymised inputs. Approved toolset: CodeMie Claude, Claude, v0/Lovable.
Branch 2 (AI in product): Conditional — stock data is 15–30 min stale, so we can
  estimate ("likely") but MUST NOT promise exact units or guarantee a hold; GDPR/CCPA
  apply only if the surface personalises; worst-case is a confident false promise →
  wasted trip → churn, which the design must mitigate (confidence + fallback).
```

</details>

##### Kata K 3.W.2 — Walk & map the journey with evidence

```yaml
kata_id: 3.W.2
consumes_from: [3.W.1]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.1.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** capturing a journey map from lived evidence (with emotion) and running a Nielsen heuristic review via a vision-capable LLM.

**Tools, cost, and access.**
- Primary tools: a real comparable service (any retailer's click-&-collect) **or** the supplied journey below; a vision-capable AI — **DIAL** (chat, with a vision model) or Claude / ChatGPT — for the heuristic review; a plain Markdown table for the map (Mermaid optional, for a visual).
- If you can't screenshot a real service: use the supplied journey description and screen list — the mapping + heuristic discipline is the point.

**Challenge.** A journey map without emotion is only a flowchart — it tells you the steps but not *where to redesign*. The phantom-stock pain doesn't live in the click; it lives in the moment of disappointment at the counter. Evidence-led mapping puts the redesign where the pain is.

**Input.** The JTBD + brief from K 3.W.1.
**Fallback:** if you skipped it, the supplied journey below stands alone.

> **Supplied journey (click-&-collect, today):** search item online → product page shows "In stock" → reserve for store pickup → drive to store → associate checks shelf → item not there → cancellation + refund offered. Screens to review: product page (availability label), reservation confirmation, pickup-counter email.

**Goal.** Two files. `01-journey-map.md` — a table of the click-&-collect steps, each row tagged with the user's emotion and up to 3 frustrations, with the single drop-off step marked for the whole journey (optionally also drawn as a Mermaid `flowchart`). `01-heuristics.md` — a Nielsen heuristic review naming, for each finding, the heuristic violated *and* the screen element.

![Journey map anatomy: the five zones — actor, phases, actions, emotions, and opportunities — laid over the click-and-collect shopper journey from search to resolution, with the worst-emotion step marked as the redesign target](diagrams/journey-map-anatomy.svg)

**Superpower moment.** You can point to the exact moment a journey breaks and prove it with evidence, not opinion.

**Steps.**
1. Walk the journey end-to-end (a real retailer, or the supplied one). For each step record: action · emotion · up to 3 frustrations. Then mark the one step where the user gives up — the drop-off for the whole journey.
2. Capture it as a table in `01-journey-map.md` (columns: Step · Emotion · Frustrations · Drop-off?). Optionally render the flow as a Mermaid `flowchart` for a visual — Mermaid shows up in GitHub / GitLab / Obsidian / VS Code, but the table is the deliverable.
3. In a **fresh** AI session, feed 3–5 screenshots (or the screen descriptions) with Nielsen's 10 heuristics and ask for violations.
4. Cross-check the AI's findings against your lived friction; keep only those where you can name the heuristic violated **and** quote the screen element.

> **L2 method of work:** The team's shared journey-map scaffold and Nielsen heuristic review prompt are in the prompt library. The map template enforces the five zones (actor / phases / actions / emotions / opportunities) — a missing emotion field is flagged in the PR checklist.
>
> **L3 method of work:** A journey-mapping agent reads the brief and generates the journey-map table (emotion + frustrations per step), plus a heuristic scorecard. CI validates emotion fields present for all steps. Your job: audit the findings, tag each heuristic finding as confirmed or discarded, merge.

**Tips:**
- Mapping the *ideal* journey instead of the real one — map what happens, including the cancellation.
- A heuristic review that "agrees with everything" — force "name the heuristic AND quote the element," discard the rest.
- A journey with steps but no emotion — you'll redesign the wrong moment.

**Outcome.** An evidence-backed journey map + a heuristic review that pinpoints where to intervene. Feeds the workshop.

##### Kata K 3.W.3 — Prepare & run a generative workshop

```yaml
kata_id: 3.W.3
consumes_from: [3.W.2]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.2.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** turning journey frustrations into a runnable workshop that closes one decision, then facilitating "How Might We" framing + divergent ideation.

**Tools, cost, and access.**
- Primary tool: an EPAM-approved AI — **DIAL** (chat) or **CodeMie Claude** (coding agent, used conversationally) — or Claude / ChatGPT — + Markdown (or Miro / FigJam free). The workshop skeleton below is pre-built — you fill the decision + the ideation.
- Solo + AI is the fallback if you can't gather real teammates.

**Challenge.** A workshop with no decision to make is a meeting. The fastest way to waste eight people is to "align on availability" without naming the call to be made. This kata forces a decision and then opens — not closes — the solution space around it.

![Workshop diverge-converge structure: frustrations expand into ten How-Might-We questions and three ideas per theme during divergence, then converge through a scored impact-by-effort matrix to one decided change with a named owner; the rule is to name the decision before booking the room](diagrams/workshop-diverge-converge.svg)

**Input.** The journey frustrations + drop-off from K 3.W.2.
**Fallback:** the supplied frustration list below.

> **Pre-built workshop skeleton (fill the brackets):** Goal: decide **[the one decision]**. Decision-owner: **Sarah Chen (Head of CX)**. Participants: CX, Retail Ops (David Park), one regional GM (Marco Rossi), eng lead. Timeboxes: 5m frame · 15m diverge (HMW + ideas) · 10m converge (next kata). Out of scope: pricing, loyalty.
>
> **Fallback frustrations:** "In stock" label is binary and wrong; no signal that stock is uncertain; cancellation happens *after* the drive; no alternative store offered.

**Goal.** `02-workshop.md` holding (a) a workshop plan — the **one decision to close**, the named **decision-owner**, goals/tasks (decide vs explore), timeboxes, participants — and (b) 10 HMW questions clustered into 3 themes with 3 ideas per theme.

**Superpower moment.** You can turn a vague "let's improve this" into a workshop that actually closes a decision.

**Steps.**
1. Name the **one decision** the workshop must close (e.g., *"Do we show estimated availability with a confidence cue, or hide it until a store confirms?"*). Write the decision-owner.
2. Fill the skeleton's goals/tasks (what must be *decided* vs *explored*) and timeboxes.
3. Generate 10 "How Might We" questions from the frustrations; cluster into 3 themes.
4. Ideate 3 solutions per theme — diverge, capture everything, judge nothing yet.

> **L2 method of work:** The team's shared workshop template (decision + owner + HMW prompt) is in the prompt library. Any team member can run a solo + AI workshop from the template in 15 minutes. HMW quality check (names a user moment, not a feature) is documented in team onboarding.
>
> **L3 method of work:** A workshop-prep agent reads the journey frustrations and generates the HMW set + clustered workshop plan as a PR. Your job: validate that the named decision is real and the HMWs name user moments — not solutions. Merge and run.

**Tips:**
- A workshop that closes no decision — name the call before you book the room.
- HMWs that restate features ("how might we make the app faster") — force the "we" to name a user moment.
- Converging during divergence — keep judging out of the ideation step.

**Outcome.** A runnable workshop plan + a divergent idea set, both anchored to one decision. Feeds synthesis.

> **Cap note.** This kata folds workshop *prep* and *run* into 15 minutes by supplying the skeleton. If a learner test overruns, split into K 3.W.3a (prepare) / K 3.W.3b (run) and fold the K 3.W.8 narrative into validation to stay ≤ 8 katas.

##### Kata K 3.W.4 — Synthesise & decide the change

```yaml
kata_id: 3.W.4
consumes_from: [3.W.3]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.3.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** converging a divergent idea set into a ranked, decided shortlist with a defensible rationale.

**Tools, cost, and access.**
- Primary tool: an EPAM-approved AI — **DIAL** (chat) or **CodeMie Claude** (coding agent, used conversationally) — or Claude / ChatGPT — + a spreadsheet (Google Sheets / Excel). Free.
- If you have no sheet tool: a Markdown table works for the scoring.

**Challenge.** Divergence is cheap; convergence is where teams flinch. The trap is shipping the loudest idea instead of the highest-scoring one — or scoring impact while ignoring effort. This kata makes the decision explicit and traceable.

**Input.** The HMW idea set from K 3.W.3.
**Fallback:** the supplied idea set below.

> **Fallback idea set:** (1) confidence-graded label ("Likely in stock — confirmed 12 min ago"); (2) "reserve & we'll confirm in 10 min" hold; (3) show 3 nearby stores ranked by confidence; (4) hide availability until store confirms; (5) live associate shelf-check request.

**Goal.** `03-synthesis.xlsx` (ideas clustered + scored impact × effort, 1–5) and `03-decision.md` (the chosen change, a one-paragraph rationale vs the runner-up, and the owner).

**Superpower moment.** You can defend why one redesign won over the rest — with a score, not the loudest voice.

**Steps.**
1. Cluster + de-duplicate the ideas.
2. Score each on impact × effort (1–5 each) in the sheet.
3. In a **fresh** AI session, ask it to challenge your top pick (what would make it fail?); keep or revise.
4. Write the decision: the chosen change + rationale vs the runner-up + the owner (Sarah Chen).

> **L2 method of work:** The team's shared scoring matrix template and synthesis prompt (pre-seeded with impact/effort dimensions) are in the prompt library. Decision rationale follows a standard format (chosen + rationale + runner-up + owner) — documented in team onboarding.
>
> **L3 method of work:** A synthesis agent reads the HMW idea set, scores each on impact × effort using the project's scoring criteria, and opens a PR with the ranked matrix and a recommended top pick. Your job: challenge the top pick with the adversarial question, decide, and merge with the rationale.

**Tips:**
- Picking the loudest idea, not the highest-scoring — the score and the decision must agree, or the rationale must explain the override.
- Scoring impact while ignoring effort — a 5-impact / 5-effort idea is not a quick win.
- No named owner — an unowned decision doesn't ship.

**Outcome.** One decided change with a defensible rationale. Feeds the AC, prototype, and validation.

##### Kata K 3.W.5 — Write AI-aware acceptance criteria

```yaml
kata_id: 3.W.5
consumes_from: [3.W.4]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.4.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** extending the decided change into a user story + six testable AI-specific acceptance-criteria clauses.

**Tools, cost, and access.**
- Primary tool: any text / Markdown editor — free.
- Optional: an EPAM-approved AI — **DIAL** (chat) or **CodeMie Claude** (coding agent, used conversationally) — or Claude / ChatGPT — to pressure-test that each clause is falsifiable.

**Challenge.** AI features need acceptance criteria that traditional (non-AI) features don't. For the availability assistant the costliest failure is a confident false promise — so the negative AC ("must NOT guarantee a hold") and the confidence/fallback clauses are what separate a useful feature from a churn engine.

**Input.** The decided change from K 3.W.4 (the availability behaviour).
**Fallback:** the decided change in the answer key below.

**Goal.** `04-ai-ac.md` — a user story for the decided change + six AI-specific AC clauses (confidence, refusal / fallback, latency, disclosure, feedback, negative AC), each with a number, threshold, or observable condition.

**Superpower moment.** You can write down how an AI feature must behave when it's unsure — in terms a quality-assurance (QA) team can test.

**Steps.**
1. Write the user story for the decided change (AS a shopper / I WANT / SO THAT).
2. Read the 4 base AC supplied below (happy path + empty states).
3. Fill one testable clause per AI dimension — confidence, refusal/fallback, latency, disclosure, feedback, negative.
4. Compare with the answer key; tighten any clause that isn't falsifiable.

```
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

> **L2 method of work:** The team's shared six-clause AI-AC template (confidence / refusal / latency / disclosure / feedback / negative AC) is in the repo. Every AI feature story gets an AI-AC draft before Three-Amigos review. Clauses without a threshold are flagged in the PR checklist.
>
> **L3 method of work:** An AC agent reads the user story and decided change, generates all six AI-AC clauses with thresholds, and opens a PR. CI validates each clause has a measurable threshold. Your job: tighten any clause where the threshold isn't falsifiable, run Three-Amigos, merge.

**Tips:**
- Behaviour-level AC with no testable threshold ("the estimate should be accurate").
- Skipping the negative AC — the worst AI failures are what it does that nobody forbade.
- AC phrased as opinions instead of observable conditions.

**Outcome.** Six testable AI-AC for the decided change. Feeds the prototype and the handoff.

<details>
<summary><b>Sample AI-AC for the availability assistant</b> (don't peek before drafting your own)</summary>

```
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

##### Kata K 3.W.6 — Build the lo-fi prototype

```yaml
kata_id: 3.W.6
consumes_from: [3.W.4, 3.W.5]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.5.sample.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** vibe-coding a 3-screen clickable mockup of the decided change, including its low-confidence and fallback states.

**Tools, cost, and access.**
- Primary tools: EPAM-approved **Figma AI (Make)** / **CodeMie Claude**; industry alternatives (engagement-approved): [v0](https://v0.dev) / [Lovable](https://lovable.dev) (free tiers) / Claude Artifacts. OR pen + paper + photos.
- No account needed for Claude Artifacts; v0/Lovable sign in with Google/GitHub.

**Challenge.** A prototype that only shows the green "in stock" state hides the entire point of the feature — the value is in how it behaves when the AI is *unsure*. Keep it ugly; the outcome is "demonstrates the change," not "looks shippable."

**Input.** The decided change (K 3.W.4) + the AI-AC (K 3.W.5).
**Fallback:** the decided change in the K 3.W.5 answer key.

**Goal.** `05-mockup.html` (or photos) — a clickable 3-screen flow (product page with the availability indicator → reserve/confirm → pickup confirmation) that shows the **confidence cue and the fallback state** from K 3.W.5, not only the happy path.

**Superpower moment.** You can show, in a clickable screen, how the fix behaves when the AI isn't sure — not only when it works.

**Steps.**
1. Take the decided change and its AI-AC.
2. Prompt the vibe-coding tool for a 3-screen flow; require the low-confidence label and the "can't confirm — call the store" fallback to appear.
3. Iterate until it's clickable through the flow.
4. Save the URL or screenshots as `05-mockup.html` / photos.

> **L2 method of work:** The team's shared lo-fi screen-prompt library (one structured prompt per screen type: availability card, confirmation, error state) is in the team repo. >70% of initial prototype screens are AI-generated before designer composition. "Rough, no branding" is a required prompt constraint — documented in the team's screen-prompt template.
>
> **L3 method of work:** A prototype generation agent reads the SPEC.md slice and generates a 3-screen clickable prototype draft. Your job: audit against the four criteria (AC coverage, emotion-led flow, error states present, correct confidence cue), adjust, merge.

**Tips:**
- Tools add polish — keep it ugly; the point is the flow, not the finish.
- Prototyping only the happy path — the low-confidence + fallback states are the whole feature.
- Over-iterating past 15 min — three rough screens beat one perfect one.

**Outcome.** A clickable lo-fi prototype of the redesigned moment. Feeds the handoff and the validation plan.

##### Kata K 3.W.7 — Package the agent-ready handoff

```yaml
kata_id: 3.W.7
consumes_from: [3.W.5, 3.W.6]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.6.sample.md
```

**Time:** ~15 min | **Difficulty:** Advanced
**Audience:** all learners (see-and-do; specialists go production-grade in the Deep series)
**Micro-skill:** tying ≥ 3 AI-AC to components / tokens and packaging a CONTEXT.md + minimal SPEC.md an AI coding agent can build from.

**Tools, cost, and access.**
- Primary tool: any text / Markdown editor — free. Skeletons supplied below.
- Optional: an EPAM-approved AI — **CodeMie Claude** (coding agent) or **DIAL** (chat) — to draft CONTEXT.md / SPEC.md from your inputs — then you audit.

**Challenge.** Behaviour-level AC tell a developer *what*; the handoff ties it to *which component, which state, which token, where*. Written for a human, the nuance is lost on an AI agent; written as structured fields, the agent builds it without a follow-up question. This is "see-and-do" at Wide depth — the full per-component pack is Deep.

**Input.** The prototype (K 3.W.6) + the AI-AC (K 3.W.5).
**Fallback:** the answer key from K 3.W.5 + the prototype description.

**Goal.** `06-context.md` + `06-spec.md` — an agent-ready handoff with ≥ 3 AI-AC refined to component / variant / token / placement / visual gate, passing the six-point Definition of Handoff Done.

**Superpower moment.** You can hand an AI coding agent everything it needs to build the feature without a single follow-up question.

**Steps.**
1. Refine 3 AI-AC to design specifics using the 6-slot template (one done for you below).
2. Fill `06-context.md` (feature in one sentence · who uses it · technical environment · hard constraints · out-of-scope · related artifacts).
3. Fill a minimal `06-spec.md` (≥ 2 components + states + design tokens + linked AC + asset references).
4. Run the 6-point Definition of Handoff Done; fix any fail before "shipping."

```
AI-AC refinement template (6 slots):
  Component · Variant · Color token · Typography · Placement · Visual gate

Definition of Handoff Done (all 6 must pass):
  [ ] User story + base AC present
  [ ] ≥ 3 AI-AC refined to component / variant / token / placement / visual gate
  [ ] CONTEXT.md covers feature + audience + environment + constraints + out-of-scope
  [ ] SPEC.md lists ≥ 2 components with states + token references
  [ ] Asset / data reference explicit and resolvable
  [ ] Negative AC ("must NOT") carried into SPEC.md
```

> **L2 method of work:** The team's shared CONTEXT.md and SPEC.md templates are in the repo. Every handoff follows the same structure; the Definition-of-Handoff-Done checklist gates the drop. Design tokens are committed in machine-readable format — not locked in a Figma file.
>
> **L3 method of work:** A handoff agent reads the design spec and tokens, generates CONTEXT.md + SPEC.md as a PR, and runs a completeness check. Missing required fields block the merge. Your job: review, approve, and verify the AI coding agent can consume the pack without follow-up questions.

**Tips:**
- Writing for human readers, not the agent — structured fields survive, prose nuance doesn't.
- Dropping the negative AC from SPEC.md — the agent does what's written.
- An asset/data reference with no path or description — the agent can't build what it can't resolve.

**Outcome.** The **Agent-Ready Handoff** (carry-forward §4.2): CONTEXT.md + SPEC.md + refined AI-AC.

<details>
<summary><b>Sample refinement + CONTEXT.md/SPEC.md skeleton</b></summary>

```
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
## Who uses it  → click-&-collect shoppers on the product page.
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

##### Kata K 3.W.8 — Draft the validation plan & narrative

```yaml
kata_id: 3.W.8
consumes_from: [3.W.4, 3.W.6]
dependency_fallback: artefacts/300-wide/_fallbacks/3.W.6.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** drafting a 5-question task-based usability test plan + a 1-pager narrating benefit / cost / outcome metric.

**Tools, cost, and access.**
- Primary tool: an EPAM-approved AI — **DIAL** (chat) or **CodeMie Claude** (coding agent, used conversationally) — or Claude / ChatGPT — + Markdown. Free.

**Challenge.** A redesign you can't validate is a guess with better production values. The plan has to test the *task* ("show me how you'd…"), not opinion ("do you like it?"), and the narrative has to put a single number on the outcome so the team can tell, later, whether it worked.

**Input.** The decided change (K 3.W.4) + prototype (K 3.W.6).
**Fallback:** the decided change in the K 3.W.5 answer key.

**Goal.** `07-validation-plan.md` (5 usability questions phrased as tasks) + `07-narrative.md` (a 1-pager: benefit + engineering cost + design cost + content cost + one expected outcome metric with a number).

**Superpower moment.** You can prove a redesign worked — with a task-based test and a single number to move.

**Steps.**
1. Write 5 usability questions as tasks (e.g., *"Show me how you'd check whether this item is collectable at a store near you today."*).
2. Draft the 1-pager: benefit · eng cost · design cost · content cost · expected outcome metric.
3. Force a single number on the outcome (e.g., cut click-&-collect cancellation from 7% to < 3%).
4. Save both files.

> **L2 method of work:** The team's shared validation plan template (5 task-based questions, success metrics, risk list) is in the prompt library. AI drafts the plan from the AC set; the designer tightens the task phrasing. Task questions that ask for opinions rather than observable actions are flagged in the PR checklist.
>
> **L3 method of work:** A validation agent reads the AC set and prototype spec, generates the validation plan (task questions, success metrics, risk list) as a PR. CI validates that all test questions are phrased as "show me how you'd…" rather than preference questions. Your job: review the tasks for real-world grounding, adjust, merge.

**Tips:**
- Test questions phrased as opinions ("do you like it?") — convert to tasks.
- No number on the outcome — "improve the experience" can't be validated.
- Testing only the happy path — include a low-confidence/fallback task.

**Outcome.** A validation plan + narrative that complete the **Journey Redesign Pack** (carry-forward §4.1).

---

> **Series total: ~120 min** across eight 15-min katas. You leave with a **Journey Redesign Pack** (journey map + workshop decision + clickable prototype + validation plan + narrative) and an **Agent-Ready Handoff** (AI-AC + CONTEXT.md + SPEC.md) — both on the same Meridian feature, both ready to hand to Architecture, Engineering, and QA (§4).
