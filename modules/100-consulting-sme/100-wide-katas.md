---
type: kata-series
series_id: 1.W
module_id: 100
title: Wide kata series — ambiguous intent to an exec-ready opportunity pack
created: 2026-05-25
last_reviewed: 2026-06-24
status: review
persona: non-role-learner
reference_case: A
superpower_moment: In nine katas (each hard-capped at ~15 minutes) you run a consulting engagement end-to-end with AI in the loop — narrowing a playground, sourcing a market scan, validating pain points against real signal, auditing the research for slop, scoring use cases, sketching a defensible ROI, and hardening an exec deck against a fresh-eyes pre-mortem — ending with an opportunity pack anyone on the team can read.
end_to_end_artefact_folder: artefacts/100-wide/
tool_surface: [1, 2, 8, 9]
mechanic_surface: [markdown, spreadsheet, slide-deck, critique-deck]
input_surface: [text, transcript, table]
output_surface: [markdown, spreadsheet, slide-deck]
katas: [1.W.1, 1.W.2, 1.W.3, 1.W.4, 1.W.5, 1.W.6, 1.W.7, 1.W.8, 1.W.9]
---

### 3.1 — Wide kata series (all learners)

*Goal:* Produce an exec-ready opportunity pack for one industry or case — a narrowed playground, a sourced market scan, primary-signal-validated pain points, an audited research base, ten scored use cases, a one-page canvas, a sensitivity-tested ROI, a ten-slide narrative, and a pre-mortem-hardened deck.

*Persona:* non-role-learner — you've shipped work and used an AI tool, but never run a discovery from ambiguous intent to a funded opportunity.

*Superpower moment:* By the end you've run a consulting engagement end-to-end with AI in the loop, ending with a pack anyone on the team can read — what the opportunity is, who it's for, what it's worth, and the risk most likely to kill it. Each kata is hard-capped at ~15 minutes (the first runs ~10).

*Reference case:* Use a real engagement from your current project if you have one; otherwise pick **Case A — Meridian** (omnichannel retail) or **Case B — Kepler** (cloud-to-cloud migration) from the course **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`) and **stay on one case across all nine katas** so your artefacts compound into the carry-forward Opportunity Brief (§4) that PROD/BA picks up.

*Artefact folder (curriculum repo):* `./modules/100-consulting-sme/artefacts/100-wide/` — you can find output examples there.

> **Module 1 runs on real Deep Research — not "I asked the AI."** This series is where you learn to drive an AI assistant's **Deep Research mode**: a planned, multi-source, *cited* investigation the assistant runs over several minutes — not a one-line chat prompt with a pasted answer. K 1.W.2 and K 1.W.3 **require** a genuine Deep Research run ([ChatGPT Deep Research](https://openai.com/index/introducing-deep-research/), [Gemini Deep Research](https://gemini.google/overview/deep-research/), or [Claude Deep Research](https://claude.com/blog/research) — with **[Perplexity](https://www.perplexity.ai/)'s free tier as the fallback** if you can't access any of those). A single casual prompt does not count — and it will not survive the K 1.W.4 audit. But **"deep" means honest, not voluminous**: three real sources you actually opened beat a forty-page AI "deep dive" nobody checked. Shallow-but-honest research is by far better than a fake deep dive — and far better than AI slop.

> *How to read every kata in this block.* Each title starts with a verb — read it as a command. The output mechanic varies across the nine (Markdown, a spreadsheet, a slide deck, an adversarial critique) so you practise a range of formats, not only prose. One kata (K 1.W.9) requires a **fresh AI session** for its pre-mortem step — do not critique a deck in the same session that produced it.
>
> *Research budget — read this first.* The only open-ended research lives in K 1.W.1–K 1.W.3, capped at **~30 minutes total**. Each of those three names a hard input cap — a fixed number of sources, quotes, or minutes. **When you hit the cap, stop.** A finishable scan you can defend beats an exhaustive one you can't finish, and AI will generate plausible depth forever — the cap is what keeps research from becoming a rabbit hole. K 1.W.4 then *audits* that research for slop; K 1.W.5–K 1.W.9 add no new research, they shape what survived the audit.
>
> *Default tool.* This series runs on **CodeMie** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#codemie`) — EPAM's AI-powered automation platform ([codemie.lab.epam.com](https://codemie.lab.epam.com/)) — as the default surface for every drafting, scoring, and critique step. (The two Deep Research steps, K 1.W.2–K 1.W.3, run on a Deep Research tool per the callout above.) It is the EPAM-sanctioned default for discovery and opportunity-shaping work. Outside EPAM, any general AI chat works identically — DIAL, or Claude / ChatGPT on the free tier — so every kata below stays runnable; the skill is the workflow, not the tool. For the fresh-session step (K 1.W.9), open a new CodeMie conversation (or a different chat).

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 1.W.1 — Pick a narrow industry playground in five lines

**Time:** ~10 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** framing an industry + sub-segment in 5 lines specific enough that AI can say true, non-generic things about it.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM CodeMie on EPAM engagements · Markdown editor

**Challenge.** A broad playground (*"retail"*) makes the whole series generic and the exec pack reads like a textbook chapter. Ten minutes narrowing scope is the highest-return move in the module.

**Input.** Your current engagement's industry context, or Case A (Meridian — mid-market omnichannel retail) or Case B (Kepler — multinational P&C insurance).

**Goal.** A `00-playground.md` whose **body is exactly 5 lines** — industry · region · revenue band · regulatory pressure (1 line) · dominant business problem (1 line) — under a short bookkeeping frontmatter. The frontmatter is metadata; it doesn't count toward the 5.

**Superpower moment.** In ten minutes you turn a vague industry label into a scope an AI can reason about precisely.

**Steps.**
1. Create `00-playground.md` (Markdown) with bookkeeping frontmatter only: `case`, `date`. (Industry and region live in the 5 body lines below — don't write them twice.)
2. Write body lines 1–3 — industry, region, revenue band — specific (e.g. *"mid-size EU grocery retailer, €1–5B revenue"*). On a Reference Case, narrow to a sub-segment.
3. Ask the assistant for the 3-bullet economics of that segment — one prompt, no follow-up hunt. **Use those bullets to sharpen lines 1–3; don't paste them into the file — they're scratch, not deliverable.**
4. Write line 4 (regulatory: two named regulations, not *"varies"* — it seeds the regulatory-shift scan in K 1.W.2) and line 5 (the dominant problem as a measurable pain). Save and confirm the body is 5 lines.

> **Cap.** Undecided on the segment at 5 minutes? Adopt the published Reference Case sub-segment and move on — a committed scope beats a perfect one.

**Tips:**
- Segment is *"retail"* / *"insurance"* → output reads like a vendor whitepaper. Narrow to revenue band + geography + segment.
- Regulatory line is *"varies by jurisdiction"* → you haven't committed. Name two regulations or pick a single-jurisdiction sub-segment.
- Problem reads as a feature wish (*"better personalisation"*) → restate as a measurable pain (*"category margin compressing 3%/year"*).

**Outcome.** A 5-line context narrow enough that AI can write specific things about it — the substrate the rest of the Wide series builds on.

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
**Micro-skill:** synthesising a 1-page strategic context from three source domains (market, competitive, regulatory) with provenance.

**Tools, cost, and access**
- Claude / ChatGPT / Gemini Deep Research — **no access to any of those? We encourage Perplexity** (free tier) as the fallback; use your approved EPAM AI tool on EPAM engagements · Markdown editor

**Challenge.** A single prompt gives you fluent-but-shallow synthesis. The L3 move is *plan → query → triangulate → one page with provenance* — bounded so it doesn't become a scroll.

**Input.** `00-playground.md` from K 1.W.1. Skipped it? Paste 5 lines: industry, region, revenue band, regulatory line, dominant problem.

**Goal.** A one-page `01-context-brief.md`: market trends · competitive moves · regulatory shifts · three clustered strategic pain points · a source list naming publications and dates.

**Superpower moment.** A one-page market read where every claim names its source — the kind a skeptic can't wave away as *"the AI made it up."*

**Steps.**
1. Create `01-context-brief.md`; paste the playground context from `00-playground.md` at the top.
2. **Run exactly one Deep Research query:** *"For [playground], give the top 3 market trends, competitive moves by named players, and regulatory shifts in the past 18 months — with source citations and dates."*
3. **Research cap: keep three named sources — one market, one competitive, one regulatory. Don't re-run for a fourth.** Read for no more than ~8 minutes, then stop.
4. Cluster the output into 3 strategic pain points the segment feels now. For each, name the source; a claim with no source becomes a hypothesis or gets dropped.
5. Trim to one page and save `01-context-brief.md`.

**Tips:**
- Deep Research is freemium-gated on Claude — Perplexity free tier is the fallback. Don't burn minutes fighting the gate.
- Two of three pain points from one report → the triangulation is fake. Note the single-source risk rather than re-running endlessly.
- A cited URL 404s → that's why provenance is mandatory. Flag the hallucination and replace the source.

**Outcome.** A sourced 1-page context brief that grounds every later kata in the same factual frame.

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
**Micro-skill:** turning a handful of real verbatims plus one hands-on competitor teardown into quote-backed pain points, then re-rating the desk-research pains against them.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM CodeMie on EPAM engagements
- One transcript source — a real interview/support call (Otter, Granola, Fireflies, Whisper) or public earnings-call / app-store-review text as fallback
- One competitor product to walk (free trial or public demo) · Markdown editor

**Challenge.** The market scan tells you what analysts *say*, not what a user said or what a competitor's product does. Ground one pain in a verbatim *you* captured and one in a teardown *you* ran — evidence collected, not read.

**Input.** `00-playground.md` + `01-context-brief.md` (the three strategic pain points to validate). Fallback: 2–3 excerpts from a public earnings call, support forum, or app-store reviews in your segment, plus notes from walking one competitor flow.

**Goal.** `02-primary-signal.md`: (a) **exactly 3 verbatims** (exact quotes + source) clustered into themes; (b) a one-competitor teardown as solved / partial / unsolved for your segment; (c) the three pain points re-rated **confirmed / sharpened / contradicted**, each citing the quote or teardown finding that moved it.

**Superpower moment.** Anyone can see which pains are backed by a real quote you captured and a competitor gap you found — not by an analyst's assertion.

**Steps.**
1. **Pull exactly 3 quotes from one transcript or public-text source** (see Input — interview/support call, or earnings-call / app-store reviews as fallback). Don't assemble a transcript corpus — three exact quotes with their source is the cap.
2. **Walk one competitor's product for 5 minutes by a timer.** Note what it solves, solves partially, and leaves unsolved for your segment. Timer ends → teardown ends.
3. Paste the 3 quotes and ask the assistant to cluster them into themes and surface candidate pain points — *"Cluster these 3 verbatims into themes; keep ≥1 exact quote per theme (no paraphrase); name the candidate pain each points to."* Review the clustering; fix any theme that drops the exact quote.
4. **You** re-rate the three pain points from `01-context-brief.md`: confirmed / sharpened / contradicted, citing the quote or teardown finding that moved each. Flag any the signal *contradicts* — that's the highest-value finding. Save the verbatims, teardown, and re-ratings to `02-primary-signal.md`.

**Tips:**
- "Verbatims" that are paraphrases → that's desk research again. A verbatim is an exact quote with a named source, or it doesn't count.
- Every pain comes back *confirmed* → your primary signal isn't biting. The sharpened or contradicted one is the finding.
- Teardown reads *"they have features X, Y, Z"* → that's a brochure. Name what it leaves *unsolved* for your segment; that gap is the opening.
- Public sources only (no real transcript)? Mark it — earnings-call optimism isn't a frustrated support call.

**Outcome.** Primary-signal-validated pain points — one grounded in a real verbatim, one in a hands-on teardown — so the research you audit next has real evidence in it, not only analyst assertion.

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
**Micro-skill:** adversarially auditing AI-generated research — separating sourced claims from confabulation — and recording the verdict so your judgment is visible, not buried in your head.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM CodeMie on EPAM engagements · the source links from K 1.W.2–K 1.W.3 · Markdown editor

**Challenge.** The context brief and primary signal *look* authoritative — that's exactly the risk. Before ten use cases inherit them, separate what's sourced from what the AI confabulated. Catching a hollow claim here costs a minute; catching it in the exec deck costs the meeting.

**Input.** `01-context-brief.md` + `02-primary-signal.md` from K 1.W.2–K 1.W.3. Fallback: the `1.W.3.sample.md` primary-signal sample, treated as unaudited.

**Goal.** `03-research-audit.md` — a trust ledger: every load-bearing claim tagged **sourced / unverified / cut**, a one-line reason on every cut, a survival count (*"11 claims in → 7 survived"*), and the single weakest claim you're keeping anyway, flagged.

**Superpower moment.** You can show, line by line, which research claims survived scrutiny and which you killed — your judgment is on the page, where a reviewer can see it.

**Steps.**
1. List every load-bearing claim from the two research files — the ones a use case, the canvas, or the ROI will lean on. Ignore decoration.
2. Open each claim's cited source. Tag it **sourced** (the source exists and says this), **unverified** (no checkable source), or **cut** (404, misattributed, or the source doesn't actually say it).
3. Triangulation check: any pain point resting on one source wearing three hats drops to **unverified**.
4. Fresh-prompt adversarial pass: *"Which of these claims would a skeptic call AI-generated filler, and why?"* Reconcile its list against your tags.
5. Write the ledger to `03-research-audit.md`: the tag table, the survival count, and the weakest claim you're keeping (flag it *"confirm before exec review"*).

**Tips:**
- Every claim comes back **sourced** → you audited leniently. A real pass kills or flags 2–4. Find them.
- A "source" that's a bare domain with no title, author, or date → that's **unverified**, not sourced.
- You cut a claim but a later kata still leans on it → propagate the cut now, not in the deck.
- The ledger has no survival count → the count *is* the artefact. Show claims-in vs claims-out.

**Outcome.** A research base where every surviving claim has been interrogated, plus a visible record of what you cut — the use cases you generate next stand on audited ground, not on the AI's first draft.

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
**Micro-skill:** scoring 10 AI use cases on value × feasibility, reducing to a top 3, with a commodity-vs-novel check.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM CodeMie on EPAM engagements · Markdown editor

**Challenge.** AI invents pseudo-novel use cases that are already commodity. Scoring forces an explicit value-vs-feasibility trade-off and a commodity check. No new research — work from the pains that survived the audit.

**Input.** The surviving pains from `03-research-audit.md` (K 1.W.4), grounded by `01-context-brief.md`. Fallback: three audited pain points from `1.W.4.sample.md`.

**Goal.** `04-use-cases.md`: 10 candidate use cases generated against the pains and deduped, each surviving candidate scored value (1–5) × feasibility (1–5) with one-line rationale, top 3 picked with a commodity check.

**Superpower moment.** A top-three shortlist that has already survived a commodity check — no one funds something a vendor sells off the shelf.

**Steps.**
1. Prompt for 10 use cases against the 3 pains: one classical-ML, one generative, one agentic option per pain where plausible.
2. **Dedup pass:** *"Which of these are duplicates or near-duplicates? Consolidate near-duplicates into one entry; flag partial overlaps for me to resolve — don't auto-merge partials."* (Idea Deduplication is a named L3 intake activity — Wide Theory Block 5.)
3. Score each survivor value × feasibility, one line per dimension. Pick top 3 by *value × feasibility*.
4. Commodity-check each of the top 3: *"Is this already commodity — multiple vendors, standardised, low switching cost?"* If yes, swap in the next non-commodity use case. Save the scored survivors + the top 3 to `04-use-cases.md`.

**Tips:**
- Everything scores 4×4 → you graded on enthusiasm. Force at least two scores below 3, with rationale.
- Top 3 all RAG variants → you collapsed the search space. Diversify across classical / generative / agentic.
- Feasibility 5 because *"the model can do this"* → that's demo-feasible, not operationally feasible. Add the operational filter.

**Outcome.** A ranked top-3 use-case list with explicit scoring, ready to feed the canvas.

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
**Micro-skill:** building a one-page opportunity canvas (problem, users, value, assumptions, solution) with falsifiable assumptions.

**Tools, cost, and access**
- ChatGPT or Claude (free tier); EPAM CodeMie on EPAM engagements · Markdown editor (Whimsical optional for visual export)

**Challenge.** The *assumptions* cell is where canvases lie — platitudes (*"users want this"*) instead of falsifiable claims (*"≥30% of users retype loyalty IDs at checkout"*). This kata trains that one discipline.

**Input.** The #1 use case from `04-use-cases.md`. Fallback: the strongest use case from any list you have on a real engagement.

**Goal.** `05-canvas.md` — five cells (problem, users, value, assumptions, solution) specific to the chosen use case. The assumptions cell names 3 falsifiable claims.

**Superpower moment.** Anyone reading the canvas sees the three assumptions that sink the idea if wrong — stated as numbers, not hopes.

**Steps.**
1. Populate the five cells for the #1 use case: Problem (1 sentence, customer language), Users (named segment + sub-segments), Value (one-line falsifiable benefit), Assumptions (3 testable claims), Solution (1 paragraph).
2. Critique in a fresh prompt: *"What are the 3 weakest cells in this canvas and why?"*
3. Rewrite the 3 weakest. Each assumption gets a number or threshold (*"≥30% of users…"*), never a platitude.
4. Save the five cells to `05-canvas.md` (one page). Optional: paste them into Whimsical for a visual canvas.

**Tips:**
- Assumptions read *"users will love this"* → platitudes, not assumptions. Each gets a number or threshold.
- *Value* is *"improves operational efficiency"* → a wish. Rewrite to *"reduces [outcome] by [magnitude] for [segment]."*
- *Solution* describes implementation details → you jumped to spec. Trim back to behaviour.

**Outcome.** A one-page canvas with three testable assumptions — the unit the next kata's ROI sketch needs.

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
**Micro-skill:** a back-of-envelope ROI with pessimistic / base / optimistic ranges, payback period, and a source (or an explicit *unverified* flag) on every number.

**Tools, cost, and access**
- Google Sheets (free) or Excel · ChatGPT or Claude (free tier) for assumption ranges; EPAM CodeMie on EPAM engagements

**Challenge.** AI invents numbers — that's the failure mode. The L3 ROI is sensitivity-tested ranges where every assumption names a source, or is flagged *unverified*. On a reference case you won't have real benchmarks; flag them rather than dressing a guess as a citation.

**Input.** `05-canvas.md` (cost and value drivers come from problem/value/solution). Fallback: pull drivers from your knowledge of the segment.

**Goal.** `06-roi.xlsx` (or `06-roi.md` if Sheets is unavailable): cost lines, value lines, three scenarios each, a named source benchmark *or* `unverified` flag per assumption, payback period, top-2 sensitivity drivers.

**Superpower moment.** An ROI that survives *"where did this number come from?"* — every figure carries a source or an honest *unverified* tag and a pessimistic case.

**Steps.**
1. List the cost lines (build, run cost, change management, inference, monitoring) and value lines (revenue, cost saved, risk avoided, time saved) — pull each from the problem/value/solution cells of `05-canvas.md`.
2. Ask: *"Propose pessimistic / base / optimistic ranges per driver, each with a named source benchmark."* Where no real source exists, mark it `unverified — confirm before exec review`.
3. Have the assistant build the three-scenario table and compute payback period — *"Build a table: rows = the cost and value lines above, columns = pessimistic / base / optimistic; add a payback-period row (months until cumulative value > cumulative cost) per scenario."* Review every number against step 2's ranges before trusting it.
4. Find the top-2 sensitivity drivers (move each ±20%, see which moves the answer most). Paste the assistant's table into Google Sheets or Excel and save as `06-roi.xlsx` (or keep it Markdown as `06-roi.md` if Sheets is unavailable).

**Tips:**
- *"Industry average"* is not a source → name the benchmark (*"Gartner 2024 IT spend, Q3"*) or flag it `unverified`. A made-up citation is worse than an honest blank.
- Pessimistic case pays back inside 12 months → it isn't pessimistic. Push harder.
- Top-2 drivers come back as "cost and revenue" → you haven't decomposed. Split revenue into adoption × value-per-user × retention and the real driver appears.

**Outcome.** A defensible ROI sketch with explicit ranges and sourced-or-flagged numbers — survives the *"where did this number come from?"* challenge.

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
**Micro-skill:** a 10-slide executive narrative (context → problem → opportunity → solution → value → ROI → risks → ask → timeline → next steps) at ≤30 words per slide.

**Tools, cost, and access**
- Claude or ChatGPT (free tier); EPAM CodeMie on EPAM engagements · Gamma or Google Slides (free tier), Copilot 365

**Challenge.** AI bloats slides — every one carries a paragraph if you let it. The 30-word rule is the killswitch that forces clarity.

**Input.** `05-canvas.md` + `06-roi.xlsx`. Fallback: canvas + ROI numbers from your real engagement.

**Goal.** `07-deck.pdf` — a 10-slide deck (context → problem → opportunity → solution → value → ROI → risks → ask → timeline → next steps), each slide ≤30 words.

**Superpower moment.** Ten slides tight enough to get the opportunity funded or killed in the room.

**Steps.**
1. Feed canvas + ROI with the outline: *"Generate a 10-slide executive narrative following [outline]. Each slide body ≤30 words. Use the canvas and ROI numbers verbatim where relevant."*
2. Read each slide yourself; trim any body over 30 words by hand — don't trust the generator's word count.
3. Add a one-line speaker note per slide — what you'd say, not what's on the slide.
4. Export to PDF as `07-deck.pdf` (Gamma: *Share → Export → PDF*; Google Slides: *File → Download → PDF*). No deck tool? Ask the assistant to render the 10 slides as a Markdown deck and print/export that to PDF.

**Tips:**
- Any slide over 30 words → the discipline broke. Cut. Slide density is what kills executive narratives.
- ROI slide repeats the canvas → the ROI slide carries the *numbers*, the canvas slide the *narrative*.
- *Risks* slide is *"there are risks"* → name the binding gate from the K 1.W.6 canvas critique.
- *Ask* slide names no specific resource (people, budget, timeline) → the deck has no ask.

**Outcome.** A 10-slide exec narrative tight enough to survive a steering committee — the artefact that gets your opportunity funded or killed.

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
**Micro-skill:** running a pre-mortem on the executive case from a **fresh** AI session.

**Tools, cost, and access**
- A **brand-new** Claude or ChatGPT session, no shared context — non-negotiable; EPAM CodeMie (a fresh conversation) on EPAM engagements · Markdown editor

**Challenge.** A same-session pre-mortem inherits the original blind spots — the AI is already convinced. A fresh session re-tests the case as a stranger would.

**Input.** `07-deck.pdf` from K 1.W.8. Open a *brand-new* session.

**Goal.** `08-pre-mortem.md` — the top-3 ranked weaknesses the deck faces in a steering committee, plus a revised `07-deck.pdf` patched against each.

**Superpower moment.** Your case has already survived its harshest critic — a fresh AI that tried to kill it — and you've patched the three weaknesses it found.

**Steps.**
1. Open a brand-new session with no shared context. Don't reference the prior conversation.
2. Paste the deck. Prompt: *"You're the most sceptical board member in the room. What kills this in steering committee? Top 3 weaknesses, ranked by severity, one-line rationale each."*
3. Create `08-pre-mortem.md`; record the top-3 ranked weaknesses and draft a one-line patch for each.
4. Apply the patches into existing slide bodies or speaker notes. Re-export.

**Tips:**
- Pre-mortem in the same session → wasted kata; the AI inherited every blind spot. Fresh session, non-negotiable.
- Generic weaknesses (*"there might be technical risk"*) → regenerate: *"name the exact slide where the case is weakest — quote it and say why."*
- No patch → you found problems and ignored them. The pre-mortem only counts if the deck changes.
- Patches add slides → that's inflation. They go into existing slide bodies or speaker notes.

**Outcome.** A deck whose top 3 vulnerabilities are named and patched from a fresh-eyes perspective. **The Wide series complete: you have an exec-ready opportunity pack for your chosen industry/case.**

**Links.**
- [Pre-mortem — the technique](https://en.wikipedia.org/wiki/Pre-mortem)

---
