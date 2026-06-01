# Internal Mini-Script — Framing AI Design to the Team

> A 5-minute script for the Sprint 1 kickoff (or the first refinement after AI scope is locked) to align the engagement team — BA, dev, PM, QA — on how the AI design approach works. Use **once per project**; after that, the team operates from a shared baseline.
>
> Adapt the language to your audience. The script is the structure, not the verbatim.

---

## Audience

- Project Manager (PM)
- Business Analyst (BA)
- Engineering Lead (Dev)
- QA Lead
- Account / delivery stakeholder if available

## When to Run It

- **Sprint 1 kickoff** when AI scope is confirmed.
- **First refinement after AI features are scoped**, if Sprint 1 kickoff was AI-light.
- **Re-run** after a major scope shift (e.g., classic project pivots to AI-Native).

## Setup

- 5 minutes alone; don't bury inside an hour-long meeting.
- One slide or one Confluence page on screen — the [alignment table](../../03_Learning_Materials/ai-skills-alignment-with-levelup-skill-matrix.md) (16 same-job pairs) is the strongest visual.
- Bring a printed or open [glossary.md](../../glossary.md) for follow-up questions.

---

## The Script

### 0:00 — Opening (30 seconds)

> "Quick framing before we dive in. AI is part of this engagement and it shapes how we design, build, and test. I want to set the baseline so we operate from the same playbook — five minutes."

### 0:30 — The "same job" anchor (1 minute)

> "First thing: designers aren't learning a new profession. We're evolving existing UX, classic Conversational UX, Information Architecture, handoff, evaluation. There's a direct one-to-one mapping between what we already do and what AI design adds. *[Point at the alignment table.]* Sixteen pairs. Same job, evolved for AI products. So when the AI scope feels overwhelming, the answer is usually — we already have the skill, it's an evolution, not a leap."

### 1:30 — What we're doing differently (1.5 minutes)

> "Three things we'll do that look different from classic projects:
>
> **One — explicit risk mapping in week 1.** AI fails differently: hallucination, bias, confidence drift. We map the risks for our feature in week 1 and design the UX to handle them — disclosure labels, fallback states, refusal patterns, human escalation. The risk map lives in the project space; it's not a one-time exercise.
>
> **Two — structured handoff.** Where the dev team uses AI coding tools — Cursor, Copilot, Claude Code — we write machine-readable specs alongside Figma. Less ambiguity, less rework. If your team isn't on AI coding tools, the SPEC.md format is still useful as structured handoff.
>
> **Three — AI-specific testing.** QA won't be testing pass/fail. We'll test boundary behavior, edge cases, bias, disclosure compliance. Practitioner can pair with QA to set up the test plan."

### 3:00 — What we're NOT doing (45 seconds)

> "Three things we're explicitly not doing:
>
> - We're not letting AI ship UI directly. AI accelerates the design process; production quality still goes through human judgment.
> - We're not skipping disclosure. Every AI-generated output gets a label or pattern that tells the user what's AI and what isn't. That's a regulatory baseline, not a design choice.
> - We're not pretending the model is deterministic. Edge cases, surprises, drift — we design for them up front."

### 3:45 — How the team plugs in (1 minute)

> "Each of you has a role:
>
> - **PM** — keep the risk map visible at sprint planning. Anything that breaks AI behavior is a sprint priority, not a 'we'll get to it.'
> - **BA** — we'll co-write AI acceptance criteria for the first 2–3 stories. After that, you'll have the pattern. CodeMie has a BA assistant that helps too.
> - **Dev** — when the SPEC.md lands, give feedback on what's missing. We iterate on the spec format until it works for your tooling.
> - **QA** — we'll set up the AI test plan together. Boundary behavior, edge cases, disclosure compliance. Different from your usual flow; not harder.
> - **Everyone** — if you don't understand a term I use, ask. There's a one-page glossary in the project space. AI vocabulary is the smallest barrier in this engagement; let's clear it fast."

### 4:45 — Closing (15 seconds)

> "Questions now or later — I'm available. Let's keep moving."

---

## Coaching Notes for the Designer Delivering This

- **Don't over-rehearse.** This is a working conversation, not a presentation. Sound like a colleague setting expectations, not a vendor pitching.
- **Use the team's vocabulary.** If the dev lead says "spike," use "spike." If the PM says "story points," use those. The point is to anchor in their world, not import yours.
- **Make eye contact during "what we're NOT doing."** This is the part skeptics need to hear. It's also where you're earning their trust.
- **Don't oversell the matrix.** It's a tool, not a religion. If someone challenges, defer to the artifact ("here's the risk map; let's pressure-test it") rather than defending the framework.
- **Plant the next conversation.** "Let's revisit this after Sprint 1 in retro and adjust the playbook for our team." Signal that the script is a starting point, not a permanent imposition.

---

## What Happens After This Script

- **Sprint 1 starts** with team aligned on what AI design means in practice.
- **First refinement after kickoff** — co-write 2-3 acceptance criteria with BA, surface ambiguity early.
- **Mid-sprint check-in** — review the risk map; confirm nothing has drifted.
- **Sprint demo** — heuristic evaluation pass before sign-off becomes routine.

After 2–3 sprints, the script doesn't need to be re-run. The team operates from shared vocabulary and patterns.

---

## When to Adapt the Script

- **Classic project (no AI in product):** Skip the script entirely. Use [playbook-for-classic-and-regulated-projects.md](../../04_Playbooks/playbook-for-classic-and-regulated-projects.md) to set context one-to-one with PM and dev lead. The team doesn't need the broader framing.
- **AI-skeptical team / client:** Lead with "same-job" anchor more heavily. Show the alignment table early; the skeptics need to see continuity with what they already trust.
- **Highly mature AI team (already 3+ AI features shipped):** The script can be 90 seconds. Skip the "what we're doing differently" — they know. Focus on the team-specific risk map and the test plan.

---

## Related Documents

- [objection-map.md](objection-map.md) — for the follow-up questions you'll get
- [first-week-on-ai-project.md](../../04_Playbooks/first-week-on-ai-project.md) — Day 1–5 context this script lands inside
- [ai-project-discovery-questions.md](../../04_Playbooks/ai-project-discovery-questions.md) — the conversation that informs the script content
- [ai-skills-alignment-with-levelup-skill-matrix.md](../../03_Learning_Materials/ai-skills-alignment-with-levelup-skill-matrix.md) — the alignment table to show on screen
- [glossary.md](../../glossary.md) — for the BA / PM follow-up
