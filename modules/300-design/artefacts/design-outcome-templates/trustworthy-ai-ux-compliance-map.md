# AI UX Compliance Map — Harm Scenarios + Per-Feature Evidence

> **Serves V6 skill:** [Trustworthy AI Design](../../ai-skills-for-levelup/sub-skills/trustworthy-ai-design.md).
>
> **Purpose:** two linked artifacts for one AI feature. (a) An *early harm-scenario map* run before the design is fixed, to surface where the feature could cause harm and how the design will mitigate it. (b) A *per-feature compliance map* that ties each regulatory or accessibility requirement to the concrete on-screen UI evidence that satisfies it, with a status and an owner. A bias-check section connects the two: where outputs could skew by group, and the design-side mitigation.
>
> **Format:** Markdown tables, one feature per file. The harm-scenario map is written first (discovery / definition phase); the compliance map and bias-check are filled as the design takes shape and reviewed again before launch.
>
> **How to use:** copy this into the project as `<feature-name>-ux-compliance-map.md`. Replace the worked example with the real feature. The harm map feeds the mitigations; the mitigations become rows in the compliance map; the compliance map's evidence column points at real screens and components.
>
> **The fence:** computing fairness metrics — disparate-impact ratios, group accuracy gaps, statistical parity — is ML / Data Science work. The designer owns the *surface* and the *evidence map*: which harms are plausible, which UI element discloses, corrects, or constrains an output, and whether each requirement is visibly met. Name the metric the data team must supply; do not compute it here.

<img src="../diagrams/ai-ux-compliance-map.svg" alt="The AI UX compliance map: it links each legal requirement, such as EU AI Act oversight or GDPR correction, to the on-screen control that satisfies it." width="100%">

---

## 1. Feature & Owner *(REQUIRED)*

| Field | Value |
|---|---|
| **Feature name** | AI Candidate Screening Assistant |
| **What it does** | Ranks job applicants and surfaces a "fit summary" to recruiters |
| **Jurisdiction(s)** | EU (EU AI Act high-risk: employment) · UK |
| **Linked SPEC** | `spec-md-candidate-screening.md` |
| **Linked governance record** | [`trustworthy-provenance-governance-record.md`](trustworthy-provenance-governance-record.md) |
| **Design owner** | A. Designer |
| **Compliance / legal partner** | B. Counsel |
| **Data / ML partner** | C. Data Scientist (owns fairness metrics) |
| **Last updated** | 2026-06-25 |

> High-risk use cases (employment, credit, essential services) carry the heaviest EU AI Act duties. State the risk classification here — it sets how much of this map is mandatory.

---

## 2. Early Harm-Scenario Map *(REQUIRED — fill before the design is fixed)*

Run this as a structured brainstorm at the discovery / definition stage. List plausible harms regardless of likelihood; rate each, then attach a design-side mitigation. This is the input to the rest of the file.

**Likelihood:** Low / Medium / High — the chance the harm occurs in normal use.
**Severity:** Low / Medium / High — the impact on the affected person if it does.

| # | Potential harm | Affected stakeholder / group | Likelihood | Severity | Design-side mitigation |
|---|---|---|---|---|---|
| H1 | Strong applicants filtered out by a skewed ranking | Candidates (esp. non-traditional career paths, career gaps) | Medium | High | The ranking is shown as a *signal*, not a verdict; the recruiter must review the full application; no auto-reject path exists |
| H2 | Ranking reflects gendered or ethnic patterns in historic hiring data | Candidates in under-represented groups | Medium | High | Per-group outcome monitoring requested from Data (see §4); the UI shows reasons behind a rank so a recruiter can spot a spurious one |
| H3 | Recruiter over-trusts the "fit summary" and stops reading | Candidates; recruiter (quality of decision) | High | Medium | The summary is labelled "AI-generated — verify against the application"; key claims link to their source in the CV |
| H4 | Candidate never told AI was used in screening | Candidates | High | High | Standing disclosure in the application flow; on request, an explanation of the AI's role (EU AI Act Art. 50 + high-risk transparency) |
| H5 | Disability disclosed in a CV penalised by the model | Candidates with disabilities | Low | High | Sensitive attributes excluded from input where feasible; flagged to Data for a group-accuracy check; the recruiter can correct a rank |
| H6 | Screen-reader users cannot perceive the rank or its caveats | Recruiters with disabilities | Medium | High | The rank and confidence announced as text, not colour alone (WCAG 1.4.1); caveats in the accessibility tree |

> If a harm has High severity and no credible mitigation, that is a *finding* — escalate to the governance record's block path, do not ship around it.

---

## 3. Per-Feature Compliance Map *(REQUIRED)*

One row per requirement. The point of this table is the **UI evidence** column: an auditor should be able to open the named screen or component and see the requirement met. "Met" with no evidence is not met.

**Status:** Met / Gap / N/A. A **Gap** must have an owner and a target.

| # | Requirement (source) | What the regulation needs | UI evidence (screen / component) | Status | Owner |
|---|---|---|---|---|---|
| C1 | EU AI Act Art. 50 — transparency | The user must be informed they are interacting with / subject to an AI system | "How this shortlist is built" notice on the recruiter dashboard; candidate-facing disclosure in the application confirmation screen | Met | Designer |
| C2 | EU AI Act high-risk — human oversight | A human can understand, override, and not be auto-bound by the output | The rank is advisory; "Open full application" is the primary action; no auto-reject; the override is logged | Met | Designer |
| C3 | GDPR Art. 22 — no solely automated decision with legal/significant effect | The right not to be subject to a decision based solely on automated processing | No screen finalises a rejection from the AI rank alone; the recruiter decision is a required, logged step | Met | Designer + Eng |
| C4 | GDPR Art. 13–15 — right to explanation / access | Meaningful information about the logic involved | A "Why this rank?" panel listing the top contributing factors, sourced from the application | Gap — panel designed, content from Data pending | Designer / Data |
| C5 | GDPR Art. 5 — data minimisation | Only data necessary for the purpose is processed | The input scope documented; sensitive fields excluded; shown to the recruiter as "factors used" | Met | Data |
| C6 | WCAG 2.2 AA 1.4.1 — use of colour | Information not conveyed by colour alone | Confidence shown as label + icon + text, not only the rank colour | Met | Designer |
| C7 | WCAG 2.2 AA 4.1.2 — name/role/value | The status of components exposed to assistive tech | The rank, confidence, and AI label exposed in the accessibility tree; tested on VoiceOver / NVDA | Gap — NVDA pass not yet run | Designer / QA |
| C8 | Candidate marketing imagery on the careers page | (no AI imagery in this feature) | — | N/A | — |

> Tie requirements to *real* components. If the screen does not exist yet, the status is **Gap**, not Met. Re-run this table at the pre-launch review gate in the governance record.

---

## 4. Per-Feature Bias Check *(REQUIRED)*

Where could outputs skew by group, and what does the *design* do about it? This section names the metric the data team must supply and the user-facing mitigation the designer owns. Do not compute the metric here.

| # | Where output could skew | Group axis | Metric to request from Data | Design-side mitigation (what the user sees) |
|---|---|---|---|---|
| B1 | Overall rank distribution | Gender | Selection-rate ratio across groups (e.g. four-fifths / disparate-impact) | The rank framed as advisory; the recruiter sees contributing factors and can correct |
| B2 | "Fit summary" wording | Ethnicity, inferred from name/region | Group accuracy gap on a labelled test set | The summary labelled AI-generated; claims link to the CV source; the style guide forbids subjective character wording |
| B3 | Ranking of career-gap applicants | Parental / caregiving status, disability | False-negative rate for the affected segment | No auto-reject; "career gap" never shown as a negative factor; recruiter review required |
| B4 | Confidence calibration | Non-native-language CVs | Calibration error per language band | Confidence shown honestly per item; low-confidence ranks carry a "review carefully" caveat |

**Mitigation rules (design-side, enforced in the UI):**
- Never display subjective character judgements ("seems unmotivated") — only sourced, factual signals.
- A low-confidence rank always carries a visible caveat and a clear path to the full application.
- Any rank can be overridden, and the override is the logged decision of record.

> Pass / fail on the *metrics* is a Data Science gate. This file records that the gate exists, who owns it, and what the UI does in both the pass and the not-yet-passed state.

---

## 5. Open Gaps & Sign-off *(REQUIRED before launch)*

| Gap (from §3 / §4) | Owner | Target date | Blocks launch? |
|---|---|---|---|
| C4 — "Why this rank?" content from Data | Designer / Data | 2026-07-04 | Yes |
| C7 — NVDA accessibility pass | Designer / QA | 2026-07-02 | Yes |
| B1 — selection-rate ratio not yet reported | Data | 2026-07-08 | Yes (high-risk) |

| Sign-off | Name | Date |
|---|---|---|
| Design owner | | |
| Compliance / legal | | |
| Data / ML (fairness metrics) | | |

---

## How to fill this out (template guidance)

**Iteration order:**

1. **§2 Harm-scenario map first**, before the design is locked — it is cheap to change a design at this stage and expensive later.
2. Turn each mitigation into a design decision, then into a **§3** compliance row with real UI evidence.
3. Fill **§4 bias check** with the Data partner — the designer names the metric and owns the surface; the Data partner computes and gates.
4. Roll unresolved items into **§5** and run the table again at the governance review gate.

**Quality bar:**
- Every §3 row points at a named screen or component, not "the design system".
- Every Gap has an owner and a date; high-risk gaps are marked as launch-blocking.
- Harms rated High/High either have a credible mitigation or an escalation, never silence.
- The bias check names the *metric* and the *UI behaviour* in both the pass and not-yet states.

**Common mistakes to avoid:**
- Marking a requirement "Met" with no UI evidence.
- Writing the harm map *after* the design is finished — it becomes a rationalisation, not a safeguard.
- Claiming to compute fairness metrics in design — name them and assign Data instead.
- Treating accessibility as separate from compliance — it is a requirement row like any other.
- Listing harms but no mitigations, or mitigations with no on-screen manifestation.
