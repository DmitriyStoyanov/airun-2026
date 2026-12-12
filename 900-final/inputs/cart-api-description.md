# Solution description: `cart-api` (Meridian Retail Group, checkout)

> Test input for the threat-modeling skill. Single source: Case A (`modules/001-reference-cases.md`),
> as carried through `800-wide/01-stack-map.md` and `900-wide/00-assets.md`.
> Lines marked **(unconfirmed)** are design assumptions the team has not confirmed yet.

## What it is

`cart-api` is MRG's checkout service. Shoppers reach it from the web shop, 12 mobile apps and
1,400 in-store POS terminals, in 22 countries. It holds carts and orders and hands payment to an
external payment provider.

## How it runs

- Containers on a Kubernetes cluster behind a load balancer. 3 replicas.
- Postgres: source of truth for carts, orders, customer name, delivery address, phone, order history.
- Redis: caches cart state and repeated reads, including the generated cart summary.
- Payment provider (external SaaS): `cart-api` sends the amount and gets back a payment token /
  reference. It stores only tokens, never card numbers **(unconfirmed)**.
- Secrets (DB password, payment-provider key, DIAL API key) come from Kubernetes secrets. Rotation
  is not automated.
- Logs, metrics and traces go to the shared observability stack.

## AI feature: "summarise my cart"

- On cart view, `cart-api` builds a prompt from the cart and calls a language model through the
  company AI gateway (EPAM DIAL). About 3,000,000 calls a month.
- The prompt includes cart lines, product titles and descriptions from the catalog, and the
  shopper's gift message / order note **(unconfirmed)**. Product text is written by marketplace sellers.
- The summary is shown to the shopper. It is rendered as markdown in web and app **(unconfirmed)**.
  It does not change price or checkout and the model has no tools **(unconfirmed)**.
- DIAL keeps an audit trail of calls; whether it keeps full prompt / output text is **(unconfirmed)**.

## Constraints

PCI-DSS L1, GDPR / CCPA, PSD2 SCA. Ships inside MRG only; customer-facing.
