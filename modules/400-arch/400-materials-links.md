## 2 — Materials and Links

### Required Materials
- The Wide and Deep Theory files in this module.
- The Meridian Retail Group brief — **Reference Cases** — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-a-omnichannel-commerce-platform-for-a-global-retailer`).
- The **glossary** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md`) for architecture terms used in this module.

### Internal Knowledge
- EPAM **DIAL** and **CodeMie** as the gen-AI surfaces for diagram, ADR, and NFR generation.
- EPAM architecture accelerators and reference implementations (link from your project's EPAM Learn space).

### External References (Optional)
- [c4model.com](https://c4model.com/) — the C4 notation.
- [Michael Nygard — Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — the ADR pattern.
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) — the seed for the AI security kata.

### Reference Cases and task menu

This module runs on **Reference Cases** — Case A — Meridian Retail Group (Learn portal or curriculum repo: `./modules/001-reference-cases.md#case-a-omnichannel-commerce-platform-for-a-global-retailer`) — the omnichannel-commerce platform whose carry-forward chain you inherit from the Design module. Use a real architecture problem from your current project if you have one; otherwise stay on Meridian across every kata so your artefacts compound. The Meridian tasks this role naturally handles:

1. Mine the four-layer context from the Meridian brief and surface its implicit assumptions.
2. Generate three conceptually different ways to bridge online and in-store inventory while SAP ECC stays the source of truth, and choose one with a trade-off matrix.
3. Draw the C4 L1 + L2 for Phase 1 (unified identity + cart + checkout) and one integration contract for the POS cart-lookup.
4. Author the three load-bearing ADRs (headless-commerce choice, Kafka/Outbox eventing, identity provider) with Agent-Readable Summaries.
5. Write the seven Phase 1 NFR budgets across latency, cost, quality, reliability, and security & compliance.
6. Run a fresh-session pre-mortem against the pack for the Black Friday peak, hostile EU-checkout inputs, and a SAP/Stripe outage.
