# SPEC.md Template — AI Feature

> **Purpose:** machine-readable specification for one AI feature, designed to be consumable by AI coding tools (Cursor, Claude Code, GitHub Copilot) AND human dev team members. Anchors AI Practitioner Spine artifact M1 (sub-skill 4-1).
>
> **How to use:** copy this file into the project's spec directory as `SPEC.md` (or `<feature-name>-spec.md`); fill out every section; replace example content with real feature data. Sections marked **REQUIRED** must not be empty. Sections marked **Optional** can be marked `N/A — <reason>`.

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

**One paragraph: what does the user accomplish, why is AI involved, what's the AI's specific role?**

> Smart Reply Suggestions help users compose responses to customer support tickets 3x faster by surfacing 2–3 contextually-relevant reply candidates generated from the ticket content + the user's writing-style history. AI generates the suggestions; user always decides which (if any) to use or edit. AI is a *suggestion engine*, not an autocomplete or auto-send — every reply is human-authored at the moment of send.

---

## 3. AI Type & Boundaries *(REQUIRED)*

| Aspect | Value |
|---|---|
| **AI type** | Generative LLM (Anthropic Claude / OpenAI GPT-4 class) |
| **Model provider** | Anthropic Claude 3.7 Sonnet via internal proxy |
| **Inputs to model** | Ticket body (last 5 messages), user's prior 50 sent replies (style signal), customer tier metadata |
| **Outputs from model** | 2–3 reply candidates (~50–150 words each) ranked by confidence |
| **What AI does NOT do** | Send replies · Edit ticket metadata · Access PII outside ticket scope · Train on user data without consent |

---

## 4. User Intents Covered *(REQUIRED — link to intent inventory)*

Link to the intent inventory artifact: `intent-inventory-customer-support.md` (anchor: sub-skill 5-1).

Top 5 intents this feature serves:
1. Acknowledge ticket receipt (frequency: 22%)
2. Request additional info from customer (18%)
3. Confirm resolution + send next steps (15%)
4. Decline or de-escalate (8%)
5. Refer to specialist team (6%)

Intents this feature **does NOT serve** (route elsewhere or escalate to human):
- Legal disputes / refunds above $500
- Account security / fraud
- Multi-thread escalation requiring case history

---

## 5. State Machine *(REQUIRED — link to state diagram)*

Link to state diagram: `state-diagram-smart-reply.md` (anchor: sub-skill 5-2; template: [`state-diagram-machine-readable.md`](state-diagram-machine-readable.md)).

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
| ≥0.85 | All 3 suggestions shown with confidence indicator |
| 0.65–0.84 | All 3 shown with "low confidence" badge; user prompted to review carefully |
| <0.65 | Only top 1 suggestion shown; rest replaced with "compose from scratch" CTA |
| <0.40 | No suggestions; show "We couldn't generate a confident suggestion — compose your reply" |

### Refusal triggers

Generate **no** suggestions and show explicit refusal message in these cases:
- Ticket content contains PII not consented for AI processing (detected via PII classifier)
- Ticket content matches legal-dispute / fraud / harassment classifier
- Customer tier = "Enterprise Premium" (always human-first per SLA)
- User has opted out of AI suggestions (preference flag)

Refusal copy library: `refusal-copy-library.md` (anchor: sub-skill 5-4).

---

## 7. HITL (Human-in-the-Loop) Touchpoints *(REQUIRED)*

| Touchpoint | Trigger | Handoff target |
|---|---|---|
| User reviews suggestion | Always (suggestion is non-binding) | Same user — they decide to use, edit, or dismiss |
| Escalation to specialist | User clicks "Escalate" OR ticket sentiment indicates harm risk | Specialist queue (separate ticket flow) |
| QA spot-check | Random 1% of suggestions sampled for quality review | QA team dashboard |

---

## 8. Acceptance Criteria *(REQUIRED — link to AC artifact)*

Link to AC document: `acceptance-criteria-smart-reply.md` (anchor: sub-skill 4-4; template: [`acceptance-criteria-ai.md`](acceptance-criteria-ai.md)).

Top 5 AC summary:
- AC-1: Suggestions generated in <2s p95 latency
- AC-2: Refusal triggers fire correctly per § 6 (test cases included)
- AC-3: PII detection achieves ≥0.95 recall on test corpus
- AC-4: User can dismiss / edit any suggestion without sending
- AC-5: Disclosure label ("AI-suggested — edit before sending") visible on every suggestion

---

## 9. Disclosure & Trust UX *(REQUIRED)*

Per disclosure component library: [`disclosure-component-library/`](../disclosure-component-library/) (anchor: sub-skill 6-2).

| Trust element | Placement | Copy |
|---|---|---|
| AI-content label | Above each suggestion | "AI-suggested — edit before sending" |
| Confidence indicator | Right side of each suggestion | Color-coded badge (green / yellow) — see component lib |
| "Why this suggestion?" tooltip | Hover/tap on suggestion | Brief reasoning (model used X message context + your past replies) |
| Opt-out control | Settings → AI preferences | "Don't show me AI reply suggestions" toggle |

---

## 10. Failure Modes & UX Responses *(REQUIRED)*

Per error state library: `error-state-library.md` (anchor: sub-skill 5-3).

| Failure mode | Detection | UX response |
|---|---|---|
| Model timeout (>5s) | Server-side timeout | Fallback to blank compose with subtle note "AI didn't respond — compose your reply" |
| Generation produces hallucination (factually wrong) | User edits ≥80% of suggestion before send (Edit Distance signal) | Log for prompt tuning; no immediate UI change |
| Refusal trigger fires unexpectedly | Refusal classifier P > 0.9 | Show explicit refusal copy; offer "Why?" tooltip |
| Stylistic mismatch (suggestion sounds robotic vs user's voice) | User dismisses ≥3 suggestions in a row | Re-fetch with adjusted style parameters |
| API quota exhausted | Provider returns 429 | Fallback to blank compose; show subtle indicator "AI temporarily unavailable" |

---

## 11. Risk & Bias Considerations *(REQUIRED — link to risk map)*

Link to risk-and-bias review: `risk-bias-review-smart-reply.md` (anchor: sub-skill 6-1 Applied).

Top risks:
- **Bias:** Suggestions skew formal-register for non-native English users → mitigation: include user's writing-style sample in model context
- **Hallucination:** Model may fabricate ticket-specific details → mitigation: refusal trigger if confidence <0.65 on factual-recall claims
- **Privacy:** Customer PII may leak across tickets → mitigation: PII classifier on input + scoped retrieval window
- **Over-reliance:** Users may copy-paste without reading → mitigation: forced 2s display delay before send-enable; "AI-suggested" label visible

---

## 12. Observability & Feedback *(REQUIRED for Practitioner+ / Tier 2; basic Awareness for Practitioner)*

| Signal | Source | Where it lands |
|---|---|---|
| Per-suggestion thumbs / dismiss | UI event | Analytics → product dashboard (sub-skill 7-1) |
| Edit Distance per suggestion | Compare AI-generated vs final sent text | AI UX Debt tracker (sub-skill 2-7; template: [`edit-distance-tracker.md`](edit-distance-tracker.md)) |
| Refusal fire rate | Server logs | Compliance dashboard |
| Latency p95 | APM / observability stack | Eng SLA dashboard |
| User opt-out rate | Settings analytics | Product dashboard |

---

## 13. Open Questions *(Optional but recommended)*

Document anything unresolved at handoff time — better than silent assumptions.

- [ ] Should we A/B test 2 vs 3 suggestion count? (PM to decide before sprint 2)
- [ ] Style signal: do we include weekend-sent replies? (BA following up with legal)
- [ ] Opt-out: persistent across devices? (Eng confirming session model)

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

1. Start with § 1 Identity + § 2 Intent — these anchor everything else
2. § 3 AI Type & § 4 Intents — bound the AI's role
3. § 5 State Machine + § 7 HITL — the feature's logical skeleton
4. § 6 Confidence + § 10 Failure Modes — the safety net
5. § 8 AC + § 9 Disclosure — what makes it shippable
6. § 11 Risk & Bias — validated against the design
7. § 12 Observability — what we'll watch post-launch
8. § 13 Open Questions — explicit unknowns

**Quality bar for Practitioner-level SPEC.md** (anchor: [`ai-artifact-quality-rubric.md`](../04_Playbooks/requirements-to-ai-artifacts.md)):
- All REQUIRED sections filled with project-specific content (no Lorem Ipsum, no leftover placeholders)
- AC has measurable bounds (numbers / thresholds), not just "good UX"
- At least 1 explicit refusal trigger
- At least 3 failure modes with detection + UX response
- Linked to (not duplicating) intent inventory, state diagram, disclosure library, AC doc, risk map

**Common mistakes to avoid:**
- Confidence thresholds without rationale ("how did you pick 0.65?")
- Refusal triggers that are vague ("when something feels wrong")
- HITL touchpoints that don't say who/where escalation goes
- AC without acceptance test scenarios
- Listing risks without mitigations
- Skipping the Disclosure section because "the design system handles it" (no — engineering needs the placement + copy explicitly)
