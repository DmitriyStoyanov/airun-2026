# Methodology — Service Blueprint

## 1. Flow

```
Route (AI or classic?) → gather as-is context → build AS-IS → offer to-be?
   └─ yes → gather to-be requirements (free text) → build TO-BE + change summary
```

## 2. Event-driven rules (mandatory — both paths)

A blueprint is **not a time machine**. Model trigger→response chains, not a timeline you draw arrows back across.

- Columns flow **strictly left-to-right in time**. **No backward arrows** — a later reuse of a system is a **new column / event**, not an arrow back.
- Each step is a **trigger → response** pair.
- Show a database / system as a **separate block each time it is touched** — one for a read, one for a write — never one reused block.
- Keep each step **autonomous** so the blueprint extends without rework (avoids "architectural debt").

## 3. Classic path — Event-Driven Service Blueprint (no AI participant)

Default for *AI Boost on a classic project*. Four lanes, columns = journey steps left-to-right:

1. **User Actions** — what the user does.
2. **Frontstage** — what the user sees / touches (UI, staff, evidence).
3. **Backstage** — actions by teams / systems the user doesn't see.
4. **Support Processes** — infrastructure (databases, third-party services, policies).

**As-is context to gather:** user scenario + goal (start/end); channels & touchpoints; backstage actors & systems; key constraints (regulatory, business rules, data, SLA); **error / empty / edge states** (missing data, failed step, invalid input) + timing / SLA expectations; known pain points; success metrics.

## 4. AI path — full OODA (service has an AI participant)

Same four lanes, **plus** the AI as a Backstage actor whose lane is decomposed by the **OODA loop**:

- **Observe** — raw data in (user query, API result, sensor data).
- **Orient** — synthesise: memory / context, intent recognition, policy.
- **Decide** — pick a policy, tool, or plan ("confirm booking", "use summary tool").
- **Act** — execute (`generateText()`, `BookingAPI.confirm()`, "flag for human").

Always mark **human-in-the-loop** points (steps that must stay human: legal, ethical, exceptions) and **escalation / handoff** paths (AI fails or user frustrated → human, with context transferred).

**As-is context to gather (adds to §3):** the AI's role (autonomous / co-pilot / proactive) + persona/tone; data sources + quality; HITL boundaries; error handling; escalation/handoff; learning loop; **error / empty / edge UI states + latency** (response-time budget, the "thinking" / waiting UI, refusal / low-confidence handling).

## 5. To-be requirements (free text, asked only if user wants a to-be)

Ask the user to describe **in their own words**:

1. **Expected process changes** — what should be different in the new flow.
2. **AI participation** — where and how AI takes part in the new process (if any).
3. **Target environment** — systems, platform, integrations, constraints.

If AI is introduced into a previously-classic service, switch the affected actors to the **OODA decomposition** (§4) for the to-be. Always end a to-be with a short **as-is → to-be change summary**: what moved, what AI now handles, new handoffs / risks.

## 6. Audit checklist (run after every draft, as-is and to-be)

- Is **every step in the right swimlane**?
- Are **critical handoffs** between lanes visible? Are **dependencies** explicit?
- (AI path) Is each AI actor fully decomposed Observe→Orient→Decide→Act, with HITL + escalation marked?
- Are **error / empty / edge states** and **latency / waiting states** mapped — not only the happy path?
- Did the model **assume** anything not in the brief? List it for the user to verify.

## 7. Rendering

- **Working format:** Markdown table (lanes × steps).
- **Diagram:** Mermaid `flowchart LR`, one subgraph per lane, left-to-right; never an edge pointing backward in time (reuse = a new node). See `examples/classic-blueprint.md`.
- Optional later: standalone HTML with markers (★ moments of truth, ! failure points).

## 8. Reference prompts (for standalone use, e.g. EPAM Module 300 9-1)

These are the same engines the flow uses, packaged for pasting into a chat AI when the skill isn't available.

### 8.1 Classic / Event-Driven (as-is)

```
Role: Expert Service Designer. Task: from the context below, draft a CLASSIC service
blueprint (no AI participants) as a Markdown table, then flag what I should audit.

Step 1 — Ask me for any of these you're missing (one short list, then wait):
- User scenario: the user's goal + where this journey starts and ends.
- Channels & touchpoints; backstage actors & systems.
- Key constraints (regulatory, business rules, data, SLA); known pain points; success metrics.

Step 2 — Produce a Markdown table with four lanes: User Actions / Frontstage / Backstage /
Support Processes. Event-driven rules (MANDATORY): left-to-right in time; NO backward arrows
(reuse = a new column/event); each step a trigger → response pair; a system shown as a
separate read/write block per touch; autonomous steps.

Step 3 — List assumptions to verify + missing handoffs/dependencies between lanes.
```

### 8.2 AI-service / OODA (as-is)

```
Role: Service Designer & AI Systems Architect. Task: draft an AI-service blueprint as a
Markdown table using the OODA loop for AI/backstage actors. Gather context first, then map.

Step 1 — Ask for missing context (then wait): user scenario + goal; channels; the AI's role
(autonomous/co-pilot/proactive) + persona/tone; backstage actors & systems; data sources +
quality; constraints; pain points; success metrics; human-in-the-loop boundaries; error
handling; escalation/handoff.

Step 2 — Produce the four-lane table. For EVERY backstage actor (AI, human), decompose its
lane as Observe (data in) → Orient (synthesise, memory, intent, policy) → Decide (pick
policy/tool) → Act (execute / call API / flag for human). Mark HITL and escalation points.
Event-driven rules (MANDATORY): same as classic.

Step 3 — List assumptions to verify + missing handoffs/dependencies.
```

### 8.3 To-be (either path)

```
Using the as-is blueprint above and the changes I describe next, draft the TO-BE blueprint.
I will describe in free text: (1) expected process changes, (2) AI participation in the new
process, (3) target environment. If AI is introduced, decompose the new AI actors with OODA.
Keep the event-driven rules. End with an as-is → to-be change summary: what moved, what AI
now handles, new handoffs / risks.
```
