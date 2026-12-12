# Assets - cart-api (ranked)

Source: `900-final/inputs/cart-api-description.md` only. Tag `[A]` = rests on an unconfirmed fact (see Assumptions in `01-threats.md`).

| id | Asset | Rank | Why this rank (access needed, records exposed, recovery cost) | Where it lives |
|----|-------|------|------|------|
| A1 | Customer personal data: name, delivery address, phone, order history | HIGH | Every shopper in 22 countries; a leak is a GDPR/CCPA breach; recovery is notification and regulator contact | D1 Postgres; copies in logs and backups [A] |
| A2 | Order and cart integrity: prices, quantities, order status, paid state | HIGH | Direct revenue and fraud impact; wrong state is hard to unwind at scale | D1, P1 checkout path |
| A3 | Payment tokens and the payment-provider relationship (PCI-DSS L1 scope) | HIGH | Scope drives audit cost for the whole service; tokens only stored per input [A] | E4 link, F6, D1 |
| A4 | Service secrets: DB password, payment-provider key, DIAL API key | HIGH | Any one of them opens a major asset; rotation is not automated, so exposure persists | D3 Kubernetes secrets |
| A5 | Checkout availability (3 replicas, Postgres as source of truth) | HIGH | Checkout is customer-facing across web, 12 apps and 1,400 POS terminals; outage is immediate and visible | P0, P1, D1 |
| A6 | Gift message and order note | MEDIUM | Free text that may hold personal data; sent to the model prompt [A] | F9 prompt, D1 |
| A7 | Model prompts and outputs, including the DIAL audit trail | MEDIUM | Carries cart and free-text content to a third party; full retention unconfirmed [A] | F9, F10, D5 |
| A8 | Logs, metrics and traces content | MEDIUM | Shared stack with wide readership; PII or tokens in payloads unconfirmed [A] | F8, D4 |
| A9 | Cart summary text shown to shopper | MEDIUM | Output of an untrusted-input model; rendered in web and app; no effect on price [A] | F11, E1 |
| A10 | Redis cache entries (cart state, repeated reads, cart summaries) | MEDIUM | Copies of A1/A2 data in a second store; cache key scheme unknown [A] | D2 |
| A11 | Product titles and descriptions | LOW | Public catalog content; integrity matters (it feeds the prompt) but the data is not private | E3 seller input, F12 |

## Ranking notes

- HIGH assets are those where one exposure or one wrong state is already a reportable event (A1, A2, A3, A4) or where checkout stops (A5).
- A6 to A10 are MEDIUM because they are private or integrity-relevant but are copies of, or outputs derived from, HIGH data, or their content is unconfirmed.
- A11 is LOW on confidentiality. Its integrity risk is carried by the prompt-injection threat (T14), not by the asset rank.
