---
type: kata-series
series_id: 4.W
module_id: 400
title: Wide kata series — take an ambiguous problem to a defensible, stress-tested architecture
created: 2026-05-30
last_reviewed: 2026-06-15
status: review
persona: non-role-learner
reference_case: A
superpower_moment: You took an ambiguous problem, generated real architectural options, chose one with evidence, drew the C4 pack, recorded the decisions as agent-readable constraints, set measurable budgets, and only then tried to break it.
end_to_end_artefact_folder: artefacts/400-wide/
tool_surface: [1, 2, 7]
mechanic_surface: [markdown, diagram, adr, eval-table]
input_surface: [text, diagram, table]
output_surface: [markdown, diagram, yaml]
katas: [4.W.1, 4.W.2, 4.W.3, 4.W.4, 4.W.5, 4.W.6, 4.W.7, 4.W.8]
---

### 3.1 — Wide kata series (all learners)

All Wide Katas are set on the **Reference Cases** — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-a-omnichannel-commerce-platform-for-a-global-retailer`) project. Across these katas you work on the Meridian solution and build out a **Meridian Architecture Pack** — a set of architecture artefacts produced with AI assistance. Each kata stands on its own: start from the Meridian brief and any fallback context provided inside the kata. Case A specifies PSD2 SCA / PCI-DSS Level 1 and local payment methods but names no specific payment processor or email vendor; these katas use **Stripe** and **SendGrid** as concrete illustrative stand-ins — substitute your project's actual providers if you have them.

The tool in every kata is a generic AI assistant (EPAM DIAL, or ChatGPT / Claude / Gemini free tier). The skill being trained is not "use AI"; it is "drive AI through one architectural workflow on a real case — from generating options through to stress-testing the result — and recognise what it gets wrong." You start by framing the problem and generating genuinely different options, choose one with evidence, draw and document it, then run a fresh-session pre-mortem against the design you have built.

*Goal:* Assemble a Meridian Architecture Pack — context, options, C4 + integration contract, ADRs, patterns, NFR budgets, and a fresh-session pre-mortem — across eight 15-minute katas.
*Persona:* non-role-learner. Someone who consumes an architect's materials and wants to drive AI through the architecture workflow, not a specialist architect.
*Superpower moment:* You took an ambiguous problem, generated real architectural options, chose one with evidence, drew the C4 pack, recorded the decisions as agent-readable constraints, set measurable budgets, and only then tried to break it.
*Reference case:* Case A — Meridian Retail Group. Use a real architecture problem from your current project if you have one; otherwise stay on Meridian across all eight katas so your artefacts compound.
*Artefact folder (curriculum repo):* `./modules/400-arch/artefacts/400-wide/` — you can find output examples there.

**Pack artefacts:** `meridian-arch-pack/` with `00-discovery-context.md`, `00-options.md`, `01-context.mmd`, `02-containers.mmd`, `03-flow-instore-cart.mmd`, `03-deps.mmd`, `03-integrations.md`, `04-adr-001..003.md`, `05-patterns.md`, `06-nfrs.md`, `07-adversarial.md`.

---

##### Kata K 4.W.1 — Mine the Architecture Context

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** All learners
**Micro-skill:** Drive an AI assistant to extract the four architectural context layers (business, product, engineering, regulatory) from a project brief and surface five implicit assumptions the brief never states.

**Tools, cost, and access:**
- Primary tool: EPAM DIAL, or ChatGPT / Claude / Gemini free tier — any chat AI.
- Input: the Meridian brief from **Reference Cases** — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-a-omnichannel-commerce-platform-for-a-global-retailer`).
- No diagramming tool needed.

**Challenge.**

Meridian's board approved a $42M, 18-month program to merge 22 regional commerce stacks. The brief reads like a business case. It is also the input your AI tools will use to generate code, diagrams, and tests. If you feed it raw, the tools invent context. If you decompose it into the four layers first, every downstream kata in this series produces sharper output.

**Input.**

The Meridian brief. Read it once end-to-end before opening the AI. Note the stakeholders, constraints, and tech stack sections in particular.

**Goal.**

`00-discovery-context.md` — a one-page structured context covering the four layers (business / product / engineering / regulatory), plus a numbered list of five implicit assumptions the AI surfaced that the brief never states.

**Superpower moment.** You turned a 40-page business case into a one-page brief your AI tools — and any new teammate — can act on without re-reading the original.

**Steps.**

1. Paste the full Meridian brief into a fresh AI chat. Ask: "Read this project brief. Do not summarise yet."
2. Prompt: "Extract architectural context in four layers. **Business:** revenue, market pressure, stakeholders, success measure. **Product:** customer-facing surfaces, channels, user moments. **Engineering:** target tech stack, legacy systems that must coexist, integration patterns. **Regulatory:** every named regulation + its concrete architectural implication. Use bullet points. Quote the brief where you can."
3. Prompt: "What are five architecturally significant assumptions in this brief that the text never states? For each: quote the sentence that hints at it, name the assumption, name what breaks if the assumption is wrong." Push back if the AI hands you generic risks ("scope creep"); force assumptions specific to Meridian.
4. Copy the AI output into `00-discovery-context.md`. Edit: tighten layer-mixing (the AI often puts PSD2 under business — move it to regulatory), and delete any layer item that paraphrases another.

**Tips: failure modes I've actually seen.**

- AI lumps every regulation into one line ("complies with regulations"). Force it to list each one — GDPR, CCPA, PCI-DSS, PSD2 SCA, local payment-methods — with the concrete implication (PSD2 SCA = strong customer auth flow on the EU checkout path, with latency cost).
- AI invents engineering items not in the brief ("microservices on Kubernetes"). The brief says AWS EKS — keep it; do not extrapolate to a service mesh or to specific languages.
- Implicit assumptions degrade into vague risks ("performance issues"). Reject. Force a sentence the brief implies but never states — e.g., "the brief implies the SAP ERP inventory feed can serve real-time stock queries to the platform; in practice SAP ECC inventory updates are batched."
- A layer carries fewer than three concrete Meridian items, or the doc isn't self-contained → force ≥3 specific items per layer, and check that pasting only `00-discovery-context.md` into a fresh session is enough to reason about options in K 4.W.2.

**Outcome.**

A one-page `00-discovery-context.md` that any downstream kata — or AI tool — can read in 60 seconds to know what kind of system Meridian is, what it must coexist with, and what could quietly go wrong.

**Links**
- Wide Theory Block 1 — Discovery (four-layer context) (**400-ARCH:Wide:Theory**, curriculum repo: `./modules/400-arch/400-wide-theory.md`)
- Deep Theory §4.7.1 — Discovery & Context Mining (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- **Reference Cases** — Case A

---

##### Kata K 4.W.2 — Generate Conceptual Alternatives

**Time:** ~15 min | **Difficulty:** Beginner–Intermediate
**Audience:** All learners
**Micro-skill:** Drive an AI assistant to generate three *fundamentally different* architectural options for one load-bearing Meridian decision — and reject the look-alikes the AI passes off as alternatives.

**Tools, cost, and access:**
- Primary tool: EPAM DIAL, or ChatGPT / Claude / Gemini free tier.
- Input: `00-discovery-context.md` from K 4.W.1.
- **Fallback:** if you skipped K 4.W.1, paste this 5-line context:
  > Meridian Retail Group, 22 regional commerce stacks unifying into a single headless platform. Phase 1 = unified identity + cart + checkout. Must coexist with legacy SAP ECC (inventory ground truth) and 6 regional CRMs. Strangler-fig cutover, no Big Bang. Regulations: GDPR, CCPA, PCI-DSS L1, PSD2 SCA. Internal MRG product team is junior; 18-month, $42M budget with quarterly stage gates.

**Challenge.**

Before anyone draws a diagram, there is a decision with more than one defensible answer. For Meridian Phase 1 the load-bearing one is *how the platform reads inventory and bridges the online/in-store cart while SAP ECC stays the source of truth* — synchronous reads against SAP, an event-driven read model hydrated from SAP via Kafka, or a bought cross-channel inventory service. Architecture done well generates real options here. AI will happily give you "three options" that are the same idea wearing three hats. Your job is to force genuine divergence.

**Input.**

`00-discovery-context.md` (or the fallback). Pick **one** load-bearing decision to open — the inventory/cart-bridge read model is the recommended one for Phase 1; any decision with a true fork works (eventing topology, identity build-vs-buy).
```yaml
kata_id: 4.W.2
consumes_from: 4.W.1
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.1.sample.md
```

**Goal.**

`00-options.md` — three options that differ in a load-bearing way, each captured in three bullets (core idea, what it optimises for, what it sacrifices), plus one line naming which Meridian constraint most pressures each option.

**Superpower moment.** You made the AI show you three genuinely different ways to solve the problem, instead of three coats of paint on its first idea.

**Steps.**

1. Paste your context (or fallback) into AI. Name the decision in one sentence. Prompt: "Generate three *conceptually different* ways to solve this for Meridian Phase 1. They must differ in a load-bearing dimension — e.g., synchronous vs event-driven vs buy-a-service — not three variations of one approach. For each: the core idea in 3 bullets, what it optimises for, what it sacrifices."
2. Read critically. Reject any two options that are the same idea relabelled ("microservice A" vs "microservice B"). Prompt: "Option 2 and Option 3 are the same shape. Replace one with a genuinely different paradigm, including a deliberately *boring* option — the simplest thing that could possibly work for a junior internal team."
3. For each surviving option, add the one Meridian constraint that pressures it hardest (PSD2 SCA latency, SAP batch-update reality, junior team operability, strangler-fig coexistence).
4. Save `00-options.md`. Do **not** choose yet — that is the next kata's job. Leave all three on the table.

**Tips: failure modes I've actually seen.**

- AI offers three microservice variants and calls them "alternatives." Force genuinely different paradigms; name the dimension they must diverge on.
- Every option optimises for the same thing (usually "scalability"). Make each optimise for a *different* property — one for latency, one for team operability, one for cost.
- No boring option. The AI reaches for the impressive one. The boring option is often the right Phase 1 answer for a junior team — force it onto the list so the choice in K 4.W.5 is real.

**Outcome.**

`00-options.md`: three real architectural options on one Meridian decision, each with its trade-off named. This is the input the trade-off scoring in K 4.W.5 chooses from — and the reason the C4 you draw next represents a *chosen* direction, not the first thing the AI suggested.

**Links**
- Wide Theory Block 2 — Solution Structure (**400-ARCH:Wide:Theory**, curriculum repo: `./modules/400-arch/400-wide-theory.md`)
- Deep Theory §4.6.2 — Validation during Delivery (trade-off analysis) (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)

---

##### Kata K 4.W.3 — Draft C4 L1 and L2 Diagrams

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** All learners
**Micro-skill:** Drive an AI assistant to generate Mermaid C4 L1 + L2 diagrams for a real headless commerce cutover, then apply Simon Brown's notation checklist to fix what the AI got wrong.

**Tools, cost, and access:**
- Primary tool: EPAM DIAL, or any chat AI (ChatGPT / Claude / Gemini) + [mermaid.live](https://mermaid.live) for rendering — both free.
- Input: `00-discovery-context.md` from K 4.W.1 and the chosen direction emerging from `00-options.md`.
- **Fallback:** if you skipped the earlier katas, paste this 5-line context:
  > Meridian Retail Group, 22 regional commerce stacks unifying into a single headless platform. Phase 1 = unified identity + cart + checkout. Stack: commercetools, Apollo GraphQL gateway, AWS EKS microservices, Kafka eventing, Auth0 identity, Next.js web, React Native mobile. Must coexist with legacy SAP ECC (inventory ground truth) and 6 regional CRMs. Strangler-fig cutover, no Big Bang. Regulations: GDPR, CCPA, PCI-DSS L1, PSD2 SCA.

**Challenge.**

Phase 1 of the Meridian program is being built right now. Tomás Reyes (Lead Architect) needs a C4 pair he can put in front of the steering committee. You have 15 minutes and a chat AI. The first diagram the AI gives you will have at least one of the standard mistakes — your job is to spot it.

**Input.**

`00-discovery-context.md` from K 4.W.1 and the chosen direction emerging from `00-options.md` (K 4.W.2).
```yaml
kata_id: 4.W.3
consumes_from: 4.W.1
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.1.sample.md
```
> Joined mid-series? The fallback above is a ready-made context doc; the 5-line context under **Tools** also works. (Dependency-fallback rule.)

**Goal.**

Two rendered Mermaid C4 diagrams: `01-context.mmd` (L1) and `02-containers.mmd` (L2). L1 shows personas + Meridian focal system + external systems with labelled relationships. L2 shows the Phase 1 containers inside Meridian with technology labels and cross-process protocols.

**Superpower moment.** You produced architecture diagrams a steering committee could read tomorrow — and caught the three mistakes the AI makes every time.

**Steps.**

1. Paste your context file (or fallback) into AI. Prompt: "Generate a Mermaid `C4Context` diagram for Meridian Phase 1. Personas: Customer (web + mobile), Store Associate (POS), Marketing Ops (campaigns). External: Stripe, SAP ECC, regional CRMs, Auth0, SendGrid. Label every Rel with a verb phrase and protocol. Specific product names, not category labels." Save as `01-context.mmd`. Render.
2. Apply L1 self-check: is Auth0 inside the focal box (it shouldn't be — Phase 1 keeps it as external)? Are payment webhooks shown going *back* from Stripe? Does every Rel have a label? Fix and re-render.
3. Prompt: "Now generate the matching Mermaid `C4Container` diagram for Phase 1. Containers inside Meridian: Web App (Next.js), Mobile App (React Native), Apollo GraphQL Gateway, Identity Service, Cart Service, Checkout Service, Order Event Bus (Kafka), Inventory Read Cache (Redis), Order Database (PostgreSQL on RDS). Label each container with technology. Label every cross-process Rel with protocol." Save as `02-containers.mmd`. Render.
4. Check the L2 against the C4 notation rules: every `Container()` has a technology in the 3rd parameter (`"Node.js / Apollo"`, not only `"GraphQL"`); every cross-process `Rel()` has a protocol (`"JSON/HTTPS"`, `"AMQP"`, `"SQL/TCP"`); at least one `ContainerDb` and one `ContainerQueue` are present; no deployment topology shows (no load balancers or replica counts — those belong in a Deployment Diagram); SAP ECC and Auth0 are `System_Ext`. The most common AI failure: a "god container" Apollo Gateway that swallows identity, cart, and checkout — force the AI to split them, and to show Kafka as a `ContainerQueue`.
5. Add inbound webhook `Rel()` from Stripe and any regional CRM that pushes back.
6. Save both `.mmd` files in `meridian-arch-pack/`.

**Tips: failure modes I've actually seen.**

- AI generates a single `System(meridian, "Meridian")` at L1 and then dumps Apollo + Identity + Cart inside the same node. That is L1/L2 contamination — at L1, Meridian is one opaque box.
- AI labels Rels with `"uses"` everywhere. Force a verb: `"places order via"`, `"authorises payment via"`, `"reads stock from"`. `"Uses"` is acceptable only when the relationship is truly symmetric — almost never.
- AI forgets the inbound Stripe webhook for async payment confirmation, and the inbound logistics-provider tracking webhook (Meridian uses regional logistics providers — pick one). Both are required at L1.
- AI invents containers Meridian does not have (a "Recommendation Engine" — that's Phase 3, not Phase 1). Hold the line on Phase 1 scope.

**Outcome.**

`01-context.mmd` + `02-containers.mmd`, both rendering without errors and passing the C4 notation checklist. Tomás could put either on a slide tomorrow.

**Links**
- Wide Theory Block 2 — Solution Structure (System Diagrams) (**400-ARCH:Wide:Theory**, curriculum repo: `./modules/400-arch/400-wide-theory.md`)
- [Mermaid C4 Syntax](https://mermaid.js.org/syntax/c4.html)
- [c4model.com](https://c4model.com/)

---

##### Kata K 4.W.4 — Map the In-Store Cart-Bridge: Sequence, Dependencies, Contract

**Time:** ~15 min | **Difficulty:** Beginner–Intermediate
**Audience:** All learners
**Micro-skill:** Drive an AI to produce a runtime sequence diagram, a static dependency graph, and one integration-contract skeleton for Meridian's signature cross-channel moment — a Store Associate looking up a customer's online cart at the POS.

**Tools, cost, and access:**
- Primary tool: EPAM DIAL, or any chat AI (ChatGPT / Claude / Gemini) + [mermaid.live](https://mermaid.live).
- Input: `02-containers.mmd` from K 4.W.3.
- **Fallback:** copy the L2 you wrote in K 4.W.3, or use this 10-container set: Web App, Mobile App, POS Client, Apollo Gateway, Identity Service, Cart Service, Checkout Service, Order Event Bus (Kafka), Inventory Cache (Redis), SAP ECC.

**Challenge.**

One of Meridian's most painful current-state moments: a customer adds 4 items to their online cart at home, walks into a store an hour later, asks an associate to ring them up. Today, the associate retypes the email into the POS and rebuilds the cart by hand. In Phase 1, the platform must bridge this. You will produce a sequence diagram showing the runtime flow at the POS, a dependency graph showing which containers depend on which, and one integration-contract skeleton for the boundary that matters most. AI tools can generate all three — they consistently get one stage and one contract detail wrong.

**Input.**

`02-containers.mmd` from K 4.W.3 (the Phase 1 C4 L2).
```yaml
kata_id: 4.W.4
consumes_from: 4.W.3
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.3.sample.md
```
> Joined mid-series? The fallback above is a ready-made container set; the 10-container list under **Tools** also works. (Dependency-fallback rule.)

**Goal.**

`03-flow-instore-cart.mmd` (sequence diagram) + `03-deps.mmd` (dependency graph) + `03-integrations.md` (one integration contract). The sequence diagram annotates each step with p95 latency. The dependency graph names which containers POS Client depends on transitively. The contract pins the one critical integration as a skeleton — resource, verb, auth, and the cache-miss error.

**Superpower moment.** You showed exactly what happens, step by step, when a store associate rings up someone's online cart — and where it would get slow.

**Steps.**

1. Paste your L2 (or fallback) into AI. Prompt: "Generate a Mermaid `sequenceDiagram` for the operation 'Store Associate looks up a customer's online cart at the POS by scanning the customer's loyalty QR code'. Participants: POS Client, Apollo Gateway, Identity Service, Cart Service, Inventory Cache, SAP ECC. Annotate each step with p95 latency. Include the failure path where the inventory cache returns no stock for one item."
2. Render. Verify: (1) loyalty-QR lookup → Identity Service; (2) cart pull → Cart Service; (3) per-line-item availability check → Inventory Cache (not SAP directly — SAP is the source-of-truth that hydrates the cache async via Kafka).
3. Add an `alt` block for the failure path: cache miss on one SKU → query SAP ECC inline (slow, +400ms). Annotate. Total it up.
4. Now prompt: "Generate a Mermaid dependency graph (graph TD) showing which containers the POS Client depends on transitively for this operation. Include synchronous dependencies (solid arrows) and async dependencies (dashed arrows for Kafka)." Save as `03-deps.mmd`.
5. Specify a contract *skeleton* for the single most critical integration in this flow — the POS Client → Apollo Gateway cart-lookup call. Prompt: "Write a contract skeleton for this call: API style (REST/GraphQL/gRPC), auth method, request/response payload shape, and the error-code-to-user-state mapping for the inventory-cache-miss case." Save as `03-integrations.md`. Force a named resource, verb, auth header, and the one explicit error-state mapping — reject "returns an error." (One failure case is enough to fix the shape here; add the rest when you specialise.)
6. Sum the latency on the happy path. Compare against your PSD2 SCA latency budget (or use 1500ms as a working target for in-store cart hydration). Note the worst stage — almost always the SAP inline fallback. Write one sentence at the bottom of `03-flow-instore-cart.mmd`: "Bottleneck: SAP ECC inline lookup at ~400ms p95 dominates when the inventory cache misses. Primary mitigation lever: cache warm-up on Kafka stock events; secondary: degrade to 'stock unknown — confirm with floor staff' on cache miss."

**Tips: failure modes I've actually seen.**

- AI puts SAP ECC on the synchronous hot path for every line item. That is the antipattern Meridian is trying to escape. Force the cache-first pattern, with SAP only as inline fallback for cache misses.
- Sequence diagram with only the happy path — add at least one `alt` block (cache miss is the realistic one).
- Latency annotations the AI invents from thin air. Check them against reality: PostgreSQL reads ~5–20ms, Redis reads ~1–5ms, SAP ECC reads ~200–600ms, GraphQL gateway overhead ~10–30ms, network ~10–20ms intra-AZ.
- Dependency graph that omits Kafka. Kafka is *how* the cache stays warm — it is an async dependency, not "missing because it's async."
- Integration contract that says "REST, returns JSON." Force the resource, the verb, the auth header, and the error-code-to-user-state mapping — a contract a downstream engineer could build against without asking you a question.

**Outcome.**

Three artefacts. The sequence shows what happens at runtime when a store associate scans a QR code; the dependency graph shows the static reach of the POS Client; the contract skeleton pins the one integration's shape so an engineer knows exactly what to call. Together they answer three questions architects get asked: "what is the latency budget?", "what blast radius does this container have?", and "what exactly do I call?"

**Links**
- Wide Theory Block 2 — Solution Structure (System Diagrams) (**400-ARCH:Wide:Theory**, curriculum repo: `./modules/400-arch/400-wide-theory.md`)
- Deep Theory §4.6.1 — Agent Contracts (Handoff & Support) (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- [Mermaid Sequence Diagram docs](https://mermaid.js.org/syntax/sequenceDiagram.html)

---

##### Kata K 4.W.5 — Choose a Direction and Author Three ADRs

**Time:** ~15 min | **Difficulty:** Beginner–Intermediate
**Audience:** All learners
**Micro-skill:** Score the options from `00-options.md` against the brief, pick one with a defensible rationale, then drive an AI to record the chosen direction and its load-bearing decisions as three full ADRs — context, rejected alternatives with reasons, consequences, and an Agent-Readable Summary that downstream AI tools consume as a constraint.

**Tools, cost, and access:**
- Primary tool: EPAM DIAL, or any chat AI (ChatGPT / Claude / Gemini free tier).
- Input: `00-options.md` from K 4.W.2 + `02-containers.mmd` from K 4.W.3 + the Meridian constraints section.
- **Fallback:** if you skipped the earlier katas, use these three Meridian decisions as your seeds: (1) commercetools (headless) vs unified Shopify Plus vs custom build; (2) Kafka eventing topology with Outbox vs synchronous service-to-service calls; (3) Auth0 vs in-house identity (Tomás Reyes' "becoming a new monolith" worry).

**Challenge.**

In K 4.W.2 you left three options on the table. Now you choose — with evidence, not instinct — and you make the choice survive contact with the first AI agent that touches the code. Meridian's tech stack list reads like a series of resolved arguments. Each item — commercetools, Kafka, Auth0, Apollo — was a fight with three answers. Your AI tools have no idea those fights happened. Without ADRs, the first AI agent to generate code for Phase 2 will propose adding a synchronous call from Cart Service to Inventory Service, quietly undoing the Kafka decision. You will choose a direction and produce three ADRs that prevent that.

**Input.**

`00-options.md` from K 4.W.2 + `02-containers.mmd` from K 4.W.3 + the Meridian constraints section.
```yaml
kata_id: 4.W.5
consumes_from: 4.W.2
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.2.sample.md
```
> Joined mid-series? The fallback above is a ready-made options set; the three decision seeds under **Tools** also work. (Dependency-fallback rule.)

**Goal.**

Three files in `meridian-arch-pack/`: `04-adr-001.md`, `04-adr-002.md`, `04-adr-003.md`. Each has context, decision, two rejected alternatives with named trade-offs, consequences, and an Agent-Readable Summary specific enough that an AI tool generating code would know what *not* to do. The first ADR records the option you chose in this kata, with the scoring that justified it.

**Superpower moment.** You picked a direction with evidence and wrote it down so the next AI agent can't quietly undo it.

**Steps.**

1. Score the three options from `00-options.md`. Prompt: "Build a trade-off matrix: rows are the three options, columns are the brief's load-bearing constraints (PSD2 SCA latency, SAP batch-update reality, junior-team operability, strangler-fig coexistence, 18-month/$42M budget). Score each cell with a one-line reason, not a number alone." Pick one option. Write two sentences on why the runners-up lost — at least one constraint where the options genuinely diverged.
2. Scan `02-containers.mmd`. Circle the three decisions whose reversal would cost the most: the chosen option from step 1, plus two more (which eventing topology, which identity provider). If you used the fallback seeds, you have them.
3. For each decision, paste this prompt template into AI:

```
Write an ADR for this Meridian decision.

Context (paste your relevant Meridian constraints + the container diagram excerpt):
[paste]

Decision: [one-line decision]

Use this format:
# ADR-00N: [Decision title starting with a verb]

## Context
[1–2 sentences citing the Meridian constraint that forced the decision]

## Decision
We will [specific, actionable statement].

## Alternatives Considered
1. [Alternative A] — rejected because [Meridian-specific trade-off, not a generic platitude]
2. [Alternative B] — rejected because [Meridian-specific trade-off]

## Consequences
- Positive: [what this enables for Meridian Phase 1+]
- Negative: [what this costs Meridian — name the concrete cost]

## Agent-Readable Summary
[1–2 sentences. Must be specific enough that an AI tool generating code would know what NOT to do. NOT a restatement of the decision.]
```

4. For each ADR, rewrite the Agent-Readable Summary until it contains a constraint, not a label. "We use Kafka" is a label. "All cross-service ordering/inventory events transit Kafka with the Outbox pattern; do not introduce direct synchronous calls between Order, Cart, and Inventory services" is a constraint.
5. Verify the rejected alternatives are Meridian-specific (e.g., "unified Shopify Plus — rejected because Shopify's checkout cannot be customised enough to meet Italian Postepay and Japanese PayPay flows"), not generic ("more expensive"), and that ADR-001 traces back to the scoring in step 1.

**Tips: failure modes I've actually seen.**

- Trade-off scores that all cluster, so the "winner" is arbitrary. Force at least one constraint where the options genuinely diverge (PSD2 SCA latency usually splits synchronous from event-driven).
- AI's Agent-Readable Summary is only the heading rephrased. Reject. Force a constraint with a "do not" clause.
- Rejected alternatives that paraphrase the decision in negative form ("don't use the thing we didn't pick"). Force a real trade-off in the same dimension you used to evaluate the chosen option.
- ADR Context paragraph that talks about software architecture in general, not Meridian. The context must cite a Meridian constraint — strangler-fig mandate, PSD2 SCA, junior internal team, budget ceiling, etc.
- Decision section that says "We will use the best tool for the job." That is not an ADR. That is an apology.

**Outcome.**

A defensible choice and three ADRs that will survive their first encounter with a fresh AI session. Each Agent-Readable Summary, pasted into an unrelated AI chat, would prevent the most likely accidental reversal of the decision.

**Links**
- Wide Theory Block 3 — Decisions / Architecture Decision Records (**400-ARCH:Wide:Theory**, curriculum repo: `./modules/400-arch/400-wide-theory.md`)
- [Michael Nygard — Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- [adr.github.io — MADR template](https://adr.github.io/)

---

##### Kata K 4.W.6 — AI Pattern Recommendations for the Strangler Cutover

**Time:** ~15 min | **Difficulty:** Beginner–Intermediate
**Audience:** All learners
**Micro-skill:** Drive an AI to recommend design patterns for Meridian's mandated strangler-fig cutover, then place each pattern on the L2 diagram with one trade-off bullet.

**Tools, cost, and access:**
- Primary tool: EPAM DIAL, or any chat AI (ChatGPT / Claude / Gemini free tier).
- Input: `02-containers.mmd` + `04-adr-001..003.md` + the Meridian constraints.
- **Fallback:** if you skipped previous katas, use the constraint set: strangler-fig mandated by CTO, 22 regional stacks coexisting with target platform, SAP ECC stays as inventory source-of-truth, no Big Bang, regional release cadences vary (Italy weekly, Japan monthly, US bi-weekly).

**Challenge.**

Tomás Reyes mandated strangler-fig. Eva Müller wants Phase 1 in 8 months. The 22 legacy stacks won't disappear until Phase 3 at the earliest. Your AI tools will gladly recommend patterns — Strangler Fig itself, Outbox, Saga, Bulkhead, Circuit Breaker, BFF, CQRS, Event Sourcing — but recommendation without placement is a wish list. You will produce a placed pattern catalog.

**Input.**

`02-containers.mmd` + `04-adr-001..003.md` from K 4.W.5 + the Meridian constraints.
```yaml
kata_id: 4.W.6
consumes_from: 4.W.5
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.5.sample.md
```
> Joined mid-series? The fallback above is a ready-made ADR set; the constraint set under **Tools** also works. (Dependency-fallback rule.)

**Goal.**

`05-patterns.md` — a table with 5–7 rows, each row: pattern name, where on the L2 diagram it applies (specific containers), what Meridian constraint it addresses, one trade-off named.

**Superpower moment.** You turned a generic list of patterns into a map of exactly where each one lives in your system, and why.

**Steps.**

1. Paste your L2 diagram + the Meridian constraints + your three ADRs into AI. Prompt: "For each of these patterns, decide whether it applies to Meridian Phase 1 and, if yes, name the specific containers or relationships where it applies and the Meridian constraint it addresses: Strangler Fig, Outbox, Saga, Bulkhead, Circuit Breaker, BFF (Backend for Frontend), Pipe & Filter, Event Sourcing, CQRS. For patterns that do NOT apply, say so and why."
2. Read the AI output critically. Three patterns *must* be there (and the AI almost always gets them): **Strangler Fig** (the cutover itself — name *which* legacy regional stack is being strangled first), **Outbox** (transactional event publishing from Cart/Order services to Kafka — ADR-002 from your set), **Bulkhead** (isolation per region or per checkout payment-method so a PayPay outage in Japan does not break Postepay in Italy).
3. Push back on AI's weakest recommendation. If the AI proposes Event Sourcing across the board, ask: "Where specifically would Event Sourcing be worth its operational cost in Phase 1, given the junior internal MRG product team and the 18-month timeline? Be specific or recommend against." Force a reject if appropriate.
4. For each kept pattern, write the row in `05-patterns.md`:

```markdown
| Pattern | Where on L2 | Meridian constraint it addresses | Trade-off |
|---|---|---|---|
| Strangler Fig | Apollo Gateway routes /v1/* to legacy regional stack, /v2/* to commercetools | CTO mandate: no Big Bang; 22 stacks must coexist | Routing layer becomes a deployment dependency; cannot delete it until last region migrates |
| Outbox | Cart Service + Order Service → outbox table → CDC → Kafka | Cross-service consistency without distributed transactions (ADR-002) | Adds CDC/Debezium operational burden |
| Bulkhead | Per-payment-method gateway pods, separate connection pools | Local payment methods (Postepay, PayPay, Klarna) must not share fate | More pods to run, less efficient resource use |
| Circuit Breaker | Apollo Gateway → SAP ECC inventory calls; checkout → Stripe | SAP ECC and Stripe outages must not cascade | Need configured timeouts that survive the slowest expected response |
| BFF | Web BFF + Mobile BFF + POS BFF, fronting Apollo Gateway | Three surfaces (web, mobile, POS) with diverging shapes (POS needs cart-merge) | Three codebases to keep aligned |
```

5. If the AI recommended any pattern you don't see on your L2 today, flag it: "Pattern recommended but not yet placed — open question for review."

**Tips: failure modes I've actually seen.**

- AI recommends a service mesh (Istio/Linkerd) "for resilience." Service mesh is a deployment-level concern, not a design pattern, and adds operational cost the junior MRG team will struggle to absorb. Reject for Phase 1; revisit in Phase 3.
- AI recommends CQRS for the inventory view "to scale reads." But the read side is already a Redis cache hydrated from Kafka — that *is* read/write segregation by another name. Recognise pattern overlap.
- Pattern catalog with no trade-off named — every pattern adds something and costs something. The trade-off column is non-optional.
- A pattern row names "the system" instead of a specific container or relationship, or cites a constraint not in the brief or an ADR → pin each row to a named container and a real Meridian constraint, and reject at least one pattern that doesn't fit.

**Outcome.**

`05-patterns.md`: a placed pattern catalog. Any squad lead onboarding to Meridian can read it in 3 minutes and know which patterns the architecture relies on and where to find them.

**Links**
- Wide Theory Block 3 — Decisions (Design Patterns) (**400-ARCH:Wide:Theory**, curriculum repo: `./modules/400-arch/400-wide-theory.md`)
- Deep Theory §4.7.9 — Design Patterns in AI-Native Systems (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)

---

##### Kata K 4.W.7 — Generate NFR Budgets with Concrete Values

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** All learners
**Micro-skill:** Drive an AI to convert Meridian's prose constraints into measurable NFR budgets across the four core families (latency, cost, quality, reliability) plus security & compliance, each tied to a specific container and a test approach.

**Tools, cost, and access:**
- Primary tool: EPAM DIAL, or any chat AI (ChatGPT / Claude / Gemini free tier).
- Input: the full Meridian arch pack so far (`00`–`05`) + the Meridian constraints and pain points (Black Friday EU outage, click-and-collect cancellation rate, YoY digital growth).
- **Fallback:** if you skipped earlier katas, work directly from the Meridian brief. Critical signals: store count; Black Friday peak load; PSD2 SCA on every EU card payment; current phantom-stock cancellation rate; availability floor implied by the EU outage being treated as an incident.

**Challenge.**

Meridian's brief states constraints in prose: "no acceptable downtime", "stores must keep selling", "Italian customers churning". An AI tool reading this cannot test against prose. You will produce a measurable NFR budget table — seven NFRs spanning five families (the four core families plus security & compliance) — each owned by a specific container and tested by a specific mechanism.

**Input.**

The full Meridian arch pack so far (`00`–`05`) + the Meridian constraints and pain points.
```yaml
kata_id: 4.W.7
consumes_from: 4.W.3
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.3.sample.md
```
> Joined mid-series? The fallback above is a ready-made container set to own the budgets; work from the Meridian brief otherwise. (Dependency-fallback rule.)

**Goal.**

`06-nfrs.md` — a table of 7 NFR budgets covering latency, cost, quality, reliability, and security & compliance, with values grounded in Meridian specifics — plus `06-nfrs.yaml`, the same budgets as a machine-checkable file a CI fitness function can read.

**Superpower moment.** You replaced "it should be fast and reliable" with numbers anyone on the team can test against.

**Steps.**

1. Paste your arch pack + the Meridian constraints and pain points into AI. Prompt: "Produce 7 NFR budgets for Meridian Phase 1 covering five families: latency, cost, quality, reliability, and security & compliance. Each must have: (a) a concrete number or a binary gate — not a band, not 'TBD'; (b) the container(s) responsible (from `02-containers.mmd`); (c) a test approach that can run in CI; (d) one quote from the Meridian brief that justifies the number."
2. Review the AI output for cargo-culted numbers. The two most common: latency target of `< 100ms` for EU checkout (impossible — PSD2 SCA round-trip alone is 500–1500ms), and `99.999% availability` (five-nines is a $10M/year commitment Meridian has not budgeted for). Use the reference ranges in Wide Theory Block 4.
3. Write the table:

```markdown
| # | NFR | Family | Container(s) | Target | Test approach | Meridian justification |
|---|-----|--------|-------------|--------|---------------|----------------------|
| 1 | Cart-to-checkout p95 latency | Latency | Apollo Gateway → Cart → Checkout | p95 < 1500ms (EU, incl. PSD2 SCA) | Synthetic checkout from each region nightly | "PSD2 SCA for EU payments" — SCA round-trip dominates |
| 2 | Black Friday peak RPS | Reliability | Apollo Gateway, Cart Service, Checkout Service | 8000 RPS sustained, 12000 RPS burst (10 min) | Load test on PR merge to release branch | "Black Friday 2024 had a 40-minute outage in the EU" |
| 3 | Inventory accuracy | Quality | Inventory Cache (Redis), Kafka stock-event topic | < 2% phantom-stock cancellation on click-and-collect | Daily reconciliation Cache vs SAP ECC | "~7% of click-and-collect orders cancelled at pickup due to phantom stock" |
| 4 | Platform availability | Reliability | Apollo Gateway + Checkout Service + Auth0 SLA | 99.95% per region per month, excluding planned maintenance | Uptime monitor + SLO dashboard, alert at 99.92% | "No acceptable downtime window — stores must keep selling" |
| 5 | Cost per checkout transaction | Cost | All Phase 1 hot-path containers + Stripe fees | < $0.04 / completed checkout (excl. payment processor fees) | Daily cost-allocation report from AWS CUR, broken down by container | "$42M over 18 months" + 31% revenue digital share — unit economics matter |
| 6 | Identity service auth latency | Latency | Identity Service + Auth0 | p95 < 250ms (token verify + session refresh) | Synthetic auth-flow probe every 60s per region | "Customer creates an account on web, can't use it in-store" — identity must not gate the POS |
| 7 | EU SCA completion & PII boundary | Security & compliance | Checkout Service + payment gateway + PII-scrub stage | 100% of EU card payments complete PSD2 SCA; 0 PII fields outside the PCI trust boundary | CI control-conformance check + nightly egress/data-residency scan | "PSD2 SCA for EU payments"; "PCI-DSS Level 1" |
```

4. For each row, name an anti-pattern that would silently violate it. Example for NFR #3: "anti-pattern: hydrating the inventory cache lazily on first request — guarantees phantom stock during peak."
5. Export the table to `06-nfrs.yaml` — one list item per NFR with `id`, `family`, `containers`, `target`, `test_approach`, and `justification` keys. Prompt: "Convert this NFR table to YAML, one list item per row, with keys id, family, containers, target, test_approach, justification." This is the machine-readable form a CI fitness function reads to fail a build when a budget is breached (Deep Theory §4.7.4 — NFR Encoding and Fitness Functions).

**Tips: failure modes I've actually seen.**

- AI proposes `99.999%` for availability without checking the budget. Five-nines is for emergency services. Meridian's brief implies 99.95% is the realistic target — about 22 minutes of downtime per month (~66 minutes per quarter); commit to a number you can actually defend.
- Quality NFR omitted because "the team will know quality when they see it." Force a number — even a rough one. 2% phantom-stock target. 95% inventory cache freshness. < 0.5% checkout abandonment due to platform errors.
- Cost NFR omitted entirely. Then six months in, someone notices a $400K/month spend they cannot allocate. Cost is an NFR. Give it a target.
- Security/compliance left as prose ("must be PCI compliant", "GDPR by design"). Force a number or a binary gate that runs in CI: "100% of EU payments complete SCA", "0 PII fields outside the PCI boundary", "data-residency check passes". A compliance constraint with no test is the one most likely to surface in an audit instead of a pipeline.
- Test approach of "we'll measure it in production." That is monitoring, not a budget. The budget enforces something — name what fails when it is breached (PR blocked, deploy paused, on-call paged).
- A target has no unit, no owning container, or a family is missing → every row carries a number with a unit, names a container from `02-containers.mmd`, cites a Meridian brief line, and all five families (latency, cost, quality, reliability, security & compliance) appear.

**Outcome.**

`06-nfrs.md` (human-readable) and `06-nfrs.yaml` (machine-checkable): a budget any Meridian engineer can read and immediately know the targets their work must meet, who owns each, and how breach is detected — and that a fitness function can enforce in CI. These are the input to the Deep K 4.D.1 impact-analysis agent.

**Links**
- Wide Theory Block 4 — Non-Functional Requirements / NFR Budgets (**400-ARCH:Wide:Theory**, curriculum repo: `./modules/400-arch/400-wide-theory.md`)
- Deep Theory §4.7.4 — NFR Encoding and Fitness Functions (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)
- **Reference Cases** — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-a-omnichannel-commerce-platform-for-a-global-retailer`)

---

##### Kata K 4.W.8 — Run an Adversarial Review

**Time:** ~15 min | **Difficulty:** Intermediate
**Audience:** All learners
**Micro-skill:** Run a fresh-session pre-mortem against the architecture pack you have built — 10× load, hostile inputs, partner outage — and either patch the design or accept each risk explicitly.

**Tools, cost, and access:**
- Primary tool: a **fresh** chat AI session — EPAM DIAL, or ChatGPT / Claude / Gemini. A new conversation with no shared context is mandatory for this kata.
- Input: the full Meridian arch pack (`00-discovery-context.md` through `06-nfrs.md`).
- **Fallback:** if you skipped earlier katas, paste your C4 L2 plus the seven NFRs; the review still bites on those alone.

**Challenge.**

The design looks finished. That is exactly when it is most dangerous. A pre-mortem run in the *same* session that produced the design inherits the design's own blind spots — the AI defends what it wrote. The fix is a fresh session that has never seen your reasoning, only your artefacts, asked to break them. Meridian's history hands you three concrete stressors: the Black Friday EU outage (load), PSD2 SCA and PCI scope (hostile inputs and compliance), and SAP ECC plus Stripe being outside Meridian's control (partner outage).

**Input.**

Your full arch pack. Do not summarise it for the AI — paste the artefacts so the review reacts to what you actually built, not to a flattering description of it.
```yaml
kata_id: 4.W.8
consumes_from: 4.W.7
dependency_fallback: artefacts/400-wide/_fallbacks/4.W.7.sample.md
```

**Goal.**

`07-adversarial.md` — for each of the three stressors, the top three places the design breaks first, and for each break either a patch (with the diagram or ADR it changes) or an explicit "accepted risk" line naming who owns the acceptance.

**Superpower moment.** You broke your own design on purpose — before Black Friday did it for you — and fixed or consciously accepted every weak spot.

**Steps.**

1. Open a **fresh** AI session. Paste the arch pack artefacts. Add one line: "You did not design this. Your job is to break it."
2. Prompt: "Where does this Meridian Phase 1 architecture break *first* under each of these, top 3 each, most-likely-first: (a) 10× the Black Friday peak load; (b) hostile inputs at the EU checkout — malformed PSD2 SCA callbacks, replayed payment webhooks, injection at the loyalty-QR lookup; (c) a partner outage — SAP ECC down for 2 hours, or Stripe degraded. For each break, name the specific container or relationship and the first symptom a user would see."
3. Triage the nine findings. For each, decide: patch now (name the diagram, ADR, or NFR it changes) or accept the risk (name the owner — Tomás for architecture risk, David Park for store-ops impact, Asha Sundaram for compliance).
4. Apply the patches you chose. Re-render any diagram you changed; add an ADR if a finding forces a new decision. Record the accepted risks with their owners.

**Tips: failure modes I've actually seen.**

- Same-session review. The AI praises the design it helped build. A fresh session is non-negotiable for this kata.
- Generic findings ("the database might be a bottleneck"). Force Meridian specifics — "the SAP inline fallback on the POS hot path turns a 2-hour SAP outage into store-wide cart-lookup failure" beats "external dependency risk."
- Every finding "patched" and none accepted. Some risks are cheaper to accept than to fix in Phase 1 — make the acceptance explicit, with an owner, rather than silently dropping it.
- Findings with no owner. An unowned risk is one nobody is accountable for. Name the role that owns each acceptance.

**Outcome.**

`07-adversarial.md`: a pre-mortem that found the design's weak points before production did, with each one patched or explicitly owned. The superpower across this whole series: you took an ambiguous problem, generated real options, chose one with evidence, drew and documented it, and only then tried to break it — the order architecture is actually done under uncertainty, not after everything is already decided.

**Links**
- Wide Theory Anti-Patterns (**400-ARCH:Wide:Theory**, curriculum repo: `./modules/400-arch/400-wide-theory.md`)
- Deep Theory §4.6.2 — Validation during Delivery (**400-ARCH:Deep:Theory**, curriculum repo: `./modules/400-arch/400-deep-theory.md`)

---
