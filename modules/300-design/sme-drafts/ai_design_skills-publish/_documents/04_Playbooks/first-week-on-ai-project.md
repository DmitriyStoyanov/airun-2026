# First Week on an AI Project — Practitioner Playbook

> A **5-day delivery playbook** for an AI Practitioner stepping onto a new AI-touched project. Not a training plan — this assumes the designer is already AI-Ready (and ideally Practitioner-confirmed) and is about to start producing project-level artifacts from Day 1.
>
> If the designer is still developing AI-Ready competency, send them through the [4-week training plan](../03_Learning_Materials/ai-ready-4-week-training-plan.md) first.
>
> **Outcome of the first week:** the designer has scoped the project, mapped team capability, set up tools, audited initial risk, and aligned the team on a delivery plan.

---

## When to Use This Playbook

- A Practitioner-level designer is **assigned to a new AI project** (Discovery, New Features, or Modernization)
- The designer needs to **make confident decisions and produce real artifacts** within the first week, not learn from scratch
- The team partly knows or doesn't know AI design vocabulary — the designer needs to **set the working baseline** for everyone

If two or more of these are not true, this playbook is the wrong document. Use the [training plan](../03_Learning_Materials/ai-ready-4-week-training-plan.md) or the [discovery questions template](ai-project-discovery-questions.md) standalone.

---

## Day 1 — Project Discovery

**Goal:** understand what kind of AI project this is, what the AI footprint is, and what the regulatory / data / team context looks like.

### Activities (4–6 hours)

1. **Read all available project material.** Brief, RFP responses, statement of work, existing design files, current product. Skim, not deep — first pass.
2. **Run the AI discovery probe** with the PM, BA, and engineering lead. Use the [ai-project-discovery-questions.md](ai-project-discovery-questions.md) — 10–15 questions covering: AI presence in product, LLM provider, data flow / PII, regulatory scope, confidence thresholds, existing tooling, dev team AI maturity.
3. **Classify the project type** — Discovery / New Features / Modernization (see [the SDLC quick view in the training plan](../03_Learning_Materials/ai-ready-4-week-training-plan.md#sdlc-quick-view)).
4. **Classify the AI footprint** — AI in product? AI in design process only? Constrained mode (regulated client, no AI exposure to user)? If constrained, consult the [playbook-for-classic-and-regulated-projects.md](playbook-for-classic-and-regulated-projects.md).
5. **Identify the regulatory baseline** — does this engagement touch EU AI Act? GDPR-protected data? FTC-relevant US market? Note for Day 4 risk audit.

### Deliverable end of Day 1

A **1-page Day 1 brief** in the project working space (Confluence / CodeMie / shared Figma). Sections:

- Project type + AI footprint summary
- Discovery probe answers (or "Open" if not yet answered)
- Regulatory baseline note
- Top 3 unknowns to resolve by end of week

---

## Day 2 — Team Mapping

**Goal:** know exactly who is on the team, who can own what, and where the gaps are.

### Activities (3–4 hours)

1. **Confirm team roster.** Designer roles, BA, PM, engineering lead, QA. Names and seniorities.
2. **Map each designer to their AI profile** using hr-level-to-ai-profile.md:
   - Who is AI-Ready (mandatory baseline)?
   - Who is Practitioner candidate (working on real AI sub-skills)?
   - Who is AI-Ready but unfamiliar with this project type (needs supplemental ramp)?
3. **Identify scope per designer.** Practitioner owns AI feature scope (intent mapping, behavioral prototyping, audit, evaluation). AI-Ready designers cover supporting screens, classic UX, risk recognition.
4. **Spot the gaps.**
   - Is anyone owning conversational design? If chatbot project, this is critical. (Check Skill 5 sub-skills 5-1, 5-2, 5-3, 5-4, 5-5 — all should have an owner.)
   - Is there a clear Skill 4 (handoff) owner for dev integration?
   - Is the BA familiar with AI requirements language? If not, plan extra context-setting.

### Deliverable end of Day 2

A **team-to-skill matrix** added to the project working space. Columns: designer name, HR grade, AI profile, Skill 1–9 sub-skills owned this engagement, gaps flagged.

---

## Day 3 — Tool Setup

**Goal:** the team has access to the tools they'll use and knows how to use them on this project.

### Activities (3–5 hours)

1. **Cross-reference tool needs.** Use [ai-toolset-by-designer-profile.md](ai-toolset-by-designer-profile.md) — Tool Choice by Project Type section — to identify which tools this engagement requires.
2. **Provision access.** Figma AI / Figma Make (per project workspace); Midjourney / Firefly for image work; Lovable / Builder.io for behavioral prototyping; Cursor / VS Code / Claude Code for the dev team to consume specs; Voiceflow if conversational; CodeMie for BA integration and research synthesis.
3. **Confirm the dev team's AI coding stack.** If they're on Cursor, you write specs Cursor can consume. If GitHub Copilot through VS Code — same approach, different conventions. Ask the engineering lead what their conventions are.
4. **Set up the project's spec file structure.** Decide where `SPEC.md`-style docs live (CodeMie / GitHub / Confluence). Set up at least one component-level SPEC.md as the team template.
5. **Test one round-trip.** Generate one piece of UI with Figma Make or Midjourney. Pass it through a quick audit (yes/no on hallucination, brand fit, accessibility). Document the audit pattern for the team.

### Deliverable end of Day 3

A **tool readiness checklist** confirming access for each designer + a SPEC.md template anchored to the project's first component handoff.

---

## Day 4 — Risk + Disclosure Baseline Audit

**Goal:** establish the AI risk and disclosure baseline for the project before delivery starts. This is the most important Day in the playbook.

### Activities (4–6 hours)

1. **Run an algorithmic risk map** (anchor: [6-2 AI Risk & Compliance Audit](../../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md)). For each AI decision point in the planned product:
   - What type of AI is involved (generative / predictive / rule-based)?
   - What can go wrong (hallucination / bias / privacy leakage / confidence drift)?
   - Who is affected and how badly?
   - What UX mitigation is needed?
2. **Map the regulatory baseline** (anchor: [6-1 AI Trust UI Patterns](../../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md), [glossary.md § Regulatory References](../glossary.md#regulatory-references-one-liners)).
   - EU AI Act applicability (high-risk category? Article 50 disclosure requirements?).
   - GDPR considerations (Article 22 automated decision-making, data minimization).
   - FTC if US market — honest representation, no AI-washing.
3. **Run the AI-Ready compliance pass for the team** using [ai-ready-self-assessment.md](../03_Learning_Materials/ai-ready-self-assessment.md). Confirm all designers are AI-Ready before they touch the AI scope. If any designer is Gap, decide: do they ramp through training plan in parallel? Or do they work on non-AI scope?
4. **Document the AI baseline.** A 1–2 page document covering: AI components in scope, risk map, regulatory baseline, disclosure patterns to apply, escalation path when AI behaves unexpectedly.

### Deliverable end of Day 4

The **AI Baseline document** shared with the team, PM, BA, and the engineering lead. This becomes the project's reference for AI design decisions.

---

## Day 5 — Artifact Plan & Team Kickoff

**Goal:** the team starts Sprint 1 with a clear deliverable plan and a shared vocabulary.

### Activities (4–5 hours)

1. **Plan the artifact trail** for the first sprint:
   - Intent map (if conversational scope) — owner: Practitioner
   - Behavioral prototype (Lovable / Figma Make) — owner: Practitioner + 1 AI-Ready support
   - SPEC.md for first handoff — owner: Practitioner + dev partner
   - Disclosure UI patterns set — owner: Practitioner + AI-Ready (apply existing patterns)
   - Heuristic evaluation checklist — owner: Practitioner (prepare for Sprint 2 use)
2. **Schedule team kickoff** (60 min):
   - 10 min: project type, AI footprint, regulatory baseline
   - 15 min: team-to-skill matrix, who owns what
   - 15 min: AI risk + disclosure baseline
   - 10 min: tool stack confirmed, links shared
   - 10 min: Sprint 1 artifact plan and owners
3. **Schedule the recurring rhythm:**
   - Weekly AI design review (Practitioner-led, 30 min)
   - Mid-sprint AI risk check-in (15 min)
   - Sprint demo includes AI feature audit (heuristic evaluation pass before sign-off)
4. **Document the "We Will / We Won't" list** for the project. What AI capabilities are in scope, what are Future Roadmap, what need a Tier 2 partner. Anchor it to [the alignment table](../03_Learning_Materials/ai-skills-alignment-with-levelup-skill-matrix.md) for the client conversation.

### Deliverable end of Day 5

A **Sprint 1 plan + team kickoff deck** committed to the project working space. The team enters Sprint 1 fully oriented.

---

## End-of-Week Checklist

Use this checklist on Friday afternoon to confirm the playbook ran cleanly:

- [ ] **Day 1 brief** — project type, AI footprint, regulatory baseline, top 3 unknowns
- [ ] **Team-to-skill matrix** — designer roster mapped to AI profiles and Skill 1–9 sub-skills owned
- [ ] **Tool readiness checklist** — access confirmed, SPEC.md template ready
- [ ] **AI Baseline document** — risk map, regulatory baseline, disclosure patterns, escalation path
- [ ] **Sprint 1 plan** — artifacts, owners, kickoff deck
- [ ] **We Will / We Won't list** — scope clarity for client and team

If any item is incomplete, document the blocker in the project log and resolve early in Sprint 1.

---

## Common First-Week Mistakes

1. **Skipping Day 4.** It feels less concrete than tool setup or team mapping. Skipping it means no risk baseline — and by Sprint 3 the team is debating disclosure patterns when they should be shipping.
2. **Tool overprovisioning.** Setting up access to every tool in the toolset matrix when the project needs three. Adds noise; reduces focus. Provision per project type.
3. **Skipping the AI-Ready compliance pass for the team.** A non-AI-Ready designer on an AI-touched team is a delivery risk. Confirm baseline competency Day 4. If anyone is Gap, plan accordingly.
4. **Treating CodeMie as optional context.** For BA and discovery work, CodeMie integration with Jira / Confluence is the EPAM advantage. Underusing it means doing in 3 days what could take 1.
5. **Not setting "We Won't" scope.** Without a clear "We Will / We Won't" list, the team is exposed to scope creep into Tier 2 territory the engagement isn't staffed for.

---

## After the First Week

- **Sprint 1 starts** with full team orientation. Practitioner leads AI feature design; AI-Ready designers contribute supporting work; Team Lead Designer (if assigned) gatekeeps quality and design system alignment.
- **AI Practitioner artifact trail** continues: intent maps, behavioral prototypes, machine-readable specs, audits, heuristic evaluation reports. Each is anchored to the relevant sub-skill (see [ai-profiles.md § AI Practitioner](../02_Profiles/ai-augmented-designer-profiles.md#2-ai-practitioner-key-designer)).
- **Project-level performance review** happens at sprint boundaries. Practitioner gathers artifact evidence; uses it for the next quarterly Practitioner-progress assessment.

---

## Related Documents

- [ai-project-discovery-questions.md](ai-project-discovery-questions.md) — questions for Day 1 probing
- [playbook-for-classic-and-regulated-projects.md](playbook-for-classic-and-regulated-projects.md) — if AI is restricted on this project
- [ai-toolset-by-designer-profile.md](ai-toolset-by-designer-profile.md) — tools per project type
- [ai-profiles.md](../02_Profiles/ai-augmented-designer-profiles.md) — Practitioner sub-skill expectations
- hr-level-to-ai-profile.md — designer team mapping
- [ai-skills-alignment-with-levelup-skill-matrix.md](../03_Learning_Materials/ai-skills-alignment-with-levelup-skill-matrix.md) — same-job anchors for stakeholder conversations
- [internal-selling-kit/](../05_Sales/Internal_Selling_Kit/) — selling the AI approach to BA / dev / PM
- [glossary.md](../glossary.md) — terminology
