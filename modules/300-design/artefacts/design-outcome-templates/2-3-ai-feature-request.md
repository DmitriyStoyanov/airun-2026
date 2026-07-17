# AI Feature Request Template

> **Serves V6 skill:** [2-3 AI Value & Feasibility](../../ai-skills-for-levelup/sub-skills/2-3-ai-value-and-feasibility.md).
>
> **Purpose:** the one-page upstream brief a BA / PO writes to kick off design work on an AI feature. It captures business intent, regulatory and data scope, the approved-tools verdict, and the worst-case failure scenario — everything a designer needs to start authoring user stories and AI-AC without round-trips.
>
> **Format:** flat markdown, one screen of reading, no nested deliverables.
>
> **How to use:** copy this into the project as `<feature-name>-request.md` or paste the relevant blocks into Jira / Confluence; replace the example content with real feature data. Hand this to the designer before they start drafting the user story and base acceptance criteria. The upstream feasibility check — the approved-tools verdict plus the per-branch verdicts — feeds directly into this template.

<img src="../diagrams/augment-vs-automate-map.svg" alt="The augment-vs-automate map: it places each candidate task as augment or automate by risk and data readiness, leading to a go or no-go call." width="100%">

---

## 1. Feature & Owner *(REQUIRED)*

| Field | Value |
|---|---|
| **Feature name** | AI Insights panel (weekly portfolio summary) |
| **Requestor (BA / PO)** | A. Analyst |
| **Stakeholder (PM / SA)** | B. PM · C. Solution Architect |
| **Target sprint / milestone** | Sprint 7 (kickoff) → Sprint 9 (handoff) |
| **Linked feasibility verdict** | `kickoff-feasibility-verdict.md` (feasibility check output) |
| **Last updated** | 2026-05-27 |

---

## 2. Business goal *(REQUIRED)*

One sentence. Why this feature exists from the business's perspective.

> *Example:* "Cut the time portfolio managers spend on weekly client-prep reading from ~45 min to ~10 min by surfacing AI-generated summaries of holdings movement and source signals — so they can serve more clients per week without hiring more PMs."

---

## 3. User segment *(REQUIRED)*

| Field | Value |
|---|---|
| **Primary user role** | Portfolio Manager (wealth management, $5M+ AUM clients) |
| **User population size** | ~200 internal PMs across EU offices |
| **Frequency of use** | Once weekly, Monday morning before client calls |
| **Device / context** | Desktop dashboard, 09:00–10:00 local, focused reading |

---

## 4. Regulatory class *(REQUIRED)*

Check all that apply. Add specific articles / regulation references.

| Regulatory framework | Applies? | Specific clause |
|---|:---:|---|
| **EU AI Act** | [x] | High-risk system per Annex III §5 (credit / financial advisory adjacent) |
| **GDPR Article 22** | [x] | Solely-automated decision boundary check needed |
| **FCA / MiFID II** | [x] | FCA Article 22 — no investment-advice generation in AI output |
| **PSD2 / DORA** | [ ] | — |
| **Industry-specific (HIPAA, SOX, etc.)** | [ ] | — |
| **Client contractual gate** | [x] | Client legal pre-approval required for any AI-generated client-facing copy |

If the verdict is **Conditional** on any row above → the designer must address it in the refusal / fallback acceptance criteria and in the negative ("must NOT") acceptance criteria.

---

## 5. Data scope *(REQUIRED)*

| Field | Value |
|---|---|
| **PII present in input?** | Yes — client portfolio holdings (anonymisable for the AI model? **Yes** via a tokenisation layer) |
| **PII present in output?** | No — the output is summary text, no PII surfaced |
| **Sensitive non-PII?** | Yes — portfolio performance data (commercially sensitive) |
| **Data retention for AI processing** | 7 days max in vendor logs (per contract) |
| **Geographical data-residency constraint** | EU-only processing (Frankfurt region) |

---

## 6. Approved-tools verdict *(REQUIRED — carry forward from the feasibility check)*

| Branch | Verdict | Approved toolset |
|---|---|---|
| **Branch 1 — AI in design process** | Conditional | Cursor + Figma Make + Claude Code; DIAL (exposing Claude) for AC drafting · a text-to-image tool and an external AI prototyping tool forbidden until the vendor security review closes |
| **Branch 2 — AI in product** | Conditional | LLM via vendor X (EU-resident, audited); no client-facing AI without a human-in-the-loop sign-off |

Refer to `kickoff-feasibility-verdict.md` (feasibility check output) for the full reasoning + the gate questions answered.

---

## 7. Worst-case failure scenario *(REQUIRED)*

One paragraph. What is the worst thing this AI feature could do? The designer uses this to author the negative AC (must NOT).

> *Example:* "The AI summary recommends a 'buy / sell / hold' position on a holding, the PM relies on it without re-validating against source signals, the recommendation is wrong, the client loses money, and the FCA opens an investigation for unauthorised automated investment advice. Reputational + regulatory + financial exposure."

---

## 8. Success metrics *(REQUIRED)*

How will the team know this feature succeeded? Pre-launch + post-launch.

| Metric | Baseline | Target | Measurement window |
|---|---|---|---|
| **Time-to-client-prep** | 45 min | 10 min | Per-PM weekly average over 4 weeks post-launch |
| **PM adoption rate** | n/a | ≥ 70% weekly active | Sprint 14 |
| **AI-summary disagree rate** (PM edits or rejects the summary) | n/a | < 30% | Post-launch monthly |
| **Compliance incidents** | 0 | 0 (zero tolerance) | Continuous |

---

## 9. Out of scope for v1 *(REQUIRED)*

Be explicit. The designer needs to know what NOT to design.

- No real-time alerts (weekly only)
- No mobile (desktop-only v1)
- No multi-currency consolidation (EUR-only v1)
- No client-facing version (internal PM tool only)

---

## 10. Hand-off to the designer

Once filled, hand this to the designer at kickoff. The designer's first deliverable in response is the user story + base acceptance criteria.

If any **REQUIRED** field is blank → the brief is incomplete; do not schedule design work. Missing fields cause round-trips that eat sprint capacity.
