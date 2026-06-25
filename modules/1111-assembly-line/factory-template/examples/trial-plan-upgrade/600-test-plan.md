# 600 QA Test Plan — Trial Plan Upgrade

## Test scope

QA reads the product spec, implementation plan, data design, infra plan, and security review. The
test plan covers the upgrade flow, billing integration, data events, security controls, operations,
and release readiness.

## Tests

| Area | Test | Evidence |
|------|------|----------|
| Happy path | Trial admin selects plan, completes billing, sees confirmation, workspace status changes to paid | Integration test |
| Billing failure | Billing stub returns failure; user sees "Something went wrong" with retry action | Integration test |
| Provisioning delay | Billing succeeds but workspace status update takes >5 seconds; confirm confirmation screen still renders and workspace eventually transitions | Integration test |
| Iframe isolation | No raw card data (full card number, CVV) appears in our network traffic or application logs | Security test |
| Billing metadata in logs | Masked card and billing address are redacted in application logs | Log inspection |
| Funnel event completeness | All four funnel events fire in order for a completed upgrade; `flow_started` count ≥ `upgrade_confirmed` count | Data validation |
| Rollback | Feature flag off removes upgrade entry point; billing service and event consumer stop; already-upgraded workspaces remain on paid plan | Smoke test |
| Error message content | Generic error response does not leak billing provider name, error codes, or internal identifiers | Security test |

## Seam note — PCI scope

Security flagged PCI scope and billing metadata classification as required checks before pilot.
Product never classified billing data sensitivity. QA can test the iframe isolation pattern (no raw
card data in our traffic) and verify billing metadata redaction in logs, but cannot certify PCI
compliance readiness. The formal PCI scope determination is a human gate that must complete before
production.

## Seam note — billing failure taxonomy

The billing failure test only covers the generic catch-all because nobody upstream defined the
failure taxonomy. Engineering implemented a single error response for all billing failures. QA
cannot verify that specific failure types (card declined, expired card, insufficient funds, network
error) produce appropriate user messages because neither the failure types nor the messages exist.
This gap originated in Product (200) and propagated through Design (300), Engineering (500), and
Security (900).

## Seam note — conversion metric denominator

Data defined the conversion denominator as `flow_started` events (admin opens the upgrade screen).
Product's AC 4 targets 70% completion among "eligible trial admins who start the upgrade flow." QA
can verify the metric calculation (confirmed ÷ started) but cannot validate that the denominator
matches Product's intent. If Product meant a different trigger, the metric will report a different
conversion rate than expected.

## Handoff to Management / Delivery

Delivery needs: test evidence from the table above, the two unresolved human gates (PCI scope
determination and billing failure taxonomy), and the conversion metric denominator ambiguity as
a readiness item.
