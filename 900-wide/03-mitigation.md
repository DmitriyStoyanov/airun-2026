# 03 — Mitigation: T-10 cross-customer cart/order read (IDOR), `cart-api`

**Kata:** K 9.W.4 — Design a mitigation (`modules/900-security/900-wide-katas.md`)
**Running case:** Case A — Meridian Retail Group, `cart-api` (`modules/001-reference-cases.md`)
**Input:** `900-wide/02-risks.csv` (row T-10) and `900-wide/02-risks-notes.md` (K 9.W.3)
**Status:** DRAFT (write mode). Owners and approver are **role proposals from Case A stakeholders, not confirmed**. Dates use the course default (30 days from 2026-12-13) because no project risk policy was given. Nothing here is implemented or tested.

## 1. Top critical risk (copied from K 9.W.3)

| Field | Value |
|---|---|
| Threat | T-10: shopper changes the cart or order id in a request and reads another customer's cart or order (IDOR) |
| Class | classical, broken access control; CIA property: **Confidentiality** |
| Asset | #1 PII + order history |
| L x I | 4 x 5 = **20, Critical** |
| Blast radius | 22 country data sets; 12 mobile apps + web + 1,400 store POS **[A: same API]**; 1 service, 1 Postgres; read-only exposure (0 actions); 4 data types **[A]**; 3 regimes (GDPR, CCPA, PCI-DSS L1 if payment references are stored with the order); **customer record count UNKNOWN** (needs the data owner) |
| Weak point | Likelihood is unverified: nobody has tested whether an object-level ownership check exists |

## 2. Control triple

Match rule (`900-wide-theory.md`, Block 4 "Match control to threat"): Confidentiality needs access scope on the prevention side, an access audit on the detection side, and revoking the broad grant on the response side. T-10 is an access-control flaw, so the OWASP LLM categories do not apply; the classical pattern does.

| Class | (a) What it does | (b) Threat property it closes | (c) Why it matches | Owner (proposed) | Deadline |
|---|---|---|---|---|---|
| **Preventive** | `cart-api` takes the customer identity from the validated token, never from the request. Every read of a cart or order checks that the object's `customer_id` equals the token's subject, else 403 with the same body as "not found". Cart and order ids become non-sequential random IDs (defence in depth, not the main control). One integration test: account B requests account A's cart and order and must get 403/404 | Confidentiality: stops reading objects the caller does not own | Access scope is the Confidentiality-row preventive pattern; it removes the edited-parameter step that T-10 depends on | Tomás Reyes, Lead Architect (design and review); implementer = `cart-api` engineering lead, unnamed in Case A | 2027-01-12 |
| **Detective** | Audit log on every cart/order read: token subject, object owner id, result. Alert when one token reads more than N distinct customer ids in a window, or produces a burst of 403 ownership denials. N and the window are **placeholders** until a normal-traffic baseline exists. Log holds ids and counts, not PII text (avoids creating T-9) | Confidentiality: notices enumeration or a failed prevention | Access-grant and retrieval audit is the Confidentiality-row detective pattern; it catches the case where the ownership check is missing on one route | Dmitry Stoyanov, Infrastructure & Ops (alerting, per the 800 ownership tags) | 2027-01-12 |
| **Responsive** | Runbook step plus two switches: (1) revoke the offending session and token and block the account; (2) a feature flag that disables the cart/order read-by-id endpoints, served from the gateway or config store so it still works when `cart-api` is the broken part. Rotate the id-signing or token key if the token is suspected | Confidentiality: contains the leak after detection | Revoking the broad grant is the Confidentiality-row responsive pattern; Block 4 says a flag is a kill switch only if its control path is independent of the stopped component | Dmitry Stoyanov, Infrastructure & Ops (switches, runbook); stores keep selling per Case A, so the flag must fall back to a safe "retry later" for the app, not an outage | 2027-01-12 |

Deadlines follow the course default (30 days from today) and need an authorised owner to confirm or replace them with the project risk policy.

## 3. Re-score after controls (estimate)

| | L | I | Severity |
|---|---|---|---|
| Before | 4 | 5 | 20 Critical |
| After all three controls deployed and the two-account test passes | 2 | 5 | **10 High** |

Why L 4 -> 2: the edited-id path is closed, and what remains is a token theft or a missed route, which the detective control should catch. Why I stays 5: if a bypass works, the data exposed is the same. The re-score is my estimate, valid only after the two-account test passes (per K 9.W.3 notes, "what would change the order").

Because the residual is High (not Medium), the 30-day course default applies to the expiry.

## 4. Residual-risk acceptance contract

| Field | Content |
|---|---|
| **1. Risk statement** | Cause: an object-level ownership check is missed on a route added later, or a valid token is stolen. Event: an attacker reads other customers' carts and orders through `cart-api`. Consequence: cross-customer PII exposed before the audit alert trips and the kill switch is thrown; reportable under GDPR/CCPA, possible PCI-DSS finding |
| **2. Named owner** | Tomás Reyes, Lead Architect, Meridian Retail Group **[proposed, not confirmed]**. Owns the action, not the acceptance |
| **3. Expiry date** | 2027-01-12 (course default, 30 days for High residual; confirm or replace with the project policy) |
| **4. Re-evaluation triggers** | Any bypass found in testing or a scan; any new route or field that returns cart/order data; a change to the token or identity service; a published IDOR against the platform in use; the K 9.W.3 record count turning out to be high; a change in the front-ends that call the API (new app, POS client) |
| **5. Approver** | Asha Sundaram, Head of Privacy & Legal, Meridian Retail Group **[proposed; she is the client-side owner of the GDPR/CCPA exposure, authority to accept risk is not confirmed]**. Engineering cannot accept client risk (Block 4) |

If no individual can be named for any control, that control is not mitigated (kata step 3). The `cart-api` engineering lead is unnamed in Case A, so the preventive control is currently owned at the design level by T. Reyes only.

## 5. Assumptions and open items

1. Owners and approver are role proposals from Case A; none confirmed. The implementing engineer is unnamed.
2. Deadlines are the 30-day course default; no project risk policy was given.
3. The detective thresholds (N distinct ids, window) are placeholders; no baseline exists.
4. Whether ids are guessable and whether an ownership check exists today is **not verified**. The first action is the two-account test, before building anything.
5. Whether a gateway or config store can host the feature flag independently of `cart-api` is unknown.
6. The 3 customer-facing channel impact of the kill switch (apps, web, POS) was not discussed with Retail Ops (David Park).
7. The re-score (2 x 5 = 10) is my estimate, not calibrated with a security owner.
8. Written by the tutor in one pass; no AI-chat run, no review.

## 6. Sources

- `modules/900-security/900-wide-katas.md`, Kata K 9.W.4
- `modules/900-security/900-wide-theory.md`, Block 4: "Three control classes", "Match control to threat", "Residual-risk contract"
- `modules/900-security/artefacts/900-wide/_fallbacks/9.W.4.sample.md` (table shape)
- `modules/001-reference-cases.md`, Case A (stakeholders, constraints)
- `900-wide/02-risks.csv`, `900-wide/02-risks-notes.md`, `800-wide/06-readiness-brief.md`

## 7. Next

K 9.W.5 implements one control from this file and writes the evidence pack. The natural pick is the Preventive control (ownership check + two-account test). Run `/kata 9.W.5` when ready.
