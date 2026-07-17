# SPEC.md Template — AI Feature

> **Serves V6 skill:** [4-1 Spec-Driven Design & AI Handoff](../../ai-skills-for-levelup/sub-skills/4-1-spec-driven-design-and-ai-handoff.md).

> **Purpose:** a machine-readable specification for one AI feature, designed for AI coding tools (Cursor, Claude Code, GitHub Copilot) AND human dev team members to consume.
>
> **How to use:** copy this file into the project's spec directory as `SPEC.md` (or `<feature-name>-spec.md`); fill out every section; replace the example content with real feature data. Sections marked **REQUIRED** must not be empty. Sections marked **Optional** can be marked `N/A — <reason>`.

<img src="../diagrams/spec-md-anatomy.svg" alt="The parts of a SPEC.md an AI coding tool builds from: the intent, the full list of states, the rules, and the acceptance criteria." width="100%">

---

## 1. Feature Identity *(REQUIRED)*

| Field | Value |
|---|---|
| **Feature name** | Smart Reply Suggestions |
| **Feature ID / ticket** | JIRA-1234 |
| **Owner (designer)** | A. Designer |
| **Dev partner** | B. Engineer (lead) |
| **Last updated** | 2026-05-12 |
| **Version** | 1.2 |
| **Status** | In design · In handoff · In dev · In test · Shipped |

---

## 2. Feature Intent *(REQUIRED)*

**One paragraph: what does the user accomplish, why is AI involved, what is the AI's specific role?**

> Smart Reply Suggestions help users compose responses to customer support tickets 3x faster by surfacing 2–3 contextually relevant reply candidates generated from the ticket content + the user's writing-style history. AI generates the suggestions; the user always decides which (if any) to use or edit. AI is a *suggestion engine*, not an autocomplete or auto-send — every reply is human-authored at the moment of send.

---

## 3. AI Type & Boundaries *(REQUIRED)*

| Aspect | Value |
|---|---|
| **AI type** | Generative LLM |
| **Model access** | Hosted LLM via internal gateway (DIAL) |
| **Inputs to model** | Ticket body (last 5 messages), user's prior 50 sent replies (style signal), customer tier metadata |
| **Outputs from model** | 2–3 reply candidates (~50–150 words each) ranked by confidence |
| **What AI does NOT do** | Send replies · Edit ticket metadata · Access PII outside ticket scope · Train on user data without consent |

---

## 4. User Intents Covered *(REQUIRED — link to intent inventory)*

Link to the intent inventory produced for this feature (the intent-mapping work of *AI Behavior & Conversation Design*): `intent-inventory-customer-support.md`.

Top 5 intents this feature serves:
1. Acknowledge ticket receipt (frequency: 22%)
2. Request additional info from the customer (18%)
3. Confirm resolution + send next steps (15%)
4. Decline or de-escalate (8%)
5. Refer to a specialist team (6%)

Intents this feature **does NOT serve** (route elsewhere or escalate to a human):
- Legal disputes / refunds above $500
- Account security / fraud
- Multi-thread escalation requiring case history

---

## 5. State Machine *(REQUIRED — link to state diagram)*

Link to the state diagram: `state-diagram-smart-reply.md` (template: [`3-2-state-diagram-machine-readable.md`](3-2-state-diagram-machine-readable.md)).

High-level states:
- `idle` → `generating` → `suggestions_ready` → `user_chose` | `user_edited` | `user_dismissed`
- Error path: `generation_failed` → `fallback_blank_compose`
- Refusal path: `refusal_triggered` → `fallback_blank_compose_with_message`
- HITL path: `escalation_required` → `handoff_to_specialist`

---

## 6. Confidence Thresholds & Refusal Triggers *(REQUIRED)*

### Confidence thresholds

| Model output confidence | UI treatment |
|---|---|
| ≥0.85 | All 3 suggestions shown with a confidence indicator |
| 0.65–0.84 | All 3 shown with a "low confidence" badge; the user is prompted to review carefully |
| <0.65 | Only the top 1 suggestion shown; the rest replaced with a "compose from scratch" CTA |
| <0.40 | No suggestions; show "We couldn't generate a confident suggestion — compose your reply" |

### Refusal triggers

Generate **no** suggestions and show explicit refusal copy in these cases:
- The ticket content contains PII not consented for AI processing (detected via the PII classifier)
- The ticket content matches the legal-dispute / fraud / harassment classifier
- The customer tier = "Enterprise Premium" (always human-first per SLA)
- The user has opted out of AI suggestions (preference flag)

Refusal copy library: `refusal-copy-library.md`.

---

## 7. HITL (Human-in-the-Loop) Touchpoints *(REQUIRED)*

| Touchpoint | Trigger | Handoff target |
|---|---|---|
| User reviews a suggestion | Always (the suggestion is non-binding) | The same user — they decide to use, edit, or dismiss |
| Escalation to a specialist | User clicks "Escalate" OR ticket sentiment indicates harm risk | Specialist queue (separate ticket flow) |
| QA spot-check | Random 1% of suggestions sampled for a quality review | QA team dashboard |

---

## 8. Acceptance Criteria *(REQUIRED — link to AC artifact)*

Link to the AC document: `acceptance-criteria-smart-reply.md` (template: [`4-1-acceptance-criteria-ai.md`](4-1-acceptance-criteria-ai.md)).

Top 5 AC summary:
- AC-1: Suggestions generated in <2s p95 latency
- AC-2: Refusal triggers fire correctly per § 6 (test cases included)
- AC-3: PII detection achieves ≥0.95 recall on the test corpus
- AC-4: The user can dismiss / edit any suggestion without sending
- AC-5: The disclosure label ("AI-suggested — edit before sending") is visible on every suggestion

---

## 9. Disclosure & Trust UX *(REQUIRED)*

Per the disclosure component library — see the trust- and disclosure-pattern work of *Trustworthy AI Design* (template: [`trustworthy-disclosure-confidence-pattern-set.md`](trustworthy-disclosure-confidence-pattern-set.md)).

| Trust element | Placement | Copy |
|---|---|---|
| AI-content label | Above each suggestion | "AI-suggested — edit before sending" |
| Confidence indicator | Right side of each suggestion | Color-coded badge (green / yellow) — see the component lib |
| "Why this suggestion?" tooltip | Hover/tap on a suggestion | Brief reasoning (the model used X message context + your past replies) |
| Opt-out control | Settings → AI preferences | "Don't show me AI reply suggestions" toggle |

---

## 10. Failure Modes & UX Responses *(REQUIRED)*

Per the error state library: `error-state-library.md`.

| Failure mode | Detection | UX response |
|---|---|---|
| Model timeout (>5s) | Server-side timeout | Fallback to blank compose with the subtle note "AI didn't respond — compose your reply" |
| Generation produces a hallucination (factually wrong) | The user edits ≥80% of the suggestion before send (Edit Distance signal) | Log for prompt tuning; no immediate UI change |
| Refusal trigger fires unexpectedly | Refusal classifier P > 0.9 | Show explicit refusal copy; offer a "Why?" tooltip |
| Stylistic mismatch (suggestion sounds robotic vs the user's voice) | The user dismisses ≥3 suggestions in a row | Re-fetch with adjusted style parameters |
| API quota exhausted | The provider returns 429 | Fallback to blank compose; show the subtle indicator "AI temporarily unavailable" |

---

## 11. Risk & Bias Considerations *(REQUIRED — link to risk map)*

Link to the risk-and-bias review: `risk-bias-review-smart-reply.md` (the risk- and bias-review work of *Trustworthy AI Design*).

Top risks:
- **Bias:** Suggestions skew toward a formal register for non-native English users → mitigation: include the user's writing-style sample in the model context
- **Hallucination:** The model may fabricate ticket-specific details → mitigation: a refusal trigger if confidence <0.65 on factual-recall claims; review before send (template: [`1-2-ai-output-review-note.md`](1-2-ai-output-review-note.md))
- **Privacy:** Customer PII may leak across tickets → mitigation: a PII classifier on input + a scoped retrieval window
- **Over-reliance:** Users may copy-paste without reading → mitigation: a forced 2s display delay before send-enable; "AI-suggested" label visible

---

## 12. Observability & Feedback *(REQUIRED)*

| Signal | Source | Where it lands |
|---|---|---|
| Per-suggestion thumbs / dismiss | UI event | Analytics → product dashboard |
| Edit Distance per suggestion | Compare AI-generated vs final sent text | AI UX debt tracker (template: [`1-3-edit-distance-tracker.md`](1-3-edit-distance-tracker.md)) |
| Refusal fire rate | Server logs | Compliance dashboard |
| Latency p95 | APM / observability stack | Eng SLA dashboard |
| User opt-out rate | Settings analytics | Product dashboard |

---

## 13. Open Questions *(Optional but recommended)*

Document anything unresolved at handoff time — better than silent assumptions.

- [ ] Should we A/B test 2 vs 3 suggestion count? (PM to decide before sprint 2)
- [ ] Style signal: do we include weekend-sent replies? (BA following up with legal)
- [ ] Opt-out: persistent across devices? (Eng confirming the session model)

---

## 14. Change Log *(REQUIRED if Version > 1.0)*

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | 2026-05-08 | A. Designer | Initial spec |
| 1.1 | 2026-05-10 | A. Designer | Added refusal trigger for Enterprise Premium tier per legal review |
| 1.2 | 2026-05-12 | A. Designer | Updated latency AC after dev feasibility check; confidence thresholds tightened |

---

## How to fill this out (template guidance)

**Iteration order suggestion:**

1. Start with § 1 Identity + § 2 Intent — these anchor everything else.
2. § 3 AI Type & § 4 Intents — bound the AI's role.
3. § 5 State Machine + § 7 HITL — the feature's logical skeleton.
4. § 6 Confidence + § 10 Failure Modes — the safety net.
5. § 8 AC + § 9 Disclosure — what makes it shippable.
6. § 11 Risk & Bias — validated against the design.
7. § 12 Observability — what the team watches post-launch.
8. § 13 Open Questions — explicit unknowns.

**Quality bar:**
- All REQUIRED sections are filled with project-specific content (no Lorem Ipsum, no leftover placeholders).
- The AC has measurable bounds (numbers / thresholds), not just "good UX".
- At least 1 explicit refusal trigger.
- At least 3 failure modes with detection + UX response.
- Linked to (not duplicating) the intent inventory, state diagram, disclosure library, AC doc, and risk map.

**Common mistakes to avoid:**
- Confidence thresholds without rationale ("how did you pick 0.65?").
- Refusal triggers that are vague ("when something feels wrong").
- HITL touchpoints that don't say who/where escalation goes.
- AC without acceptance test scenarios.
- Listing risks without mitigations.
- Skipping the Disclosure section because "the design system handles it" (no — engineering needs the placement + copy explicitly).
