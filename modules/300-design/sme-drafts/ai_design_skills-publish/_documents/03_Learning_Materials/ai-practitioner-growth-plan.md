# AI Practitioner Growth Plan — 6 to 9 Months

> **For AI-Ready designers growing into AI Practitioner.** A phased, artifact-driven roadmap that covers what to build, in what order, with what mentor support. Anchored to the Practitioner profile in [`ai-profiles.md`](../02_Profiles/ai-augmented-designer-profiles.md), the self-check in [`ai-practitioner-self-assessment.md`](ai-practitioner-self-assessment.md), and Lens B (portfolio) of the [Assessment Framework](ai-skill-assessment-framework.md).
>
> **6 months = ideal pace** (designer fully on AI engagements with mentor available). **9 months = normal pace** (designer has classic-design work mixed in, mentor 50% available). **Longer is fine** if life events or staffing intervene — quality > calendar.

---

## When to use this plan

You're a fit for this growth plan when **all** of the following are true:

- You've completed [`ai-ready-self-assessment.md`](ai-ready-self-assessment.md) and your self-verdict is **AI-Ready** (5/5 Mandatory items "Yes") or **AI-Ready+**.
- Either: (a) you've run [`ai-practitioner-self-assessment.md`](ai-practitioner-self-assessment.md) Short Version and your self-verdict is **Partial** or **Not yet**, OR (b) you're newly AI-Ready and your RM / Lead Designer has discussed Practitioner as your next career step.
- You're currently assigned to an AI-touched engagement OR a rotation onto one is planned within the next 1–2 months. Without real AI work, this plan stalls — flag with RM and request staffing if needed.

If you're not yet AI-Ready, use [`ai-ready-4-week-training-plan.md`](ai-ready-4-week-training-plan.md) first.

---

## Progression at a glance

| Phase | Months | Focus | Outcome |
|---|---|---|---|
| **1. Spine foundation** | 1–2 | Build the 6 Mandatory Spine artifacts on real work | Spine 6/6 with evidence — qualifies for Practitioner promotion path |
| **2. Expected breadth** | 3–4 | Round out coverage across Skills 1, 2, 3, 5, 6, 7, 8, 9 at Applied | Expected ≥70% Yes — meets Practitioner profile bar |
| **3. Polish + Tier 2 basics** | 5–6 | Strengthen weak Spine; add 2–4 Optional Tier 2 basic artifacts | Portfolio ready for promotion conversation; Practitioner+ if Tier 2 basics strong |
| **4. Buffer / reassessment** | 7–9 | Fill remaining gaps; propose promotion when ready | Practitioner confirmation OR explicit gap-and-plan for next 6 months |

---

## Phase 1 — Spine Foundation (Months 1–2)

**Goal:** produce a real artifact (or strong draft) for each of the 6 Mandatory Spine sub-skills. Without these, you are not yet a Practitioner — no Optional or Expected sub-skill compensates a Spine gap.

The Spine is **artifact-shaped** — you don't read about it, you make it on a real project.

### Spine M1 — SPEC.md per AI feature *(anchor: [4-1 Agent-Ready Handoff](../../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md))*

- **Target artifact:** one production-grade `SPEC.md` for a real AI feature, consumed by your dev team (Cursor / Copilot / Claude Code users) without major rework.
- **First task:** on your current engagement, pick one AI feature in flight. Write a SPEC.md that includes: feature intent, state machine, error states, refusal triggers, HITL handoff points, confidence thresholds (if known), acceptance criteria.
- **Reading prep:** [`first-week-on-ai-project.md`](../04_Playbooks/first-week-on-ai-project.md) Day 3 § Spec File Structure; [`_documents/templates/`](../06_Design_Outcome_Templates/) when ready (Phase 1 step 6 deliverable).
- **Mentor check-in:** review the SPEC.md with a Practitioner+ mentor; specifically ask "would Cursor / Claude Code produce reasonable output from this without coming back to me?"

### Spine M2 — Intent inventory *(anchor: [5-1 Conversational Happy-Path Design](../../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md))*

- **Target artifact:** ≥40 distinct user intents derived from real source (support tickets, chat logs, search queries, user research transcripts).
- **First task:** if you're on a conversational / assistive feature engagement, derive intents from the BA's ticket corpus. Each intent needs: utterance examples, frequency band, business value rank, current handling state.
- **Mentor check-in:** mentor reviews the gaps — what intents are missing, where the categorization is fuzzy.
- **Substitution if no conversational work:** use search query logs from an analytics engagement, or product feedback corpus. The skill is *deriving structured intents from messy raw input* — the surface format (chat / search / feedback) is secondary.

### Spine M3 — Behavioral prototype *(anchor: [2-4 AI Behavioral Prototyping](../../_ready_to_levelup/sub-skills/2-4-ai-behavioral-prototyping.md))*

- **Target artifact:** one behavioral prototype in Lovable or Figma Make for an AI feature, validated by stakeholders (PM, BA, or client).
- **First task:** take an AI feature from your engagement and prototype its behavior — state transitions, error handling, refusal pathways, confidence feedback. Stakeholders should be able to click through and *understand the feature's logic*, not just the visuals.
- **Mentor check-in:** mentor critiques the state coverage — which corner cases are missing?

### Spine M4 — Algorithmic risk-and-bias review at Applied depth *(anchor: [6-2 AI Risk & Compliance Audit](../../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md))*

- **Target artifact:** a risk-and-bias review table for a real product, with columns: AI decision point × risk type (bias / hallucination / privacy / drift) × user group affected × severity (1-5) × proposed UX mitigation.
- **First task:** apply to the current engagement's most consequential AI feature. Identify ≥10 risk entries; assess severity; map at least 3 UX mitigations to severity-4+ items.
- **Mentor check-in:** mentor probes the affected-user-groups column ("did you consider users with X access need?") and the severity rationale.

### Spine M5 — AI UX heuristic evaluation scorecard *(anchor: [8-1 AI UX Evaluation Methods](../../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md))*

- **Target artifact:** a heuristic evaluation scorecard (Nielsen + Amershi or equivalent AI-specific heuristics) applied to a real AI feature, with findings + severity rubric.
- **First task:** evaluate your engagement's AI feature against ~15 heuristics. Score each (pass / partial / fail), document evidence, propose remediation for fails.
- **Mentor check-in:** mentor verifies the heuristics are AI-appropriate (not just classic Nielsen — must include Amershi's AI guidelines or equivalent).

### Spine M6 — AI service blueprint *(anchor: [9-1 AI Service Blueprinting](../../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md))*

- **Target artifact:** a current-state + target-state service blueprint for an AI-touched engagement, with AI components mapped (decision points, model boundaries, HITL touchpoints).
- **First task:** map the current customer journey for your engagement; identify where AI lives or could live; produce the target-state blueprint.
- **Mentor check-in:** mentor reviews the realism of AI placement (is the model actually capable of doing what the blueprint expects?).

### Phase 1 self-check (end of Month 2)

Re-run [`ai-practitioner-self-assessment.md`](ai-practitioner-self-assessment.md) **Mandatory Spine** section only. Target: 5–6/6 Yes with evidence. If 0–4/6, do not advance to Phase 2 yet — repeat Phase 1 work or flag staffing constraint with RM.

---

## Phase 2 — Expected Breadth (Months 3–4)

**Goal:** round out Expected sub-skills to ≥70% Yes. You are now picking artifacts that pair naturally with your current engagement; don't force-build artifacts your project doesn't need.

### Strategy — natural pairings

Most Expected sub-skills cluster into 3–4 work themes. Pick the themes that match your engagement:

| Work theme | Sub-skills naturally produced together | Suggested order |
|---|---|---|
| **Conversational AI feature delivery** | 5-1 (flow + intent + latency), 5-2 (error + refusal + HITL + ToC), 6-1 (Trust UI: disclosure / confidence) | One feature delivery cycle |
| **AI feature SPEC + handoff** | 4-1 SDD (deep), 4-2 AC, 2-5 (UI audit), 6-1 (Trust UI: provenance) | Per feature shipped |
| **Algorithmic UX + transparency** | 2-2 (explainability), 2-3 (adaptive design), 2-4 (predictive UX), 6-3 (Applied risk audit), 6-1 (Applied disclosure / explainability UI) | Per feature with prediction / recommendation |
| **Quality + evaluation** | 8-1 (usability + heuristic eval), 8-2 (edge cases + error impact), 8-3 (trust + over-reliance), 8-4 (synthetic persona), 7-1 (feedback UI) | Pre-launch sprint |
| **Service-level strategy** | 9-1 (blueprint), 9-3 (hybrid workflow), 9-4 (teaming), 9-5 (modernization) | Discovery + strategy phases |
| **Ethics + governance application** | 1-2 (AI Trust & Guardrail Design), 1-3 (Responsible AI Governance) | At feature design + at engagement kickoff |
| **Multimodal + content** | 3-2 (semantic risk), 5-5 (multimodal experience design) | Per multimodal feature |

### Pick your themes

- **If on a chatbot / assistant engagement:** themes 1 + 4 + 6 are guaranteed. Add 2 if it has prediction.
- **If on a recommendation / personalization engagement:** themes 3 + 4 + 5. Add 2 if conversational layer exists.
- **If on Discovery / strategy work:** themes 5 + 6 dominate. Themes 1–4 may not fire — note this and add other engagement experience later.
- **If on Modernization:** mostly themes 3, 4, 5. May lack conversational coverage — flag for Phase 3.

### Phase 2 self-check (end of Month 4)

Re-run self-assessment (full version). Target: Expected ≥17/24 Yes. If <14/24, you likely need engagement variety — flag with RM and consider a rotation.

### Mentor cadence shifts in Phase 2

- **Weekly 30-min check** continues — focus shifts from "how do I make X" to "is my X at Practitioner bar?"
- **Mid-phase artifact review** (end of Month 3) — mentor reviews 3 artifacts at quality bar; identifies any falling below bar.

---

## Phase 3 — Polish + Tier 2 Basics (Months 5–6)

**Goal:** strengthen any Spine items that are still Partial, and add 2–4 Optional Tier 2 basic artifacts toward AI Practitioner+ status.

### Polish weakest Spine items

Self-check at end of Phase 2 will flag which Spine items are still Partial. Allocate Month 5 to strengthening these. Common gaps to expect:

- **M1 SPEC.md** — first SPEC was thin; produce a second, deeper one on a different feature
- **M5 heuristic eval** — first scorecard used only classic Nielsen, missing AI-specific heuristics; redo with Amershi guidelines
- **M6 service blueprint** — first blueprint was current-state only, missing target-state with AI placement

### Add Tier 2 basics that match your engagement

Tier 2 basic sub-skills (2-6, 2-7, 3-3, 3-4, 4-3, 4-4) are bonus toward Practitioner+. Pick 2–4 that naturally surface on your engagement:

| Engagement context | Likely Tier 2 basics to add |
|---|---|
| Design system work with AI | 2-6 (AI variations via Figma Make) · 2-7 (Edit Distance baseline) |
| Heavy SPEC / dev handoff | 4-3 (token pipelines + MCP used) · 4-4 (agent design-to-code) |
| Content-heavy AI feature | 3-3 (AI information architecture for RAG) · 3-4 (project prompt library with versioning) |
| AI-augmented CI/CD on project | 4-4 (CI/CD + agent workflows participation) |

### Phase 3 self-check (end of Month 6)

Re-run full self-assessment. Target outcomes:
- **AI Practitioner — I'm here:** Spine 5–6/6 with evidence · Expected ≥17/24 — bring to next career conversation.
- **AI Practitioner+ — I'm here:** Spine 6/6 · Expected ≥21/24 · ≥4/8 Tier 2 basics — bring to next career conversation as a stronger case.
- **Almost there:** Spine 5/6 with 1 Partial · Expected 14–16/24 — go to Phase 4 buffer; target promotion at Month 9.

---

## Phase 4 — Buffer / Reassessment (Months 7–9)

**Goal:** close residual gaps, prepare promotion proposal, or reset growth plan if needed.

### If you're "AI Practitioner — I'm here" at Month 6

- Month 7: prepare promotion materials — portfolio map per Lens B, self-assessment document, evidence index.
- Month 7–8: propose promotion to your RM with portfolio. RM initiates formal evaluation per [`ai-skill-assessment-framework.md`](ai-skill-assessment-framework.md).
- Month 8–9: complete formal evaluation; address any feedback that surfaces.

### If you're "Almost there" at Month 6

- Month 7–8: focus narrowly on the 1–2 weak Spine items. Don't try to perfect Expected breadth simultaneously — Spine is the gate.
- Month 9: re-run self-assessment. If now at "AI Practitioner — I'm here", propose promotion.

### If the engagement is the blocker

If by Month 6 you can't reach Spine 5/6 because the engagement doesn't have the AI work you need — this is not a designer growth gap, it's a staffing gap. Flag with RM:

- Document the artifacts you've produced
- Document the artifacts you cannot produce on this engagement (and why)
- Request rotation onto an engagement that allows Spine completion
- This protects you from career stagnation due to staffing constraints

### Reset to a new 6-month plan (Month 9)

If Practitioner is not confirmed at Month 9, reset the plan with explicit changes:
- **What's working:** keep the working themes
- **What's blocked:** explicit staffing / mentor / engagement issues to resolve
- **Adjusted timeline:** 6 more months with clear milestone markers (Spine done by Month 12, etc.)

This is normal — most designers take 9–12 months for Practitioner. Some take 18. Quality and stability of evidence matter more than calendar speed.

---

## Mentor cadence (across all phases)

| Cadence | What happens | Who's involved |
|---|---|---|
| **Weekly 30-min** | Tactical check: what artifact this week, what's blocked, quick Q&A | You + Practitioner+ or Lead Designer mentor |
| **Monthly artifact review** | Mentor reviews newest artifact at quality bar; gives Confident / Partial / Gap signal | You + mentor |
| **End-of-phase self-assessment** | You run self-check; share results with mentor | You (self) + mentor walks through results |
| **Quarterly RM alignment** | RM checks growth trajectory against your career arc; updates PDP | You + RM (mentor optional but useful) |
| **Promotion proposal (Phase 4)** | Formal evaluation per assessment framework | You + RM + mentor as supporting voice |

### If a mentor isn't assigned

Real-world: not every team has a Practitioner+ mentor available. Substitutes (in priority order):

1. **Lead Designer on engagement** — even if their AI depth is mid-Practitioner, their gatekeeping perspective is valuable
2. **Practitioner peer on a different engagement** — exchange artifact reviews monthly
3. **AI Champion (corporate badge holder)** at the location — cross-role view, useful for breadth check
4. **Self-review with sub-skill cards** — each sub-skill has self-check questions in `_ready_to_levelup/sub-skills/`; less ideal but viable

Flag mentor absence with RM early; do not silently work without feedback for 6 months.

---

## Anti-patterns and self-care guardrails

### Anti-patterns to avoid

| Pattern | Why it's a problem | What to do instead |
|---|---|---|
| **Treating Spine items as sequential** (finish M1 before starting M2) | Real engagements produce multiple Spine artifacts in parallel | Pick what the engagement naturally produces first; sequence artifact polishing, not artifact starting |
| **Building artifacts for the plan, not for the project** | Synthetic artifacts don't pass Lens B quality bar — they read as exercise, not real work | Always anchor to current engagement; if engagement doesn't fit, change engagement (not artifact source) |
| **Mentor avoidance** (skipping check-ins because "nothing to show yet") | The whole growth path stalls invisibly | Show drafts, mistakes, and confusion — that's exactly what mentor signal is for |
| **Promotion-rushing** at Month 4 because "I have enough Spine items" | Spine 5/6 with weak Expected = failed evaluation | Wait for Expected ≥70%; rushing wastes a promotion attempt and resets the calendar |
| **Pure self-study without artifact production** | Knowledge ≠ Practitioner; Practitioner is a portfolio profile | Read the sub-skill card, then immediately produce something — even a small artifact |

### Self-care guardrails

- **Don't overload.** Producing 6 Spine artifacts in 2 months is intense. If you're also on classic-design delivery, expect 9 months total — not 6.
- **Quality over quantity.** 1 strong SPEC.md > 3 thin ones. Mentor signal "Partial" on 3 artifacts is much worse than "Confident" on 1.
- **Document as you go.** Update your portfolio map at the end of each month. Retrospective recall after 6 months loses detail.
- **Health > calendar.** Life events, project disruptions, and personal load happen. Pausing the plan and resuming later is normal.
- **Talk about it.** Designers who hide growth uncertainty get stuck. RM, Lead, mentor — share where you are, including the doubt parts.

---

## Cross-references

- [`ai-profiles.md`](../02_Profiles/ai-augmented-designer-profiles.md) — full Practitioner profile definition (the destination)
- [`ai-practitioner-self-assessment.md`](ai-practitioner-self-assessment.md) — self-check at end of each phase
- [`ai-skill-assessment-framework.md`](ai-skill-assessment-framework.md) — formal evaluation framework (used at Phase 4 promotion proposal)
- [`ai-ready-self-assessment.md`](ai-ready-self-assessment.md) — prerequisite (must be AI-Ready first)
- [`ai-ready-4-week-training-plan.md`](ai-ready-4-week-training-plan.md) — what comes before this plan
- [`first-week-on-ai-project.md`](../04_Playbooks/first-week-on-ai-project.md) — engagement playbook (every Practitioner uses this)
- [`templates/`](../06_Design_Outcome_Templates/) — artifact templates *(Phase 1 step 6 deliverable — when available, anchor SPEC.md / state-diagram / acceptance-criteria / synthetic-persona / prompt-library / edit-distance work here)*
- [`ai-artifact-quality-rubric.md`](../04_Playbooks/requirements-to-ai-artifacts.md) — Confident / Partial / Gap criteria per artifact *(Phase 1 step 7 deliverable — anchors mentor reviews)*
- [`_documents/templates/project-artifact-flow-cases.md`](../06_Design_Outcome_Templates/project-artifact-flow-cases.md) — three case studies showing artifact production in real engagements (Discovery / New Features / Transformation)
- `hr-level-to-ai-profile.md` — how your HR grade maps to expected AI profile
