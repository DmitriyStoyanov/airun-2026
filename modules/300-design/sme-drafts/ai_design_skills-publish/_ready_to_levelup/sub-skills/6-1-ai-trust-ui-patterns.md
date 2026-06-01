# AI Trust UI Patterns

**Parent skill:** [AI Trust UX Patterns](../skills/6-ai-trust-ux-patterns.md)
**Entry level:** Awareness

## Description

Designing user-facing UI patterns that make AI involvement clear, verifiable, and controllable by users. This sub-skill covers four coordinated practice areas of trust UI as a single discipline:

- **Disclosure & labeling** — AI labels, badges, watermarks, "AI-suggested" indicators that announce AI involvement at the moment of impact
- **Provenance & citations** — citation UI, source cards, retrieval traces, source panels that let users verify AI-generated claims against original sources
- **Consent & transparency** — consent flows, opt-out controls, transparency panels that show how AI uses user data and let users agree or decline
- **Confidence calibration** — visual signals that show AI confidence, so users know when to trust output directly and when to verify it independently

All four areas share the same toolset (Figma component design + copy + placement) and the same use case (helping users make informed decisions about AI output at the moment of interaction). The AI-Ready Mandatory baseline covers **basic disclosure pattern application** in design reviews; deeper craft (full disclosure systems, explainability UX, consent design, provenance for retrieval features) is Applied-level Practitioner work.

**Same-job classic counterpart:** *Design Patterns & Guidelines* (LevelUp — extending the "Designing for AI" pattern category) + *Design Information Architecture* (LevelUp — extended to verification and citation patterns).

**Consolidation history (2026-05-12):** This sub-skill replaces four former sub-skills that all shared the same UI design work: 6-2 AI Transparency, Disclosure & Labeling · 6-3 AI Provenance & Citations · 6-4 AI Transparency & Consent UX · 6-5 Confidence Calibration UX. Old cards preserved at [`40_Archive/sub-skills-archives/2026-05-12-skill-6-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-12-skill-6-consolidation/).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of why AI disclosure is required — regulatory context (EU AI Act, FTC guidelines, GDPR), trust expectations, cases where hidden AI use has caused user or reputational harm
- ability to recognize the four trust UI families in existing products: disclosure labels (AI-generated badges, watermarks), provenance UI (inline citations, source cards), consent flows (data processing notices, opt-out controls), confidence indicators (color-coded badges, certainty signals)
- knowledge of the difference between AI-generated, AI-assisted, and AI-influenced content — and why each may require different disclosure
- ability to distinguish a hallucinated AI output (no real source) from a grounded output (source exists and can be cited) — and recognize when citation UI is missing
- knowledge of why users need to know AI confidence levels, especially in high-stakes domains (medical, financial, legal)
- ability to describe the tension between full transparency and UX clarity — why showing everything the model knows can overwhelm rather than inform users

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Audit three AI-powered products and document trust UI patterns across all four families: disclosure, provenance, consent, confidence. For each, note placement, copy, timing relative to AI output, and whether the pattern is sufficient for a non-technical user | On-the-job activity | Very Low |
| Find two examples of well-designed trust UI and two inadequate examples in production interfaces. Write one sentence per example identifying what makes it work or fail | On-the-job activity | Very Low |
| Identify a product where AI is used but inadequately disclosed. List which of the four trust UI families are missing and what minimum disclosure would be required for AI-Ready baseline | On-the-job activity | Low |

### Questions for self-check

- Why is it not enough to simply add "AI" to a label and consider disclosure done? — Disclosure must be legible to the target user, placed at the moment of impact, and convey enough context for the user to make an informed decision. A buried footnote or jargon-heavy tooltip does not count as effective disclosure.
- What is the difference between a watermark and a disclosure label in practical design terms? — A watermark is embedded in the artifact itself (image, video, document) to persist regardless of where it travels. A disclosure label is a UI element attached to the context where the AI output appears, which disappears if the content is copied or shared elsewhere.
- What distinguishes citation UI from disclosure UI? — Disclosure tells the user that AI was involved. Citation tells the user where the AI got the information. Both are forms of transparency; citation is the deeper layer required when users need to verify claims.
- Why does AI confidence visualization matter? — Without an explicit confidence signal, users either over-trust uncertain outputs (acting on hallucinations) or under-trust reliable ones (ignoring useful AI assistance). Confidence UI calibrates trust to actual model reliability per output.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to design disclosure components in Figma using design system primitives: AI labels, confidence badges, explainability tooltips, "why am I seeing this?" flows
- ability to design citation components in Figma: inline superscript reference linked to a source card or side panel with title, source type, date, excerpt
- ability to choose the appropriate disclosure pattern for context — inline label for generated content, modal explanation for high-stakes decisions, persistent banner for AI-powered sessions
- ability to write disclosure copy that is honest and clear without being alarming or technically inaccessible: plain language, short, specific, free of legal jargon
- ability to design a basic confidence indicator: visual signal (color, icon, percentage band) that communicates AI certainty appropriately for the audience
- knowledge of when disclosure should be a one-time notice vs. persistent labeling on every instance of AI output
- knowledge of what a consent flow is and when it is required for an AI-powered feature (data processing, personalization, profile inference)

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a complete trust UI layer for one AI feature screen: disclosure label, source citation (if retrieval-based), confidence indicator, and a "why this?" tooltip. Annotate Figma with the rationale for each placement and copy choice | On-the-job activity | Medium |
| Add disclosure labels and confidence indicators to five different UI states of one AI feature: initial, loading, output present, edited output, error. Write the disclosure copy for each state and annotate placement rationale | On-the-job activity | Low |
| Design a citation system for an AI-generated research summary: inline superscript references, source cards with title/domain/date/excerpt, and a collapsed / expanded state for the full source panel | On-the-job activity | Medium |
| Review a design in progress and identify every AI-influenced element missing trust UI. Write a spec comment per gap with the recommended pattern family and copy | On-the-job activity | Medium |

### Questions for self-check

- When should disclosure appear inline vs. in a separate "learn more" modal? — Inline is appropriate when AI involvement directly affects how the user should interpret the output (a generated summary). Modal is appropriate when users need more context to act — such as understanding why a loan application was declined.
- How do you write AI disclosure copy for a non-technical consumer product? — Use plain language describing what the AI did, not how it works. "This summary was written by AI" beats "Generated by a large language model." Avoid "artificial intelligence" where "AI" is the standard term.
- What should a source card minimally contain? — Title of the source, publishing domain or organization, publication or update date, and a short excerpt of the relevant passage. Together these let the user judge authority (who said it), recency (is it current), and relevance (does this passage actually support the claim).
- How do you visually communicate AI confidence without overwhelming users? — Progressive disclosure: simple indicator (color / icon / band) at a glance, detail available on demand. Translate raw scores into user-meaningful language ("based on limited data" vs. "based on extensive evidence"). Avoid percentage numbers unless the user is in a context where they can interpret them.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design a complete trust UI **system** for an AI product: disclosure component library, citation patterns, consent flows, confidence calibration UX, explainability components — all coordinated, all in design system
- knowledge of how disclosure requirements vary by context — synthetic media rules differ from algorithmic decision disclosure, which differs from conversational AI disclosure
- ability to evaluate trust UI designs against regulatory benchmarks (EU AI Act Article 50, FTC guidelines) and flag compliance gaps before legal review
- ability to design "explainability UX" for high-stakes AI decisions — showing relevant factors, not just the outcome, in a way users can act on
- ability to design a complete consent and transparency flow: initial consent moment, data use explanation, opt-out path, ongoing transparency panel
- ability to design a full provenance system for a RAG-powered product: source highlighting, confidence-to-source linking, retrieval trace panel, mechanism for users to expand or inspect each source
- ability to design citation UI for restricted-access sources: show that a source exists without revealing confidential content (source category + date + access level)
- ability to define a disclosure taxonomy, component variants, copy rules, and placement guidelines for a product with multiple AI features
- ability to specify trust UI behavior in handoff documentation: what the UI displays when sources are unavailable, when sources conflict, when AI output is not grounded

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a disclosure component library in Figma for a product with three AI feature types (AI-generated text, AI-ranked results, AI-predicted values). Create five variants per component covering: label, badge, tooltip, source panel, consent banner. Document usage rules per variant | On-the-job activity | High |
| Design a full provenance system for an enterprise AI assistant retrieving from internal documents (Confluence, SharePoint). Handle: one source, three sources with conflicting dates, one restricted-access source, no-source (model-only) response state. Annotate Figma with the logic per state | On-the-job activity | High |
| Design a consent and transparency flow for an AI feature processing personal data: initial consent, data-use explanation, opt-out path, ongoing transparency panel. Include settings-level control and disclosure-language compliance with GDPR Article 22 | On-the-job activity | High |
| Design an explainability flow for an AI-driven decision (credit risk, content moderation, hiring shortlist). Show: the decision, contributing factors, appeal/correction path. Annotate for UX and legal compliance | On-the-job activity | High |
| Conduct a trust UI audit across one product. Map every AI touch point to its current state across all four UI families. Score against rubric (visibility / accuracy / timing / user control). Produce prioritized fix list with before/after mockups for top three issues | On-the-job activity | Medium |

### Questions for self-check

- What UX patterns make AI explainability useful without overwhelming a non-technical user? — Progressive disclosure: show decision first, then top one or two driving factors, then offer "see full explanation" path for users who want more. Avoid probability numbers unless the user is in a context where they can interpret them.
- How do you handle disclosure when AI contributed to but did not fully generate content (AI-assisted email written by a human)? — Disclosure should reflect actual level of AI involvement. "Written with AI assistance" is accurate for collaborative content; "AI-generated" implies full automation. Misrepresenting the level is itself a transparency failure.
- How do you design citation UI for a confidential source that cannot be shown? — Show the source category (e.g. "Internal HR Policy"), the date, and access level ("Restricted"). Offer a path to request access if applicable. Do not pretend the claim is ungrounded — the existence of a restricted source matters for trust calibration.
- What makes a consent flow genuinely transparent vs. a compliance checkbox? — Genuine consent explains in plain language: what data is used, how the AI uses it, what decisions it affects, what changes if the user opts out. A compliance checkbox presents legal text and asks for agreement without ensuring understanding. The design goal is informed consent, not legal coverage.
- What is the designer's responsibility when a product's disclosure is legally required but visually disruptive? — Find the least-disruptive form that still meets legal adequacy — not hide disclosure to improve aesthetics. If visual disruption is a genuine constraint, escalate to legal to clarify minimum required form, not make that decision unilaterally.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to set the trust UI standard for an organization: define what must be disclosed, the minimum visual specification, the process for reviewing new AI features against the standard
- ability to evaluate trust UI patterns across a product portfolio and identify systematic gaps or inconsistencies
- ability to translate regulatory requirements (EU AI Act Article 50, FTC AI guidelines, GDPR Article 22) into concrete design specifications across all four trust UI families
- ability to define a provenance design standard for a product or organization: what must be cited, minimum citation content per source type, edge case handling (conflicting sources, outdated info, model-only generation)
- ability to coach designers on trust UI craft: balance legal compliance with readability; test whether users actually understand disclosure copy
- ability to evaluate trust UX for regulatory adequacy in domains subject to citation/disclosure requirements (legal, medical, financial, academic)
- ability to connect trust UI design to legal and policy review processes — design and compliance aligned before launch, not after
- **Recognizes when Expert-level back-end provenance infrastructure (audit-trail systems for AI outputs and feedback data) is needed; briefs AI Experience Architect; integrates the result.** *(Per Tier 1 ↔ Tier 2 boundary principle — audit-trail infrastructure is Tier 2 Architect territory; Practitioner has the recognize/brief/integrate capability.)*

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define and document AI trust UI standards for a design system: required patterns per feature type, copy rules, component specifications, review checklist before any AI feature ships | On-the-job activity | Very High |
| Write an organizational AI disclosure standard: taxonomy, mandatory/optional components per category, copy formula, placement rule, exception process, review checklist | On-the-job activity | Very High |
| Write a provenance design specification for a legal AI assistant product: citation data the ML retrieval pipeline must return per source, UI requirements per source type (case law, statute, internal memo), behavior when no source is available, acceptance test criteria | On-the-job activity | Very High |
| Present the product's trust UI approach to legal and compliance teams: map each regulatory requirement to current design implementation; flag open gaps; propose remediation timeline with design ownership | On-the-job activity | High |
| Facilitate a cross-team workshop with ML engineer and product manager to align on retrieval and audit metadata feasible technically vs. required for user trust. Produce shared specification and backlog of provenance improvements ranked by user trust impact | On-the-job activity | High |

### Questions for self-check

- How do you operationalize an AI trust UI standard so individual designers apply it consistently? — Embed the standard in the design system as a documented component set with clear usage rules. Add a trust UI checklist to the design review template so it's evaluated at every sprint review. Include a worked example per AI content type so designers can self-check without consulting you.
- How would you test whether users actually understand AI disclosure or confidence labels? — Unmoderated usability testing with comprehension questions: ask users to explain in their own words what a label means, then compare to the intended meaning. High failure rates indicate copy or placement needs revision.
- What is the risk of over-disclosing AI involvement? — Excessive or irrelevant disclosure creates disclosure fatigue — users learn to ignore all labels, including the ones that matter. Calibrate disclosure to the degree of AI autonomy and the stakes of the decision.
- How do you evaluate whether a provenance UI is adequate for a regulated domain? — Check whether it meets the evidentiary standard of the domain: can a professional in that domain use the citation to verify the claim independently, trace the AI's reasoning, challenge an incorrect output? If not, the UI is not adequate — regardless of how technically complete the underlying retrieval is.
- What distinguishes user-facing trust UI from back-end audit-trail infrastructure? — User-facing trust UI is what the human reading the AI output sees (disclosure, citation, confidence). Audit-trail infrastructure is the back-end system that connects every output to its source, context, model version, and downstream use — for compliance review, debugging, accountability at scale. **You own the user-facing layer (Practitioner work); back-end audit-trail infrastructure is AI Experience Architect (Tier 2) territory.** Recognize when audit-trail infrastructure is needed, brief the Architect, integrate the resulting system into your trust UI design.

---

## Related Company Skills

- **[Hallucination (AI)](https://levelup.epam.com/skill/externalUserId=4060741400383826258&skillId=7770000000002754798&skillLevelId=7770000000000001001)** — the technical phenomenon this sub-skill's UX patterns respond to. Their skill covers ML causes, types, and mitigation techniques; ours covers disclosure labels, confidence indicators, citation UI, and verification affordances.
