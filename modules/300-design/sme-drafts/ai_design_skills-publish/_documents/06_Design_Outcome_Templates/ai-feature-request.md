# AI Feature Request Template

> **Purpose:** the one-page upstream brief a BA / PO writes to kick off design work on an AI feature. Captures business intent, regulatory and data scope, approved-tools verdict, and the worst-case failure scenario — everything a designer needs to start authoring user stories and AI-AC without round-trips.
>
> **Format:** flat markdown, one screen of reading, no nested deliverables.
>
> **How to use:** copy into your project as `<feature-name>-request.md` or paste relevant blocks into Jira / Confluence; replace example content with real feature data. Hand this to the designer before they open [Kata 300.1.2 — Draft user story + base AC](https://git.epam.com/epmc-uxd/ai_design_skills/-/blob/publish/ai-sdlc-bootcamp/module-300-design.md#kata-30012--draft-user-story--base-ac-25-min). The output of the [Kata 300.1.1 — Feasibility check](https://git.epam.com/epmc-uxd/ai_design_skills/-/blob/publish/ai-sdlc-bootcamp/module-300-design.md#kata-30011--feasibility-check-10-min) (approved-tools verdict + branch verdicts) feeds directly into this template.

---

## 1. Feature & Owner *(REQUIRED)*

| Field | Value |
|---|---|
| **Feature name** | AI Insights panel (weekly portfolio summary) |
| **Requestor (BA / PO)** | A. Analyst |
| **Stakeholder (PM / SA)** | B. PM · C. Solution Architect |
| **Target sprint / milestone** | Sprint 7 (kickoff) → Sprint 9 (handoff) |
| **Linked feasibility verdict** | `kickoff-feasibility-verdict.md` (Kata 300.1.1 output) |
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

If verdict is **Conditional** on any row above → designer must address in AI-AC2 (refusal / fallback) and AI-AC6 (negative AC).

---

## 5. Data scope *(REQUIRED)*

| Field | Value |
|---|---|
| **PII present in input?** | Yes — client portfolio holdings (anonymisable for AI model? **Yes** via tokenisation layer) |
| **PII present in output?** | No — output is summary text, no PII surfaced |
| **Sensitive non-PII?** | Yes — portfolio performance data (commercially sensitive) |
| **Data retention for AI processing** | 7 days max in vendor logs (per contract) |
| **Geographical data-residency constraint** | EU-only processing (Frankfurt region) |

---

## 6. Approved-tools verdict *(REQUIRED — carry forward from Kata 300.1.1)*

| Branch | Verdict | Approved toolset |
|---|---|---|
| **Branch 1 — AI in design process** | Conditional | Cursor + Figma AI + Claude Code; CodeMie Claude for AC drafting · Midjourney / Lovable forbidden until vendor security review closes |
| **Branch 2 — AI in product** | Conditional | LLM via vendor X (EU-resident, audited); no client-facing AI without human-in-the-loop sign-off |

Refer to `kickoff-feasibility-verdict.md` (Kata 300.1.1 output) for the full reasoning + gate questions answered.

---

## 7. Worst-case failure scenario *(REQUIRED)*

One paragraph. What is the worst thing this AI feature could do? Designer uses this to author negative AC (must NOT).

> *Example:* "AI summary recommends a 'buy / sell / hold' position on a holding, the PM relies on it without re-validating against source signals, the recommendation is wrong, the client loses money, FCA opens an investigation for unauthorised automated investment advice. Reputational + regulatory + financial exposure."

---

## 8. Success metrics *(REQUIRED)*

How will we know this feature succeeded? Pre-launch + post-launch.

| Metric | Baseline | Target | Measurement window |
|---|---|---|---|
| **Time-to-client-prep** | 45 min | 10 min | Per-PM weekly average over 4 weeks post-launch |
| **PM adoption rate** | n/a | ≥ 70% weekly active | Sprint 14 |
| **AI-summary disagree rate** (PM edits or rejects summary) | n/a | < 30% | Post-launch monthly |
| **Compliance incidents** | 0 | 0 (zero tolerance) | Continuous |

---

## 9. Out of scope for v1 *(REQUIRED)*

Be explicit. The designer needs to know what NOT to design.

- No real-time alerts (weekly only)
- No mobile (desktop-only v1)
- No multi-currency consolidation (EUR-only v1)
- No client-facing version (internal PM tool only)

---

## 10. Hand-off to designer

Once filled, hand this to the designer at kickoff. The designer's first deliverable in response is the user story + base AC (Kata 300.1.2 in Module 300 of the bootcamp).

If any **REQUIRED** field is blank → the brief is incomplete; do not schedule design work. Missing fields cause round-trips that eat sprint capacity.
