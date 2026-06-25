# 200 Product Spec — Meridian Cart Lookup

## Scope

Build a point-of-sale cart lookup flow for associates. The associate verifies the customer, searches
for the active online cart, reviews item availability, and continues checkout in store.

## Acceptance criteria

1. Given a verified customer identity, when the associate searches for a cart, then the POS displays
   the active online cart if one exists.
2. Given a cart is found, when the cart loads, then each item displays quantity, price, and store
   stock status.
3. Given identity or cart lookup fails, when the associate continues, then the POS shows a fallback
   message and writes a lookup event.
4. The cart lookup response displays within 2 seconds for the representative training data set.
5. Given a cart item is not in this store's stock, when the cart loads, then the POS shows the item
   as not selectable with a short reason and excludes it from the in-store basket.

## Non-goals

- Payment changes.
- Loyalty enrollment changes.
- Cross-store inventory reservation.
- Out-of-store fulfillment. Release 1 lets the associate select only items in this store's current
  stock; in-store pickup, ship-from-store, and cross-store reservation are deferred. The fulfillment
  model for the deferred items is a recorded human gate, not a Release 1 build.

## Open questions

- Who approves the exact identity verification method?
- Does the event log need to include a reason code taxonomy in the first release?
- Fulfillment model: for items this store does not stock, who picks them, and where and when does
  the customer receive them? Release 1 assumes in-store stock only and defers the rest to the gate.

## Handoff to Design

Design the associate-facing lookup, review, and fallback states for the POS flow.
