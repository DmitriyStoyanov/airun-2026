# 200 Product Spec — Trial Plan Upgrade

## Scope

Build a self-service upgrade flow for workspace admins on trial plans. The admin views available
plans with pricing and feature comparison, selects a plan, enters billing details, confirms the
purchase, and sees the workspace status change from trial to paid.

## Acceptance criteria

1. Given a workspace on a trial plan, when the admin opens the upgrade flow, then the system
   displays all available paid plans with pricing, feature comparison, and the current trial's
   remaining days.
2. Given the admin has selected a plan, when they proceed, then the system collects billing details
   (card number, expiration, billing address) and shows a summary before confirmation.
3. Given the admin confirms, when billing is processed, then the system shows an upgrade
   confirmation screen and the workspace status changes from trial to paid.
4. At least 70% of eligible trial admins who start the upgrade flow finish it without contacting
   support.

## Non-goals

- Plan downgrades or mid-cycle plan changes.
- Seat count adjustments during upgrade.
- Invoice-based or purchase-order billing.
- Free-tier conversion (only trial-to-paid).

## Open questions

- Which billing provider should we integrate with (Stripe, Braintree, internal)?
- Should we show annual vs monthly pricing toggle, or only monthly at launch?
- Do we need to support multiple currencies in the first release?

## Handoff to Design

Design the admin-facing upgrade flow: plan selection, billing entry, confirmation, and any error or
empty states. The flow should feel lightweight — three screens or fewer if possible.
