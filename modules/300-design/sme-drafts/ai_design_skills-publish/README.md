# AI Design Skills — Knowledge Base

**Version:** 3.2 | **Status:** Active

Developed by EPAM UXD AI Forward Workgroup. Author: Kostiantyn Hladkov

A structured competency framework for upskilling UX design teams into AI-augmented roles. Built for publication on the [LevelUp portal](https://levelup.epam.com).

---

## Folder Structure

```
/
  ├── _skill-matrix/                                ← Clean skill reference (AI Forward Workgroup baseline)
  │   ├── 1-ai-literacy-and-ethics.md               ← + "Change Log" table per file
  │   ├── 2-ai-augmented-production.md
  │   ├── … (9 files total)
  │   └── 9-ai-business-strategy.md
  ├── _ready_to_levelup/                            ← LevelUp portal export target — only what gets published
  │   ├── README.md                                 ← Pointer (this folder = portal export only)
  │   ├── skills/                                   ← 9 AI macro-skill cards
  │   └── sub-skills/                               ← 45 sub-skill cards (post-consolidation)
  ├── _documents/                                   ← Operational wrappers — not exported to LevelUp
  │   ├── README.md                                 ← Role-based entry points (Director / RM / Lead / Designer)
  │   ├── glossary.md                               ← 50+ AI / regulatory / technical terms
  │   ├── 02_Profiles/                              ← Designer profile matrix + Job Description overlays
  │   │   ├── ai-augmented-designer-profiles.md     ← Profile matrix + 2026 Scope of Adoption + Future Roadmap
  │   │   ├── ai-ready-designer.md                  ← Job Description overlay for AI-Ready role
  │   │   └── ai-practitioner-designer.md           ← Job Description overlay for AI Practitioner role
  │   ├── 03_Learning_Materials/                    ← Assessments, growth plans, alignment matrix
  │   │   ├── ai-skills-alignment-with-levelup-skill-matrix.md  ← 16 same-job pairs (classic ↔ AI)
  │   │   ├── ai-skill-assessment-framework.md      ← Lens A / B / C assessment framework
  │   │   ├── ai-ready-self-assessment.md           ← Annual review checklist + manager walkthrough
  │   │   ├── ai-practitioner-self-assessment.md    ← Spine M1–M6 + Expected ~24 + Optional Tier 2 basic 8
  │   │   ├── ai-ready-4-week-training-plan.md      ← Self-paced learning roadmap
  │   │   └── ai-practitioner-growth-plan.md        ← 6–9 month growth roadmap
  │   ├── 04_Playbooks/                             ← Operational guides for project delivery
  │   │   ├── first-week-on-ai-project.md           ← 5-day Practitioner playbook
  │   │   ├── playbook-for-classic-and-regulated-projects.md  ← Classic / regulated project guidance
  │   │   ├── ai-toolset-by-designer-profile.md     ← Tools × profiles × project types
  │   │   ├── ai-project-discovery-questions.md     ← Day 1 kickoff probe
  │   │   └── requirements-to-ai-artifacts.md       ← Confident / Partial / Gap criteria per artifact
  │   ├── 05_Sales/                                 ← Client-facing and commercial materials
  │   │   ├── ai-augmented-designers-capability-overview.md  ← 15-min client-facing overview
  │   │   └── Internal_Selling_Kit/                 ← Objection map + Sprint 1 framing script
  │   ├── 06_Design_Outcome_Templates/              ← Artifact templates (SPEC.md, AC, persona card, …)
  │   └── 07_Project_Case_Studies/                  ← Discovery / New Features / AI Transformation cases
  ├── CHANGELOG.md                                  ← Versioned release history
  └── README.md                                     ← This file
```

---

## Start Here

Open [**`_documents/README.md`**](_documents/README.md) — it has role-based entry points (Design Director / Resource Manager / Lead Designer / Growing Designer / Architect). Each role has a 30-minute reading path to the artifacts they need for work.

---

## The Three Folders — Distinct Purposes

| Folder | Purpose | Editing rule |
|---|---|---|
| **`_skill-matrix/`** | Clean skill reference for **AI Forward Workgroup review**. Each file = AI Forward Workgroup official version + a "Change Log" table at the bottom explaining principled deviations. | Edit only when defending or revising principled changes. Original AI Forward Workgroup text is preserved word-for-word; only the comparison table reflects EPAM-specific adaptations. |
| **`_ready_to_levelup/`** | **LevelUp portal export target.** Only `skills/` and `sub-skills/` — the files that get published to [levelup.epam.com](https://levelup.epam.com). | Anything changed here gets re-exported. Wrapper documents do not belong here. |
| **`_documents/`** | **Operational wrappers** — profiles, playbooks, sales materials, glossary, JDs. Translate the matrix into work-ready toolkits per audience. | Free to iterate; no portal export concern. |

---

## AI Skills for Designers

The [`_ready_to_levelup/skills/`](_ready_to_levelup/skills/) folder contains the 9 domain cards. Each matches the LevelUp portal structure with 4 proficiency levels (Novice → Expert), practical tasks, and self-check questions.

| #   | Skill                                                                                | Child skills                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| --- | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | **[AI Literacy and Ethics](_ready_to_levelup/skills/1-ai-literacy-and-ethics.md)**                     | • [1-1 AI Feasibility Assessment](_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md)<br>• [1-2 AI Trust & Guardrail Design](_ready_to_levelup/sub-skills/1-2-ai-trust-and-guardrail-design.md)<br>• [1-3 Responsible AI Governance](_ready_to_levelup/sub-skills/1-3-responsible-ai-governance.md)                                                                                                                                                                                                                                                                                                                                                                                         |
| 2   | **[AI-Augmented Production](_ready_to_levelup/skills/2-ai-augmented-production.md)**                   | • [2-1 AI-Generated Assets](_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md)<br>• [2-3 Explainable & Predictive AI UX](_ready_to_levelup/sub-skills/2-3-explainable-and-predictive-ai-ux.md)<br>• [2-2 AI-Generated UI Design](_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md)<br>• [2-4 AI Behavioral Prototyping](_ready_to_levelup/sub-skills/2-4-ai-behavioral-prototyping.md)<br>• [2-6 Design System AI Automation](_ready_to_levelup/sub-skills/2-6-design-system-ai-automation.md)<br>• [2-5 AI Bypass Policies](_ready_to_levelup/sub-skills/2-5-ai-bypass-policies.md)<br>• [2-7 AI UX Debt Measurement](_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md)                                                                             |
| 3   | **[AI Prompt Engineering for Design](_ready_to_levelup/skills/3-ai-prompt-engineering-for-design.md)** | • [3-1 AI Prompt Engineering](_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md)<br>• [3-2 AI Semantic Risk Assessment](_ready_to_levelup/sub-skills/3-2-ai-semantic-risk-assessment.md)<br>• [3-4 AI Information Architecture](_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md)<br>• [3-3 Prompt Library Governance](_ready_to_levelup/sub-skills/3-3-prompt-library-governance.md)<br>• [3-5 AI Data Readiness](_ready_to_levelup/sub-skills/3-5-ai-data-readiness.md)<br>• [3-6 AI Content Governance](_ready_to_levelup/sub-skills/3-6-ai-content-governance.md)                                                                                                                                                                 |
| 4   | **[AI Design-to-Code Delivery](_ready_to_levelup/skills/4-ai-design-to-code-delivery.md)**             | • [4-1 Agent-Ready Handoff](_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md)<br>• [4-2 AI User Stories & Acceptance Criteria](_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md)<br>• [4-3 Agent-Driven Design](_ready_to_levelup/sub-skills/4-3-agent-driven-design.md)<br>• [4-4 AI-Augmented CI/CD Workflow](_ready_to_levelup/sub-skills/4-4-ai-augmented-cicd-workflow.md)                                                                                                                                                                                                                                                                                                            |
| 5   | **[Conversational Design](_ready_to_levelup/skills/5-conversational-design.md)**                       | • [5-1 Conversational Happy-Path Design](_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md)<br>• [5-2 Conversational Sad-Path Design](_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md)<br>• [5-4 Agentic Governance & Monitoring](_ready_to_levelup/sub-skills/5-4-agentic-governance-monitoring.md)<br>• [5-5 Multi-Agent System Orchestration](_ready_to_levelup/sub-skills/5-5-multi-agent-system-orchestration.md)<br>• [5-3 Multimodal AI Experience Design](_ready_to_levelup/sub-skills/5-3-multimodal-ai-experience-design.md)                                                                                                                                                               |
| 6   | **[AI Trust UX Patterns](_ready_to_levelup/skills/6-ai-trust-ux-patterns.md)**                         | • [6-1 AI Trust UI Patterns](_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md)<br>• [6-3 AI Safety & Defensive Design](_ready_to_levelup/sub-skills/6-3-ai-safety-defensive-design.md)<br>• [6-2 AI Risk & Compliance Audit](_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md)                                                                                                                                                                                                                                                                                                                                                                                                     |
| 7   | **[AI Feedback Loop Design](_ready_to_levelup/skills/7-ai-feedback-loop-design.md)**                   | • [7-1 Experience Telemetry & AI Feedback](_ready_to_levelup/sub-skills/7-1-experience-telemetry-ai-feedback.md)<br>• [7-2 AI Performance & Compliance Dashboards](_ready_to_levelup/sub-skills/7-2-ai-performance-compliance-dashboards.md)<br>• [7-3 HITL Interface Design](_ready_to_levelup/sub-skills/7-3-hitl-interface-design.md)<br>• [7-4 Enterprise AI Feedback Architecture](_ready_to_levelup/sub-skills/7-4-enterprise-ai-feedback-architecture.md)                                                                                                                                                                                                                                                         |
| 8   | **[AI Experience Evaluation](_ready_to_levelup/skills/8-ai-experience-evaluation.md)**                 | • [8-1 AI UX Evaluation Methods](_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md)<br>• [8-3 AI Red-Teaming & Edge Case Analysis](_ready_to_levelup/sub-skills/8-3-ai-edge-case-error-analysis.md)<br>• [8-4 AI Trust & Over-Reliance Measurement](_ready_to_levelup/sub-skills/8-4-ai-trust-over-reliance-measurement.md)<br>• [8-2 Synthetic Persona Testing](_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md)<br>• [8-5 Continuous AI UX Evaluation](_ready_to_levelup/sub-skills/8-5-continuous-ai-ux-evaluation.md)<br>• [8-6 ML-UX Metric Alignment](_ready_to_levelup/sub-skills/8-6-ml-ux-metric-alignment.md)                                                                                                             |
| 9   | **[AI Business Strategy & Service Design](_ready_to_levelup/skills/9-ai-business-strategy.md)**        | • [9-1 AI Service Blueprinting](_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md)<br>• [9-5 AI Business Case & ROI Strategy](_ready_to_levelup/sub-skills/9-5-ai-business-case-and-roi-strategy.md)<br>• [9-3 Human-AI Hybrid Workflow Design](_ready_to_levelup/sub-skills/9-3-human-ai-hybrid-workflow-design.md)<br>• [9-4 Human-Agent Teaming Strategy](_ready_to_levelup/sub-skills/9-4-human-agent-teaming-strategy.md)<br>• [9-2 AI-Driven Process Modernization](_ready_to_levelup/sub-skills/9-2-ai-driven-process-modernization.md)<br>• [9-6 Agentic Enterprise Architecture](_ready_to_levelup/sub-skills/9-6-agentic-enterprise-architecture.md)<br>• [9-7 AI Transformation Strategy](_ready_to_levelup/sub-skills/9-7-ai-transformation-strategy.md) |

#### AI_Forward description

| #     | Skill                                 |                                                             |
| ----- | ------------------------------------- | ----------------------------------------------------------- |
| M1:01 | AI Literacy and Ethics                | [Link](_skill-matrix/1-ai-literacy-and-ethics.md)           |
| M1:02 | AI-Augmented Production               | [Link](_skill-matrix/2-ai-augmented-production.md)          |
| M1:03 | AI Prompt Engineering for Design      | [Link](_skill-matrix/3-ai-prompt-engineering-for-design.md) |
| M1:04 | AI Design-to-Code Delivery            | [Link](_skill-matrix/4-ai-design-to-code-delivery.md)       |
| M2:05 | Conversational Design                 | [Link](_skill-matrix/5-conversational-design.md)            |
| M2:06 | AI Trust UX Patterns                  | [Link](_skill-matrix/6-ai-trust-ux-patterns.md)             |
| M2:07 | AI Feedback Loop Design               | [Link](_skill-matrix/7-ai-feedback-loop-design.md)          |
| M3:08 | AI Experience Evaluation              | [Link](_skill-matrix/8-ai-experience-evaluation.md)         |
| M3:09 | AI Business Strategy & Service Design | [Link](_skill-matrix/9-ai-business-strategy.md)             |

### Proficiency Level Mapping

| LevelUp (classic) | Sub-Skill Card | AI Matrix profile |
|---|---|---|
| Novice (theoretical) | Novice | Awareness |
| Intermediate (applied with support) | Intermediate | Awareness |
| Advanced (confident) | Advanced | Applied |
| Expert (sets standards) | Expert | Systemic |

---

## Designer Profiles & 2026 Scope of Adoption

Defined in [`_documents/02_Profiles/ai-augmented-designer-profiles.md`](_documents/02_Profiles/ai-augmented-designer-profiles.md):

- **AI-Ready** — baseline for **all designers** in 2026. Mandatory: 1-1 AI Feasibility Assessment + 2-1 AI-Generated Assets + 3-1 AI Prompt Engineering. Optional reachable goals: 2-2 AI-Generated UI Design (GenUI), 4-1 Agent-Ready Handoff (basic), Skill 6 Trust UX patterns (growth toward Practitioner).
- **AI Practitioner** — selective growth track for autonomous AI feature lead. 6–9 month path from AI-Ready. Skill 5 (Conversational Design) fully covered (5-1 through 5-4, post-consolidation).
- **Team Lead Designer** — Practitioner + leadership. Quality gatekeeping + operational AI strategy.
- **Tier 2 Specialists** (DesignOps, Architect, Strategist, Content Strategist) + Researcher Overlay — **Future Roadmap, not active in 2026.** Development vectors only.

---

## Operational Wrappers

The matrix is the source of truth; **wrappers** in `_documents/` translate it for specific audiences and moments of work:

### Sales / client-facing
- [`_documents/05_Sales/ai-augmented-designers-capability-overview.md`](_documents/05_Sales/ai-augmented-designers-capability-overview.md) — 15-min client overview
- [`_documents/07_Project_Case_Studies/`](_documents/07_Project_Case_Studies/) — Discovery / New Features / AI Transformation cases

### Profiles / hiring / PDP
- [`_documents/02_Profiles/ai-augmented-designer-profiles.md`](_documents/02_Profiles/ai-augmented-designer-profiles.md) — canonical profile matrix + 2026 scope (AI-Ready · Practitioner · Team Lead)
- [`_documents/02_Profiles/ai-ready-designer.md`](_documents/02_Profiles/ai-ready-designer.md) + [`ai-practitioner-designer.md`](_documents/02_Profiles/ai-practitioner-designer.md) — Job Description overlays
- [`_documents/03_Learning_Materials/ai-ready-self-assessment.md`](_documents/03_Learning_Materials/ai-ready-self-assessment.md) — annual review checklist
- [`_documents/03_Learning_Materials/ai-practitioner-self-assessment.md`](_documents/03_Learning_Materials/ai-practitioner-self-assessment.md) — Spine M1–M6 + Expected portfolio check
- [`_documents/03_Learning_Materials/ai-practitioner-growth-plan.md`](_documents/03_Learning_Materials/ai-practitioner-growth-plan.md) — 6–9 month growth roadmap

### Project delivery
- [`_documents/04_Playbooks/first-week-on-ai-project.md`](_documents/04_Playbooks/first-week-on-ai-project.md) — 5-day Practitioner playbook
- [`_documents/04_Playbooks/ai-project-discovery-questions.md`](_documents/04_Playbooks/ai-project-discovery-questions.md) — Day 1 kickoff probe
- [`_documents/04_Playbooks/playbook-for-classic-and-regulated-projects.md`](_documents/04_Playbooks/playbook-for-classic-and-regulated-projects.md) — classic / regulated projects
- [`_documents/04_Playbooks/ai-toolset-by-designer-profile.md`](_documents/04_Playbooks/ai-toolset-by-designer-profile.md) — tools × profiles × project types
- [`_documents/04_Playbooks/requirements-to-ai-artifacts.md`](_documents/04_Playbooks/requirements-to-ai-artifacts.md) — Confident / Partial / Gap quality bar per artifact
- [`_documents/05_Sales/Internal_Selling_Kit/`](_documents/05_Sales/Internal_Selling_Kit/) — objection map + Sprint 1 script
- [`_documents/06_Design_Outcome_Templates/`](_documents/06_Design_Outcome_Templates/) — artifact templates (SPEC.md, AC, persona card, state diagram, …)

### Self-learning
- [`_documents/03_Learning_Materials/ai-ready-4-week-training-plan.md`](_documents/03_Learning_Materials/ai-ready-4-week-training-plan.md) — 4-week roadmap to AI-Ready baseline
- [`_documents/03_Learning_Materials/ai-skill-assessment-framework.md`](_documents/03_Learning_Materials/ai-skill-assessment-framework.md) — Lens A / B / C assessment methodology

### Cross-cutting reference
- [`_documents/glossary.md`](_documents/glossary.md) — 50+ AI / regulatory / technical terms
- [`_documents/03_Learning_Materials/ai-skills-alignment-with-levelup-skill-matrix.md`](_documents/03_Learning_Materials/ai-skills-alignment-with-levelup-skill-matrix.md) — 16 same-job pairs anchoring classic ↔ AI

---

See [CHANGELOG.md](CHANGELOG.md) for version history.
