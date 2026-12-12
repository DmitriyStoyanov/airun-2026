---
kata: K 4.W.4
title: Meridian Phase 1, integration contract skeleton, POS Client to Apollo cart lookup
running_case: Case A, Meridian Retail Group
consumes: 02-containers.mmd (K 4.W.3), 03-flow-instore-cart.mmd, 03-deps.mmd
mode: write (drafted by the tutor, owner = Dmitry)
status: draft, review pending
---

# Contract skeleton: POS Client to Apollo Gateway, cart lookup by loyalty QR

> One integration only: the one every other step in the flow hangs off.
> Anything not in Case A or the kata text is marked **[assumption]**.

## Why this boundary

It is the only call the POS makes in this flow; POS is store-side, the other hops are inside the platform. The associate waits on it, so it carries the latency budget and the failure mapping.

## Shape

| Field | Value |
|---|---|
| API style | GraphQL over HTTPS, POS to Apollo Gateway (matches the L2: web/mobile already use GraphQL to the gateway) |
| Resource | Query `cartByLoyaltyQr` |
| Verb | `POST /graphql` (GraphQL query operation; read-only, no mutation) |
| Auth | `Authorization: Bearer <store-scoped OAuth 2.0 token>`; token issued per store, scope `cart:read`. **[assumption: issuer is Auth0 or the gateway; Case A does not say how POS authenticates]** |
| Required headers | `X-Store-Id: <store code>`, `X-Request-Id: <uuid>` (for tracing the sequence end to end) |
| Idempotency | Read-only, safe to retry once on network error |
| Timeout (client) | 1500 ms (the working in-store target from the kata); SAP inline read is capped at 600 ms inside the gateway **[assumption]** |

## Request

```graphql
query CartByLoyaltyQr($token: String!, $storeId: ID!) {
  cartByLoyaltyQr(token: $token, storeId: $storeId) {
    cartId
    customerFirstName
    lines {
      sku
      name
      qty
      availability {            # per-line, store-level
        status                  # IN_STOCK | LOW | OUT | UNKNOWN
        source                  # CACHE | SAP_INLINE | NONE
      }
    }
  }
}
```

- `token` is the scanned loyalty QR payload, short-lived, single-store-scoped **[assumption: QR is a signed token, not a bare loyalty ID; otherwise anyone who knows an ID reads a cart]**.
- Personal data in the response (name, cart) is GDPR/CCPA data: log `X-Request-Id` and `cartId` only, never the token or the name (see `00-discovery-context.md` §4).

## Response (success)

HTTP 200, `data.cartByLoyaltyQr` filled, `errors` absent. Lines with a cache hit carry `source: CACHE`; a missed SKU resolved from SAP carries `source: SAP_INLINE`.

## Error-code to user-state mapping (the one case this skeleton pins: inventory cache miss)

| Situation | Where it shows | Code (`errors[].extensions.code`) | POS user state |
|---|---|---|---|
| Cache miss, SAP inline read succeeds within 600 ms | Not an error; `availability.source = SAP_INLINE` | none | Cart shows normally; no message (about 400 ms slower) |
| Cache miss and SAP times out or fails | Partial success: HTTP 200, cart returned, that line `status: UNKNOWN`, `errors[]` has one entry with the line path | `INVENTORY_CACHE_MISS` | That line shows "Stock unknown, confirm with floor staff"; associate can still ring up the other lines |

Rejected shapes: "returns an error" or HTTP 500 for the whole cart on one missing SKU. One unknown SKU must not block the sale; "stores must keep selling" (`00-discovery-context.md` §1).

## Not specified here (add when specialising)

- Error codes for unknown or expired QR, no active cart, auth failure (token expired, wrong store). Not needed to fix the shape.
- Rate limits, pagination of large carts, schema versioning against the three regional release cadences (assumption 4 in `00-discovery-context.md`).
- How the POS gets and refreshes its store token.

## Assumptions to confirm

1. The POS can speak GraphQL over HTTPS; Case A says nothing about POS software or in-store connectivity (assumption 5 in `00-discovery-context.md`). If POS is a locked legacy client, this boundary may need a REST adapter in front of the gateway.
2. Cart lookup goes through the Cart Service by customer, not through a separate "POS cart" service.
3. The loyalty QR carries a signed token; the Identity Service validates it.
4. The 600 ms SAP cap and the `UNKNOWN` status are my choices; nothing in Case A fixes them.
