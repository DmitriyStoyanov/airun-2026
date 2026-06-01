# Project Artifact Flow — Three Cases

> **Purpose.** Walk three project shapes (Discovery, New Features, AI Transformation) end-to-end and list every artifact the AI Skill Matrix expects produced at each phase. Then check whether artifacts from one phase actually support the next — whether the matrix produces a **coherent process** or only isolated skill cards.
>
> **Scope note.** Artifacts listed below are sourced from the matrix's sub-skill cards (especially AI-Ready and AI Practitioner depth — which is where Phase 3 invested). Tier 2 / niche specialist sub-skills are intentionally minimal in 2026 scope and not the focus of this trace.

Last updated: 2026-05-12

---

## Reading guide

For each case:

1. **Phase-by-phase artifact production table** — every artifact the matrix says an AI-Ready / Practitioner / Team Lead designer produces in that phase, the sub-skill that prescribes it, and the next phase it should feed.
2. **Coherence check** — explicit pass/fail per artifact: does it actually feed a subsequent phase, or does it stop?
3. **Identified gaps** — artifacts named but not specified, activities expected but no artifact, missing handoffs.

At the end of the document — cross-case synthesis: which artifacts are matrix-coherent (✅), which need a bridge (⚠️), and which drop out (⛔).

---

## Case 1 — Discovery: Insurance Claims AI Feasibility

**Project shape:** 6-week Discovery engagement. Team: 1 Team Lead Designer (A4) + 1 Practitioner (A3) + 1 AI-Ready (A2) + 1 BA. No delivery in this engagement — output is a recommendation + roadmap.

**Reference:** [case-1-discovery.md](../07_Project_Case_Studies/case-1-discovery.md).

### Phase-by-phase artifact production

| Phase | Sub-skills active | Artifacts produced | Feeds → |
|---|---|---|---|
| **P1. Day 1 Discovery kickoff** | 1-1 (Capability Literacy), 6-1 (Risk Analysis Awareness), 6-2 (Disclosure Awareness) | Day 1 Brief (1-page) · Discovery probe answers (15Q template) · Regulatory baseline note (EU AI Act / GDPR / FTC mapping) · Top 3 unknowns list | P2 (scopes blueprint), P3 (anchors risk map) |
| **P2. Current-state mapping (weeks 1-2)** | 9-1 (Service Blueprinting), 8-3 (Heuristic Eval) | Current-state Service Blueprint · Pain points + decision delays map · Heuristic evaluation of current product | P3 (target state delta), P5 (final report) |
| **P3. Target-state design (weeks 3-4)** | 9-1, 9-2 (Business Value Identification), 1-2 → consolidated into 6-1 (Risk Map at Intermediate), 1-3 → consolidated into 6-2 (Disclosure UX) | Target-state Service Blueprint with 2 candidate AI augmentation points · Algorithmic risk map (table format: AI decision point × risk type × user group × severity × mitigation) · AI Business Value Identification — 3 Canvas-style artifacts (Business Model, Value Proposition, Business Value) · Disclosure pattern sketches for candidate flow | P4 (eval target), P5 (roadmap) |
| **P4. Validation (week 5)** | 8-3 (Heuristic Eval at Applied), 8-6 (Synthetic Persona — awareness) | Heuristic evaluation report on target flow · Synthetic persona test notes · Risk-and-bias review summary | P5 (final report) |
| **P5. Reporting (week 6)** | 9-1, 9-2 | 18-month phased delivery roadmap · "We will / We won't" scope doc · Final client deck (anonymized imagery via Midjourney) · Phase-2-needs-Tier-2 partner note | (next engagement) |

### Coherence check

| Artifact | Feeds next phase? | Note |
|---|:---:|---|
| Day 1 Brief | ✅ | Anchors P2 blueprint scope and P3 risk |
| Discovery probe answers | ✅ | Block 1-4 answers fill P3 target state design |
| Regulatory baseline note | ✅ | Carries into P3 compliance section + P5 contract language |
| Current-state blueprint | ✅ | Direct delta input to target-state blueprint |
| Current-state heuristic eval | ✅ | Feeds final recommendations in P5 |
| Target-state blueprint | ✅ | Feeds delivery roadmap (P5) and validation (P4) |
| Algorithmic risk map | ✅ | Feeds disclosure design + compliance language in roadmap |
| AI Business Value Canvases (3) | ⚠️ | Presented to client board, but no structural link to P4 validation or P5 roadmap content. Canvases stop after presentation. |
| Heuristic evaluation of target | ✅ | Direct input to P5 final recommendations |
| Synthetic persona test notes | ⚠️ | 8-6 sub-skill described at Awareness level; matrix doesn't say what artifact form these notes take (table? journey? memo?). Practitioner improvises format. |
| Delivery roadmap | ✅ | Becomes contractual reference for Phase 2 delivery |
| "We will / We won't" scope | ✅ | Carries into Phase 2 contracting |

### Case 1 — Identified gaps

1. **Canvas → next-phase link missing.** Three Business Value Canvases (P3) are produced but the matrix doesn't say how they connect to the roadmap or validation. They are presentation artifacts only.
2. **Synthetic persona artifact format unspecified.** Sub-skill 8-6 at Practitioner Awareness level says "use synthetic personas in evaluation" but doesn't prescribe an artifact (test notes? persona cards? scenario matrix?). Practitioner invents the format.
3. **No clear handoff to Phase 2 contracting.** Final deck and roadmap exist, but matrix doesn't say "this is how a Discovery roadmap becomes a New Features contract" — the link between engagement types is undocumented.
4. **CodeMie usage assumed but not anchored.** Case 1 references CodeMie for BA assistant work and research synthesis. But no sub-skill prescribes the CodeMie workflow artifact (prompt log? processed transcripts archive?). Designer improvises.

---

## Case 2 — New Features: Retail AI Recommendations + Chatbot

**Project shape:** 6-month delivery engagement, two AI features. Team: 1 Team Lead (A4) + 2 Practitioners (A3) + 3 AI-Ready (A2) + BA / 2 eng leads / 2 QA.

**Reference:** [case-2-new-features.md](../07_Project_Case_Studies/case-2-new-features.md).

### Phase-by-phase artifact production

| Phase | Sub-skills active | Artifacts produced | Feeds → |
|---|---|---|---|
| **P1. Pre-sales (1-2 weeks)** | 9-1, 9-2 | AI service blueprint draft · Business case (cost/benefit/risk) · Value proposition canvas | P2 (kickoff context) |
| **P2. Discovery kickoff (week 0-1)** | 1-1, 6-1, 6-2, 4-1 (awareness) | Day 1 Brief · Team-to-skill matrix · Discovery probe answers · Risk classification · Tool readiness checklist · Baseline disclosure plan · SPEC.md template seeded | P3 (concept design), P4 (handoff), P6 (testing) |
| **P3. Concept (weeks 1-4)** | 2-4 (AI Behavioral Prototyping), 5-1 (Conversational Happy-Path Design), 5-2 (Conversational Sad-Path Design), 2-3 (Adaptive Design), 2-2 (Explainable & Predictive AI UX) | Intent inventory (52 user intents from support tickets) · Behavioral prototype in Lovable / Figma Make · State diagram for AI feature behaviour · Recommendation pattern library (carousel, "why this", controls) · Cold-start onboarding design · Decision tree for intent handling | P4 (design specs), P5 (testing scenarios) |
| **P4. Design (weeks 4-12)** | 4-1 (Machine-Readable Specs), 3-1 (Prompt Engineering), 3-2 (Semantic Risk), 5-3 (Error State Design), 5-4 (Refusal), 5-5 (Latency), 5-6 (HITL), 2-2 (Explainable AI), 2-5 (UI Audit), 6-2 (Disclosure system), 6-5 (Confidence Calibration), 7-1 (Feedback UI) | SPEC.md per AI component (intent map → flow → error → refusal → HITL) · Disclosure component library (Figma) · Production prompt library with versioning · Error state library (5 types × copy × recovery) · Graceful refusal copy library (15 patterns) · Confidence indicator components · Streaming / latency UI patterns · "Why am I seeing this?" tooltips · Thumbs / regenerate feedback UI · Bias risk table per feature | P5 (testing artifacts), P6 (handoff package), P7 (post-launch monitoring) |
| **P5. Testing / validation (weeks 12-20)** | 8-1 (Usability Testing), 8-2 (Edge Case Analysis), 8-3 (Heuristic Eval), 8-6 (Synthetic Persona), 6-1 (Bias Audit at Practitioner) | Edge-case catalogue (out-of-distribution input library) · AI heuristic evaluation scorecard (Nielsen + Amershi) · Usability test script for AI features · Bias review report across demographic segments · Pre-launch findings report with severity rubric · Synthetic persona test results | P6 (sign-off), P7 (monitoring baseline) |
| **P6. Handoff (weeks 16-24)** | 4-1 (Agent-Ready Handoff, Applied), 4-2 (AI User Stories & AC), 2-5 (UI Audit Applied), 2-7 (Edit Distance — stub) | Final SPEC.md per shipped component · Acceptance criteria with AI behaviour bounds (confidence thresholds, refusal triggers) · Annotation set (Figma → dev) · Edit Distance baseline measurement | P7 (post-launch tracking) |
| **P7. Post-launch (weeks 20+)** | 7-1, 7-2 (Observability Dashboard — partial), 2-7 (Edit Distance ongoing) | Edit Distance dashboard · Feedback UI metrics report · Disclosure compliance audit (post-launch) · Iteration backlog from feedback signals | (next sprint cycle) |

### Coherence check

| Artifact | Feeds next phase? | Note |
|---|:---:|---|
| AI service blueprint (P1) | ✅ | Becomes Day 1 Brief context |
| Discovery probe answers (P2) | ✅ | Block 3 answers → P3 confidence/HITL design; Block 2 → P5 compliance testing |
| Team-to-skill matrix (P2) | ✅ | Drives ownership through entire delivery |
| SPEC.md template seed (P2) | ✅ | Concrete handoff format from P4 onward |
| Intent inventory (P3) | ✅ | Drives conversational flow design and intent coverage testing |
| Behavioral prototype (P3) | ✅ | Stakeholder review → P4 design lock |
| Recommendation pattern library (P3) | ✅ | Becomes part of P4 design system extension |
| State diagram for AI behaviour (P3) | ✅ | Direct input to SPEC.md acceptance criteria |
| SPEC.md per component (P4) | ✅ | Direct handoff to dev team's AI coding tools |
| Disclosure component library (P4) | ✅ | Extends design system; persists into P5 audit |
| Production prompt library (P4) | ⚠️ | Versioning and review process implied but matrix doesn't specify governance artifact. Sub-skill 3-3 Prompt Library Governance is a Tier 2 stub. |
| Error / refusal libraries (P4) | ✅ | Feed acceptance criteria and edge case testing |
| Bias risk table per feature (P4) | ✅ | Audited in P5 bias review |
| Edge-case catalogue (P5) | ✅ | Drives heuristic eval and pre-launch criteria |
| Heuristic eval scorecard (P5) | ✅ | Standardized review artifact |
| Synthetic persona results (P5) | ⚠️ | Same as Case 1 — artifact format under-specified for AI-Ready / Practitioner level |
| Edit Distance baseline (P6) | ⚠️ | Sub-skill 2-7 AI UX Debt Measurement is a 700-byte stub. Baseline mechanism not specified. Practitioner reverse-engineers it. |
| Edit Distance dashboard (P7) | ⚠️ | Same gap as above — no template or method spec |
| Feedback UI metrics (P7) | ⚠️ | Sub-skill 7-1 Experience Telemetry & AI Feedback describes the UI and implicit signal layer but not the data flow downstream. Where do thumbs-downs go? What triggers retraining? Not specified at Practitioner tier (lives in Tier 2 7-4 Enterprise AI Feedback Architecture). |
| Disclosure compliance audit (P7) | ✅ | Methodology covered by 6-2 Expert level |

### Case 2 — Identified gaps

1. **Prompt library governance artifact missing.** P4 produces a "production prompt library with versioning" but sub-skill 3-3 Prompt Library Governance is a stub. Practitioner doesn't know the artifact form (Notion structure? Confluence page? Git repo?), nor the review cadence.
2. **Edit Distance measurement method unspecified.** Cases use it as a quality indicator, but sub-skill 2-7 doesn't say HOW you measure it (manual count of dev corrections? automated diff?), nor the dashboard format.
3. **Feedback UI → feedback data flow gap.** 7-1 specifies the user-facing feedback widget, but the downstream — what gets logged, who reviews, what threshold triggers ML retraining — is matrix-silent. Practitioner improvises with engineering team.
4. **Acceptance criteria template for AI features.** 4-2 AI User Stories & Acceptance Criteria is a stub. Matrix says "write AC with confidence thresholds and refusal triggers" but doesn't provide a structure.
5. **State diagram artifact form.** Multiple sub-skills imply a state diagram (2-4 AI Behavioral Prototyping, 5-1 Conversational Happy-Path Design, 5-2 Conversational Sad-Path Design) but the diagram format is left to designer judgment. Could be a Figma diagram, Mermaid, BPMN, or table — matrix doesn't normalize.
6. **Synthetic persona artifact format** (same as Case 1).
7. **Edit Distance measurement carry-over.** Lessons-learned in Case 2 say "introduced sprint 3, should have been sprint 1." But matrix doesn't position Edit Distance as a P2 baseline artifact — it appears as a P6 / P7 sub-skill. The case-study evidence says it should be P2.

---

## Case 3 — AI Transformation: Bank Customer Service Multi-Agent System

**Project shape:** 12-month Phase 1 of a multi-year engagement. Large team: Director-level lead + 2 Team Leads + 3 Practitioners + 5 AI-Ready + BA / multiple eng leads / dedicated QA + **Tier 2 partners** (AI Experience Architect, AI Strategy Consultant, AI Content Strategist — external).

**Reference:** [case-3-ai-transformation.md](../07_Project_Case_Studies/case-3-ai-transformation.md).

### Phase-by-phase artifact production

| Phase | Sub-skills active | Artifacts produced | Feeds → |
|---|---|---|---|
| **P1. Strategy & alignment (months 0-2)** | 9-1, 9-2 (Process Modernization), 9-3 (Hybrid Workflow), 9-4 (Human-Agent Teaming), 9-5 (Business Case & ROI Strategy), 9-7 (Transformation Strategy) | Multi-channel service blueprint (current + target) · AI business impact map · Business case + value proposition for board · 18-month transformation roadmap · Hybrid human-AI workflow design · Human-agent teaming strategy · Compliance posture mapping (banking regs) | P2 (scope definition), P5 (compliance baseline) |
| **P2. Channel & agent definition (months 2-4)** | 5-1, 5-2, 5-3, 5-4, 5-5 (Conversational Design across 10+ agents), 1-3 (Responsible AI Governance) | Per-agent specification library (10+ variants × intent inventory × flow × error × refusal × HITL × brand voice notes × prompt library) · Multi-agent orchestration design *(Tier 2 partner — Architect)* · Cross-agent coordination map · Brand voice guideline per agent | P3 (design), P4 (orchestration) |
| **P3. Design & prototyping (months 4-8)** | 2-2, 2-3, 2-4, 2-6, 4-1, 6-2, 6-3 | Behavioral prototypes per agent (Lovable / Figma Make) · SPEC.md per agent variant (10+ files) · Disclosure pattern library extension (banking-grade) · Confidence indicator library · Provenance / citation UI · Audit-trail design *(Tier 2 partner — Architect at 6-2 Expert)* | P4, P5 |
| **P4. Multi-agent orchestration (months 6-10)** | 5-4 (Agentic Governance & Monitoring), 5-5 (Multi-Agent System Orchestration) — all **Tier 2 Experience Architect** | Multi-agent orchestration model · Transfer-of-control patterns · Agentic governance policy | P5 (compliance), P6 (rollout) |
| **P5. Compliance & testing (months 8-11)** | 6-1 (Bias Audit at Expert), 6-2 (AI Risk & Compliance Audit), 8-4 (Trust Measurement), 8-5, 9-5 (ROI Measurement framework) | Bias audit framework (cross-demographic) · Compliance audit report (banking regs + EU AI Act high-risk) · AI heuristic evaluation per agent · Trust measurement framework · Continuous evaluation pipeline · AI ROI measurement framework | P6 (rollout sign-off), P7 (post-launch) |
| **P6. Phased rollout (months 10-12)** | 4-1, 4-4, 4-3 (Agent-Driven Design — Tier 2), 7-1, 7-2 | Production SPEC.md per agent · Rollout playbook · Channel-specific deployment plan · Per-agent observability dashboard · Explicit feedback UI per agent · Customer service team enablement materials | P7 (post-launch tracking, Phase 2 expansion) |
| **P7. Post-launch & Phase 2 prep (months 11+)** | 7-2 (AI Performance & Compliance Dashboards), 7-4 (Enterprise AI Feedback Architecture — Tier 2), 2-7 (Edit Distance), 8-5 (Continuous Eval — Tier 2) | Quarterly compliance audit · Edit Distance trend tracking · Customer service AI feature performance metrics · Phase 2 expansion scope (additional agent variants) · Tier-2-internal capability roadmap | (Phase 2 engagement) |

### Coherence check

| Artifact | Feeds next phase? | Note |
|---|:---:|---|
| Service blueprint (P1) | ✅ | Anchor for entire engagement |
| Business case / roadmap (P1) | ✅ | Board approval → contract for P2-P7 |
| Hybrid workflow design (P1) | ✅ | Drives agent boundaries in P2 |
| Per-agent spec library (P2) | ✅ | Used in P3 design and P5 compliance |
| Multi-agent orchestration design (P2/P4) | ⚠️ | Tier 1 designers cannot produce this (Tier 2 partner needed). Matrix says "Tier 2 not active 2026" — but a real Transformation needs orchestration. Handoff from Practitioner spec to Architect orchestration is not defined. |
| Brand voice per agent (P2) | ⚠️ | Tier 2 Content Strategist partner produces this. No defined input artifact from Practitioner / Team Lead to Content Strategist. |
| Behavioral prototypes per agent (P3) | ✅ | 10+ prototypes feed P4 orchestration design |
| SPEC.md per agent (P3, P6) | ✅ | Dev team's consumption format |
| Audit-trail design (P3) | ⚠️ | 6-2 Expert level work — described in matrix, but produced by Tier 2 partner. Handoff from Practitioner to Architect on audit infrastructure is not explicit. |
| Bias audit framework (P5) | ✅ | 6-1 Expert level scope; case demonstrates this is doable inside Tier 1 if Team Lead is Expert on 6-1. |
| Compliance audit (P5) | ✅ | 6-2 AI Risk & Compliance Audit covers this |
| AI ROI measurement framework (P5) | ⚠️ | 9-5 AI Business Case & ROI Strategy is a 580-byte stub. Tier 2 Strategy Consultant partner builds it. Matrix doesn't say what Tier 1 Team Lead provides as input. |
| Per-agent observability dashboard (P6) | ⚠️ | 7-2 is partially specified at Practitioner / Team Lead Awareness — but the artifact "dashboard layout for 10+ agent variants" isn't templated. |
| Customer service enablement materials (P6) | ⛔ | **Not in matrix.** A transformation that changes customer service workflow needs training materials for the operational team. Matrix doesn't expect designers to produce these. Project produces them anyway — outside matrix scope. |

### Case 3 — Identified gaps

1. **Tier 1 → Tier 2 handoff is not defined.** When a Practitioner produces per-agent specs and a Tier 2 Architect produces orchestration, the matrix doesn't say what the handoff artifact looks like. In a 2026-active scope where Tier 2 specialists are external partners, this is a critical gap.
2. **Brand voice artifact form** — for 10+ agent variants, the matrix expects a Tier 2 Content Strategist to define brand voice. But what does the Tier 1 designer give them as input? Style notes? Persona cards? Existing voice and tone guidelines? Matrix doesn't say.
3. **Customer service team enablement materials** — outside matrix scope. A real Transformation engagement produces them. If we ship without recognizing this, we leave the operational team unsupported. Matrix should at least flag "this exists, allocate someone."
4. **AI ROI measurement framework input** — what does Tier 1 Team Lead contribute to ROI work? Matrix doesn't define. Could be: feature inventory, baseline metrics, current handle time data.
5. **Audit-trail infrastructure handoff** — same Tier 1 → Tier 2 pattern. Practitioner produces SPEC.md per agent; what part of that feeds Architect-level audit-trail design?
6. **Rollout playbook artifact** — P6 produces "rollout playbook" but no sub-skill anchors this artifact. Drawn from broader Service Design practice; matrix is silent.

---

## Cross-case synthesis

### Where the matrix is artifact-coherent (✅)

These flows happen smoothly because the matrix prescribes both upstream and downstream artifacts and they fit together:

1. **Day 1 Brief → Risk Map → Disclosure Plan** (across all cases) — Skill 1 + Skill 6 mandatory anchors are well-connected. AI-Ready baseline is operationally coherent.
2. **Intent Map → Conversational Flow → Error State Library → Refusal Library → HITL Flow** (Cases 2, 3) — Skill 5 Practitioner depth produces a fully-chained conversational artifact set.
3. **Behavioral Prototype → SPEC.md → Acceptance Criteria → Dev Handoff** (Cases 2, 3) — Skills 2, 4 produce a clean prototype-to-code pipeline.
4. **Heuristic Evaluation Scorecard → Bias Review → Pre-launch Findings → Sign-off** (Cases 2, 3) — Skill 8 Practitioner depth carries quality through validation.
5. **Service Blueprint → Business Value Canvases → Delivery Roadmap** (Case 1) — Skill 9 Awareness-to-Applied range carries discovery to recommendation.

### Where artifacts need a bridge (⚠️)

These are points where the matrix names an artifact or activity but the next-phase consumption is unspecified. Practitioners improvise; the result is inconsistent across teams:

1. **Synthetic persona artifact format** (Cases 1, 2, 3) — sub-skill 8-6 says "use synthetic personas" but doesn't define the artifact form.
2. **Prompt library governance artifact** (Case 2) — production prompt library produced, but governance artifact (versioning, review process) is a Tier 2 stub (3-4).
3. **Edit Distance measurement** (Case 2) — used as quality indicator, method and dashboard template not provided.
4. **Feedback UI → downstream data flow** (Case 2) — the user-facing widget is specified; the data routing, threshold logic, and retraining trigger are matrix-silent.
5. **AI feature acceptance criteria template** (Cases 2, 3) — 4-4 sub-skill is a stub.
6. **State diagram artifact form** (Cases 2, 3) — multiple sub-skills imply a state diagram but the format is unstandardized.
7. **AI Business Value Canvases → next-phase usage** (Case 1) — three canvases produced, but only as presentation; no structural link to roadmap or validation.

### Where artifacts drop out (⛔)

These are activities or outcomes the matrix expects to happen but does not anchor as artifacts. Result: real projects produce them anyway, outside matrix governance — or skip them and discover the gap mid-flight:

1. **Tier 1 → Tier 2 handoff artifact** (Case 3, anywhere Transformation engagement needs Tier 2 partner) — 2026 scope assumes Tier 2 specialists are external. No defined handoff format from Practitioner to Architect / Strategy Consultant / Content Strategist.
2. **Discovery roadmap → New Features contract link** (Case 1 → Case 2 evolution) — the engagement-type-to-engagement-type handoff is undocumented.
3. **Customer service / operational team enablement materials** (Case 3) — Transformation projects produce them; matrix doesn't expect them.
4. **CodeMie usage anchor** (Cases 1, 2, 3) — CodeMie referenced across documents and cases, but no sub-skill says "this is how a designer uses CodeMie's BA assistants on a real project." Workflow artifact (processed transcript archive? prompt library structure?) undefined.
5. **Rollout playbook** (Case 3) — produced in real Transformations; no matrix anchor.
6. **Brand voice input (Tier 1 → Content Strategist)** (Case 3) — implied but not specified.

### Common pattern across gaps

Most ⚠️ and ⛔ gaps cluster in three places:

1. **Stub sub-skills** (3-4, 4-2, 2-7, 7-2 partial, 8-6) — gaps because the sub-skill itself is wallpaper, not because the matrix is wrong about the activity needing to happen.
2. **Tier 1 ↔ Tier 2 boundaries** — where 2026 scope says "Tier 2 is roadmap" but real engagements need Tier 2 partners. Handoff artifacts undefined.
3. **Cross-skill artifacts** (state diagram, prompt library, acceptance criteria template) — used by multiple sub-skills, owned by none.

---

## Recommendations

### Quick wins (1 week of work)

1. **Define artifact templates for cross-skill artifacts:**
   - `SPEC.md` template
   - `state-diagram.md` template (preferred format: Mermaid or Figma)
   - `acceptance-criteria-ai.md` template (with confidence thresholds, refusal triggers)
   - `synthetic-persona-card.md` template
   - `prompt-library-structure.md` template (Notion or Confluence layout)
   - `edit-distance-tracker.xlsx` template

   These bridge ~half the ⚠️ gaps above without rewriting sub-skill cards.

2. **Add a "Tier 1 → Tier 2 Handoff Artifact" section** to `ai-profiles.md` Future Roadmap intro: when a 2026 engagement needs a Tier 2 partner, what does Tier 1 give them? One paragraph + one example.

3. **Add a CodeMie integration workflow note** to `ai-toolset-by-profile.md`: standard artifacts produced when using CodeMie BA assistants (transcript archive, structured findings doc).

### Medium-term (1-2 sprints)

4. **Deepen the most-referenced stub sub-skills**: 3-3 Prompt Library Governance, 4-2 AI User Stories & AC, 2-7 AI UX Debt Measurement, 7-2 AI Performance & Compliance Dashboards at Practitioner level. These appear across cases but provide no artifact spec.

5. **Add a "Process View" sidebar to each case-study** showing artifact dependency graph — visual version of the tables in this document. Helps Practitioners see continuity at a glance.

### Strategic (Phase 4+)

6. **Audit all sub-skill cards for "produces artifact X"**. Where the artifact is named but no template exists — either deepen the sub-skill or move to Future Roadmap. This is the Round 4 Senior Designer finding restated as a coherence requirement.

---

## How to use this document as a template

If you start a new project that doesn't fit one of these three shapes:

1. Identify your project shape (Discovery / New Features / Transformation / hybrid).
2. Pick the closest case-study template above.
3. List the phases for your engagement.
4. For each phase, copy the artifact table from the relevant case.
5. Mark which artifacts apply, which don't, and which need adaptation.
6. Mark the ⚠️ and ⛔ gaps as "needs improvisation" or "needs Tier 2 partner."
7. Bring the resulting map to Sprint 0 / kickoff.

This converts the matrix from a competency taxonomy into a project-shape-aware delivery plan.

---

## Related documents

- [Three case studies in `case-studies/`](../07_Project_Case_Studies/)
- [first-week-on-ai-project.md](../04_Playbooks/first-week-on-ai-project.md) — 5-day playbook this analysis extends
- [ai-project-discovery-questions.md](../04_Playbooks/ai-project-discovery-questions.md) — Day 1 probe template
- [ai-profiles.md](../02_Profiles/ai-augmented-designer-profiles.md) — sub-skill scope per profile (which sub-skills are active in 2026)
- Round 4 Senior Designer Review (local-only: `30_Resources/wip/20260512-round4-senior-designer-review.md`) — practitioner-side review identifying stub sub-skills
