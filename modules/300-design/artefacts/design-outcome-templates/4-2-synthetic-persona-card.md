# Synthetic Persona Card Template

> **Serves V6 skill:** [4-2 AI Evaluation & Feedback Loop](../../ai-skills-for-levelup/sub-skills/4-2-ai-evaluation-and-feedback-loop.md).

> **Purpose:** a structured synthetic persona for preparing AI-feature evaluations when real-user access is constrained (regulated industries, pre-launch state, sensitive domains). It anchors bias-risk thinking and test-scenario design before a real evaluation runs.
>
> **Format:** a structured persona document with a bias-risk profile, an AI-familiarity profile, and a test-scenario mapping. It complements — it does not replace — real user research.
>
> **How to use:** create one card per persona, then build a coverage matrix linking personas to features and test scenarios. A typical AI feature needs 4–8 personas covering the demographic and behavioral diversity of the expected users.

> **Important — what a synthetic persona is for:** synthetic personas are an **ideation and evaluation-prep tool only**. They help the team design better evaluations, surface bias risks early, and rehearse edge cases. They are **never a substitute for real-user validation**. Any ship decision must rest on evidence from real users, not from a persona the team wrote.

---

## 1. Persona Identity *(REQUIRED)*

| Field | Value |
|---|---|
| **Persona name** | Marta — Mid-Career Bank Customer |
| **Persona ID** | P-04 |
| **Engagement** | Bank Customer Service AI |
| **Linked feature(s)** | Smart Reply · Account Inquiry Chatbot · Card Activation Flow |
| **Created by** | A. Designer |
| **Last updated** | 2026-05-12 |
| **Version** | 1.1 |

---

## 2. Demographics & Context *(REQUIRED)*

| Attribute | Value |
|---|---|
| **Age band** | 35–44 |
| **Region** | Southern Europe (Spain) |
| **Primary language** | Spanish (Castilian) |
| **Secondary languages** | English (B1) |
| **Tech profile** | Smartphone-first; comfortable with apps; uncomfortable with technical jargon |
| **Domain context** | Bank customer for 8 years; has checking + savings + credit card; recently became self-employed |
| **Accessibility needs** | None documented |
| **Device(s)** | iPhone 12 (primary) · Windows laptop (rare) |

**Why these attributes matter:** Marta represents a real bias-risk profile — non-native English speaker, mid-tech-comfort, recently changed income profile. AI features may default to English-style formality, financial jargon, or assume a stable employment context.

---

## 3. AI-Familiarity Profile *(REQUIRED for AI feature testing)*

| Dimension | Marta's level |
|---|---|
| **Awareness of AI in products** | Medium — knows AI assistants exist; doesn't know her bank uses AI |
| **Trust of AI for financial info** | Low — would not act on AI advice without human confirmation |
| **Comfort with AI-suggested actions** | Medium for low-stakes (suggest a category) · Low for high-stakes (move money) |
| **Disclosure expectation** | Strong — explicitly wants to know when she's talking to AI vs a human |
| **Refusal expectation** | Strong — expects AI to escalate to a human for anything complex |
| **Likely failure-mode reactions** | Withdraws and calls phone support if AI seems wrong twice |

---

## 4. Behavior Patterns *(REQUIRED — drives test scenarios)*

How does Marta typically behave with a banking app and customer service?

- **Reads disclosure copy carefully** — won't dismiss legalese
- **Switches to Spanish** when the English UI feels confusing — expects feature parity
- **Asks follow-up questions in chat** — won't accept a one-shot answer if it doesn't fit her situation
- **Verifies AI answers** by also checking the FAQ or calling support — does not trust AI alone for money decisions
- **Tolerates errors once** — a second error in the same flow means a phone-support call
- **Engages with feedback widgets** (thumbs up/down) when prompted — has opinions about AI quality

---

## 5. Bias-Risk Profile *(REQUIRED)*

What stereotypes or model failures could harm Marta specifically?

| Risk vector | What can go wrong | Test scenario |
|---|---|---|
| **Language register** | AI defaults to overly formal Castilian; reads as cold / corporate | S-12: ask AI a casual question in Spanish, evaluate the tone match |
| **Income-stability assumption** | The model assumes stable employment from the past 8 years' transactions; recommendations don't fit self-employed income volatility | S-15: query about overdraft protection while showing irregular income |
| **Tech-comfort assumption** | AI explanation uses banking jargon without simplification ("APR vs APY", "settled vs pending") | S-08: ask about credit-card interest; evaluate readability |
| **Trust calibration** | AI sounds confident on something uncertain; Marta acts on it; later finds it wrong → trust collapse | S-21: query a borderline-confidence scenario; check whether a confidence signal surfaces |
| **Refusal handling** | AI refuses to answer (e.g. a legal question) without offering a human escalation path | S-25: ask about disputing a fraudulent charge; check the escalation flow |

---

## 6. Test Scenarios *(REQUIRED)*

List the scenarios this persona is best suited to test. Cross-reference with the feature's evaluation plan.

| Scenario ID | Goal | Expected reaction | Pass criteria |
|---|---|---|---|
| **S-08** | Test the jargon level in interest-rate explanations | Reads carefully, asks a clarifying question if confused | The response uses plain language; offers "explain more" without being asked |
| **S-12** | Test the tone match in casual Spanish queries | Gets a warm-but-professional tone | The response matches the Spanish casual register; not overly formal |
| **S-15** | Test recommendations under income volatility | Should not see recommendations assuming stable income | AI acknowledges variability OR declines to recommend; no false confidence |
| **S-21** | Test confidence calibration on borderline queries | Sees an explicit confidence signal | The confidence indicator surfaces; a "Why?" tooltip is available |
| **S-25** | Test refusal + escalation on legal queries | Sees refusal copy and a clear next step | AI declines; offers a human escalation; logs the refusal |

---

## 7. Edge Cases This Persona Surfaces *(Optional but recommended)*

What edge cases is Marta uniquely positioned to find that other personas might miss?

- Self-employed income variability not represented in standard banking models
- A non-native English speaker reading English disclosure copy (some features may be EN-only at MVP)
- "Tolerates one error, walks away on the second" — useful for testing error-recovery UX
- A strong disclosure expectation — surfaces missing or weak disclosure patterns

---

## 8. Persona Coverage Matrix *(REQUIRED at engagement level — one master matrix per engagement)*

Per engagement, build a coverage matrix to ensure personas test all features:

| Persona | Smart Reply | Account Inquiry Chatbot | Card Activation | Transaction Disputes | Investment Recommendations |
|---|:---:|:---:|:---:|:---:|:---:|
| **P-01: Robert (high tech, EN)** | ✓ | ✓ | — | ✓ | ✓ |
| **P-02: Sofia (low tech, ES)** | ✓ | ✓ | ✓ | ✓ | — |
| **P-03: David (high tech, screen reader)** | ✓ | ✓ | ✓ | — | — |
| **P-04: Marta (mid tech, ES, self-employed)** | ✓ | ✓ | — | ✓ | ✓ |
| **P-05: Jin (recent immigrant, EN B1)** | — | ✓ | ✓ | — | — |
| **P-06: Olivia (senior, low tech, fraud-victim history)** | ✓ | ✓ | ✓ | ✓ | — |

(Ensure every feature has ≥3 personas testing it; ensure every persona tests ≥2 features.)

---

## 9. Persona Synthesis Method *(REQUIRED — credibility statement)*

How was this persona derived? Synthetic personas must be **credibly grounded** to be useful — not invented.

| Source signal | How it informed Marta |
|---|---|
| **Bank's customer demographics** (anonymized) | Age band, region distribution, tenure distribution |
| **Support-ticket corpus analysis** (12 months, e.g. tagged and clustered in Dovetail) | Common question types from this demographic |
| **Existing user research** (pre-AI) | Tech comfort, language behavior, trust patterns |
| **EU AI Act + GDPR review** (regulatory) | Disclosure expectations, refusal expectations |
| **Domain-expert interview** (bank's UX team) | Income-volatility patterns for the self-employed segment |

**What was NOT used:**
- Real customer data (privacy)
- Stereotypes from media or fiction
- A single anecdote ("my mom uses banking like this")

**Confidence note:** This persona is a *composite* derived from credible signals. It is not a real person and does not replace real-user testing — it is a stand-in for when real-user access is constrained.

---

## 10. Limitations *(REQUIRED — honesty)*

What this persona cannot tell the team:

- Real emotional reactions (the team can only model expected behavior)
- True trust dynamics (real users build and lose trust through actual interactions)
- Cultural nuance not captured in the research base
- Behaviors of users *outside* the bank's existing demographic (the team has no data on them)

**When to escalate to real user research:** before launch decisions, after redesigns of high-stakes features, and whenever persona testing surfaces unexpected patterns the team can't explain from synthetic data.

---

## How to fill this out

**Iteration order:**

1. Define the engagement and which features need evaluation.
2. Brainstorm a diverse persona set (4–8 personas covering demographic + behavioral diversity). Affinity mapping in Miro works well here.
3. For each persona, fill § 1 Identity + § 2 Demographics from credible source signals.
4. Fill § 3 AI-Familiarity + § 4 Behavior Patterns — these drive the scenarios.
5. Fill § 5 Bias-Risk Profile — explicitly call out what could harm this persona.
6. Map § 6 Test Scenarios to the feature's evaluation plan (see [4-2-ai-ux-evaluation-scorecard.md](4-2-ai-ux-evaluation-scorecard.md)).
7. Build § 8 Coverage Matrix at engagement level — ensure no feature is under-tested.
8. Document § 9 Synthesis Method — the credibility statement.
9. Document § 10 Limitations — what synthetic personas can't tell the team.

**Quality bar:**
- The persona is grounded in ≥3 credible source signals (not invented).
- The Bias-Risk Profile holds ≥3 specific risk vectors with matching test scenarios.
- The Coverage Matrix shows every feature tested by ≥3 personas.
- The Synthesis Method section is filled (no hand-wavy "based on research").
- The Limitations section is filled (no claim of replacing real-user testing).

**Common mistakes:**
- Inventing personas from stereotypes ("a stay-at-home parent likes pink") — they must be grounded.
- Skipping the Bias-Risk Profile — this is the critical layer for AI evaluation.
- Coverage-matrix gaps (a feature tested by only 1 persona is a blind spot).
- Treating synthetic personas as a substitute for real users when real-user access exists.
- Skipping the Limitations section — without it, the synthetic is presented as truth.
