---
kata: K 4.W.8
title: Adversarial review (pre-mortem) of the Meridian Phase 1 architecture pack
running_case: Case A, Meridian Retail Group
consumes: 00-discovery-context.md, 02-containers.mmd, 03-*, 04-adr-001..003.md, 06-nfrs.md (K 4.W.1-4.W.7)
mode: write (drafted by the tutor, owner = Dmitry)
status: draft, review pending. Patches are PROPOSED here and NOT yet applied to the other files (see section 4). Owners of accepted risks are role proposals from the kata, not agreed with the people named.
---

# K 4.W.8: Adversarial review

## 1. How the review was run

- A **fresh** session: a new Haiku subagent with no shared context, told "You did not design this. Your job is to break it."
- It read only: `00-discovery-context.md`, `02-containers.mmd`, `03-flow-instore-cart.mmd`, `03-deps.mmd`, `03-integrations.md`, `04-adr-001..003.md`, `06-nfrs.md`. Not the scoring, patterns or notes files, so it never saw my reasoning.
- Question asked: top 3 first-break points for (a) 10x Black Friday peak, (b) hostile inputs at EU checkout, (c) SAP ECC down 2 h or Stripe degraded; container, first user symptom, fix.
- I triaged its nine findings myself. One of its suggested fixes was **rejected** (c1, below) because it contradicts ADR-001.
- Limits: the reviewer is a model reading text; it did not run anything, and it cited the pack's own estimates (90/490 ms), not measurements.

## 2. Pack inconsistencies the reviewer found (fix before anything else)

These are not stressors; they are the pack disagreeing with itself. Every one is real; I checked each against the files.

| # | Inconsistency | Where | Resolution |
|---|---|---|---|
| I1 | ADR-001 says no cache, no SAP feed; the diagram still draws `Inventory Read Cache (Redis)` and an SAP-to-cache feed "TBD" | `02-containers.mmd` vs `04-adr-001.md` | Patch P1 |
| I2 | ADR-001 says Cart and Checkout call an Availability API; no such container is drawn, and `03-deps.mmd` shows the gateway calling SAP directly | `02-containers.mmd`, `03-deps.mmd` | Patch P1 |
| I3 | ADR-001 requires a circuit breaker; no diagram shows one | `03-deps.mmd` | Patch P1 |
| I4 | ADR-002 requires an Outbox; the diagram shows Checkout and Cart publishing to Kafka directly, no relay | `02-containers.mmd` | Patch P3 |
| I5 | "Check in store" (ADR-001, NFR-02) vs "stock unknown, confirm with floor staff" (03-flow, 03-integrations) | wording | Patch P1: one wording, owner David Park |
| I6 | The diagram says the gateway "holds no business logic", but `03-flow-notes.md` puts the SAP fallback and UNKNOWN mapping there | gateway | Patch P1: that logic belongs to the Availability API |
| I7 | ADR-001 quotes "about 90 ms to about 490 ms", but 90 ms is the cache path it removes; the real figure is ~490 ms | ADR-001 Consequences | Patch P1: reword |

## 3. Triage of the nine findings

Decision key: **PATCH** = change an artefact now; **ACCEPT** = knowingly carry the residual risk, with an owner. Several findings are PATCH plus a smaller accepted residual.

### (a) 10x Black Friday peak

| # | Break (container / relationship) | First symptom | Decision | Detail |
|---|---|---|---|---|
| a1 | **Availability API → SAP ECC**, inline read on every cart and checkout check. SAP read capacity is unmeasured (ADR-001 says so) | In-store cart lookups go from ~490 ms to the 1500 ms budget; associates see "check in store" on lines that are in stock | **PATCH** | **P2:** NFR-02 / NFR-03 gain a pre-GA SAP read-capacity test at 10x peak (not a 5 ms stub); the Availability API gets a concurrency cap and a per-request read coalescing (one SAP call per SKU+store in flight); ADR-001 tripwire gets a number once measured. **Residual accepted:** until the SAP test exists, the 10x figure is unknown. Owner: **Tomás Reyes** (architecture risk), review at the first stage gate |
| a2 | **Apollo Gateway** as the single fan-out: web, mobile and POS share it; no per-backend pool or bulkhead drawn | Spinners on cart and checkout everywhere, not only availability, because slow SAP reads hold gateway connections | **PATCH** | **P2:** per-backend connection pools and timeouts in the gateway; SAP timeout (600 ms) must stay inside the POS 1500 ms budget; NFR-03 adds "availability slowness must not degrade login/cart/checkout" as a test case |
| a3 | **Checkout Service → Order DB (single RDS PostgreSQL)**, synchronous; Outbox not drawn | "Place order" hangs, customers retry, duplicate orders | **PATCH** | **P3:** connection pooling (RDS Proxy or equivalent) with caps; idempotency key on order creation; draw the Outbox relay (closes I4). **Residual accepted:** exact DB sizing for 10x is unknown (no Black Friday 2024 data in Case A). Owner: Platform / SRE lead, to be named |

### (b) Hostile inputs at EU checkout

| # | Break | First symptom | Decision | Detail |
|---|---|---|---|---|
| b1 | **Stripe webhook → Checkout**: no signature check or processed-event store described, so a replayed event re-runs order logic | Duplicate confirmation email and duplicate pickup task | **PATCH** | **P4 (new ADR-004):** verify the Stripe signature with a timestamp tolerance; unique constraint on the Stripe event ID in the same transaction as the order state change. NFR-07 gains "replayed webhook = no second state change" as a CI test |
| b2 | **SCA return path inside Checkout**: the 3-D Secure return has no drawn validation | Shopper stuck on "confirming payment", or a second authorisation on refresh | **PATCH** | **P4:** a server-side payment state machine keyed on the Stripe PaymentIntent ID; amount and order are never taken from redirect parameters |
| b3 | **`cartByLoyaltyQr` at the POS** (`03-integrations.md`): the signed token is an assumption; if the QR is a bare ID, another customer's name and cart come back | Wrong customer on the POS screen: a privacy incident, not an error | **PATCH** | **P5:** signed, expiring, store-bound token validated in Identity; per-store rate limit; drop `customerFirstName` from the POS response unless Asha Sundaram's team says it is needed. **Residual:** whether the real loyalty QR is signed is unknown. Owner: **Asha Sundaram** (compliance), decision needed before POS integration starts |

### (c) Partner outage

| # | Break | First symptom | Decision | Detail |
|---|---|---|---|---|
| c1 | **Availability API → SAP ECC** down for 2 h; breaker not drawn, every read waits for the timeout | Every POS line reads "stock unknown" for two hours; "stores must keep selling" is broken | **PATCH, with one suggested fix REJECTED** | **P1:** draw the circuit breaker and the fast-fail degraded answer. The reviewer suggested "serve last-known stock from the Redis copy with an age label". **Rejected:** that reintroduces the stored stock ADR-001 forbids and the phantom-stock problem we are paying to remove. If Retail Ops wants a stale-with-age answer, that is a new decision and reopens ADR-001's tripwire, not a quiet patch. **Residual accepted:** for the outage window, items show "check in store" and the associate confirms on the floor; sales continue, stock confidence does not. Owner: **David Park** (store-ops impact) |
| c2 | **Checkout → Stripe**, synchronous; no timeout or idempotency key described | "Place order" spins; a retry authorises twice; orders sit pending until the webhook lands | **PATCH + ACCEPT** | **P4:** idempotency key on every authorisation, hard timeout, a pending-order reconciliation job, circuit breaker. **Residual accepted:** while Stripe is down, no new card orders complete (Meridian has no second processor in Phase 1). Owner: **Tomás Reyes** (architecture), with David Park informed of the store impact |
| c3 | **Identity → Auth0**: if Identity calls Auth0 on every request, an Auth0 incident fails logins and POS lookups everywhere | POS scans and logins fail estate-wide while SAP and Stripe are healthy | **PATCH + ACCEPT** | **P5:** validate tokens locally against cached JWKS so Auth0 is not on the per-request path. **Residual accepted:** during an Auth0 outage, *new* logins fail; existing sessions continue until token expiry. Owner: **Tomás Reyes** |

Count: 9 findings, 9 patched (3 of them with a named accepted residual: a1, c1, c2, c3, a3, b3 carry a residual; none was dropped silently). 1 reviewer fix rejected (c1).

## 4. Patch list (what changes, in which file)

**Not applied yet.** Applying them means editing earlier katas' files; I did not do that without your word.

| Patch | File(s) to change | Change |
|---|---|---|
| **P1** | `02-containers.mmd`, `03-deps.mmd`, `03-flow-instore-cart.mmd`, `03-flow-notes.md`, `03-integrations.md`, `04-adr-001.md`, `02-c4-notes.md` | Remove `Inventory Read Cache` and the SAP-to-cache `Rel`; add `Availability API` (Node.js on EKS) with a circuit breaker; Cart and Checkout call it, it calls SAP; the gateway does not call SAP; one degraded wording ("check in store"); rename `INVENTORY_CACHE_MISS` to `INVENTORY_SAP_UNAVAILABLE`; ADR-001: remove the "90 ms" comparison. Re-render both diagrams |
| **P2** | `06-nfrs.md`, `06-nfrs.yaml`, `04-adr-001.md` | NFR-02 / NFR-03: SAP read-capacity test at 10x with realistic latency; concurrency cap and read coalescing on the Availability API; per-backend gateway pools; "availability slowness must not degrade other flows" test case; ADR-001 tripwire gets the measured number once known |
| **P3** | `02-containers.mmd`, `04-adr-002.md` | Draw the Outbox relay beside Checkout and Cart; add connection-pool caps and an order idempotency key; Cart gets a datastore if it owns an Outbox |
| **P4** | new `04-adr-004.md`, `06-nfrs.md` / `.yaml` (NFR-07) | ADR-004: payment event handling (webhook signature + dedupe by Stripe event ID, PaymentIntent state machine, idempotency keys, timeout and breaker on Stripe); NFR-07 adds the replay and refresh CI tests |
| **P5** | `03-integrations.md`, `04-adr-003.md`, `06-nfrs.md` (NFR-07) | Signed expiring store-bound QR token validated in Identity; per-store rate limit; no `customerFirstName` in the POS response; local JWKS validation so Auth0 is off the hot path |

## 5. Accepted risks, with owners

| # | Risk accepted | Owner (proposal) | Revisit when |
|---|---|---|---|
| R1 | SAP read capacity at 10x peak unknown until the pre-GA test runs (a1) | Tomás Reyes | First stage gate, or ADR-001 tripwire fires |
| R2 | During a SAP outage, in-store lines show "check in store"; associates confirm on the floor (c1) | David Park | Any SAP outage over 30 min, or phantom-stock rate above 2% (NFR-06) |
| R3 | While Stripe is down, no new card orders complete; no second processor in Phase 1 (c2) | Tomás Reyes (David Park informed) | Phase 2 scoping |
| R4 | During an Auth0 outage new logins fail; existing sessions continue to token expiry (c3) | Tomás Reyes | Auth0 SLA change or a Sev-1 |
| R5 | Whether the real loyalty QR is signed is unverified (b3) | Asha Sundaram | Before POS integration starts |
| R6 | Order DB sizing for 10x unknown, no Black Friday 2024 traffic data (a3) | Platform / SRE lead **[role not named in Case A]** | When real traffic data is available |

## 6. Assumptions and open points

1. The nine findings come from one model reading text. A second reviewer, or a different model, may find others; I ran one pass only.
2. The pack is still internally inconsistent (section 2) until patch P1 is applied; this review treated ADR-001 as the intended design and the diagram as stale.
3. All numbers (90/490 ms, 600 ms, 1500 ms, 8000/12000 RPS) are the pack's placeholders, not measurements.
4. Owners are role proposals from the kata text (Tomás Reyes architecture, David Park store-ops, Asha Sundaram compliance); none has agreed. The Platform / SRE lead does not exist in Case A.
5. "Patched" here means a patch is specified, not that the file has changed.

## Edit log (fill in)

- _To fill by the learner:_ which findings you re-triaged (e.g. accepted instead of patched), which owners you changed, which patches you applied.
