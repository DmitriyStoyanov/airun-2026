# AI Prompt Engineering for Design

---

## Skill description

AI Prompt Engineering for Design is the design-side skill of giving AI tools the information they need to produce relevant, accurate, and safe outputs. It covers four jobs: writing effective prompts for design and content tasks, checking AI outputs for semantic risks, building reusable prompt libraries, and judging whether a client's data can support the AI experience being designed. This skill applies to all project types and is essential for any designer working with AI tools daily.

> *Disambiguation:* The company LevelUp matrix has a separate skill **"AI Prompt Engineering"** scoped for developers (engineering prompt patterns for code generation, agent orchestration, etc.). This skill — *AI Prompt Engineering for Design* — is the designer-facing counterpart, focused on prompts for visual design, content, semantic risk, and design-system integration. For engineering-side context pipelines (RAG systems, vector stores, agent orchestration), see the separate company skill **"Context Engineering."**

---

## Child skills

*(Consolidated 11 → 6 sub-skills on 2026-05-15 per "same job + same tool + same use case → consolidate" principle. Old cards deleted — not archived separately.)*

- [3-1 AI Prompt Engineering](../sub-skills/3-1-ai-prompt-engineering.md)
- [3-2 AI Semantic Risk Assessment](../sub-skills/3-2-ai-semantic-risk-assessment.md)
- [3-3 Prompt Library Governance](../sub-skills/3-3-prompt-library-governance.md) — operational scale-up of 3-1; project-level prompt assets management
- [3-4 AI Information Architecture](../sub-skills/3-4-ai-information-architecture.md) — Semantic taxonomies, RAG knowledge structures, AI-consumable content graphs. *Consolidates former 3-3 AI Semantic Frameworks + 3-7 AI Information Architecture.*
- [3-5 AI Data Readiness](../sub-skills/3-5-ai-data-readiness.md) — Data quality + vocabulary + compliance assessment before committing to an AI feature. *Consolidates former 3-5 AI Business Viability + 3-8 AI Data Readiness + 3-11 Semantic Utility Assessment.*
- [3-6 AI Content Governance](../sub-skills/3-6-ai-content-governance.md) — Content provenance + GDPR-compliant audit trail design for AI content pipelines. *Consolidates former 3-9 AI Content Provenance + 3-10 AI Content Privacy Frameworks.*

> **Multimodal AI Experience Design** (former 3-6) relocated to [Skill 5 Conversational Design](5-conversational-design.md) as **[5-3 Multimodal AI Experience Design](../sub-skills/5-3-multimodal-ai-experience-design.md)** — multimodal is a mode of interaction, not a content architecture concern.

---

## Novice

> You understand what prompts are and why context matters for AI output quality. No hands-on production experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what a prompt is and how the quality of context affects the quality of AI output
- ability to describe what a hallucination risk is and when it is most likely to occur
- knowledge of why a Domain Context Document is needed before using AI tools on a project
- ability to recognize when AI output is misaligned with domain terminology or project constraints

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write 3 prompts for the same design task (e.g. generating microcopy for an empty state) using different levels of context — none, basic, and structured. Compare the outputs and describe what changed | On-the-job activity | Very Low |
| Read the project's Domain Context Document and identify 5 terms or concepts an AI tool would likely hallucinate without it | On-the-job activity | Very Low |

### Questions for self-check

- Why does adding more context to a prompt improve AI output? — Because AI models predict the most probable output given the input. More specific context narrows the probability space — the model generates output that fits the constraints rather than defaulting to generic patterns.
- What is a semantic risk in AI content? — A semantic risk occurs when AI output uses technically correct language that is misleading or wrong in the specific domain context — for example, using a general financial term that means something different in the client's regulatory environment.

---

## Intermediate

> You use AI prompts regularly in your design work and can identify when output is semantically misaligned, but still refer to team prompt libraries or guidelines.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to write structured prompts for routine design tasks — microcopy, research synthesis, layout exploration — using the Domain Context Document as input
- ability to identify when AI-generated content carries semantic risk: misaligned terminology, regulatory inaccuracy, or domain-specific misuse
- ability to use the team's shared prompt library and contribute new prompts with documented structure and usage notes
- knowledge of how to evaluate whether a proposed AI feature has sufficient data to function as intended

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Use a structured prompt (with role, domain context, format, and constraints) to generate 10 microcopy variants for a real feature. Review for semantic accuracy and document which variants needed correction and why | On-the-job activity | Low |
| Add one validated prompt to the team's shared prompt library: include the prompt structure, intended use case, output quality notes, and known failure modes | On-the-job activity | Low |

### Questions for self-check

- What makes a prompt "structured" vs. a basic prompt? — A structured prompt includes: a role definition (who the AI is acting as), domain context (project-specific terminology and constraints), a specific task definition, format requirements, and constraints on what to avoid. A basic prompt is just a request with no context.
- How do you assess whether a data source is sufficient for an AI feature? — Check whether the data covers the domain vocabulary, is up to date, is structured enough for retrieval, and is legally permissible to use as AI input. If any of these fail, the feature will hallucinate or produce non-compliant output.

---

## Advanced

> You independently manage AI context strategy for a project. You structure content for AI retrieval, govern prompt quality, and evaluate data readiness before committing to an AI feature.
> Maps to: **Applied**

### What you should know

- ability to design and maintain a team prompt library with version control, quality standards, and usage guidelines
- ability to evaluate whether a proposed AI experience is viable given the client's available data — and communicate the gaps
- ability to design multimodal AI experiences that combine text, image, audio, or structured data inputs and outputs
- ability to organize content semantically so AI tools can retrieve, use, and cite it reliably

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Conduct a basic AI viability assessment for a proposed feature: document the data sources available, identify gaps, and recommend whether to proceed, adapt, or descope the AI capability | On-the-job activity | High |
| Design a prompt governance system for a team of 5+ designers: define prompt naming conventions, quality criteria, review process, and deprecation policy | On-the-job activity | Medium |

### Questions for self-check

- What does it mean to structure content for RAG retrieval? — It means organizing content so that a retrieval system can find the right chunk for a given query. This requires consistent terminology, clear heading hierarchy, atomic units of information (one idea per chunk), and metadata that helps the retrieval engine rank relevance.
- Why might a multimodal AI feature fail even when individual modalities work correctly? — Because the model may not correctly integrate signals from different modalities — for example, an image and a caption may contradict each other, or the audio and text inputs may use different terminologies. The designer must test cross-modal coherence, not just each modality in isolation.

---

## Expert

> You architect semantic systems and data infrastructure for AI products. You design provenance, privacy, and compliance frameworks that govern how content is generated, retrieved, and audited.
> Maps to: **System**

### What you should know

- ability to design RAG knowledge taxonomies — semantic structures that allow AI systems to retrieve domain-specific information accurately at scale
- ability to conduct AI Data Readiness audits that assess the quality, structure, and semantic utility of a client's existing data for advanced AI implementations
- ability to design AI content provenance systems: audit trails that make AI-generated content traceable to its source
- ability to create content privacy frameworks that govern how AI-generated content is stored, reviewed, and governed for compliance

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Conduct a full AI Data Readiness audit for a client project: assess data structure, vocabulary alignment, coverage gaps, and compliance status. Produce a written report with recommendations | On-the-job activity | Very High |
| Design a content provenance system for an AI feature: define how every AI-generated output is tagged, traced to its source, auditable, and explainable to end users and compliance reviewers | On-the-job activity | High |

### Questions for self-check

- What is a RAG knowledge taxonomy and why does it matter? — A RAG taxonomy is a semantic classification structure that organizes domain knowledge so retrieval systems can find and rank relevant content reliably. Without it, the retrieval system returns results based on keyword matching rather than semantic relevance, leading to hallucinations or irrelevant responses.
- What must a content provenance system track? — At minimum: the source document or dataset the AI retrieved from, the retrieval timestamp, the confidence level of the retrieval, the version of the model used, and whether a human reviewed the output before it reached the user.
