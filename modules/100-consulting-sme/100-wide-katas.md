---
type: kata-series
series_id: 1.W
module_id: 100
title: Wide kata series — ambiguous intent to an exec-ready opportunity pack
created: 2026-05-25
last_reviewed: 2026-06-01
status: review
persona: non-role-learner
reference_case: A
superpower_moment: In eight 15-minute katas you run a consulting engagement end-to-end with AI in the loop — narrowing a playground, sourcing a market scan, validating pain points against real signal, scoring use cases, sketching a defensible ROI, and hardening an exec deck against a fresh-eyes pre-mortem — ending with an opportunity pack anyone on the team can read.
end_to_end_artefact_folder: artefacts/100-wide/
tool_surface: [1, 2, 8, 9]
mechanic_surface: [markdown, spreadsheet, slide-deck, critique-deck]
input_surface: [text, transcript, table]
output_surface: [markdown, spreadsheet, slide-deck]
katas: [1.W.1, 1.W.2, 1.W.3, 1.W.4, 1.W.5, 1.W.6, 1.W.7, 1.W.8]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Produce an exec-ready opportunity pack for the industry or case you choose — a narrowed playground, a sourced market-and-trend scan, primary-signal-validated pain points, ten scored AI use cases, a one-page opportunity canvas, a sensitivity-tested ROI, a ten-slide executive narrative, and a pre-mortem-hardened deck.

*Persona:* non-role-learner. A reader with no consultant or SME in the seat, who has shipped work and used an AI tool, but has never run a discovery from ambiguous intent to a funded opportunity.

*Superpower moment:* By the end of the eight Wide katas you have run a consulting engagement end-to-end with AI in the loop, ending with an opportunity pack anyone on the team can read — what the opportunity is, who it is for, what it is worth, and the risk most likely to kill it. Each kata is hard-capped at ~15 minutes.

*Reference case:* Use a real engagement from your current project if you have one; otherwise pick **[Case A — Meridian](../001-reference-cases.md)** (omnichannel retail) or **[Case B — Kepler](../001-reference-cases.md)** (cloud-to-cloud migration) and **stay on one case across all eight katas** so your artefacts compound into the carry-forward Opportunity Brief (§4) that PROD/BA (Module 200) picks up.

*Artefact folder:* `artefacts/100-wide/` — every kata writes here. Each kata after the first declares a `consumes_from:` block; if you join mid-series, every kata names an inline fallback input.

> *How to read every kata in this block.* Each title starts with a verb — read it as a command. The output mechanic varies across the eight (Markdown, a spreadsheet, a slide deck, an adversarial critique) so you practise a range of formats, not only prose. Kata K 1.W.8 requires a **fresh AI session** for its pre-mortem — do not critique a deck in the same session that produced it.
>
> *Default tool.* Every drafting, research, and critique step runs on any general AI chat — ChatGPT or Claude (free tier), or **EPAM DIAL** on EPAM engagements. The skill is the workflow, not the tool. For the fresh-session step (K 1.W.8), open a new conversation.

##### Kata K 1.W.1 — Pick a narrow industry playground in five lines

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** framing an industry + sub-segment context in 5 lines that the rest of the series can build on.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM DIAL on EPAM engagements
- Markdown editor

**Challenge.** If the playground is too broad (*"retail"*), the rest of the series turns generic and the exec pack reads like a textbook chapter. Fifteen minutes spent narrowing scope is the highest-return move you make all module.

Use a real, recurring task from your current project — that's the highest-signal practice. If you don't have one, pick Reference Case A or B (§2 → Reference Cases) and stay on the same case across every kata in this module.

**Input.** Either: (a) your current engagement's industry context, or (b) Case A (Meridian — mid-market omnichannel retail) or Case B (Kepler — multinational P&C insurance).

**Goal.** A 5-line `00-playground.md` naming: industry · region · revenue band · regulatory pressure (1 line) · dominant business problem (1 line).

**Superpower moment.** In fifteen minutes you turn a vague industry label into a scope so specific that an AI can say true, non-generic things about it.

**Steps.**
1. Open `00-playground.md`. Add frontmatter: `case`, `industry`, `region`, `date`.
2. Pick a specific industry + region + revenue band (e.g., *"mid-size EU grocery retailer, €1–5B revenue"*). If using a Reference Case, narrow further than the case as published — pick a sub-segment.
3. Ask the assistant for the 3-bullet economics of the segment.
4. Note the regulatory pressure in one line (one or two named regulations, not *"varies"*).
5. State the dominant business problem in one line.
6. Save. If the file is more than 5 lines, trim.

**Tips: failure modes I've actually seen.**
- If the segment is *"retail"* or *"insurance,"* the rest of the series produces generic output that reads like a vendor whitepaper — narrow to revenue band + geography + segment.
- If the regulatory line is *"varies by jurisdiction,"* you have not committed to a playground — name two regulations or pick a single-jurisdiction sub-segment.
- If the dominant business problem reads as a feature wish (*"we need better personalisation"*), the brief downstream will be a wish list — restate as a measurable pain (*"category margin compressing 3% per year"*).

**Outcome.** You have a 5-line context narrow enough that an AI can write specific things about it — the substrate the rest of the Wide series builds on.

**Links.**
- [Reference Cases — Case A / Case B detail](../001-reference-cases.md)
- [Tony Ulwick — defining a market around the job-to-be-done](https://strategyn.com/jobs-to-be-done/)

---

##### Kata K 1.W.2 — Synthesise a one-page market and trend scan

```yaml
kata_id: 1.W.2
consumes_from: 1.W.1
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.1.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** synthesising a 1-page strategic context from 3 source domains (market, competitive, regulatory) with provenance.

**Tools, cost, and access**
- Claude / ChatGPT / Gemini Deep Research mode, or Perplexity Pro (free tier as fallback); EPAM DIAL (deep-research mode) on EPAM engagements
- Markdown editor

**Challenge.** A single AI prompt produces a fluent-but-shallow synthesis. The L3 hand-shape is *plan → query multiple sources → triangulate → write one page with provenance*.

**Input.** `00-playground.md` from Kata K 1.W.1. If you skipped it, paste 5 lines of context: industry, region, revenue band, regulatory line, dominant problem.

**Goal.** A one-page `01-context-brief.md` containing: market trends · competitive moves · regulatory shifts · three clustered strategic pain points · source list with named publications and dates.

**Superpower moment.** You hold a one-page market read where every claim names its source — the kind a skeptic can't wave away as *"the AI made it up."*

**Steps.**
1. Open `01-context-brief.md`. Paste the playground context at the top.
2. Run a Deep Research query: *"For [playground], synthesise (a) the top 3 market trends, (b) competitive moves by named players, (c) regulatory shifts in the past 18 months. Include source citations with dates."*
3. Cluster the output into 3 strategic pain points the segment is feeling now.
4. For each pain point, name the source-of-evidence. If a claim has no source, downgrade it to a hypothesis or drop it.
5. Trim to one page.

**Tips: failure modes I've actually seen.**
- Deep Research mode is freemium-gated on Claude — Perplexity free tier is the fallback. Don't waste minutes fighting the gate.
- If two of your three pain points come from a single analyst report, the triangulation is fake. Re-run with diversified sources or explicitly note the single-source risk.
- If the AI cites a URL that 404s, you've found why provenance is mandatory — flag the hallucination and replace the source.
- If the regulatory section is *"various regulations apply,"* you have not done a regulatory scan. Name two specific instruments with effective dates.

**Outcome.** You have a sourced 1-page context brief that grounds every later kata in the same factual frame.

**Links.**
- [Claude — web search and citations](https://docs.claude.com/en/docs/agents-and-tools/tool-use/web-search-tool)

---

##### Kata K 1.W.3 — Synthesise primary signal from interviews and a competitor teardown

```yaml
kata_id: 1.W.3
consumes_from: 1.W.1, 1.W.2
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.2.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** turning primary evidence — customer/support verbatims plus a hands-on competitor teardown — into quote-backed pain points, and re-rating the desk-research pain points against it.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM DIAL on EPAM engagements
- A transcript source: real interview / support-call recordings via Otter, Granola, Fireflies, or Whisper — or public earnings-call / app-store-review text as the fallback
- One competitor's live product to walk through (free trial or public demo)
- Markdown editor

**Challenge.** The market scan in Kata K 1.W.2 tells you what analysts *say*; it doesn't tell you what a user actually said or what a competitor's product actually does. Secondary sources average away the specific, quotable pain. The L3 move is to ground at least one pain point in a verbatim *you* captured and one in a teardown *you* ran — evidence collected, not evidence read.

**Input.** `00-playground.md` and `01-context-brief.md` from Katas K 1.W.1–K 1.W.2 (the three strategic pain points to validate). Fallback: if you have no real transcripts, paste 2–3 excerpts from a public earnings call, support forum, or app-store reviews for a company in your segment, plus notes/screenshots from walking one competitor's product flow.

**Goal.** `02-primary-signal.md` containing: (a) 5–8 customer verbatims clustered into 3–4 themes, each theme carrying ≥1 exact quote with its source; (b) a teardown of one competitor product structured as solved / partially-solved / unsolved for your segment; (c) the three context-brief pain points re-rated **confirmed / sharpened / contradicted**, each citing the verbatim or teardown finding that moved it.

**Superpower moment.** Anyone can see which customer pains are backed by a real quote you captured and a competitor gap you found — not by an analyst's assertion.

**Steps.**
1. Gather primary inputs: 2–3 interview/support-call transcripts (or the public-source fallback) + notes/screenshots from one competitor's actual product flow for the workflow your pain points touch.
2. Cluster the verbatims: *"Group these verbatims into 3–4 themes. Each theme must carry at least one exact quote (not a paraphrase) with its source. Flag any quote that contradicts the others."*
3. Teardown the competitor: structure what the product solves well, solves partially, and leaves unsolved for your segment — and for each *unsolved*, name the pain it leaves on the table.
4. Re-rate the three pain points from `01-context-brief.md`: mark each confirmed / sharpened / contradicted, citing the specific verbatim or teardown finding that moved it.
5. Save. Flag any pain point the primary signal *contradicts* — that's the highest-value finding in the file.

**Tips: failure modes I've actually seen.**
- If your "verbatims" are paraphrases, you've recreated desk research — a verbatim is an exact quote with a named source, or it doesn't count.
- If every pain point comes back *confirmed*, your primary signal isn't biting — primary research that only echoes the desk view added nothing. The sharpened or contradicted one is the finding.
- If the teardown reads *"they have features X, Y, Z,"* you've written a brochure — name what the product leaves *unsolved* for your segment; that gap is the opening.
- If you used only public sources because real transcripts were unavailable, mark it — earnings-call optimism is not the signal a frustrated support call is. Flag the source quality so the next kata doesn't over-trust it.

**Outcome.** You have primary-signal-validated pain points — at least one grounded in a real verbatim, one in a hands-on teardown — so the use cases you generate next target a pain you've confirmed exists, not one an analyst asserted.

**Links.**
- [Teresa Torres — Product Talk (continuous interviewing)](https://www.producttalk.org/)

---

##### Kata K 1.W.4 — Generate and score ten AI use cases

```yaml
kata_id: 1.W.4
consumes_from: 1.W.3, 1.W.2
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.3.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** scoring 10 AI use cases on value × feasibility and reducing to top 3, with a commodity-vs-novel check.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM DIAL on EPAM engagements
- Markdown editor

**Challenge.** AI tends to invent pseudo-novel use cases that are already commodity. The scoring discipline forces an explicit value-vs-feasibility trade-off and a commodity check.

**Input.** `02-primary-signal.md` from Kata K 1.W.3 (the primary-signal-validated pain points), grounded by `01-context-brief.md` from Kata K 1.W.2. Fallback: paste three pain points you've seen on real engagements.

**Goal.** `03-use-cases.md` containing 10 candidate AI use cases mapped to the pain points, each scored value (1–5) × feasibility (1–5) with one-line rationale, and the top 3 picked with a commodity check.

**Superpower moment.** You hand over a top-three AI use-case shortlist that has already survived a commodity check — no one funds something a vendor sells off the shelf.

**Steps.**
1. Prompt for 10 AI use cases against the 3 pain points: *"For each pain point, propose 3–4 candidate AI use cases. Include one classical-ML, one generative-AI, and one agentic option per pain point where plausible."*
2. **Idea Deduplication pass.** Run an AI-led dedup: *"Of these 10 use cases, which pairs are duplicates or near-duplicates? Consolidate near-duplicates into one entry; flag partial overlaps for me to resolve — do not auto-merge partials."* Idea Deduplication is a named L3 intake activity (see Wide Theory Block 5 — *Idea capture and deduplication*); doing it here on the use-case list reinforces the same discipline.
3. Score each surviving use case: value (1–5) × feasibility (1–5), with a one-line rationale per dimension.
4. Pick top 3 by *value × feasibility*.
5. For each of the top 3, ask: *"Is this already commodity (multiple vendors, standardised, low switching cost)?"* If yes, replace with the next-best non-commodity use case.

**Tips: failure modes I've actually seen.**
- If every use case scores 4×4, you've graded on enthusiasm — force at least two scores below 3, with rationale.
- If your top 3 are all RAG variants, you've collapsed the search space — diversify across classical / generative / agentic.
- If a use case scores 5 on feasibility because *"the model can do this,"* you've conflated demo-feasible with operationally-feasible. Add the operationally-feasible filter.
- If you skip the commodity check, you'll waste the rest of the series building a brief for something a vendor already sells turn-key.

**Outcome.** You have a ranked top-3 use case list with explicit scoring, ready to feed the canvas.

**Links.**
- [Marty Cagan — four risks framework](https://www.svpg.com/four-big-risks/)
- [Wardley — commodity vs custom](https://learnwardleymapping.com/evolution/)

---

##### Kata K 1.W.5 — Build a one-page opportunity canvas with falsifiable assumptions

```yaml
kata_id: 1.W.5
consumes_from: 1.W.4
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.4.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** building a one-page opportunity canvas (problem, users, value, assumptions, solution) with falsifiable assumptions.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM DIAL on EPAM engagements
- Markdown editor (Whimsical optional for visual export)

**Challenge.** The *assumptions* cell is where most canvases lie — they read as platitudes (*"users want this"*) rather than falsifiable claims (*"≥30% of users currently retype loyalty IDs at checkout"*). This kata trains the falsifiable-assumption discipline on a single canvas.

**Input.** The #1 use case from `03-use-cases.md`. Fallback: pick the strongest use case from any list you have on a real engagement.

**Goal.** `04-canvas.md` containing five cells — problem, users, value, assumptions, solution — each filled with content specific to the chosen use case. The assumptions cell names 3 falsifiable claims.

**Superpower moment.** Anyone can read your one-page canvas and see the three assumptions that, if wrong, sink the idea — stated as numbers, not hopes.

**Steps.**
1. Take the #1 use case from Kata K 1.W.4.
2. Use the canvas template prompt: *"For [use case], populate the following cells: Problem (1 sentence in customer language), Users (named segment + sub-segments), Value (one-line falsifiable benefit statement), Assumptions (3 falsifiable claims I should test), Solution (1-paragraph description)."*
3. Critique the canvas in a fresh prompt: *"What are the 3 weakest cells in this canvas and why?"* (different session if possible).
4. Rewrite the 3 weakest cells. The assumptions cell, especially: each assumption is one sentence with a number or threshold (*"≥30% of users …"*), not a platitude.
5. Export to one page.

**Tips: failure modes I've actually seen.**
- If your assumptions read *"users will love this"* or *"the market will adopt,"* you have platitudes, not assumptions. Each assumption gets a number or a threshold.
- If the *Value* cell is *"improves operational efficiency,"* you have a wish — rewrite to *"reduces [specific outcome] by [magnitude] for [segment]."*
- If the *Solution* cell describes implementation details, you've jumped to spec — trim back to behaviour.
- If the canvas exceeds one page, you've turned the canvas into a document — trim.

**Outcome.** You have a one-page canvas with three testable assumptions — the unit of work the next kata's ROI sketch needs.

**Links.**
- [Ulwick — Outcome-Driven Innovation](https://strategyn.com/jobs-to-be-done/)
- [Continuous Discovery — assumption testing](https://www.producttalk.org/2020/04/assumption-testing/)

---

##### Kata K 1.W.6 — Sketch a three-scenario ROI with payback period

```yaml
kata_id: 1.W.6
consumes_from: 1.W.5
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.5.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** building a back-of-envelope ROI with pessimistic / base / optimistic sensitivity + payback period and named source benchmarks.

**Tools, cost, and access**
- Google Sheets (free) or Excel
- ChatGPT or Claude (free tier) for assumption-range proposals; EPAM DIAL on EPAM engagements

**Challenge.** AI invents numbers — that's the failure mode. The L3 ROI discipline is sensitivity-tested ranges with **named source benchmarks** on every assumption, not point estimates.

**Input.** `04-canvas.md` (cost drivers and value drivers can be derived from problem/value/solution). Fallback: pick a use case and pull cost/value drivers from your knowledge of the segment.

**Goal.** `05-roi.xlsx` (or `05-roi.md` if Sheets is unavailable) containing: cost line items, value line items, three scenarios (pessimistic / base / optimistic) for each, named source benchmark per assumption, payback period, top-2 sensitivity drivers identified.

**Superpower moment.** You hold an ROI that survives *"where did this number come from?"* — every figure carries a named benchmark and a pessimistic case.

**Steps.**
1. List cost line items (implementation, run cost, change management, model inference, monitoring).
2. List value line items (revenue, cost saved, risk avoided, time saved).
3. Ask the assistant: *"Propose pessimistic / base / optimistic ranges for each driver, with a named source benchmark per number."*
4. Build the three-scenario table in Sheets.
5. Compute payback period (months until cumulative value > cumulative cost) for each scenario.
6. Identify the top-2 sensitivity drivers (move ±20% and watch which moves the answer most).

**Tips: failure modes I've actually seen.**
- If an assumption has no named source (*"industry average"* is not a source), it's a hallucination — replace with a named benchmark (*"Gartner 2024 IT spend benchmarks Q3"*) or mark explicitly *"unverified — confirm before exec review."*
- If the pessimistic scenario shows positive payback within 12 months, your pessimistic assumptions are not pessimistic — push harder.
- If the top-2 sensitivity drivers are obvious (cost and revenue), you haven't decomposed enough — split revenue into adoption × value-per-user × retention and the actual driver shows up.
- If you don't compute payback period, the brief downstream will be argued on feelings rather than time-to-cash.

**Outcome.** You have a defensible ROI sketch with explicit ranges and named source benchmarks — survives the *"where did this number come from?"* challenge.

---

##### Kata K 1.W.7 — Draft a 10-slide executive narrative at 30 words per slide

```yaml
kata_id: 1.W.7
consumes_from: 1.W.5, 1.W.6
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.6.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** drafting a 10-slide executive narrative (context → problem → opportunity → solution → value → risks → ask) with ≤30 words per slide.

**Tools, cost, and access**
- Claude or ChatGPT (free tier); EPAM DIAL on EPAM engagements
- Gamma or Google Slides (free tier), Copilot 365

**Challenge.** AI bloats slides — left to itself, every slide carries a paragraph. The 30-word rule is the killswitch that forces clarity.

**Input.** `04-canvas.md` + `05-roi.xlsx`. Fallback: use the canvas + ROI numbers from your real engagement.

**Goal.** `06-deck.pdf` — a 10-slide deck following the outline (context → problem → opportunity → solution → value → ROI → risks → ask → timeline → next steps), each slide ≤30 words.

**Superpower moment.** You walk into a steering committee with ten slides tight enough to get the opportunity funded or killed in the room.

**Steps.**
1. Feed canvas + ROI to the assistant with this outline prompt: *"Generate a 10-slide executive narrative following [outline]. Each slide body is ≤30 words. Use the canvas and ROI numbers verbatim where relevant."*
2. Review each slide. Where the body exceeds 30 words, cut.
3. Add a one-line speaker note per slide for what you'd say (not what's on the slide).
4. Export to PDF.

**Tips: failure modes I've actually seen.**
- If any slide exceeds 30 words, the discipline broke — cut. Slide density is what kills executive narratives.
- If the ROI slide repeats the canvas, you've duplicated content — the ROI slide carries the *numbers*, the canvas slide carries the *narrative*.
- If the *risks* slide is *"there are risks,"* you've skipped the risk gates — name the binding gate from Kata K 1.W.5's canvas critique.
- If the *ask* slide doesn't name a specific resource (people, budget, timeline), the deck has no ask.

**Outcome.** You have a 10-slide exec narrative tight enough to survive a steering committee — the artefact that gets your opportunity funded or killed.

**Links.**
- [Gamma — AI presentation generation](https://gamma.app/)

---

##### Kata K 1.W.8 — Pre-mortem the deck in a fresh AI session

```yaml
kata_id: 1.W.8
consumes_from: 1.W.7
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.7.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** running a pre-mortem on an executive case from a **fresh** AI session.

**Tools, cost, and access**
- A **brand-new** Claude or ChatGPT session with no shared context — non-negotiable; EPAM DIAL (a fresh conversation) on EPAM engagements
- Markdown editor

**Challenge.** Same-session pre-mortem inherits the original blind spots — the AI is already convinced. A fresh session re-tests the case as a stranger would.

**Input.** `06-deck.pdf` from Kata K 1.W.7. Open a *brand-new* session.

**Goal.** `07-pre-mortem.md` containing the top-3 ranked weaknesses the deck would face in a steering committee, plus a revised `06-deck.pdf` patched against each weakness.

**Superpower moment.** Your exec case has already survived its harshest critic — a fresh AI that tried to kill it — and you've patched the three weaknesses it found.

**Steps.**
1. Open a brand-new AI session with no shared context. Do not reference the prior conversation.
2. Paste the deck (PDF or markdown).
3. Prompt: *"You are the most sceptical board member in the room. What kills this in steering committee? Give me the top 3 weaknesses, ranked by severity, with a one-line rationale per weakness."*
4. For each weakness, draft a one-line patch in `07-pre-mortem.md`.
5. Apply the patches to the deck. Re-export.

**Tips: failure modes I've actually seen.**
- If you run the pre-mortem in the same session, you've wasted the kata — the AI inherited every blind spot. Use a fresh session. Non-negotiable.
- If the weaknesses are generic (*"there might be technical risk"*), regenerate: *"name the specific moment in the deck where the case is weakest — quote the slide and explain why."*
- If you don't patch the deck, you've identified problems and ignored them — the pre-mortem is only useful if the deck changes.
- If the patches add slides, you've inflated — the patches go into existing slide bodies or speaker notes.

**Outcome.** You have a deck whose top 3 vulnerabilities have been named and patched from a fresh-eyes perspective. **The Wide series complete: you have an exec-ready opportunity pack for your chosen industry/case.**

**Links.**
- [Claude — fresh-session adversarial review pattern](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering)

---
