---
type: module-summary
module: 1000-management
track: deep
prerequisites: [10, 20, 100, 200, 300, 400, 500, 600, 700, 800, 900]
time_minutes: 105
last_reviewed: 2026-06-15
---

## What this Deep track is about

You signed the proposal's AI-native delivery section in the Wide path — target maturity per phase, adoption metrics with denominators, [AI costs](../000-glossary.md#ai-costs) named as a delivery metric. This Deep track is where you make it real. The gap between an L1 team that "uses AI" and an L3 team that runs as an [AI Factory](../000-glossary.md#ai-factory) is not tools — it's *how* adoption is run: either as a measured workstream with owners, gates, and evidence, or as a slide everyone agrees with and no one is accountable for. Wide taught you to *recognise* a well-run delivery system; Deep is for the Delivery Manager / Project Manager specialist who *runs* the adoption programme behind it. You don't need to be technical — you already manage owners, cadences, risks, and commitments, and this is that same craft applied to how a team uses AI. The deliverable is concrete: a 90-day adoption plan, plus the operating model, asset governance, telemetry, and Champion network underneath it.

## What you'll learn

- Baseline a team's maturity by scoring L1–L3 across the six SDLC phases with a concrete evidence statement per score, forcing at least one honest L1 and naming the two weakest phases as first targets.
- Design a per-phase operating model naming the ritual, cadence, AI checkpoint, and a single accountable owner — rendered as a visual.
- Write an asset-governance policy with ownership, a review cadence, and a deprecation kill-switch for Skills, prompts, rule files, and playbooks.
- Define quality and risk gates per phase, each naming a numeric threshold, an enforcement mechanism (CI / review / signoff), an escalation path, and IP/data-leakage rules.
- Specify adoption and outcome telemetry per phase — each metric with a denominator, a collection method, a reviewer, and a cadence.
- Build a [Champion](../000-glossary.md#ai-champion) network with identification criteria, a demo-and-collect cadence, and budgeted protected time.
- Sequence a tool rollout (pilot → expand → standardise) with an exit gate per stage, and onboard new joiners onto the operating model, asset library, and gate set with a maintained artefact.
- Assemble a 90-day adoption plan with target maturity per phase, a falsifiable evidence statement per target, a review cadence with 30/60/90 milestones, and an exec readout.

## Key concepts & vocabulary

| Term | One-line meaning |
| --- | --- |
| Adoption programme as workstream | Run adoption like the project — a measured baseline, a named owner per gate, evidence per target — not a comms campaign. |
| Maturity baseline | An L1–L3 score across six SDLC phases (intake, plan, build, validate, handoff, learn), each requiring a concrete evidence statement; a phase using no AI is L0. |
| Maturity profile | Maturity is a profile across dimensions scored at team level, not a single number — a team can be augmented on build and assisted on handoff the same week. |
| Operating model | Per phase: ritual + cadence + AI checkpoint + one accountable owner — the spine every governance, telemetry, and Champion decision depends on. |
| AI checkpoint | The named point where an agent or AI step participates in a phase, and the gate it must pass. |
| Asset governance | Owner + review cadence + a deprecation policy (the kill-switch) for reusable assets; skipping the third leaves stale clutter the next agent treats as truth. |
| Eval gate | A release gated on an automated quality test of AI output (from the PROD/BA eval pack and QA harness); the DM/PM owns the go/no-go, not the eval. |
| Enforcement mechanism | What makes a gate real — CI, human review, or signoff; a gate with no mechanism is a hope, not a gate. |
| Adoption vs outcome metric | Adoption answers "is the team using AI?" (needs a denominator); outcome answers "is it paying off?" (needs a baseline). |
| Denominator | What a percentage is computed *of* (sessions, PRs, stories); an adoption % with no denominator is a vanity metric. |
| [AI costs](../000-glossary.md#ai-costs) | Read off the Module 800 gateway logs at team/feature/model granularity — the Economics lever as a live metric. |
| [Champion](../000-glossary.md#ai-champion) network | One funded champion per core role, with budgeted protected time and a demo-and-collect cadence — an investment line, not a title. |
| Tool rollout | Pilot → expand → standardise, each with an exit gate and a named operational owner; the alternative is the announce-and-hope rollout stuck at 12% usage. |
| Falsifiable evidence statement | A 90-day target a reviewer could check and prove wrong, e.g. "build reaches L3 when ≥X% of PRs carry an AI-assisted review and the rule file was reviewed in the last 30 days." |
| [AI Factory](../000-glossary.md#ai-factory) | A team whose reusable context, prompts, playbooks, and agent instructions live under version control, reviewed on a cadence and deprecated on a policy. |

## Core claims

1. An adoption programme is a delivery workstream, not a campaign — at L3 you run it the way you run the project: a measured baseline, a named owner per gate, evidence per target, and a maturity number that moves only when a version-controlled artefact proves it.
2. A maturity baseline is only as honest as its weakest phase — force at least one evidenced L1, or the baseline is optimism, not measurement.
3. Every SDLC phase needs one named accountable owner per AI checkpoint; "the team owns it" means no one does, and the gate silently lapses under pressure.
4. Reusable assets pay off only with a review cadence *and* a deprecation policy — most teams ship the first two and skip the kill-switch, so Reusability stalls at L2.
5. A gate is real only when it names its enforcement mechanism, and a metric is scorable only when it names its denominator — a wishlist gate stops nothing, and an adoption % with no base can be gamed.
6. A maturity gain survives team change only if the rollout that reached it has an exit gate and every new joiner is onboarded onto the operating model, assets, and gates — adoption that lives only in current heads is lost the moment the team changes.
7. A Champion network without budgeted protected time is a volunteer roster that falls apart on the first busy sprint; fund the percentage.
