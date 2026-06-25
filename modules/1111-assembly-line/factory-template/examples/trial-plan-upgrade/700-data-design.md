# 700 Data Design Output — Trial Plan Upgrade

## Event schemas

**`plan.upgraded`** — emitted by upgrade API after billing confirmation.

| Field | Source | Use |
|-------|--------|-----|
| workspace_id | upgrade API | identifies the workspace transitioning to paid |
| plan_id | upgrade API | the selected plan |
| billing_confirmation_id | billing service | correlates to the provider charge record |
| upgraded_at | upgrade API | event timestamp |

**Funnel events** — emitted at each flow step.

| Event | Trigger |
|-------|---------|
| `flow_started` | admin opens the upgrade screen |
| `plan_selected` | admin selects a plan and proceeds to billing |
| `billing_submitted` | admin confirms and billing call begins |
| `upgrade_confirmed` | billing succeeds and confirmation screen renders |

Each funnel event carries `workspace_id`, `admin_id`, `session_id`, and `event_timestamp`.

## Conversion metric

**Definition:** trial admins who reach `upgrade_confirmed` divided by trial admins who trigger
`flow_started`, measured per workspace, deduplicated by admin within a billing cycle.

Architecture placed funnel-start at the point the admin opens the upgrade screen. Product's AC 4
says "eligible trial admins who start the upgrade flow." These could be the same thing, or Product
may have intended a narrower trigger — for example, only admins who reach the billing step. The
denominator choice directly affects whether the 70% target is achievable. Data uses `flow_started`
as specified by Architecture and flags the ambiguity for Product to confirm.

## Quality checks

- Every `upgrade_confirmed` event has a matching `flow_started` for the same workspace and session.
- Funnel events arrive in order: `flow_started` before `plan_selected` before `billing_submitted`
  before `upgrade_confirmed`. Out-of-order events are logged as data quality exceptions.
- `plan.upgraded` events have non-null `billing_confirmation_id`.
- No duplicate `upgrade_confirmed` for the same workspace and billing cycle.

## Retention and classification

Billing metadata (masked card number, billing address) flows through the upgrade API and into logs.
No upstream subagent classified this data or set a retention policy. Data records a training
assumption: billing metadata is retained for 90 days, pending an owner review of sensitivity
classification and regulatory requirements. A production deployment needs a formal classification
before this assumption hardens.

## Handoff to Infra/Ops, Security, QA

Infra/Ops needs the event bus topic and funnel event volume estimate. Security needs the billing
metadata exposure points and the `billing_confirmation_id` cross-boundary risk. QA needs funnel
event fixtures and the metric calculation logic.
