# 02 — Risk register notes: `cart-api`

**Kata:** K 9.W.3 — Score the risks (`modules/900-security/900-wide-katas.md`)
**Running case:** Case A — Meridian Retail Group, `cart-api`
**Input:** `900-wide/01-threats.md` (K 9.W.2). **Deliverable:** `900-wide/02-risks.csv` (14 rows).
**Status:** DRAFT (write mode). Scores are the tutor's judgement from the course anchors, not calibrated with a security owner. Please re-score what you disagree with.

Method: Severity = Likelihood x Impact, 1-5 each; bands Low 1-4, Medium 5-9, High 10-14, Critical 15-25 (`modules/900-security/900-wide-theory.md`, Block 2 "Scoring risks"). Anchors used in every rationale: required access, exploit availability, exposed records or actions, recovery cost. No distribution was forced.

## Result

| Band | Count | Threats |
|---|---|---|
| Critical (15-25) | 2 | T-10 (20), T-11 (15) |
| High (10-14) | 6 | T-1, T-4, T-6, T-12, T-13, T-14 (all 12) |
| Medium (5-9) | 6 | T-2, T-3, T-5, T-7, T-8, T-9 |
| Low (1-4) | 0 | — |

Severity arithmetic re-checked by script on the CSV (14/14 match). No row is 3x3 except T-3 and T-5; both have a written reason.

## Top critical risk: T-10 cross-customer cart/order read (IDOR), 20 Critical

Chosen over T-1 (indirect prompt injection, 12 High): same asset (#1 PII + order history), but T-10 needs only a valid account and an edited id, and exposes other customers' records directly. T-1 exposes one shopper's own cart per request.

### Blast radius (counts)

| What | Count | Source |
|---|---|---|
| Data sets at risk (country regions) | 22 | Case A, `modules/001-reference-cases.md` |
| Front-ends that call the same API | 12 mobile apps + web + 1,400 store POS systems **[A]** | Case A; "same API" is my assumption |
| Systems holding the data | 1 service (`cart-api`), 1 Postgres | `800-wide/01-stack-map.md` |
| Actions that could fire | 0 (read-only exposure); write access would be T-11 | T-10 row |
| Data types exposed | 4: name, delivery address, phone, order lines **[A]** (payment references only if stored with the order, see #2) | `00-assets.md` |
| **Customer records exposed** | **UNKNOWN** — Case A gives no customer or order count | needs Asha Sundaram's team / DBA |
| Regimes triggered | 3: GDPR, CCPA, PCI-DSS L1 (if payment references are in scope) | Case A constraints |

The one number that matters most, how many customer records an enumerating client could read, is not in the brief. I did not invent it. Ask the data owner for a row count of the Postgres carts and orders tables, then put it in this table.

## What would change the order

- **T-10 likelihood** is the uncertain axis. If an object-level ownership check is proven (test with a second account), L drops 4 -> 2 and severity 20 -> 10 (High).
- **T-11** moves to Critical-top if a scanner or code review finds one concatenated query (L 3 -> 5 = 25).
- **T-1 / T-4 / T-5** all depend on the [A] assumptions from K 9.W.1-2 (free text in prompt, rendered as HTML, display-only). Confirm what the summarise prompt really contains; one look at the template settles T-1, T-2, T-4, T-5 together.
- **T-6** drops to 4 x 2 = 8 once the K 8.W.5 hard cap is actually configured in DIAL (it is only proposed).

## Intake gate: High and Critical rows need a named owner

The kata's Challenge says a High-severity threat without a named owner blocks the gate. 8 rows qualify (T-1, T-4, T-6, T-10, T-11, T-12, T-13, T-14). Owners below are **role proposals from Case A stakeholders, not confirmed**:

| Threat | Proposed owner (role) | Why |
|---|---|---|
| T-10, T-11 | `cart-api` engineering lead (unnamed in Case A) with Tomás Reyes (Lead Architect) as approver | code and design fix |
| T-1, T-4 | `cart-api` engineering lead | prompt and rendering |
| T-6, T-12, T-14 | Infrastructure & Ops (you, per the 800 ownership tags) | cap, secrets, rate limits |
| T-13 | `cart-api` engineering lead + Asha Sundaram's office for PCI scope | token handling |

## Assumptions and limits

1. All scores are my estimates against the course anchors. The course says to calibrate to the project's own risk method before sign-off (`900-wide-theory.md`, Block 2).
2. Likelihood for T-10, T-11, T-13, T-14 is scored on "public tooling and no special access", not on incident history (kata tip). No scanner, pen-test or code review was run to confirm any of them exists.
3. T-12 uses evidence from `800-wide/03-ci-workflow.md` (rotation partial, silent sed render failure), not a secrets scan.
4. T-6 impact leans on the K 8.W.5 cap numbers ($18,000 hard cap), which are placeholders.
5. No AI-chat run for rationales; written by the tutor in one pass.
6. CSV not opened in Excel/Sheets. Quote handling checked by parsing it in Python only.
7. Blast radius is partial: 6 of 7 rows counted, customer record count open.

## Sources

- `modules/900-security/900-wide-katas.md`, Kata K 9.W.3
- `modules/900-security/900-wide-theory.md`, Block 2 — Scoring risks
- `modules/900-security/artefacts/900-wide/_fallbacks/9.W.3.sample.md` (column shape)
- `modules/001-reference-cases.md`, Case A
- `900-wide/00-assets.md`, `900-wide/01-threats.md`, `800-wide/01-stack-map.md`, `800-wide/03-ci-workflow.md`

## Next

K 9.W.4 designs a preventive / detective / responsive control triple for the top risk (T-10) and a five-field residual-risk contract. Run `/kata 9.W.4` when you are ready.
