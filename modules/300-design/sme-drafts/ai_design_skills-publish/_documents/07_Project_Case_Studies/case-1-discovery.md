# Case 1 — Discovery: Insurance Carrier Evaluating AI-Powered Claims Processing

> **Engagement type:** Discovery
> **Duration:** ~6 weeks
> **Industry:** Insurance (regulated)
> **AI footprint in product:** TBD — purpose of the discovery is to decide
> **Anonymized composite.** Details altered for confidentiality.

---

## Client Context

A mid-size European insurance carrier is evaluating whether to introduce AI into their claims processing workflow. Current state: claims are routed manually, with human triage taking 2–4 days per claim. The client's leadership has heard "AI can fix this" from multiple sources and wants an honest assessment before committing budget.

**Client's open questions:**

1. Where in the claims workflow could AI add value?
2. What's the regulatory risk under EU AI Act and GDPR Article 22?
3. How would human triage agents respond to AI augmentation — replacement fear, workflow disruption?
4. What's the realistic ROI horizon — 12 months? 24? 36?
5. If we proceed, what does the delivery roadmap look like?

**Client constraints:**

- High-risk regulatory category under EU AI Act (insurance claim adjudication is on the regulated list).
- GDPR Article 22 applies — any automated decision affecting a claim must allow human review.
- The client's existing data infrastructure is on-premises, not cloud. AI inference must respect data residency.

---

## Engagement Team

- **1 Team Lead Designer (A4)** — engagement owner, primary client-facing contact, service blueprinting and stakeholder alignment.
- **1 AI Practitioner (A3)** — supports the Team Lead on AI feasibility scoping, prototype intent-mapping for the candidate AI-augmented flow.
- **1 AI-Ready designer (A2)** — supports research synthesis, journey mapping, internal documentation.
- **1 BA** with light AI familiarity — requirements gathering, stakeholder interviews.
- **0 Tier 2 specialists** assigned — engagement scope doesn't justify Tier 2 partner involvement.

**Profile activation:**

- Team Lead Designer at Applied on Skills 1, 6, 8, 9.
- Practitioner at Applied on Skills 1, 2, 3, 8.
- AI-Ready at Awareness on Skill 1; light Skill 2 and 3 use.

---

## AI Sub-Skills Activated

### Dominant (engagement-shaping)

- **[9-1 AI Service Blueprinting](../../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md)** — owned by Team Lead. The central artifact of this engagement: current-state vs target-state blueprint showing where AI sits in the claims workflow.
- **[9-5 AI Business Case & ROI Strategy](../../_ready_to_levelup/sub-skills/9-5-ai-business-case-and-roi-strategy.md)** — Team Lead frames the business case in Canvas-style artifacts. Three deliverable formats: impact mapping, business case, value proposition.

### Supporting (medium-weight)

- **[6-1 Algorithmic Risk & Bias Analysis](../../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md)** — Team Lead + Practitioner co-own. EU AI Act high-risk classification → mandatory bias and disclosure analysis.
- **[6-2 AI Transparency, Disclosure & Labeling](../../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md)** — Practitioner sketches disclosure patterns for the candidate workflow.
- **[8-1 AI UX Evaluation Methods](../../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md)** — Team Lead heuristic-evaluates the candidate AI-augmented flow against trust, fairness, and over-reliance heuristics.

### Light (background)

- **[3-1 AI Prompt Engineering](../../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md)** — Practitioner uses CodeMie + LLMs to synthesize interview transcripts and produce research summaries. Internal use only.
- **[3-5 AI Data Readiness](../../_ready_to_levelup/sub-skills/3-5-ai-data-readiness.md)** — Team Lead's awareness-level evaluation of client data infrastructure feasibility for AI.

### Not activated (out of scope for Discovery)

- Skills 4 (handoff — no delivery), 5 (no conversational scope), 7 (no production feedback loop yet).

---

## Tools Used

- **CodeMie** — primary research synthesis and BA assistant tool. Interview transcripts uploaded; CodeMie's BA assistant generates structured findings. Jira / Confluence integrations used to manage the engagement workspace.
- **Figma + Figma AI** — service blueprint artifacts, current-state vs target-state visualization, journey mapping.
- **Midjourney** — illustrative imagery for the final client deck (anonymized claim scenarios).
- **No external LLM use with client data** — all client data stayed in CodeMie / internal infrastructure due to GDPR and data residency constraints.

This places the engagement in **Constrained Mode Scenario B** (strict data policy). See [constrained-mode-playbook.md § Scenario B](../04_Playbooks/playbook-for-classic-and-regulated-projects.md#scenario-b--strict-data-policy-regulated-industry-pii-restrictions).

---

## Key Artifacts Produced

1. **Current-state service blueprint** — every step of claims processing today, including pain points and decision delays.
2. **Target-state service blueprint** — same shape, but with two candidate AI augmentation points (initial claim triage; fraud risk scoring), human-review gates explicitly marked.
3. **Algorithmic risk map** — EU AI Act classification confirmed; three high-risk decision points identified; mitigation patterns sketched.
4. **AI Business Value Identification report** — three Canvases (Business Model, Value Proposition, Business Value) framing the AI augmentation case for the client board.
5. **Heuristic evaluation report** — applying AI UX heuristics to the candidate target-state flow; trust, over-reliance, disclosure, bias surfaced as priorities.
6. **Delivery roadmap** — 18-month phased roadmap if the client proceeds; explicit "we will / we won't" scoping including a Tier 2 partner ask for Phase 2 (multi-agent orchestration when scale grows).

---

## Outcome

- Client decided to proceed with a **scoped Phase 1 pilot** (initial claim triage only; not fraud scoring in the first pilot).
- Phase 2 (fraud scoring) deferred pending Phase 1 validation; explicit signal to client that Phase 2 may require Tier 2 specialist involvement.
- The risk map and EU AI Act classification became contractual references for the Phase 1 delivery contract.

## Lessons Learned

- **The discovery probe in Day 1 saved 2 weeks.** Identifying GDPR Article 22 implications upfront prevented scope drift toward fully autonomous adjudication, which would have been illegal in the client's jurisdiction.
- **Constrained Mode discipline mattered.** Resisting the temptation to paste client interview transcripts into public LLMs preserved compliance and the client's trust.
- **The Canvas-style business case worked better than slide decks.** Client board engaged with the Value Proposition Canvas because it's a format they recognized from non-AI strategy work.
- **The "we will / we won't" scoping became the trust artifact.** Honest articulation of what we wouldn't deliver in Phase 1 made the client confident in what we would.

---

## What This Case Demonstrates

- AI Practitioner skills are valuable in Discovery even though no AI is being delivered yet — risk mapping, heuristic evaluation, and service blueprinting are AI-specific competencies that activate before any code is written.
- Tier 2 specialization is **optional even on regulated AI engagements**, as long as the Team Lead Designer can scope and the Practitioner can pre-evaluate.
- Constrained Mode Scenario B can be delivered with high quality using CodeMie + Figma + Midjourney as the core toolset.

## Related Documents

- [ai-profiles.md § Team Lead Designer](../02_Profiles/ai-augmented-designer-profiles.md#3-team-lead-designer)
- [constrained-mode-playbook.md § Scenario B](../04_Playbooks/playbook-for-classic-and-regulated-projects.md#scenario-b--strict-data-policy-regulated-industry-pii-restrictions)
- [first-week-on-ai-project.md](../04_Playbooks/first-week-on-ai-project.md) — the 5-day playbook this case followed in week 1
- [ai-project-discovery-questions.md](../04_Playbooks/ai-project-discovery-questions.md) — the probe that drove Day 1
