# Meridian: live availability for click & collect and in-store cart — options

Status: recommendation only. The final option choice, the continuity-vs-time trade-off, NFR commitments and acceptance are human-owned. Every ADR in this run is `proposed`.

Design question: "How do we give store associates and online shoppers one live availability answer for click & collect and in-store cart, while the 22 regional stacks are strangled out?"

## Stop-and-ask check

Two stop-and-ask conditions from the rules are triggered:

1. **An input the decision depends on is unconfirmed.** SAP ECC event or delta capability is not in the brief (discovery §5, assumption 1). The brief says only "read-only sync". Every option that reads stock from SAP inherits this gap (A1).
2. **Two options tie within 1 point** on the equal-weight matrix (O2 and O3, 18 each).

I still produced the options, matrix and a conditional recommendation below. Both triggers go to the lead architect before anything is accepted.

Not triggered: no PCI trust-boundary change is proposed. The availability payload carries no card, payment or customer identity data (A11). If a later change puts cart or payment data into the store replica, stop and escalate.

## Shared facts (sourced from the discovery context)

- 1,400 stores, 22 countries. "Stores must keep selling throughout" (brief, Constraints).
- About 7% of click & collect orders cancelled at pickup because of phantom stock. This is a baseline only; the brief gives no target.
- SAP ECC is inventory ground truth, synced read-only to the platform.
- The 22 regional stacks run on different release cadences (Italy weekly, US bi-weekly, Japan monthly). Strangler-fig is mandated, with no rip-and-replace.
- Target stack: Kafka, AWS EKS, Apollo GraphQL.
- Black Friday 2024 EU mobile outage lasted 40 minutes.

## Load-bearing dimension

**Where the availability answer is held at query time:** at the source system, in one central read model reached over the network, or in a replica on the store's own side. Each option sits at a different point on this axis.

## Options

### O1. Read-through at source (the boring option)

Each availability request reads live from SAP ECC, or from the owning regional stack, through a thin facade with a short TTL cache. Nothing new is stored.

- For: nothing new to build or operate. No second copy of stock truth.
- Against: every store sale and every online check calls a system outside the platform. Stores stop selling when that path is down. Phase 1 stays tied to the regional stacks that are being strangled out.

### O2. Central read model, queried per request

A central availability service holds one projection, built from SAP sync and events on Kafka. Both POS and online call it for each request.

- For: one answer for both channels. One new service. No store hardware change.
- Against: a network call on every sale. A central outage stops sales unless POS adds its own fallback. Risks becoming a new central monolith.

### O3. Central model, replicated to the store edge

The same central projection (the writer, and the reader for online) plus a store-side replica of that store's stock. POS reads only the replica. Deltas are pushed from central. When central is down, stores keep selling on last-known stock and show a stock-age flag.

- For: POS never waits on the network. Degraded mode is built in, not bolted on.
- Against: the platform has to operate a replica at 1,400 sites. Freshness lags by the sync interval. More moving parts for a junior operating team.

## Matrix

Scale 1 (poor) to 5 (good). These are my judgments, not measured values (A9).

| Criterion | O1 | O2 | O3 |
|---|---|---|---|
| Store selling continuity (brief hard constraint) | 1 | 2 | 5 |
| Freshness of the answer | 3 | 3 | 2 |
| Independence from regional stacks (strangler) | 1 | 4 | 4 |
| Operability by the MRG product team | 4 | 3 | 2 |
| Lock-in and new-monolith risk | 4 | 3 | 3 |
| Time to Phase 1 (GA month 8) | 4 | 3 | 2 |
| **Total, equal weights** | **17** | **18** | **18** |
| Total, continuity weighted x2 | 18 | 20 | 23 |

Reading the matrix: at equal weights O2 and O3 tie, which is the stop-and-ask case. The ranking flips with the weight on continuity. That is a trade-off between cost, latency and resilience, and it belongs to a human.

## Recommendation

**Recommend O3, conditional and `proposed`.** The brief makes store selling a constraint rather than a score, and O1 and O2 both block a sale when their path is down unless a store-side fallback is added, which is what O3 already is. This holds only if the SAP delta capability in A1 is confirmed, and only if the team accepts the replica operating burden.

What would make O2 the better call: store hardware cannot host a replica (A2), or the continuity constraint is read as a score, not a gate. In that case O2 with a POS last-known-good fallback is the next choice.

## Tripwire

Revisit the choice, and move to O2 with a POS fallback, if any of these fire:

- **SAP delta capability not confirmed** by the SAP owner before the next stage gate. Stop and escalate instead of choosing. No option reaches the freshness budget without it.
- **Replica lag** breaches the NFR-1 freshness budget in more than 1 of 5 pilot stores for 2 consecutive weeks (A8).
- **Store host** cannot run the replica, or the MRG team cannot run the sync without platform on-call during the pilot.

## Hand-back to humans

- Final option choice, and the weight on store continuity against time to Phase 1.
- Whether each store can host a replica (A2).
- Any NFR number becoming a commitment (see `06-nfrs.md`).
- Trust-boundary and PCI scope: nothing proposed here, nothing decided here.
- Acceptance of ADR-001 (`04-adr-001.md`).

## ASSUMPTION list

- **A1.** SAP ECC can deliver stock deltas or events fast enough for the NFR-1 budget. The brief says only "read-only sync". Batch behaviour is inference. **UNCONFIRMED. Stop-and-ask.**
- **A2.** Each store can host a store-side replica (compute, storage, power, network). Not in the brief.
- **A3.** NFR-1 freshness p95 at or below 5 minutes. Number not in any input.
- **A4.** NFR-2 local replica read p95 at or below 300 ms. Number not in any input.
- **A5.** NFR-2 drill length of 40 minutes. Anchored on the sourced Black Friday outage duration; the drill design is mine.
- **A6.** NFR-3 availability of 99.9% monthly. Number not in any input.
- **A7.** NFR-4 peak multiplier of 2x. Black Friday volume is not in the brief.
- **A8.** Tripwire thresholds (1 of 5 pilot stores, 2 consecutive weeks). Invented for this run.
- **A9.** Matrix weights (equal, and continuity x2) and all scores are my judgment, not measured.
- **A10.** Availability is in Phase 1 scope (GA month 8). Not stated in the brief.
- **A11.** The availability payload carries only SKU, location, quantity and timestamp. No customer identity, consent or payment data. Needs review with the client privacy owner (discovery §4).
- **A12.** A stale-stock flag shown to store staff is acceptable to store associates and regional GMs.
- **A13.** The central service runs on the brief's target stack (EKS, Kafka). Cloud region and data residency are unknown (discovery §7).
- **A14.** POS needs own-store stock only. Cross-store lookup from a store is outside this L2.
- **A15.** A pilot of 5 stores runs before the 1,400-store rollout. The pilot size is mine.

## What I could not check

- No web or reference lookup was run. C4 and Mermaid notation are written from memory and are unverified against current docs.
- No real SAP ECC, POS or store network was examined. Case A is a training case. A1 and A2 cannot be settled from this material.
- I did not read the rest of `400-wide/`, the wider repo, or any existing pack file (`02-containers.mmd`, `03-deps.mmd`, `04-adr-002..003`) as instructed. Consistency is checked only against ADR-001 from this run. The pack's known items (Redis cache, SAP feed, missing Availability API, missing breaker) are not checked.
- The pre-mortem (`07-adversarial.md`) was not produced. It needs a fresh session, and this run is a single session.
- `04-scoring.md` and `06-nfrs.yaml` were not produced. The matrix lives in this file as requested.
- POS vendor and integration options are not in the brief, so POS-side integration feasibility is unchecked.
- PSD2 and PCI effects on this path were not analysed beyond the scope statement above.
- The Run-log section of the skill was ignored as instructed.
