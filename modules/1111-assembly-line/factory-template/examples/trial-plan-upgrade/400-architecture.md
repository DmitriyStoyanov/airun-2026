# 400 Architecture Output — Trial Plan Upgrade

## Architecture decision

Use eventual consistency for the upgrade transition. Billing confirmation is synchronous — the
admin waits for the payment provider response (success or failure). Workspace provisioning is
asynchronous — a `plan.upgraded` event triggers the workspace service to update the plan, entitlements,
and status. The confirmation screen shows "Upgrade complete" after billing succeeds; workspace
status updates within the provisioning SLA.

Product did not specify whether the trial-to-paid transition should be atomic. Architecture assumes
eventual consistency because the billing provider response and workspace provisioning are owned by
different services and coupling them in a single transaction increases failure surface. This is a
training assumption — a production decision would need Product and Engineering sign-off.

## Components touched

| Component | Role in this slice |
|-----------|--------------------|
| Upgrade frontend | Plan selection, billing form (provider-hosted iframe), confirmation screen |
| Upgrade API | Orchestrates the upgrade flow: validate plan, call billing, emit event |
| Plan catalog service | Read-only source for available plans, pricing, features |
| Billing service | Wraps the payment provider SDK; handles charge creation and response |
| Workspace service | Consumes `plan.upgraded` event; updates workspace plan, entitlements, status |
| Event bus | Carries `plan.upgraded` from upgrade API to workspace service |
| Upgrade funnel log | Stores funnel events (flow started, plan selected, billing submitted, upgrade confirmed) for the 70% AC |

## Non-functional bounds

- Billing confirmation response: under 3 seconds (payment provider round-trip + validation).
- Workspace status update after billing confirmation: within 30 seconds via async provisioning.
- Billing form: provider-hosted iframe to avoid handling raw card data in our frontend.
- Plan catalog: cacheable, refresh interval at most 5 minutes.

## Seam note

Design asked for a data sensitivity classification for billing details. No upstream subagent
classified the data. Architecture assumes billing details are PCI-adjacent and recommends the
provider-hosted iframe pattern to keep card data out of scope for our services. This is a training
assumption — a production deployment needs a formal PCI scope determination from Security.

Additionally, Product's AC 4 references "eligible trial admins who start the upgrade flow" but does
not define the denominator. Architecture placed funnel-start tracking at the point the admin opens
the upgrade screen. If Product intended a different trigger (e.g., only admins who reach billing
entry), the conversion metric will over-report drop-off.

## Handoff to Engineering, Data, Infra/Ops, Security

- **Engineering** implements the upgrade API, frontend flow, and event emission. The billing form
  uses the provider-hosted iframe — Engineering does not handle raw card data.
- **Data** defines funnel event schema, upgrade event schema, and retention policy for billing
  metadata.
- **Infra/Ops** provisions the event bus topic, sets timeout and retry policy on the billing call,
  and configures alerting for provisioning lag beyond the 30-second SLA.
- **Security** reviews PCI scope (confirm the iframe pattern keeps us out of SAQ-A scope), billing
  data classification, and trust boundaries between the upgrade API and the billing provider.
