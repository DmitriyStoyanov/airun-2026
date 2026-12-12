# K 3.W.8 — Validation plan: graded confidence label

Case A — Meridian Retail Group, AI availability assistant (click-&-collect).
Consumes: `03-decision.md` (I1 + C1–C4), `04-ai-ac.md`, `05-mockup.html`. Source: `modules/300-design/300-wide-katas.md`, K 3.W.8.
Status: draft, write mode. Not run with real users. Numbers marked `[P]` are placeholders.

## What this plan tests

One decision: the product page shows "Likely in stock" / "Low chance" / "Check first" plus "last checked N min ago", instead of a firm "Available now" (I1). It tests whether a shopper can **do the task** with it, not whether they like it.

## Setup

- **Material:** `05-mockup.html`, 6 demo states (likely / low / check first / stale / timeout / loading). Test it in a browser before the first session; I did not.
- **Participants:** 5 click-&-collect shoppers `[P]`, mixed: 3 who used click-&-collect in the last 6 months, 2 who never did. Recruit through Marco Rossi's Italian stores for at least 2 (Italian wording is untested).
- **Format:** 20 min each, moderated, think-aloud. The moderator never says what a label means. Record screen and audio with consent.
- **Do not tell them** the label is AI-based before task 1; task 5 asks about it.

## Tasks (5, each starts "Show me how you'd…")

| # | Task | Path | Success | Failure signal | Maps to |
|---|---|---|---|---|---|
| T1 | Show me how you'd decide whether to drive to Store A today to collect this item. *(state: Likely in stock)* | Happy | Finds the label and the stamp, states a decision in their own words, and says the item is probably, not certainly, there | Reads it as "guaranteed"; ignores the stamp | AI-AC1, AI-AC4 |
| T2 | Show me how you'd find out when this store's stock was last checked. | Happy | Finds "last checked N min ago" without help in under 30 s `[P]` | Needs a hint; reads it as the time the item was reserved or the store opened | AI-AC4, C2 |
| T3 | This item shows "Low chance" at your store. Show me what you'd do next. | **Low-confidence** | Picks a concrete next step (other store, ask the store, or delivery) and does it | Orders anyway without noting the risk; abandons with no next step | AI-AC1, C3 |
| T4 | The page shows "Check first — Ask the store before you travel". Show me how you'd get the item today. | **Fallback** | Finds the phone number or another route and says what they would ask | Cannot find the number; thinks the item is unavailable everywhere | AI-AC2, C3 |
| T5 | You reserved the item, drove over, and it is not there. Show me what you'd expect the site to have told you, and where. | Failure recovery | Points to the label or stamp as the earlier warning; says whether it was fair | Says the site promised it; blames the store | AI-AC6, AI-AC4 |

Rules for the moderator: no leading words ("notice the label"), no explaining, and after every task ask only "What were you thinking?". Opinion questions ("do you like it?") are not part of the plan. If asked at the end, record them separately as comments, not results.

## Per-task data

Success (yes / with hint / no), time on task, first click, exact words used for the label meaning. Task 1 and task 5 add one comprehension probe: "In your words, how sure is this site that the item is there?" Score as: certain / likely / unsure / does not know.

## Success metrics for the round `[P]`

- T1, T2, T3, T4 each completed without a hint by at least 4 of 5 participants.
- At least 4 of 5 describe "Likely in stock" as probable, not certain (comprehension probe).
- No participant reads "Low chance" or "Check first" as a positive state.

If T3 or T4 fails, the C3 condition (low band is not a dead end) is not met by wording alone; that argues for I3 (nearest stores) in release 1. Record it, don't fix it in the session.

## Risk list

| Risk | Effect on results | Mitigation |
|---|---|---|
| Lo-fi mockup uses placeholder store, SKU, phone | Participants react to the fake data | Say so at the start; use a real-looking local store |
| 5 people is a small sample | Finds usability problems, not rates | Use it to find failures; the outcome number is measured in the live A/B, not here |
| Demo states are scripted, so the real model's mistakes are not seen | Over-trust in the label stays hidden | The A/B in the narrative covers it; per-band pickup success (AI-AC5) is the real test |
| Moderator leaks meaning | Inflated comprehension | Fresh moderator not on the design team; script above |
| English only | Italian wording not tested | At least 2 sessions in Italian before release in Italy |
| Request-to-collect-anyway button on "Check first" (mockup only, not in spec) | Tested behaviour is not what ships | Leave it out of T4 or mark it clearly as a prototype extra |

## Assumptions and open points (confirm or edit)

- **A1.** Participant count, time limits and pass thresholds are my placeholders, not Meridian standards.
- **A2.** I proposed the recruitment through Marco Rossi; he has not agreed. A recruiter or panel is not named.
- **A3.** The plan is checked against the AC, not run. A fresh-session challenge and a click-through of `05-mockup.html` are still open.
- **A4.** The moderator and the owner of the findings are not named. Suggest the embedded designer from Case A's team; confirm.
