# AI Service Blueprint

> **Serves V6 skill:** [5-1 AI Service & Hybrid-Workflow Design](../../ai-skills-for-levelup/sub-skills/5-1-ai-service-and-hybrid-workflow-design.md).
>
> **Purpose:** map an end-to-end service that mixes human and AI work, with a dedicated AI swimlane. The blueprint makes the human/AI split explicit at every step, names the triggers that hand work from AI to a person and back, marks where a person can override, and — for builds with more than one agent — sets the coordination rules.
>
> **Format:** a swimlane blueprint (Mermaid or table) plus supporting tables. One blueprint per service or per coherent journey within a service.
>
> **How to use:** copy this file as `service-blueprint-<service-name>.md`; draw the lanes; fill the split, handoff, and override tables. Sections marked **REQUIRED** must not be empty. Sections marked **Optional** can be marked `N/A — <reason>`.

<img src="../diagrams/service-blueprint-swimlane.svg" alt="The service blueprint swimlane: a service blueprint with a dedicated AI lane below the human rows, marking each handoff trigger and human override point." width="100%">

---

## 1. Service identity *(REQUIRED)*

| Field | Value |
|---|---|
| **Service** | New-customer onboarding (account opening) |
| **Journey covered** | Sign-up → identity check → first funded account |
| **Designer** | A. Designer |
| **Service owner** | Onboarding product team |
| **Last updated** | 2026-06-25 |
| **Agent count** | 2 (intake agent + verification agent) |

---

## 2. The lanes *(REQUIRED)*

A service blueprint stacks the action against everything that must happen for it. Use these five lanes:

| Lane | What lives here |
|---|---|
| **User actions** | What the customer does and sees |
| **Front-stage** | Human staff / UI the user interacts with directly |
| **Back-stage** | Human work the user does not see |
| **AI agent lane** | What the AI does autonomously, and its confidence/limits |
| **Support systems** | Data sources, services, and tools the steps depend on |

---

## 3. Blueprint skeleton *(REQUIRED — Mermaid or table)*

### Option A — Mermaid swimlane (flowchart with lane subgraphs)

```mermaid
flowchart LR
  subgraph USER[User actions]
    U1[Start sign-up] --> U2[Submit ID photo] --> U3[Confirm details] --> U4[Fund account]
  end
  subgraph FRONT[Front-stage]
    F1[Sign-up UI] --> F2[Status + nudges]
  end
  subgraph AI[AI agent lane]
    A1[Intake agent: parse form] --> A2[Verification agent: check ID]
    A2 -->|confidence low| H1((Handoff))
  end
  subgraph BACK[Back-stage]
    B1[Reviewer clears edge case]
  end
  subgraph SYS[Support systems]
    S1[(KYC service)] --- S2[(Payments)]
  end
  U1 --> F1 --> A1
  U2 --> A2 --> S1
  H1 --> B1 --> F2
  U3 --> A1
  U4 --> S2
```

### Option B — Table skeleton (when a diagram is overkill)

| Step | User action | Front-stage | Back-stage | AI agent lane | Support systems |
|---|---|---|---|---|---|
| 1 | Starts sign-up | Sign-up form | — | Intake agent parses entries | Form service |
| 2 | Submits ID photo | Upload UI | — | Verification agent checks ID | KYC service |
| 3 | (waits) | Status screen | Reviewer clears edge cases | Hands off if confidence is low | Case queue |
| 4 | Confirms details | Confirmation screen | — | Pre-fills from parsed data | — |
| 5 | Funds account | Payment UI | — | (none — human + system only) | Payments |

---

## 4. Human / AI split per step *(REQUIRED)*

For each step, name who does the work and what the AI is allowed to decide on its own.

| Step | Owner | AI autonomy | Human role |
|---|---|---|---|
| 1 Parse sign-up | AI | Full — extract and normalise fields | None unless the parse fails |
| 2 Verify ID | AI + human | AI auto-clears clean cases; flags the rest | Reviewer clears flagged cases |
| 3 Edge-case review | Human | None — AI only assembles the context | Reviewer decides accept / reject |
| 4 Confirm details | User + AI | AI pre-fills; the user is the decider | User edits and confirms |
| 5 Fund account | User + system | None | User authorises the payment |

---

## 5. Handoff triggers *(REQUIRED)*

Name the exact condition that moves work between AI and a human — in **both** directions. A handoff with no trigger is a gap.

| # | Direction | Trigger | What is handed over |
|---|---|---|---|
| HT-1 | AI → human | ID-match confidence below threshold, or document type unsupported | Parsed fields, ID image, the specific check that failed |
| HT-2 | AI → human | Sanctions/PEP screen returns a possible hit | Match details and source list |
| HT-3 | human → AI | Reviewer marks the case cleared | Cleared status; AI resumes onboarding |
| HT-4 | AI → user | Any required field unreadable | Plain-language request for a re-upload |

> Reference the behaviour states the agent moves through in 3-2-state-diagram-machine-readable.md so handoff triggers map to named states rather than ad-hoc conditions.

---

## 6. Override points *(REQUIRED)*

Where can a person stop, change, or reverse what the AI did? List each point, who holds it, and whether the action is reversible.

| Override point | Who | Action available | Reversible |
|---|---|---|---|
| Verification result | Reviewer | Overturn an auto-clear or an auto-flag | Yes — re-runs downstream |
| Pre-filled details | User | Edit any field before confirming | Yes |
| Whole case | Reviewer | Halt onboarding and route to manual KYC | Partly — re-entry needs a fresh start |

---

## 7. Multi-agent coordination *(REQUIRED when agent count > 1; else N/A)*

When more than one agent is in the lane, design how they work together — not just what each does alone.

| Question | Answer for this service |
|---|---|
| **Which agent leads?** | The intake agent owns the case and the running state; it calls the verification agent |
| **How is control transferred?** | The intake agent passes a structured case object; the verification agent returns a result + confidence, then control returns to intake |
| **What if they disagree?** | If the parsed identity (intake) conflicts with the verified ID (verification), the case routes to a human — the agents do not self-resolve a conflict |
| **Who can pause the chain?** | The reviewer, via the oversight console (see the human-in-the-loop spec) |
| **Shared memory** | A single case record; each agent writes its own section, neither overwrites the other's |

**Coordination diagram (optional):**

```mermaid
sequenceDiagram
  participant Intake as Intake agent (lead)
  participant Verify as Verification agent
  participant Human as Reviewer
  Intake->>Verify: case object (parsed identity)
  Verify-->>Intake: result + confidence
  alt confidence ok and no conflict
    Intake->>Intake: continue onboarding
  else low confidence or conflict
    Intake->>Human: handoff (full context)
    Human-->>Intake: decision
  end
```

---

## 8. Worked example summary *(REQUIRED)*

> **AI-assisted customer onboarding.** A user signs up; the intake agent parses the form and the verification agent checks the ID against the KYC service. Clean cases clear automatically. When ID confidence is low or a sanctions hit appears (HT-1, HT-2), the case hands to a reviewer with the parsed fields, the image, and the failed check attached. The reviewer can overturn any automated decision and can halt the case entirely. The two agents share one case record; if their reads of the identity disagree, neither wins — the conflict routes to the human. The user keeps the final say on their own details and on funding.

---

## How to fill this out (template guidance)

**Order of work:**
1. Draw the lanes (§ 2) and lay the steps across them (§ 3) before anything else — the skeleton drives the rest.
2. Mark the human/AI split per step (§ 4).
3. Add handoff triggers (§ 5) and override points (§ 6) — these are the safety joints of the service.
4. Only if there is more than one agent, design coordination (§ 7).
5. Write the worked-example paragraph (§ 8) last as a sanity check that the blueprint reads end to end.

**Quality bar:**
- Every step appears in the blueprint and in the split table — no orphan steps.
- Every handoff has a trigger, a direction, and a payload (what gets handed over).
- Every override names who holds it and whether it is reversible.
- For multi-agent builds, disagreement routing is explicit and ends at a human, not at a coin-flip.
- Handoff triggers reference named behaviour states, not vague conditions.

**Common mistakes to avoid:**
- A blueprint that shows only the happy path — the value is in the handoffs and overrides.
- "AI → human" handoffs with no "human → AI" return path, so work never resumes cleanly.
- Override points that no one owns.
- Multi-agent designs where agents silently overwrite each other or self-resolve conflicts that should reach a person.
- Putting back-stage human work in the AI lane just because a tool is involved — the lane is about who decides, not what software runs.
