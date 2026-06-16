---
type: kata-series
series_id: 2.W
module_id: 200
title: Wide kata series — feature to developer-ready spec to release pack
created: 2026-05-26
last_reviewed: 2026-06-15
status: review
persona: non-role-learner
reference_case: A
superpower_moment: In eight 15-minute katas you take a feature from a vague idea to a one-page PRD and traceability matrix a developer could build from — then to a release-readiness and communication pack — on one Meridian feature (or your own), readable by anyone on the team.
end_to_end_artefact_folder: artefacts/200-wide/
tool_surface: [1, 2, 7, 9]
mechanic_surface: [markdown, spreadsheet, diagram, eval-table]
input_surface: [text, table, diagram]
output_surface: [markdown, spreadsheet, diagram]
katas: [2.W.1, 2.W.2, 2.W.3, 2.W.4, 2.W.5, 2.W.6, 2.W.7, 2.W.8]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Produce a developer-ready spec pack and release pack for one feature — the Meridian availability assistant, or a real feature from your own project — a one-page **Product Requirements Document** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#prd`) (PRD), a traceability matrix, and a release-readiness/communication pack, backed by a vision, two personas, a journey, a named differentiator, 8–12 user stories with acceptance criteria, and a prioritised backlog.

*Persona:* non-role-learner. A reader with no PM or BA in the seat, who has shipped software and used an AI tool, but has never taken a feature from idea to executable spec.

*Superpower moment:* By the end of the eight Wide katas you take a feature from a vague idea to a pack a developer could start building tomorrow — and then to a release-readiness and communication pack — on a real product you chose. Anyone, not only a PM, can read the result and see *what* is being built, *for whom*, *how we'll know it worked*, and *what shipped*. Each kata is hard-capped at ~15 minutes.

*Reference case:* Use a real feature from your current project if you have one; otherwise run on **Case A — Meridian** from the course **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`). The whole series anchors on one Meridian feature: the **cross-channel availability / click-&-collect assistant** — the AI surface that tells a shopper whether an item is really on the shelf at a nearby store before they reserve it and drive over. The worked fallback chain below follows it. **Stay on one subject across all eight katas** so the artefacts compound into the carry-forward Spec Package (§4) that Design picks up on the same feature.

*Artefact folder (curriculum repo):* `./modules/200-pm-ba/artefacts/200-wide/` — you can find output examples there.

> *How to read every kata in this block.* Each title starts with a verb — read it as a command. The output mechanic varies across the eight (Markdown, a spreadsheet, a diagram-as-code, an eval table) so you practise a range of formats, not only prose. Two katas (W.2 and W.5) require a **fresh AI session** for their adversarial step — do not critique work in the same session that produced it.
>
> *Default tool.* This series runs on **CodeMie** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#codemie`) — EPAM's AI-powered automation platform ([codemie.lab.epam.com](https://codemie.lab.epam.com/)) — as the default surface for every drafting, research, and critique step. It is the EPAM-sanctioned default for requirements and spec work. Outside EPAM, any general AI chat works identically — DIAL, or Claude / ChatGPT on the free tier — so every kata below stays runnable; the skill is the workflow, not the tool. For the fresh-session steps (W.2, W.5), open a new CodeMie conversation (or a different chat).

##### Kata K 2.W.1 — Frame the feature in five lines

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** framing a feature scope in five lines (product, feature, target user, expected behaviour, success signal).

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) — draft and sharpen the five lines here, then save into any Markdown editor
- Alternatives: DIAL, Claude, or ChatGPT (free tier); Notion, Obsidian, or a plain `.md` file
- If you don't have access: write the five lines on paper, then transcribe — the artefact is what matters

**Challenge.** If the feature is "anything customer-facing," the rest of the series turns generic and the PRD reads like a textbook. The highest-impact move you make all module is narrowing to one specific user moment in fifteen minutes. Pick a feature with a *real value debate* (not "dark mode") — something a team could reasonably disagree about shipping.

**Input.** A real feature from your project, or the Meridian availability assistant (brief below). No prior kata feeds this one — it is the series root.
> **Meridian availability assistant — brief.** Meridian Retail Group (omnichannel retail, 1,400 stores, 22 countries) loses ~7% of "click & collect" orders to cancellation at pickup because online stock doesn't match the shelf ("phantom stock"). The proposed feature: an **AI availability assistant** on the product page that estimates whether an item is really collectable at a nearby store, from the SAP inventory sync + store-level signals, so the shopper doesn't drive over for nothing.

**Goal.** A five-line `00-feature.md` naming: product · feature · target user · the one expected behaviour · the success signal (one line each), plus one line stating what is explicitly **out of scope**.

**Superpower moment.** In fifteen minutes you turn "we should build something" into a single sentence anyone on the team can read and know exactly what is — and isn't — being built.

**Steps.**
1. Open `00-feature.md`. Add frontmatter: `product`, `feature`, `date`.
2. Take your own feature, or the Meridian availability assistant from the brief above.
3. Write the five lines: product · feature · target user (a named segment, not "users") · the single expected behaviour · the success signal (something the team could measure).
4. Add one line naming a boundary — what is *not* in scope for this feature.
5. Save. If the file runs past six lines, trim.

**Tips: failure modes I've actually seen.**
- "Anything customer-facing" or "improve the experience" → force naming a single user moment (one screen, one decision, one task).
- Target user is "users" or a demographic → name a behavioural segment ("click-&-collect shoppers who reserve online to avoid a wasted trip").
- Success signal is "users are happy" → name something measurable, even if you guess the number for now.

**Outcome.** You have a five-line feature frame narrow enough that an AI — and a developer — can say specific things about it. It is the substrate the rest of the series builds on.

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
**Micro-skill:** writing a one-paragraph vision with a numeric outcome metric, then hardening it against an adversarial AI critique.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM)
- Alternatives: DIAL, Claude, or ChatGPT (free tier); Gemini, Copilot
- If you don't have access: write the vision, then self-critique against the four-question filter from §1.2 (Deep) — pass, but flag for a later AI pass

**Challenge.** A vision survives across iterations while the spec changes underneath it (§1.1). But most vision drafts hide a vague outcome ("a better experience") that no team could ever move. This kata forces a number and then stress-tests the whole framing with a fresh adversarial pass — the discipline that catches hand-waving before it reaches engineering.

**Input.** `00-feature.md` from K 2.W.1.
> If you skipped K 2.W.1, paste this sample: *Product: Meridian retail site + app. Feature: AI availability assistant on the product page. Target user: click-&-collect shoppers who reserve online and pick up in store. Behaviour: tell the shopper whether an item is really collectable at a nearby store before they reserve. Success signal: % of click-&-collect orders cancelled at pickup ("phantom stock").* (Dependency-fallback rule.)

**Goal.** A `01-vision.md` holding: a one-paragraph product/solution vision, a one-sentence problem statement, the target user, and one **numeric** outcome metric — followed by three captured AI critiques and a revised vision.

**Superpower moment.** You hold a one-paragraph vision with a number in it that already survived a hostile review — the kind of framing a skeptical exec can't wave away.

**Steps.**
1. In `01-vision.md`, draft a one-paragraph vision, a one-sentence problem statement, the target user, and one outcome metric with a number (e.g., *"phantom-stock cancellations down from 7% to ≤2%"*).
2. **Open a fresh AI session.** Paste the draft and prompt it to *attack the framing* — what's missing, what's hand-wavy, what's unfalsifiable.
3. Capture the three sharpest critiques in the file.
4. Revise the vision and the metric to answer them.

**Tips: failure modes I've actually seen.**
- Outcome metric is "better experience" or "more engagement" → force a number and a measurement method ("phantom-stock cancellation rate, measured weekly").
- The "attack" is run in the same session that wrote the vision → it praises its own work; use a fresh session (see the preamble note above).
- Vision describes a feature ("add a stock badge") → restate as a future state a user would care about.

**Outcome.** You have a one-paragraph vision with a falsifiable outcome metric that already survived an adversarial pass — the anchor every downstream artefact traces back to.

---

##### Kata K 2.W.3 — Synthesise two personas and a journey from public research

```yaml
kata_id: 2.W.3
consumes_from: 2.W.1, 2.W.2
dependency_fallback: artefacts/200-wide/01-vision.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** synthesising two contrasting personas + one journey map + three unmet needs from public research.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) with web/research mode
- Alternatives: Perplexity (free), Claude / ChatGPT research mode, DIAL, Gemini
- If you don't have access to research mode: use the model's training knowledge and label the personas "unverified — validate with real research before committing"

**Challenge.** Specs built without a user picture solve the wrong problem confidently. AI can synthesise a credible first picture from public research in minutes — but only if you force it past demographics into *behaviour*. A persona that says "32-year-old shopper" tells you nothing; one that says "reserves online to avoid a wasted trip and currently phones the store to check stock because she doesn't trust the website" tells you what to build.

**Input.** `00-feature.md` and `01-vision.md`.
> Fallback: use the K 2.W.2 sample feature above.

**Goal.** A `02-personas-journey.md` containing two contrasting personas (each: goal · friction · current workaround), one journey map for your feature rendered as a Mermaid `journey` diagram (each step carrying a 1–5 satisfaction score), and a named list of the top three unmet needs.

**Superpower moment.** Anyone can open the file and see, in one diagram, where your user's experience drops to its low point — and the three needs that fixing it would meet.

**Steps.**
1. Prompt the model for typical user research for your product category (behaviours, frustrations, contexts).
2. Synthesise two *contrasting* personas — for each, name the goal, the friction, and the current workaround (not age/job title).
3. Render the journey map as a Mermaid `journey` diagram: the steps the user takes from trigger to outcome, each with a 1–5 satisfaction score so the emotional low point is visible in the chart.
4. Name the top three unmet needs the journey exposes. Save.

**Tips: failure modes I've actually seen.**
- Personas drift into demographics ("32-year-old marketer") → force "behaviour + motivation + current workaround" for each.
- Both personas are the same person with different names → make them *contrast* on goal or risk tolerance.
- AI cites research it can't actually link → mark any uncited claim "unverified" and note it needs real validation.

**Outcome.** You have two behavioural personas and a journey that name three unmet needs — the evidence base your stories and acceptance criteria will reference.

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
**Micro-skill:** mapping how three adjacent products solve the same problem, naming the differentiator the feature must own, and folding the strongest competitor AI feature into your own.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) with research mode
- Alternatives: Perplexity / Claude / Gemini research mode (free tier), DIAL; or manual review of product sites + app-store listings
- If you don't have access to research mode: use two competitors you already know well rather than three guessed ones

**Challenge.** "We'll do it better" is not a differentiator — it's a wish. Knowing exactly how three competitors solve the same problem is what lets you name the one dimension your feature will own, and it stops the spec from quietly re-building what already exists. This is the viability/feasibility reality check the SVPG risks demand (§1.1). The scan also has a second job: spotting the strongest AI feature a competitor ships and folding it into your own — that lifted AI capability is what carries into the PRD and the whole Deep eval series.

**Input.** `00-feature.md`, `02-personas-journey.md`.
> Fallback: use the K 2.W.2 sample feature above.

**Goal.** A `03-competitors.md` holding a comparison table (rows = three adjacent products + "us"; columns = approach · strength · weakness · the differentiator dimension), one named differentiator stated as a verb + a specific dimension, and one named **AI feature** lifted from the scan (a competitor's strongest, or your own if none is worth lifting) that carries forward into the PRD (K 2.W.7) and the Deep series.

**Superpower moment.** One table shows where every competitor is weak and the single dimension your feature will own — the kind of evidence that ends a "but doesn't X already do this?" debate.

**Steps.**
1. List three adjacent products that solve the same job for your user.
2. Run research mode on each; build the comparison table — one row per product, capturing "how they solve it" in two sentences (approach), plus its strength and weakness.
3. Add the "us" row, then identify where all three competitors are weak or identical — that gap is your opening.
4. Name the differentiator your feature must own in the final column: a verb + a specific dimension (e.g., *"tell the shopper whether it's really on the shelf, with a confidence the others don't show"*).
5. Pick the single strongest **AI feature** a competitor ships and fold it into your feature or recommendations (for Meridian, the availability assistant is already that AI feature — sharpen it against what you found). This is the AI feature K 2.W.5 writes an AI Eval Card story for and the Deep series evaluates. Save.

**Tips: failure modes I've actually seen.**
- The differentiator is "better UX" or "faster" with no number → force a verb + a specific, measurable dimension.
- All three competitors are described identically → dig until you find where they actually diverge.
- You picked three direct clones → include at least one *adjacent* product that solves the job differently.
- No competitor ships an AI feature worth lifting → name your own AI capability and justify it; the feature still needs one AI capability to carry into K 2.W.5 and the Deep series.

**Outcome.** You have a competitive map, one defensible differentiator, and one named AI feature lifted from the scan — enough to drive a scope decision and seed the AI story the rest of the module builds on.

---

##### Kata K 2.W.5 — Write user stories with acceptance criteria, then adversarially stress them

```yaml
kata_id: 2.W.5
consumes_from: 2.W.3, 2.W.2
dependency_fallback: artefacts/200-wide/02-personas-journey.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** writing 8–12 user stories with Gherkin-style acceptance criteria, then running an AI-adversary pass for missing edge cases, error paths, and **non-functional requirements** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#nfr`) (NFRs).

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) + a Markdown editor (Notion optional)
- Alternatives: DIAL, Claude, or ChatGPT (free tier); Gemini, Copilot
- If you don't have access: write 4 stories by hand and run the adversary pass on those

**Challenge.** Acceptance criteria are the highest-impact artefact in the role: they downstream into designs, code, and tests (§1.1). But AI happily writes ACs that merely paraphrase the story ("the user can check stock" → "when the user checks stock, the stock is shown"). The discipline that makes them real is the adversarial pass: *what's the error path? what's the NFR?* on every story.

**Input.** `02-personas-journey.md` (the unmet needs) and `01-vision.md`.
> Fallback: use the K 2.W.2 sample feature above; write stories for the availability assistant.

**Goal.** A `04-stories-acs.md` with 8–12 **user stories** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#user-story`) in "As a … I want … so that …" form, **Gherkin** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#gherkin`)-style acceptance criteria (Given/When/Then) on the top four, one story that involves an AI capability written instead as an **AI Eval Card** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) stub (confidence threshold · refusal trigger · latency ceiling · fallback), and — after an adversarial pass — patched ACs covering at least one error path and one **NFR** per top story.

**Superpower moment.** You hand over a spec where Engineering and QA can see exactly what "done" means for every story — including the AI one, where "done" is a number, not a vibe.

**Steps.**
1. Draft 8–12 stories: *"As a [role], I want [action], so that [outcome]."*
2. Write Gherkin ACs (Given/When/Then) for the top four stories. For one story that depends on an AI capability, write its AC as an AI Eval Card stub instead (confidence threshold, refusal trigger, latency ceiling, fallback) — a probabilistic system can't be pinned by Given/When/Then alone.
3. **Open a fresh AI session.** Prompt it as an adversary: for each story, name the missing edge cases, error paths, and NFRs.
4. Patch the ACs so each top story names at least one error path and one NFR (latency, cost, accuracy, accessibility). Save.

**Tips: failure modes I've actually seen.**
- The AC paraphrases the story → force "what's the error path?" and "what's the NFR?" on every story.
- The adversary pass runs in the same session → it defends its own ACs; use a fresh session (see the preamble note above).
- Stories specify *how* (UI details) instead of *what* (behaviour) → strip implementation back to the observable behaviour.

**Outcome.** You have 8–12 stories with acceptance criteria that name error paths and NFRs — the contract Engineering and QA can build and test against without guessing.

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
**Micro-skill:** applying **RICE** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#rice`) (Reach × Impact × Confidence ÷ Effort) or **WSJF** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#wsjf`) to a backlog with a named rationale per row.

**Tools, cost, and access**
- Primary tool: Google Sheets or Excel (free / included) + CodeMie (EPAM) for the critique
- Alternatives: Airtable or a Markdown table; DIAL, Claude, or ChatGPT (free tier) for the critique
- If you don't have access to a spreadsheet: build the table in Markdown — the scoring discipline is identical

**Challenge.** A prioritisation framework produces a ranked list, not a decision — and RICE without honest confidence scores becomes a wish-list dressed up as maths (§1.2). This kata trains the discipline that makes the ranking trustworthy: constrained confidence values and a written rationale the team can challenge.

**Input.** `04-stories-acs.md`.
> Fallback: invent 6 plausible stories for the K 2.W.2 sample feature and score those.

**Goal.** A `05-backlog.xlsx` (or `.csv`) scoring every story from K 2.W.5 with RICE, sorted by score, with a one-sentence rationale on each of the top five rows.

**Superpower moment.** You hand the team a ranked backlog where the top item carries a reason a colleague can argue with — not a black box that says "trust the maths."

**Steps.**
1. Put each story in a row. Add columns: Reach, Impact, Confidence, Effort, RICE score, Rationale.
2. Score each. Constrain Confidence to {10%, 50%, 80%, 100%} — no other values.
3. Ask the AI to critique your lowest-confidence row and your highest-score row.
4. Sort by RICE score; write a one-sentence rationale for each of the top five. Save.

**Tips: failure modes I've actually seen.**
- RICE without real Confidence becomes wish-list ranking → constrain Confidence to {10%, 50%, 80%, 100%}.
- The framework's #1 is treated as the decision → the framework informs; *you* decide and write the rationale.
- Effort ignores dependencies → check the highest-score rows for hidden sequencing before trusting them.

**Outcome.** You have a scored, sorted backlog where every top item carries a rationale a teammate could challenge — not a black-box ranking.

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
**Micro-skill:** producing a one-page **PRD** plus a story-to-outcome-metric **traceability matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#traceability-matrix`).

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) + Markdown editor (Notion optional)
- Alternatives: DIAL, Claude, or ChatGPT (free tier); Google Docs, a `.md` file
- If you don't have access: assemble the PRD by hand from your prior files — the compression is the skill

**Challenge.** This is the superpower payload: the single pack a developer could start from. The discipline that makes it trustworthy is traceability — every story should connect to the outcome metric, and every metric should have at least one story moving it. A metric with zero linked stories is a dead metric; a story linked to no metric is unjustified scope.

**Input.** `01-vision.md`, `04-stories-acs.md`, `05-backlog.xlsx`.
> Fallback: use the sample feature plus the stories you scored in K 2.W.6.

**Goal.** A `06-prd.md` (one page: problem · vision · target user · top stories with ACs · scope boundary · success metric, closing with a one-paragraph **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) entry naming the single biggest scope call you made, the reason, and the alternative you rejected) **and** a `06-traceability.md` matrix linking each story to the outcome metric from K 2.W.2, with any unlinked story or dead metric flagged.

**Superpower moment.** You hold one page a developer could start building from tomorrow — and a matrix that proves every line of it is there to move a metric, with the one big cut you made on the record.

**Steps.**
1. Compress vision + top stories/ACs + scope boundary + success metric into a one-page PRD (use the PRD template referenced in §2 Materials). Close it with a one-paragraph Decision Memory entry (template: **100-CONSULTING-SME**, curriculum repo: `./modules/100-consulting-sme/decision-NNN-template.md`): the biggest scope call you made across the series, the reason, and the alternative you rejected. If the AI drafts it, make it write the reasoning, not only the decision.
2. Build the traceability matrix: rows = stories (top 5–8), columns = the outcome metric(s) from K 2.W.2; mark which story moves which metric.
3. Flag any story linked to no metric (unjustified) and any metric with no linked story (dead — drop it).
4. Save both files.

**Tips: failure modes I've actually seen.**
- The PRD spills past one page → it's become a document, not a brief; trim to the load-bearing lines.
- A metric has zero linked stories → it's a dead metric; drop it or add the story that moves it.
- Multiple stories link to one metric → that's fine; a metric with *no* story is the real problem.

**Outcome.** You hold a one-page PRD and a traceability matrix — the developer-ready pack that *is* the Wide superpower, readable by anyone on the team.

---

##### Kata K 2.W.8 — Turn the PRD into a release-readiness and communication pack

```yaml
kata_id: 2.W.8
consumes_from: 2.W.7
dependency_fallback: artefacts/200-wide/06-prd.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** producing a release-scope confirmation, a stakeholder notification, and a release note from a **PRD** — with every external claim traced to a shipped **story**.

**Tools, cost, and access**
- Primary tool: CodeMie (EPAM) + a Markdown editor
- Alternatives: DIAL, Claude, or ChatGPT (free tier); Gemini, Copilot
- If you don't have access: write the pack by hand from your PRD — the discipline is tracing every claim back to a story, not the drafting

**Challenge.** The feature lifecycle doesn't end at the developer-ready pack — it ends when stakeholders know what shipped and the spec reflects reality. The recurring failure is overselling: the release note promises behaviour the stories never delivered, and three months later no one can tell what was real. Writing the release story straight from the traceability matrix keeps every claim honest — if a bullet doesn't trace to a shipped story, it doesn't ship in the note.

**Input.** `06-prd.md` and `06-traceability.md` from K 2.W.7.
> If you skipped K 2.W.7, paste this sample: *Feature — Meridian availability assistant. Shipped stories: (1) show a real-stock badge on the product page; (2) show a confidence level when stock is uncertain; (3) suggest the nearest store with confirmed stock. Deferred: reserve-and-hold. Outcome metric: phantom-stock cancellations at pickup.* (Dependency-fallback rule.)

**Goal.** A `07-release-comms.md` holding five parts: (1) a release-scope confirmation (in / out / deferred, each in-scope line tagged with the story it came from); (2) two-to-three named open risks, each with an owner and a one-line mitigation; (3) a stakeholder notification for two audiences — delivery leads and business/external — with release content and timeline; (4) a "What's New" / release note (3–5 bullets) verified against the **traceability matrix**; (5) one line naming which spec section to update once it ships.

**Superpower moment.** Anyone on the team can read your release pack and trust that every promise to a customer traces back to something that actually shipped.

**Steps.**
1. Open `07-release-comms.md`. From the PRD's stories and scope boundary, write the release-scope confirmation: what's in this release, what's deferred — tag each in-scope line with its story.
2. Name two-to-three open risks that could block or delay release; give each an owner and a one-line mitigation.
3. Draft a stakeholder notification for two audiences — delivery leads (scope + risks + timeline) and business/external stakeholders (value + timeline, plain language).
4. Write the "What's New" / release note (3–5 bullets). Check each bullet against the traceability matrix; cut any that doesn't trace to a shipped story.
5. Add one line naming which spec section needs updating to reflect what shipped. Save.

**Tips: failure modes I've actually seen.**
- The release note promises behaviour no story delivered → cut any bullet that doesn't trace to the matrix; the matrix is the source of truth.
- An open risk reads "it might break" → name a specific risk, an owner, and a mitigation.
- One message is sent to every audience → split it; delivery leads need scope and risk, stakeholders need value and timeline.
- The scope confirmation re-lists the whole backlog → confirm the *boundary* (in / out / deferred), not every story.

**Outcome.** You can take a developer-ready PRD through to a release-readiness and communication pack where every external claim traces to a shipped story.
