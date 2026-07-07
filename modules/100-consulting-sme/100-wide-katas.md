---
type: kata-series
series_id: 1.W
module_id: 100
title: Wide kata series — ambiguous intent to an exec-ready opportunity pack
created: 2026-05-25
last_reviewed: 2026-07-03
status: review
persona: non-role-learner
reference_case: A
superpower_moment: In ten katas (the first ~10 minutes, most ~15 minutes, and the final compounding kata ~25 minutes) you run a consulting engagement end-to-end with AI in the loop — narrowing a playground, sourcing a market scan, validating pain points against real signal, auditing the research for slop, scoring use cases, sketching a defensible ROI, and hardening an exec deck against a fresh-eyes pre-mortem — then fold the whole pack into a queryable LLM Wiki that regenerates a full ROI model on demand, ending with an opportunity pack anyone on the team can read.
end_to_end_artefact_folder: artefacts/100-wide/
tool_surface: [1, 2, 5, 8, 9]
mechanic_surface: [markdown, spreadsheet, slide-deck, critique-deck, config-file]
input_surface: [text, transcript, table]
output_surface: [markdown, spreadsheet, slide-deck]
katas: [1.W.1, 1.W.2, 1.W.3, 1.W.4, 1.W.5, 1.W.6, 1.W.7, 1.W.8, 1.W.9, 1.W.10]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Build an exec-ready opportunity pack for one industry or case. You will narrow the playground, scan the market, validate pains, audit the research, score ten use cases, sketch ROI, and draft a ten-slide story. Then you will pre-mortem the story and fold the pack into a queryable LLM Wiki that can regenerate a full ROI model on demand.

*Persona:* non-role-learner — you have shipped work and used an AI tool. This may be your first discovery from ambiguous intent to a funded opportunity.

*Superpower moment:* By the end, you have run a consulting engagement with AI in the loop. A teammate can open your pack and see the opportunity, the user, the value, and the risk most likely to kill the bet. Each kata is hard-capped. K 1.W.1 is ~10 minutes. Most others are ~15 minutes. K 1.W.10 is ~25 minutes.

*Reference case:* Use a real engagement from your current project if you have one. Otherwise pick **Case A — Meridian** (omnichannel retail) or **Case B — Kepler** (cloud-to-cloud migration) from the course **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`). Stay on one case across all ten katas. That is how the artefacts compound into the carry-forward Opportunity Brief (§4) that PROD/BA consumes.

*Artefact folder (curriculum repo):* `./modules/100-consulting-sme/artefacts/100-wide/` — output examples live there.

> **Module 1 runs on real Deep Research — not “I asked the AI.”**
>
> K 1.W.2 and K 1.W.3 require a genuine **Deep Research mode** run: a planned, multi-source, *cited* investigation over several minutes. Use [ChatGPT Deep Research](https://openai.com/index/introducing-deep-research/), [Gemini Deep Research](https://gemini.google/overview/deep-research/), or [Claude Deep Research](https://claude.com/blog/research). If those are unavailable, use [Perplexity](https://www.perplexity.ai/) on the free tier.
>
> A casual one-line prompt does not count. It will fail the K 1.W.4 audit. “Deep” also means honest, not huge. Three real sources you opened beat a forty-page AI report nobody checked.

> **How to read this series.**
>
> Each kata title starts with a verb. Treat the verb as the action. The outputs vary on purpose: Markdown, spreadsheet, slide deck, critique, and coding-agent-maintained knowledge base. K 1.W.9 requires a **fresh AI session**. Critique the deck in a new session, so the model does not inherit the blind spots that produced it.

> **Research budget.**
>
> Open-ended research lives only in K 1.W.1–K 1.W.3. The combined cap is **~30 minutes total**. Each kata names a fixed source, quote, or minute cap. **When you hit the cap, stop.** A finishable scan you can defend beats an exhaustive scan you cannot finish. AI can generate plausible depth forever; the cap protects the work.
>
> K 1.W.4 audits the research for slop. K 1.W.5–K 1.W.9 add no new research. They shape what survived the audit. K 1.W.10 adds one external article to the LLM Wiki as a single tagged source, under the same slop discipline.

> **Default tool.**
>
> Use **CodeMie** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#codemie`) — EPAM's AI-powered automation platform ([codemie.lab.epam.com](https://codemie.lab.epam.com/)) — for drafting, scoring, and critique. K 1.W.2 and K 1.W.3 use a Deep Research tool as described above.
>
> Outside EPAM, use any approved general AI chat: DIAL, Claude, or ChatGPT on the free tier. The workflow matters more than the brand of tool. For K 1.W.9, open a new CodeMie conversation or a different chat.

> **Production warning.**
>
> These katas are practice scaffolds. Ground and adjust them before using them in a production setup. Ungrounded prompts can produce unpredictable and unverified results.

The chain builds one pack. Keep every file in the same folder.

| Kata | Output | What it proves |
|---|---|---|
| K 1.W.1 | `00-playground.md` | The industry scope is narrow enough to reason about. |
| K 1.W.2 | `01-context-brief.md` | The market scan has sources and dates. |
| K 1.W.3 | `02-primary-signal.md` | Desk research meets a quote and a competitor teardown. |
| K 1.W.4 | `03-research-audit.md` | Weak claims are cut before use cases inherit them. |
| K 1.W.5 | `04-use-cases.md` | Ten ideas become a scored top three. |
| K 1.W.6 | `05-canvas.md` | The best use case has falsifiable assumptions. |
| K 1.W.7 | `06-roi.xlsx` or `06-roi.md` | The ROI has ranges, sources, and sensitivity drivers. |
| K 1.W.8 | `07-deck.pdf` | The executive story fits in ten tight slides. |
| K 1.W.9 | `08-pre-mortem.md` + patched `07-deck.pdf` | A fresh session tried to kill the case, and you patched it. |
| K 1.W.10 | `llmwiki/` + `09-roi-model.xlsx` | The pack becomes a queryable knowledge base that can generate a richer model. |

---

##### Kata K 1.W.1 — Pick a narrow industry playground in five lines

**Time:** ~10 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** frame an industry and sub-segment in five lines, so AI can say specific, checkable things about it.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM CodeMie on EPAM engagements · Markdown editor

**Challenge.** A broad playground like *“retail”* makes the whole series generic. The exec pack starts to sound like a textbook chapter. Ten minutes of narrowing gives the rest of the module a stronger base.

**Input.** Your current engagement's industry context, or Case A (Meridian — mid-market omnichannel retail) or Case B (Kepler — multinational P&C insurance).

**Goal.** Create `00-playground.md`. The body has **exactly five lines**:

1. industry;
2. region;
3. revenue band;
4. regulatory pressure;
5. dominant business problem.

Use short frontmatter for `case` and `date`. Frontmatter is metadata, so it does not count toward the five body lines.

**Superpower moment.** In ten minutes, a vague industry label becomes a scope an AI can reason about precisely.

**Steps.**
1. Create `00-playground.md` with frontmatter only: `case` and `date`.
2. Write body lines 1–3: industry, region, revenue band. Be specific, such as *“mid-size EU grocery retailer, €1–5B revenue.”* On a Reference Case, narrow to a sub-segment.
3. Ask the assistant for the three-bullet economics of that segment. Use one prompt. Stop after that prompt. Use the bullets to sharpen lines 1–3. Keep them out of the deliverable.
4. Write line 4. Name two regulations. Avoid `varies`; this line seeds the regulatory-shift scan in K 1.W.2.
5. Write line 5 as a measurable business pain, then confirm the body has five lines.

> **Cap.** If the segment is still undecided at 5 minutes, adopt the published Reference Case sub-segment and move on. A committed scope beats a perfect one.

**Tips.**
- *“Retail”* or *“insurance”* is too wide. Add revenue band, geography, and segment.
- *“Varies by jurisdiction”* is too loose. Name two regulations or choose one jurisdiction.
- *“Better personalisation”* is a feature wish. Rewrite it as a measurable pain, such as *“category margin compressing 3%/year.”*

**Outcome.** A five-line context narrow enough that AI can write specific things about it. This is the substrate for the rest of the Wide series.

**Links.**
- Course **Reference Cases** — Case A / Case B detail (Learn portal or curriculum repo: `./modules/001-reference-cases.md`)
- [Tony Ulwick — defining a market around the job-to-be-done](https://strategyn.com/jobs-to-be-done/)

---

##### Kata K 1.W.2 — Synthesise a one-page market and trend scan

```yaml
kata_id: 1.W.2
consumes_from: 1.W.1
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.1.sample.md
```

**Time:** ~15 min (research capped at 10) | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** turn three source domains — market, competitive, regulatory — into a one-page strategic context with provenance.

**Tools, cost, and access**
- Claude / ChatGPT / Gemini Deep Research; Perplexity free tier as fallback; approved EPAM AI tool on EPAM engagements · Markdown editor

**Challenge.** A single prompt gives fluent synthesis. The L3 move is tighter: plan, query, triangulate, and write one page with provenance. Keep the scan bounded so it stays finishable.

**Input.** `00-playground.md` from K 1.W.1. If you skipped it, paste five lines: industry, region, revenue band, regulatory line, dominant problem.

**Goal.** Create `01-context-brief.md`. It contains:

- market trends;
- competitive moves;
- regulatory shifts;
- three clustered strategic pain points;
- a source list with publication names and dates.

**Superpower moment.** You produce a one-page market read where every claim names its source. A skeptic cannot dismiss it as *“the AI made it up.”*

**Steps.**
1. Create `01-context-brief.md`. Paste the playground context from `00-playground.md` at the top.
2. Run exactly one Deep Research query:
   > For [playground], give the top 3 market trends, competitive moves by named players, and regulatory shifts in the past 18 months — with source citations and dates.
3. Keep exactly three named sources: one market, one competitive, one regulatory. Read for ~8 minutes, then stop.
4. Cluster the output into three strategic pain points the segment feels now.
5. For each pain point, name the source. A claim with no source becomes a hypothesis or gets dropped.
6. Trim to one page and save `01-context-brief.md`.

**Tips.**
- Claude Deep Research may be freemium-gated. Use Perplexity free tier instead of fighting the gate.
- If two pain points come from one report, name the single-source risk. Avoid endless reruns.
- If a cited URL 404s, flag the hallucination and replace the source.

**Outcome.** A sourced one-page context brief that grounds every later kata in the same factual frame.

**Links.**
- Deep Research mode, by tool: [ChatGPT](https://openai.com/index/introducing-deep-research/) · [Gemini](https://gemini.google/overview/deep-research/) · [Claude](https://claude.com/blog/research)

---

##### Kata K 1.W.3 — Synthesise primary signal from interviews and a competitor teardown

```yaml
kata_id: 1.W.3
consumes_from: 1.W.1, 1.W.2
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.2.sample.md
```

**Time:** ~15 min (research capped at 10) | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** turn three real verbatims and one competitor walk-through into quote-backed pain points, then re-rate the desk-research pains against them.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM CodeMie on EPAM engagements
- One transcript source: a real interview/support call from Otter, Granola, Fireflies, Whisper, or a public earnings call / app-store review fallback
- One competitor product to walk: free trial or public demo · Markdown editor

**Challenge.** The market scan says what analysts saw. This kata adds what a user said and what a competitor product does. The evidence is collected, not only read.

**Input.** `00-playground.md` + `01-context-brief.md`, especially the three strategic pain points to validate. Fallback: 2–3 excerpts from a public earnings call, support forum, or app-store reviews in your segment, plus notes from walking one competitor flow.

**Goal.** Create `02-primary-signal.md` with three parts:

1. **exactly three verbatims** — exact quotes plus source;
2. one-competitor teardown, marked solved / partial / unsolved for your segment;
3. the three pain points re-rated as **confirmed / sharpened / contradicted**, each citing the quote or teardown finding that moved it.

**Superpower moment.** Anyone can see which pains are backed by a real quote you captured and a competitor gap you found.

**Steps.**
1. Pull exactly three quotes from one transcript or public-text source. Each quote needs the source. Stop at three.
2. Walk one competitor product for five minutes by a timer. Note what it solves, solves partially, and leaves unsolved for your segment. Timer ends → teardown ends.
3. Paste the three quotes into the assistant and prompt:
   > Cluster these 3 verbatims into themes; keep ≥1 exact quote per theme (no paraphrase); name the candidate pain each points to.
4. Review the clustering. Fix any theme that drops the exact quote.
5. Re-rate the three pain points from `01-context-brief.md`: confirmed / sharpened / contradicted. Cite the quote or teardown finding that moved each.
6. Save the verbatims, teardown, and re-ratings to `02-primary-signal.md`.

**Tips.**
- A paraphrase is desk research again. A verbatim is an exact quote with a named source.
- If every pain is *confirmed*, your primary signal is too soft. The sharpened or contradicted finding is usually the useful one.
- A teardown that lists features is a brochure. Name the gap it leaves unsolved.
- If you use public sources, label the limitation. Public earnings-call optimism is weaker than a frustrated support call.

**Outcome.** Primary-signal-validated pain points, grounded in a quote and a hands-on teardown. The audit in the next kata now has real evidence to inspect.

**Links.**
- [Teresa Torres — Product Talk (continuous interviewing)](https://www.producttalk.org/)

---

##### Kata K 1.W.4 — Audit the research for slop before you build on it

```yaml
kata_id: 1.W.4
consumes_from: 1.W.2, 1.W.3
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.3.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** audit AI-generated research adversarially, separate sourced claims from confabulation, and record the verdict on the page.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM CodeMie on EPAM engagements · source links from K 1.W.2–K 1.W.3 · Markdown editor

**Challenge.** The context brief and primary signal look authoritative. That is the risk. Before ten use cases inherit them, separate sourced claims from AI confabulation. A hollow claim caught here costs a minute. In the exec deck, it costs the meeting.

**Input.** `01-context-brief.md` + `02-primary-signal.md` from K 1.W.2–K 1.W.3. Fallback: `1.W.3.sample.md`, treated as unaudited.

**Goal.** Create `03-research-audit.md`: a trust ledger where every load-bearing claim is tagged **sourced / unverified / cut**. Add a one-line reason for every cut, a survival count such as *“11 claims in → 7 survived,”* and the single weakest claim you are keeping anyway.

**Superpower moment.** Your judgment is visible. A reviewer can see which research claims survived scrutiny and which ones you killed.

**Steps.**
1. List every load-bearing claim from the two research files. Include claims that a use case, canvas, or ROI will lean on. Ignore decoration.
2. Open each claim's cited source. Tag it:
   - **sourced** — the source exists and says this;
   - **unverified** — there is no checkable source;
   - **cut** — 404, misattributed, or the source says something else.
3. Run the triangulation check. Any pain point resting on one source wearing three hats drops to **unverified**.
4. Run a fresh-prompt adversarial pass:
   > Which of these claims would a skeptic call AI-generated filler, and why?
5. Reconcile that critique against your tags.
6. Write the ledger to `03-research-audit.md`: tag table, survival count, and weakest kept claim. Mark that claim *“confirm before exec review.”*

**Tips.**
- If every claim is **sourced**, audit harder. A real pass usually cuts or flags 2–4 claims.
- A bare domain with no title, author, or date is **unverified**.
- When you cut a claim, propagate the cut now. Keep it out of later katas.
- The survival count is part of the artefact. Show claims-in versus claims-out.

**Outcome.** A research base where every surviving claim has been interrogated. The use cases now stand on audited ground.

**Links.**
- [AI hallucination — why every AI citation needs checking](https://en.wikipedia.org/wiki/Hallucination_%28artificial_intelligence%29)

---

##### Kata K 1.W.5 — Generate and score ten AI use cases

```yaml
kata_id: 1.W.5
consumes_from: 1.W.4, 1.W.2
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.4.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** score ten AI use cases on value × feasibility, reduce them to a top three, and run a commodity-vs-novel check.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM CodeMie on EPAM engagements · Markdown editor

**Challenge.** AI invents pseudo-novel ideas that vendors already sell. Scoring forces an explicit value-versus-feasibility trade-off. The commodity check stops the team from funding something off the shelf.

**Input.** The surviving pains from `03-research-audit.md`, grounded by `01-context-brief.md`. Fallback: three audited pain points from `1.W.4.sample.md`.

**Goal.** Create `04-use-cases.md`: ten candidate use cases generated against the pains and deduped. Each surviving candidate has value (1–5), feasibility (1–5), and one-line rationale. The file ends with a top three and a commodity check.

**Superpower moment.** You have a top-three shortlist that has already survived a commodity check.

**Steps.**
1. Prompt for ten use cases against the three pains. Ask for one classical-ML, one generative, and one agentic option per pain where plausible.
2. Run the dedup pass:
   > Which of these are duplicates or near-duplicates? Consolidate near-duplicates into one entry; flag partial overlaps for me to resolve — don't auto-merge partials.
3. Score each survivor on value × feasibility. Write one rationale line per dimension.
4. Pick the top three by *value × feasibility*.
5. Commodity-check each top-three candidate:
   > Is this already commodity — multiple vendors, standardised, low switching cost?
6. If a top candidate is commodity, swap in the next non-commodity use case. Save the scored survivors and top three to `04-use-cases.md`.

**Tips.**
- If everything scores 4×4, you graded on enthusiasm. Force at least two scores below 3, with rationale.
- If the top three are all RAG variants, widen the search. Use classical, generative, and agentic options.
- Feasibility 5 because *“the model can do this”* is demo-feasible. Add the operational filter.

**Outcome.** A ranked top-three use-case list with explicit scoring, ready to feed the canvas.

**Links.**
- [Marty Cagan — four big risks](https://www.svpg.com/four-big-risks/)
- [Wardley — commodity vs custom](https://learnwardleymapping.com/evolution/)

---

##### Kata K 1.W.6 — Build a one-page opportunity canvas with falsifiable assumptions

```yaml
kata_id: 1.W.6
consumes_from: 1.W.5
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.5.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** build a one-page opportunity canvas — problem, users, value, assumptions, solution — with falsifiable assumptions.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM CodeMie on EPAM engagements · Markdown editor · Whimsical optional for visual export

**Challenge.** The assumptions cell is where canvases lie. Weak canvases say *“users want this.”* Strong ones say *“≥30% of users retype loyalty IDs at checkout.”* This kata trains that discipline.

**Input.** The #1 use case from `04-use-cases.md`. Fallback: the strongest use case from any real-engagement list you have.

**Goal.** Create `05-canvas.md`: five cells specific to the chosen use case:

- problem;
- users;
- value;
- assumptions;
- solution.

The assumptions cell must contain three falsifiable claims.

**Superpower moment.** Anyone reading the canvas sees the three assumptions that sink the idea if they fail. They are stated as numbers.

**Steps.**
1. Populate the five cells for the #1 use case:
   - Problem — one sentence in customer language;
   - Users — named segment and sub-segments;
   - Value — one-line falsifiable benefit;
   - Assumptions — three testable claims;
   - Solution — one paragraph.
2. Critique the draft in a fresh prompt:
   > What are the 3 weakest cells in this canvas and why?
3. Rewrite the three weakest cells.
4. Give every assumption a number or threshold, such as *“≥30% of users…”*.
5. Save the five cells to `05-canvas.md`. Optional: paste them into Whimsical for a visual canvas.

**Tips.**
- *“Users will love this”* is a platitude. Replace it with a number or threshold.
- *“Improves operational efficiency”* is a wish. Rewrite it as *“reduces [outcome] by [magnitude] for [segment].”*
- If the solution describes implementation details, trim it back to behaviour.

**Outcome.** A one-page canvas with three testable assumptions. This is the unit the ROI sketch needs next.

**Links.**
- [Ulwick — Outcome-Driven Innovation](https://strategyn.com/jobs-to-be-done/)
- [Continuous Discovery — assumption testing](https://www.producttalk.org/2020/04/assumption-testing/)

---

##### Kata K 1.W.7 — Sketch a three-scenario ROI with payback period

```yaml
kata_id: 1.W.7
consumes_from: 1.W.6
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.6.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** sketch ROI with pessimistic / base / optimistic ranges, payback period, and a source or explicit *unverified* flag on every number.

**Tools, cost, and access**
- Google Sheets (free) or Excel · ChatGPT or Claude (free tier) for assumption ranges · EPAM CodeMie on EPAM engagements

**Challenge.** AI invents numbers. The L3 ROI uses ranges, source labels, and sensitivity drivers. On a reference case, real benchmarks may be missing. Flag gaps honestly instead of dressing guesses as citations.

**Input.** `05-canvas.md`. Pull cost and value drivers from the problem, value, and solution cells. Fallback: pull drivers from your knowledge of the segment.

**Goal.** Create `06-roi.xlsx`, or `06-roi.md` if a spreadsheet is unavailable. Include:

- cost lines;
- value lines;
- pessimistic / base / optimistic scenarios;
- named source benchmark or `unverified` flag per assumption;
- payback period;
- top two sensitivity drivers.

**Superpower moment.** The ROI survives *“where did this number come from?”* Every figure carries a source or an honest `unverified` tag, plus a pessimistic case.

**Steps.**
1. List cost lines: build, run cost, change management, inference, monitoring.
2. List value lines: revenue, cost saved, risk avoided, time saved.
3. Ask:
   > Propose pessimistic / base / optimistic ranges per driver, each with a named source benchmark.
4. Where a real source is missing, mark `unverified — confirm before exec review`.
5. Ask the assistant to build the table:
   > Build a table: rows = the cost and value lines above, columns = pessimistic / base / optimistic; add a payback-period row (months until cumulative value > cumulative cost) per scenario.
6. Review every number against the ranges from step 3.
7. Find the top two sensitivity drivers. Move each driver ±20% and see which moves the answer most.
8. Paste the table into Google Sheets or Excel and save as `06-roi.xlsx`. If Sheets is unavailable, keep it as `06-roi.md`.

**Tips.**
- *“Industry average”* is not a source. Name the benchmark, such as *“Gartner 2024 IT spend, Q3,”* or flag `unverified`.
- If the pessimistic case pays back inside 12 months, push harder.
- If the top drivers are “cost and revenue,” decompose them. Split revenue into adoption × value-per-user × retention.

**Outcome.** A defensible ROI sketch with explicit ranges and sourced-or-flagged numbers.

**Links.**
- [Douglas Hubbard — How to Measure Anything (estimating uncertain quantities with ranges)](https://hubbardresearch.com/)
- [Payback period — definition](https://www.investopedia.com/terms/p/paybackperiod.asp)

---

##### Kata K 1.W.8 — Draft a 10-slide executive narrative at 30 words per slide

```yaml
kata_id: 1.W.8
consumes_from: 1.W.6, 1.W.7
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.7.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** draft a ten-slide executive narrative at ≤30 words per slide.

**Tools, cost, and access**
- Claude or ChatGPT (free tier); EPAM CodeMie on EPAM engagements · Gamma or Google Slides (free tier), Copilot 365

**Challenge.** AI bloats slides if you let it. The 30-word rule forces clarity.

**Input.** `05-canvas.md` + `06-roi.xlsx`. Fallback: canvas + ROI numbers from your real engagement.

**Goal.** Create `07-deck.pdf`: a ten-slide deck using this order:

1. context;
2. problem;
3. opportunity;
4. solution;
5. value;
6. ROI;
7. risks;
8. ask;
9. timeline;
10. next steps.

Each slide body is ≤30 words.

**Superpower moment.** Ten slides are tight enough to get the opportunity funded or killed in the room.

**Steps.**
1. Feed the canvas and ROI to the assistant with this prompt:
   > Generate a 10-slide executive narrative following [outline]. Each slide body ≤30 words. Use the canvas and ROI numbers verbatim where relevant.
2. Read each slide yourself. Trim any body over 30 words by hand.
3. Add one speaker note per slide. The note adds what you would say aloud.
4. Export to PDF as `07-deck.pdf`.
   - Gamma: *Share → Export → PDF*.
   - Google Slides: *File → Download → PDF*.
   - If a deck tool is unavailable, ask the assistant to render a Markdown deck and print/export it to PDF.

**Tips.**
- Any slide over 30 words means the discipline broke. Cut.
- The ROI slide carries numbers. The canvas slide carries the narrative.
- The risks slide should name the binding gate from the K 1.W.6 canvas critique.
- The ask slide should name the resource: people, budget, or timeline.

**Outcome.** A ten-slide exec narrative tight enough to survive a steering committee. This is the artefact that gets the opportunity funded or killed.

**Links.**
- [Gamma — AI presentation generation](https://gamma.app/)

---

##### Kata K 1.W.9 — Pre-mortem the deck in a fresh AI session

```yaml
kata_id: 1.W.9
consumes_from: 1.W.8
dependency_fallback: artefacts/100-wide/_fallbacks/1.W.8.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** run a pre-mortem on the executive case from a **fresh** AI session.

**Tools, cost, and access**
- A **brand-new** Claude or ChatGPT session with no shared context; EPAM CodeMie fresh conversation on EPAM engagements · Markdown editor

**Challenge.** A same-session pre-mortem inherits the original blind spots. The model is already convinced. A fresh session retests the case as a stranger would.

**Input.** `07-deck.pdf` from K 1.W.8. Open a *brand-new* session.

**Goal.** Create `08-pre-mortem.md`: the top three ranked weaknesses the deck faces in a steering committee, plus a revised `07-deck.pdf` patched against each weakness.

**Superpower moment.** A harsh fresh-session critic tried to kill your case. You patched the three weaknesses it found.

**Steps.**
1. Open a brand-new session with no shared context.
2. Paste the deck.
3. Prompt:
   > You're the most sceptical board member in the room. What kills this in steering committee? Top 3 weaknesses, ranked by severity, one-line rationale each.
4. Create `08-pre-mortem.md`.
5. Record the top three ranked weaknesses and draft a one-line patch for each.
6. Apply the patches into existing slide bodies or speaker notes.
7. Re-export `07-deck.pdf`.

**Tips.**
- Same-session critique is a weak test. Use a fresh session.
- If weaknesses are generic, regenerate with: *“Name the exact slide where the case is weakest — quote it and say why.”*
- The pre-mortem counts only if the deck changes.
- Patch existing slide bodies or speaker notes. Adding slides inflates the deck.

**Outcome.** A deck whose top three vulnerabilities are named and patched from a fresh-eyes perspective. **The Wide series core pack is complete: you have an exec-ready opportunity pack for your chosen industry or case.**

**Links.**
- [Pre-mortem — the technique](https://en.wikipedia.org/wiki/Pre-mortem)

---

##### Kata K 1.W.10 — Compound your discovery pack into a queryable LLM Wiki

```yaml
kata_id: 1.W.10
consumes_from: 1.W.1, 1.W.2, 1.W.3, 1.W.4, 1.W.5, 1.W.6, 1.W.7, 1.W.8, 1.W.9
dependency_fallback: artefacts/100-wide/_fallbacks/
```

**Time:** ~25 min | **Difficulty:** Intermediate
**Audience:** all learners
**Micro-skill:** turn a folder of discovery artefacts into a coding-agent-maintained knowledge base you can ingest into, query across, link through, and generate from.

**Tools, cost, and access**
- A coding agent: Claude Code (CodeMie Claude on EPAM engagements), Codex, or Cursor (EPAM-licensed / free tier). Codex asks fewer install questions. Claude Code may over-generate; prune afterwards.
- The Karpathy **LLM Wiki** seed prompt (public Gist, linked below)
- Your nine Wide artefacts: `00-` through `08-`, or the eight-file fallback set with the missing pre-mortem called out
- Excel or Google Sheets for the generated model
- Optional: Obsidian to browse the folder

**Challenge.** Nine separate files means nine things to reopen every time someone asks a question. When the engagement ends, the folder can go stale. An **LLM Wiki** turns the pile into a knowledge base a coding agent can maintain.

An LLM Wiki has four operations:

- **ingest** content;
- **query** across it;
- **link** related notes;
- **analyze** by adding analysis grounded in its own sources.

Once your work is ingested, it compounds. New questions get answered from the pack. New artefacts get generated from what you already produced.

The wiki is also **Software 3.0** in practice (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#software-30`). Its rules are natural-language instruction files the agent follows, not traditional code.

**Input.** Your own path uses nine Wide artefacts — `00-playground.md` through `08-pre-mortem.md` — all on the same reference case.

Fallback path: ingest the published sample set in `artefacts/100-wide/_fallbacks/`. It covers `1.W.1`–`1.W.8`, which means outputs `00` through `07`. The set stops before `08-pre-mortem.md`. If you use the fallback set, ask the wiki to record that the pre-mortem artefact is missing from the sample pack.

**Goal.** Build a local `llmwiki/` knowledge base. It should contain:

- your nine artefacts, or the eight-file fallback set with the missing pre-mortem flagged;
- a `news` type with one ingested article;
- one cross-artefact query answer that cites your own notes;
- `09-roi-model.xlsx`, generated on one compound command, with one sheet per use case and live formulas.

**Superpower moment.** The pack becomes a knowledge base that answers questions and builds a full ROI model on demand. Your discovery work now compounds instead of going stale in a folder.

**Steps.**
1. **Set up the wiki.** Create a folder named `llmwiki/`. Save the [Karpathy **LLM Wiki** seed prompt](https://gist.githubusercontent.com/karpathy/442a6bf555914893e9891c11519de94f/raw/ac46de1ad27f92b28ac95459c782c07f6b8c964a/llm-wiki.md) into it as `llm-wiki.md`.
2. Open your coding agent in `llmwiki/`. Turn on auto mode so it writes files without asking after each step. In Claude Code, press Shift+Tab a few times until the status line shows auto-accept.
3. Run:
   ```
   Create an LLM wiki in this folder based on llm-wiki.md. Ask only blocking questions; default the rest and keep the structure minimal.
   ```
4. **Ingest the pack.** Point the agent at your nine Wide outputs. On the fallback path, point it at the eight sample files and ask it to record that `08-pre-mortem.md` is unavailable:
   ```
   Ingest the files from {{PATH_TO_YOUR_100-WIDE_FOLDER}}. If this is the fallback sample set, record that it covers 1.W.1–1.W.8 only and stops before 08-pre-mortem.md.
   ```
5. Open the folder. Skim the notes it wrote and the types it created.
6. **Query across the wiki.** Ask one cross-file question:
   ```
   How would you calculate ROI for {{YOUR #1 USE CASE — e.g. an AI customer-service chatbot}} for this client?
   ```
7. Read the answer. It should cite your canvas, ROI, and use-case notes. If it invents numbers, re-ingest before trusting the wiki.
8. **Extend the wiki with a new type.** Run `/clear` first so ingest and query contexts stay separate. Open one external article, such as the [EPAM agentic AI customer-service case study](https://www.epam.com/services/client-work/an-agentic-ai-customer-service-breakthrough). Select all, copy, paste into the console, and run:
   ```
   Create a new type "news" in the wiki and ingest this article into it.
   ```
9. Confirm a new `.md` file landed in the `news/` folder.
10. **Compound it into a new artefact.** Run `/clear`, then generate the model:
   ```
   Generate 09-roi-model.xlsx in the same folder as my other kata artefacts: an ROI draft of an AI chatbot for this client where I can model and calculate different options. Use formulas so I can change the calculations. Add all the use cases you have on that in the wiki as separate sheets in the Excel.
   ```
11. Open `09-roi-model.xlsx`. Read the sheets. Change one input cell and confirm the totals recalculate.

**Best practices for an LLM Wiki** (worth knowing; nothing to run):
> - **Sources are immutable.** Everything you save lands in `raw/` and stays unchanged. If a source is wrong, add a correcting source. Keep one system of record.
> - **Separate the layers.** `raw/` holds immutable sources. `wiki/` holds generated pages. `CLAUDE.md` / `AGENTS.md` holds shared rules.
> - **The model owns the wiki.** You choose what enters `raw/`, ask questions, and think. The model summarises, cross-references, files pages, and updates neighbours.
> - **Compile, don't retrieve.** Sources compile once into linked pages. Answers come from that artefact. `raw/` is source code, the model is the compiler, and `wiki/` is the executable.
> - **Ingest one source at a time.** A good ingest traces one source through the graph. Batch-importing everything creates a dump.
> - **Link everything.** Every page should connect to others through wikilinks. The value is in the edges, not only the nodes.
> - **Navigate by index.** The model should read `index.md`, follow the few relevant pages, and synthesise. Loading the whole wiki means the index needs work.
> - **Lint the wiki like code.** Ask it to find contradictions, low-confidence claims, orphan pages, and entity-name drift. A contradiction is information.
> - **Start small.** Ten sources beat ten thousand. Get ingest, query, and lint working before adding search, elaborate frontmatter, or a large schema.

**Tips.**
- If Claude Code over-generates or asks too many questions, say: *“Ask only blocking questions, default the rest, keep it minimal.”* Codex often asks fewer install questions.
- If auto mode is off, you will hand-approve every write. Turn it on before the first ingest.
- Use `/clear` between operations: ingest, news, generate. This keeps contexts from cross-talking.
- If Excel returns hardcoded totals, ask again for **formulas**. Change one input cell to prove recalculation.
- Treat the ingested article as one source. Have the wiki tag its reliability during ingest. The K 1.W.4 slop-audit discipline applies inside the wiki too.

**Make the wiki yours** (nothing to run, but this is where the kata pays off):
> The wiki runs on natural-language instructions. You can retarget it by asking the coding agent to change the wiki's goals, rules, or approach. It rewrites its own instruction files.
>
> To inspect how it works, read `CLAUDE.md`, `index.md`, and the other instruction files the first prompt created. To see what changed last, read `log.md`.
>
> Keep one discipline: to stay true to **Software 3.0**, avoid hand-editing `CLAUDE.md` / `AGENTS.md`. State what you want to achieve, then watch how the instruction file changes. You program the system in plain language, and the agent keeps its own source.

**Outcome.** You can fold a whole engagement's artefacts into one queryable knowledge base, extend it with new sources by type, and regenerate richer artefacts on command. **The Wide series, compounded: your discovery pack is now a knowledge base you can query, extend, and build from.**

**Links.**
- [Andrej Karpathy — LLM Wiki seed prompt (save into your folder as `llm-wiki.md`)](https://gist.githubusercontent.com/karpathy/442a6bf555914893e9891c11519de94f/raw/ac46de1ad27f92b28ac95459c782c07f6b8c964a/llm-wiki.md)
- [Andrej Karpathy — Software Is Changing (talk; the Software 3.0 framing behind this kata)](https://www.youtube.com/watch?v=LCEmiRjPEtQ)
- [EPAM — An agentic AI customer-service breakthrough (ingest as `news`)](https://www.epam.com/services/client-work/an-agentic-ai-customer-service-breakthrough)
- [CodeMie Claude (`codemie-ai/codemie-code`) — the AI/Run CodeMie CLI this kata runs on](https://github.com/codemie-ai/codemie-code)
