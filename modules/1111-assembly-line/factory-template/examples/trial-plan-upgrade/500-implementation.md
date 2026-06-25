# 500 Implementation Output — Trial Plan Upgrade

## Vertical slice

Implement the upgrade flow end-to-end:

1. Upgrade frontend renders plan selection screen, billing form (provider-hosted iframe), and
   confirmation screen.
2. Upgrade API validates the selected plan against the plan catalog, calls the billing service,
   and emits a `plan.upgraded` event on success.
3. Billing service wraps the payment provider SDK — charge creation, response parsing, error
   mapping. The provider SDK is not yet chosen; the integration layer is scaffolded against a
   stub that returns success or a generic failure.
4. Event bus carries `plan.upgraded` to the workspace service.
5. Workspace service consumes the event and updates plan, entitlements, and status.
6. Funnel events emitted at each step: `flow_started`, `plan_selected`, `billing_submitted`,
   `upgrade_confirmed`.

## Likely changes

| Area | Change |
|------|--------|
| Upgrade frontend | Plan cards, iframe billing form, confirmation screen, generic error state |
| Upgrade API | Flow orchestration controller, billing service client, event emission |
| Billing service | Provider SDK wrapper (stubbed), charge creation, response mapping |
| Workspace service | `plan.upgraded` consumer, plan/entitlement/status update |
| Event bus | `plan.upgraded` topic |
| Funnel log | Four funnel event writes |

## Open assumptions

- Billing provider SDK is stubbed. The integration layer compiles and the stub returns configurable
  success/failure, but the real provider call does not exist yet.
- Architecture chose eventual consistency: the confirmation screen fires after billing succeeds,
  before provisioning completes. Design's confirmation screen says "Upgrade complete" but the
  workspace is still transitioning. Engineering implements what Architecture specified — the
  user-visible delay between billing confirmation and provisioning completion has no defined UX
  treatment from Design.

## Seam note

The billing failure taxonomy is undefined. Product did not specify what error types exist (card
declined, expired card, insufficient funds, network error). Design created a single "Something went
wrong" state. Engineering implements a catch-all error response that maps every billing failure to
that generic message. This means the generic error will ship unless someone upstream defines the
failure taxonomy and Design creates differentiated error states.

## Handoff to Data, Infra/Ops, Security, QA

Data needs the event schemas and funnel event list. Infra/Ops needs the billing service timeout,
event bus topic, and feature flag. Security needs the billing integration boundary and iframe
pattern. QA needs the stubbed billing responses and the catch-all error behavior.
