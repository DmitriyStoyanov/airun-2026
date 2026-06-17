## 2 — Materials and Links

### Required Materials

**Documents (canonical templates the module uses)**

- Opportunity brief template (14 fields including value hypothesis, six risk gates, ROI hypothesis with eval-shaped measurement, source trail, Responsible-AI section).
- Industry context pack template (vertical and horizontal variants).
- Decision Memory format — ADR shape adapted for discovery decisions; copy-paste skeleton and worked example in [`decision-NNN-template.md`](curriculum repo: `./modules/100-consulting-sme/decision-NNN-template.md`).
- ATX skill package — local package at `./modules/100-consulting-sme/atx-skill/`, developed by Antonio Di Marzo. Use `atx.zip` for Codex plugin import, `atx.skill` for Claude Code skill import, or `atx/skills/atx/SKILL.md` plus the relevant `atx/skills/atx/references/atx-*.md` file as attached context in another coding agent. The Deep kata series setup maps each kata to the right ATX mode and reference file.
- Eval rubric for opportunity briefs.
- NIST AI RMF *Govern / Map / Measure / Manage* cheat-sheet.
- EU AI Act risk-tier quick reference.
- *"Where AI should NOT be applied"* checklist from *Module 020 AI-Native SDLC Fundamentals*.

**Tools for AI-native discovery** — pick one per row. EPAM teams confirm allow-list status against the internal data-class matrix before pasting non-public material; external learners pick whichever vendor in each row they can access.

| Capability | Tools | Use in this block |
|---|---|---|
| Multi-source research synthesis | Perplexity Deep Research; ChatGPT / Claude / Gemini Deep Research modes; agentic browsers | Wide Katas K 1.W.2 market scan, K 1.W.5 use case generation; Deep Kata K 1.D.2 CSA |
| Document-grounded research | NotebookLM | Industry context pack drafting from curated PDFs, transcripts, internal docs |
| Customer-feedback synthesis | Dovetail; Insight7; BuildBetter; Gong | Wide Kata K 1.W.3 primary-signal synthesis (interviews, sales/support calls, NPS verbatims) |
| Call-transcript capture | Otter; Granola; Fireflies; Read.ai | Wide Kata K 1.W.3 / Vertical-SME interview capture |
| Opportunity Solution Trees & discovery mapping | Vistaly; Miro; FigJam | Continuous-discovery scaffolding; OST authoring |
| Wardley & strategic mapping | OnlineWardleyMaps; Miro; Lucidchart; ArcKit | Strategy-lens framing; build-vs-buy and commodity-vs-novel mapping |
| Context-pack & decision-memory storage | Atlan; Guru; Document360; Confluence | Discovery-as-asset storage with refresh discipline and provenance |
| Eval platforms | Confident AI; Braintrust; LangSmith; Galileo | Scoring opportunity briefs against the rubric; monitoring discovery-agent outputs |
| ATX reference assistant | Local ATX skill package (`./modules/100-consulting-sme/atx-skill/`) | Deep Katas K 1.D.1–K 1.D.8: reference assistant and reviewer for assessment, use-case scoring, agent mapping, and economics |
| Continuous-discovery orchestration | n8n; Make; LangGraph | Scheduled refresh of context packs, production-signal triggers |
| Role-agent build (for the Final Kata role-agent) | Claude Skills; OpenAI Agents SDK; Anthropic Computer Use; Cursor / Claude Code subagents | Building the Consulting/SME role-agent the Final Kata specs out; Deep Kata K 1.D.5 optional vibe-code prototype |
| Spreadsheet / ROI modelling | Google Sheets; Excel | Wide Kata K 1.W.7 ROI sketch; Deep Kata K 1.D.8 business case |
| Slide / narrative rendering | Gamma; Google Slides; Beautiful.ai | Wide Kata K 1.W.8 exec narrative; Deep Kata K 1.D.8 5-slide exec pack |
| Process / roadmap diagramming | draw.io; Whimsical; Miro | Deep Kata K 1.D.2 process map; Deep Kata K 1.D.7 roadmap |

### Internal Knowledge (EPAM-specific)

- Mature anonymised context packs from past EPAM engagements.
- EPAM AI-tool allow-list (data-class matrix) — canonical source for *"what can I paste where."*
- Internal AI-assisted research prompt library; Forward Deployed Engineering case studies.
- Consulting capability page on the internal playbook.

### External References (Optional) — self-study shelf

Organised by theme. Each is a primary source from the originator or standards body behind a method this module teaches — the course is self-contained, so reach for these only when you want the canonical text.

**Continuous Discovery & problem framing**
- [Teresa Torres — *Continuous Discovery Habits* and *Product Talk*](https://www.producttalk.org/). Canonical Opportunity Solution Tree source.
- [Tony Ulwick — *What Customers Want*](https://strategyn.com/jobs-to-be-done/) (Outcome-Driven Innovation / Jobs-to-be-Done).
- [Marty Cagan — Silicon Valley Product Group](https://www.svpg.com/). Origin of the four product risks.

**Strategic & landscape mapping**
- [Simon Wardley — *Wardley Maps*](https://learnwardleymapping.com/) (free under CC-BY-SA).
- [A.G. Lafley & Roger Martin — *Playing to Win*](https://www.playingtowin.com/). Five-question strategy cascade.
- W. Chan Kim & Renée Mauborgne — *Blue Ocean Strategy*. Reframing competitive landscapes by uncontested value attributes.
- Michael Porter — *Competitive Strategy* (Five Forces). Industry-structure baselining.

**Decision Memory & knowledge as asset**
- [Michael Nygard — *Documenting Architecture Decisions*](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) (2011). The ADR shape Decision Memory adapts.
- [ThoughtWorks Technology Radar — ADR entries](https://www.thoughtworks.com/radar). A decade of operator lessons.
- [`AGENTS.md` patterns](https://agentsmd.net/) (2026) — how project context for agents differs from ADRs.

**Forward Deployed Engineering & AI-native delivery**
- [Palantir — Forward Deployed Engineering](https://www.palantir.com/careers/forward-deployed-software-engineer/). Origin of the embedded engineer-consultant model.

**Storytelling & communication**
- Edward Tufte — *The Visual Display of Quantitative Information*.

**Responsible AI & governance**
- [NIST AI Risk Management Framework (AI RMF 1.0)](https://www.nist.gov/itl/ai-risk-management-framework). The Govern / Map / Measure / Manage spine.
- [EU AI Act (Regulation 2024/1689)](https://artificialintelligenceact.eu/). Risk-tier rules for any EU-touching system.
- ISO/IEC 42001:2023 — AI management system standard.
- Singapore IMDA agentic-AI governance framework (January 2026).
- Margaret Mitchell et al. — *Model Cards for Model Reporting*.
- Timnit Gebru et al. — *Datasheets for Datasets*.

**Context engineering**
- Anthropic engineering writing on context engineering (2025–2026).

### Reference Cases and task menu

Practice in this module runs against real project material. First choice is always your own current project — that is the highest-signal practice. The course maintains two standard fallback cases shared across every role module; full case details (scenario, stakeholders, scope, sample inputs) live in the course **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`).

**Pick ONE case and use it across every kata in this module.** The carry-forward chain only works if your artefacts compound on the same project. Switching cases mid-module breaks the chain.

- **Case A — Omnichannel Commerce Platform for a Global Retailer.** Meridian Retail Group unifies 22 country sites, 12 mobile apps, and 1,400 POS systems into a single headless commerce platform with shared identity, cart, and loyalty — 18 months, $42M, no Big Bang cutover, strict EU/JP/US regulatory layer.
- **Case B — Cloud-to-Cloud Migration of 50 Legacy Applications.** Kepler Insurance must move 50 critical applications from AWS and on-prem to Azure within 18 months — $31M remaining, zero downtime on claims, SOX-ready audit trail, 11 applications with no current owner.

**Recommended fit for Consulting/SME:** Case B is a slightly stronger fit when your engagement work centres on legacy / regulated / brownfield contexts; Case A is the stronger fit when it centres on customer-facing / multi-region opportunities. Both cases work — pick the one closer to your day job.

#### Role-specific task menu

When a kata asks you to *"name a real, recurring task,"* pick from this menu — these are tasks the Consulting/SME role would actually handle on each case.

**Case A — recurring tasks for Consulting/SME on the Meridian engagement:**

- Frame the unified-identity-and-loyalty opportunity as a four-gate AI-aware brief with the EU/JP/US regulatory layer named (GDPR, CCPA, PCI-DSS L1, PSD2 SCA, local payment-method requirements).
- Run a vertical-vs-horizontal SME triage call for a regional GM's payment-method dispute (Italy / Japan); record the triage decision in Decision Memory.
- Sketch ROI for *next-best-offer* personalisation across the headless platform with **eval-shaped metrics** (versioned ground truth, treatment/control on comparable carts), not adoption-shaped ones.
- Run the no-AI baseline against the proposed AI personalisation for cross-channel marketing — what would the best human-only segmentation do, and at what unit cost?
- Author the Responsible-AI section for the unified-customer-identity feature — consent across 22 country sites, cross-border data flows, contestability when an identity merge is wrong.

**Case B — recurring tasks for Consulting/SME on the Kepler engagement:**

- Reverse-engineer the value hypothesis for the 11 owner-less applications (which migrate, which retire, which retain) and frame each as a one-page brief with named binding gate.
- Run a six-gate evaluation on an AI-assisted application-discovery agent against the 50-app portfolio — name the dominant residual risk and the cheapest test.
- Sketch ROI for an AI-assisted compliance-documentation pipeline (SOX / GDPR / HIPAA / LGPD / APPI) — name the eval-shaped metric and the no-AI baseline.
- Frame the *demo / POC / operationally feasible* verdict for the NOTIFY-WORKER-V2 mystery-traffic investigation; name the conditions that would move the verdict up a tier.
- Author a Decision Memory entry for the rehost-vs-replatform call on a Tier-2 application with no current owner — name the rejected alternative, the reopening trigger, and the named downstream consumer.

---
