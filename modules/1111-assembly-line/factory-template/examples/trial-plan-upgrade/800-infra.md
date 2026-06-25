# 800 Infra/Ops Output — Trial Plan Upgrade

## Runtime plan

- Deploy the upgrade flow behind a feature flag. Flag off disables the upgrade entry point in the
  frontend; the billing service and event consumer remain deployed but idle.
- Provision an event bus topic for `plan.upgraded`.
- Set a 10-second backend timeout on the billing service call with a circuit breaker. If the
  provider does not respond within 10 seconds, return a billing failure to the upgrade API.
- Workspace provisioning target: status update within 30 seconds of `plan.upgraded` event emission,
  per Architecture's SLA.

## Observability

| Signal | Purpose |
|--------|---------|
| Billing latency p50/p95 | Confirm the billing call completes within the 10s timeout |
| Provisioning lag | Time from `plan.upgraded` emission to workspace status change |
| Funnel drop-off rate | Ratio of `flow_started` to `upgrade_confirmed` per period |
| Billing error rate | Count of billing failures by type (once the taxonomy exists) |
| Provisioning SLA breach | Alert when lag exceeds 30 seconds |

## Rollback

Feature flag off removes the upgrade entry point. No database migration is part of this slice.
The event bus topic stays provisioned but consumers stop processing. Workspaces already upgraded
remain on paid plans — rollback does not reverse completed upgrades.

## Cost guardrails

One feature, one pass per subagent, synthetic artefacts. No background agents, parallel workers,
or production billing provider calls.

## Seam note

If provisioning lag exceeds the 30-second SLA, the admin has already seen the "Upgrade complete"
confirmation screen but the workspace is still on a trial plan. Infra can alert on the breach, but
Design did not define what the user sees during the delay or after a provisioning failure. The
confirmation screen assumes instant completion. This gap needs a UX treatment — either a
transitional state in the frontend or a follow-up notification — before the feature handles
provisioning delays gracefully.

## Handoff to Security, QA, Management / Delivery

Security reviews the billing service timeout and circuit breaker configuration. QA verifies
rollback, observability signals, and provisioning lag behavior. Delivery needs the feature flag
plan and the provisioning-delay gap as a readiness item.
