# 00 — Assets and AI surface: `cart-api`

**Kata:** K 9.W.1 — Map the system's surface (`modules/900-security/900-wide-katas.md`)
**Running case:** Case A — Meridian Retail Group (MRG), service `cart-api` (`modules/001-reference-cases.md`)
**Chain:** the same solution stays for K 9.W.2–9.W.5 and reuses `800-wide/01-stack-map.md`.
**Status:** DRAFT (write mode). Written by the tutor from the kata brief and the 800 stack map. Items marked **[A]** are assumptions, not facts from the brief. Please confirm or correct them.

## Solution (one paragraph)

`cart-api` is MRG's checkout service. It runs as containers on a Kubernetes cluster behind a load
balancer. It reads and writes carts and orders in Postgres and caches hot reads in Redis. For the
"summarise my cart" step it calls a language model through the company AI gateway (DIAL), about
3,000,000 AI calls a month. It must satisfy PCI-DSS L1, GDPR/CCPA and PSD2 SCA (Case A constraints).
Source: `800-wide/01-stack-map.md`.

## Orientation sketch (not the deliverable)

```mermaid
flowchart LR
    U([User: web / mobile / POS]) -->|"untrusted request"| LB[Load balancer]
    LB --> APP[cart-api on K8s]
    APP --> DB[(Postgres: carts, orders)]
    APP --> CA[(Redis cache)]
    APP --> PAY[Payment provider]
    APP -->|"cart text -> prompt"| GW[AI gateway DIAL]
    GW --> M[Language model]
    M -->|"summary text"| GW --> APP
    CAT[Catalog / product text] -.->|"enters the prompt [A]"| APP
    subgraph tb1 [trust boundary: User to Application]
        U
    end
    subgraph tb2 [trust boundary: Application to third party]
        PAY
        GW
        M
    end
```

Where trust changes hands: user to load balancer, `cart-api` to payment provider, and `cart-api` to
the gateway and model. Every box on the right of the second boundary is outside what the team controls.

## Asset inventory

| # | Asset | Rank | Rationale |
|---|-------|------|-----------|
| 1 | Customer PII + order history (Postgres) | HIGH | Names, addresses, order lines for customers in 22 countries; GDPR/CCPA-regulated, and the only HIGH asset whose content also flows into the model prompt **[A]**. |
| 2 | Payment tokens / payment references handled at checkout | HIGH | Direct financial exposure and PCI-DSS L1 scope. **[A]** `cart-api` holds only tokens or provider references, never raw card numbers. |
| 3 | Service credentials: DB password, payment-provider key, DIAL API key | HIGH | The payment key can charge or refund. The DIAL key spends the AI budget and can read prompts and outputs routed under it. |
| 4 | Cart and session state (Redis) | MEDIUM | Links a session to a customer and its basket. Tampering changes what a customer buys, but it is short-lived and recoverable. |
| 5 | Summarise prompt template, feature flags and limits | MEDIUM | Changing the prompt or a flag changes what the model is told and what the service does. This is also where a kill-switch would live. |
| 6 | Model-call logs and DIAL audit trail | MEDIUM | Holds the cart text sent to the model, which can contain PII, and is kept for audit. |
| 7 | AI budget and quota (about 3M calls per month) | MEDIUM | Not data, but abuse burns money and can block other teams on the same gateway. |
| 8 | Aggregate order and latency metrics | LOW | No identifying data. Low value to an attacker. |

## AI-surface tag

The kata's three properties, one line each.

| Property | Present? | Where |
|----------|----------|-------|
| Natural-language input | **Yes, indirect [A]** | The brief names no chat box. But the cart carries free text (product names and descriptions, and any gift message or order note), and that text goes into the prompt. |
| Retrieved content becomes instructions | **Yes [A]** | Cart lines and catalog text are pulled from stores the user or a seller can influence and are pasted into the model's context. The model cannot tell data from instruction, so text in a product title can steer the summary. |
| Agent takes irreversible actions | **No [A]** | The model only writes summary text that `cart-api` merges into the response. It has no tools and cannot charge, refund or edit a cart. This changes if the summary ever feeds price, discount or checkout logic. |

**Tag:** two of three AI properties live (natural-language input, retrieved content as instructions). No agent actions.

## Highest-value asset

**Customer PII + order history (#1).** It is HIGH, regulated, and the one HIGH asset the model path
touches. K 9.W.2 starts here: what in the OWASP LLM Top 10 lets an attacker pull it out through the
summary? Payment tokens (#2) are the runner-up and would take first place if you confirm
`cart-api` stores them itself. That pick is yours to make.

## Assumptions to confirm

1. **[A]** Payment data: only tokens or provider references. You did not answer this, so I took the safe reading.
2. **[A]** Free text reaches the model (product text, gift message or order note). Check what the summarise prompt really contains.
3. **[A]** The summary is display-only, with no tools and no effect on price or checkout.
4. **[A]** DIAL audit logs keep prompt and output text, not only counts.
5. Ranks are my judgement from the Case A constraints, not an official classification. A different data owner (Asha Sundaram's team) may rank #4 and #6 higher.
6. The sketch is a tutor drawing from the 800 stack map, not the architect's DFD. Replace it if Tomás Reyes's team has one.

## Sources

- `modules/900-security/900-wide-katas.md`, Kata K 9.W.1
- `modules/900-security/900-wide-theory.md`, Block 2 — Classical and AI-specific threats
- `modules/900-security/artefacts/900-wide/_fallbacks/9.W.1.sample.md` (table shape)
- `modules/001-reference-cases.md`, Case A
- `800-wide/01-stack-map.md` (solution facts)
