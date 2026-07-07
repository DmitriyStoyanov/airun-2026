---
type: kata-series
series_id: 2.W
module_id: 200
title: Wide kata series — feature to developer-ready spec to release pack
created: 2026-05-26
last_reviewed: 2026-07-03
status: review
persona: non-role-learner
reference_case: A
superpower_moment: In eight 15-minute katas you take one feature from a vague idea to a one-page PRD and traceability matrix a developer could build from, then to a release-readiness and communication pack on one Meridian feature or your own, readable by anyone on the team.
end_to_end_artefact_folder: artefacts/200-wide/
tool_surface: [1, 2, 7, 9]
mechanic_surface: [markdown, spreadsheet, diagram, eval-table]
input_surface: [text, table, diagram]
output_surface: [markdown, spreadsheet, diagram]
katas: [2.W.1, 2.W.2, 2.W.3, 2.W.4, 2.W.5, 2.W.6, 2.W.7, 2.W.8]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Build a developer-ready spec pack and a release pack for one feature. You will frame the feature, write a vision, synthesize personas and a journey, map competitors, write stories and acceptance criteria, and score the backlog. Then you will compress the work into a one-page PRD and traceability matrix, and write release communications that trace back to shipped stories.

*Persona:* non-role-learner — you have shipped software and used an AI tool. This may be your first time taking a feature from vague intent to executable spec.

*Superpower moment:* By the end, you have a pack a developer could start from tomorrow. A teammate can open it and see what is being built, for whom, how success is measured, what is out of scope, and what shipped. Each kata is hard-capped at ~15 minutes.

*Reference case:* Use a real feature from your current project if you have one. Otherwise use **Case A — Meridian** from the course **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`). The worked chain uses one Meridian feature: the **cross-channel availability / click-&-collect assistant**. It tells a shopper whether an item is really on the shelf at a nearby store before they reserve it and drive over. Stay on one feature across all eight katas. That is how the artefacts compound into the carry-forward Spec Package (§4) that Design picks up.

*Artefact folder (curriculum repo):* `./modules/200-pm-ba/artefacts/200-wide/` — output examples live there.

> **How to read this series.**
>
> Each kata title starts with a verb. Treat the verb as the action. The outputs vary on purpose: Markdown, spreadsheet, diagram-as-code, and eval table. Two katas require a **fresh AI session**: K 2.W.2 for the vision attack and K 2.W.5 for the story/AC adversary pass. Critique the work in a new session, so the model does not defend its own draft.

> **Default tool.**
>
> Use **CodeMie** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#codemie`) — EPAM's AI-powered automation platform ([codemie.lab.epam.com](https://codemie.lab.epam.com/)) — for drafting, research, and critique. Outside EPAM, use any approved general AI chat: DIAL, Claude, ChatGPT, Gemini, or Copilot on the free tier. The workflow matters more than the brand of tool. Across the series, the rule is simple: AI drafts; you validate.

> **Production warning.**
>
> These katas are practice scaffolds. Ground and adjust them before using them in a production setup. Ungrounded prompts can produce unpredictable and unverified results.

The chain builds one pack. Keep every file in the same folder.

| Kata | Output | What it proves |
|---|---|---|
| K 2.W.1 | `00-feature.md` | The feature is narrow enough to specify. |
| K 2.W.2 | `01-vision.md` | The vision has a falsifiable metric and survived attack. |
| K 2.W.3 | `02-personas-journey.md` | The user picture names behaviour, friction, and unmet needs. |
| K 2.W.4 | `03-competitors.md` | The feature has a named differentiator and AI capability. |
| K 2.W.5 | `04-stories-acs.md` | Stories have ACs, error paths, NFRs, and one AI Eval Card. |
| K 2.W.6 | `05-backlog.xlsx` or `.csv` | The backlog is scored, sorted, and explainable. |
| K 2.W.7 | `06-prd.md` + `06-traceability.md` | The spec is one page and every story traces to a metric. |
| K 2.W.8 | `07-release-comms.md` | Release claims trace back to shipped stories. |

---

##### Kata K 2.W.1 — Frame the feature in five lines

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** frame a feature in five lines: product, feature, target user, expected behaviour, and success signal.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) for drafting and sharpening the frame.
- Alternatives: DIAL, Claude, or ChatGPT (free tier); Notion, Obsidian, or a plain `.md` file.
- If AI access is unavailable, write the five lines on paper and transcribe them. The artefact is what matters.

**Challenge.** A feature called *“anything customer-facing”* makes the whole series generic. A feature called *“AI availability assistant for click-&-collect shoppers”* gives the team something it can design, build, and test. Pick a feature with a real value debate, so the scope decision matters.

**Input.** A real feature from your project, or the Meridian availability assistant below. This kata is the series root.

> **Meridian availability assistant — brief.** Meridian Retail Group is an omnichannel retailer with 1,400 stores in 22 countries. It loses ~7% of click-&-collect orders to cancellation at pickup because online stock differs from shelf reality. This is “phantom stock.” The proposed feature is an **AI availability assistant** on the product page. It estimates whether an item is really collectable at a nearby store, using the SAP inventory sync and store-level signals, so the shopper avoids a wasted trip.

**Goal.** Create `00-feature.md`. The body has five feature lines plus one boundary line:

1. product;
2. feature;
3. target user;
4. expected behaviour;
5. success signal;
6. out of scope.

Use short frontmatter for `product`, `feature`, and `date`. Frontmatter is metadata, so it does not count toward the body lines.

**Superpower moment.** In fifteen minutes, *“we should build something”* becomes a feature frame the team can read and challenge.

**Steps.**
1. Create `00-feature.md` with frontmatter: `product`, `feature`, and `date`.
2. Use your own feature, or the Meridian availability assistant from the brief.
3. Write the five feature lines. Make the target user a behavioural segment, such as *“click-&-collect shoppers who reserve online to avoid a wasted trip.”*
4. Write the success signal as something measurable, even if the number is provisional.
5. Add one out-of-scope line. Save the file and trim any extra prose.

**Tips.**
- *“Improve the experience”* is too wide. Name one user moment: one screen, one decision, one task.
- *“Users”* is too vague. Name the behaviour that makes this group distinct.
- *“Users are happy”* is too soft. Name a signal the team can measure.

**Outcome.** A narrow feature frame that an AI, a designer, and a developer can reason about without guessing.

**Links.**
- [Marty Cagan — Product vs. feature teams](https://www.svpg.com/product-vs-feature-teams/)
- [Teresa Torres — Continuous Discovery Habits](https://www.producttalk.org/)

---

##### Kata K 2.W.2 — Draft the vision, then let AI attack the framing

```yaml
kata_id: 2.W.2
consumes_from: 2.W.1
dependency_fallback: artefacts/200-wide/00-feature.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** write a one-paragraph vision with a numeric outcome metric, then harden it with an adversarial AI critique.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM).
- Alternatives: DIAL, Claude, ChatGPT, Gemini, or Copilot.
- If AI access is unavailable, write the vision and self-critique it against the four-question filter from §1.2 (Deep). Mark it for a later AI pass.

**Challenge.** A vision should survive while the spec changes underneath it. Weak visions hide behind phrases like *“better experience.”* This kata forces a number, then attacks the framing before Engineering inherits it.

**Input.** `00-feature.md` from K 2.W.1.

> If you skipped K 2.W.1, paste this sample: *Product: Meridian retail site + app. Feature: AI availability assistant on the product page. Target user: click-&-collect shoppers who reserve online and pick up in store. Behaviour: tell the shopper whether an item is really collectable at a nearby store before they reserve. Success signal: % of click-&-collect orders cancelled at pickup (“phantom stock”).* This is the dependency-fallback rule.

**Goal.** Create `01-vision.md` with:

- one-paragraph product/solution vision;
- one-sentence problem statement;
- target user;
- one **numeric** outcome metric;
- three captured AI critiques;
- revised vision.

**Superpower moment.** You hold a one-paragraph vision with a number in it, and it has already survived a hostile review.

**Steps.**
1. Draft the vision, problem statement, target user, and outcome metric in `01-vision.md`.
2. Use a number in the metric, such as *“phantom-stock cancellations down from 7% to ≤2%.”*
3. **Open a fresh AI session.** Paste the draft and ask it to attack the framing: what is missing, vague, or unfalsifiable?
4. Capture the three sharpest critiques in the file.
5. Revise the vision and metric to answer the critiques. Save `01-vision.md`.

**Tips.**
- If the metric says *“better experience”*, add a measurement method.
- If the attack happens in the same session that drafted the vision, it will defend itself. Use a fresh session.
- If the vision describes only a UI element, restate the future state the user would care about.

**Outcome.** A one-paragraph vision with a falsifiable outcome metric. It becomes the anchor every downstream artefact traces back to.

---

##### Kata K 2.W.3 — Synthesise two personas and a journey from public research

```yaml
kata_id: 2.W.3
consumes_from: 2.W.1, 2.W.2
dependency_fallback: artefacts/200-wide/01-vision.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** synthesize two contrasting personas, one journey map, and three unmet needs from public research.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) with web/research mode.
- Alternatives: Perplexity (free), Claude / ChatGPT research mode, DIAL, or Gemini.
- If research mode is unavailable, use the model's training knowledge and label the personas `unverified — validate with real research before committing`.

**Challenge.** Specs built without a user picture solve the wrong problem confidently. AI can create a useful first draft from public research, but only if you force it past demographics into behaviour. *“32-year-old shopper”* gives little signal. *“Reserves online to avoid a wasted trip and phones the store because she distrusts the website”* tells the team what to build.

**Input.** `00-feature.md` and `01-vision.md`.

> Fallback: use the K 2.W.2 sample feature.

**Goal.** Create `02-personas-journey.md` with:

- two contrasting personas;
- each persona's goal, friction, and current workaround;
- one Mermaid `journey` diagram;
- a 1–5 satisfaction score on each journey step;
- the top three unmet needs.

**Superpower moment.** Anyone can open one file and see where the user's experience drops to its low point, plus the three needs the feature should meet.

**Steps.**
1. Ask the model for typical user research for your product category: behaviours, frustrations, and contexts.
2. Write two contrasting personas. Contrast them on goal, urgency, trust, risk tolerance, or workaround.
3. For each persona, name goal, friction, and current workaround.
4. Draw one Mermaid `journey` diagram from trigger to outcome. Give each step a 1–5 satisfaction score.
5. Name the top three unmet needs the journey exposes. Save `02-personas-journey.md`.

**Tips.**
- If personas drift into age or job title, rewrite them as behaviour + motivation + workaround.
- If both personas feel identical, make the contrast sharper.
- If AI cites research it cannot link, mark the claim `unverified` and validate it later.

**Outcome.** Two behavioural personas and a journey map that name three unmet needs. These become evidence for the stories and acceptance criteria.

**Links.**
- [NN/g — Personas: study guide](https://www.nngroup.com/articles/persona/)
- [NN/g — Journey mapping 101](https://www.nngroup.com/articles/journey-mapping-101/)

---

##### Kata K 2.W.4 — Map three competitors, name the differentiator, and lift one AI feature

```yaml
kata_id: 2.W.4
consumes_from: 2.W.1, 2.W.3
dependency_fallback: artefacts/200-wide/02-personas-journey.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** compare three adjacent products, name the differentiator your feature must own, and carry one strong AI capability forward.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) with research mode.
- Alternatives: Perplexity, Claude / Gemini research mode, DIAL, or manual review of product sites and app-store listings.
- If research mode is unavailable, use two competitors you know well instead of three guessed ones.

**Challenge.** *“We'll do it better”* is a wish, not a differentiator. A short competitor map shows how adjacent products solve the same job, where they are weak, and which dimension your feature should own. This is the viability / feasibility reality check from §1.1. It also spots the strongest competitor AI feature worth lifting into your own concept.

**Input.** `00-feature.md` and `02-personas-journey.md`.

> Fallback: use the K 2.W.2 sample feature.

**Goal.** Create `03-competitors.md` with:

- a comparison table;
- rows for three adjacent products plus `us`;
- columns for approach, strength, weakness, and differentiator dimension;
- one differentiator stated as a verb + specific dimension;
- one named **AI feature** lifted from the scan, or your own named AI capability if no competitor feature is worth lifting.

The AI feature carries forward into the PRD and the Deep series.

**Superpower moment.** One table shows where competitors are weak and what your feature must own. It ends the *“doesn't X already do this?”* debate with evidence.

**Steps.**
1. List three adjacent products that solve the same user job.
2. Research each product. Capture how it solves the job in two sentences.
3. Add strength and weakness for each product.
4. Add the `us` row. Look for the gap where competitors are weak or identical.
5. Name the differentiator as a verb plus a specific dimension. Example: *“tell the shopper whether it is really on the shelf, with a visible confidence level.”*
6. Pick the strongest AI feature from the scan and fold it into your feature or recommendation. For Meridian, sharpen the availability assistant against what you found. Save `03-competitors.md`.

**Tips.**
- If the differentiator says *“better UX”* or *“faster”*, add a measurable dimension.
- If all competitors look identical, dig for where they diverge in behaviour, trust, or fallback.
- If you picked three clones, add one adjacent product that solves the job differently.
- If no competitor ships a useful AI feature, name your own AI capability and justify it. The module still needs one AI capability for K 2.W.5 and the Deep path.

**Outcome.** A competitive map, one defensible differentiator, and one AI capability to carry into the spec.

---

##### Kata K 2.W.5 — Write user stories with acceptance criteria, then adversarially stress them

```yaml
kata_id: 2.W.5
consumes_from: 2.W.3, 2.W.2
dependency_fallback: artefacts/200-wide/02-personas-journey.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** write 8–12 user stories with Gherkin-style acceptance criteria, then run an AI adversary pass for missing edge cases, error paths, and NFRs.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) plus a Markdown editor.
- Alternatives: DIAL, Claude, ChatGPT, Gemini, or Copilot.
- If AI access is unavailable, write four stories by hand and run the adversary pass later.

**Challenge.** Acceptance criteria downstream into design, code, tests, and evals. That is why §1.1 calls ACs the highest-impact artefact in the role. Weak ACs only restate the story: *“when the user checks stock, the stock is shown.”* Useful ACs name behaviour, an error path, and a quality target. The team can fail them.

**Input.** `02-personas-journey.md` and `01-vision.md`. If you completed K 2.W.4, also use the named AI feature from `03-competitors.md`.

> Fallback: use the K 2.W.2 sample feature and write stories for the availability assistant.

**Goal.** Create `04-stories-acs.md` with:

- 8–12 **user stories** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#user-story`) in `As a … I want … so that …` form;
- **Gherkin** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#gherkin`) acceptance criteria for the top four stories;
- one AI-capability story written as an **AI Eval Card** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) stub;
- patched ACs that cover at least one error path and one **NFR** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#nfr`) per top story.

An AI Eval Card stub names confidence threshold, refusal trigger, latency ceiling, and fallback.

**Superpower moment.** Engineering and QA can see what *done* means for each top story. For the AI story, done is a threshold and fallback contract, not a vibe.

**Steps.**
1. Draft 8–12 stories in this shape: `As a [role], I want [action], so that [outcome].`
2. Write Given / When / Then ACs for the top four stories.
3. Pick one story that depends on the AI capability. Write it as an AI Eval Card stub: confidence threshold, refusal trigger, latency ceiling, fallback.
4. **Open a fresh AI session.** Ask it to name missing edge cases, error paths, and NFRs for each story.
5. Patch the top four stories so each has at least one error path and one NFR. Save `04-stories-acs.md`.

**Tips.**
- If the AC paraphrases the story, ask: *what can fail, and how would we know?*
- If the adversary pass happens in the same session, it will defend its own ACs. Use a fresh session.
- If stories specify UI implementation, strip them back to observable behaviour.

**Outcome.** A story set with acceptance criteria that Engineering and QA can build and test without guessing.

**Links.**
- [Cucumber — Gherkin reference](https://cucumber.io/docs/gherkin/reference/)
- [Mountain Goat Software — INVEST in good stories](https://www.mountaingoatsoftware.com/agile/user-stories)

---

##### Kata K 2.W.6 — Prioritise the backlog with RICE and named rationale

```yaml
kata_id: 2.W.6
consumes_from: 2.W.5
dependency_fallback: artefacts/200-wide/04-stories-acs.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** apply RICE or WSJF to a backlog and write a rationale for the top rows.

**Tools, cost, and access**
- Primary tool: Google Sheets or Excel plus CodeMie (EPAM) for critique.
- Alternatives: Airtable or a Markdown table; DIAL, Claude, or ChatGPT for critique.
- If a spreadsheet is unavailable, build the table in Markdown. The scoring discipline is the same.

**Challenge.** A prioritisation framework produces a ranked list. It is not the decision. **RICE** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#rice`) without honest confidence values becomes a wish list with maths on top. This is the prioritisation discipline from §1.2 (Deep): the framework informs; humans decide. This kata makes the uncertainty visible.

**Input.** `04-stories-acs.md`.

> Fallback: invent six plausible stories for the K 2.W.2 sample feature and score those.

**Goal.** Create `05-backlog.xlsx` or `05-backlog.csv`. Score every story from K 2.W.5 with RICE, sort by score, and write a one-sentence rationale for each of the top five rows. **WSJF** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#wsjf`) is acceptable if your team uses it.

**Superpower moment.** You hand the team a ranked backlog where the top item has a reason a colleague can challenge.

**Steps.**
1. Put each story in a row.
2. Add columns: Reach, Impact, Confidence, Effort, RICE score, Rationale.
3. Score each row. Limit Confidence to `{10%, 50%, 80%, 100%}`.
4. Ask AI to critique your lowest-confidence row and your highest-score row.
5. Sort by RICE score.
6. Write a one-sentence rationale for each of the top five. Save the file.

**Tips.**
- If every Confidence value is high, you are ranking enthusiasm. Use the constrained values.
- If the framework's #1 becomes the decision by default, pause. The framework informs; you decide and write the rationale.
- If Effort ignores dependencies, check the highest-score rows for hidden sequencing.

**Outcome.** A scored backlog where each top item carries a rationale the team can argue with.

**Links.**
- [Intercom — RICE: simple prioritization for PMs](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/)
- [Scaled Agile — WSJF](https://scaledagileframework.com/wsjf/)

---

##### Kata K 2.W.7 — Compress everything into a one-page PRD with a traceability matrix

```yaml
kata_id: 2.W.7
consumes_from: 2.W.2, 2.W.5, 2.W.6
dependency_fallback: artefacts/200-wide/04-stories-acs.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** produce a one-page PRD and a story-to-outcome traceability matrix.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) plus a Markdown editor.
- Alternatives: DIAL, Claude, ChatGPT, Google Docs, or a `.md` file.
- If AI access is unavailable, assemble the PRD by hand from prior artefacts. The compression is the skill.

**Challenge.** This is the developer-ready payload. A **Product Requirements Document (PRD)** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#prd`) works when every line earns its place. The traceability matrix proves that each story moves an outcome metric, and each metric has at least one story behind it.

**Input.** `01-vision.md`, `04-stories-acs.md`, and `05-backlog.xlsx`.

> Fallback: use the sample feature plus the stories you scored in K 2.W.6.

**Goal.** Create two files:

- `06-prd.md` — one page: problem, vision, target user, top stories with ACs, scope boundary, success metric, and one Decision Memory entry;
- `06-traceability.md` — a **traceability matrix** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`) linking each story to the outcome metric from K 2.W.2.

The **Decision Memory** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) entry names the biggest scope call, the reason, and the rejected alternative.

**Superpower moment.** You hold one page a developer could build from tomorrow, plus a matrix proving each line connects to the metric.

**Steps.**
1. Open the one-page PRD template in §2 Materials (`./modules/200-pm-ba/200-materials-links.md`). Use it as the skeleton.
2. Compress the vision, top stories/ACs, scope boundary, and success metric into the PRD.
3. Add a Decision Memory entry. Use the Module 100 template: `./modules/100-consulting-sme/decision-NNN-template.md`.
4. If AI drafts the entry, make it write the reasoning and rejected alternative, not only the decision.
5. Build the traceability matrix. Use rows for the top 5–8 stories and columns for the outcome metric(s).
6. Mark which story moves which metric.
7. Flag any story linked to no metric and any metric with no linked story. Save both files.

**Tips.**
- If the PRD spills past one page, trim to the load-bearing lines.
- If a metric has zero linked stories, drop it or add the story that moves it.
- Multiple stories can move one metric. The failure is a story with no metric or a metric with no story.

**Outcome.** A one-page PRD and traceability matrix — the developer-ready Wide superpower, readable by anyone on the team.

---

##### Kata K 2.W.8 — Turn the PRD into a release-readiness and communication pack

```yaml
kata_id: 2.W.8
consumes_from: 2.W.7
dependency_fallback: artefacts/200-wide/06-prd.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** produce a release-readiness and communication pack where every external claim traces to a shipped story.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) plus a Markdown editor.
- Alternatives: DIAL, Claude, ChatGPT, Gemini, or Copilot.
- If AI access is unavailable, write the pack by hand from the PRD. The discipline is traceability.

**Challenge.** The feature lifecycle ends when stakeholders know what shipped and the spec reflects reality. The common failure is overselling: the release note promises behaviour outside shipped stories. The traceability matrix keeps every claim honest.

**Input.** `06-prd.md` and `06-traceability.md` from K 2.W.7.

> If you skipped K 2.W.7, paste this sample: *Feature — Meridian availability assistant. Shipped stories: (1) show a real-stock badge on the product page; (2) show a confidence level when stock is uncertain; (3) suggest the nearest store with confirmed stock. Deferred: reserve-and-hold. Outcome metric: phantom-stock cancellations at pickup.* This is the dependency-fallback rule.

**Goal.** Create `07-release-comms.md` with five parts:

1. release-scope confirmation: in / out / deferred, with each in-scope line tagged to its story;
2. two-to-three open risks, each with owner and one-line mitigation;
3. stakeholder notification for two audiences: delivery leads and business/external stakeholders;
4. `What's New` / release note with 3–5 bullets, verified against the traceability matrix;
5. one line naming which spec section to update after release.

**Superpower moment.** Anyone on the team can read the release pack and trust that every promise to a customer traces back to something that shipped.

**Steps.**
1. Create `07-release-comms.md`.
2. From the PRD stories and scope boundary, write the release-scope confirmation. Tag each in-scope line with its story.
3. Name two-to-three open risks. Give each an owner and a one-line mitigation.
4. Draft two stakeholder messages:
   - delivery leads get scope, risks, and timeline;
   - business/external stakeholders get value and timeline in plain language.
5. Write a `What's New` / release note with 3–5 bullets.
6. Check each release-note bullet against the traceability matrix. Cut any bullet that does not trace to a shipped story.
7. Add one line naming which spec section needs an update to reflect what shipped. Save.

**Tips.**
- If the release note promises behaviour no story delivered, cut the bullet. The matrix is the source of truth.
- If an open risk says *“it might break”*, name the specific risk, owner, and mitigation.
- If one message tries to serve every audience, split it. Delivery leads need risk; stakeholders need value and timing.
- If the scope confirmation re-lists the whole backlog, rewrite it as a boundary: in / out / deferred.

**Outcome.** A release-readiness and communication pack where every external claim traces to a shipped story.
