# K 3.W.1 — JTBD and AI feasibility gate

Case A — Meridian Retail Group. Feature: AI availability assistant on the product page (click-&-collect).
Source: `modules/300-design/300-wide-katas.md`, K 3.W.1 brief; `modules/001-reference-cases.md`, Case A.
Status: draft, write mode. Verdicts rest only on the kata brief, not on checked client facts (see Assumptions).

## 1. JTBD

**User:** the click-&-collect shopper. The store associate is out of scope.

> When I need an item today and a Meridian store is nearby, I want to know whether it is collectable
> there right now, so I can pick it up on my way without a wasted trip.

Check: the motivation names the shopper's knowledge, not a widget. The outcome is "no wasted trip",
which the shopper can feel, and the business measures it as the ~7% of click-&-collect orders
cancelled at pickup (Case A, pain points).

Hidden solution-assumption (self-critique, not run in a fresh chat): "know" assumes the shopper wants
a prediction before reserving. They may prefer a hold or a guarantee. The assistant can only estimate
(see Branch 2), so the outcome clause is "without a wasted trip", not "with a guarantee".

## 2. Feasibility checklist

Verdict key: Y = yes, C = conditional, N = no.

```text
Branch 1 — AI IN THE PROCESS (us using AI to design/deliver)        C
  - Client permits AI tools for delivery?                           Y  CodeMie pre-approved
  - Sensitive data kept out of AI inputs?                           C  non-PII stock/store metadata only; third-party tools need anonymised input
  - Approved toolset named?                                         Y  see §4
Branch 2 — AI IN THE PRODUCT (the availability assistant itself)    C
  - Stock data ready and fresh enough for the promise we'd make?    C  SAP sync 15–30 min stale: estimate yes, exact units / hold no
  - Regulatory framework clear (GDPR/CCPA; AI Act class)?           C  GDPR/CCPA only if the surface personalises; AI Act high-risk not expected, unconfirmed
  - Worst case understood: who is harmed if the estimate is wrong?  Y  shopper: wasted trip, churn; Meridian: cancelled order, trust loss
```

## 3. Verdicts

| Branch | Verdict | Rationale (one line) |
|---|---|---|
| 1 — AI in the process | **Conditional** | CodeMie is pre-approved; third-party AI is allowed only with anonymised, non-PII inputs, so every prompt needs that check. |
| 2 — AI in the product | **Conditional** | Stock data is 15–30 min stale, so the assistant may say "likely available" but must not promise units or a hold, and the AI Act class is unconfirmed. |

Overall: proceed to K 3.W.2 on these conditions. This is not a "no" on either branch.

Conditions to carry forward:
1. No customer identity or order history in any AI input (Branch 1).
2. The UI shows a confidence state and a fallback, never a guarantee (Branch 2, feeds K 3.W.5–3.W.6).
3. Ask Legal (Asha Sundaram, Head of Privacy & Legal) to confirm the AI Act class before launch. Open.
4. If the surface personalises (for example a "your store"), re-run the GDPR/CCPA row.

## 4. Approved tool list for the rest of the series

| Tool | Status | Constraint |
|---|---|---|
| EPAM CodeMie (Claude) | Approved | Pre-approved by the client; default tool |
| DIAL | Approved (EPAM) | Default tool in the course; inputs stay non-PII |
| Claude, ChatGPT, Gemini | Permitted | Anonymised inputs only |
| v0, Lovable, Claude Artifacts | Permitted | For K 3.W.6 prototype; anonymised inputs only, no real customer data |
| Spreadsheet tool | Approved | For K 3.W.4 |

Not approved: any tool given customer identity or order history; any tool not on this list until checked.
Training material only, no client data in personal tools (`modules/010-onboarding/010-onboarding.md` §1.6).

## Assumptions (please confirm or correct)

- A1. DIAL and the spreadsheet tool are in the list from the course default-tool note, not from the Meridian brief. If Meridian's policy covers only CodeMie plus anonymised third-party tools, drop DIAL.
- A2. "Client permits AI tools for delivery" = Y is read from "CodeMie is pre-approved". Confirm there is no contractual exclusion.
- A3. The worst-case row is Y because the harm is stated in the Case A pain points. Severity (churn, cost per cancellation) is not quantified.
- A4. The self-critique of the outcome clause was done by me, not in a fresh AI session (optional step 6).

## Carries forward

- K 3.W.2: JTBD and the "stale data, no guarantee" condition frame the journey map.
- K 3.W.5: conditions 1–2 become AI-specific acceptance criteria.
- Open item: AI Act class confirmation.
