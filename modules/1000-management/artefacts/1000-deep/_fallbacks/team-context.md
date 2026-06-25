---
team: ERP-modernization engagement (manufacturing scenario)
size: 14 people (blended on-shore + near-shore)
date: 2026-06-01
sample_for: K 10.D.1 — Maturity baseline (series-root fallback)
---

# Team context — ERP-modernization engagement (sample fallback)

Use this when you have no live team to baseline. It is the same 14-person blended team
on the manufacturing scenario carried from the Wide series Materials (Scenario 1).

**Engagement.** Replace a 14-year-old ERP-integration layer, build a customer self-service
portal, and stand up a sales-ops AI assistant for a €600M EU industrial-machinery manufacturer.
12-month fixed-price delivery on Azure, GDPR scope on the AI assistant.

**Team (14).** 1 delivery lead, 1 tech lead, 1 architect, 5 engineers (2 on-shore, 3 near-shore),
2 QA, 1 BA, 1 designer, 1 data engineer, 1 prompt/AI engineer.

**Current AI working practices (what the evidence shows).**
- **Intake / qualification** — opportunity reviews drafted by hand; no AI step. Evidence: no AI artefact in intake; triage notes in email threads.
- **Plan** — sprint planning AI-assisted for story drafting; ACs still hand-written. Evidence: ~40% of stories carry an AI-drafted first pass.
- **Build** — engineers use a coding agent daily; a shared rule-file repo exists and is reviewed. Evidence: `rules/` repo with 11 rule files, last reviewed 3 weeks ago.
- **Validate** — QA uses AI to draft test cases; no eval harness on the AI assistant feature yet. Evidence: AI-drafted test cases in the test repo; no golden set.
- **Handoff** — decisions still live in chat; no Decision Memory. Evidence: "why did we pick Azure Integration Services?" answerable only by asking the architect.
- **Learn** — retros happen but produce slides, not version-controlled artefacts. Evidence: retro decks in a shared drive, no `retro/` repo entries.

**Tooling baseline.** DIAL (allow-listed), CodeMie Claude for the coding agent, a shared prompt
folder (not yet in version control), Module 800 gateway logs available for AI-cost attribution.

**Known gaps the delivery lead has named.** Handoff has no Decision Memory; the retro output is
not durable; the AI-assistant feature has no eval gate before release.
