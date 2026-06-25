---
feature: AI availability assistant
date: 2026-05-26
---

# User stories and acceptance criteria — AI availability assistant

## Stories
1. As a wasted-trip avoider, I want to see a real-stock badge on the product page, so that I know the count isn't stale before I reserve.
2. As a wasted-trip avoider, I want a confidence level when stock is uncertain, so that I can judge the risk myself.
3. As a deadline gift-buyer, I want the nearest store with confirmed stock suggested, so that I don't guess between three stores.
4. As a shopper, I want the assistant to say "we're not sure" rather than guess, so that I trust it when it does say yes.
5. As a shopper, I want to reserve in ≤3 taps once I've picked a store, so that a confident decision is fast to act on.
6. As a shopper, I want clear messaging when no store has confirmed stock, so that I don't drive over hoping.
7. As a privacy-aware shopper, I want the assistant to work without my identity or order history, so that a stock check isn't a profiling event.
8. As a returning shopper, I want the stock badge to match what I find at the shelf, so that I keep trusting it.

## Acceptance criteria (top 4, Gherkin + AI Eval Card)

### Story 1 — real-stock badge
- **Given** an item with a stock figure newer than the freshness threshold, **When** the shopper views the product page for a chosen store, **Then** a "really on the shelf" badge is shown with the time the count was taken.
- **Error path:** Given the SAP sync is older than the threshold, When the page loads, Then the badge reads "stock unconfirmed" rather than "in stock".
- **NFR:** the badge renders within 2s p95.

### Story 2 — confidence when uncertain (AI feature → AI Eval Card)
- **Confidence threshold:** show "likely available" only when the model's collectable-probability ≥ 0.8; below that, show "unconfirmed".
- **Refusal trigger:** if inputs are missing (no recent sync for that store), the assistant declines to predict and says so.
- **Latency ceiling:** p95 < 1.5s for the prediction.
- **Fallback:** when the model is unavailable, fall back to the raw SAP figure with its timestamp, no confidence claim.

### Story 3 — nearest confirmed store
- **Given** the chosen store is unconfirmed, **When** the shopper asks for alternatives, **Then** the assistant lists the nearest stores with confirmed stock, ordered by distance.
- **Error path:** Given no store within range has confirmed stock, When alternatives are requested, Then the assistant says so and offers home delivery instead of an empty list.
- **NFR:** the alternatives query completes within 3s p95.

### Story 7 — no-identity stock check
- **Given** any shopper (signed in or not), **When** they use the availability assistant, **Then** the prediction uses only non-PII stock + store signals, and no customer identity or order history enters the AI path.
- **Error path:** Given a request carries identity data by mistake, When it reaches the assistant, Then that data is stripped before the model call (and the strip is logged).
- **NFR:** privacy strip verified by an automated check on every request.
