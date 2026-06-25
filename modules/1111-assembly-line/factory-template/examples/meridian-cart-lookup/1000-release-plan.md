# 1000 Release Plan — Meridian Cart Lookup

Numbers below (success thresholds, timeline, load) are illustrative for a synthetic training run; a
real repository sets them from measured baselines and owner-approved targets.

## Recommendation

Pilot with fixes in the team sandbox. Do not run on a real customer repository until the three human
gates close and the reason-code policy is approved.

## Release scope

- One read-only cart lookup feature.
- Release 1 limited to items in this store's current stock; out-of-store fulfillment deferred to a gate.
- Synthetic training data only.
- Feature flag required, default off.
- No payment, loyalty, reservation, or production data changes.

## Readiness evidence

| Evidence | Status |
|----------|--------|
| 10 subagent outputs | complete |
| At least 3 seam findings | complete |
| At least 2 human gates | complete |
| Eval report | complete |
| Cost log | complete |
| Risk note | complete |
| Final recommendation | complete |

## Sandbox pilot plan

"Pilot with fixes" means, in the team sandbox on representative data:

1. Apply the first seam fix — add failure-state copy, accessibility treatment, and visible
   reason-code policy to the spec — then re-run the line and confirm Design and QA cite the named
   states instead of inventing them.
2. Exercise the out-of-stock path end to end: an item the store does not stock is shown non-selectable
   with a reason and excluded from the basket.
3. Validate observability signals, alert thresholds, and the feature-flag rollback in the sandbox.

## Pilot success criteria

The pilot exits green when, on the representative data set:

- Lookup success: ≥ 95% of attempts on a verified customer return the active cart or a correct
  empty/fallback state.
- Latency: p95 < 2 s; timeout rate < 5%.
- Audit: zero unresolved audit-write failures.
- Associate flow: the manual basket-rebuild step is removed for carts whose items are in stock here.
- Safety: zero cases of a sensitive reason code shown to an associate, and zero cases of an
  out-of-stock item added to the basket.

## Gates before a real-store pilot

1. Product owner and compliance owner approve the identity verification method.
2. Product, Security, and compliance owner approve visible reason-code behavior.
3. Product owner with store operations approve the fulfillment model for items the store does not
   stock (in-store pickup, ship-from-store, or exclude). Release 1 runs on the in-store-stock scope;
   this gate must close before the feature expands beyond it.

## Rollback SOP

- **Trigger:** p95 latency over 2 s sustained, timeout rate over 5%, any sensitive reason-code leak,
  or an audit-write failure that does not clear.
- **Action:** Infra/Ops on-call flips the feature flag off (instant; removes the entry point and the
  backend route). No warm-up or migration to reverse.
- **Comms:** notify Management / Delivery and the pilot store; record the trigger in the run record
  before re-enabling.

## Comms and training plan

- Brief pilot associates on the identity-verification step, the out-of-stock (non-selectable) state,
  and the manual fallback before the lane goes live.
- Give store leads the rollback owner and the "who to call" path.
- Publish the alert thresholds and the on-call rotation to Infra/Ops and Security.

## Timeline (illustrative, relative)

| When | Milestone |
|------|-----------|
| Week 0 | Close the three gates; apply the seam-1 fix to the spec |
| Week 1 | Sandbox pilot on representative data; confirm the success criteria |
| Weeks 2–3 | First real-store pilot in 1–2 stores, a few lanes, once gates are closed |
| End of week 3 | Review against the success criteria → go / no-go for regional expansion |

## Risks and contingencies

- **Latency target missed** → tighten the inventory fan-out or accept a degraded (stock `unknown`)
  state; re-test before expanding.
- **Identity-failure rate high** → hold the store pilot; the identity gate owner revisits the method.
- **Fulfillment confusion at the register** → the out-of-stock state and associate script must be in
  the training before any store lane opens.

## After the pilot

If the store pilot meets the criteria, expand region by region behind the flag and open the
fulfillment-model build (gate 3) as the next feature. If it does not, return to the failing seam or
gate before any wider release.

## First seam to harden

Product / BA → Design. The feature cannot become implementation-ready until fallback copy,
accessibility treatment, and visible reason-code policy are explicit in the spec.
