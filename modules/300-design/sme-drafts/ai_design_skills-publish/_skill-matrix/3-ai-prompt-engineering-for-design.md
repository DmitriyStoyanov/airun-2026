# AI Prompt Engineering for Design

> AI Forward Workgroup definition. Reference-only — tracks the company's perspective on this skill.

**Module:** M1 — AI Tooling & Delivery
**Scope:** UX Design, Service Design, Content Strategy

## Description

AI Prompt Engineering for Design is the design-side skill of structuring information that AI tools need to produce relevant, accurate, and safe outputs. This covers writing effective prompts for design and content tasks, evaluating semantic risks, building reusable prompt libraries, and assessing whether a client's data can support the AI experience being designed. This skill applies to all project types and is foundational for any designer working with AI tools on a daily basis.

> *Disambiguation:* The company LevelUp matrix has a separate skill **"AI Prompt Engineering"** scoped for developers (engineering prompt patterns for code generation, agent orchestration, etc.). This skill — *AI Prompt Engineering for Design* — is the designer-facing counterpart, focused on prompts for visual design, content, semantic risk, and design-system integration. For engineering-side context pipelines (RAG, vector stores, agent orchestration), see the company skill **"Context Engineering."**

## Sub-skills

*(Consolidated 11 → 6 on 2026-05-15. Multimodal relocated to Skill 5 as 5-5. See Change Log entries 5–9.)*

| Sub-skill                                                                            | Entry Level | Description                                                                               |
| ------------------------------------------------------------------------------------ | ----------- | ----------------------------------------------------------------------------------------- |
| [AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md) | Awareness | Writing and optimizing effective prompts to guide AI tools in design and content work |
| [AI Semantic Risk Assessment](../_ready_to_levelup/sub-skills/3-2-ai-semantic-risk-assessment.md) | Awareness | Identifying risks of misaligned or misleading AI content due to semantic misunderstanding |
| [Prompt Library Governance](../_ready_to_levelup/sub-skills/3-3-prompt-library-governance.md) | Applied | Curating and maintaining reusable prompt collections, standards, and versioning |
| [AI Information Architecture](../_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md) | System | Designing semantic taxonomies, knowledge structures, and content classification for AI retrieval systems (incl. RAG). *Consolidates former 3-3 + 3-7.* |
| [AI Data Readiness](../_ready_to_levelup/sub-skills/3-5-ai-data-readiness.md) | System | Assessing data volume, quality, vocabulary, semantic utility, and legal permissibility for AI feature viability. *Consolidates former 3-5 + 3-8 + 3-11.* |
| [AI Content Governance](../_ready_to_levelup/sub-skills/3-6-ai-content-governance.md) | System | Content provenance, audit trail, consent UX, and GDPR-compliant lifecycle governance for AI-generated content. *Consolidates former 3-9 + 3-10.* |

---

## Proficiency Levels

**Awareness:** Spots basic risks (like confusing or misaligned AI content). Designs clear disclosures and visual markers for AI use.

**Applied:** Identifies high-risk areas in content and experience. Builds guardrails and patterns to reduce errors and support users. Evaluates basic data availability before designing AI-driven features.

**System:** Sets architectural standards for semantic data structuring (e.g., taxonomies for RAG). Conducts Data Readiness Audits to assess the semantic utility of client data for advanced implementations. Designs privacy and audit systems for AI-generated content. Tracks provenance and ensures explainability in content.

## Design Outputs

- Knowledge taxonomies (for RAG)
- AI-assisted UI components
- Structured content frameworks
- Prompt libraries
- AI Data Readiness reports

## Integrated Capabilities

- Organizes content using semantic structure
- Tracks provenance for transparency and compliance
- Optimizes prompts and context for adaptability and clarity
- Ensures content is explainable and traceable
- Evaluates Data Readiness

## Change Log

> Official reference: `40_Archive/20260511-wip-insights/_wip_skills/3-prompt-design-and-content-modeling.md`.


#### Skill title
*Before:* `Prompt Design & Content Modeling`
*After:* `AI Prompt Engineering for Design`
*Reason:* (a) "Content Modeling" framing was reported by multiple personas as content-strategist-specific terminology that frightens UX designers who are not content-strategy-focused. (b) "AI Prompt Engineering for Design" disambiguates from the company's developer-facing **"AI Prompt Engineering"** skill — the "for Design" suffix is explicit. (c) "Prompt Engineering" is the industry-standard term for the skill at AI-Ready / Practitioner level; "Content Modeling" is correctly preserved as a sub-skill scope (3-3 AI Semantic Frameworks, 3-7 AI Information Architecture) but not as the skill name.

#### Description — disambiguation note added
*Before:* Single paragraph ending with "(For engineering-side context pipelines — RAG, vector stores, agent orchestration — see the company skill 'Context Engineering.')"
*After:* Added explicit disambiguation block clarifying that the company has a separate "AI Prompt Engineering" skill for developers; this skill is the designer-facing counterpart. The note also retains the existing "Context Engineering" pointer.
*Reason:* Title rename (#1) makes confusion with developer "AI Prompt Engineering" likely. Disambiguation note prevents it.

#### Sub-skill 3-7 renamed
*Before:* `RAG Knowledge Taxonomy` — "Creating semantic taxonomies for RAG-based AI retrieval systems"
*After:* `AI Information Architecture` — "Designing semantic taxonomies, knowledge structures, and content classification for AI retrieval systems (incl. RAG)"
*Reason:* (a) "RAG" is ML jargon — designers reading the matrix do not parse this initialism without context. (b) "AI Information Architecture" parallels the classic LevelUp skill **"Design Information Architecture"** (same-job mapping: structuring information for findability, applied to AI retrieval consumers instead of human navigation). (c) RAG remains the canonical retrieval pattern this sub-skill addresses, and is retained in the description.

#### Sub-skill links
*Before:* `sub-skills/...`
*After:* `../_ready_to_levelup/sub-skills/...`
*Reason:* Operational path update. Not a content change.


#### **Sub-skill consolidation 11 → 6 (2026-05-15 Skill 3 redesign)**
*Before:* **Before (11):**
  3-1 AI Prompt Engineering
  3-2 AI Semantic Risk Assessment
  3-3 AI Semantic Frameworks
  3-3 Prompt Library Governance
  3-5 AI Business Viability
  3-6 Multimodal AI Experience Design
  3-7 AI Information Architecture
  3-8 AI Data Readiness
  3-9 AI Content Provenance
  3-10 AI Content Privacy Frameworks
  3-11 Semantic Utility Assessment
*After:* **After (6):**
  3-1 AI Prompt Engineering (unchanged)
  3-2 AI Semantic Risk Assessment (unchanged)
  **3-4 AI Information Architecture** ← former 3-3 AI Semantic Frameworks (merged) + 3-7 AI Information Architecture (merged, renumbered)
  3-3 Prompt Library Governance (unchanged)
  **3-5 AI Data Readiness** ← former 3-5 AI Business Viability + 3-8 AI Data Readiness + 3-11 Semantic Utility Assessment (all merged, renumbered)
  **3-6 AI Content Governance** ← former 3-9 AI Content Provenance + 3-10 AI Content Privacy Frameworks (merged, renumbered)
  **3-6 Multimodal AI Experience Design** → relocated to Skill 5 as **5-5**
*Reason:* Per "same job + same tool + same use case → consolidate" principle. (a) 3-3 AI Semantic Frameworks + 3-7 AI Information Architecture: same work — structuring content for AI retrieval; 3-7 is just 3-3 at a more advanced scope. Merged into one IA sub-skill under 3-3. (b) 3-5 Business Viability + 3-8 Data Readiness + 3-11 Semantic Utility Assessment: all three assess whether data/vocabulary is fit for an AI feature — same job at different emphasis; merged into 3-5 AI Data Readiness. (c) 3-9 Content Provenance + 3-10 Content Privacy Frameworks: both govern the lifecycle of AI-generated content under compliance/audit requirements — merged into 3-6 AI Content Governance. (d) 3-6 Multimodal AI Experience Design: multimodal is a mode of interaction design, not a content architecture concern; relocated to Skill 5 Conversational Design as 5-5 where interaction-modality design is the primary scope.

#### Entry level correction — new 3-4 AI Information Architecture
*Before:* Applied (former 3-3 AI Semantic Frameworks)
*After:* System
*Reason:* Reflects true depth: designing retrieval taxonomies at production scale is Expert/System work, not Applied. Aligned with former 3-7 which correctly had System entry level.

#### Entry level correction — new 3-5 AI Data Readiness
*Before:* Applied (former 3-5) + System (former 3-8)
*After:* System
*Reason:* Merged card inherits the highest entry level from its constituent stubs. Full data readiness audit (vocabulary alignment, compliance, semantic utility) is System-level work.

#### Multimodal relocated from Skill 3 (3-6) to Skill 5 (5-5)
*Before:* 3-6 Multimodal AI Experience Design under Skill 3
*After:* 5-3 Multimodal AI Experience Design under Skill 5
*Reason:* Multimodal interaction design (choosing input/output modalities, designing modality failure states, voice/image/video UX) is more naturally an interaction design concern than a content architecture concern. Skill 5 (Conversational Design) already covers interaction modes for AI; multimodal extends that scope. Skill 3 is content + prompt architecture, not interaction modality.

#### Design Outputs update
*Before:* "Multimodal prototypes" listed under Skill 3 Design Outputs
*After:* Removed from Skill 3; added to Skill 5 Design Outputs
*Reason:* Follows the 3-6 → 5-5 relocation (#8).

#### Summary of impact on Skill 3 scope:

Title and disambiguation reshape how the skill is perceived (designer-facing prompt engineering vs developer-facing prompt engineering vs content modeling). Sub-skill 3-7 rename clarifies what the practice actually is (IA for AI retrieval). 2026-05-15 consolidation reduces sub-skill count from 11 to 6: merging same-job stubs and relocating multimodal to Skill 5.
