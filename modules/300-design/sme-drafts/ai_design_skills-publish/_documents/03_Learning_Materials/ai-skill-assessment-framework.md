# AI Skill Assessment Framework

> How a designer's level on the AI Skill Matrix is determined for **AI-Ready**, **AI Practitioner**, and **Team Lead Designer** profiles. Companion document to [`ai-profiles.md`](../02_Profiles/ai-augmented-designer-profiles.md).

**Status:** Combined framework agreed 2026-05-12. Refines and replaces ad-hoc assessment practice.

---

## Why this framework exists

`ai-profiles.md` lists **what sub-skills each profile must hold and at what level** — but it does not say **how to determine whether a specific designer actually has them**. Without explicit assessment criteria, profile assignment drifts to self-claim or RM intuition, both of which create reliability problems for staffing, performance review, and hiring.

This framework defines **three coordinated evaluation lenses** that together establish profile assignment. No single lens is enough on its own.

---

## The three lenses

Profile assignment is established when **all three lenses converge**. Each lens is necessary but not sufficient.

### Lens A — Self-Assessment against sub-skill list

**What it is:** Designer reads the profile's required sub-skills in `ai-profiles.md`, uses [`ai-ready-self-assessment.md`](ai-ready-self-assessment.md) to mark coverage per sub-skill (held / gap / partial), and produces a self-report.

**What it answers:** Does the designer *believe* they have these sub-skills, and which sub-skills they recognize as gaps?

**Output artifact:** Completed self-assessment document.

**Strength:** Cheap, fast, useful for designer self-awareness and growth-plan input.
**Weakness:** Self-reports drift — designers under-claim (impostor) or over-claim (Dunning-Kruger). Not credible as the only evidence.

### Lens B — Portfolio of Artifacts (Demonstrated Practice)

**What it is:** Designer presents real artifacts produced on real engagements that *demonstrate* each profile-required sub-skill. Artifacts are referenced from the matrix's expected Design Outputs (see `_skill-matrix/` Design Outputs per skill).

**What it answers:** Has the designer *actually produced* the artifacts that the profile expects, in real work, with real stakes?

**Output artifact:** Portfolio map linking each profile-required sub-skill to one or more produced artifacts (with project, date, and role).

**Examples per profile:**

| Profile | Sample artifacts the portfolio must include |
|---|---|
| **AI-Ready** | Discovery probe answers · AI Baseline document · A risk + disclosure pass on a real product · Examples of AI-assisted asset generation (Figma Make / Midjourney) · Examples of AI chat for research synthesis (CodeMie / ChatGPT) |
| **AI Practitioner** | Intent inventory · Behavioral prototype (Lovable / Figma Make) · SPEC.md per AI feature · Disclosure component library · Acceptance criteria with confidence thresholds · Heuristic eval scorecard · Synthetic persona test plan · Service blueprint for an AI feature |
| **Team Lead Designer** | All Practitioner artifacts + team-process artifacts: team-to-skill matrix · "We Will / We Won't" scope doc · Rollout playbook · Mentorship log / feedback artifacts on junior designers · Cross-discipline coordination outputs (BA/dev/PM alignment notes) |

**Strength:** Anchors assessment in evidence, not opinion. Resists drift.
**Weakness:** A designer fresh on AI work has no portfolio yet — Lens B requires *some* AI engagement history. Cold-start designers get assessed on Lens A + C while building Lens B.

### Lens C — RM / Practice Lead Sign-Off

**What it is:** Resource Manager (RM) or Practice Lead reviews self-assessment + portfolio, confirms the designer is on (or has recently been on) an AI-touched engagement of sufficient scope, and signs off on the profile assignment.

**What it answers:** Does the practice-side confirm the designer's profile? Is there real engagement context backing the claim?

**Output:** Confirmation note in performance system / LevelUp portal.

**Strength:** Integrates project context that designer's self-view doesn't see (team feedback, stakeholder reception, project AI Maturity Level).
**Weakness:** RM may not have deep AI-specific judgment — relies on Lenses A + B as evidence to evaluate.

---

## Combined assignment rule

A designer is **confirmed at profile X** when:

1. **Lens A:** Self-assessment shows ≥80% coverage of the profile's required sub-skills.
2. **Lens B:** Portfolio includes evidence for the **mandatory** sub-skills of the profile and at least one artifact from each Skill module the profile covers.
3. **Lens C:** RM / Practice Lead signs off, optionally citing the project context.

**Edge cases:**

- **Cold-start designer (no portfolio yet):** Use Lens A + C; assign **provisional AI-Ready** while designer builds Lens B over the next 1-2 engagements. Re-evaluate after 6 months.
- **Designer transitioning to higher profile:** Lens B is the gatekeeper. Self-assessment may show readiness; without portfolio artifacts at the higher level, profile assignment stays at current level.
- **Conflicting signals (e.g. strong self-assessment, weak portfolio):** Lens B + C win. Self-assessment becomes a growth-plan input.

---

## Assessment cadence

| Trigger | Lenses applied | Outcome |
|---|---|---|
| **Hire / onboarding** | A + C | Initial profile assignment (often provisional AI-Ready) |
| **Quarterly performance review** | A + B + C | Confirm or adjust profile assignment |
| **Project kickoff** | C only (RM checks profile fit against project AI scope) | Staffing decision; may flag profile gap |
| **Project end / retrospective** | B updated by designer | Portfolio grows; informs next quarterly review |
| **Designer requests promotion to next profile** | A + B + C | Promotion decision; if B insufficient, defer with explicit growth plan |

---

## What this framework does NOT cover

- **AI Champion (corporate badge).** This is a EPAM corporate cross-role recognition, not a designer matrix profile. Awarded based on EPAM AI Maturity Survey (PM-completed), not via this framework. See memory: AI Champion badge. In practice, an AI Champion badge is achievable from AI Practitioner level and above — sufficient depth to drive AI adoption requires Practitioner foundation.
- **Tier 2 specialist profiles (DesignOps, Architect, Strategy Consultant, Content Strategist).** Future Roadmap, not active 2026. Assessment criteria for those will be added when Tier 2 tracks activate.
- **HR career grade (L1–L5).** Separate dimension; designer career grade is set by HR processes. See `hr-level-to-ai-profile.md` for how HR grade maps to expected AI profile.

---

## Related documents

- [`ai-profiles.md`](../02_Profiles/ai-augmented-designer-profiles.md) — what each profile requires (sub-skill lists)
- [`ai-ready-self-assessment.md`](ai-ready-self-assessment.md) — Lens A template
- [`first-week-on-ai-project.md`](../04_Playbooks/first-week-on-ai-project.md) — produces several Lens B artifacts
- [`templates/project-artifact-flow-cases.md`](../06_Design_Outcome_Templates/project-artifact-flow-cases.md) — case studies showing Lens B artifacts in real engagements
- `hr-level-to-ai-profile.md` — HR grade ↔ AI profile mapping
