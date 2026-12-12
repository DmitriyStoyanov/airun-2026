# CONTEXT.md — Graded confidence label for click-&-collect

K 3.W.7 · Case A — Meridian Retail Group. Consumes: `04-ai-ac.md`, `05-mockup.html`, `03-decision.md`.
Status: draft, write mode. `[P]` = placeholder, not Meridian data. `[A]` = assumption to confirm (list at the end).
Read together with `06-spec.md`.

## Feature in one sentence

On the product page, replace the firm "Available now" label with a graded confidence label ("Likely in stock" / "Low chance" / "Check first") plus a "last checked N min ago" stamp for the chosen store, so a shopper can decide whether to travel, pick another store, or ask the store first.

## Who uses it

- Click-&-collect shopper on the product page, mobile web first `[A1]`. Primary job: decide whether to travel to the store.
- Store staff are affected indirectly (phone calls, cancelled requests) but have no UI in this release.

## Technical environment

- Front end: React with a design-token layer `[A2]` (token names in `06-spec.md` are placeholders, not Meridian's real token set).
- Back end: the confidence score `c` (0–1) and the signal age are computed **server-side**, per SKU × store. The UI renders the band it receives and never computes it.
- Data source: SAP inventory sync, 15–30 min stale (`00-jtbd-feasibility.md`). Signal age = age of the stock signal for that SKU at that store, not the last sync time.
- Data: non-PII only. No personalised surface in this story.
- Who exposes `c`, band and signal age through the API: not confirmed, engineering lead unnamed `[A3]`.

## Hard constraints

1. The UI must not guarantee or imply a hold. Copy: "Estimate, not a guarantee" on every label; "We can't hold this item for you" in the tap-through.
2. One band per SKU × store, from one server-side source, identical on product page, search and basket.
3. The label is never "In stock" or "Available now", and there is no green or positive state in "Low chance" and "Check first".
4. No unit counts next to stock.
5. Band edges (0.85 / 0.50 `[P]`) are frozen after the C1 back-test and before UI work. The UI must read them from config, not hard-code them.
6. AI Act class and legal wording read are still open (since K 3.W.1). Do not ship copy to production before that review.

## Out of scope

- Nearest-stores with confidence (I3): release 2. The "See other stores" entry is a disabled placeholder at most.
- Hold-after-store-confirms (I6), "Check this for me" store confirmation (I5), ship-to-home on low confidence (I4).
- Colour-only band display (I2), cancellation notice + coupon (I8).
- Reservation holds, loyalty, pricing, the search and basket UI changes (they only need to consume the same band; their layout is not specified here).
- Translation and local-market wording (English drafts only).
- Guardrail thresholds and the stop rule (C4): owned by Sarah Chen, not acceptance criteria.

## Related artefacts

| Artefact | Path | Use |
|---|---|---|
| Decision + conditions C1–C4 | `300-wide/03-decision.md` | Why this change; the conditions it ships under |
| User story, base AC, AI-AC1–6, test hints | `300-wide/04-ai-ac.md` | Source of truth for behaviour |
| Lo-fi clickable prototype (3 screens, 6 states) | `300-wide/05-mockup.html` | Flow and copy reference; **not** a visual spec (grey, no tokens) |
| Component / token / placement spec | `300-wide/06-spec.md` | What to build |
| Journey map, heuristics H1–H5 | `300-wide/01-journey-map.md`, `01-heuristics.md` | Background for the stale-label problem |

## Owner and approvals

- Decision owner: Sarah Chen, Head of Customer Experience (from Case A; not confirmed with her `[A4]`).
- Engineering lead: unnamed.

## Assumptions and open points (confirm or edit)

- **A1. Mobile web first.** Mockup is phone-width; desktop layout is not specified.
- **A2. React + tokens.** Taken from the kata's sample skeleton and the Meridian headless-platform setup in `modules/001-reference-cases.md`; I have not seen Meridian's actual component library.
- **A3. Server contract.** The endpoint fields `band`, `c`, `signal_age_min`, `store_phone` are my proposal. Whether SAP can supply a per-SKU-per-store signal time is the same open assumption as A5 in `03-decision.md`.
- **A4. Owner not confirmed.** Decision line in `02-workshop.md` §8 is still blank (workshop not run).
- **A5. Every `[P]` number** is carried over from `04-ai-ac.md` A1 and stays a placeholder.
- **A6. Not tested** by a fresh AI coding-agent run or by a teammate reading it cold (the "no follow-up question" check is still open).
