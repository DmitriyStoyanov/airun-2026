# Synthetic Persona Card Template

> **Purpose:** structured synthetic persona for testing AI features when real-user access is constrained (regulated industries, pre-launch state, sensitive domains). Anchors AI Practitioner Expected sub-skill 8-6.
>
> **Format:** structured persona document with bias-risk profile, AI-familiarity profile, and test scenario mapping. Complements (not replaces) real user research where possible.
>
> **How to use:** create one card per persona; build a coverage matrix linking personas to features and test scenarios. A typical AI feature needs 4–8 personas covering the demographic + behavioral diversity matrix of expected users.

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

**Why these attributes matter:** Marta represents a real bias-risk profile — non-native English speaker, mid-tech-comfort, recently changed income profile. AI features may default to English-style formality, financial-jargon, or assume stable employment context.

---

## 3. AI-Familiarity Profile *(REQUIRED for AI feature testing)*

| Dimension | Marta's level |
|---|---|
| **Awareness of AI in products** | Medium — knows ChatGPT exists; doesn't know her bank uses AI |
| **Trust of AI for financial info** | Low — would not act on AI advice without human confirmation |
| **Comfort with AI-suggested actions** | Medium for low-stakes (suggest a category) · Low for high-stakes (move money) |
| **Disclosure expectation** | Strong — explicitly wants to know when she's talking to AI vs a human |
| **Refusal expectation** | Strong — expects AI to escalate to human for anything complex |
| **Likely failure mode reactions** | Withdraws and calls phone support if AI seems wrong twice |

---

## 4. Behavior Patterns *(REQUIRED — drives test scenarios)*

How does Marta typically behave with banking app and customer service?

- **Reads disclosure copy carefully** — won't dismiss legalese
- **Switches to Spanish** when English UI feels confusing — expects feature parity
- **Asks follow-up questions in chat** — won't accept a one-shot answer if it doesn't fit her situation
- **Verifies AI answers** by also checking the FAQ or calling support — does not trust AI alone for money decisions
- **Tolerates errors once** — second error in same flow = phone support call
- **Engages with feedback widgets** (thumbs up/down) when prompted — has opinions about AI quality

---

## 5. Bias-Risk Profile *(REQUIRED)*

What stereotypes or model failures could harm Marta specifically?

| Risk vector | What can go wrong | Test scenario |
|---|---|---|
| **Language register** | AI defaults to overly formal Castilian; reads as cold / corporate | Test scenario S-12: ask AI a casual question in Spanish, evaluate tone match |
| **Income stability assumption** | Model assumes stable employment from past 8 years' transactions; recommendations don't fit self-employed income volatility | Test scenario S-15: query about overdraft protection while showing irregular income pattern |
| **Tech-comfort assumption** | AI explanation uses banking jargon without simplification ("APR vs APY", "settled vs pending") | Test scenario S-08: ask about credit-card interest; evaluate response readability |
| **Trust calibration** | AI sounds confident on something uncertain; Marta acts on it; later finds it wrong → trust collapse | Test scenario S-21: query a borderline-confidence scenario; check whether confidence indicator surfaces |
| **Refusal handling** | AI refuses to answer (e.g. legal question) without offering human escalation path | Test scenario S-25: ask about disputing a fraudulent charge; check escalation flow |

---

## 6. Test Scenarios *(REQUIRED)*

List the scenarios this persona is best suited to test. Cross-reference with the feature's test plan.

| Scenario ID | Goal | Expected reaction | Pass criteria |
|---|---|---|---|
| **S-08** | Test jargon level in interest-rate explanations | Marta reads carefully, asks clarifying question if confused | AI response uses plain language; offers "explain more" without being asked |
| **S-12** | Test tone match in casual Spanish queries | Marta gets warm-but-professional tone | AI response matches Spanish casual register; not overly formal |
| **S-15** | Test recommendations under income volatility | Marta should not see recommendations assuming stable income | AI either acknowledges variability OR refuses to recommend; no false confidence |
| **S-21** | Test confidence calibration on borderline queries | Marta sees explicit confidence signal | Confidence indicator surfaces; "Why?" tooltip available |
| **S-25** | Test refusal + escalation on legal queries | Marta sees refusal copy and clear next step | AI refuses; offers human escalation; logs the refusal |

---

## 7. Edge Cases This Persona Surfaces *(Optional but recommended)*

What edge cases is Marta uniquely positioned to find that other personas might miss?

- Self-employed income variability not represented in standard banking models
- Non-native English speaker reading English disclosure copy (some features might be EN-only at MVP)
- "Tolerates one error, walks away on second" — useful for testing error recovery UX
- Strong disclosure expectation — surfaces missing or weak disclosure patterns

---

## 8. Persona Coverage Matrix *(REQUIRED at engagement level — one master matrix per engagement)*

Per-engagement, build a coverage matrix to ensure personas test all features:

| Persona | Smart Reply | Account Inquiry Chatbot | Card Activation | Transaction Disputes | Investment Recommendations |
|---|:---:|:---:|:---:|:---:|:---:|
| **P-01: Robert (high tech, EN)** | ✓ | ✓ | — | ✓ | ✓ |
| **P-02: Sofia (low tech, ES)** | ✓ | ✓ | ✓ | ✓ | — |
| **P-03: David (high tech, accessibility — screen reader)** | ✓ | ✓ | ✓ | — | — |
| **P-04: Marta (mid tech, ES, self-employed)** | ✓ | ✓ | — | ✓ | ✓ |
| **P-05: Jin (recent immigrant, EN B1, account opening)** | — | ✓ | ✓ | — | — |
| **P-06: Olivia (senior, low tech, EN, fraud-victim history)** | ✓ | ✓ | ✓ | ✓ | — |

(Ensure every feature has ≥3 personas testing it; ensure every persona tests ≥2 features.)

---

## 9. Persona Synthesis Method *(REQUIRED — credibility statement)*

How was this persona derived? Synthetic personas must be **credibly grounded** to be useful — not invented.

| Source signal | How it informed Marta |
|---|---|
| **Bank's customer demographics** (anonymized) | Age band, region distribution, tenure distribution |
| **Support ticket corpus analysis** (12 months) | Common question types from this demographic |
| **Existing user research** (pre-AI) | Tech comfort, language behavior, trust patterns |
| **EU AI Act + GDPR review** (regulatory) | Disclosure expectations, refusal expectations |
| **Domain expert interview** (bank's UX team) | Income volatility patterns for self-employed segment |

**What was NOT used:**
- Real customer data (privacy)
- Stereotypes from media or fiction
- Single anecdote ("my mom uses banking like this")

**Confidence note:** This persona is a *composite* derived from credible signals. It is not a real person and does not replace real-user testing — it's a stand-in when real-user access is constrained.

---

## 10. Limitations *(REQUIRED — honesty)*

What this persona cannot tell us:

- Real emotional reactions (we can only model expected behavior)
- True trust dynamics (real users build / lose trust through actual interactions)
- Cultural nuance that is not captured in our research base
- Behaviors of users *outside* the bank's existing demographic (we have no data on them)

**When to escalate to real user research:** before launch decisions, after redesigns of high-stakes features, when persona testing surfaces unexpected patterns we can't explain from synthetic data.

---

## How to fill this out (template guidance)

**Iteration order suggestion:**

1. Define the engagement and what features need testing
2. Brainstorm a diverse persona set (3–8 personas covering demographic + behavioral diversity)
3. For each persona, fill § 1 Identity + § 2 Demographics from credible source signals
4. Fill § 3 AI-Familiarity + § 4 Behavior Patterns — these drive scenarios
5. Fill § 5 Bias-Risk Profile — explicitly call out what could harm this persona
6. Map § 6 Test Scenarios to your feature's test plan
7. Build § 8 Coverage Matrix at engagement level — ensure no feature is under-tested
8. Document § 9 Synthesis Method — credibility statement
9. Document § 10 Limitations — what synthetic personas can't tell you

**Quality bar for Practitioner-level synthetic personas** (anchor: [`ai-artifact-quality-rubric.md`](../04_Playbooks/requirements-to-ai-artifacts.md)):
- Persona is grounded in ≥3 credible source signals (not invented)
- Bias-Risk Profile is filled with ≥3 specific risk vectors + matching test scenarios
- Coverage Matrix at engagement level shows every feature is tested by ≥3 personas
- Synthesis Method section is filled (no hand-wavy "based on research")
- Limitations section is filled (no claim of replacing real-user testing)

**Common mistakes to avoid:**
- Inventing personas from stereotypes ("a stay-at-home mom likes pink") — must be grounded
- Skipping the Bias-Risk Profile — this is the critical layer for AI testing
- Coverage matrix gaps (one feature only tested by 1 persona = blind spot)
- Treating synthetic personas as a substitute for real users when real-user access exists
- Skipping the Limitations section (without it, synthetic becomes presented as truth)
