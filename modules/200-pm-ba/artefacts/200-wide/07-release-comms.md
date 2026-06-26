---
feature: AI availability assistant
date: 2026-05-26
---

# Release-readiness and communication pack — AI availability assistant

Built from `06-prd.md` and `06-traceability.md`. Every external claim traces to a shipped story; a
bullet that doesn't trace to the matrix doesn't ship in the note.

## 1 — Release-scope confirmation

**In this release** (each line tagged with its story):
- Real-stock badge with the time the count was taken — *Story 1*.
- Honest confidence level when stock is uncertain ("likely available" only at ≥0.8, else "unconfirmed") — *Story 2*.
- Nearest store with confirmed stock when the chosen store is unconfirmed — *Story 3*.
- No-identity stock check (non-PII signals only; identity stripped before the model call) — *Story 7*.
- Honest messaging when no store has confirmed stock — *Story 6*.

**Deferred** (not in this release):
- Reserve in ≤3 taps — *Story 5* — deferred; it traces to no outcome metric in this PRD (see `06-traceability.md`).
- Badge-matches-shelf accuracy — *Story 8* — deferred; depends on the SAP inventory-accuracy programme Meridian only partly controls.

**Out of scope** (separate features): reserve-and-hold, home-delivery stock promises, store-associate-facing tools.

## 2 — Open risks

| Risk | Owner | Mitigation |
|---|---|---|
| The 15–30 min SAP sync lag means "confirmed" can still be stale at small-tier stores, where stock accuracy is worst. | David Park (Head of Retail Ops) | Raise the freshness threshold for the small-store tier and monitor M1 split by tier weekly. |
| The collectable-confidence model is uncalibrated at launch and could over- or under-state availability. | PROD/BA (eval owner) | Gate launch on the golden-set pass rate (Deep series); ship behind the ≥0.8 threshold with the raw-figure fallback. |
| Showing "unconfirmed" too often suppresses reservations and breaches the M2 guardrail. | Eva Müller (VP Digital) | Track reservation volume against baseline weekly; retune the threshold if volume drops below baseline. |

## 3 — Stakeholder notification

**To delivery leads (scope · risks · timeline).** The availability assistant ships with five
behaviours (Stories 1, 2, 3, 6, 7); reserve-in-≤3-taps and badge-matches-shelf accuracy are
deferred. Three open risks are tracked with owners (sync staleness at small stores, model
calibration, reservation-volume guardrail). Phased rollout starts with flagship stores in week 1,
standard and small tiers from week 3 once the tier-split monitoring confirms M1 is moving.

**To business / external stakeholders (value · timeline, plain language).** Shoppers can now see
whether an item is really on the shelf at a store near them before they reserve — with an honest
"we're not sure" when the figure is uncertain — so fewer click-&-collect trips end at an empty
shelf. Rolling out to flagship stores this month, all stores within the quarter.

## 4 — "What's New" release note

Each bullet verified against `06-traceability.md`; every one traces to a shipped story.
- See whether an item is really on the shelf before you reserve — with the time the count was taken. *(Story 1)*
- When stock is uncertain, get an honest "likely available" or "unconfirmed" instead of a flat "in stock". *(Story 2)*
- If your store isn't confirmed, get pointed to the nearest store that is. *(Story 3)*
- Stock checks never touch your account or order history. *(Story 7)*

*(No bullet about reserve-and-hold or instant reservation — those stories did not ship.)*

## 5 — Spec section to update once it ships

Update the scope boundary in `06-prd.md` and the matrix in `06-traceability.md` to mark Stories 1,
2, 3, 6, 7 as **Shipped** and move Story 5 to **Deferred** once the release lands.
