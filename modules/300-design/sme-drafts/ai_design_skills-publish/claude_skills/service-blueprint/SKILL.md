---
name: service-blueprint
description: >-
  Build a service blueprint through a guided flow. First asks whether the
  service has an AI component: classic → "Event-Driven Service Blueprint" path;
  AI-heavy → full OODA path. Produces the as-is map, then offers a to-be
  future-state map built from a free-text description of expected process
  changes, the AI component's participation, and the target environment.
  Outputs an event-driven Markdown table plus a Mermaid diagram. Use when a
  designer, PO, or BA needs an as-is / to-be service map or wants to see how an
  AI feature reshapes a service flow.
---

# Service Blueprint Skill

A guided flow that builds a service blueprint, routes by whether AI is part of the service, and can produce both **as-is** and **to-be** states.

## Procedure (follow in order)

**Step 1 — Route.** Ask the user one question first:

> *"Does this service include an AI component, or is it a classic (non-AI) service?"*

- **Classic** → take the **Event-Driven** path (`METHODOLOGY.md` §3).
- **AI-heavy** → take the **full OODA** path (`METHODOLOGY.md` §4).

**Step 2 — Gather as-is context.** Ask the minimal question set for the chosen path (`METHODOLOGY.md` §3 / §4). Do not proceed on a blank brief.

**Step 3 — Build the as-is blueprint.** Produce a Markdown table with the four lanes (User Actions / Frontstage / Backstage / Support Processes), following the **event-driven rules** (§2). In the AI path, decompose each AI / backstage actor with **OODA** (Observe → Orient → Decide → Act) and mark human-in-the-loop + escalation points. Render as Mermaid (§7) and run the audit checklist (§6).

**Step 4 — Offer to-be.** Ask:

> *"Want a to-be (future-state) blueprint?"*

If no — stop here (as-is is the deliverable).

**Step 5 — Gather to-be requirements (free text).** If yes, ask the user to describe **in their own words**:

1. the **expected changes** to the process,
2. the **AI component's participation** in the new process (if any),
3. the **target environment** (systems, platform, constraints).

Note: a classic as-is can become an AI-augmented to-be — if AI is introduced, switch the affected actors to the OODA decomposition for the to-be.

**Step 6 — Build the to-be blueprint.** Produce the to-be table + Mermaid the same way, then add a short **as-is → to-be change summary** (what moved, what AI now handles, new handoffs / risks). Run the audit checklist.

## Files

- `METHODOLOGY.md` — routing, the two paths (Event-Driven / OODA), event-driven rules, OODA decomposition, to-be requirements, audit checklist, rendering, and reference prompts.
- `examples/classic-blueprint.md` — a worked classic (as-is) example with table + Mermaid.
- `examples/ooda-blueprint.md` — a worked AI-service (OODA) example: as-is + to-be, table + Mermaid.

## Output

Markdown table (working artifact) + Mermaid diagram (version-controllable). Event-driven rules always enforced: strictly left-to-right in time, **no backward arrows**, each system shown as a separate read/write block, every step a trigger → response pair.

## Provenance

Method based on K. Hladkov (Design Bootcamp): *"Event-Driven Service Blueprint"* (classic path) and *"Mapping the Black Box: the OODA Loop for an AI Service Blueprint"* (AI path). Structure pattern inspired by the open `service-blueprint-skill` layout; content is original.
