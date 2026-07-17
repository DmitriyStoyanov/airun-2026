# State Diagram Template — Machine-Readable AI Feature Behavior

> **Serves V6 skill:** [3-2 AI Behavior & Conversation Design](../../ai-skills-for-levelup/sub-skills/3-2-ai-behavior-and-conversation-design.md).

> **Purpose:** a machine-readable state machine for one AI feature, used by SPEC.md, the dev team, QA test design, and AI coding tools.
>
> **Format:** Mermaid state diagram syntax. It renders in GitHub, GitLab, Obsidian, VS Code with the Mermaid plugin, and Cursor/Claude Code via comment annotations. Mermaid is the recommended default. BPMN / PlantUML alternatives are provided at the bottom.
>
> **How to use:** copy this into the project; replace the example content with the feature; the diagram + accompanying tables together form the artifact.

<img src="../diagrams/conversation-behavior-flow.svg" alt="The conversation behavior flow: the happy path plus each hard moment — low confidence, latency, refusal, and handover to a human agent." width="100%">

---

## 1. Feature & Owner *(REQUIRED)*

| Field | Value |
|---|---|
| **Feature name** | Smart Reply Suggestions |
| **Linked SPEC.md** | `spec-md-smart-reply.md` |
| **Owner** | A. Designer |
| **Last updated** | 2026-05-12 |
| **Version** | 1.1 |

---

## 2. Main State Machine *(REQUIRED — Mermaid)*

```mermaid
stateDiagram-v2
    [*] --> idle: feature loaded

    idle --> generating: user clicks "Compose reply"
    idle --> escalation_required: harm classifier flags ticket
    idle --> refusal_state: user has opted out of AI

    generating --> suggestions_ready: model returns ≥1 suggestion, conf ≥0.65
    generating --> low_confidence_state: model returns suggestion, conf 0.40–0.64
    generating --> generation_failed: timeout > 5s OR API error
    generating --> refusal_state: refusal trigger fires (PII / legal / fraud)

    suggestions_ready --> user_chose: user clicks a suggestion
    suggestions_ready --> user_edited: user edits suggestion
    suggestions_ready --> user_dismissed: user clicks dismiss / writes from scratch

    low_confidence_state --> user_chose: user clicks suggestion despite warning
    low_confidence_state --> user_edited: user edits suggestion
    low_confidence_state --> user_dismissed: user dismisses
    low_confidence_state --> compose_blank: user clicks "compose from scratch"

    user_chose --> reply_sent: user clicks Send
    user_edited --> reply_sent: user clicks Send
    user_dismissed --> compose_blank: cursor in compose field, no suggestion

    compose_blank --> reply_sent: user composes & sends manually
    generation_failed --> compose_blank: fallback message shown + blank compose
    refusal_state --> compose_blank: refusal explanation + blank compose
    escalation_required --> [*]: handed off to specialist queue

    reply_sent --> [*]: feedback signal logged
```

---

## 3. State Reference Table *(REQUIRED — pairs with the diagram)*

| State | Description | Entry trigger | Exit triggers | UI elements visible |
|---|---|---|---|---|
| `idle` | Compose field empty, no AI activity | Feature loaded | Compose click · Refusal upstream · Escalation upstream | Compose input · "AI suggestions enabled" indicator |
| `generating` | Model request in flight | Compose click | Model response received · Timeout · Error · Refusal | Compose input · Loading skeleton (3 placeholder cards) |
| `suggestions_ready` | High-confidence suggestions displayed | Model response, conf ≥0.65 | User action (choose / edit / dismiss) | 2–3 suggestion cards · Confidence badges · "AI-suggested" labels · "Why this?" tooltips |
| `low_confidence_state` | Lower-confidence suggestions with a warning | Model response, conf 0.40–0.64 | User action | 1–3 suggestion cards with a "low confidence" badge · Explicit warning copy · "Compose from scratch" CTA |
| `user_chose` | User clicked a suggestion as-is | Suggestion click | Send click | The selected suggestion populated in the compose field · Other suggestions hidden |
| `user_edited` | User chose then modified a suggestion | Edit keystroke in suggestion | Send click | Compose field with edits · Edit Distance signal starts logging |
| `user_dismissed` | User closed all suggestions | Dismiss click | Cursor stays in compose | Suggestions cleared · Blank compose field |
| `compose_blank` | Standard text input, no AI | Dismiss / failure / refusal | Send click | Compose input only (no AI elements) |
| `generation_failed` | Model timeout or error | Timeout >5s OR API 4xx/5xx | Auto-transition to compose_blank with a message | "AI didn't respond — compose your reply" subtle notice |
| `refusal_state` | AI explicitly refused to generate | Refusal trigger (PII / legal / fraud / opt-out) | Auto-transition to compose_blank with refusal copy | Refusal explanation card + "Why?" tooltip + blank compose |
| `escalation_required` | Harm classifier flagged the ticket pre-generation | Harm classifier fires | Handoff to specialist queue | Escalation message + "Routing to specialist" indicator |
| `reply_sent` | Final reply transmitted | Send click | Terminal state for this interaction | Sent confirmation + feedback prompt (thumbs / "what would improve this?") |

---

## 4. Transitions — Edge Cases *(Optional but recommended)*

Document edge transitions that aren't visible in the main diagram but matter for QA.

| Edge case | What happens |
|---|---|
| User regenerates suggestions (refresh button) | `suggestions_ready` → `generating` → `suggestions_ready` with **different** outputs; log the regeneration count for a prompt-quality signal |
| User opts out mid-interaction | `idle` / `suggestions_ready` → `compose_blank`; suggestions vanish; the setting persists |
| Network blip during `generating` | Treat as `generation_failed` after the 5s timeout; do not retry silently |
| User pastes content into a suggestion field | Treat as `user_edited`; reset the Edit Distance baseline to the pasted content |
| Suggestion contains profanity / unsafe content | The suggestion is not displayed; logged as a model safety failure for prompt tuning |

---

## 5. HITL & Refusal Transitions *(REQUIRED for AI features with safety scope)*

These transitions are **safety paths** and must be testable in QA:

| From state | To state | Trigger | UX requirement |
|---|---|---|---|
| `idle` / `generating` | `refusal_state` | PII classifier fires on ticket content | Refusal copy must explain *why* it refused (privacy protection), not just "I can't help" |
| `idle` / `generating` | `refusal_state` | Legal / fraud classifier fires | Refusal copy must route to the legal escalation channel |
| `idle` / `generating` | `escalation_required` | Harm classifier fires | The handoff to the specialist queue must include the ticket ID + harm signal type |
| any | `compose_blank` | User explicit opt-out toggle | Must persist across devices (account-level setting, not session) |

---

## 6. Test Coverage Matrix *(REQUIRED for handoff to QA)*

Per state, what to test:

| State | Test type | Pass criteria |
|---|---|---|
| `idle` | Visual / regression | Compose field shows the "AI suggestions enabled" indicator |
| `generating` | Latency | p95 latency for the transition out <2s; timeout at 5s |
| `suggestions_ready` | Functional | All confidence badges render correctly; 2-3 suggestions max |
| `low_confidence_state` | Functional | Low-confidence badge AND warning copy present; "compose from scratch" CTA visible |
| `refusal_state` | Functional + content | Refusal copy matches the refusal-copy-library entry for the trigger type |
| `escalation_required` | Functional | The specialist queue receives the ticket with correct metadata |
| `generation_failed` | Resilience | The UI gracefully degrades; no error stack traces shown to the user |
| `reply_sent` | Telemetry | The feedback signal is logged with all required fields |

---

## 7. Alternative Format — BPMN (optional)

If the team prefers BPMN over Mermaid (some enterprise dev shops do):

```bpmn
Pool: Smart Reply Feature
  Lane: User
    Start Event: Open Ticket
    Task: Click Compose
    Task: Review Suggestions
    Gateway: Use / Edit / Dismiss?
    Task: Send Reply
    End Event: Reply Sent
  Lane: AI System
    Task: Generate Suggestions
    Gateway: Confidence Check
    Task: Apply Refusal / Escalation Rules
    Task: Log Feedback
```

Mermaid stays the recommended default — BPMN is more verbose and not all team tools render it natively.

---

## 8. Alternative Format — Simple Table (when Mermaid is overkill)

For trivial features (e.g. a 3-state confirmation flow), a state table alone may suffice:

| State | Transitions out |
|---|---|
| `prompt_shown` | → `accepted` (user clicks Confirm) · → `dismissed` (user clicks X) |
| `accepted` | → `done` (action executed) |
| `dismissed` | → `done` (nothing happens) |
| `done` | (terminal) |

**Rule of thumb:** if the feature has ≤4 states and ≤6 transitions, a table is enough. Mermaid pays off at 5+ states or when transitions include conditions.

---

## How to fill this out (template guidance)

**Iteration order suggestion:**

1. List all the states the feature can be in (happy + sad paths + edge cases).
2. List all the user actions that move between states.
3. Draft the Mermaid first as a sketch; refine it with the dev partner.
4. Fill the State Reference Table — this is what QA reads.
5. Add the HITL / Refusal table — these are safety-critical.
6. Add the Test Coverage Matrix at handoff time.

**Quality bar:**
- All states are reachable AND have at least one exit transition (no dead-end states).
- Every refusal / escalation path is documented in section 5 with explicit triggers.
- The State Reference Table is filled (machine-readable as well as visual).
- Edge cases are listed even if not in the diagram.
- The diagram syntax actually renders (test it in the viewer before handoff).

**Common mistakes to avoid:**
- Drawing only the happy path (sad paths are 50% of testing work).
- Confidence-based branching shown as one node ("model returns suggestion") — split it into confidence bands explicitly.
- Refusal as a "skip" rather than its own state with explicit copy + UX.
- Skipping the HITL path because "the team will handle escalation" (no — explicitly model the handoff point).
- Mermaid syntax errors that prevent rendering (always preview before sharing).
