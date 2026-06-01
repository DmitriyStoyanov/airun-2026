# Case 2 — New Features: Retail Client Adding AI Product Recommendations + Chatbot

> **Engagement type:** New Features
> **Duration:** ~6 months
> **Industry:** Retail / e-commerce
> **AI footprint in product:** Significant — two user-facing AI features
> **Anonymized composite.** Details altered for confidentiality.

---

## Client Context

A mid-size omnichannel retail client (apparel) is adding two AI features to their existing e-commerce product:

1. **AI-powered product recommendations** — personalized product carousels driven by a predictive model.
2. **AI-powered customer service chatbot** — LLM-based assistant handling pre-purchase questions (sizing, availability, returns policy) with handoff to human agents for complex cases.

The client has existing classic UX work in production; this engagement adds AI features to existing flows.

**Client constraints:**

- GDPR applies (EU customers). Personal recommendation data is GDPR-protected.
- The client wants to ship in two quarters; staged release (recommendations in Q1, chatbot in Q2).
- The dev team is already on Cursor / Copilot. The client expects machine-readable handoff.
- The recommendation model is built by a partner ML team; the design team owns the UX, not the model.
- The chatbot uses a third-party LLM (Anthropic). The client wants explicit AI disclosure visible.

---

## Engagement Team

- **1 Team Lead Designer (A4)** — engagement owner, design quality gatekeeper, client-facing on AI-feature strategy.
- **2 AI Practitioners (A3 each)** — one owns recommendations feature, the other owns chatbot feature.
- **3 AI-Ready designers (A2)** — supporting screens, classic UX work in adjacent flows, audit and review.
- **1 BA**, **2 engineering leads** (one per feature), **2 QA**.
- **0 Tier 2 specialists assigned** — but explicit Tier 2 partner ask considered for Phase 2 (multi-agent expansion of the chatbot — deferred).

**Profile activation:**

- Team Lead at Applied across Skills 1–9; especially Skill 6 (trust at user-facing depth) and Skill 9 (operational strategy).
- Practitioner-Recommendations at Applied on Skills 1, 2, 3, 6, 7, 8.
- Practitioner-Chatbot at Applied on Skills 1, 3, 5, 6, 7, 8.
- AI-Ready at Awareness Skill 1 + Optional Skills 2, 3, 4 in own daily work.

---

## AI Sub-Skills Activated

### Recommendations Feature

- **[2-3 Explainable & Predictive AI UX](../../_ready_to_levelup/sub-skills/2-3-explainable-and-predictive-ai-ux.md)** — "why am I seeing this?" tooltip pattern for every recommended item; cold-start design for new users with no purchase history; explicit calibration onboarding.
- **[2-2 AI-Generated UI Design](../../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md)** — carousel layout adapts based on user signals (browsing, purchase history).
- **[2-1 AI-Generated Assets](../../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md)** — audit pass on AI-generated recommendation-card visuals (illustrations, icons) for design system compliance, content quality, IP risk.
- **[6-1 Algorithmic Risk & Bias Analysis](../../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md)** — review of recommendations across user demographics for demographic bias.
- **[7-1 Experience Telemetry & AI Feedback](../../_ready_to_levelup/sub-skills/7-1-experience-telemetry-ai-feedback.md)** — "not interested" feedback, "see less like this" affordance, implicit dwell/skip tracking.
- **[8-1 AI UX Evaluation Methods](../../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md)** + **[8-2 Synthetic Persona Testing](../../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md)** — evaluation framework before launch.

### Chatbot Feature

- **[3-1 AI Prompt Engineering](../../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md)** — production prompt design for the chatbot, including system prompt, persona definition, escalation rules.
- **[3-2 AI Semantic Risk Assessment](../../_ready_to_levelup/sub-skills/3-2-ai-semantic-risk-assessment.md)** — assessing the risk of misinformation (sizing, returns policy) from the LLM.
- **[5-1 Conversational Happy-Path Design](../../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md)** — comprehensive intent inventory for pre-purchase customer questions; dialogue tree design + LLM behavior boundaries; streaming response UI, typing indicators, slow-response messaging.
- **[5-2 Conversational Sad-Path Design](../../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md)** — UI for hallucination recovery, unclear questions, off-topic; graceful handling of "I cannot answer that"; escalation to human agent path, including context handoff so the agent knows what the bot already discussed.

### Shared

- **[6-1 Algorithmic Risk & Bias Analysis](../../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md)** — initial risk map for both features.
- **[6-2 AI Transparency, Disclosure & Labeling](../../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md)** — consistent AI labeling across both features; pattern library updated.
- **[4-1 Agent-Ready Handoff](../../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md)** — Practitioners produce SPEC.md files for every AI component handed to dev.
- **[2-6 AI UX Debt Measurement](../../_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md)** — Team Lead introduces Edit Distance tracking after sprint 3 to monitor quality drift.

---

## Tools Used

- **Figma + Figma AI + Figma Make** — design files, prompt-to-prototype for behavioral patterns.
- **Lovable** — early-sprint behavioral prototypes for the chatbot conversation flow.
- **Voiceflow** — chatbot dialogue tree and intent prototyping.
- **Builder.io** — Figma-to-code conversion for recommendation carousel components.
- **Cursor + VS Code** — dev team's tooling; designers produced SPEC.md for both.
- **CodeMie** — BA assistant for requirements; research synthesis from interview transcripts.
- **Midjourney + Adobe Firefly** — concept imagery, mood boards, brand-compatible asset exploration.

---

## Key Artifacts Produced

### Recommendations Feature

- Recommendation pattern library (carousel, "why this," personalization controls)
- Cold-start onboarding design (preference picker for new users)
- Bias review report (recommendations across 5 demographic segments, edge cases documented)
- Edit Distance tracking dashboard (introduced sprint 3)
- Pre-launch heuristic evaluation report

### Chatbot Feature

- Intent inventory (52 distinct user intents across pre-purchase journey)
- Dialogue flow specs in Voiceflow + corresponding SPEC.md files
- Error state pattern library (hallucination, off-topic, low-confidence)
- Graceful refusal copy library (15 standardized refusal patterns)
- HITL escalation UX + handoff brief template
- Production prompt library with versioning and review process

### Shared

- AI feature risk map (updated quarterly)
- Disclosure pattern library (shared across both features and adopted into the design system)
- AI heuristic evaluation framework (applied at each sprint demo)

---

## Outcome

- **Recommendations feature shipped on schedule (Q1)** with edit distance under team's quality threshold by sprint 5.
- **Chatbot feature shipped one sprint late (Q2 + 2 weeks)** — delay caused by an unanticipated need to extend graceful refusal patterns for legally sensitive questions (returns policy in specific jurisdictions).
- **Post-launch metrics (90 days):**
  - Recommendations: significant uplift in conversion vs. non-personalized baseline (specific number not disclosed).
  - Chatbot: meaningful resolution rate without human escalation; HITL handoff rated highly by customer service team for context preservation.
  - Bias review: no significant demographic skew detected in post-launch monitoring.

## Lessons Learned

- **Skill 5 (Conversational) raised to Applied for Practitioners is the right scope.** All four conversational sub-skills (5-1 through 5-4) were used in this engagement; without them, we would have needed a Tier 2 partner for the chatbot — adding cost and complexity.
- **Edit Distance introduced too late.** Should have started tracking from sprint 1, not sprint 3. Two sprints of AI UX Debt accumulated before measurement.
- **Behavioral prototyping in Lovable + Voiceflow paid off.** Stakeholder review on a working prototype landed differently than on static Figma — the client could *feel* the chatbot before signing off.
- **CodeMie BA assistant saved meaningful time on requirements** — BA + Practitioner co-wrote acceptance criteria 30-40% faster than the baseline from a previous engagement.
- **Disclosure pattern library getting adopted into the client's design system** was the deepest win — future AI features will inherit the patterns for free.

---

## What This Case Demonstrates

- Full Practitioner profile (across Skills 1, 2, 3, 5, 6, 7, 8) is sufficient for an AI-native feature engagement of this scale **without Tier 2 specialists**.
- Two Practitioners + Team Lead + AI-Ready support is a sustainable team shape for ~6-month AI feature delivery.
- Conversational design skills (5-1 through 5-4 at Applied/Intermediate) close the chatbot delivery gap that the previous matrix scope left exposed.
- Tool diversity (Lovable, Voiceflow, Builder.io, Figma Make, Cursor, CodeMie) reflects realistic project-specific tool selection — none of these were "required," each was chosen for the work.

## Related Documents

- [ai-profiles.md § AI Practitioner](../02_Profiles/ai-augmented-designer-profiles.md#2-ai-practitioner-key-designer)
- [ai-toolset-by-designer-profile.md](../04_Playbooks/ai-toolset-by-designer-profile.md) — tool patterns shown here
- [first-week-on-ai-project.md](../04_Playbooks/first-week-on-ai-project.md) — Day 1–5 playbook this case followed
- [internal-selling-kit/](../05_Sales/Internal_Selling_Kit/) — used for BA / dev / PM alignment
