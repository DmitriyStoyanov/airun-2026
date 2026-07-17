# AI Provenance & Governance Record

> **Serves V6 skill:** [Trustworthy AI Design](../../ai-skills-for-levelup/sub-skills/trustworthy-ai-design.md).
>
> **Purpose:** the standing record that keeps AI use across a product accountable. Three parts. (a) A *provenance / disclosure record schema* — the fields logged for every AI output or feature, so there is always a paper trail of what was generated, by which model, when, with what consent, and what the user was told. (b) *Ship / block decision rights* — a RACI-style table of who may ship, who may block, and who must review, per risk level. (c) *Review gates* — the checkpoints an AI feature passes before it launches.
>
> **Format:** Markdown. The schema is a field definition the team implements in a log or data store; the decision-rights and gates are tables the team maintains as policy.
>
> **How to use:** keep one of these per product or product area as a living document. New AI features register against it: they adopt the schema, find their risk level in the decision-rights table, and pass the review gates. Reference it from each feature's compliance map.
>
> **This is the standing record across features** — distinct from the single-feature [AI UX compliance map](trustworthy-ai-ux-compliance-map.md), which audits one feature's requirements against its on-screen evidence. This file is the policy and the paper trail that all features sit under.
>
> **The fence:** the designer designs the schema, the decision-rights, and the gates, and owns the *disclosure surface*. Legal owns what the law requires; ML / Data owns model behaviour and metrics. This record names those owners; it does not replace them.

<img src="../diagrams/provenance-and-governance.svg" alt="The provenance and governance record: the fields logged for each AI output, the content-disclosure marking, and the named ship-or-block gates with their owners." width="100%">

---

## 1. Scope & Owner *(REQUIRED)*

| Field | Value |
|---|---|
| **Product / area** | Marketing Studio (AI-assisted content + support) |
| **Features under this record** | AI-generated marketing imagery · Support assistant (chat) |
| **Governance owner** | A. Design Lead |
| **Legal / compliance** | B. Counsel |
| **Data / ML owner** | C. ML Lead |
| **Standard(s) referenced** | EU AI Act · GDPR · C2PA content credentials · IBM FactSheets (model documentation) |
| **Last reviewed** | 2026-06-25 |

---

## 2. Provenance / Disclosure Record Schema *(REQUIRED)*

The fields logged for every AI output or AI-touched feature. Implement them as a record written at generation time and retrievable for audit. Not every field applies to every feature; mark N/A rather than leaving a blank.

| Field | What it captures | Example value |
|---|---|---|
| `record_id` | A unique ID for this output / event | `gen-2026-0625-04417` |
| `feature` | Which AI feature produced it | AI-generated marketing imagery |
| `model_name` | The model used | (vendor model, via DIAL gateway) |
| `model_version` | The exact version / checkpoint | `v4.2-2026-05` |
| `prompt_spec_version` | The version of the prompt or generation spec | `imagery-prompt-v7` |
| `data_sources` | Inputs / reference assets / grounding data | brand asset library `2026-Q2`; brief `BRF-1183` |
| `consent_basis` | The legal basis / user consent for the input data | brand-owned assets; no third-party personal data |
| `generation_timestamp` | When it was generated (UTC) | `2026-06-25T09:14:00Z` |
| `human_review_status` | Reviewed / edited / approved / rejected — by whom | Approved · D. Brand Reviewer |
| `disclosure_shown` | What the end user was told, and where | "AI-generated image" caption on the asset |
| `content_credential` | C2PA / content-credential note | C2PA manifest attached at export |
| `model_doc_ref` | A link to the model's FactSheet / model card | `factsheet-imagery-v4.md` |
| `retention` | How long the record is kept | 3 years (per policy) |

> The schema is the *paper trail*. If an output is ever challenged — "is this real, who made it, was AI used?" — every answer is a field in this record.

**Worked example — one record (AI marketing image):**

| Field | Value |
|---|---|
| `record_id` | `gen-2026-0625-04417` |
| `feature` | AI-generated marketing imagery |
| `model_version` | `v4.2-2026-05` (via DIAL) |
| `prompt_spec_version` | `imagery-prompt-v7` |
| `data_sources` | brand library `2026-Q2`; brief `BRF-1183` |
| `human_review_status` | Approved · D. Brand Reviewer · 2026-06-25 |
| `disclosure_shown` | "AI-generated" caption + alt text |
| `content_credential` | C2PA manifest at export |

---

## 3. Ship / Block Decision Rights *(REQUIRED)*

Who may ship, who may block, who must review — by risk level. The **risk level** follows the harm-scenario severity in each feature's compliance map.

**RACI key:** R = Responsible (does the work / makes the call) · A = Accountable (owns the outcome) · C = Consulted (must be reviewed) · I = Informed.

| Risk level | Example feature | Ship decision | Block authority | Must review (C) | Informed (I) |
|---|---|---|---|---|---|
| **Low** — cosmetic, no personal data, easily reversible | Internal copy suggestions | Design Lead (A/R) | Design Lead | Peer designer | Product |
| **Medium** — user-facing, content shown externally | AI marketing imagery | Design Lead (R) · Brand Lead (A) | Brand Lead · Legal | Brand reviewer · Legal | Product · ML |
| **High** — affects rights, money, or safety; or EU AI Act high-risk | Support assistant making account changes | Product Lead (A) · Design Lead (R) | **Legal · ML Lead · Design Lead (any one may block)** | Legal · ML · Accessibility · Security | Exec sponsor |

> The single rule that matters: at **High** risk, any one of Legal, ML, or Design can block, and no one ships without all required reviews complete. The block right is not advisory.

---

## 4. Review Gates *(REQUIRED)*

The checkpoints an AI feature passes before launch. A gate is passed only when its required reviewers (from §3) sign off and its artifacts exist.

| Gate | When | What is checked | Required artifact | Sign-off (per §3 risk level) |
|---|---|---|---|---|
| **G1 — Concept** | Before build | Harm-scenario map run; risk level set | Feature compliance map §2 | Design Lead |
| **G2 — Provenance wired** | During build | Schema (§2) implemented; disclosure designed | Sample provenance record + disclosure mockup | Design Lead · Legal (med/high) |
| **G3 — Compliance evidence** | Pre-launch | Every requirement Met or a tracked Gap; bias metrics reported | Completed compliance map §3 + §4 | Per risk level (see §3) |
| **G4 — Accessibility** | Pre-launch | WCAG checks on AI components passed | Accessibility test result | Designer · QA |
| **G5 — Launch** | Launch | All blocking gaps closed; decision-rights sign-off recorded | This record + compliance map | Accountable owner per §3 |

**Worked example — Support assistant (High risk) at G3:**
the compliance map shows two launch-blocking gaps (group accuracy gap not yet reported; escalation-to-human flow not yet built). The ML Lead exercises the block right at G3. The feature does not reach G5 until both gaps close and Legal, ML, Accessibility, and Security have all signed off.

---

## 5. Feature Register *(REQUIRED — living)*

| Feature | Risk level | Last gate passed | Provenance record live? | Compliance map link |
|---|---|---|---|---|
| AI marketing imagery | Medium | G5 — launched | Yes | `marketing-imagery-ux-compliance-map.md` |
| Support assistant | High | G2 | Yes (logging on) | `support-assistant-ux-compliance-map.md` |

---

## How to fill this out (template guidance)

**Iteration order:**

1. Stand up **§2 the schema** once for the product — every feature reuses it.
2. Agree **§3 decision rights** with Legal and ML before the first feature ships, not during a crisis.
3. Define **§4 gates**; from then on each new feature simply walks them.
4. Maintain **§5 the register** as the live index of where each feature stands.

**Quality bar:**
- Every AI output is reconstructable from its provenance record alone.
- Every risk level names a real person/role for ship and block — no "the team decides".
- The block right at High risk is unambiguous and held by more than one party.
- Each gate has a required artifact, not just a meeting.

**Common mistakes to avoid:**
- A schema with no `model_version` or `human_review_status` — the two fields most asked about in an audit.
- Decision rights where the same role both ships and blocks at High risk (no independent check).
- Gates that are meetings with no artifact, so "passed" means nothing later.
- Confusing this record with a single feature's compliance map — this is the *standing policy and paper trail*; the compliance map is the *per-feature evidence*.
- Designing disclosure as an afterthought instead of a logged, required field.
