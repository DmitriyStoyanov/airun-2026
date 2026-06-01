# Changelog

All notable changes to the AI Design Skills knowledge base are documented here.

Format: `[version] — date — summary`

---

## [3.6] — 2026-05-26

### Sub-skill reordering — block A (tooling) → block B (product UX) → block C (systemic Tier 2)

Reordered sub-skills within Skills 2, 3, 5, 6, 8, 9 to align ID sequence with profile-axis progression (AI-Ready → Practitioner → Tier 2) and pedagogical flow. Skills 1, 4, 7 unchanged (already correct).

**16 file renames** (git-renamed, history preserved):

| Skill | Swap | Files affected |
|---|---|---|
| **2** | 2-2 ↔ 2-3 (UI Design joins tooling block); 2-5 ↔ 2-6 (Bypass before DS Automation — govern before automate) | 4 files |
| **3** | 3-3 ↔ 3-4 (Prompt Library Governance directly extends 3-1; IA deeper) | 2 files |
| **5** | 5-5 → 5-3 (Multimodal joins Practitioner block); 5-3 → 5-4, 5-4 → 5-5 (Tier 2 block shifts down) | 3 files |
| **6** | 6-2 ↔ 6-3 (Risk Audit before Safety — identify risks before design defenses; both AI-Ready basic now adjacent) | 2 files |
| **8** | 8-4 → 8-2 (Synthetic Persona moves up); 8-2 → 8-3, 8-3 → 8-4 (Red-Team / Trust shift down — escalation: methods → synthetic cheap → adversarial → post-test trust) | 3 files |
| **9** | 9-5 ↔ 9-2 (Process Modernization pairs with Service Blueprinting as foundational methodologies; ROI Strategy moves to Tier 2 block) | 2 files |

### Ripple
~30 files updated across `_ready_to_levelup/skills/`, `_ready_to_levelup/sub-skills/`, `_skill-matrix/`, `_documents/01–08`, READMEs. Profile-matrix cells updated where sub-skill IDs in cells changed identity (e.g. Skill 6 AI-Ready basic anchors `6-1, 6-3 basic` → `6-1, 6-2 basic`; Skill 9 Practitioner list `9-1, 9-3, 9-4, 9-5` → `9-1, 9-2, 9-3, 9-4`). Renumbering history notes added to parent skill cards + `_skill-matrix/` mirrors.

No content/scope changes — pure ID renumbering for navigation coherence.

---

## [3.5] — 2026-05-26

### Skill 4 + sub-skills 2-1 / 2-3 / 4-3 — Renames & Day 1 / Day 2 axis formalized

**Renames** (git-renamed, file history preserved):
- **Skill 4:** `Design–Dev AI Collaboration` → **`AI Design-to-Code Delivery`**. Old name described actors (Design + Dev + AI); new name describes the job (artifact flow + delivery pipeline). Industry vocabulary alignment with Figma / Cursor / Anthropic "design-to-code" terminology (2026).
- **Sub-skill 2-1:** `AI-Assisted Design Generation & Audit` → **`AI-Generated Assets`**. Scope narrowed to asset-level outputs (images, icons, illustrations, copy).
- **Sub-skill 2-3:** `Generative UI (GenUI) Design` → **`AI-Generated UI Design`**. Parallel naming with 2-1 (axis = unit AI generates). "GenUI" / "Generative UI" retained as industry-term synonym in description.
- **Sub-skill 4-3:** `Agentic AI Design` → **`Agent-Driven Design`**. Plain-English naming; parallel construction with 2-3 (`[AI-role]-[verb] Design` form).

### Day 1 / Day 2 axis formalized
The 2-1 / 2-3 / 4-3 renames sit on a single axis:
- `2-1 AI-Generated Assets` — asset-level (images, icons, copy)
- `2-3 AI-Generated UI Design` — full UI greenfield generation (Day 1, disconnected from production codebase)
- `4-3 Agent-Driven Design` — production-connected iteration with AI agents (Day 2)

Old card scope drift resolved: 2-1 no longer covers full-UI generation; runtime-GenUI is exposure-only in 2-3 (AI-as-Material territory, Practitioner+ depth lives in Skill 6 / 7).

### Ripple
~20 files updated across `_ready_to_levelup/`, `_skill-matrix/`, `_documents/01–08`, plus `README.md`, `_ready_to_levelup/README.md`. No structural changes to other skills or sub-skill numbering.

---

## [3.4] — 2026-05-15

### Skills 1 + 2 + 3 + 9 Consolidation — All 9 Skills Now Complete

Final "same job + same tool + same use case" consolidation pass. With this release, all 9 AI macro-skills have been audited and optimised. Total sub-skill count: 59 (at start of round) → **45**.

| Skill | Before | After | Notes |
|---|---|---|---|
| **1 AI Literacy & Ethics** | 6 | **3** | 1-1 AI Feasibility Assessment ← 1-1+1-4 · 1-2 AI Trust & Guardrail Design ← 1-5+1-6 · 1-3 AI Ethics & Compliance Standards ← 1-7+1-8 |
| **2 AI-Augmented Production** | 10 | **7** | 2-1 AI-Assisted Design Generation & Audit ← 2-1+2-6 · 2-2 Explainable & Predictive AI UX ← 2-2+2-5 · 2-5 AI Behavioral Prototyping ← 2-10 (renumbered) · stubs 2-7/2-8/2-9 → 2-6/2-7/2-8 · sub-skill 2-4 relocated to Skill 4 (see Patch below) |
| **3 AI Prompt Engineering for Design** | 11 | **6** | 3-4 AI Information Architecture ← 3-3+3-7 · 3-5 AI Data Readiness ← 3-5+3-8+3-11 · 3-6 AI Content Governance ← 3-9+3-10 · Multimodal UX (former 3-6) relocated to Skill 5 as 5-5 |
| **5 Conversational Design** | 4 | **5** | Added 5-3 Multimodal Conversational UX ← former 3-6 |
| **9 AI Business Strategy & Service Design** | 8 | **7** | 9-5 AI Business Case & ROI Strategy ← 9-2+9-6 (full value lifecycle: discovery + ROI measurement) · renumbered 9-4→9-3 / 9-5→9-4 / 9-7→9-5 / 9-8→9-6 / 9-10→9-7 — IDs now 9-1 through 9-7, no gaps |

### Cross-Skill Patch: 2-4 → 4-1 (AI-Driven Handoff)

Sub-skill `2-4 AI-Driven Handoff` (AI-assisted annotation generation in Skill 2) merged into `4-1 Spec-Driven Design (SDD)` in Skill 4. Rationale: identical job (machine-readable design-to-dev handoff), identical tools (Markdown, Figma annotations, Cursor), identical delivery moment. Merged card renamed `4-1 AI-Driven Handoff` — covers SPEC.md/CONTEXT.md authorship + AI-assisted annotation workflow. 22 cross-references updated across `_documents/` and `_skill-matrix/`.

### Lint Pass 2 — 71 Stale References Fixed

- Sub-skill counts in READMEs corrected (59 → 46 at time of pass; updated to 45 on Skill 9 completion)
- Stale IDs resolved across `_documents/`: 2-9→2-8, 6-5→6-1, 6-9→6-3, 7-8→7-4, 8-7→8-5, 8-8→8-6, 4-4→4-2, 2-10→2-5, 5-3/5-4/5-6→5-2
- Broken archive link removed from Skill 3 card; wrong relative path depth corrected in `ai-skills-alignment-with-levelup-skill-matrix.md`
- 17-file cosmetically stale link text sweep
- Zero broken links in `10_Projects/` post-pass

### New: `_documents/01_Skills/skill-matrix.md`

Operational pivot table: 9 skills × 7 profiles with Tier 1 / Tier 2 column separator, proficiency level per cell (Aw / Ap / Sy), specific sub-skill IDs in scope per profile, assessment evidence per profile type, and dual-scale reference (3-level for profiles, 4-level for sub-skill cards). Registered as entry point for architects, curators, and new-to-matrix stakeholders.

### Final Sub-Skill Inventory (post-v3.4)

| Skill | Count | IDs |
|---|---|---|
| 1 AI Literacy & Ethics | 3 | 1-1 · 1-2 · 1-3 |
| 2 AI-Augmented Production | 7 | 2-1 · 2-2 · 2-3 · 2-4 · 2-5 · 2-6 · 2-7 *(2-4 gap filled; formerly 2-5…2-8)* |
| 3 AI Prompt Engineering for Design | 6 | 3-1 · 3-2 · 3-3 · 3-4 · 3-5 · 3-6 |
| 4 Design–Dev AI Collaboration | 4 | 4-1 · 4-2 · 4-3 · 4-4 |
| 5 Conversational Design | 5 | 5-1 · 5-2 · 5-3 · 5-4 · 5-5 |
| 6 AI Trust UX Patterns | 3 | 6-1 · 6-2 · 6-3 |
| 7 AI Feedback Loop Design | 4 | 7-1 · 7-2 · 7-3 · 7-4 |
| 8 AI Experience Evaluation | 6 | 8-1 · 8-2 · 8-3 · 8-4 · 8-5 · 8-6 |
| 9 AI Business Strategy & Service Design | 7 | 9-1 · 9-2 · 9-3 · 9-4 · 9-5 · 9-6 · 9-7 |
| **Total** | **45** | |

---

## [3.3] — 2026-05-15

### Skill 7 Consolidation (7 → 4) + Skill 5 Naming Alignment

Skill 7 reduced from 7 sub-skills to 4 across two tiers (Practitioner Core + Tier 2 / Future Roadmap). Skill 5 naming alignment: 5-1 and 5-2 renamed to match what their Description sections already say internally.

| Skill | Before | After | Mapping |
|---|---|---|---|
| **7 AI Feedback Loop Design** | 7 sub-skills | **4 sub-skills** | 7-1 **Experience Telemetry & AI Feedback** ← former 7-1 + 7-3 (user-facing telemetry: explicit affordances + implicit behavioral signals) · 7-2 **AI Performance & Compliance Dashboards** ← former 7-2 (rename + scope tightening: AI-specific quality + compliance signals) · 7-3 **HITL Interface Design** ← former 7-4 + 7-6 (Tier 2 training-time HITL: RLHF preference comparison + data annotation B2E tooling) · 7-4 **Enterprise AI Feedback Architecture** ← former 7-5 + 7-8 (Tier 2 systemic architecture: closed-loop routing + enterprise infrastructure) |
| **5 Conversational Design** | 4 sub-skills | **4 sub-skills (renamed)** | 5-1 *Conversational AI Flow Design* → **Conversational Happy-Path Design** · 5-2 *Conversational Error & HITL Design* → **Conversational Sad-Path Design** · 5-3, 5-4 unchanged |

### Round 8 — Vault-Internal Echo Chamber Caught

Original consensus for Skill 7 from Rounds 6 + 7 (8/8 agents across two rounds) was to merge 7-1 Explicit Feedback UI + 7-4 RLHF UX. Round 8 introduced external Gemini (internet-grounded industry research) which caught that the 8 vault agents had been reasoning from the slug "RLHF UX" rather than the card content — the actual 7-4 Description scoped annotator-side preference comparison (industry-canonical RLHF), not the user-side thumbs widget. Merging would have inflated Practitioner credentials with a Tier 2 specialist term. Final structure has RLHF UX in Tier 2 (alongside annotation UX) under HITL Interface Design, separate from the user-facing telemetry of 7-1.

### Why the Skill 5 Rename Pair

Trigger: new Tier 2 7-3 "HITL Interface Design" had naming proximity with 5-2's prior "Conversational Error & HITL Design". Investigation revealed 5-2 actually covered four sad-path patterns (error / refusal / HITL / Transfer of Control), so the HITL anchor in its name was already imprecise. Rename to symmetric Happy-Path / Sad-Path: matches actual scope, fixes naming debt from 2026-05-13 consolidation, frees HITL term for Skill 7 use. Distinction now explicit: 5-2 = runtime HITL (live escalation), 7-3 = training-time HITL (offline rating).

### Cascading Updates

Cross-references updated across `10_Projects/_documents/` and `_ready_to_levelup/`:
- `_documents/02_Profiles/ai-augmented-designer-profiles.md` — Practitioner / AI DesignOps / Experience Architect / Content Strategist / Researcher profile blocks updated for new Skill 7 sub-skills + 5-1 / 5-2 renames
- `_documents/02_Profiles/ai-practitioner-designer.md` — sub-skill references updated
- `_documents/03_Learning_Materials/ai-practitioner-self-assessment.md` — Spine + Expected entries updated
- `_documents/03_Learning_Materials/ai-practitioner-growth-plan.md` — anchor links updated
- `_documents/03_Learning_Materials/ai-ready-4-week-training-plan.md` — Skill 5 references updated
- `_documents/04_Playbooks/ai-toolset-by-designer-profile.md` — Voiceflow anchor sub-skill names updated
- `_documents/04_Playbooks/requirements-to-ai-artifacts.md` — Skill 5 references updated
- `_documents/05_Sales/Internal_Selling_Kit/objection-map.md` — Skill 5 references updated
- `_documents/06_Design_Outcome_Templates/project-artifact-flow-cases.md` — Case 3 P7 row + stale stub list updated
- `_documents/07_Project_Case_Studies/case-2-new-features.md` — Skill 5 + Skill 7 references updated
- `_documents/glossary.md` — HITL / ToC / Graceful refusal anchors updated
- `_ready_to_levelup/skills/5-conversational-design.md` + `7-ai-feedback-loop-design.md` — Child skills sections rewritten with new sub-skill names and Tier markers
- `_skill-matrix/5-conversational-design.md` + `7-ai-feedback-loop-design.md` — Change Log entries added for 2026-05-15 alignment
- `_ready_to_levelup/sub-skills/5-5-multi-agent-system-orchestration.md` + `8-5-continuous-ai-ux-evaluation.md` — Related sub-skills references updated

### Archives

- `40_Archive/sub-skills-archives/20260515-skill-7-consolidation/` — 7 pre-consolidation Skill 7 sub-skill cards + README with old→new mapping
- `40_Archive/sub-skills-archives/20260515-skill-5-naming-alignment/` — 2 pre-rename Skill 5 sub-skill cards + README

### Tooling Fix

- `80_Config/agents/discuss.sh` — path references updated from `agents/...` to `80_Config/agents/...` (broken since 2026-05-14 vault reorg)

### Link Validation

Zero broken links in `10_Projects/` after consolidation. Two stale post-reorg links repaired (`30_Resources/sources/...` in profiles; `_wip/...` in project-artifact-flow-cases) — repaired as local-only references since 30_Resources is not published.

---

## [3.2] — 2026-05-13

### Skills 4 + 5 + 8 Consolidation

Three more skill domains consolidated per the "same job + same tool + same use case → consolidate" principle (continuing the work from v3.1's Skill 6 pass). Total sub-skill count: 76 → 59.

| Skill | Before | After | Mapping |
|---|---|---|---|
| **4 Design–Dev AI Collaboration** | 8 sub-skills | **4 sub-skills** | 4-1 SDD ← former 4-1/4-2/4-3 · 4-2 AI User Stories & AC ← former 4-4 · 4-3 Agentic AI Design ← former 4-5/4-6 (renamed from "AI Tokens & MCP" 2026-05-25) · 4-4 AI-Augmented CI/CD Workflow ← former 4-7/4-8 (plural→singular per terminology rule) |
| **5 Conversational Design** | 9 sub-skills | **4 sub-skills** | 5-1 Conversational AI Flow Design ← former 5-1/5-2/5-5 (happy-path) · 5-2 Conversational Error & HITL Design ← former 5-3/5-4/5-6/5-7 (sad-path) · 5-4 Agentic Governance & Monitoring ← former 5-8 (Tier 2 interface) · 5-5 Multi-Agent System Orchestration ← former 5-9 (Tier 2 architecture; kept separate from 5-3 per work-type distinction) |
| **8 AI Experience Evaluation** | 9 sub-skills | **6 sub-skills** | 8-1 AI UX Evaluation Methods ← former 8-1/8-3 · 8-3 AI Red-Teaming & Edge Case Analysis ← former 8-2/8-5 · 8-4 AI Trust & Over-Reliance Measurement ← former 8-4/8-7 · 8-2 Synthetic Persona Testing ← former 8-6 · 8-5 Continuous AI UX Evaluation ← former 8-8 (Tier 2 DesignOps) · 8-6 ML-UX Metric Alignment ← former 8-9 (Tier 2 Strategy Consultant; ownership shifted from Architect to Strategy per Strategy & Analytics nature) |

Every former sub-skill is accounted for in the new structure. **Removed (purely): none.** Old cards preserved in `40_Archive/sub-skills-archives/2026-05-13-skill-{4,5,8}-consolidation/`. Per-skill mapping detail lives in the "Change Log" tables of each `_skill-matrix/N-*.md` file.

### Cascading Updates

Profile assignments, assessment instruments, and templates updated to reference new sub-skill anchors:
- `_documents/ai-profiles.md` — Practitioner profile rewritten for new Skill 4/5/8 sub-skill set; 8-6 ownership moved from AI Experience Architect → AI Strategy Consultant
- `_documents/ai-practitioner-self-assessment.md` — Spine + Expected updated
- `_documents/ai-practitioner-growth-plan.md` — anchors aligned
- `_documents/ai-artifact-quality-rubric.md` — rubric artifacts re-anchored

### Phase 1 Operational Documents Added (carry-over from 2026-05-12 work)

Four assessment / growth artifacts added to `_documents/`:

- `ai-practitioner-self-assessment.md` — Spine M1–M6 (6 mandatory anchors) + Expected ~24 + Optional Tier 2 basic 8; Compensation Rule for assessment
- `ai-practitioner-growth-plan.md` — 6–9 month growth roadmap (4 phases: Spine / Expected / Polish / Buffer)
- `ai-artifact-quality-rubric.md` — Confident / Partial / Gap criteria for 12 artifacts
- `ai-skill-assessment-framework.md` — Lens A (self) / Lens B (portfolio) / Lens C (RM sign-off) framework

### Vault Cleanup

- `_documents/_templates/` → **`_documents/templates/`** (leading underscore removed; matches export-folder convention)
- Sub-skill consolidation archives relocated: `_ready_to_levelup/sub-skills/_archive-*` → **`40_Archive/sub-skills-archives/`** (keeps `_ready_to_levelup/sub-skills/` clean for LevelUp portal export)
- Skill cards 4, 5, 6, 8 in `_ready_to_levelup/skills/` — archive-link paths refreshed to new locations
- `_skill-matrix/{4,5,6,8}.md` Change Log tables — explicit per-sub-skill mapping (`new X-Y ← former X-Z`) added so workgroup reviewers see the diff in one row

### Vault-Internal Doctrine (kept local; not in published repo)

Substantial revisions to operational doctrine, not visible in the git-tracked surface but listed here for milestone completeness:

- `CLAUDE.md` rewritten — current vault state, no-YAML policy, Novice→Expert taxonomy, Tier 1/Tier 2 scope, `log.md` introduced
- `log.md` — new Karpathy chronological pair to `index.md`; reverse-chronological one-line event stream for every meaningful vault event
- `memory.md` slimmed to live-state only (Active Projects · Open Loops · Vault State); Key Decisions migrated to `log.md`
- `wiki_rules/` revised: `conventions.md` deprecated (was mandating YAML + L1–L4); `terminology-immutability.md` refreshed with post-consolidation examples; `governance-escalation.md` sub-skill numbers re-aligned; `insight-protocol.md` marked dormant; `processing-protocol.md` updated to current destinations
- `wiki_rules/lint-protocol.md` — new user-triggered consistency scan (stale refs, orphans, broken links, terminology drift, cross-doc contradictions)
- `agents/gemini/GEMINI.md` rewritten for current doctrine; both Gemini files (root + agents/gemini/) now carry header comments explaining their distinct roles

### Why This Matters

The 4/5/8 consolidation makes the Skill 4 portfolio (SDD / AC / Tokens & MCP / CI-CD), Skill 5 portfolio (Flow / Error & HITL / Governance / Orchestration), and Skill 8 portfolio (Evaluation Methods / Edge Case / Trust / Synthetic / Continuous / ML-UX) salable to clients as coherent capabilities rather than 8–9 atomic competencies each. The Phase 1 operational documents close the assessment / growth loop — designers can now self-assess Spine + Expected, plan a 6–9 month path, and produce portfolio artifacts measurable against the Quality Rubric.

---

## [3.1] — 2026-05-12

### Repository Reorganization — Three-Folder Separation

Split the previously combined `_ready_to_levelup/` folder into three folders with distinct purposes so each audience touches only what's relevant to them.

| Folder | Purpose |
|---|---|
| **`_skill-matrix/`** *(new)* | AI Forward Workgroup baseline skill cards (preserved word-for-word) + a "Change Log" comparison table per file. Reference target for AI Forward Workgroup review — every principled deviation is argumented in-place. |
| **`_ready_to_levelup/`** *(narrowed)* | LevelUp portal export target. Only `skills/` and `sub-skills/`. Anything here gets re-exported to [levelup.epam.com](https://levelup.epam.com). |
| **`_documents/`** *(new)* | Operational wrappers — profiles, playbooks, sales materials, glossary, JDs, case studies. Not exported to LevelUp. Free to iterate. |

### `_skill-matrix/` — 9 New Reference Files

Created from the AI Forward Workgroup official versions (`40_Archive/20260511-wip-insights/_wip_skills/`). Each file preserves the original text verbatim except for the principled changes already in our adapted version. A "Change Log" table at the bottom of each file enumerates **what / before / after / reason** so every deviation is defensible in workgroup review.

Principled changes captured per skill:

- **Skill 1 (AI Literacy and Ethics)** — sub-skills `1-2 Algorithmic Risk Mapping` and `1-3 AI Transparency & Disclosure UX` moved to Skill 6 (UI-pattern execution scope).
- **Skill 2 (AI-Augmented Production)** — `2-1 AI-Assisted Visual Design` renamed to `2-1 AI Design Tools Mastery`.
- **Skill 3 (Prompt Design & Content Modeling → AI Prompt Engineering for Design)** — title renamed; `3-7 RAG Knowledge Taxonomy` renamed to `3-7 AI Information Architecture`.
- **Skill 4 (Design–Dev AI Collaboration)** — path updates only.
- **Skill 5 (Conversational Design)** — no skill-level changes (Practitioner profile expansion is noted but lives in `ai-profiles.md`).
- **Skill 6 (Trustworthy AI Design → AI Trust UX Patterns)** — title renamed; absorbs former `1-2`, `1-3`, `7-7`; `6-1` widened to "Algorithmic Risk & Bias Analysis"; `6-2` widened to "AI Transparency, Disclosure & Labeling"; `6-3` extended at Expert with back-end provenance infrastructure; former `6-8` consolidated into `6-1` Expert level.
- **Skill 7 (AI Feedback Signal Design → AI Feedback Loop Design)** — title renamed; `7-7 AI Data Provenance UX` removed (moved to Skill 6).
- **Skill 8 (AI Experience Evaluation)** — path updates only.
- **Skill 9 (AI Business Strategy & Service Design)** — sub-skills `9-2`, `9-3`, `9-9` consolidated into single `9-2 AI Business Value Identification` (Canvas-style upfront discovery); sub-skill IDs `9-3` and `9-9` intentionally vacated.

### `_documents/` — Operational Wrappers Moved

15 files / folders moved out of `_ready_to_levelup/` into `_documents/`:

- `ai-profiles.md`, `ai-skills-alignment-with-levelup-skill-matrix.md`, `glossary.md`, `scale-mapping.md`, `hr-level-to-ai-profile.md`
- `sales-one-pager.md`, `ai-toolset-by-profile.md`, `case-studies/`
- `ai-ready-self-assessment.md`, `jd-templates/`
- `first-week-on-ai-project.md`, `discovery-questions-template.md`, `constrained-mode-playbook.md`, `internal-selling-kit/`
- `ai-ready-4-week-training-plan.md`

Cross-references inside these files were rewritten to point at `../_ready_to_levelup/sub-skills/...` and `../_ready_to_levelup/skills/...` (previously `sub-skills/...` / `skills/...` or `../sub-skills/...` / `../skills/...`). Links between wrapper documents remained correct because their parallel structure was preserved.

### `_ready_to_levelup/` — Now Just the Export Target

`_ready_to_levelup/README.md` shrunk to a short stub: explains the folder is the LevelUp export target, lists `skills/` and `sub-skills/`, and points to `_documents/` for everything else.

### Root Updates

- `README.md` — rewritten for the new three-folder structure (v3.1 header); points to `_documents/README.md` as the entry point.
- `index.md` — folder map updated with the three folders and their distinct purposes.
- `.gitignore` — added `!_skill-matrix/` and `!_documents/` allow-paths so the new folders are tracked.

### Why This Matters

The previous `_ready_to_levelup/` folder mixed three audiences: AI Forward Workgroup reviewers (who care about principled diffs from their reference), LevelUp portal exporters (who only need the skill cards), and operators (who use the wrappers daily). The split makes each audience's surface area smaller and clearer, and makes the deviation argument legible at file level for workgroup review.

---

## [3.0] — 2026-05-11

### Three-Round Personas Review + Structural Overhaul

Driven by three rounds of persona evaluations (Design Director, Resource Manager, Lead Designer) of the matrix against real work scenarios (sales, hiring, PDP, project delivery). Score trajectory: 6.5 → 7.5 → 8.5 across Director and Lead; 6.0 → 7.5 for RM. Full reports:
- Round 2 — Personas Review — post-Phase-1 evaluation with implementation status
- Round 3 — Personas Review — post-Phase-1/2/3 evaluation with per-persona scoring trajectory and open loops

### Skill Renames

Three domain skills renamed to remove ambiguity and resolve conflicts with company LevelUp skills.

| Old name | New name | Reason |
|---|---|---|
| **Prompt Design & Content Modeling** | **AI Prompt Engineering for Design** | The company LevelUp matrix has a separate developer-facing "AI Prompt Engineering" skill. The "for Design" suffix disambiguates and removes the "Content Modeling" framing which Director Round 1 said "frightens UX designers". |
| **Trustworthy AI Design** | **AI Trust UX Patterns** | Skill 1 (AI Literacy and Ethics) owns the knowledge / policy / governance layer; Skill 6 now explicitly owns the **UI-pattern execution** layer. Clarifies the boundary Director Round 1 flagged as duplication. |
| **AI Feedback Signal Design** | **AI Feedback Loop Design** | "Signal" was ambiguous (UX research signal vs ML signal); flagged across Rounds 1 and 3. "Loop" is the industry-standard framing for the feedback-to-improvement cycle the skill covers. |

### Sub-Skill Consolidations

Six sub-skills consolidated into three to remove duplications:

- **Former 1-2 (Algorithmic Risk Mapping) + 6-1 (Algorithmic Bias Analysis) + 6-8 (Systemic Bias Auditing)** → **`6-1 Algorithmic Risk & Bias Analysis`**. Full proficiency curve from Novice recognition through Expert audit framework design. AI-Ready Mandatory anchor.
- **Former 1-3 (AI Transparency & Disclosure UX) + 6-2 (AI Disclosure & Labeling)** → **`6-2 AI Transparency, Disclosure & Labeling`**. Single skill covering regulatory baseline + design system implementation. AI-Ready Mandatory anchor.
- **Former 7-7 (AI Data Provenance UX)** → absorbed into **`6-3 AI Provenance & Citations` Expert level**. Back-end provenance infrastructure consolidated with user-facing citation UX.

Additional individual renames (continuing from v2.4 work):
- **`2-1 AI-Assisted Visual Design` → `2-1 AI Design Tools Mastery`** (closer to classic UX/UI Design Tools Mastery)
- **`3-7 RAG Knowledge Taxonomy` → `3-7 AI Information Architecture`** (removes ML jargon)
- **`9-2 AI Business Impact Mapping` + `9-3 AI Business Case Development` + `9-9 AI Value Proposition Design`** → **`9-2 AI Business Value Identification`** (single Canvas-style upfront discovery skill)

Sub-skill count: 82 (v2.4) → 76 (v3.0).

### Profile Matrix Restructure (`ai-profiles.md`)

- Added **"Scope of Adoption — 2026"** section at the top: AI-Ready (all designers), AI Practitioner (selective), Tier 2 (Future Roadmap, not active 2026).
- Tier 2 specialist profiles (DesignOps, Architect, Strategist, Content Strategist, Researcher Overlay) moved into explicit **"Future Roadmap"** section at the bottom of the file.
- **AI-Ready Mandatory** restructured: now spans Skill 1 + Skill 6 — `1-1 AI Capability Literacy` + `6-1 Algorithmic Risk & Bias Analysis` + `6-2 AI Transparency, Disclosure & Labeling`. Skill 6 is no longer Tier 2-only.
- **AI-Ready Optional** extended: `4-1 Machine-Readable Design Specs` moved from Practitioner-only to AI-Ready Optional (Awareness level). Closes handoff gap for dev teams on AI coding tools.
- **AI Practitioner Skill 5** extended from Awareness-only to Applied with sub-skills `5-1` through `5-6` at Intermediate (Intent Mapping, Conversational Flow, Error States, Graceful Refusal, Latency & Progress UX, HITL Design). Closes the fintech-chatbot gap that previously required hiring a Tier 2 Content Strategist.
- **Team Lead Designer Skill 5** at Advanced — inherits Practitioner sub-skills at the L4 classic Conversational UX depth.

### Operational Wrappers — 14 New Documents

Documents that translate the matrix into operational toolkits for specific audiences.

**For sales / client-facing:**
- `sales-one-pager.md` — 15-minute client-facing overview
- `ai-toolset-by-profile.md` — tools × profiles × project types matrix (12 EPAM-supported tools: Figma AI, Figma Make, Midjourney, Adobe Firefly, Lovable, Builder.io, Locofy, Voiceflow, Cursor, VS Code, Claude Code, CodeMie)
- `case-studies/` — three anonymized cases (Discovery / New Features / AI Transformation)

**For HR / hiring / PDP:**
- `ai-ready-self-assessment.md` — 14 yes/no checklist + manager review walkthrough for annual AI-Ready certification (~15 + 10 min per designer, scalable to 50+/cycle)
- `jd-templates/` — AI-Ready and AI Practitioner JD overlay templates for hiring on top of standard HR titles

**For project delivery:**
- `first-week-on-ai-project.md` — 5-day Practitioner playbook for Day 1 on a new AI engagement
- `discovery-questions-template.md` — 15 probing questions for Day 1 kickoff with PM / BA / engineering lead
- `constrained-mode-playbook.md` — playbook for classic / regulated projects where AI is restricted (three scenarios)
- `internal-selling-kit/` — objection map (BA / dev / PM / QA / leadership) + 5-minute Sprint 1 framing script

**For self-learning:**
- `ai-ready-4-week-training-plan.md` — self-paced 4-week learning roadmap (classic projects first → AI-native products)

**Cross-cutting reference:**
- `glossary.md` — 50+ AI / regulatory / technical terms with one-liner definitions
- `scale-mapping.md` — three proficiency scales reconciled (AI Matrix Awareness/Applied/Systemic ↔ Sub-Skill Card Novice/Intermediate/Advanced/Expert ↔ classic LevelUp L1–L5)
- `hr-level-to-ai-profile.md` — A1–A5 → AI profile per-grade table
- `ai-skills-alignment-with-levelup-skill-matrix.md` — 16 same-job pairs of classic LevelUp design skills ↔ AI skills/sub-skills

### README Rewrite — Role-Based Entry Points

`_ready_to_levelup/README.md` rewritten with **"Start Here — Pick Your Role"** section. Five role-anchored 30-minute reading paths: Design Director, Resource Manager, Lead Designer / Practitioner, Designer growing toward AI-Ready, Architect / curator. Removes the "many documents — where to start?" pain.

Root `README.md` updated to v3.0 reflecting the new structure and pointing to `_ready_to_levelup/README.md` as the entry point.

### Archive

`_wip_insights/` (203 files: working drafts, profile files, intermediate matrices, SDLC mapping iterations, classic and design skill alignment analyses) archived to `40_Archive/20260511-wip-insights/`. `_ready_to_levelup/` is now the single source of truth.

---

## [2.4] — 2026-05-08

### Repository Structure Refactor

Three core folders renamed to make the publish-vs-WIP distinction explicit:

| Old name | New name | Meaning |
|---|---|---|
| `wiki_levelup/` | `_ready_to_levelup/` | Portal-ready skill cards — final output, publish from here |
| `wiki_insights/` | `_wip_insights/` | Synthesized analysis — work in progress |
| `wiki_domain/` | `_wip_insights/_wip_skills/` | Atomic skill source files — work in progress |

Underscore prefix makes WIP folders sort to the top in file browsers. All internal cross-references, `.gitignore`, `CLAUDE.md`, `index.md`, and `README.md` updated to reflect new paths.

`README.md` rewritten: leads with `_ready_to_levelup/` portal cards, then designer profiles, then WIP working documents — so visitors reach the final output without reading source drafts.

---

### Skill Renames — Company LevelUp Conflict Resolution

Four domain skills renamed to avoid naming conflicts with existing company LevelUp portal skills. Detailed rationale for each decision is in `40_Archive/20260508-design-ai-skill-matrix-alignment-changelog.md`.

| Old name | New name | Reason |
|---|---|---|
| **AI Fundamentals** | **AI Literacy and Ethics** | "AI Fundamentals" too generic; "Responsible AI" suffix would have conflicted with company's planned "Responsible AI" skill. "AI Literacy" is the official EU AI Act Article 4 statutory term. "Ethics" follows OECD/UNESCO convention (literacy before ethics). |
| **Context Engineering** | **Prompt Design & Content Modeling** | Exact name conflict — company already has a published "Context Engineering" skill (ML/engineering focus: RAG pipelines, vector stores, agent orchestration). "Prompt Design" signals the designer audience. "Content Modeling" is an established UX/content strategy term (Rachel Lovinger, A List Apart, 2012). "Content Architecture" was rejected: not established in NNGroup, Google Design, or Microsoft Design vocabulary. |
| **AI Safety & Trust UX** | **Trustworthy AI Design** | "AI Safety" exactly matched company's published "AI Safety" skill (technical research focus: alignment, robustness, corrigibility). "Trustworthy AI" is the dominant vocabulary in Google PAIR, IxDF, and EU AI Act for the design-side framing of this domain. All 9 sub-skills verified — no internal naming conflicts. |
| **AI Data Packaging & Feedback** | **AI Feedback Signal Design** | "Data Packaging" is not established UX vocabulary. "AI Feedback Loop Design" was rejected — sub-skill 7-5 is named "AI-Driven Feedback Loops", and the parent name must not cannibalize sub-skill vocabulary. "Signal" is anchored in Google PAIR's "Feedback + Control" chapter; IBM CHI 2024 research confirmed the territory spans feedback mechanisms + annotation + observability with no single competing name in company skills. |

**Skill 9 — kept as-is.** "AI Business Strategy & Service Design" was analyzed for proximity to company skills "AI Strategy" and "AI Strategy and Leadership". Verdict: not an exact match conflict — "Business" and "& Service Design" sufficiently differentiate scope. Disambiguation note added to both `_wip_insights/_wip_skills/` and `_ready_to_levelup/` descriptions directing users to the company strategy skills for organizational leadership topics.

All renames propagated across 200+ files: domain cards, portal cards, 82 sub-skill backreferences, profile tables, `ai-profiles.md`, `_wip_documents/20260508-sdlc-skill-mapping.md`, `_wip_insights/` files, and both README files.

---

## [2.3] — 2026-05-06

### New Files
- `_wip_insights/_profiles/profile-team-lead.md` — promoted from implicit to explicit profile file
- `_wip_insights/_profiles/extension-researcher.md` — overlay profile for AI-Augmented Researchers
- `_wip_insights/_wip_skills/sub-skills/2-10-ai-behavioral-prototyping.md` — new sub-skill: modeling AI feature logic through structured prototype artifacts (M1:02)
- `_wip_insights/_wip_skills/sub-skills/3-11-semantic-utility-assessment.md` — new sub-skill (M1:03)

### Team Lead Restructure
- Reframed Team Lead as **"Practitioner + Leadership"** — no skill regression from Practitioner
- M1:02 AI-Augmented Production: Awareness → **Applied** (full Practitioner proficiency retained)
- M1:04 Design-Dev AI Collab: Awareness → **Applied** (full Practitioner proficiency retained)
- Updated focus statement: quality gatekeeping, operational strategy, Tier 2 Fallback Owner

### AI Practitioner Updates
- M1:02: added 2-10 AI Behavioral Prototyping at Applied
- M1:04: Awareness → **Applied** (4-1 Machine-Readable Design Specs)
- M2:05: added new row — 5-7 AI Transfer of Control (ToC) at Awareness

### AI-Ready Updates
- M2:05: added 5-3 AI Error State Design
- M2:06: added 6-6 Defensive AI Design

### AI DesignOps Updates
- M2:07: Awareness → **Applied**
- Added 7-1 Explicit AI Feedback UI as required sub-skill
- Added Loopback UX ownership to focus statement

### Sub-skill Updates
- `5-6 Human-in-the-Loop (HITL) Design` — broadened from "conversations-only" to all AI output validation workflows; added semantic boundary table with cross-refs to 7-4 (RLHF) and 7-6 (Data Annotation)
- `4-7 AI-Augmented CI/CD Workflows` — added DesignOps vs Engineering scope note
- `4-8 AI Agent Coding Workflows` — added DesignOps vs Engineering scope note
- `5-3 AI Error State Design` — added Content Strategist vs UX scope note
- `5-5 AI Latency & Progress UX` — added Content Strategist vs UX scope note

---

## [2.2] — 2026-05-05

### New Files
- `_wip_insights/_profiles/extension-researcher.md` — AI-Augmented Researcher overlay (added research-constrained environment scope note)
- `_wip_insights/_wip_skills/sub-skills/3-11-semantic-utility-assessment.md`

### New Structural Documents (vault-only, not published)
- `_wip_insights/_wip_documents/20260508-maturity-runway.md` — Stage 0→3 adoption sequence for zero-maturity teams
- `wiki_rules/governance-escalation.md` — escalation rules, red-line triggers, legacy stack blockers, closed-domain scaffolding

### Matrix Additions
- Added **Scope of Application** section to skill-matrix.md — Workflow AI vs Product AI distinction, activation rules for M2:05 and M2:06

### AI Content Strategist
- Added M2:05 Semantic Layer scope note

### AI Practitioner
- M1:03: added co-ownership note for M3:08 AI Experience Evaluation

### AI-Ready
- Added 5-3 AI Error State Design and 6-6 Defensive AI Design

### AI DesignOps
- Added Loopback UX ownership note

---

## [2.1] — 2026-05-03 (internal)

Initial version with:
- 9 skill domains, 81 sub-skills
- 6 role profiles (AI-Ready, Practitioner, Team Lead, DesignOps, Architect, Content Strategist, Strategy Consultant)
- Global Proficiency Matrix in `_wip_insights/_wip_documents/20260508-ai-profiles.md`
- Two-Tier role model established

---

## [2.0] — 2026-04-28

Source: Skill Matrix V2 (updated).md — initial import into structured vault format.
