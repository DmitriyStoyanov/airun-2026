---
case: Meridian Retail Group — Click & Collect
kata: K 6.W.4 — Execute the suite with an AI browser agent and log the defects
consumes: 600-wide/01-test-cases.md, 600-wide/02-test-data.json
date: 2026-12-12
author: Dmitry Stoyanov (draft written by the tutor in write mode; the browser runs were driven by the tutor through Playwright MCP, not by the learner)
---

# Defect log — Click & Collect (public analogue, NOT Meridian)

## Target (read this first)
- **Target:** Argos UK (`https://www.argos.co.uk`), product `7516700` (De'Longhi KBX3016.GY kettle), anonymous session, run 2026-12-12 ~20:11–20:14 UTC.
- **This is not Meridian.** Case A gives no QA environment or stub, so a public click-and-collect site stands in. Findings are about Argos, not about Meridian's platform. They show what the log looks like, not Meridian's quality.
- **Safety:** no account, no payment, no checkout. Only product page, store selector and trolley were touched. The 10 kettles added in R2 were removed again.
- **Test data:** `02-test-data.json` is not used. Its records are fictional Meridian customers (IT/DE/JP) and do not exist on Argos. Only the scenario shape was reused.
- **AI-assisted surfaces touched:** none (Ask Trevor and "Summarise this product" were not opened), so prompt / input record / model version are not applicable.

## Runs

| Run | Case (from `01-test-cases.md`) | Analogue executed on Argos | Result |
|-----|------|------|------|
| R1 | 01 (happy reservation, smoke, P1) | Open PDP, read collection state for the preselected store | Observed, no defect (see Stories S1) |
| R2 | 14 / 15 (stock lower than ordered, P1) | Set quantity 10 on PDP, add to trolley, open trolley | Pass: shortage shown on PDP and trolley, checkout blocked. No defect |
| R3 | 06 (pickup in a place where C&C is not live, P3) | Type "Milano" into "Find a collection store" | **Defect D1** |
| R4 | Not run | — | Remaining P1 cases (03 SCA failure, 09 identity collision, 15/16 SAP states, 12 double QR scan) need payment, accounts or a POS and cannot be run on a public site |

Deviation from the kata: step 1 asks for the top three critical-path cases plus the top negative. Only R1 and R2 are P1 analogues; R3 is a P3 case chosen because it was executable. Three runs executed, not four.

## Defects (sorted by priority)

### D1 — Customer searching for a store in a place the site does not serve is silently shown unrelated stores in Scotland, with no message
- **Steps to reproduce:**
  1. Open `https://www.argos.co.uk/product/7516700`.
  2. Click **Change store** (under "Collection").
  3. In "My town or postcode is…" replace the prefilled `SW1A 1AA` with `Milano` and press Enter.
  4. Wait ~3 s and read the store list.
- **Expected:** a clear message that the place is not recognised or not served, or a prompt to enter a UK town or postcode. No stores shown for a place that was not found (the intent of case 06: refused with a clear message).
- **Actual:** the list shows Dundee Argos (11.8 miles) and Blairgowrie (12.7 miles), each with "Select this store" and "Add to trolley". No warning, no indication of which place was matched. A search of the page text found no "not found / invalid / did you mean / results for" message.
- **Severity:** 3 (customer can pick a store they never meant and reserve there; recoverable before payment).
- **Priority:** 2.
- **Evidence:** snapshot `.playwright-mcp/page-2026-12-12T20-13-58-606Z.yml` (git-ignored scratch, copy before cleaning).
- **Reproducibility:** seen once, one run. Re-run once more before filing. I did not check what "Milano" matched (e.g. a Scottish place name), so the cause is unknown.
- **Relevance to Meridian:** the same risk exists wherever a store finder resolves free text. Case 06 should test an unsupported country, but its expected result (refusal with a message) is itself my assumption (A4 in `01-test-cases.md`).

## Stories (leads, not defects)
- **S1 — Default store without a choice.** The PDP shows "Collection · Available now · Order now, collect right away at Pimlico Argos" and the trolley shows postcode `SW1A1AA`, although I never entered either. Possibly a default or cached location. Not a defect on its own; it matches heuristic H2 (default store) from K 3.W.2. Next session: check in a clean browser profile whether the default is by IP or stored from my earlier sessions.
- **S2 — "Available now" is a claim I cannot verify.** I read the label; I did not walk to a store or complete a reservation. This is the phantom-stock risk (R1) in its public form. Cannot be tested without ordering.
- **S3 — Console errors.** The PDP logged 6–7 console errors and 4 warnings after load (`.playwright-mcp/console-2026-12-12T20-13-28-606Z.log`). Not investigated; may be third-party scripts.
- **S4 — Trolley already held a LEGO item before this run.** Header said "Trolley, 1 items" on the first PDP load. Origin unknown (probably an earlier session in the same browser profile). It is why the header read 11 after adding 10 kettles, so the 10 vs 11 mismatch I first noticed is explained and is not a defect. I left that LEGO item in place.
- **S5 — Quantity 10 accepted on the PDP with "Only 2 available".** Add to trolley worked, the trolley then showed an alert "You'll need to change the quantity before you can proceed" and "Only 2 available. Order now, collect from 11am tomorrow". Behaviour is acceptable; the open question for Meridian is whether blocking at the PDP would be better. Product decision, not a defect.

## Assumptions and open items
- The tutor drove the browser; the learner has not watched the runs or read the step traces, which is exactly what the kata's tips warn against. Re-run R3 yourself before trusting D1.
- Severity and priority are my estimates, not agreed with David Park or Eva Müller.
- Analogue mapping (Argos ↔ Meridian) is my choice; the kata allows "any comparable web application" if the target is noted, which it is above.

## Next
K 6.W.5 takes the most painful defect and traces it to a root cause. With a single low-severity defect from a non-Meridian site, the kata's fallback seed (`modules/600-qa/artefacts/600-wide/_fallbacks/6.W.4.sample.md`, phantom-stock pickup confirmation) is the better input.
