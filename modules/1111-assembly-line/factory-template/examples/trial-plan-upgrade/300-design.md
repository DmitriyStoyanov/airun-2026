# 300 Design Output — Trial Plan Upgrade

## Flow

1. Admin opens **Upgrade workspace** from the workspace settings or the trial banner.
2. System displays plan cards with pricing, feature comparison, and the trial countdown.
3. Admin selects a plan and proceeds to billing.
4. Admin enters billing details into a payment form (card number, expiration, billing address).
5. Admin reviews a confirmation summary (selected plan, price, billing info preview) and confirms.
6. System displays an upgrade-complete screen with the new plan name and workspace status.

## Screen states

| State | UI treatment |
|-------|--------------|
| Plan selection | Plan cards with feature comparison table, current trial status badge, continue button |
| Billing entry | Payment form with card fields, billing address, back button |
| Confirmation summary | Selected plan, price, masked card preview, confirm button |
| Upgrade complete | Success message, new plan badge, link to workspace settings |
| Error | "Something went wrong" message with retry action and support link |

## Seam note

The Product spec says the admin "confirms billing details" and the system "shows upgrade
confirmation," but does not define what happens when billing fails — card declined, expired card, or
a network error during payment processing. Design added a generic "Something went wrong" error state
with a retry action, but the copy, failure taxonomy, and recovery paths are not specified upstream.
The team should define billing failure states in the spec before implementation hardens around the
generic error.

Additionally, the confirmation screen assumes the upgrade is fully complete at the moment of display.
If billing succeeds but workspace provisioning takes time, the user could see "Upgrade complete"
while the workspace is still in a transitional state. The spec does not address this possibility.

## Handoff to Architecture

Architecture needs to define:

- Billing provider integration pattern and payment form hosting (embedded vs redirect).
- State transition model for workspace status (trial → paid): is the transition atomic or
  does billing confirmation happen before provisioning completes?
- Data sensitivity classification for billing details (card data, billing address).
- Event model for tracking upgrade funnel metrics (the 70% completion AC).
