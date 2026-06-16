---
type: module-summary
module: 030-ai-factories-and-epam
track: foundation
prerequisites: []
time_minutes: 45
last_reviewed: 2026-06-16
---

# Module 030 — AI Factories and EPAM — Summary

## What this section is about

Module 020 gave you the AI Factory as a team operating model — one team, one repository, one reviewed-artefact loop. That picture is correct and incomplete. In real EPAM delivery, a customer opportunity crosses domains, client systems, accelerators, security boundaries, and people who own different pieces of the work, and the result is not one Factory but a network of AI Factories connected through direct integrations, human-reviewed artefact handoffs, or full isolation. The durable anchor of this section is the supply-chain framing: *a team builds an AI Factory; EPAM delivers through a supply chain of AI Factories*. Read it once with all ten roles in the room before you enter your role module, so the rest of the course reads as ten Factory perspectives composing into one customer outcome rather than ten isolated discipline tracks. The section closes with three optional cross-cutting kata series (Case A Meridian Retail / Case B Kepler Insurance / Case C Nordstar Materials) that each run an AI-Native discovery loop end-to-end in six 15-minute katas.

## What you'll learn

- Place a customer opportunity onto the AI Factory network and identify which of the five Factory types — Industry, Solution, Technology, Role, Delivery — must be assembled around it.
- Decide for each Factory whether to **find** it inside EPAM (validate fit before reuse) or **create** it from scratch (adapt for the customer's domain, infrastructure, and roles).
- Fill the 8-field Factory passport (Specialization, Owner, Location, Inputs, Outputs, Constraints, Interaction mode, Reuse status) for one Factory on your current project.
- Choose the right interaction mode for each handoff — direct integration, human-reviewed artefact, or full isolation — given client data and security constraints.
- Pick the correct ownership mode for a role (EPAM-owned, Client-owned, Joint, Advisory, Capability-building) when EPAM and client share the team.
- Map the 10 delivery roles onto the customer-signal-to-delivery flow and identify which role keeps the Factory network coherent on your project today.
- Run the AI-Native discovery loop end-to-end on Case A, B, or C — produce a six-artefact discovery pack from one stakeholder voice memo, with no PM, architect, or data engineer in the seat.

## Key concepts & vocabulary

| Term | One-line meaning |
|------|--------------------------|
| **Local [AI Factory](../000-glossary.md#ai-factory)** | The team-level view from Module 020 — how one team uses AI to produce reviewed, committed delivery artefacts. |
| **[Factory network](../000-glossary.md#factory-supply-chain-network-of-ai-factories)** | EPAM's delivery view — the set of specialized AI Factories assembled around one customer opportunity, contributing different parts of the same outcome. |
| **[Factory supply chain](../000-glossary.md#factory-supply-chain-network-of-ai-factories)** | The handoff layer between factories: who feeds whom, which artefacts move, where direct integration is blocked, and which gates remain human. |
| **[Industry Factory](../000-glossary.md#factory-types)** | Specializes in domain patterns, regulatory context, market language, and reusable industry scenarios. |
| **[Solution Factory](../000-glossary.md#factory-types)** | Specializes in business-relevant solution patterns, reusable capabilities, and value propositions. |
| **[Technology Factory](../000-glossary.md#factory-types)** | Specializes in platform, framework, cloud, data, or integration patterns. |
| **[Role Factory](../000-glossary.md#factory-types)** | Specializes in the repeatable work of one role — BA, Design, Engineering, QA, Data, Security, Management. |
| **[Delivery and Project Work Factory](../000-glossary.md#factory-types)** | Specializes in the opportunity-specific workflows that orchestrate the downstream delivery and project work. |
| **Sourcing pattern** | How a Factory enters the chain: *Found inside EPAM* (existing accelerator validated for fit) or *Created from scratch* (built new, then adapted to client context). |
| **Factory passport** | The 8-field lightweight description that must be answered before a Factory is reused, connected, or built — Specialization, Owner, Location, Inputs, Outputs, Constraints, Interaction mode, Reuse status. |
| **Interaction mode** | How two factories exchange work — direct integration, human handoff, artefact-only exchange, or full isolation. |
| **Ownership mode** | Who owns a role on a mixed team — EPAM-owned, Client-owned, Joint, Advisory, or Capability-building. |
| **Capability transfer** | The explicit part of the operating model that lets the client retain competence rather than treating the Factory as a supplier black box. |
| **Ten delivery roles** | The role spine of the course: Consulting/SME, Product/BA, Design, Architecture, Engineering, QA, Data, Infrastructure, Security, Management — each contributes one Factory perspective from customer signal to successful delivery. |

## Core claims

1. **A local AI Factory is the team view; EPAM delivery is a Factory network.** One team, one repository, one tool stack rarely matches a real customer opportunity that crosses domains, client systems, EPAM accelerators, and security boundaries — so EPAM's delivery question is not *what is our Factory* but *which factories must be assembled around this opportunity*.
2. **Specialization is the point — and the model is five Factory types.** Industry, Solution, Technology, Role, and Delivery Factories each have a specific input, output, owner, and review logic; a Factory that tries to do everything has no review gate and no reuse path.
3. **The supply-chain analogy fits because the hard part is the space between factories.** Some factories integrate directly, some hand off through humans, some stay isolated and exchange only sanitized artefacts — the operating-model work is deciding which mode each handoff uses, not naming the factories.
4. **Every Factory is either found or created — and both demand the same passport.** Reusing an EPAM accelerator is not copy-paste, and creating a new Factory is not a heroic blank-page exercise; both require declaring Specialization, Owner, Location, Inputs, Outputs, Constraints, Interaction mode, and Reuse status before the Factory enters the chain.
5. **Client infrastructure and mixed-team ownership reshape Factory setup, not weaken it.** When the client owns the repos, identity provider, data platforms, and approved AI tools, the Factory must become portable — prompts, artefact formats, gates, evidence, and orchestration all survive tool substitution; capability transfer is part of the outcome, not an afterthought.
6. **The 10 delivery roles are 10 Factory perspectives, and the professional-services skill is composing them.** Consulting frames opportunity, Product turns it into requirements, Design makes experience concrete, Architecture shapes the system, Engineering through Management each create their own role-specific Factory view — optimizing one role in isolation does not produce a customer outcome; making the factories compose does.
