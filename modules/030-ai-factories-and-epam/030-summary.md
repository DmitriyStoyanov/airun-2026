---
type: module-summary
module: 030-ai-factories-and-epam
track: foundation
prerequisites: [10, 20]
time_minutes: 44
page_budget: 1.5-2-a4
last_reviewed: 2026-06-18
---

# Section 0.3 — AI Factories and EPAM · Summary

## In a nutshell

Section 0.2 showed you the [AI Factory](modules/000-glossary.md#ai-factory) as one team's operating model. This section adds the layer above it. In real EPAM delivery a customer opportunity crosses domains, client systems, accelerators, and security boundaries, so it rarely maps to one team, one repository, or one tool stack. The anchor to carry: **a team builds an AI Factory, but EPAM delivers through a supply chain of AI Factories** — some found and reused, some built from scratch, some isolated, all orchestrated by humans into one customer outcome. It is a short bridge for every delivery role, read after Section 0.2 and before the ten role modules.

## Where this sits

- **What it covers.** Why EPAM delivery is a network of specialized AI Factories; the supply-chain analogy; the two ways a Factory is sourced (found inside EPAM, or built from scratch); how client infrastructure and mixed EPAM/client teams change the setup; and how the 10 delivery roles each contribute a Factory perspective.
- **Who it's for.** All delivery roles, taken after Section 0.2.
- **Where it sits.** An operating-model bridge between the foundation onboarding (Section 0.2's team-level Factory) and the ten role modules that follow. You read it to see where your role sits when delivery depends on several factories at once, not one.

## Why this matters for you

On a real engagement you won't own the whole chain — you'll own one piece of it, hand artefacts to other factories, and depend on theirs. Seeing the network before the role modules stops you from reading each module as isolated discipline training; instead you read it as one Factory perspective inside a larger system. And because the chain only produces a coherent customer outcome when people stay on the critical path, knowing where the human decisions sit is what keeps your part of it honest.

![Before and after: the team-level view of one AI Factory producing reviewed artefacts, set against EPAM's delivery view of a network of specialized factories assembled around a single customer opportunity.](diagrams/summary-one-factory-vs-network.svg)

## Topic recap

The section runs in five short blocks plus a reference appendix — here's each in brief.

- **Why this matters right now (Block 0).** The team-level Factory picture is real but too small: a customer opportunity crosses domains, client systems, accelerators, and security limits, so the result is a network of factories, not one. The frame for everything that follows is people-first, AI-empowered, customer-centric — people own the decisions, AI compresses the work between them, and the human relationship with the customer is what keeps the chain honest.
- **EPAM as a network of AI Factories (Block 1).** The local question ("how does this team use AI?") gives way to EPAM's bigger one ("which factories do we assemble around this opportunity?"). Five Factory types specialize the work — Industry, Solution, Technology, Role, and Delivery & Project Work — and the hard part is the space between them: who decides which Factory is used, which artefacts move, which data stays inside the client boundary, and who approves the output.
- **The Factory supply chain (Block 2).** Like a real supply chain, no single factory makes the whole product — one drafts the opportunity brief, another the requirements, another the tests — and the customer still sees one outcome. Every Factory is sourced one of two ways: found inside EPAM and validated for fit, or created from scratch and adapted. Before reusing or connecting one, you give it a lightweight passport: specialization, owner, location, inputs, outputs, constraints, interaction mode, and reuse status.
- **Client infrastructure and mixed teams (Block 3).** Most setups run inside the client's environment, not an ideal EPAM one, so the Factory must be portable — prompts, artefact formats, gates, and evidence all have to survive tool and platform substitution. Ownership is rarely all-EPAM: a role can be EPAM-owned, client-owned, joint, advisory, or capability-building, so the real question is "who owns each artefact and decision?" Making capability transfer visible is part of the outcome — a Factory that hides too much loses the client's trust.
- **Wrap-up and bridge to role modules (Block 4).** Pulls the six ideas together and resets the picture before the role modules: read each one as a Factory perspective, not isolated training. Every role module answers what the role contributes to the network, which agentic workflows it creates or governs, and which reviewed artefacts make its work usable by the next role or the client.
- **Appendix: roles, definitions, and activities (Block 5).** A reference taxonomy of the 10 roles, 88 activity groups, and 645 sub-activities used to design the course. You don't read it end to end; you pull from it as context when building your Final Kata, since the katas train only a selected subset of these activities.

![The Factory supply chain: a customer opportunity feeds specialized factories that each produce one reviewed artefact, connected by direct integrations where allowed and human-reviewed handoffs where data can't be shared, composing into one customer outcome.](diagrams/summary-supply-chain-flow.svg)

## Key terms

| Term | Plain meaning |
|---|---|
| [AI Factory](modules/000-glossary.md#ai-factory) | A team's AI-native operating model that produces reviewed, committed delivery artefacts. |
| [Factory supply chain](modules/000-glossary.md#factory-supply-chain-network-of-ai-factories) | The set of specialized factories EPAM assembles around one customer opportunity. |
| [Factory types](modules/000-glossary.md#factory-types) | The five specializations a network draws on: Industry, Solution, Technology, Role, Delivery & Project Work. |
| Accelerator | A reusable EPAM asset — prompt pack, workflow, agent pattern, template — you reuse instead of building from scratch. |
| Factory passport | The eight fields you record before reusing or connecting a Factory (owner, location, inputs, outputs, constraints, and so on). |
| [Agentic workflow](modules/000-glossary.md#agentic-development) | A repeatable role process that AI agents run, with a named human owner and a review gate. |
| [RFP](modules/000-glossary.md#rfp-request-for-proposal) | Request for Proposal — the customer signal a network is often assembled around. |
| [Orchestration](modules/000-glossary.md#orchestrator) | Coordinating the handoffs between factories so they produce one coherent outcome. |

## Key takeaways

1. When delivery crosses a domain, a client boundary, or a security limit, stop designing one Factory and start assembling a network of specialized ones.
2. Source every Factory deliberately — reuse and validate an existing EPAM accelerator, or build and adapt a new one — and capture its passport before you connect it.
3. When two factories can't share data or tools directly, the handoff becomes a human-reviewed artefact: design that boundary on purpose rather than treating it as a failure.
4. In a mixed team the real question is never "who's on the team?" but "who owns each artefact and decision?" — and making the Factory's practices visible is what keeps the client's trust.
5. AI compresses the work between decisions; the decisions — what to build, what ships, who owns what, where the chain breaks — stay human, and that is what makes the network self-improving.
