# Example — Classic service blueprint (Scenario A)

**Context (one paragraph):** A customer requests a refund for an online order. Channels: web account + email. Backstage: support team + order/payment systems. Goal: refund processed and customer notified. No AI participant — this is a classic service.

## Blueprint (Markdown table)

Columns are journey steps, left-to-right in time. Note the **event-driven rule** in action: the *Order DB* appears as a **read** block early and a separate **write** block at processing — never one reused block.

| Lane | S1 · Request refund | S2 · Validate eligibility | S3 · Approve | S4 · Process refund | S5 · Notify |
| --- | --- | --- | --- | --- | --- |
| **User Actions** | Submits refund request | — | — | — | Reads outcome |
| **Frontstage** | Refund form → confirmation shown | "Under review" status | "Approved" status | — | Confirmation email |
| **Backstage** | Support system creates ticket | Eligibility check vs policy | Agent reviews & approves | Triggers refund | — |
| **Support Processes** | Order DB *(read)* | Refund policy *(read)* | Ticket system | Payment gateway *(write)* → Order DB *(write status)* | Notification service |

## Diagram (Mermaid, event-driven, left-to-right)

```mermaid
flowchart LR
  subgraph UA[User Actions]
    U1[Submit refund request] --> U5[Receive outcome]
  end
  subgraph FS[Frontstage]
    F1[Refund form + confirmation] --> F3[Status: under review] --> F5[Confirmation email]
  end
  subgraph BS[Backstage]
    B1[Create ticket] --> B2[Eligibility check] --> B3[Agent approves] --> B4[Trigger refund]
  end
  subgraph SP[Support Processes]
    DBr[(Order DB - read)]
    POL[Refund policy]
    PAY[(Payment gateway - write)]
    DBw[(Order DB - write status)]
    NSV[Notification service]
  end
  U1 --> F1
  F1 --> B1
  B1 --> DBr
  B2 --> POL
  B4 --> PAY
  PAY --> DBw
  DBw --> F5
  F5 --> U5
  NSV --> F5
```

## Audit notes

- **Assumptions to verify:** (1) refund eligibility is policy-checkable without a manager step; (2) one approval level is enough; (3) refunds go to the original payment method only.
- **Missing handoffs / dependencies:** failure path (refund declined) not yet mapped; partial-refund case not covered; the "Agent approves" step assumes the ticket carries the order context from S1.
