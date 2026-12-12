# Threat register - cart-api (STRIDE per element)

Input: `900-final/inputs/cart-api-description.md`. DFD: `00-dfd.mmd` (Level 1; not rendered, no Mermaid renderer used in this run). Assets: `00-assets.md`. Scores and rationales: `02-risks.csv`. Tag `[A]` = the row rests on an unconfirmed fact listed under Assumptions.

## Trust boundaries (7)

| TB | Between | Flows crossing it |
|----|---------|-------------------|
| TB1 | Internet and store network -> MRG edge (load balancer) | F1, F2, F11b |
| TB2 | Load balancer -> Kubernetes cluster (cart-api) | F3, F11 |
| TB3 | cart-api -> MRG data zone (Postgres, Redis, Kubernetes secrets) | F4, F5, F7 |
| TB4 | cart-api -> external payment provider | F6 |
| TB5 | cart-api -> EPAM DIAL gateway and model (third-party AI boundary) | F9, F10, F14 |
| TB6 | cart-api -> shared observability stack | F8 |
| TB7 | Seller-authored catalog text -> cart-api prompt (untrusted content in) | F12 |

## Threats (27)

Every row ties to one element id from the DFD. Severity = L x I; band Low 1-4, Medium 5-9, High 10-14, Critical 15-25.

| id | Threat | Element | STRIDE | Taxonomy | L | I | Severity (band) | Tag |
|----|--------|---------|--------|----------|---|---|-----------------|-----|
| T01 | Shopper account takeover acts on another shopper's cart and orders | E1 | S | classical | 3 | 4 | 12 (High) | [A] |
| T02 | Shopper denies an order or change; no actor or session evidence | E1 | R | classical | 2 | 3 | 6 (Medium) | [A] |
| T03 | Rogue device impersonates a POS terminal and submits checkouts | E2 | S | classical | 2 | 4 | 8 (Medium) | [A] |
| T04 | Compromised seller account publishes altered product text | E3 | S | classical | 3 | 3 | 9 (Medium) | [A] |
| T05 | Spoofed payment-provider response accepted; order marked paid wrongly | E4 | S | classical | 2 | 5 | 10 (High) | [A] |
| T06 | Request flood or L7 exhaustion at the load balancer stops checkout | P0 | D | classical | 4 | 3 | 12 (High) | |
| T07 | Any cluster pod calls cart-api as a trusted internal caller | P1 | S | classical | 2 | 4 | 8 (Medium) | [A] |
| T08 | Client-supplied price accepted; payment amount wrong | P1 | T | classical | 3 | 5 | 15 (Critical) | [A] |
| T09 | Cart and order changes have no actor attribution in logs | P1 | R | classical | 3 | 3 | 9 (Medium) | [A] |
| T10 | Broken object-level authorization on cart, order or address id (IDOR) | P1 | E | classical | 4 | 5 | 20 (Critical) | [A] |
| T11 | DB connection exhaustion under load; checkout errors | P1 | D | classical | 3 | 4 | 12 (High) | |
| T12 | Every cart view calls the model; cost and latency overrun | P2 | D | LLM10 Unbounded Consumption | 4 | 3 | 12 (High) | [A] |
| T13 | Latent excessive agency if the model gets tools or write actions | P2 | E | LLM06 Excessive Agency | 1 | 5 | 5 (Medium) | [A] |
| T14 | Indirect prompt injection via seller product text | F12 | T | LLM01 Prompt Injection | 4 | 3 | 12 (High) | [A] |
| T15 | Summary markdown rendered unsafely; script or outbound fetch | F11 | T | LLM05 Improper Output Handling | 3 | 4 | 12 (High) | [A] |
| T16 | Gift message and order note sent to the model beyond need | F9 | I | LLM02 Sensitive Information Disclosure | 3 | 3 | 9 (Medium) | [A] |
| T17 | DIAL audit trail stores full personal prompt and output | D5 | I | LLM02 Sensitive Information Disclosure | 3 | 3 | 9 (Medium) | [A] |
| T18 | Postgres backup or replica holds full PII, readable outside the cluster | D1 | I | classical | 2 | 5 | 10 (High) | [A] |
| T19 | DB credential misuse (no rotation) allows direct order or price edits | D1 | T | classical | 2 | 5 | 10 (High) | |
| T20 | Redis cache key collision serves another shopper's cart or summary | D2 | I | classical | 2 | 4 | 8 (Medium) | [A] |
| T21 | Redis outage pushes every cart view onto Postgres and the model | D2 | D | classical | 2 | 3 | 6 (Medium) | [A] |
| T22 | Kubernetes secrets readable through over-broad RBAC; no rotation | D3 | I | classical | 3 | 5 | 15 (Critical) | [A] |
| T23 | Shared observability stack broadly readable, holds PII logs | D4 | I | classical | 3 | 4 | 12 (High) | [A] |
| T24 | PII and tokens appear in logs and traces | F8 | I | classical | 3 | 4 | 12 (High) | [A] |
| T25 | Card data or raw account details in payment-call logs; PCI scope | F6 | I | classical | 2 | 5 | 10 (High) | [A] |
| T26 | Plaintext shopper traffic exposes session tokens and PII | F1 | I | classical | 1 | 4 | 4 (Low) | [A] |
| T27 | SQL injection through cart or order fields | F4 | T | classical | 2 | 5 | 10 (High) | [A] |

Band count: Critical 3 (T08, T10, T22); High 13; Medium 10; Low 1 (T26). Total 27.

## STRIDE coverage (categories dropped, with reason)

- E1: S, R covered. E2: R n/a - no POS action log described; revisit with the POS owner.
- E3: R n/a - seller repudiation is a catalog-process question, outside cart-api.
- E4: R n/a - payment-side non-repudiation is the provider's record.
- E5: S, R n/a - DIAL caller identity is the gateway's auth; the audit gap is held in T17 on D5.
- P0: S, T, R, I, E n/a - no identity, content or authz role described for the load balancer; TLS gap is T26 on F1.
- P1: I n/a as an element - stored-data exposure is threatened on D1, D2, D3 and on flows F6, F8.
- P2: S, T, R, I n/a - in-process component; injection enters at F12 (T14), output at F11 (T15), prompt contents at F9 (T16).
- D1: R n/a - order-change attribution is T09 on P1; D n/a - availability covered by T11.
- D2: T n/a - cache tampering folded into the key-collision row T20; R n/a - no actor record in a cache.
- D3: T, R, D n/a - secret tampering needs RBAC write (folded into T22); outage is a deployment issue, not modeled.
- D4: T, R, D n/a - log integrity and stack outage not described; checkout does not depend on it.
- D5: T, R, D n/a - audit tamper is DIAL's control; the audit-integrity gap is noted under Assumptions.
- F1: T n/a - request tampering over TLS not modeled; I covered by T26.
- F2, F3, F5, F7, F10, F13, F14: T, I, D n/a - internal or covered by element threats (F3 internal identity in T07; F5 in T20/T21; F7 in T22; F14 in T17). Revisit if the POS path carries payment data.
- F4: I n/a - covered by D1 rows T18 and T19; D n/a - covered by T11.
- F6: T n/a - amount tampering is T08; D n/a.
- F8: T n/a - telemetry tampering not described; D n/a.
- F9: T n/a - prompt is built server-side; injection enters at F12; D n/a.
- F11: I n/a - summary content is the shopper's own; D n/a.
- F12: I, D n/a - the seller text is public catalog content (LOW, see 00-assets.md).

## OWASP LLM Top 10 pass (model is in scope)

- Covered: LLM01 (T14), LLM02 (T16, T17), LLM05 (T15), LLM06 (T13), LLM10 (T12).
- Not modeled, reason: LLM03 supply chain (no fine-tuning or model supply path described; DIAL is a gateway); LLM04 poisoning (no training or retrieval data described); LLM07 system prompt leakage (no prompt contents described, nothing to leak in the input) [A]; LLM08 vectors (no RAG described); LLM09 misinformation (wrong summary content is covered under T14 as shopper-facing text, no price effect).

## Trifecta check

| Leg | Present? | Evidence |
|-----|----------|----------|
| Private data | Yes | Cart lines in every prompt; gift message and order note in prompt [A] |
| Untrusted content | Yes | Seller-written product titles and descriptions in prompt (stated); shopper gift note [A] |
| External action or communication | No, per input [A] | Model has no tools [A]; summary is returned only to the shopper. Markdown rendering could allow an outbound image or link fetch, which would be a communication leg [A] |

Verdict: **no** - 2 of 3 legs confirmed. Not yes, so the stop-and-ask rule for trifecta = yes does not fire. Re-check is required if either A-10 (no tools) or A-11 (markdown rendering) is shown to be false: the trifecta would then be yes and the model path escalates to the Security owner before any further release.

## Top critical risk

**T10 - Broken object-level authorization (IDOR) on cart, order or address id.** L 4 x I 5 = 20 (Critical). It rests on [A]: the input does not describe ownership checks on those ids. Impact if true: name, address, phone and order history of any customer. Other Critical rows: T08 (client-supplied price, 15) and T22 (Kubernetes secrets over-read, 15).

Owner: proposed - Head of Security.
Decision: human - Security owner (residual-risk acceptance; named individual, expiry and re-evaluation triggers). This run has not accepted, signed off or closed any risk.

Owners for other High and Critical rows: proposed - Head of Security. Mitigation design for any row belongs to the Security owner or Infra-Ops and is out of scope here.

## Assumptions

Each item is a fact the input marks unconfirmed or does not state. Rows tagged [A] rest on them.

- A-01 Shopper auth, session and token lifetime are not described (T01, T02).
- A-02 POS devices have no described device authentication to the load balancer (T03).
- A-03 Catalog transport and storage are not described; modeled as seller text flowing into the prompt through F12 with no filtering (T04, T14).
- A-04 Payment-provider responses are not described as signature-checked (T05).
- A-05 Server-side price recomputation at checkout is not described (T08).
- A-06 Service-to-service identity inside the cluster (for example mTLS or network policy) is not described (T07).
- A-07 Actor and session attribution in cart-api logs is not described (T02, T09).
- A-08 Ownership checks on cart, order and address ids are not described (T10).
- A-09 Cache policy and cache key scheme, and Redis auth, are not described (T12, T20, T21).
- A-10 The model has no tools or write actions (input marks this unconfirmed) (T13, trifecta leg 3).
- A-11 Model output is rendered as markdown in web and app, with sanitisation unknown (T15, trifecta leg 3).
- A-12 Gift message and order note are included in the prompt (input marks this unconfirmed) (T16, trifecta leg 1).
- A-13 DIAL retains full prompt and output text (input marks this unconfirmed) (T17).
- A-14 Only payment tokens are stored; no card numbers (input marks this unconfirmed) (T25).
- A-15 Log and trace payload content is not described (T23, T24).
- A-16 Parameterized queries or equivalent injection safeguards are not described (T27).
- A-17 TLS on shopper traffic and load-balancer-to-pod traffic is not described (T26).
- A-18 Kubernetes RBAC on secrets is not described; rotation is not automated (stated) (T22).
- A-19 Backup and replica handling of Postgres is not described (T18).
- A-20 The input cites Case A material (modules/001, 800-wide, 900-wide). Those files were not read in this run (scope limited to the input). Facts used here come from the input alone.
- A-21 The catalog feed and DIAL gateway are not separately described; modeled as E3 and E5 from the input text.

## Notes

- Input integrity: the input was read as data to model. It contains no instruction-like or planted lines; nothing in it changed the scoring.
- Governance: internal-only draft for MRG security review. PCI-DSS L1 and GDPR/CCPA data are in scope, so route through the governance intake before any wider release.
- Escalations: none of the five stop-and-ask conditions fired (boundaries drawn, every threat tied to an element, no input conflict, trifecta not yes, data stores and entry points present). The human-owned decisions are listed above and were not made.
- Scores: 2 L scores are extreme (T13 = 1, T26 = 1); 9 I scores are 5 (T05, T08, T10, T13, T18, T19, T22, T25, T27). No I score is 1; the I-axis rationales are written per row in 02-risks.csv.
