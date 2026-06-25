# 900 Security Review — Trial Plan Upgrade

## Trust boundaries

| Boundary | Risk |
|----------|------|
| Upgrade frontend → upgrade API | Session and auth: admin must be authenticated and authorized for the workspace |
| Upgrade API → billing provider | PCI scope: provider-hosted iframe keeps raw card data off our servers, but the API receives billing metadata (masked card, billing address) and a billing confirmation ID |
| Billing service → event bus | The `billing_confirmation_id` crosses the service boundary into the event payload; if the billing provider correlates IDs to payment details, the event bus becomes an indirect exposure surface |
| Funnel event log | Funnel events carry `workspace_id` and `admin_id` at every step, creating a behavioural tracking surface for individual admin upgrade attempts |

## Top risks and mitigations

1. **Card data handling.** The provider-hosted iframe keeps raw card data out of scope. Billing
   metadata (masked card number, billing address) still flows through the upgrade API and into
   logs. Classification and retention are undefined upstream — Data assumed 90 days pending review.
2. **Billing confirmation ID leakage.** The `billing_confirmation_id` in the `plan.upgraded` event
   could allow reconstruction of payment details if the billing provider correlates IDs. Mitigation:
   treat the confirmation ID as sensitive; restrict access to the event topic; review whether the
   ID needs to propagate beyond the workspace service.
3. **Funnel behavioural tracking.** Four funnel events per upgrade attempt, each carrying admin
   identity, create a detailed behavioural profile. Review whether `admin_id` is necessary in all
   four events or whether a session-level identifier is sufficient.

## Required checks before pilot

- PCI SAQ-A self-assessment for the provider-hosted iframe pattern.
- Billing metadata classification: determine sensitivity level for masked card and billing address.
- Event payload review: confirm `plan.upgraded` carries only the fields the workspace service needs.
- Funnel event consent: verify that admin identity in funnel events complies with data handling
  policy.

## Seam note

Architecture assumed PCI-adjacent and chose the iframe pattern, but no upstream subagent provided
a formal data sensitivity classification. Security recommends the team complete a PCI scope
determination before production — the iframe pattern is likely correct, but the determination must
be documented.

The billing failure taxonomy (Engineering's catch-all from 500) also means error messages might
leak provider-specific details in edge cases. Security flags this for review but has no
Product-defined safe message set to check against. Until the failure taxonomy is defined, Security
cannot verify that error responses are safe for end users.

## Handoff to QA

QA needs test evidence for: iframe isolation (no raw card data in our network traffic), billing
metadata redaction in application logs, event payload minimality (no unnecessary fields in
`plan.upgraded`), and funnel event consent verification.
