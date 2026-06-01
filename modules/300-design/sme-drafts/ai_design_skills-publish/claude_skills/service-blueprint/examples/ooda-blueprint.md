# Example — AI-service blueprint, OODA path (Scenario B)

**Context:** A manager asks an AI scheduling agent (chat) to book a meeting. The agent resolves ambiguity (which "Alex" among contacts) and navigates calendar conflicts across attendees. Persona: concise helpful assistant; shows progressive status ("checking calendars…") to build trust. **Policy: never books without explicit user confirmation.** Systems: agent chat UI, the LLM agent, contacts/directory, attendees' calendar APIs, booking/invite API. *(Case adapted from K. Hladkov, "Mapping the Black Box: the OODA Loop for an AI Service Blueprint".)*

## As-is

| Lane | S1 · Request | S2 · Disambiguate | S3 · Check availability | S4 · Confirm | S5 · Book |
| --- | --- | --- | --- | --- | --- |
| **User Actions** | "Book 30-min with Alex next week" | Picks the right Alex | Picks a slot | **Confirms** (decision gate) | Sees result |
| **Frontstage** | Chat echoes + "working…" | "Alex Tan or Alex Rivera?" | "checking calendars…" → proposed slots | "Book Tue 10:00 w/ Alex Tan? [Confirm]" | "Booked ✓ invite sent" |
| **Backstage (AI agent — OODA)** | Receive + parse intent | OODA (a) | OODA (b) | Hold; await human confirm | OODA (c) |
| **Support Processes** | Agent chat UI | Contacts/directory *(read)* | Attendees' Calendar API *(read)* | Policy: confirm-before-book | Booking/invite API *(write)* → Calendar *(write event)* |

**OODA decomposition (AI agent):**
- **(a) Disambiguate** — Observe: parse attendee "Alex" → Orient: query directory, find >1 match → Decide: policy *"ambiguous attendee → ask"* → Act: emit clarifying question.
- **(b) Availability** — Observe: chosen attendee + window → Orient: read calendars, detect conflicts → Decide: rank conflict-free slots (else nearest) → Act: present slots + progressive status.
- **(c) Book** — Observe: user confirmation → Orient: assemble invite (attendees/slot/title) → Decide: policy *create + send* → Act: call booking API, write event.

**Human-in-the-loop / escalation:** S4 is the mandatory **confirm-before-book** gate (human owns the decision). Escalation: no conflict-free slot in window, missing calendar permission, or API failure → agent reports + offers alternatives / hands back to the user (never silently books).

```mermaid
flowchart LR
  subgraph UA[User Actions]
    U1[Ask: book with Alex] --> U2[Pick correct Alex] --> U3[Pick slot] --> U4[Confirm] --> U5[See result]
  end
  subgraph FS[Frontstage]
    F1[Chat + working] --> F2[Which Alex?] --> F3[checking calendars... then slots] --> F4[Confirm prompt] --> F5[Booked + invite sent]
  end
  subgraph BS[Backstage: AI agent OODA]
    O2[OODA: disambiguate] --> O3[OODA: find slots] --> HOLD[Await human confirm] --> O5[OODA: create invite]
  end
  subgraph SP[Support Processes]
    DIR[(Contacts - read)]
    CALr[(Calendar API - read)]
    POL[Policy: confirm before book]
    BKw[(Booking API - write)]
    CALw[(Calendar - write event)]
  end
  U1 --> F1 --> O2 --> DIR
  O2 --> F2 --> U2 --> O3 --> CALr
  O3 --> F3 --> U3 --> F4 --> U4 --> HOLD
  HOLD --> POL
  U4 --> O5 --> BKw --> CALw --> F5 --> U5
```

**Audit (as-is):** confirm-gate present; Calendar shown as separate read (S3) / write (S5) blocks; no backward arrows. *Assumptions:* directory disambiguates; manager may view attendees' calendars; "next week" interpretation. *Missing states:* no free slot in window (→ escalation), calendar API down (error), timezone handling, attendee declining post-booking.

## To-be — proactive scheduling

**Requirements (free text):** (1) remove the extra round-trip — auto-disambiguate "Alex" from context/memory, recommend the best slot proactively, handle "no slot" gracefully; (2) AI does more autonomous Orient/Decide (preference modelling, smart disambiguation, conflict resolution) but **keeps the confirm-before-book gate**, plus a feedback loop; (3) env: same chat + Calendar API, add a preferences/memory store and a feedback store, keep the confirm-before-book policy.

| Lane | S1 · Request | S2 · Smart-resolve | S3 · Recommend slot | S4 · Confirm (HITL) | S5 · Book | S6 · Feedback *(new)* |
| --- | --- | --- | --- | --- | --- | --- |
| **User Actions** | "Book 30-min w/ Alex next week" | (usually nothing) | Reviews recommendation | **Confirms / Change** | — | 👍/👎 |
| **Frontstage** | Chat + "working…" | "→ with Alex Tan" (transparent) | "checking…" → "I suggest Tue 10:00 (also Wed 14:00)" | "Book Tue 10:00? [Confirm][Change]" | "Booked ✓" | "Was this right?" |
| **Backstage (AI — OODA)** | Parse intent | OODA (a) | OODA (b) | Hold, await confirm | OODA (c) | Log signal |
| **Support Processes** | Agent chat UI | Contacts *(read)* + Memory/prefs *(read)* | Calendar API *(read)* + prefs *(read)* | Policy: confirm-before-book | Booking API *(write)* → Calendar *(write)* | Feedback store *(write)* → weekly tuning |

**OODA deltas vs as-is:**
- **(a) Smart-resolve** — Orient consults **memory/prefs** (recent collaborators, shared projects); Decide is *confidence-gated* — a confident single match resolves **silently** (shows the name for transparency), else asks. Removes a round-trip in the common case.
- **(b) Recommend** — Decide returns the **best slot + 1–2 alternatives**, not a raw list; if no slot → proactively proposes a shorter meeting / another week / async.
- **(c) Book** — unchanged; the human gate before it remains.

```mermaid
flowchart LR
  subgraph UA[User Actions]
    U1[Ask: book with Alex] --> U4[Confirm or Change] --> U6[React up or down]
  end
  subgraph FS[Frontstage]
    F1[Chat + working] --> F2[with Alex Tan] --> F3[checking... best slot + alts] --> F4[Confirm prompt] --> F5[Booked] --> F6[Was this right?]
  end
  subgraph BS[Backstage: AI agent OODA]
    A2[OODA: smart-resolve] --> A3[OODA: recommend slot] --> HOLD[Await human confirm] --> A5[OODA: create invite] --> A6[Log signal]
  end
  subgraph SP[Support Processes]
    DIR[(Contacts - read)]
    MEMr[(Memory/prefs - read)]
    CALr[(Calendar - read)]
    POL[Policy: confirm before book]
    BKw[(Booking - write)]
    CALw[(Calendar - write)]
    FBw[(Feedback store - write)]
  end
  U1 --> F1 --> A2 --> DIR
  A2 --> MEMr
  A2 --> F2 --> A3 --> CALr
  A3 --> F3 --> F4 --> U4 --> HOLD --> POL
  U4 --> A5 --> BKw --> CALw --> F5 --> F6 --> U6 --> A6 --> FBw
```

**As-is → To-be change summary:** reactive → proactive + context-aware (common case loses the "which Alex" step and gets a ready recommendation); **new** memory/prefs store + feedback loop (S6) for learning + graceful no-slot handling; **preserved** confirm-before-book human gate (S4). New risks: silent-disambiguation error → mitigated by showing the name + easy *Change* + the gate; preference drift; memory-store privacy; cold-start (no memory → fall back to asking).

**Audit (to-be):** confirm-gate retained; Calendar read(S3)/write(S5) separate; new feedback write (S6). *Verify:* enough signal in memory for confident auto-resolve; whether all managers want proactivity. *Missing:* how silent-resolve errors are caught (relies on name display + gate); cold-start behaviour.
