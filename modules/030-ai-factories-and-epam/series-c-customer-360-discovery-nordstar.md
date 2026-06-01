---
type: cross-cutting-series
series_id: 0.W.C
module_id: 30
title: Series C — Customer 360 Discovery Sprint on Case C (Nordstar Materials)
created: 2026-05-28
last_reviewed: 2026-05-28
status: draft
persona: cross-role-learner
reference_case: C
superpower_moment: A learner with no data engineer or data architect in the seat walks from a 5-minute regional-sales-director voice memo to a sourced Customer-360 reference dossier, an entity-resolution rules table (17 customer-name variants reconciled), a DLT pipeline sketch, an evidence-linked Databricks docs pre-mortem, and a CDO-ready audio update — all in six 15-minute katas, on a real four-month Customer-360 slice from Nordstar Materials.
end_to_end_artefact_folder: artefacts/030-series-c/
tool_surface: [1, 3, 7, 8, 9, 10, 11, 13]
mechanic_surface: [voice-capture, deep-research-brief, spreadsheet, diagram, critique-deck, audio-narration]
input_surface: [audio, text, table, image, transcript]
output_surface: [markdown, spreadsheet, diagram, code, audio]
katas: [0.W.C.1, 0.W.C.2, 0.W.C.3, 0.W.C.4, 0.W.C.5, 0.W.C.6]
---

# Series C — Customer 360 Discovery Sprint on Case C (Nordstar Materials)

> 🏛 EPAM perspective: this is the third cross-cutting series in foundation Module 030. It runs the AI-Native loop on a data-platform problem (Customer 360 on Databricks + Unity Catalog + Delta Lake) so cohort learners see how the same six-mechanic shape lands when the artefacts are data contracts, entity-resolution rules, and DLT pipelines instead of UI mocks or 6Rs matrices.

## Preamble

*Goal:* Produce a six-artefact Customer-360 discovery pack for one bounded four-month slice of Case C — Nordstar's "single customer view" programme — that lets the data architect defend a Lakehouse design, an entity-resolution rule set, and a phase-1 pipeline scope to the CDO without going back to the sales director for clarifications.

*Persona:* cross-role-learner. A reader with no Data Engineer or Data Architect role in the seat. They have queried a database; they have not personally designed a Customer-360 platform on a Lakehouse.

*Superpower moment:* In six 15-minute katas you walk from a sales director's pain memo to a sourced reference dossier, a 17-variant entity-resolution rules table, a DLT pipeline sketch, a Databricks-docs-grounded risks register, and a CDO audio update — without writing a PySpark job yourself.

*Reference case:* Case C — Nordstar Materials Customer 360 (Module 700-data, four-month slice, $9.5M budget). The bounded problem is the customer-name variant reconciliation that the regional sales director Omar Haddad has been complaining about since 2024 (17 ways to spell the same customer across three source systems). All six katas write into the same slice folder.

*Artefact folder:* `artefacts/030-series-c/` — every kata writes here. Each kata after the first declares `consumes_from:`. Fallback inputs live under [`../../resources/reference-case-artefacts/c/`](../../resources/reference-case-artefacts/c/).

> 📎 Series rules: each kata is hard-capped at 15 minutes. The series passes the 9-box gate from [`../../resources/course-design/katas.md`](../../resources/course-design/katas.md) §10. Case C usage outside Module 700 is permitted in foundation Module 30 by the reference-case rotation rule (`notes-n-rules.md` rule 37 + validator allowlist).

## Tool ecosystem rows touched

| §7 row | Where it is used |
|--------|------------------|
| 1 — General AI | Synthesis steps inside every kata |
| 3 — Agentic browsers | K 0.W.C.5 Databricks docs pre-mortem |
| 7 — Ideation & visualisation | K 0.W.C.4 DLT pipeline diagram |
| 8 — Voice capture | K 0.W.C.1 sales director intake |
| 9 — Deep research | K 0.W.C.2 Customer 360 reference dossier |
| 10 — Whiteboard-to-code | K 0.W.C.4 sketch-to-Mermaid/PySpark stub |
| 11 — Audio narration | K 0.W.C.6 CDO audio update |
| 13 — Eval and observability | K 0.W.C.3 entity-resolution self-check |

Eight rows across six katas. Series C deliberately swaps Series A's prototype mechanic for a DLT-pipeline diagram + PySpark-stub mechanic — the "deployed prototype" of data work is a runnable pipeline scaffold, not a clickable UI.

---

## Katas

##### Kata K 0.W.C.1 — Capture the sales director's pain memo

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners (cross-role)
**Micro-skill:** Turning a 5-minute spoken pain memo from a non-technical executive into a structured transcript that names the data quality problem in business terms, not data-engineering jargon.

**Tools, cost, and access**
- Primary tool: [Granola](https://granola.ai).
- Alternatives: Otter, Fireflies, MS 365 Copilot meeting recap*, OpenAI Whisper, Apple Voice Memos + Claude/ChatGPT.
- Fallback: phone voice memo uploaded to Claude or ChatGPT free.

**Goal.** `artefacts/030-series-c/01-pain-memo.md` with the cleaned transcript plus a five-bullet "what hurts in plain English" summary. Audio kept at `01-pain-memo.m4a`.

**Challenge.** Data programmes lose alignment when the pain gets translated straight into a Lakehouse architecture before the business actually said what hurts. Keeping the sales director's words verbatim is the contract.

**Input.** Either a 5-minute voice memo you record yourself role-playing Omar Haddad (regional sales director, EMEA) complaining about the customer-name mess, or the read-aloud script / transcript at [`../../resources/reference-case-artefacts/c/audio/omar-haddad-pain-memo-transcript.md`](../../resources/reference-case-artefacts/c/audio/omar-haddad-pain-memo-transcript.md) (dependency-fallback rule, `katas.md` §3.3).

**Steps.**
1. Record your own memo, or open the fallback script. Best path: read the fallback aloud into a voice memo, then transcribe it; fast path: paste the provided transcript directly. Five minutes max.
2. Drop into Granola.
3. Copy transcript into `01-pain-memo.md` under `## Transcript`.
4. Prompt:
   ```
   Five plain-English bullets, ≤20 words each, answering "what hurts for this sales director?" — quote the speaker where possible; do not translate into data-engineering jargon. End with one bullet "the one thing they expected me to ask but did not".
   ```
5. Append under `## What hurts (in their words)`. Keep the audio file.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Extract from the transcript: (1) the customer-name variant the speaker named, (2) the system they blame, (3) the deal size they lost, (4) the workaround they invented, (5) the moment in the week this pain peaks.`

**Additional ask.** Save the audio. K 0.W.C.6's CDO update will sample 10 seconds of Omar's actual frustration to anchor the case for the budget ask.

**Watch: failure modes I've actually seen.**
- Model translates "the system is broken" into "data quality KPI breach" → require verbatim phrasing in the bullets.
- Summary loses the deal-size number Omar named → keep numbers verbatim and tagged with the source line.
- Tool only available on macOS → switch to Otter or Claude upload. Do not skip the audio step.

**Outcome.** A pain memo with audio that the data team cannot pretend is "vague business feedback".

**Links.**
- [Granola](https://granola.ai)
- [Otter](https://otter.ai)

---

##### Kata K 0.W.C.2 — Deep-research the Customer 360 reference dossier on Lakehouse

```yaml
kata_id: 0.W.C.2
consumes_from: 0.W.C.1
dependency_fallback: ../../resources/reference-case-artefacts/c/text/pain-memo-summary.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners (cross-role)
**Micro-skill:** Driving an AI deep-research surface to produce a sourced one-page reference dossier on how comparable B2B materials/industrial firms have built Customer 360 on Databricks + Unity Catalog + Delta Lake.

**Tools, cost, and access**
- Primary tool: [Perplexity Pro Deep Research](https://perplexity.ai/pro).
- Alternatives: ChatGPT Deep Research, Gemini Deep Research, Claude Research.
- Fallback: Perplexity free or any chat with the prompt below.

**Goal.** `02-customer360-dossier.md` with three paragraphs on Customer 360 patterns on Databricks for B2B industrials, a table of three named reference customers (vendor, slice scope, named outcome), and ≥10 footnoted source links.

**Challenge.** Customer-360 dossiers from analyst firms describe the destination ("a single customer view") but skip the implementation grain. The dossier exists to surface the Databricks-on-Lakehouse playbook other firms have already documented.

**Input.** `01-pain-memo.md`. Fallback: `../../resources/reference-case-artefacts/c/text/pain-memo-summary.md`.

**Steps.**
1. Open Perplexity. Switch to Deep Research mode.
2. Prompt, filling `{{...}}` from the pain memo:
   ```
   I am scoping a Customer 360 slice for Nordstar Materials, a B2B industrial materials firm. The one pain we're targeting is {{PAIN_FROM_K_0WC1}} — specifically, the same customer is spelled 17 different ways across CRM, ERP, and a logistics platform. Produce a 1-page dossier covering: (a) 3-paragraph synthesis of how comparable B2B industrials have built Customer 360 on Databricks + Unity Catalog + Delta Lake in the last 24 months, (b) 3 named reference customers (vendor case studies acceptable) with the slice they scoped first and the named business outcome, (c) what failed for the ones that picked a "boil the ocean" scope. Cite every claim. Skip generic AI hype.
   ```
3. Wait for the run.
4. Save as `02-customer360-dossier.md`.
5. Adversarial pass: any claim with no footnote, delete or re-source.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Same dossier but narrow to the entity-resolution layer only: how do industrials reconcile customer-name variants across CRM/ERP, what libraries (Zingg, Splink, native Databricks) do they use, what precision/recall targets do they cite. Cite every row.`

**Additional ask.** Keep the research session URL in the file footer for K 0.W.C.5.

**Watch: failure modes I've actually seen.**
- Dossier reads like a Databricks marketing page → re-prompt with "named reference customer required for every claim".
- Reference customers fabricated → require URL; if it does not open, the row is invalid.
- Scope creeps to "all Customer 360 ever" → narrow to "B2B industrial materials, 24-month window, EMEA preferred".

**Outcome.** A sourced one-page Customer-360 dossier in 15 minutes — the data architect's defence when CDO asks "why this approach".

**Links.**
- [Databricks Customer Stories](https://www.databricks.com/customers)
- [Unity Catalog docs](https://docs.databricks.com/data-governance/unity-catalog/)

---

##### Kata K 0.W.C.3 — Generate the entity-resolution rules table for the 17 variants

```yaml
kata_id: 0.W.C.3
consumes_from: 0.W.C.1, 0.W.C.2
dependency_fallback: ../../resources/reference-case-artefacts/c/table/customer-name-variants-17.csv
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners (cross-role)
**Micro-skill:** Producing an entity-resolution rules table (CSV plus reasoning narrative) by prompting an AI to consolidate 17 customer-name variants into a canonical set, with an adversarial self-check on false-positives.

**Tools, cost, and access**
- Primary tool: Claude or ChatGPT with the 17-variant CSV dropped into a project.
- Alternatives: Gemini in Sheets, Excel Copilot.
- Fallback: plain chat with the CSV pasted into the message.

**Goal.** Three files: `03-canonical-customers.csv` (canonical_id, canonical_name, variant_count, source_systems), `03-resolution-rules.md` (the per-rule logic with reasoning), and `03-self-check.md` (the adversarial review covering false-positive risk).

**Challenge.** A naive merge says "all 17 variants are the same customer" and silently fuses a parent company with its EMEA subsidiary. The rules table exists so the false-positive cases are explicit, not absorbed.

**Input.** `01-pain-memo.md`, `02-customer360-dossier.md`, and the 17-variant CSV at `../../resources/reference-case-artefacts/c/table/customer-name-variants-17.csv`.

**Steps.**
1. Open Claude or ChatGPT. Drop in all three inputs.
2. Prompt:
   ```
   You have 17 customer-name variants across CRM, ERP, and a logistics platform (CSV attached). Produce:
   (a) `03-canonical-customers.csv` — columns: canonical_id, canonical_name, variant_count, source_systems, confidence (high/medium/low). Group only variants you are confident are the same legal entity.
   (b) `03-resolution-rules.md` — the rules you used (string normalisation, country-code handling, parent/subsidiary distinction, edge cases). For each rule, name the one variant pair it correctly groups AND the one variant pair it deliberately keeps separate.
   Output BOTH a CSV block AND a Markdown block; do not skip the keep-separate examples.
   ```
3. Save the CSV and rules files.
4. In a fresh chat, paste the canonical CSV plus the rules and ask:
   ```
   Adversarial review on false positives. Name every canonical row where you suspect two different legal entities have been merged. Be specific: which variants, why, what business impact if I send Omar a "single customer" report that fuses them.
   ```
5. Save the response to `03-self-check.md`.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Run the same consolidation but with conservative thresholds (only merge if all three of normalised-name, country, and VAT-prefix agree). Compare the canonical count to the aggressive run; tell me which 3 merges you dropped and why.`

**Additional ask.** The adversarial self-check (step 4) is non-negotiable. An entity-resolution table without it ships the false-positive risk into production.

**Watch: failure modes I've actually seen.**
- Model merges Acme GmbH + Acme France into one canonical customer → the keep-separate-examples requirement in step 2 is what surfaces this.
- Self-check says "all merges look correct" → reject and re-prompt with "name at least one suspicious row even if confidence is low".
- CSV output has inconsistent columns → ask explicitly for a `csv` fenced block, not free-form text.

**Outcome.** An entity-resolution rules table with explicit adversarial review in 15 minutes — defensible to the CDO because the false-positive risk is named, not hidden.

**Links.**
- [Databricks entity resolution patterns](https://www.databricks.com/blog/entity-resolution)

---

##### Kata K 0.W.C.4 — Sketch the DLT pipeline, let AI turn it into Mermaid + a PySpark stub

```yaml
kata_id: 0.W.C.4
consumes_from: 0.W.C.2, 0.W.C.3
dependency_fallback: ../../resources/reference-case-artefacts/c/image/dlt-pipeline-sketch.png
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners (cross-role)
**Micro-skill:** Going from a hand-drawn DLT pipeline sketch to a Mermaid diagram plus a PySpark stub that names every transform without implementing them.

**Tools, cost, and access**
- Primary tool: [tldraw Make Real](https://makereal.tldraw.com) or Claude vision.
- Alternatives: Excalidraw + ChatGPT vision, draw.io, Mermaid Live + Gemini vision.
- Fallback: skip the sketch and draft Mermaid + PySpark stub directly in Claude from the dossier.

**Goal.** Three files: `04-pipeline-sketch.png` (whiteboard photo), `04-pipeline.mmd` (Mermaid `flowchart LR` covering bronze → silver → gold), and `04-pipeline-stub.py` (a PySpark / DLT stub with `@dlt.table` decorators that name every transform but raise `NotImplementedError`).

**Challenge.** A pipeline picture without code stubs lets the team argue forever about scope. A pipeline picture with named stubs makes the surface area concrete in 15 minutes.

**Input.** `02-customer360-dossier.md` (reference patterns) + `03-resolution-rules.md` (silver-layer transforms). Fallback: `../../resources/reference-case-artefacts/c/image/dlt-pipeline-sketch.png`.

**Steps.**
1. Draw the DLT pipeline on paper: three source systems → bronze landing → silver normalisation → entity resolution → gold canonical customer table → consumer mart.
2. Photo. Upload to tldraw Make Real or Claude vision.
3. Prompt:
   ```
   Convert this DLT pipeline sketch into a Mermaid `flowchart LR`. Preserve every node label exactly as written. Use solid arrows for batch hops, dotted for streaming. Then, separately, produce a PySpark stub using Databricks DLT decorators (@dlt.table, @dlt.expect) that declares every table in the diagram but raises NotImplementedError in each transform body. Do not implement the transforms; the stub is for scope discussion, not execution.
   ```
4. Paste returned Mermaid into [Mermaid Live](https://mermaid.live), verify. Save as `04-pipeline.mmd`.
5. Save the PySpark stub as `04-pipeline-stub.py`. Open in any editor; confirm `@dlt.table` decorators are present and each transform body is `raise NotImplementedError("scope-only stub")`.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Same pipeline but as Delta Live Tables SQL syntax instead of PySpark. Include @dlt.expect quality rules from the entity-resolution rules doc.`

**Additional ask.** The PySpark stub is the artefact, not a working pipeline. Anyone who fills in the transform bodies during this 15 minutes has missed the scope kata's point.

**Watch: failure modes I've actually seen.**
- Vision model invents a "feature store" table not in the sketch → require "preserve every label exactly as written"; reject any new node.
- PySpark stub actually implements the transforms → re-prompt with "raise NotImplementedError in every transform body; this is a scope artefact".
- Mermaid lists nodes the PySpark stub does not, or vice versa → reconcile before closing the kata; the two files must agree on the node list.

**Outcome.** A pipeline diagram plus a runnable DLT scope stub in 15 minutes — the surface area for phase-1 is unambiguous.

**Links.**
- [Databricks Delta Live Tables](https://docs.databricks.com/delta-live-tables/)
- [tldraw Make Real](https://makereal.tldraw.com)

---

##### Kata K 0.W.C.5 — Pre-mortem the Lakehouse choice with an agentic browser on Databricks docs

```yaml
kata_id: 0.W.C.5
consumes_from: 0.W.C.2, 0.W.C.4
dependency_fallback: ../../resources/reference-case-artefacts/c/text/databricks-shortlist.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners (cross-role)
**Micro-skill:** Driving an agentic browser to verify the Databricks docs for the chosen pipeline pattern, capture screenshots, and produce a ranked risks doc tied to evidence.

**Tools, cost, and access**
- Primary tool: [Perplexity Comet](https://perplexity.ai/comet).
- Alternatives: OpenAI Operator, Claude Computer Use, Browser Use.
- Fallback: manual — open 4 Databricks docs tabs, screenshot each, paste into Claude vision.

**Goal.** `05-lakehouse-risks.md` with five ranked risks for the chosen DLT pattern + Unity Catalog setup + Delta Lake storage, each backed by a screenshot from `docs.databricks.com` or Databricks blog, saved under `05-evidence/`.

**Challenge.** A Lakehouse design defended only by the dossier from K 0.W.C.2 is one source. Cross-checking it against Databricks' own docs with browser-grounded evidence is what survives the architecture review.

**Input.** `02-customer360-dossier.md` + `04-pipeline.mmd`. Fallback: `../../resources/reference-case-artefacts/c/text/databricks-shortlist.md`.

**Steps.**
1. Open a fresh session. Launch Comet.
2. Give it this task:
   ```
   Visit the official Databricks documentation for: (1) Delta Live Tables expectations and quality rules, (2) Unity Catalog row-level security and audit log retention, (3) Delta Lake schema evolution and Time Travel, (4) Databricks SQL warehouse autoscaling for a BI/customer-mart workload. For each, capture: one screenshot of the page that documents the limit/quota that matters most for a Customer 360 workload, one screenshot of any "common gotcha" callout.
   Then visit the Databricks blog for "Customer 360" entries from the last 18 months and capture one reference architecture screenshot.
   Return: a ranked list of the 5 biggest risks to my Lakehouse design, each tied to a specific screenshot.
   ```
3. Watch the agent. Intervene only on CAPTCHA.
4. Download screenshots into `05-evidence/`.
5. Paste the ranked-risk list into `05-lakehouse-risks.md`. Link each risk to evidence.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Same shortlist, but cross-check against the Microsoft FastTrack for Azure Databricks landing-zone reference. Capture one screenshot of the reference network diagram and one of the recommended cluster policies.`

**Additional ask.** Fresh session. Verifying inside the same chat that produced the dossier is anti-pattern §11.8.

**Watch: failure modes I've actually seen.**
- Agent grabs a Databricks marketing page → re-prompt with `docs.databricks.com only`.
- Screenshots are unreadable → require "capture the full visible section at 1280x800 minimum".
- Agent times out on the blog search → narrow to "Customer 360" with year filter.

**Outcome.** A Lakehouse risks doc with Databricks-docs-grounded evidence in 15 minutes.

**Links.**
- [Databricks docs](https://docs.databricks.com)
- [Databricks blog — Customer 360](https://www.databricks.com/blog/category/customer-360)

---

##### Kata K 0.W.C.6 — Brief the CDO with a 3-minute AI-generated audio update

```yaml
kata_id: 0.W.C.6
consumes_from: 0.W.C.1, 0.W.C.2, 0.W.C.3, 0.W.C.4, 0.W.C.5
dependency_fallback: ../../resources/reference-case-artefacts/c/text/discovery-pack-index.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners (cross-role)
**Micro-skill:** Turning a folder of mixed-format Customer-360-discovery artefacts into a 3-minute audio update plus a one-page CDO scan.

**Tools, cost, and access**
- Primary tool: [Google NotebookLM](https://notebooklm.google).
- Alternatives: ElevenLabs Eleven V3, Wondercraft.
- Fallback: 400-word script + ElevenLabs free.

**Goal.** Two files: `06-cdo-briefing.mp3` (3-minute audio) and `06-cdo-1pager.md` (one-page text version, same content, same order).

**Challenge.** The CDO is being asked for a four-month phase-1 budget. The audio plus 1-pager is the discovery pack's distribution layer; without it the budget conversation defaults to "trust me, this is the right scope".

**Input.** Everything in `artefacts/030-series-c/01–05`. Fallback: `../../resources/reference-case-artefacts/c/text/discovery-pack-index.md`.

**Steps.**
1. Open NotebookLM. Create a notebook called "Nordstar — Customer 360 phase 1".
2. Add all sources from the artefact folder, including the audio from K 0.W.C.1 (NotebookLM accepts audio sources — Omar's actual frustration anchors the case).
3. Click Generate Audio Overview. Customise prompt:
   ```
   3-minute briefing for the CDO. Cover, in this order: who hurts and why (cite the sales director by role, not name, but optionally include a 10-second clip), what we're building (Customer 360 phase 1 scope from the pipeline diagram), why this approach (one sentence per Databricks-docs-grounded risk addressed), the four-month phase-1 ask, the one decision we need from the CDO and by when. Speak plainly, no marketing voice. Do not state any number that is not in the source documents.
   ```
4. Download MP3.
5. In a fresh chat, ask for `06-cdo-1pager.md` with the same content, same order, ≤400 words.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Same content, but split the audio into two host voices: one plays the data architect, one plays the sceptical CDO asking follow-up questions. Same 3-minute cap.`

**Additional ask.** Audio and 1-pager must agree on every number and every named risk. Reconcile before closing.

**Watch: failure modes I've actually seen.**
- Audio invents a deal-size number Omar did not say → require `do not state any number that is not in the source documents`.
- 1-pager skips the "decision we need" → reject; without that line the deck is informational, not actionable.
- NotebookLM defaults to two-host banter for 8 minutes → use the customise prompt to cap length.

**Outcome.** A Customer-360 discovery audio plus 1-pager ready for the CDO meeting, in 15 minutes — backed by a complete six-artefact pack.

**Links.**
- [Google NotebookLM](https://notebooklm.google)
- [ElevenLabs](https://elevenlabs.io)

---

## After the series

The six files under `artefacts/030-series-c/` are the carry-forward into Module 700-data Wide and Deep series. Case C is exclusive to Module 700 for role-specific work; this Module 30 cross-cutting demonstration is the only place outside 700 where Case C is used (see [`reference-cases.md`](../001-reference-cases.md) rotation matrix and the validator allowlist in [`../../scripts/known-tools.json`](../../scripts/known-tools.json)).
