# Case 3 — AI Transformation: Bank Modernizing Customer Service with AI Agents

> **Engagement type:** AI Transformation
> **Duration:** ~12 months (Phase 1; multi-phase engagement)
> **Industry:** Retail banking (highly regulated)
> **AI footprint in product:** Significant — multi-channel AI agent system for customer service
> **Anonymized composite.** Details altered for confidentiality.

---

## Client Context

A large retail bank is transforming its customer service operations. Current state: high call center volume, average handle time 8 minutes, customer satisfaction declining over 18 months. Target state: AI-powered agentic assistants handling 50%+ of inbound inquiries across web, mobile, voice (telephony), and in-branch tablet interfaces, with seamless handoff to human bankers for complex cases.

**Scope crosses:**

- Multi-channel design (web, mobile, voice, in-branch)
- Multi-agent system (an inbound agent triages; specialized agents handle banking-specific intents)
- Complex regulatory environment (banking compliance + EU AI Act high-risk + GDPR)
- Existing customer service workflow that must continue uninterrupted during phased rollout

**Client constraints:**

- Banking-grade compliance and audit requirements
- On-premises data residency for customer interactions
- Strict change management — every new feature requires regulatory sign-off
- AI cannot make binding financial decisions (account approval, lending) — escalation to human is mandatory
- Brand voice consistency across all AI agents

---

## Engagement Team

- **1 Director-level engagement lead (A5)** — executive client interface, multi-account coordination, contract scope.
- **2 Team Lead Designers (A4 each)** — one per channel grouping (web/mobile; voice/in-branch).
- **3 AI Practitioners (A3 each)** — distributed across feature areas.
- **5 AI-Ready designers (A2–A3)** — supporting work, channel-specific UX, classic banking flows.
- **1 BA Lead**, **3 BAs**, **multiple engineering leads and squads** on client side, **dedicated QA team**.
- **Tier 2 specialist partners:**
  - **AI Experience Architect** (external partner) — multi-agent orchestration design, Tier 2 specialist scope.
  - **AI Strategy Consultant** (external partner) — C-level transformation messaging, ROI tracking, board reporting.
  - **AI Content Strategist** (external partner) — brand voice consistency across agents, prompt library governance.

**Why Tier 2 partners are needed here:**

- Multi-agent orchestration design exceeds Tier 1 scope (it's literally the Architect specialization).
- C-suite transformation messaging requires Strategy Consultant depth.
- Brand voice across 10+ AI agent variants requires Content Strategist authority.

This engagement is **above Tier 1 scope by design.** It is the case study that justifies why Tier 2 exists as Future Roadmap.

**Profile activation:**

- Director coordinates; doesn't activate specific AI sub-skills.
- Team Leads at Applied across Skills 1–9, plus specific channel-relevant deep work.
- Practitioners at Applied on their feature areas (varies by individual).
- AI-Ready at Awareness + Optional skills active per their daily work.
- Tier 2 partners at Systemic on their specialization.

---

## AI Sub-Skills Activated (Selected — full list would be every sub-skill in the matrix)

### Strategic / Transformational

- **[9-1 AI Service Blueprinting](../../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md)** — multi-channel service blueprint with AI agents as actors alongside humans and systems.
- **[9-3 Human-AI Hybrid Workflow Design](../../_ready_to_levelup/sub-skills/9-3-human-ai-hybrid-workflow-design.md)** — design of hybrid workflows where AI agents and human bankers co-handle customer journeys.
- **[9-4 Human-Agent Teaming Strategy](../../_ready_to_levelup/sub-skills/9-4-human-agent-teaming-strategy.md)** — strategic framework for how human banker capacity is reshaped by AI agents.
- **[9-5 AI Business Case & ROI Strategy](../../_ready_to_levelup/sub-skills/9-5-ai-business-case-and-roi-strategy.md)** — post-implementation measurement framework; metrics tied to handle time, resolution rate, customer satisfaction.
- **[9-2 AI-Driven Process Modernization](../../_ready_to_levelup/sub-skills/9-2-ai-driven-process-modernization.md)** — phased modernization plan for the customer service organization.
- **[9-7 AI Transformation Strategy](../../_ready_to_levelup/sub-skills/9-7-ai-transformation-strategy.md)** — multi-year roadmap aligned to bank's strategic plan.

### Conversational / Agentic

- All of Skill 5 (5-1 through 5-5, including the Tier 2 sub-skills 5-4 Agentic Governance & Monitoring, 5-5 Multi-Agent System Orchestration). The Tier 2 Architect partner owns 5-3, 5-4 at Systemic.

### Trust, Compliance, Evaluation

- All of Skill 6 (6-1 through 6-3). Banking compliance and EU AI Act high-risk make the entire AI Trust UX Patterns scope active.
- Most of Skill 8 (especially 8-1, 8-3, 8-4, 8-5, 8-6 for continuous evaluation post-launch).

### Feedback & Observability

- Most of Skill 7. Banking-grade observability requires 7-2 (AI Performance & Compliance Dashboards) and 7-4 (Enterprise AI Feedback Architecture) at Systemic — Tier 2 DesignOps partner involvement.

### Foundational

- All of Skill 1 (literacy, risk, value prioritization, behavioral guardrails, ethics, governance, regulatory compliance) — engagement-wide.
- All of Skill 4 (machine-readable specs, AI-driven handoff, MCP, CI/CD integration) — multi-team handoff infrastructure.

---

## Tools Used

- **Figma + Figma AI + Figma Make** — design system updates, multi-channel design files, behavioral prototype generation.
- **Voiceflow** — primary conversational design tool for all agent variants.
- **Lovable + Builder.io** — behavioral prototyping for web/mobile screens; production-quality components.
- **Cursor + Claude Code + VS Code** — dev team coding stack; designers produced SPEC.md per agent variant.
- **CodeMie** — heavy use: BA assistants for requirements across 10+ agent variants; Confluence and Jira integration for engagement workspace; multi-agent workflow examples for the design team to reference.
- **Midjourney + Adobe Firefly** — brand-aligned imagery, internal documentation visuals.
- **Custom on-premises LLM** for AI agents in production — designed by the client's ML team, with designers consuming behavior specs.

---

## Key Artifacts (Selected)

- **Multi-channel AI service blueprint** — single source of truth showing every customer touchpoint, AI agent involvement, human banker escalation, and data flow.
- **AI agent specification library** — one set of specs per agent variant (10+ agents), each with: intent inventory, conversational flow, error states, refusal patterns, HITL escalation, brand voice notes, prompt library.
- **AI risk map and EU AI Act compliance report** — auditable artifact updated quarterly.
- **AI ROI measurement framework** — metrics architecture for tracking outcomes over 18 months.
- **AI design system extensions** — additions to the bank's design system covering AI disclosure patterns, confidence indicators, agent identity treatment, HITL handoff UX.
- **Multi-agent orchestration design** — owned by Tier 2 Architect partner; specifies how agents hand off to each other and to humans.
- **Transformation roadmap** — 18-month phased rollout, board-level visibility.

---

## Outcome (Phase 1 — first 12 months)

- **First three AI agent variants deployed** (account balance / transaction queries; appointment scheduling; basic loan information). Two more deferred to Phase 2.
- **Measurable improvement** in average handle time and inbound resolution rate (specific numbers not disclosed).
- **Compliance posture passed** the bank's first regulatory audit on AI deployment.
- **Phase 2 contracted** — additional 18 months, expanding scope to in-branch tablets and adding two more agent specialties.

## Lessons Learned

- **Tier 2 specialists were the differentiator.** This engagement could not have shipped at this quality without Multi-Agent Orchestration (Architect), Strategy depth (Consultant), and Content Strategy specialization. The Tier 1 designers (AI-Ready / Practitioner / Team Lead) anchored the day-to-day delivery; Tier 2 specialists owned the systemic layer.
- **The Tier 2 / Tier 1 boundary worked cleanly.** Tier 1 designers were never asked to do Architect-level work; Tier 2 specialists were never asked to do classic UX. The matrix's role separation held up.
- **CodeMie's multi-agent workflow capabilities** were directly relevant to the design team's understanding of the client's product agent system — design-side AI agents and product-side AI agents share patterns.
- **Edit Distance tracking from sprint 1** (lesson from Case 2) was applied here. AI UX Debt stayed under threshold for the entire 12 months.
- **The single biggest scope creep risk** was around regulated decisions (loan approval, account access). Tier 1 + Tier 2 governance kept this in line.

---

## What This Case Demonstrates

- **Why Tier 2 exists as Future Roadmap.** This engagement is the case for evolving Tier 2 capability internally over 2027–2028. For 2026, we delivered it via external Tier 2 partners — but the strategic vector for EPAM is to grow Tier 2 internally to capture more of this work.
- **The matrix supports multi-team coordination at scale.** A 10+ designer team across multiple grades and profiles, with multi-agent product complexity, can operate from the same matrix without role confusion.
- **The four operational artifacts that make this work**: service blueprint, risk map, design system extensions, AI agent specification library.
- **Phase 1 → Phase 2 expansion confirmed the engagement model.** The matrix-defined roles and artifacts are what made the client confident to contract Phase 2.

## Related Documents

- [ai-profiles.md § Future Roadmap](../02_Profiles/ai-augmented-designer-profiles.md#future-roadmap--tier-2-specialist-tracks-not-active-in-2026) — why Tier 2 specialists were external partners on this engagement
- [first-week-on-ai-project.md](../04_Playbooks/first-week-on-ai-project.md) — 5-day playbook this case followed (scaled to 5 work-streams in parallel)
- [ai-toolset-by-designer-profile.md](../04_Playbooks/ai-toolset-by-designer-profile.md) — full tool stack used here
- [ai-augmented-designers-capability-overview.md](../05_Sales/ai-augmented-designers-capability-overview.md) — the messaging this case anchors
