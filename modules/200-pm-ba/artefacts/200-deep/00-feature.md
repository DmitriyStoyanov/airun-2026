---
feature: billing-assistant
feature_type: assistant/chatbot
date: 2026-05-26
---

# AI feature frame — billing assistant

- **Feature type:** assistant / chatbot (retrieval-grounded).
- **Description:** a support assistant that answers a customer's billing question from the
  help-centre knowledge base, resolving common questions (charges, refunds, plan changes)
  without a human agent, and handing off cleanly when it cannot.
- **Product-level success metrics:**
  1. Task success — % of billing questions resolved without human handoff.
  2. Retention/return — % of users who do not re-contact about the same issue within 7 days.
  3. Satisfaction — post-chat CSAT.
- **User moment the AI participates in:** the customer asks a billing question in the help
  widget; the AI answers with a knowledge-base citation, or refuses and routes to a human.
- **Autonomy level:** draft-for-approval on account actions; answer-with-citation on information.
  Feasibility of any account-mutating action is confirmed by Architecture (M400).
