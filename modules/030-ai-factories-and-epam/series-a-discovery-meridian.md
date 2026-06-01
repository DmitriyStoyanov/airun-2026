---
type: cross-cutting-series
series_id: 0.W.A
module_id: 30
title: Series A — AI-Native Discovery Sprint on Case A (Meridian Retail)
created: 2026-05-28
last_reviewed: 2026-05-28
status: draft
persona: cross-role-learner
reference_case: A
superpower_moment: A learner with no PM, designer, or engineer in the seat walks from a 3-minute store-manager voice memo to a deployed clickable prototype, an evidence-linked risk register, and a 3-minute audio briefing for the exec sponsor — all in six 15-minute katas.
end_to_end_artefact_folder: artefacts/030-series-a/
tool_surface: [1, 6, 7, 8, 9, 10, 11, 3]
mechanic_surface: [voice-capture, deep-research-brief, diagram, prototype, critique-deck, audio-narration]
input_surface: [audio, text, image, transcript, table]
output_surface: [markdown, image, diagram, code, audio]
katas: [0.W.A.1, 0.W.A.2, 0.W.A.3, 0.W.A.4, 0.W.A.5, 0.W.A.6]
---

# Series A — AI-Native Discovery Sprint on Case A (Meridian Retail)

> 🏛 EPAM perspective: this cross-cutting series sits in foundation Module 030 alongside the AI-Factory blocks. It runs the AI-Native discovery loop end-to-end on Case A so cohort learners feel the L2→L3 shift before they enter any single role module.

## Preamble

*Goal:* Produce a six-artefact discovery pack for one bounded feature on Case A — Meridian Retail's in-store anomaly assistant — that an exec sponsor could act on without reading the original transcript.

*Persona:* cross-role-learner. A reader with no PM, designer, or engineer in the seat. They have shipped software before; they have used an AI tool. They have never run an AI-Native discovery loop end-to-end.

*Superpower moment:* In six 15-minute katas you walk from a voice memo to a deployed clickable prototype, an evidence-linked risk register, and a 3-minute audio briefing — without writing code yourself.

*Reference case:* Case A — Meridian Retail. The bounded feature is an in-store anomaly assistant for store managers (one screen tells them today's anomaly vs forecast, a chat lets them ask why, a form logs the outcome). All six katas write into the same feature folder.

*Artefact folder:* `artefacts/030-series-a/` — every kata writes here. Each kata after the first declares a `consumes_from:` block. Fallback inputs live under [`../../resources/reference-case-artefacts/a/`](../../resources/reference-case-artefacts/a/).

> 📎 Series rules: each kata is hard-capped at 15 minutes. The series passes the 9-box gate from [`../../resources/course-design/katas.md`](../../resources/course-design/katas.md) §10. Persona test (`notes-n-rules.md` rule 34) and end-to-end binding (rule 35) are non-negotiable.

## Tool ecosystem rows touched

| §7 row | Where it is used |
|--------|------------------|
| 1 — General AI | Synthesis steps inside every kata |
| 3 — Agentic browsers | K 0.W.A.5 competitor pre-mortem |
| 6 — Prototyping | K 0.W.A.4 deployed clickable prototype |
| 7 — Ideation & visualisation | K 0.W.A.3 Mermaid output |
| 8 — Voice capture | K 0.W.A.1 stakeholder voice memo |
| 9 — Deep research | K 0.W.A.2 market dossier |
| 10 — Whiteboard-to-code | K 0.W.A.3 sketch-to-Mermaid |
| 11 — Audio narration | K 0.W.A.6 NotebookLM briefing |

Eight distinct rows across six katas — well above the 9-box gate's minimum of three.

---

## Katas

##### Kata K 0.W.A.1 — Capture a stakeholder voice memo, get a structured transcript

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners (cross-role)
**Micro-skill:** Turning a 3-minute spoken brief into a denoised transcript plus a five-bullet "what I think they said" summary, with the original audio preserved.

**Tools, cost, and access**
- Primary tool: [Granola](https://granola.ai) (macOS, free tier 25 notes/mo).
- Alternatives: Otter (free 300 min/mo), Fireflies, MS 365 Copilot meeting recap*, OpenAI Whisper local, Apple Voice Memos + Claude/ChatGPT paste.
- If you don't have access: record into your phone's voice memo app, upload the audio to Claude or ChatGPT (free tiers support audio attachments).

**Goal.** A Markdown file `artefacts/030-series-a/01-transcript.md` containing the cleaned transcript at the top and a five-bullet summary at the bottom, plus the original audio kept at `artefacts/030-series-a/01-voice-memo.m4a`.

**Challenge.** Discovery dies when stakeholder voice gets compressed into one analyst's notes. Capturing audio and an AI summary together preserves the original signal and gives the next kata a doc to consume.

**Input.** Either a 3–5 minute voice memo you record yourself, role-playing a Meridian Retail store manager describing one daily pain, or the read-aloud script / transcript at [`../../resources/reference-case-artefacts/a/audio/store-manager-pain-transcript.md`](../../resources/reference-case-artefacts/a/audio/store-manager-pain-transcript.md) (dependency-fallback rule, `katas.md` §3.3).

**Steps.**
1. Record your own memo, or open the fallback script. Best path: read the fallback aloud into a voice memo, then transcribe it; fast path: paste the provided transcript directly.
2. Drop the file into Granola (or your chosen tool). Wait for transcript.
3. Copy the transcript into `01-transcript.md` under heading `## Transcript`.
4. In the same chat, or in Claude/ChatGPT if your tool does not summarise, run:
   ```
   You have the transcript above. Produce 5 bullets answering "what did this person actually say?" — each bullet under 20 words, no paraphrase that adds claims the speaker did not make. End with one bullet "what is not in this transcript that I would have expected" — to flag a gap.
   ```
5. Append the bullets under `## What I think they said` in the same file. Keep the audio file in the folder.

**Example prompts (pick one, then make it yours).**
- Tab A: `Summarise the transcript above in 5 plain-English bullets, ≤20 words each, with one gap-flagging bullet at the end. Do not paraphrase claims the speaker did not make.`
- Tab B: `Extract: (1) the one pain mentioned most often, (2) the workaround they currently use, (3) the moment in the day this pain happens, (4) who else is involved, (5) one thing they expected me to ask but did not.`

**Additional ask.** Save the audio file alongside the Markdown. K 0.W.A.5 will replay it when an agentic browser asks "what did the user actually want?" — losing the audio breaks that step.

**Watch: failure modes I've actually seen.**
- AI invents pains the speaker never mentioned → require the gap bullet; it forces the model to admit what is missing instead of filling it in.
- Transcript captures filler ("um", "you know") that crowds out signal → ask the tool to denoise the transcript, not paste raw words.
- Voice tool only runs on macOS → switch to Otter or upload to Claude; do not skip the audio step, the next katas assume it exists.

**Outcome.** You can turn a raw spoken brief into a structured, reviewable artefact in 15 minutes, with the original audio preserved for downstream verification.

**Links.**
- [Granola](https://granola.ai)
- [Otter](https://otter.ai)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

##### Kata K 0.W.A.2 — Run a 5-minute deep-research dossier on the feature space

```yaml
kata_id: 0.W.A.2
consumes_from: 0.W.A.1
dependency_fallback: ../../resources/reference-case-artefacts/a/text/discovery-summary.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners (cross-role)
**Micro-skill:** Driving an AI deep-research surface to produce a sourced one-page market dossier from a one-sentence brief.

**Tools, cost, and access**
- Primary tool: [Perplexity Pro Deep Research](https://perplexity.ai/pro) ($20/mo, 7-day trial).
- Alternatives: ChatGPT Deep Research (Plus $20/mo), Gemini Deep Research (Advanced $20/mo), Claude Research (Pro $20/mo).
- If you don't have access: Perplexity free tier or a regular Claude/ChatGPT chat with the prompt below and accept lower depth.

**Goal.** A Markdown file `02-market-dossier.md` with three paragraphs on comparable in-store assistant features, five named competitors with one-line positioning each, and at least ten footnoted source links the tool actually cited.

**Challenge.** Two days of analyst desk research used to be the gate before any product brief. A modern deep-research run does the same scan in 5 minutes — but only if the brief is sharp enough.

**Input.** The five-bullet summary from `01-transcript.md`. Fallback: paste the sample at `../../resources/reference-case-artefacts/a/text/discovery-summary.md`.

**Steps.**
1. Open Perplexity (or your chosen tool). Switch to Deep Research mode.
2. Paste this prompt, filling the `{{...}}` from your K 0.W.A.1 summary:
   ```
   I am scoping an in-store assistant for store managers at a mid-size omnichannel retailer (Meridian Retail, ~1,400 stores, 22 countries). The one pain we're targeting is {{PAIN_FROM_K_0WA1}}. Produce a 1-page dossier covering: (a) 3-paragraph synthesis of how comparable retailers have solved this in the last 18 months, (b) 5 named vendor or product competitors with 1-line positioning each, (c) what failed for the ones that tried and rolled back. Cite every claim with a source link inline. Skip generic AI hype.
   ```
3. Wait for the research run (3–5 min typical).
4. Export to Markdown. Save as `02-market-dossier.md`.
5. Adversarial check (inside the time cap). Read your own dossier and circle any claim with no link. If more than three unsourced claims, re-run with `every claim must carry a footnote; remove any claim you cannot source`.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Give me the last 18 months of {{PAIN}} solutions in EU retail. Table: vendor, product, pricing model, known reference customer, one-line outcome. Cite every row.`

**Additional ask.** Keep the chat or research session URL in the file footer — K 0.W.A.5's pre-mortem will reopen it to follow the link trail.

**Watch: failure modes I've actually seen.**
- Tool returns 8 paragraphs of hype with no links → re-prompt with the footnote requirement. A dossier without footnotes is fiction.
- Dossier conflates retail and e-commerce → name the channel explicitly ("brick-and-mortar in-store, not online").
- Deep Research times out at 5 minutes → the prompt is too broad. Narrow to one pain, one geography, one segment.

**Outcome.** You can turn a one-sentence pain into a sourced, scannable market dossier in 15 minutes — without writing a single Google query yourself.

**Links.**
- [Perplexity Pro](https://perplexity.ai/pro)
- [ChatGPT Deep Research](https://openai.com/index/introducing-deep-research/)
- [Gemini Deep Research](https://gemini.google.com)

---

##### Kata K 0.W.A.3 — Sketch the flow on paper, let AI turn it into a real diagram

```yaml
kata_id: 0.W.A.3
consumes_from: 0.W.A.1
dependency_fallback: ../../resources/reference-case-artefacts/a/image/store-manager-flow.png
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners (cross-role)
**Micro-skill:** Going from a phone photo of a hand-drawn flow to a clean Mermaid diagram plus the original sketch as an audit artefact.

**Tools, cost, and access**
- Primary tool: [tldraw Make Real](https://makereal.tldraw.com) (free, BYO OpenAI key).
- Alternatives: Excalidraw + ChatGPT (paste screenshot, ask for Mermaid), Mermaid Live + Claude vision, FigJam AI (Figma Pro).
- If you don't have a vision-capable model: skip the photo step and draw directly in [Mermaid Live](https://mermaid.live) from your K 0.W.A.1 transcript. State the fallback in the file.

**Goal.** Two files: `03-flow-sketch.png` (the photo or whiteboard export) and `03-flow.mmd` (the same flow as a working Mermaid `flowchart` someone can paste into any docs site).

**Challenge.** Whiteboard sketches die in someone's notebook. AI vision turns a 2-minute paper drawing into a diagram that lives in docs and version-controls cleanly. The point is not "draw a nice diagram"; it is "see that a phone photo is now a valid input modality."

**Input.** A paper-and-pen sketch of the manager's flow ("morning routine → see anomaly → ask assistant → act → log outcome"). Six to eight nodes maximum. Fallback: `../../resources/reference-case-artefacts/a/image/store-manager-flow.png`.

**Steps.**
1. Draw the flow on paper. Six to eight boxes, arrows. Use real words, not codenames.
2. Take a phone photo. Crop. Upload to tldraw Make Real or paste into a Claude/ChatGPT chat with vision.
3. Prompt:
   ```
   Convert this hand-drawn flowchart into a Mermaid `flowchart LR` diagram. Preserve every node label exactly as written. Where the arrow is dashed in the sketch, use Mermaid's dotted arrow `-.->`. If two nodes overlap in the sketch, ask me before merging them.
   ```
4. Paste the returned Mermaid into [Mermaid Live](https://mermaid.live). Verify it renders. Save as `03-flow.mmd`.
5. Save the original photo as `03-flow-sketch.png` — both files are kept; the photo is the audit trail.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Read this sketch and give me (a) Mermaid for the flow, (b) a 3-line description of what the user is doing at each step, (c) the one step most likely to break.`

**Additional ask.** The output is two file types (PNG plus MMD), not one. A kata is allowed to produce more than `.md`.

**Watch: failure modes I've actually seen.**
- Vision model hallucinates a node not in the sketch → require "preserve every node label exactly as written"; reject the output if a label appears you did not draw.
- Sketch photo is dark or glary → take it again, daylight on a flat surface. Vision models are not magic on bad inputs.
- Mermaid will not render because the model emitted curly quotes → search-and-replace to ASCII.

**Outcome.** You can turn a paper sketch into a clean, version-controlled diagram in under 15 minutes — image input is a first-class kata mechanic.

**Links.**
- [tldraw Make Real](https://makereal.tldraw.com)
- [Mermaid Live](https://mermaid.live)
- [Excalidraw](https://excalidraw.com)

---

##### Kata K 0.W.A.4 — Generate a clickable prototype from the spec (super-power-moment kata)

```yaml
kata_id: 0.W.A.4
consumes_from: 0.W.A.2, 0.W.A.3
dependency_fallback: ../../resources/reference-case-artefacts/a/text/prototype-spec.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners (cross-role)
**Micro-skill:** Producing a deployed clickable prototype from a written spec plus a flow diagram, by prompting a code-generation product (not by writing code).

**Tools, cost, and access**
- Primary tool: [Lovable](https://lovable.dev) (free tier 5 prompts/day).
- Alternatives: [v0.dev](https://v0.dev) (Vercel, free tier), [Bolt.new](https://bolt.new) (StackBlitz, free tier), [Google AI Studio app builder](https://aistudio.google.com), Claude Artifacts (free).
- If you have none of the above: drop into Claude/ChatGPT and ask for the same prototype as a single-file HTML. Open it locally. You lose the deployed URL but keep the rest.

**Goal.** A live URL to a deployed prototype saved as `04-prototype-url.txt`, plus a README at `04-prototype-readme.md` that states (a) what works, (b) what is faked, (c) what is stubbed with mock data.

**Challenge.** Non-engineers used to wait three sprints to see a feature mock. Now a 15-minute kata produces something the stakeholder can click. This is the super-power moment the series owes the cross-role learner — the first time a non-engineer reader sees a deployed prototype come out of their own prompt.

**Input.** Your `02-market-dossier.md` (for the differentiator), `03-flow.mmd` (for the screens), and `01-transcript.md` (for the language to use in UI labels). Fallback: `../../resources/reference-case-artefacts/a/text/prototype-spec.md`.

**Steps.**
1. Open Lovable. Paste this opening prompt, filling the `{{...}}` from your prior artefacts:
   ```
   Build a single-page React + Tailwind prototype for an in-store assistant used by a Meridian Retail store manager.
   - Three screens, navigation by tabs at the top.
   - Screen 1: "Today's anomaly" — a card showing yesterday vs forecast, one chart, one "ask why" button.
   - Screen 2: "Ask why" — a chat surface; pre-seed two example answers (mock, do not call any real API).
   - Screen 3: "Log outcome" — a 3-field form: action taken, result expected, follow-up date.
   - Style: clean, retail-friendly. Use the user-facing wording from this transcript: {{PASTE 3 SHORT QUOTES FROM 01-transcript.md}}.
   - No backend. Mock all data. Make it look real.
   ```
2. Let Lovable build (2–4 min). Click around. Use the in-product editor to fix one obvious issue (wrong label, wrong colour) — one edit only, the time cap is real.
3. Click Publish. Copy the URL into `04-prototype-url.txt`.
4. Open a fresh AI chat. Paste the URL and your three artefact files. Ask:
   ```
   Read the prototype at this URL and the three attached artefacts. Write a 10-line README covering: what works, what is faked, what is stubbed with mock data, and the one thing a real engineer should rebuild first.
   ```
5. Save the README to `04-prototype-readme.md`.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Build the prototype above but as a mobile-first PWA. Same three screens.`

**Additional ask.** State the mock-data boundary in the README explicitly. A super-power-moment kata that lets the stakeholder believe the data is real is worse than no prototype at all.

**Watch: failure modes I've actually seen.**
- Lovable returns a generic dashboard, not your flow → your prompt did not anchor in the transcript quotes. Paste the quotes verbatim, do not summarise them.
- The prototype calls real APIs and breaks → say "no backend, mock all data" in the prompt. Lovable defaults to building stubs.
- Free tier hits its daily cap mid-build → switch to v0.dev or Bolt.new with the same prompt. Prompt portability is the point.

**Outcome.** You can produce a deployed clickable prototype from a written spec in 15 minutes — without writing code yourself. The exec demo gate has moved.

**Links.**
- [Lovable](https://lovable.dev)
- [v0](https://v0.dev)
- [Bolt.new](https://bolt.new)
- [Google AI Studio](https://aistudio.google.com)

---

##### Kata K 0.W.A.5 — Run a competitor pre-mortem with an agentic browser

```yaml
kata_id: 0.W.A.5
consumes_from: 0.W.A.2, 0.W.A.4
dependency_fallback: ../../resources/reference-case-artefacts/a/text/competitors.md
```

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** all learners (cross-role)
**Micro-skill:** Driving an agentic browser to visit named competitor products, capture evidence, and produce a ranked risks document for your prototype.

**Tools, cost, and access**
- Primary tool: [Perplexity Comet](https://perplexity.ai/comet) (free beta).
- Alternatives: [OpenAI Operator](https://operator.chatgpt.com) (Pro $200/mo), [Claude Computer Use](https://docs.anthropic.com/en/docs/build-with-claude/computer-use) (API, ~$0.30 per 5-min run), Edge Copilot Mode (free), [Browser Use](https://github.com/browser-use/browser-use) (open source).
- If you have none of the above: do this manually in 15 minutes — open 5 tabs, screenshot each, paste into Claude/ChatGPT vision. You lose the autonomy demo but keep the artefact.

**Goal.** `05-risks.md` with five ranked risks for your prototype, each backed by a screenshot or short recording from a real competitor product, saved under `artefacts/030-series-a/05-evidence/`.

**Challenge.** A pre-mortem in the same chat that built the prototype rubber-stamps it (`katas.md` §3.4 + anti-pattern §11.8). Sending an agentic browser to actually use competitor products and bring back evidence is structurally adversarial — you cannot gaslight a screenshot.

**Input.** The five competitor names from your `02-market-dossier.md` and the prototype URL from `04-prototype-url.txt`. Fallback: `../../resources/reference-case-artefacts/a/text/competitors.md`.

**Steps.**
1. Open a fresh session (§3.4). Launch Comet. No prior chat context.
2. Give it this task:
   ```
   Visit each of these 5 product pages and their public demos and docs: {{LIST FROM 02-market-dossier.md}}.
   For each, capture: (a) one screenshot of the most differentiating screen, (b) the price tier they advertise if any, (c) one stated capability my prototype at {{PROTOTYPE_URL}} does not have.
   Then return: a ranked list of the 5 biggest risks to my prototype, each tied to a specific competitor screenshot.
   Save all screenshots to a folder I can download.
   ```
3. Watch the browser drive. Intervene only if it gets stuck (CAPTCHA, login wall). If a site blocks the agent, note that as a risk: "we cannot do competitive evidence collection automatically against X — we will be slower than them."
4. Download the screenshots into `05-evidence/` and rename them `01-vendorX.png` etc.
5. Paste the agent's ranked-risk list into `05-risks.md`. Link each risk to the matching evidence file with `[evidence](./05-evidence/01-vendorX.png)`.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed prompt above.
- Tab B: `Compare my prototype to these 5 products. For each, produce a "we lose because" sentence backed by a specific screenshot you took. Save the screenshots.`

**Additional ask.** Fresh session. Same-session adversarial review is anti-pattern §11.8; the whole point of using an agentic browser is to bring back external evidence the prototype's author has not seen.

**Watch: failure modes I've actually seen.**
- Agent hits a login wall and stops → name it as a finding. "Vendor X requires sales-led demo to evaluate" is a real competitive insight.
- Agent fabricates screenshots or product names → require the screenshot file to exist on disk; if you cannot open the PNG, the finding is invalid.
- Comet free tier rate-limits mid-run → fall back to manual screenshots in 5 tabs. The artefact is the same.
- Agent burns the whole 15 minutes on one competitor → give it a per-site time cap in the prompt ("≤2 minutes per site, move on if blocked").

**Outcome.** You can run a competitor scan with browser-grounded evidence in 15 minutes, producing a risks document that is defensible because every claim is screenshot-linked.

**Links.**
- [Perplexity Comet](https://perplexity.ai/comet)
- [OpenAI Operator](https://operator.chatgpt.com)
- [Claude Computer Use](https://docs.anthropic.com/en/docs/build-with-claude/computer-use)
- [Browser Use](https://github.com/browser-use/browser-use)

---

##### Kata K 0.W.A.6 — Brief the exec team with a 3-minute AI-generated podcast

```yaml
kata_id: 0.W.A.6
consumes_from: 0.W.A.1, 0.W.A.2, 0.W.A.3, 0.W.A.4, 0.W.A.5
dependency_fallback: ../../resources/reference-case-artefacts/a/text/discovery-pack-index.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners (cross-role)
**Micro-skill:** Turning a folder of mixed-format artefacts into a 3-minute audio briefing plus a one-page executive scan, with no human voice recording.

**Tools, cost, and access**
- Primary tool: [Google NotebookLM](https://notebooklm.google) (free, requires Google account).
- Alternatives: [ElevenLabs Eleven V3](https://elevenlabs.io) (free tier 10k chars/mo), Wondercraft (paid), ChatGPT + macOS Say + ffmpeg (free, lower quality).
- If you don't have access to NotebookLM in your region: write a 400-word script in Claude/ChatGPT, paste into ElevenLabs free tier, download MP3.

**Goal.** Two files: `06-briefing.mp3` (a 3-minute audio briefing) and `06-exec-1pager.md` (a scannable one-page text version with the same content).

**Challenge.** Exec teams do not read six-folder deliverables. They listen on the commute or read a one-pager. Producing both formats from the same source in 15 minutes is the close-out muscle the discovery sprint needs.

**Input.** Everything in `artefacts/030-series-a/01–05`. Fallback: the sample pack index at `../../resources/reference-case-artefacts/a/text/discovery-pack-index.md`.

**Steps.**
1. Open NotebookLM. Create a new notebook called "Meridian store-manager assistant — discovery".
2. Add all six artefacts as sources: transcript, dossier, Mermaid file (as text), prototype URL, risks doc, evidence screenshots. NotebookLM accepts mixed formats.
3. Click Generate Audio Overview. Customise prompt:
   ```
   3-minute briefing for a retail exec who has never seen this. Cover, in this order: the pain, the proposed feature, the prototype URL, the top 2 risks with named competitors, the one decision we need from them. Speak plainly, no marketing voice.
   ```
4. Wait 2–4 min. Download MP3 to `06-briefing.mp3`. Listen once at 1.5× — if it lies, regenerate with a tighter prompt.
5. In a fresh chat (any model), paste the same source list and ask:
   ```
   Produce a 1-page executive scan with the same content as a 3-minute briefing on this material. Use a "Pain / Feature / Prototype / Risks / Decision needed" structure. ≤400 words. End with one line naming the decision and the deadline.
   ```
6. Save as `06-exec-1pager.md`.

**Example prompts (pick one, then make it yours).**
- Tab A: see the boxed customise prompt above.
- Tab B: `Generate a 2-minute Audio Overview, single host (not dialogue), aimed at our CFO. Lead with the cost question.`

**Additional ask.** The two outputs must say the same thing in the same order. If the audio mentions a competitor the 1-pager does not, one of them is lying. Reconcile before finishing.

**Watch: failure modes I've actually seen.**
- NotebookLM hosts get chatty and the 3-minute brief turns into a 9-minute show → use the customise prompt to cap length and tone; do not accept the default "two hosts discussing it".
- ElevenLabs voice mispronounces the product name → spell it phonetically in the script ("Mer-ID-i-an").
- Audio mentions a number not in the sources → NotebookLM hallucinated. Regenerate with `do not state any number that is not in the source documents`.

**Outcome.** You can turn a folder of mixed-format discovery artefacts into a 3-minute audio briefing plus a 400-word one-pager in 15 minutes, ready to send to an exec who will never open the rest of the folder.

**Links.**
- [Google NotebookLM](https://notebooklm.google)
- [ElevenLabs](https://elevenlabs.io)

---

## After the series

The six files under `artefacts/030-series-a/` are the input to whichever role module the learner enters next. The Consulting (100), PROD/BA (200), Design (300), and Architecture (400) Wide series in particular pick up directly from one or more of these artefacts. See the carry-forward chain in [`repo-conventions.md`](../../.claude/skills/curriculum-format/references/repo-conventions.md).
