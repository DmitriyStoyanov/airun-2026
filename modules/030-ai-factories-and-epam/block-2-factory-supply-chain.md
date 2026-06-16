# Block 2 — The Factory Supply Chain

⏱ 12 minutes | Learning Outcome: **W2, W3**

---

## 2.1 Supply chain is the right analogy

In a supply chain, not every factory makes the final product. One factory produces a component. Another adapts it. Another validates it. Another packages it for the customer.

AI-native delivery works the same way.

One Factory may turn a customer opportunity into an opportunity brief. Another may produce a requirements package. Another may generate architecture context. Another may run tests. Another may create a security pack. A Delivery Manager, Architect, Consultant, or AI Champion may orchestrate the handoffs.

The customer sees one outcome. Behind it, several factories contributed.

---

## 2.2 Two sourcing patterns

Every Factory in the chain starts from one of two sourcing patterns.

| # | Pattern | What you do |
|---|---------|-------------|
| 1 | **Found inside EPAM** | Find an existing accelerator, prompt pack, workflow, agent pattern, template, or operating model. Validate fit before reuse. |
| 2 | **Created from scratch** | Build a new Factory for this opportunity, then adapt it to the client's domain, infrastructure, roles, data, compliance, and downstream project work. |

Reusing an EPAM asset is not copy-paste. Creating a new Factory is not a heroic blank-page exercise. Both require the same discipline: name the input, output, owner, allowed tools, review gate, and reuse path.

![The two sourcing patterns for a Factory: found inside EPAM by reusing an existing accelerator, or created from scratch and adapted to the client — both needing the same discipline](diagrams/sourcing-patterns.svg)

---

## 2.3 Factory Network Diagram
![Specialized AI Factories connected by direct integrations and, where integration is blocked, human-reviewed artefact handoffs](assets/factory-supply-chain.png)
*Source: EPAM AI Run program team*

The dotted arrows matter. Not every Factory can talk to every other Factory. When direct integration is blocked, the handoff becomes a human-reviewed artefact.

---

## 2.4 Factory passport

Before you reuse or connect a Factory, give it a lightweight passport. EPAM publishes reusable AI bundles on its [AI Bundles platform](https://leap.epam.com/ai-bundles); many assets already live in CodeMie, ELITEA, DIAL, and other EPAM platforms.

| # | Field | Question |
|---|-------|----------|
| 1 | **Specialization** | What domain, technology, role, or knowledge area does this Factory cover? |
| 2 | **Owner** | Who owns the Factory: EPAM, client, joint team, or isolated owner? |
| 3 | **Location** | Where does it run: EPAM environment, client environment, local repo, approved toolchain? |
| 4 | **Inputs** | What artefacts, data, prompts, tickets, specs, or decisions does it consume? |
| 5 | **Outputs** | What reviewed artefact does it produce? |
| 6 | **Constraints** | What data, security, compliance, or tool restrictions apply? |
| 7 | **Interaction mode** | Direct integration, human handoff, artefact-only exchange, or fully isolated? |
| 8 | **Reuse status** | Found, adapted, created, experimental, or production-ready? |

![The Factory passport: eight fields to capture before reusing or connecting a Factory — Specialization, Owner, Location, Inputs, Outputs, Constraints, Interaction mode, and Reuse status](diagrams/factory-passport.svg)


---

## 🔍 Check your thinking — Block 2

1. Which existing EPAM asset would you check first for your current opportunity?
2. Which Factory in your project would need to be created from scratch because the customer's context is too specific?
3. Which handoff in your project should be artefact-only because direct data exchange is too risky?
