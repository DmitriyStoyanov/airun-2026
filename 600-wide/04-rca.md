---
case: Meridian Retail Group — Click & Collect
kata: K 6.W.5 — Root-cause the most painful defect and write a guard test
consumes: 600-wide/03-defects.md (D1), 600-wide/01-test-cases.md (format)
date: 2026-12-12
author: Dmitry Stoyanov (draft written by the tutor in write mode; review and edit)
---

# Root cause and guard test — D1 (store finder)

> **Read this first.** D1 was seen on Argos UK (a public analogue, not Meridian), once, and the cause was never checked. Nothing below is confirmed. The root cause is the **leading hypothesis**, and each hypothesis lists the check that would confirm or kill it. Picking D1 over the fallback seed was the learner's decision; D1 is the only defect in the log and is severity 3, not the "most painful" the kata asks for.

## 1. Defect summary (copied from `03-defects.md`, D1)
A customer types `Milano` into "Find a collection store" on the product page. The site silently lists Dundee (11.8 miles) and Blairgowrie (12.7 miles), each with "Select this store" and "Add to trolley". No message says the place was not recognised, and nothing shows which place was matched. Severity 3, priority 2, seen once. The customer can choose a store they never meant and reserve there; recoverable before payment.

## 2. Root cause (the condition)

**The condition that made this bug possible was that the store finder, given a place string it could not resolve, returned the stores nearest to some fallback location instead of an empty result or an error, and the result list did not show which place had been matched, so a wrong match looked the same as a right one.**

Status: **hypothesis H1, unconfirmed.**

### Hypotheses considered (mine, not AI-generated and not checked against Argos)

| # | Condition | Evidence that would confirm | Evidence that would rule it out |
|---|-----------|-----------------------------|---------------------------------|
| H1 | Unresolved input falls back to a default or fuzzy location; UI shows no matched place | Same Scottish stores for other unresolvable strings (`Berlin`, `asdfgh`, `東京`); network response for the search returns stores with no "no match" flag | Gibberish returns an error or empty list; only `Milano` misbehaves |
| H2 | `Milano` fuzzy-matches a real Scottish place name (partial string match) | The geocoder / network response shows the matched place, e.g. a town containing the string | The matched place has no textual link to `Milano`; the same stores appear for unrelated strings |
| H3 | The page ignores the typed text and keeps a stale or cached location (IP or earlier session; see S1 in `03-defects.md`) | Different stores appear in a clean browser profile or another network; no search request fires when Enter is pressed | A search request fires and its response matches the displayed stores |
| H4 | The search request failed or timed out and the UI kept the last list (swallowed error) | Console or network shows a failed or aborted request after Enter (S3 logged 6–7 console errors, not investigated) | The request succeeds and its response is the displayed list |

H1 is chosen because it is the one condition that stays true under H2, H3 and H4: in all of them the UI shows a store list without saying what it matched. If H3 or H4 turns out to be the cause, rewrite the sentence before using it.

**Evidence still to collect (about 5 minutes, by you):** open DevTools → Network, repeat the `Milano` search, and read the response; then repeat with `Berlin` and `asdfgh`. That settles H1–H4.

## 3. Guard test (format from `01-test-cases.md`)

It exercises the condition (unresolvable place, no match feedback), not the original input. It uses three other inputs that should misbehave the same way if H1 is true.

- **ID / title:** G1. Store finder never shows stores for a place it cannot resolve, and always shows the place it matched.
- **Type / category / priority:** negative · regression · 2.
- **Item / risk:** in-scope item 1 (reservation step: store choice); not tied to R1–R3. Related to case 06.
- **Preconditions:** clean browser session, no stored location, product with Click & Collect available, finder open.
- **Steps (≤4):**
  1. Enter `Berlin` (real place in a country where Click & Collect is not live) and submit.
  2. Enter `asdfgh` (gibberish) and submit.
  3. Enter `東京` (non-Latin script, no match) and submit.
  4. Enter a real in-country town and submit (control).
- **Expected:**
  - Steps 1–3: no store list. A message says the place was not recognised or not served, and asks for a town or postcode in a supported country. The previous list is cleared. No "Select this store" button is offered.
  - Step 4: stores listed, and the matched place is shown above the list.
- **Evidence to record:** the search request and response (not just the screenshot), so a silent fallback is visible.

If G1 passes on `Berlin`, `asdfgh` and `東京` but `Milano` still fails, H1 is wrong and the cause is specific to that string (H2). Add a case for it.

## 4. Recommended fix (one sentence)
Make the store finder return an explicit "no match" state for any place it cannot resolve, and display the resolved place name above every result list, so a wrong match is visible to the customer and testable.

## Carry to Meridian
Meridian's store lookup is not documented in Case A. The same condition applies wherever free text is resolved to a store (pickup store selection, case 06). Whether Meridian's finder has this behaviour is unknown; G1 would be the first thing to run against a Meridian QA environment.

## Assumptions and open items
- **A1.** All four hypotheses are mine. Kata step 2 suggests asking an AI chat for 3–5; I did not run one, so no AI session is recorded here.
- **A2.** Expected behaviour (empty result plus message) is my assumption, the same one as A4 in `01-test-cases.md`; the product owner has not confirmed it.
- **A3.** `Berlin`, `asdfgh` and `東京` are inputs I chose; I have not run them on Argos. G1 is untested.
- **A4.** D1 reproducibility is one run. Re-run `Milano` before filing the defect.
- **A5.** Severity and priority are still my estimates.
- **Next:** K 6.W.6 (test report) consumes this file. With one low-severity defect from a non-Meridian site, expect the report's release recommendation to rest mostly on `[ESTIMATED]` inputs.
