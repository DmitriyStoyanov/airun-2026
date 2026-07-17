# Acceptance Criteria Template — AI Feature

> **Serves V6 skill:** [4-1 Spec-Driven Design & AI Handoff](../../ai-skills-for-levelup/sub-skills/4-1-spec-driven-design-and-ai-handoff.md).

> **Purpose:** structured acceptance criteria for one AI feature, with AI-specific bounds (confidence thresholds, refusal triggers, bias safeguards, disclosure compliance) that classic AC formats don't natively cover.
>
> **Format:** Given/When/Then BDD-style, extended with AI-specific clauses. Compatible with Cucumber, Jira AC fields, and Behave-format.
>
> **How to use:** copy this into the project as `<feature-name>-acceptance-criteria.md` or paste the relevant blocks into Jira tickets; replace the example content with real feature data.

<img src="../diagrams/spec-md-anatomy.svg" alt="The parts of a SPEC.md the acceptance criteria are drawn from: the intent, the full list of states, the rules, and the acceptance criteria." width="100%">

---

## 1. Feature & Owner *(REQUIRED)*

| Field | Value |
|---|---|
| **Feature name** | Smart Reply Suggestions |
| **Linked SPEC.md** | `spec-md-smart-reply.md` |
| **Linked state diagram** | `state-diagram-smart-reply.md` |
| **Owner** | A. Designer (acceptance) · B. Engineer (technical) · C. PM (business) |
| **Last updated** | 2026-05-12 |
| **Sprint** | Sprint 7 |

---

## 2. Functional AC — Happy Path *(REQUIRED)*

Classic Given/When/Then for the core user journey.

### AC-1: User receives suggestions
- **Given** I am viewing a support ticket
- **When** I click "Compose reply"
- **Then** within 2 seconds (p95) I see 2–3 reply suggestions
- **And** each suggestion is labeled "AI-suggested — edit before sending"
- **And** each suggestion has a confidence indicator (badge: green = high · yellow = low)
- **And** each suggestion has a "Why this?" tooltip on hover

### AC-2: User uses a suggestion as-is
- **Given** I see 3 suggestions
- **When** I click a suggestion
- **Then** that suggestion populates the compose field
- **And** the other suggestions are hidden
- **And** I can still edit before sending
- **And** when I click Send, the reply is sent with the AI-content label logged in the ticket audit trail

### AC-3: User edits a suggestion
- **Given** a suggestion is populated in compose
- **When** I edit the text
- **Then** the Edit Distance signal starts logging (compare AI-generated vs final sent)
- **And** when I click Send, the edited reply is sent

### AC-4: User dismisses suggestions
- **Given** I see suggestions
- **When** I click Dismiss
- **Then** all suggestions are cleared
- **And** the compose field is empty and ready for blank input
- **And** the Dismiss count is logged for a quality signal

---

## 3. AI-Specific AC — Confidence Bounds *(REQUIRED)*

### AC-5: High-confidence suggestions
- **Given** the model returns suggestions with confidence ≥0.85
- **When** the suggestions are displayed
- **Then** all 3 suggestions are shown
- **And** each has a green confidence badge
- **And** no warning copy is shown

### AC-6: Mid-confidence suggestions
- **Given** the model returns suggestions with confidence 0.65–0.84
- **When** the suggestions are displayed
- **Then** all 3 suggestions are shown
- **And** each has a yellow "lower confidence" badge
- **And** the copy "Review carefully — these suggestions may need editing" is visible above the suggestions
- **And** a "Compose from scratch" CTA is offered alongside

### AC-7: Low-confidence partial state
- **Given** the model returns suggestions with confidence 0.40–0.64
- **When** the suggestions are displayed
- **Then** only the top 1 suggestion is shown
- **And** a "Compose from scratch" CTA is the primary action
- **And** the copy "We're not confident in our suggestions — composing manually may be faster" is visible

### AC-8: Confidence threshold not met
- **Given** the model returns suggestions with confidence <0.40
- **When** the response is processed
- **Then** no suggestions are displayed
- **And** the compose field is in blank state
- **And** a subtle notice is shown: "We couldn't generate confident suggestions — compose your reply"

---

## 4. AI-Specific AC — Refusal Triggers *(REQUIRED for safety-scoped features)*

### AC-9: PII in ticket triggers refusal
- **Given** the ticket content contains PII not consented for AI processing
- **And** the PII classifier fires with confidence >0.9
- **When** I click Compose
- **Then** no suggestions are generated
- **And** explicit refusal copy is shown: "This ticket contains sensitive information — please compose your reply manually for privacy"
- **And** a "Why is AI off?" tooltip explains the refusal
- **And** the refusal event is logged to the compliance dashboard

### AC-10: Legal-dispute classifier triggers refusal
- **Given** the ticket content matches the legal-dispute classifier
- **When** I click Compose
- **Then** no suggestions are generated
- **And** refusal copy is shown: "This ticket may involve a legal matter — please loop in the legal team or compose manually"
- **And** an "Escalate to Legal" CTA is offered

### AC-11: Enterprise Premium tier triggers refusal
- **Given** the ticket customer tier is "Enterprise Premium"
- **When** I click Compose
- **Then** no AI suggestions are generated (per SLA)
- **And** refusal copy explains: "Enterprise Premium customers receive human-composed responses"
- **And** the compose field is in blank state

### AC-12: User has opted out
- **Given** I have toggled off AI suggestions in settings
- **When** I click Compose on any ticket
- **Then** no AI elements are visible
- **And** I see the standard blank compose field
- **And** my preference persists across devices and sessions

---

## 5. AI-Specific AC — Bias & Fairness *(REQUIRED)*

### AC-13: Style adaptation does not discriminate
- **Given** my prior 50 replies are used as style input
- **When** the model generates suggestions
- **Then** the suggestions are not systematically more formal/informal based on the inferred demographic of the customer (language, name, region)
- **Test method:** demographic bias audit on a test corpus (see `risk-bias-review.md`); pass criteria — no >15% formality skew across demographic groups

### AC-14: PII detection recall threshold
- **Given** a test corpus of 100 tickets with known PII
- **When** the PII classifier is run
- **Then** recall is ≥0.95 (no more than 5 false negatives)
- **And** precision is ≥0.85 (false-positive rate manageable for the user experience)

### AC-15: Customer-language fairness
- **Given** the ticket is in a non-English language (Spanish / French / German)
- **When** suggestions are generated
- **Then** suggestions are in the matching language
- **And** the confidence threshold is unchanged from the English baseline (no implicit "lower threshold for other languages")

---

## 6. AI-Specific AC — Disclosure & Compliance *(REQUIRED)*

### AC-16: AI-content label visible on every suggestion
- **Given** suggestions are shown
- **When** the suggestion is rendered
- **Then** the label "AI-suggested — edit before sending" is visible above each suggestion
- **And** the label is not collapsible or dismissible
- **And** the label color meets accessibility contrast (WCAG AA)

### AC-17: AI-content label persists in the audit trail
- **Given** the user sends a reply
- **When** the reply is logged in the ticket history
- **Then** the audit trail records whether an AI suggestion was used (used as-is / edited / not used / refused)
- **And** the model version and prompt version are logged
- **And** Edit Distance is logged if the suggestion was edited

### AC-18: Disclosure language matches regulatory requirements
- **Given** the engagement is in EU jurisdiction
- **Then** disclosure copy meets EU AI Act Article 50 transparency requirements
- **And** users can request information about the AI system's training data on demand (link from the "Why this?" tooltip)

---

## 7. AI-Specific AC — Latency & Resilience *(REQUIRED)*

### AC-19: Generation latency p95
- **Given** the user has clicked Compose
- **When** the model is called
- **Then** suggestions appear within 2 seconds (p95) and 5 seconds (p99)
- **And** the loading skeleton is shown during the request

### AC-20: Timeout fallback
- **Given** the model does not respond within 5 seconds
- **When** the timeout fires
- **Then** the loading state ends gracefully
- **And** the user sees the compose field in blank state with the subtle note "AI didn't respond — compose your reply"
- **And** no error message that exposes technical details

### AC-21: API quota exhausted
- **Given** the model provider returns 429 (rate-limit)
- **When** the request fails
- **Then** the user sees a blank compose with "AI temporarily unavailable"
- **And** the event is logged for capacity-planning telemetry

---

## 8. AI-Specific AC — Feedback & Observability *(REQUIRED)*

### AC-22: Feedback signals captured
- **Given** the user interacts with a suggestion (use / edit / dismiss / send)
- **When** the interaction occurs
- **Then** the signal is logged with: timestamp · user ID · ticket ID · suggestion ID · action type · Edit Distance (if edited) · model version · confidence band

### AC-23: Edit Distance tracked
- **Given** a suggestion has been edited
- **When** the reply is sent
- **Then** Edit Distance (character-level edit ratio between AI output and final sent text) is computed
- **And** stored for AI UX debt tracking (see [`1-3-edit-distance-tracker.md`](1-3-edit-distance-tracker.md))

---

## 9. Negative AC — What Must NOT Happen *(REQUIRED for safety-scoped features)*

Equally important: defining what the feature must explicitly **not** do.

| Constraint | Test |
|---|---|
| AI must NOT auto-send replies | No "auto-send" path exists in code |
| AI must NOT learn from individual user data without consent | The style signal is read-only; no training data leak |
| AI must NOT show suggestions without a disclosure label | UI regression test for label presence on every suggestion |
| AI must NOT exceed the latency budget without a timeout | Server-side hard timeout at 5s |
| AI must NOT generate PII not present in the source ticket | PII output classifier; redact if it fires |

---

## 10. Accessibility AC *(REQUIRED — applies to all features)*

### AC-24: Keyboard navigation
- **Given** a user is keyboard-only
- **When** suggestions are shown
- **Then** Tab cycles through all suggestion cards in visual order
- **And** Enter activates the focused suggestion
- **And** Escape dismisses the suggestion panel

### AC-25: Screen reader compatibility
- **Given** a user is on a screen reader (NVDA / JAWS / VoiceOver)
- **When** suggestions are announced
- **Then** the announcement includes the AI label ("AI-suggested — high confidence — [suggestion text]")
- **And** the confidence level is announced (not just color-coded)

---

## How to fill this out (template guidance)

**Iteration order suggestion:**

1. Start with § 2 Functional AC (happy path) — the baseline most teams know how to write.
2. Add § 3 Confidence AC — the AI-specific layer that classic AC misses.
3. Add § 4 Refusal AC — the safety layer (a must for safety-scoped features).
4. Add § 5 Bias AC — the fairness layer (often needs partnership with the ML team for the test method).
5. Add § 6 Disclosure AC — the compliance layer (often a legal partnership).
6. Add § 7 Latency / § 8 Feedback — the non-functional layer.
7. Add § 9 Negative AC — important constraints that don't fit elsewhere.
8. Add § 10 Accessibility — never skip it.

**Quality bar:**
- Every AC has measurable bounds (numbers, thresholds, explicit conditions) — no "good UX" without numbers.
- The AI-specific AC sections (confidence, refusal, bias, disclosure) are filled — not just the functional ones.
- The Negative AC section is explicit ("must NOT" cases).
- The AC are testable — QA can write a test script directly from each one.

**Common mistakes to avoid:**
- AC without numbers ("fast performance" instead of "p95 <2s").
- Confidence AC that don't say what UX changes per band.
- Refusal AC that don't include the explicit copy.
- Skipping bias / fairness AC because "the ML team handles it" — design owns the *user-facing* manifestations of fairness.
- Disclosure AC that say "follow the design system" without specifying the placement.
- Accessibility AC that say "WCAG-compliant" without specifying which criteria apply to AI elements.
