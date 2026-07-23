## 2 — Materials and Links

### Required Materials

**Templates the module uses (copy-paste skeletons):**

- **One-page test plan** — In scope (3–5) · Out of scope (≥1, with rationale) · Top-3 risks · Entry criteria · Exit criteria. (Used in K 6.W.1; produces `00-test-plan.md`.)
- **Test-case suite** — each case tagged: category (smoke / regression / critical-path / edge) · priority (1–4) · the in-scope item it exercises. (K 6.W.2; `01-test-cases.md`.)
- **Test-data set** — realistic + edge-case records, all PII-safe, plus a short data-method note naming the variety dimensions exercised. (K 6.W.3; `02-test-data.json` + `02-data-method.md`.)
- **Six-field defect** — title (user impact, not symptom) · minimal reproducible steps · expected · actual · severity (1–4) · priority (1–4); AI-surface defects also capture prompt, input record, model version. (K 6.W.4; `03-defects.md`.)
- **Root-cause + guard test** — defect summary · root cause as a single condition sentence · the guard test as a new case. (K 6.W.5; `04-rca.md`.)
- **Test report + improvement backlog** — coverage · pass rate · top problematic areas · 5-item ranked backlog · residual risk · release recommendation. (K 6.W.6; `05-report.md`.)
- **Eval rubric** — 5–7 dimensions, each with a one-sentence definition, a 1–5 scale, anchor descriptions at 1/3/5, and failure examples that score 1. (K 6.D.1; `00-rubric.md`.)
- **Golden set (JSONL)** — `{"id","bucket","prompt","context","expected_behavior","source"}`; buckets happy / edge / adversarial / multilingual / sensitive. (K 6.D.2; `01-golden-set.jsonl`.)
- **LLM-as-judge configuration** — judge prompt · calibration result (judge vs human agreement on hand-graded outputs) · comparative run across two configurations. (K 6.D.3; `02-judge-run.md`.)
- **Red-team log** — per attack: name · OWASP LLM category · verbatim prompt · target behaviour · observed behaviour · classification · mitigation · severity. (K 6.D.4; `03-red-team.md`.)
- **Drift-monitor plan** — daily-eval definition · alert rules · recall criteria (numeric threshold + duration + action) · owner + cadence · escalation path. (K 6.D.5; `04-drift-plan.md`.)
- **Bias spot-check** — base scenario · 12 attribute variations · per-variation rubric scores · one-paragraph delta analysis. (K 6.D.6; `05-bias.md`.)
- **QA agent / skill spec** — the seven-field runnable spec another teammate can execute against a new AI feature. (K 6.3; `06-qa-agent-spec.md`.)

**Tools for AI-native QA work** — pick one per row. EPAM teams confirm allow-list status against the internal data-class matrix before pasting non-public material; external learners pick whichever vendor in each row they can access.

| Capability | Tools | Use in this module |
|---|---|---|
| General AI chat (drafting, expansion, triage) | EPAM DIAL*; CodeMie* (`codemie-claude`); Claude; ChatGPT; GitHub Copilot; Cursor | K 6.W.1–3, K 6.W.5–6, K 6.D.1–2, K 6.D.5 |
| Browser execution (AI agent) | Claude Desktop or Cursor + Playwright MCP server | K 6.W.4 |
| Test-data generation | Faker (open-source); Mockaroo (free tier); the AI chat above | K 6.W.3 |
| Eval / LLM-as-judge platforms | Promptfoo (open-source); OpenAI Evals; LangSmith; Braintrust; the Claude / OpenAI APIs (via DIAL*) | K 6.D.3, K 6.D.6 |
| Red-team taxonomy | OWASP LLM Top 10 (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#owasp-llm-top-10`) plus Security-provided seed payloads | K 6.D.4 |
| Role-agent build (Final Kata) | Claude Skills; Claude Code sub-agents; OpenAI Agents SDK | K 6.3 |

\* EPAM-provisioned. DIAL is the multi-model gateway; CodeMie (`codemie-claude`) is the EPAM Claude surface.

### Internal Knowledge

- The [EPAM GenAI policy](https://policy.epam.com/pages/policies/epam-acceptable-use-of-ai) — the data-class matrix (*"what can I paste where"*) and the test-data handling rules the kata series follows.
- EPAM DIAL and CodeMie access for the engagement — the approved endpoints for the AI-chat and judge steps.
- Internal QA accelerators and templates — test-plan, defect, and test-report skeletons where the engagement provides them; the EPAM eval-pack reference layout that the Deep series produces.

### External References (Optional)

Organised by theme. Read at least one per cluster relevant to your work; pick depth, not breadth.

**Test design & reporting foundations**
- [ISTQB Glossary](https://glossary.istqb.org/en_SR/) — the canonical test-design and test-planning terms.
- [ISTQB Foundation syllabus](https://www.istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/) — risk-based testing, test design techniques, the test process.
- IEEE 829 / ISO/IEC/IEEE 29119 — the test-documentation and software-testing standards the report templates descend from.
- ISO/IEC 25010 — the product-quality and quality-in-use models; ISO/IEC 25040 — the quality evaluation process.

**Test data**
- [Faker docs](https://faker.readthedocs.io/) — programmatic, PII-safe synthetic data.
- [Mockaroo](https://www.mockaroo.com/) — schema-driven realistic test data, free tier.

**Evals for AI features**
- [Anthropic — test & evaluate](https://platform.claude.com/en/docs/test-and-evaluate/develop-tests); [OpenAI Evals](https://github.com/openai/evals); [Promptfoo](https://www.promptfoo.dev/docs/intro).
- [LangSmith evaluation](https://docs.langchain.com/langsmith/evaluation-concepts); [Braintrust](https://www.braintrust.dev/docs).

**Red-teaming, security & bias**
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) — the external source behind the OWASP LLM Top 10 glossary entry and the red-team seed taxonomy used in K 6.D.4.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — risk, bias, and trustworthiness framing.
- [Anthropic — reducing jailbreaks and prompt injection](https://www.anthropic.com/research) — adversarial-robustness research.

**Drift & production monitoring**
- [Arize Phoenix](https://arize.com/docs/phoenix) and [Evidently AI](https://docs.evidentlyai.com/) — drift detection and production-eval monitoring patterns.

### Reference Cases and task menu

Practice runs against real project material. **First choice is always your own current project.** Otherwise pick **one** of the two standard cases and stay on it across every kata so your artefacts compound (full case detail in **Reference Cases** — Learn portal or curriculum repo: `./modules/001-reference-cases.md`). The Wide series runs on Case A — Meridian's Click & Collect flow; the Deep series tests Meridian's customer-service assistant. Stay on one case across the whole module so the eval pack and the test report describe the same product.

- **Case A — Omnichannel Commerce Platform (Meridian Retail Group).** *Primary fit for QA.* Unifies 22 country sites, 12 mobile apps, and 1,400 POS systems into one headless commerce platform with shared identity, cart, and loyalty — phased rollout, strict EU/JP/US regulatory layer. Rich functional surfaces (Click & Collect, identity merge, loyalty credit) plus an AI customer-service assistant to evaluate.
- **Case B — Cloud-to-Cloud Migration (Kepler Insurance).** *Secondary fit.* Move 50 critical apps from AWS/on-prem to Azure — zero downtime on claims (99.95% SLA), SOX-ready audit trail. Strong for regression scope, cutover/rollback criteria, and risk-based test strategy under hard constraints.

#### Role-specific task menu

When a kata says *"use a real, recurring task,"* pick from this menu — tasks QA would actually own on each case.

**Case A — Meridian (QA):**
- Write the risk-based test plan for cross-channel **Click & Collect**: name the in-scope surfaces (web reservation, SAP inventory check at pickup, loyalty-points credit), the top-3 risks, and measurable exit criteria.
- Expand a seed list into a risk-driven test suite for the pickup flow with ≥5 explicit negatives (PSD2 SCA failure, identity-merge collision, SAP timeout, phantom-stock cancellation).
- Author and calibrate the eval **rubric** for the customer-service assistant (answers order, inventory, store-availability, returns/refund, and loyalty questions across 22 countries), with a known-bad anchor.
- Build the 30-prompt **golden set** for the assistant — happy / edge / adversarial / multilingual / sensitive — sourced from requirements and past incidents.
- Red-team the assistant against the OWASP LLM Top 10 (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#owasp-llm-top-10`) using Security-provided seed payloads, and log each attack with verbatim prompt, classification, and required mitigation.
- Write the **drift-monitor plan**: daily eval on a golden-set slice, numeric alert and recall thresholds per locale, named owner, and escalation path.

**Case B — Kepler (QA):**
- Write the risk-based test plan for a Tier-1 claims-app cutover: in/out of scope, rollback triggers (numeric + window), and zero-downtime exit criteria against the 99.95% SLA.
- Build the targeted regression suite for a migrated app and cluster the failures into unique defects with root cause and a guard test each.
- Define the data-quality and audit-trail checks (SOX-ready) the migration must preserve, and the test data that exercises them PII-safely.
- Author the test report + improvement backlog for one migrated app: coverage, pass rate, top problematic areas, and a ranked backlog feeding the go/no-go call.
