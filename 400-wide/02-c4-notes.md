---
kata: K 4.W.3
title: Meridian Phase 1 — C4 L1 + L2 (notes, checklist, assumptions)
running_case: Case A — Meridian Retail Group
consumes: 00-discovery-context.md (K 4.W.1), 01-options.md (K 4.W.2)
files: 01-context.mmd (L1), 02-containers.mmd (L2)
mode: write (drafted by the tutor, owner = Dmitry)
status: draft — review pending
---

# K 4.W.3 — C4 L1 and L2: notes

Diagrams: `01-context.mmd` and `02-containers.mmd` (Mermaid C4, render at mermaid.live).
Everything not in Case A (`modules/001-reference-cases.md`) or the kata's prompt text is marked **[assumption]**.

## Kata checklist (step 2 and step 4)

| Check | L1 | L2 |
|---|---|---|
| Auth0 is `System_Ext`, not inside the Meridian box | yes | yes |
| SAP ECC is `System_Ext` | yes | yes |
| Meridian is one opaque box at L1 (no Apollo / Cart inside) | yes | n/a |
| Every `Rel` has a verb phrase, no bare "uses" | yes | yes |
| Stripe async confirmation shown going back into Meridian | yes | yes (to Checkout) |
| Logistics tracking webhook shown inbound | yes | n/a (not a Phase 1 container, see below) |
| Regional CRM push-back shown inbound | yes | yes (to Identity) |
| Every `Container` has a technology (3rd parameter) | n/a | yes |
| Every cross-process `Rel` has a protocol | n/a | yes, except SAP sync (see A2) |
| At least one `ContainerDb` and one `ContainerQueue` | n/a | yes (Order DB, Kafka) |
| No deployment topology (no LB, no replica counts) | n/a | yes |
| Identity, Cart, Checkout are separate containers (no god-gateway) | n/a | yes |
| No Phase 2/3 containers (no Recommendation Engine, no loyalty service) | yes | yes |

## Assumptions to confirm

- **A1. Logistics provider.** Case A says Meridian uses regional logistics providers but names none. L1 uses the label "Regional Logistics Provider" (a category label, not a product). Pick one real provider for your region and rename.
- **A2. SAP ECC → Inventory Read Cache sync.** The brief says only "read-only sync". The protocol is **unknown**, so the L2 arrow says "TBD (batch or event, see 01-options.md)" instead of inventing IDoc/RFC. Fill it in when K 4.W.5 chooses an option.
- **A3. Inventory Read Cache (Redis) is in the kata's container list, but K 4.W.2 chose nothing.** A Redis read cache fits Option 1 (projection) and is a thin copy under the others; it contradicts Option 3 (no stored stock). I kept it because the kata prescribes it. If K 4.W.5 picks Option 3, remove it and have Cart/Checkout call an Availability API instead.
- **A4. CRM push-back goes to Identity Service.** The brief says CRMs stay; it does not say what they push. I assumed customer updates, landing in Identity. It could equally go through the gateway or an integration layer.
- **A5. SendGrid is called from Checkout** for order emails. It is in the kata's external-system list; which container calls it is my choice.
- **A6. POS Client is not an L2 container.** The kata's L2 list leaves it out, but the Store Associate persona uses POS at L1. The "signature moment" (associate finds the online cart at POS) is Phase 1 scope in spirit; add a `Container(pos, "POS Client", ...)` if you want it on the steering-committee slide.
- **A7. Stripe vs local payment methods.** The kata names Stripe; Case A also lists Postepay/Satispay, PayPay, Klarna. Not drawn at L1/L2 to keep the prompt's list; consider per-region payment adapters in a later pass.
- **A8. Protocols** (`JSON/HTTPS`, `GraphQL/HTTPS`, `Kafka`, `Redis protocol`, `SQL/TCP`) are the kata's examples or standard defaults, not from Meridian documents.

## What you should still review

1. Whether you accept A3 (Redis cache) before an option is chosen.
2. The L1 relationship verbs: the kata asks for specific verbs; wording is mine.
3. Both files rendered to SVG without errors with mermaid-cli; I did not eyeball the layout, so open them in mermaid.live and check readability.

## Edit log (fill in)

- _To fill by the learner:_ which mistake you found in your own AI-generated first pass (god container? Auth0 inside the box? "uses" labels?), and what you changed in these files.
