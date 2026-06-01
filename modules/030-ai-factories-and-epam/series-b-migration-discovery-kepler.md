---
type: cross-cutting-series
series_id: 0.W.B
module_id: 30
title: Series B — Migration Discovery Sprint on Case B (Kepler Insurance)
created: 2026-05-28
last_reviewed: 2026-05-28
status: draft
persona: cross-role-learner
reference_case: B
superpower_moment: A learner with no architect or migration lead in the seat walks from a 5-minute application-owner intake voice memo to a sourced 6Rs disposition, a wave-cost spreadsheet, a Mermaid integration map, a Comet-verified Azure landing zone shortlist, and a CFO-ready audio update — all in six 15-minute katas, on a real mystery app (`NOTIFY-WORKER-V2`) from the Kepler portfolio.
end_to_end_artefact_folder: artefacts/030-series-b/
tool_surface: [1, 3, 7, 8, 9, 10, 11, 13]
mechanic_surface: [voice-capture, deep-research-brief, spreadsheet, diagram, critique-deck, audio-narration]
input_surface: [audio, text, table, image, transcript]
output_surface: [markdown, spreadsheet, diagram, audio]
katas: [0.W.B.1, 0.W.B.2, 0.W.B.3, 0.W.B.4, 0.W.B.5, 0.W.B.6]
---

# Series B — Migration Discovery Sprint on Case B (Kepler Insurance)

> 🏛 EPAM perspective: this is the second cross-cutting series in foundation Module 030. It runs the AI-Native loop on a different shape of problem — migration discovery — and on a regulated domain (insurance, EU + UK), so cohort learners feel the pattern travels across cases A→B→C.

## Preamble

*Goal:* Produce a six-artefact migration-discovery pack for one named mystery app from Case B's portfolio (`NOTIFY-WORKER-V2`, the .NET 4.7 Windows Service nobody currently owns) that lets the migration lead defend a 6Rs disposition, a wave assignment, and a cost estimate to the CFO without going back to the original SME for clarifications.

*Persona:* cross-role-learner. A reader with no Architecture or Cloud-Migration role in the seat. They have shipped or run software before; they have not personally led a 50-app cloud migration.

*Superpower moment:* In six 15-minute katas you walk from a fragmented application-owner brief to a sourced 6Rs decision with a wave-cost spreadsheet, an integration map, an Azure landing-zone shortlist with browser-grounded evidence, and a CFO audio update — without writing an ADR yourself.

*Reference case:* Case B — Kepler Insurance. The bounded artefact is one mystery app: `NOTIFY-WORKER-V2`, a .NET 4.7 Windows Service that emits regulatory notices on a cron schedule, currently runs on a single EC2 instance, and has no documented owner since the original lead left in 2023. All six katas write into the same app folder.

*Artefact folder:* `artefacts/030-series-b/` — every kata writes here. Each kata after the first declares `consumes_from:`. Fallback inputs live under [`../../resources/reference-case-artefacts/b/`](../../resources/reference-case-artefacts/b/).

> 📎 Series rules: each kata is hard-capped at 15 minutes. The series passes the 9-box gate from [`../../resources/course-design/katas.md`](../../resources/course-design/katas.md) §10. Reference-case rotation rule 37 (`notes-n-rules.md`) is what puts Case B here, not Case A; Case B's $36M-to-$5M overrun is the load-bearing tension throughout.

## Tool ecosystem rows touched

| §7 row | Where it is used |
|--------|------------------|
| 1 — General AI | Synthesis steps inside every kata |
| 3 — Agentic browsers | K 0.W.B.5 Azure landing-zone shortlist |
| 7 — Ideation & visualisation | K 0.W.B.4 Mermaid integration map |
| 8 — Voice capture | K 0.W.B.1 application-owner intake |
| 9 — Deep research | K 0.W.B.2 6Rs disposition dossier |
| 10 — Whiteboard-to-code | K 0.W.B.4 sketch-to-Mermaid integration map |
| 11 — Audio narration | K 0.W.B.6 CFO audio update |
| 13 — Eval and observability | K 0.W.B.3 spreadsheet self-check |

Eight rows across six katas — comfortably above the 9-box gate's minimum of three. Note this series deliberately omits row 6 (Prototyping) — there is no clickable prototype in a migration discovery, the "super-power moment" is the 6Rs dossier landing with the CFO instead.

---

## Katas

##### Kata K 0.W.B.1 — Capture an application-owner intake voice memo

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners (cross-role)
**Micro-skill:** Turning a 5-minute spoken intake call into a structured transcript that names the app's purpose, last-known owner, current host, and the three biggest unknowns.

**Tools, cost, and access**
- Primary tool: [Granola](https://granola.ai) (macOS, free tier).
- Alternatives: Otter, Fireflies, MS 365 Copilot meeting recap*, OpenAI Whisper, Apple Voice Memos + Claude/ChatGPT paste.
- Fallback: phone voice memo uploaded to Claude or ChatGPT free tier.

**Goal.** A Markdown file `artefacts/030-series-b/01-intake.md` with the cleaned transcript at the top and a seven-field intake summary at the bottom (purpose, last-known owner, current host, runtime, integrations named, last deploy date known, three biggest unknowns). The original audio kept at `01-intake.m4a`.

**Challenge.** Migration discovery on a legacy estate dies when the only person who knew the app left two years ago. The intake call with whoever is left (an SRE who restarts it when it pages, a regulatory lead who consumes its output) is the only first-hand signal you get. Lose the audio, lose the audit trail.

**Input.** Either a 5-minute voice memo you record yourself role-playing the on-call SRE who inherited `NOTIFY-WORKER-V2`, or the read-aloud script / transcript at [`../../resources/reference-case-artefacts/b/audio/notify-worker-v2-intake-transcript.md`](../../resources/reference-case-artefacts/b/audio/notify-worker-v2-intake-transcript.md) (dependency-fallback rule, `katas.md` §3.3).

**Steps.**
1. Record your own memo, or open the fallback script. Best path: read the fallback aloud into a voice memo, then transcribe it; fast path: paste the provided transcript directly. Five minutes max, one app only.
2. Drop the file into Granola. Wait for transcript.
3. Copy the transcript into `01-intake.md` under `## Transcript`.
4. In the same chat (or in Claude/ChatGPT if your tool does not summarise), run:
   ```
   You have the intake transcript above. Produce a 7-field summary table: app name, stated purpose, last-known owner, current host, runtime/stack, integrations named, last deploy date known. Then list the 3 biggest unknowns the speaker explicitly admitted they could not answer. Do not infer; quote the speaker for each field.
   ```
5. Append the table and the unknowns list under `## Intake summary` and `## Three biggest unknowns`. Keep the audio file in the folder.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Read the transcript. For each integration the speaker named, give me: integration name, direction (in/out), protocol named, cadence named, confidence (high/medium/low based on whether the speaker was guessing).`

**Additional ask.** Save the audio file alongside the Markdown. K 0.W.B.6's CFO update will replay snippets to lend credibility to the cost estimate — losing the audio reduces the closing kata to text-only and breaks the chain.

**Watch: failure modes I've actually seen.**
- AI fills in plausible-sounding integration names the SRE never mentioned → require "quote the speaker for each field"; reject any row without a quoted phrase.
- Transcript loses on-call jargon ("it pages on Sundays") in summarisation → ask the model to keep verbatim phrasing in the unknowns list.
- Tool only available on macOS → switch to Otter or upload to Claude. Do not skip the audio step.

**Outcome.** You can turn a 5-minute hallway-conversation intake into a structured, auditable intake doc in 15 minutes, with the SRE's actual voice preserved for downstream defence.

**Links.**
- [Granola](https://granola.ai)
- [Otter](https://otter.ai)

---

##### Kata K 0.W.B.2 — Deep-research the 6Rs disposition for the mystery app

```yaml
kata_id: 0.W.B.2
consumes_from: 0.W.B.1
dependency_fallback: ../../resources/reference-case-artefacts/b/text/notify-worker-v2-intake-summary.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners (cross-role)
**Micro-skill:** Driving an AI deep-research surface to produce a sourced 6Rs (Rehost, Replatform, Refactor, Repurchase, Retire, Retain) dossier with footnoted citations on at least three of the six options.

**Tools, cost, and access**
- Primary tool: [Perplexity Pro Deep Research](https://perplexity.ai/pro).
- Alternatives: ChatGPT Deep Research, Gemini Deep Research, Claude Research mode.
- Fallback: Perplexity free or any free chat with the prompt below; accept lower depth.

**Goal.** `02-6rs-dossier.md` containing a 6Rs decision matrix for `NOTIFY-WORKER-V2`, three paragraphs of evidence per realistic option (Rehost vs Replatform-to-Container vs Retire), and at least ten footnoted source links from Azure docs, Microsoft FastTrack guidance, and analyst notes.

**Challenge.** The CFO does not believe a 6Rs disposition that says "we'll Replatform because the migration lead said so". The dossier exists to make the disposition defensible without the lead in the room.

**Input.** `01-intake.md`. Fallback: `../../resources/reference-case-artefacts/b/text/notify-worker-v2-intake-summary.md`.

**Steps.**
1. Open Perplexity. Switch to Deep Research mode.
2. Paste this prompt, filling the `{{...}}` from your intake summary:
   ```
   I am scoping the cloud-migration disposition for a single application at Kepler Insurance: NOTIFY-WORKER-V2, a {{STACK_FROM_INTAKE}} on {{CURRENT_HOST_FROM_INTAKE}} emitting regulatory notices on a cron schedule. Integrations: {{INTEGRATIONS_FROM_INTAKE}}. Three biggest unknowns: {{UNKNOWNS_FROM_INTAKE}}.
   Produce a 6Rs decision matrix (Rehost / Replatform / Refactor / Repurchase / Retire / Retain) covering: (a) what each option means for THIS app, (b) Azure target service if the option lands in Azure, (c) one named EU-insurance reference customer who chose this option for a similar app, (d) one concrete failure mode. Cite every claim. Skip generic AI hype.
   ```
3. Wait for the research run.
4. Save as `02-6rs-dossier.md`.
5. Adversarial check inside the time cap. Read your own dossier; any option claim with no footnote, delete or re-source.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Same app, same intake. Give me only the Replatform-to-Container path: Azure target, image-build approach, CI/CD pattern, expected runtime cost range in EU West, 3 named reference customers, 3 failure modes. Cite every row.`

**Additional ask.** Keep the research session URL in the file footer; K 0.W.B.5's agentic-browser pre-mortem will reopen it.

**Watch: failure modes I've actually seen.**
- Dossier defaults to "Refactor" because that is what LLMs read most about → force the prompt to keep all six options on the matrix.
- Reference customers fabricated → require the customer name AND the source URL; if the URL does not open, the row is invalid.
- Cost range hand-waved → ask explicitly for "monthly Azure cost range in EUR West Europe, p50 and p90".

**Outcome.** You can turn a one-app intake into a sourced 6Rs decision matrix in 15 minutes — defensible to the CFO because every row carries a citation.

**Links.**
- [Perplexity Pro](https://perplexity.ai/pro)
- [Azure Migration Centre](https://azure.microsoft.com/solutions/migration/)

---

##### Kata K 0.W.B.3 — Build the wave-cost spreadsheet for this app and three neighbours

```yaml
kata_id: 0.W.B.3
consumes_from: 0.W.B.1, 0.W.B.2
dependency_fallback: ../../resources/reference-case-artefacts/b/table/portfolio-3-neighbours.csv
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners (cross-role)
**Micro-skill:** Generating a small wave-cost spreadsheet (CSV plus a calculator narrative) by prompting an AI to estimate per-app effort, target Azure service, and monthly run cost — then running a self-check against the eval-and-observability mechanic.

**Tools, cost, and access**
- Primary tool: Claude or ChatGPT in a project where you can drop in CSV plus your dossier, plus [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/) for spot-check.
- Alternatives: Gemini in Sheets, Excel Copilot.
- Fallback: a plain chat with the dossier pasted in; output the table in Markdown if CSV is not viable.

**Goal.** Two files: `03-wave-costs.csv` (one row per app, four apps total — NOTIFY-WORKER-V2 plus three neighbours), and `03-wave-costs-narrative.md` (the per-row reasoning plus a self-check section).

**Challenge.** Cost estimates that exist only as one number on a slide get demolished in the CFO meeting. A spreadsheet where every cell has a stated assumption survives.

**Input.** `01-intake.md`, `02-6rs-dossier.md`, and the three-neighbours portfolio stub at `../../resources/reference-case-artefacts/b/table/portfolio-3-neighbours.csv`.

**Steps.**
1. Open Claude or ChatGPT. Drop in the dossier, the intake, and the three-neighbours CSV.
2. Prompt:
   ```
   You have one application (NOTIFY-WORKER-V2) with a 6Rs dossier and three neighbour apps (CSV). Produce a 4-row CSV with columns: app_name, 6r_recommendation, azure_target_service, est_migration_effort_weeks (low, mid, high), est_monthly_run_cost_eur (low, mid, high), confidence (high/medium/low). For NOTIFY-WORKER-V2 use the dossier. For the three neighbours, use the CSV. Output BOTH a CSV block and a narrative block; the narrative MUST cite the dossier line or the CSV cell each estimate came from.
   ```
3. Save the CSV block to `03-wave-costs.csv`.
4. Save the narrative to `03-wave-costs-narrative.md`.
5. Run the self-check (the eval-and-observability mechanic, row 13). In a fresh chat, paste the CSV plus narrative and ask:
   ```
   Adversarial review. For each row, name the one assumption that, if wrong by 50%, would flip the 6Rs recommendation. Be explicit; do not be polite.
   ```
   Append the adversarial review to the narrative under `## Adversarial review`.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Produce the same table but the effort column is in story-points (Fibonacci) instead of weeks, and add a column "blast-radius if migration fails".`

**Additional ask.** The self-check (step 5) is non-negotiable. A wave-cost spreadsheet without an adversarial pass is the discovery pack lying to itself.

**Watch: failure modes I've actually seen.**
- Cost estimates pulled from thin air → the narrative cite-each-estimate requirement is what prevents this. Reject any row without a citation.
- Self-check defaults to "looks fine" → re-prompt with "name the one assumption that would flip the recommendation"; if the model cannot, the data is too thin to make the call.
- CSV columns drift between rows → ask explicitly for `csv` fenced block; copy from there.

**Outcome.** You can turn an intake plus a 6Rs dossier into a defensible four-app wave-cost spreadsheet with adversarial self-check in 15 minutes.

**Links.**
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)

---

##### Kata K 0.W.B.4 — Sketch the integration map and let AI turn it into Mermaid

```yaml
kata_id: 0.W.B.4
consumes_from: 0.W.B.1, 0.W.B.2
dependency_fallback: ../../resources/reference-case-artefacts/b/image/notify-worker-v2-sketch.png
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners (cross-role)
**Micro-skill:** Producing a Mermaid `flowchart LR` integration map from a hand-drawn whiteboard sketch, plus a one-paragraph cutover-risk callout per integration.

**Tools, cost, and access**
- Primary tool: [tldraw Make Real](https://makereal.tldraw.com) or Claude vision.
- Alternatives: Excalidraw + ChatGPT vision, Mermaid Live + Gemini vision, draw.io.
- Fallback: skip the sketch step and draft Mermaid directly in [Mermaid Live](https://mermaid.live) from the intake doc.

**Goal.** Two files: `04-integrations-sketch.png` (whiteboard photo) and `04-integrations.mmd` (Mermaid `flowchart LR` covering every integration the intake named plus a one-paragraph cutover-risk callout per integration in a sibling `04-integrations.md`).

**Challenge.** A 6Rs recommendation that ignores integrations is fiction. The integration map exists to make any "Rehost" or "Replatform" decision honest about what it touches.

**Input.** `01-intake.md` integrations list. Fallback: `../../resources/reference-case-artefacts/b/image/notify-worker-v2-sketch.png`.

**Steps.**
1. Draw the integration map on paper. NOTIFY-WORKER-V2 in the centre. One arrow per integration, label the protocol and direction.
2. Take a phone photo. Upload to tldraw Make Real or Claude vision.
3. Prompt:
   ```
   Convert this integration-map sketch into a Mermaid `flowchart LR`. Centre node: NOTIFY-WORKER-V2. Preserve every integration label exactly as written. Use solid arrows for synchronous, dotted arrows for async/scheduled.
   ```
4. Paste returned Mermaid into [Mermaid Live](https://mermaid.live). Verify. Save as `04-integrations.mmd`.
5. In any chat, paste the Mermaid plus the intake doc and ask for `04-integrations.md`: one paragraph per integration covering "what breaks at cutover, ranked by likelihood".

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Same Mermaid, but colour each integration node red/amber/green for cutover risk based on the intake doc.`

**Additional ask.** Save the original photo. The photo is the audit trail; the Mermaid is the engineering artefact.

**Watch: failure modes I've actually seen.**
- Vision model invents an integration not in the sketch → require "preserve every label exactly as written"; reject any new label.
- Cutover-risk paragraphs are generic ("network issues might occur") → re-prompt for "name the specific protocol/endpoint at risk".
- Mermaid will not render → curly quotes again; search-and-replace to ASCII.

**Outcome.** A Mermaid integration map plus per-integration cutover-risk paragraphs in 15 minutes, hard-linked to the intake.

**Links.**
- [tldraw Make Real](https://makereal.tldraw.com)
- [Mermaid Live](https://mermaid.live)

---

##### Kata K 0.W.B.5 — Pre-mortem the Azure landing-zone shortlist with an agentic browser

```yaml
kata_id: 0.W.B.5
consumes_from: 0.W.B.2, 0.W.B.4
dependency_fallback: ../../resources/reference-case-artefacts/b/text/landing-zone-shortlist.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners (cross-role)
**Micro-skill:** Driving an agentic browser to verify Azure target-service docs for the 6Rs recommendation, capture screenshots, and produce a ranked-risks doc tied to evidence.

**Tools, cost, and access**
- Primary tool: [Perplexity Comet](https://perplexity.ai/comet).
- Alternatives: OpenAI Operator, Claude Computer Use, Edge Copilot Mode, Browser Use.
- Fallback: manual — open 4 tabs (Azure docs for each candidate service + the Microsoft FastTrack landing-zone reference), screenshot each, paste into Claude vision.

**Goal.** `05-landing-zone-risks.md` with the top five risks for the chosen Azure target services from K 0.W.B.2, each backed by a screenshot from Azure docs, Microsoft FastTrack, or Microsoft Learn, saved under `05-evidence/`.

**Challenge.** A landing-zone choice that has not been verified against the actual docs falls apart in the cutover. An agentic browser cannot gaslight a screenshot from Microsoft Learn.

**Input.** The 6Rs dossier (`02-6rs-dossier.md`) and the integration map (`04-integrations.md`). Fallback: `../../resources/reference-case-artefacts/b/text/landing-zone-shortlist.md`.

**Steps.**
1. Open a fresh session. Launch Comet.
2. Give it this task:
   ```
   Visit the official Azure documentation for these target services: {{LIST_FROM_02_6RS_DOSSIER}}. For each, capture: (a) one screenshot of the regional availability matrix (EU West, EU North, UK South), (b) one screenshot of the page where Microsoft documents the SLA/uptime guarantee, (c) one screenshot of any documented gotcha or limit relevant to a regulated-insurance workload (data residency, customer-managed keys, log retention).
   Then visit Microsoft FastTrack and Microsoft Learn for "Azure landing zone for regulated workloads" and capture one screenshot of the reference architecture.
   Return: a ranked list of the 5 biggest risks to my landing-zone shortlist, each tied to a specific screenshot. Save all screenshots.
   ```
3. Watch the agent drive. Intervene only on CAPTCHA or sign-in walls.
4. Download screenshots into `05-evidence/`.
5. Paste the ranked-risk list into `05-landing-zone-risks.md`. Link each risk to its evidence file.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Same shortlist, but cross-check against the Azure Well-Architected Framework reliability pillar. For each candidate service, capture the WAF tradeoffs page and name one tradeoff that affects NOTIFY-WORKER-V2.`

**Additional ask.** Fresh session. Verification in the same chat that produced the 6Rs dossier is anti-pattern §11.8.

**Watch: failure modes I've actually seen.**
- Agent grabs a marketing landing page instead of the docs page → re-prompt with `learn.microsoft.com or azure.microsoft.com/docs only`.
- Screenshots are tiny / unreadable → require "1280x800 minimum, capture the full visible section".
- Agent goes off-task into pricing pages → keep it on the docs/SLA/limits target and leave pricing to K 0.W.B.3.

**Outcome.** A ranked landing-zone risks doc with browser-grounded evidence in 15 minutes, defensible to the architecture review board.

**Links.**
- [Microsoft Learn — Azure landing zones](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/)
- [Microsoft FastTrack](https://www.microsoft.com/fasttrack)
- [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/)

---

##### Kata K 0.W.B.6 — Brief the CFO with a 3-minute AI-generated audio update

```yaml
kata_id: 0.W.B.6
consumes_from: 0.W.B.1, 0.W.B.2, 0.W.B.3, 0.W.B.4, 0.W.B.5
dependency_fallback: ../../resources/reference-case-artefacts/b/text/discovery-pack-index.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners (cross-role)
**Micro-skill:** Turning a folder of mixed-format migration-discovery artefacts into a 3-minute audio update plus a one-page CFO scan.

**Tools, cost, and access**
- Primary tool: [Google NotebookLM](https://notebooklm.google).
- Alternatives: ElevenLabs Eleven V3, Wondercraft, macOS Say + ffmpeg.
- Fallback: 400-word script in Claude/ChatGPT, paste into ElevenLabs free.

**Goal.** Two files: `06-cfo-briefing.mp3` (3-minute audio) and `06-cfo-1pager.md` (a one-page text version with the same content in the same order).

**Challenge.** The CFO does not have time for the dossier. The audio plus 1-pager is the discovery pack's distribution layer; if it is not produced, the migration lead's $36M-to-$5M overrun story repeats.

**Input.** Everything in `artefacts/030-series-b/01–05`. Fallback: `../../resources/reference-case-artefacts/b/text/discovery-pack-index.md`.

**Steps.**
1. Open NotebookLM. Create a notebook called "Kepler — NOTIFY-WORKER-V2 disposition".
2. Add all sources from the artefact folder.
3. Click Generate Audio Overview. Customise prompt:
   ```
   3-minute briefing for a CFO. Cover, in this order: which app, why it matters now, the 6Rs recommendation with one-sentence justification, the wave cost range with confidence level, the top 2 landing-zone risks named with the doc source, the one decision we need from the CFO and by when. Speak plainly, no marketing voice. Do not state any number that is not in the source documents.
   ```
4. Download MP3.
5. In a fresh chat, ask for `06-cfo-1pager.md` with the same content, same order, ≤400 words.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Same content, but lead with the cost range and put the disposition second. CFO-first ordering.`

**Additional ask.** The audio and the 1-pager must agree on every number and every named risk. Reconcile before closing.

**Watch: failure modes I've actually seen.**
- Audio mentions a number not in the dossier → NotebookLM filled in. Regenerate with `do not state any number that is not in the source documents`.
- Two hosts banter for 8 minutes → use the customise prompt to cap length and tone.
- 1-pager invents a deadline → require the deadline to come from `01-intake.md` or be explicitly named as "to be confirmed".

**Outcome.** A migration-discovery audio plus 1-pager ready for the CFO meeting, in 15 minutes — and a complete discovery pack of six artefacts to back it up.

**Links.**
- [Google NotebookLM](https://notebooklm.google)
- [ElevenLabs](https://elevenlabs.io)

---

## After the series

The six files under `artefacts/030-series-b/` are the carry-forward into PROD/BA (200), Architecture (400), QA (600), Infra/Operations (800), and Security (900) Wide series — Case B is their assigned reference case per the rotation matrix in [`reference-cases.md`](../001-reference-cases.md).
