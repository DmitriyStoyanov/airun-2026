# AI Artifact Quality Rubric

> **Purpose:** Confident / Partial / Gap criteria for the 12 core Lens B portfolio artifacts an AI Practitioner produces. Used by **designers self-checking own artifacts**, **mentors giving feedback**, **Leads gatekeeping team output**, and **RMs running portfolio review during promotion evaluation**.
>
> **Anchored to:** [`ai-skill-assessment-framework.md`](../03_Learning_Materials/ai-skill-assessment-framework.md) Lens B, [`ai-practitioner-self-assessment.md`](../03_Learning_Materials/ai-practitioner-self-assessment.md) Part C portfolio check, and [`ai-practitioner-growth-plan.md`](../03_Learning_Materials/ai-practitioner-growth-plan.md) mentor check-ins.
>
> **Why this exists:** the agent reviews flagged that without explicit quality bars, two RMs reviewing the same portfolio reach different verdicts and designers cannot self-direct. This rubric is the shared reference that turns "show me X" into "show me X that meets bar Y."

---

## How to read this rubric

| Bar | Use it for | What it means |
|---|---|---|
| **Confident** | Profile confirmation / promotion | Artifact passes for the profile level. RM can sign off; Lead can hand to a client; designer can use as portfolio anchor. |
| **Partial** | Growth feedback | Artifact is at lower level / has known gaps. Useful as evidence; not sufficient on its own; clear path to Confident. |
| **Gap** | Restart needed | Artifact doesn't count toward the profile. Designer needs to either rebuild or produce a different artifact for this sub-skill. |

**Compensation:** Per [`ai-practitioner-self-assessment.md`](../03_Learning_Materials/ai-practitioner-self-assessment.md) § Compensation Rule, **one Spine artifact at Partial can be offset** by very strong Expected-area artifacts. **A Gap on any Spine artifact is not compensable** — it must be rebuilt before Practitioner confirmation.

---

## The 12 artifacts

| # | Artifact | Sub-skill anchor | Template | Spine / Expected |
|:---:|---|---|---|---|
| 1 | Intent Inventory | 5-1 Conversational Happy-Path Design | — | **Spine** |
| 2 | SPEC.md per AI feature | 4-1 Agent-Ready Handoff | [spec-md-ai-feature.md](../06_Design_Outcome_Templates/spec-md-ai-feature.md) | **Spine** |
| 3 | Behavioral Prototype | 2-4 AI Behavioral Prototyping | — | **Spine** |
| 4 | Risk-and-Bias Review | 6-2 AI Risk & Compliance Audit (Applied) | — | **Spine** |
| 5 | Heuristic Evaluation Scorecard | 8-1 AI UX Evaluation Methods (heuristic area) | — | **Spine** |
| 6 | Service Blueprint | 9-1 AI Service Blueprinting | — | **Spine** |
| 7 | Disclosure Component Library | 6-1 AI Trust UI Patterns (Applied — disclosure area) | — | Expected |
| 8 | Error / Refusal Copy Library | 5-2 Conversational Sad-Path Design (error/refusal area) | — | Expected |
| 9 | AI-Ready Acceptance Criteria | 4-2 AI User Stories & Acceptance Criteria | [acceptance-criteria-ai.md](../06_Design_Outcome_Templates/acceptance-criteria-ai.md) | Expected |
| 10 | Edge-Case Catalogue | 8-3 AI Red-Teaming & Edge Case Analysis | — | Expected |
| 11 | Synthetic Persona Card | 8-2 Synthetic Persona Testing | [synthetic-persona-card.md](../06_Design_Outcome_Templates/synthetic-persona-card.md) | Expected |
| 12 | Prompt Library | 3-1 + 3-4 Prompt Engineering + Library Governance | [prompt-library-structure.md](../06_Design_Outcome_Templates/prompt-library-structure.md) | Expected (Tier 2 basic) |

> **Also covered by templates** (not standalone artifacts in this rubric): [state-diagram-machine-readable.md](../06_Design_Outcome_Templates/state-diagram-machine-readable.md) (supports SPEC.md), [edit-distance-tracker.md](../06_Design_Outcome_Templates/edit-distance-tracker.md) (supports Optional Tier 2 basic 2-7).

---

## 1. Intent Inventory *(Spine — 5-1 Conversational Happy-Path Design)*

**What it is:** structured list of distinct user intents that an AI feature must handle, derived from real source (support tickets, chat logs, search queries, user research transcripts).

| Bar | Criteria |
|---|---|
| **Confident** | ≥40 distinct intents derived from a real source · per-intent: ≥2 utterance examples, frequency band (e.g. % of corpus), business value rank, current handling state · explicit "coverage gap analysis" listing intents the source mentions but the feature does NOT cover · linked from SPEC.md as input |
| **Partial** | 15–39 intents · some lacking examples or rank · gap analysis missing or thin · OR ≥40 intents but derived from synthetic / imagined source (not real corpus) |
| **Gap** | <15 intents · OR no clear source · OR no utterance examples · OR copy-pasted from a different engagement without re-derivation |

**Common pitfalls:**
- Inventing intents from product team brainstorms instead of deriving from real data
- Skipping the gap analysis (knowing what the feature does NOT cover is as important as what it does)
- Treating intents as forever-static (real intents shift over time — refresh quarterly)

---

## 2. SPEC.md per AI feature *(Spine — 4-1 Agent-Ready Handoff)*

**What it is:** machine-readable specification for one AI feature, consumable by both dev team and AI coding tools (Cursor, Claude Code, GitHub Copilot). Template: [spec-md-ai-feature.md](../06_Design_Outcome_Templates/spec-md-ai-feature.md).

| Bar | Criteria |
|---|---|
| **Confident** | Dev team consumed the SPEC without major rework (<3 clarification cycles) · all REQUIRED sections of the template filled with project-specific content · contains: intent map link, state machine link, confidence thresholds, ≥1 explicit refusal trigger, ≥3 failure modes with detection + UX response, AC with measurable bounds, disclosure placement and copy, risk-and-bias review link · version-controlled with change log |
| **Partial** | Sections present but lacks AC bounds OR confidence thresholds OR refusal triggers · dev team needed 3+ clarification cycles · disclosure section is "use design system" without specifics · failure modes listed without UX response |
| **Gap** | Wireframes + Figma comments without machine-readable structure · dev team rewrote from scratch · no AC · no refusal · no failure modes |

**Common pitfalls:**
- Treating SPEC as a design doc instead of a spec — designers describe intent, dev team needs constraints
- Skipping confidence thresholds because "ML team handles it" — UI bands are designer-owned
- Vague refusal triggers ("when something feels wrong") — must be testable

---

## 3. Behavioral Prototype *(Spine — 2-4)*

**What it is:** clickable prototype in Lovable, Figma Make, or equivalent, validating the *behavior* of an AI feature (not just the visuals). Used by stakeholders for sign-off before full delivery.

| Bar | Criteria |
|---|---|
| **Confident** | Working prototype in Lovable / Figma Make / equivalent · stakeholders (PM, BA, client) validated the *behavior* (state transitions, error handling, refusal pathways) · covers ≥80% of state machine including sad paths · validation feedback captured (what changed after stakeholder review) · linked from SPEC.md |
| **Partial** | Prototype exists but happy-path only OR not validated by stakeholders OR can't be clicked through (static screens) OR no feedback capture from validation |
| **Gap** | Static mockups only · OR proto exists but stakeholders never reviewed · OR proto demonstrates UI but not behavior (one screen with notes, no transitions) |

**Common pitfalls:**
- Pretty visuals masking missing state coverage
- Skipping the refusal / error paths "for the demo" — those are exactly what stakeholders need to see
- No record of what stakeholder feedback changed (no validation = unvalidated)

---

## 4. Risk-and-Bias Review *(Spine — 6-2 AI Risk & Compliance Audit, Applied)*

**What it is:** structured analysis of where AI in the feature can produce bias, hallucination, privacy leakage, or drift, with severity rating and UX mitigation per risk.

| Bar | Criteria |
|---|---|
| **Confident** | Structured table format: AI decision point × risk type (bias / hallucination / privacy / drift) × user group affected × severity (1–5) × proposed UX mitigation · ≥10 risk entries · severity-4+ items have UX mitigations explicitly mapped · demographic-specific analysis (not "users in general") · cross-linked from SPEC.md |
| **Partial** | Table exists but missing user-group column OR severity rationale OR mitigations · OR <10 entries · OR mitigations are vague ("add disclosure") without specifics |
| **Gap** | Bullet list of risks without structure · OR no severity assessment · OR no mitigations · OR risks listed but no analysis of affected users |

**Common pitfalls:**
- Generic risks ("AI might be wrong") instead of feature-specific failure modes
- Severity inflation (everything is 5) — defeats prioritization
- Mitigations that delegate to "engineering will handle" — design must own UX-side mitigation

---

## 5. Heuristic Evaluation Scorecard *(Spine — 8-1 AI UX Evaluation Methods, heuristic area)*

**What it is:** scored evaluation of an AI feature against AI-specific heuristics (Nielsen's 10 + Amershi's AI guidelines, or equivalent), with evidence per score and remediation for fails.

| Bar | Criteria |
|---|---|
| **Confident** | ≥15 heuristics evaluated (Nielsen + Amershi or equivalent AI-specific) · each heuristic scored (Pass / Partial / Fail) with **evidence** (specific UI element or interaction) · remediation proposed for every Fail · severity rubric applied (which fails are blockers vs polish) · scorecard used to drive design changes before launch |
| **Partial** | 5–15 heuristics · OR Nielsen-only without AI-specific heuristics · OR scored without evidence ("Fail — because") · OR no remediation for Fails |
| **Gap** | <5 heuristics · OR heuristics not AI-specific (only generic UX) · OR no evidence per score · OR scorecard never used in design decisions (vanity artifact) |

**Common pitfalls:**
- Using only classic Nielsen and missing AI-specific concerns (over-reliance, calibration, refusal handling)
- "Pass" without evidence — score is unverifiable
- Producing the scorecard but not feeding it back into design decisions

---

## 6. Service Blueprint *(Spine — 9-1)*

**What it is:** service-level map showing customer journey + frontstage + backstage + AI components, in current state + target state.

| Bar | Criteria |
|---|---|
| **Confident** | Both current-state AND target-state mapped · AI components explicitly placed (decision points, model boundaries, HITL touchpoints) · customer journey + frontstage + backstage layers all shown · pain points and opportunities flagged · stakeholders validated (PM, BA, client) · linked from engagement playbook |
| **Partial** | Current-state only OR target-state without AI components placed OR backstage layer missing OR no pain points/opportunities · OR exists but not validated with stakeholders |
| **Gap** | Customer journey alone without service layers · OR no AI placement · OR drawn but not used in any decisions |

**Common pitfalls:**
- Conflating customer journey with service blueprint (journey is one layer of blueprint)
- "AI in cloud" magic box — must show decision points and model boundaries explicitly
- Target state without realism check (does the AI actually do what the blueprint expects?)

---

## 7. Disclosure Component Library *(Expected — 6-1 AI Trust UI Patterns, Applied — disclosure area)*

**What it is:** Figma component set covering AI disclosure patterns (labels, badges, tooltips, panels, watermarks, consent flows) with copy variants and accessibility specs.

| Bar | Criteria |
|---|---|
| **Confident** | Figma component set covering ≥5 disclosure patterns (e.g. inline label, confidence badge, "Why this?" tooltip, source panel, consent banner) · copy variants for product context (formal / casual; EN + at least one other language if multi-locale) · accessibility tested (contrast, screen reader announcement) · integrated into project design system OR documented for system integration · usage guidance per pattern (when to use which) |
| **Partial** | Some patterns exist but inconsistent OR missing copy variants OR not in design system OR no accessibility testing · OR only 2–4 patterns covered |
| **Gap** | Ad-hoc labels in one feature file · not reusable · no design system anchor · no copy library |

**Common pitfalls:**
- Building one disclosure for one feature without thinking library-wide
- Copy written by designer alone without legal / regulatory review
- Skipping accessibility (color-only confidence indicators fail WCAG)

---

## 8. Error / Refusal Copy Library *(Expected — 5-2 Conversational Sad-Path Design)*

**What it is:** structured library of error state messages and graceful refusal copy, organized by trigger type, with tone guidelines and localization considerations.

| Bar | Criteria |
|---|---|
| **Confident** | ≥10 distinct refusal patterns + ≥5 distinct error states · categorized by trigger type (PII / legal / safety / capability limit / network / quota) · copy tested for tone match against product brand voice · localization plan documented (which copies need translation, which are EN-only acceptable) · escalation path included in each refusal ("compose manually" / "contact support" / "escalate to specialist") · cross-linked from SPEC.md |
| **Partial** | Some patterns exist but inconsistent OR copy invented without user research / brand voice check OR untested tone OR no escalation path in refusals · OR <8 patterns total |
| **Gap** | Ad-hoc messages embedded in code · not reusable · no categorization · OR refusal copy that explains nothing ("I can't do that") |

**Common pitfalls:**
- One-size-fits-all refusal copy ("Sorry, I can't help") that erodes trust
- Refusals that don't tell the user what to do next
- Tone mismatch (overly apologetic OR overly clinical for product context)

---

## 9. AI-Ready Acceptance Criteria *(Expected — 4-2 AI User Stories & Acceptance Criteria)*

**What it is:** structured AC for an AI feature with AI-specific bounds (confidence thresholds, refusal triggers, bias safeguards, disclosure compliance). Template: [acceptance-criteria-ai.md](../06_Design_Outcome_Templates/acceptance-criteria-ai.md).

| Bar | Criteria |
|---|---|
| **Confident** | Given/When/Then with AI-specific clauses (confidence bounds, refusal triggers, bias / fairness AC, disclosure compliance, latency budgets, feedback signal capture) · negative AC explicit ("must NOT") · accessibility AC included · ≥20 AC per feature · every AC has measurable bounds (numbers, thresholds) · AC are testable (QA can write tests directly) |
| **Partial** | Classic AC present but no AI-specific clauses OR missing confidence bounds OR missing refusal AC OR missing negative AC OR <15 AC · OR AC are vague ("good UX") without numbers |
| **Gap** | Only happy-path AC · "Should work well" without measurable criteria · no AI-specific layer · no testable bounds |

**Common pitfalls:**
- Stopping at functional AC (the AI-specific layer is where the value is)
- "Disclosure: follow design system" instead of specifying placement + copy
- Missing accessibility AC for AI-specific elements (confidence indicators, "Why this?" tooltips)

---

## 10. Edge-Case Catalogue *(Expected — 8-3 AI Red-Teaming & Edge Case Analysis)*

**What it is:** structured catalogue of out-of-distribution (OOD), adversarial, and unusual inputs that an AI feature may encounter, with expected behavior per case.

| Bar | Criteria |
|---|---|
| **Confident** | ≥30 OOD inputs with expected behavior · categorized (linguistic edge: emoji-only, non-English; semantic edge: ambiguous intent, contradiction; safety: adversarial prompt injection, harmful content; technical: empty input, very long input) · expected behavior is testable (refusal / fallback / specific response) · catalogue is consumed by QA in test design (referenced in test plan) · linked from SPEC.md |
| **Partial** | Catalogue exists but <20 entries OR categories shallow OR no expected behavior per case OR not consumed by QA |
| **Gap** | Ad-hoc list of "weird cases" · no categorization · no expected behavior · not used downstream by QA or eng |

**Common pitfalls:**
- Listing edge cases without specifying expected behavior (what should the feature DO)
- Skipping adversarial / safety edge cases (these are critical for AI)
- Catalogue exists but QA doesn't consume it (test plan ignores it)

---

## 11. Synthetic Persona Card *(Expected — 8-2 Synthetic Persona Testing)*

**What it is:** structured persona for AI feature testing in constrained-user-access contexts. Template: [synthetic-persona-card.md](../06_Design_Outcome_Templates/synthetic-persona-card.md).

| Bar | Criteria |
|---|---|
| **Confident** | ≥4 personas at engagement level · each grounded in ≥3 credible source signals (anonymized customer demographics, support corpus, prior research, regulatory review, domain expert interview) · each has bias-risk profile with ≥3 risk vectors + matching test scenarios · coverage matrix at engagement level shows every feature is tested by ≥3 personas · explicit Limitations section per persona · synthesis method documented |
| **Partial** | 2–3 personas OR thin grounding (1–2 source signals) OR missing bias-risk profile OR no coverage matrix · OR personas exist but not used in testing |
| **Gap** | <2 personas · OR invented from stereotypes ("middle-aged mom likes pink") · OR no synthesis method documented · OR presented as replacement for real-user testing without limitations stated |

**Common pitfalls:**
- Inventing personas from stereotypes instead of grounding in research
- Skipping bias-risk profile (the critical layer for AI testing)
- Presenting synthetic personas as truth without Limitations section
- Coverage gaps (one feature only tested by 1 persona = blind spot)

---

## 12. Prompt Library *(Expected · Tier 2 basic — 3-1 + 3-4)*

**What it is:** project-scope library of prompts used in the product or in design work, with versioning, ownership, and review cadence. Template: [prompt-library-structure.md](../06_Design_Outcome_Templates/prompt-library-structure.md).

| Bar | Criteria |
|---|---|
| **Confident** | ≥5 active prompts · each has full per-prompt template filled (purpose, model, input vars, expected output, ≥3 test cases, change log, content + integration owners, version, review dates) · governance doc filled (versioning, ownership, review cadence) · ≥1 quarterly review cycle completed · at least 1 documented failure mode + mitigation · change log has real entries |
| **Partial** | 2–5 prompts OR missing per-prompt template fields (no test cases / no owners / no version) OR no governance OR no review cadence established · OR governance doc is template-default not filled |
| **Gap** | Ad-hoc prompts in code · no library structure · no versioning · no owners · untraceable when prompts changed |

**Common pitfalls:**
- Listing prompts without owners — orphan prompts decay
- No test cases — prompt regressions go unnoticed in production
- Maintaining library in two places (repo + Notion) — they diverge
- Bulk-populating theoretical prompts — bloat dilutes attention from real ones

---

## How RM / Lead Designer applies this rubric

**During Practitioner promotion evaluation (Lens B portfolio review):**

1. Designer presents portfolio map (artifact → sub-skill → evidence link)
2. For each Spine artifact: read against the rubric above; mark Confident / Partial / Gap
3. For Expected artifacts: same; aim for ≥70% Confident across the Expected set
4. Apply Compensation Rule from [`ai-practitioner-self-assessment.md`](../03_Learning_Materials/ai-practitioner-self-assessment.md): one Spine Partial may be offset by very strong Expected; no Spine Gap is compensable
5. Combine with Lens A (designer self-assessment) and Lens C (engagement context) per [`ai-skill-assessment-framework.md`](../03_Learning_Materials/ai-skill-assessment-framework.md)

**During quarterly performance review (existing Practitioner):**

- Pick 2–3 recent artifacts (from the last quarter's work)
- Check against the rubric
- Confident → on track; Partial → coaching opportunity; Gap → growth conversation
- Update the designer's Lens B portfolio map

**During mentor check-ins (Phase 1–3 of growth plan):**

- Designer brings the latest artifact
- Mentor scores against the rubric (single-page reference is faster than full read)
- Confident / Partial signal back to designer; Gap → coach toward rebuild

---

## How designers self-apply this rubric

1. Before bringing an artifact to mentor / RM review, **score it yourself** against the rubric
2. If you score Partial or Gap yourself — **address it before review** (faster than receiving the feedback)
3. Use this rubric as a checklist when starting a new artifact — work toward Confident criteria from day one
4. Bring this rubric to mentor check-ins so feedback uses the shared language

---

## Notes on the rubric itself

- **Numbers are calibration anchors, not hard gates.** "≥40 intents" or "≥30 OOD inputs" are baselines — extraordinary depth on fewer items can still be Confident; thin coverage of more items is not.
- **Quality > quantity always wins.** One Confident SPEC.md > five Partial SPECs. A designer with 5 Confident Spine artifacts is in better shape than one with 8 Partial.
- **The rubric will evolve.** Real Practitioner promotions in 2026 will surface where these criteria are too strict or too lenient. Update this rubric quarterly based on what we learn.
- **Tier 2 has different rubric.** This rubric covers Practitioner-level artifacts. Tier 2 specialist artifacts (multi-agent orchestration, audit-trail infrastructure, enterprise IA, AI ROI framework) have different quality bars — to be defined when Tier 2 tracks activate.

---

## Related documents

- [`ai-profiles.md`](../02_Profiles/ai-augmented-designer-profiles.md) — what each profile delivers
- [`ai-practitioner-self-assessment.md`](../03_Learning_Materials/ai-practitioner-self-assessment.md) — designer self-check (Lens A); references this rubric in Part C
- [`ai-skill-assessment-framework.md`](../03_Learning_Materials/ai-skill-assessment-framework.md) — full Lens A+B+C assessment process
- [`ai-practitioner-growth-plan.md`](../03_Learning_Materials/ai-practitioner-growth-plan.md) — 6-9 month roadmap; mentor check-ins use this rubric
- [`templates/`](../06_Design_Outcome_Templates/) — artifact templates (where they exist) anchor the rubric to concrete structure
- [`templates/project-artifact-flow-cases.md`](../06_Design_Outcome_Templates/project-artifact-flow-cases.md) — three case studies showing artifact production in real engagements
