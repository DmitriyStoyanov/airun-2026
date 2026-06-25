# 100 Opportunity Brief — Trial Plan Upgrade

## Trigger

Trial workspace admins are abandoning the upgrade flow before completing payment. Product analytics
show that 40% of admins who click "Upgrade" drop off before the confirmation screen. Support tickets
mention confusion about plan differences and unclear next steps.

## User and moment

- **User:** workspace admin on an active trial plan.
- **Customer moment:** trial is approaching expiration and the admin wants to keep the workspace on a
  paid plan without losing data or team access.
- **Business result:** increase trial-to-paid conversion rate. Each completed upgrade represents
  recurring revenue; each drop-off is a workspace that likely churns at trial end.

## Desired outcome

The admin sees available plans with pricing and feature comparison, selects a plan, confirms billing
details, and receives immediate confirmation that the workspace is upgraded. The flow should be
completable without contacting support — target is at least 70% self-service completion among admins
who start the upgrade.

## Constraints

- Use a representative training case. Do not use real billing data, card numbers, or customer
  identifiers.
- The flow must work for all plan tiers available at launch.
- The admin must be able to abandon the flow and return later without losing progress on plan
  selection.

## Handoff to Product / BA

Turn this into a feature spec with acceptance criteria, non-goals, and open questions for the
delivery team. Clarify what "confirms billing details" means in terms of data collected and
validation steps.
