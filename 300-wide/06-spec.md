# SPEC.md — Graded confidence label for click-&-collect

K 3.W.7 · Case A — Meridian Retail Group. Read `06-context.md` first.
Behaviour source of truth: `300-wide/04-ai-ac.md` (AI-AC IDs below). Flow and copy reference: `300-wide/05-mockup.html`.
**Token names, type scale, spacing and placements are placeholders `[A]`**: the mockup is grey and unbranded on purpose, so the visual values are my proposal, not Meridian's design system. `[P]` = placeholder number.

## 1. User story and base AC

As a click-&-collect shopper, I want the product page to tell me how likely the item is to be waiting at my chosen store, and when that was last checked, so that I can decide whether to travel, pick another store, or ask the store first.

Base AC (unchanged, from `04-ai-ac.md` §2): AC1 indicator per nearby store · AC2 "Not collectable nearby" + delivery option · AC3 omit a store with no data · AC4 tap a store → last-confirmed time + distance.

## 2. AI-AC refinement (6 slots)

Three AI-AC are fully refined (AI-AC1, AI-AC2, AI-AC4). AI-AC3 and AI-AC5 are wired in section 3 and AI-AC6 is carried verbatim in section 6.

### R1 — from AI-AC1 (confidence bands)

| Slot | Value |
|---|---|
| Component | `AvailabilityIndicator` |
| Variant | `likely` (`c ≥ 0.85` `[P]`) · `low` (`0.50 ≤ c < 0.85` `[P]`) · `check-first` (`c < 0.50` `[P]`) |
| Color token | `likely`: `color.text.default` on `color.surface.default`, border `color.border.strong` · `low`: `color.text.default` on `color.surface.muted`, dashed border `color.border.strong` · `check-first`: `color.text.on-inverse` on `color.surface.inverse`. No `color.*.success` token in any band. |
| Typography | `typography.label.m` (semibold) for the label text |
| Placement | Inline, directly under the store name row, above the stamp, inside the store card on the product page |
| Visual gate | Exactly three label strings are renderable: "Likely in stock", "Low chance", "Check first". Rendering "In stock" or "Available now" anywhere fails the gate. Bands must differ by more than colour (text + border style), so they survive greyscale. For `c` = 0.84 / 0.85 / 0.49 / 0.50 the rendered label is Low chance / Likely / Check first / Low chance. |

### R2 — from AI-AC2 (fallback / refusal)

| Slot | Value |
|---|---|
| Component | `AvailabilityIndicator` (variant `check-first`) + `FallbackNextStep` |
| Variant | `check-first/stale` (signal older than 30 min `[P]`) and `check-first/no-score` (no score returned or 4 s timeout `[P]`) share one layout |
| Color token | Same as `check-first` in R1. The call button uses `color.action.primary`; no success or positive colour. |
| Typography | `typography.body.m` for "Ask the store before you travel"; phone number in `typography.label.m` |
| Placement | `FallbackNextStep` directly below the stamp inside the store card; the call button is full width and the first action in the card |
| Visual gate | When `signal_age_min > 30` or no score: label "Check first", the text "Ask the store before you travel", a tappable store phone number (`tel:` link). The same next-step text also shows for the `c < 0.50` band (C3). No positive state, no "Request to collect" as the primary action. |

### R3 — from AI-AC4 (disclosure and honest stamp)

| Slot | Value |
|---|---|
| Component | `DisclosureLine`, `SignalAgeStamp`, `SignalAgePopover` |
| Variant | Stamp: `age` ("last checked N min ago") and `unknown` ("No recent stock signal"). Popover: closed / open |
| Color token | `color.text.muted` for stamp and disclosure; popover surface `color.surface.muted`, border `color.border.subtle` |
| Typography | Stamp `typography.body.s`; disclosure `typography.caption` |
| Placement | Stamp: one line under the label. Disclosure: one line under the stamp, on every band and every state except `loading`. Popover: opens below the label on tap, inside the card |
| Visual gate | N is `signal_age_min` for that SKU at that store, never the sync time. Popover text: "Stock signal age for this item at this store: N min. We can't hold this item for you." Disclosure line "Estimate, not a guarantee." present in every band. |

## 3. Components

| Component | States | Props / data | Tokens | Linked AC |
|---|---|---|---|---|
| `AvailabilityIndicator` | `loading` · `likely` · `low` · `check-first` | `band`, `c`, `signal_age_min` (from server; UI never derives band) | see R1, R2 | AI-AC1, AI-AC2, AI-AC3, AI-AC6 |
| `SignalAgeStamp` | `age` · `unknown` | `signal_age_min` | `color.text.muted`, `typography.body.s` | AI-AC4 |
| `SignalAgePopover` | `closed` · `open` | `signal_age_min` | `color.surface.muted`, `color.border.subtle` | AI-AC4 |
| `DisclosureLine` | `visible` | static copy | `color.text.muted`, `typography.caption` | AI-AC4 |
| `FallbackNextStep` | `phone` · `no-phone` | `store_phone` `[A]` | `color.action.primary`, `typography.body.m` | AI-AC2 |
| `PickupFeedbackPrompt` | `idle` · `answered-yes` · `answered-no` | `store_id`, `sku`, `band`, `c`, `signal_age_min`, `ts` | `color.border.strong`, `typography.label.m` | AI-AC5 |

States of `AvailabilityIndicator` (the whole feature):

| State | Trigger | Shows |
|---|---|---|
| `loading` | Scoring call pending, under 4 s `[P]` | Skeleton placeholder (two bars). No label, no previous value. |
| `likely` | `c ≥ 0.85` and signal age ≤ 30 min `[P]` | "Likely in stock" + stamp + disclosure |
| `low` | `0.50 ≤ c < 0.85` and signal age ≤ 30 min `[P]` | "Low chance" + stamp + disclosure + "Ask the store before you travel" |
| `check-first` | `c < 0.50`, or signal age > 30 min, or no score, or 4 s timeout `[P]` | "Check first" + next step + phone, per R2 |

Precedence when states overlap: stale/no-score/timeout wins over any band, so a stale `c` of 0.95 renders `check-first`.

Latency (AI-AC3): label and stamp resolve within 1.5 s at p95 `[P]`; until then `loading`; at 4 s `[P]` switch to `check-first/no-score`. Never show a stale label while loading.

Feedback (AI-AC5): on the pickup-confirmation screen show "Was the item there?" (Yes / No). A "No" logs `store_id`, `sku`, `band`, `c`, `signal_age_min`, `ts`; the shopper sees an apology and the next step, not the logged fields. Dashboard needs report rate and per-band pickup-success rate within 24 h `[P]` (back-end task, not UI).

## 4. Design tokens (placeholders)

| Token | Used for | Value |
|---|---|---|
| `color.text.default` | Label text, `likely` and `low` | project value `[A]` |
| `color.text.muted` | Stamp, disclosure | project value `[A]` |
| `color.text.on-inverse` | Label text, `check-first` | project value `[A]` |
| `color.surface.default` / `.muted` / `.inverse` | Label backgrounds by band, popover | project value `[A]` |
| `color.border.strong` / `.subtle` | Label border (solid for `likely`, dashed for `low`), popover | project value `[A]` |
| `color.action.primary` | Call button | project value `[A]` |
| `typography.label.m` / `typography.body.m` / `typography.body.s` / `typography.caption` | See components | project values `[A]` |
| `spacing.sm` / `spacing.md` | Gaps inside the store card | project values `[A]` |

Rule: token names are the contract; if Meridian's token set differs, map by role and keep the "no success colour in `low` / `check-first`" rule.

## 5. Assets and data references

| Reference | Resolves to |
|---|---|
| Flow, copy, 6 demo states | `300-wide/05-mockup.html` (open in a browser; use the DEMO CONTROL buttons) |
| Behaviour and thresholds | `300-wide/04-ai-ac.md` §3, §4 (test hints) |
| Decision and conditions C1–C4 | `300-wide/03-decision.md` |
| Score and signal age per SKU × store | Server response fields `band`, `c`, `signal_age_min` `[A]` |
| Store phone number | Store master data field `store_phone` `[A]` (not verified to exist per store) |
| Band edges, staleness, latency numbers | Config keys, values from the C1 back-test and the SAP sync `[P]` |
| Icons / images | None. Product image is a placeholder in the mockup. |

## 6. Negative AC (carried verbatim from AI-AC6)

The UI MUST NOT:

- show "In stock", "Available now" or any green positive state in the "Low chance" or "Check first" bands;
- state a unit count;
- promise or imply a guaranteed hold;
- show different bands for the same SKU × store on product page, search and basket (one server-side band, C2).

Violation of any of these is a release blocker.

## 7. Test hooks for the agent

Each clause has a test in `04-ai-ac.md` §4. The agent must write these before the UI: band boundary values 0.84 / 0.85 / 0.49 / 0.50; signal age 29 / 31 min; scoring latency 1.4 / 1.6 / 4.1 s; stamp uses signal time not sync time; DOM/string scan for forbidden labels and digits next to stock on product, search and basket.

## 8. Mockup vs spec: differences to resolve before build

- The mockup has "Request to collect anyway" on `check-first` and "See other stores (release 2, not built)". Neither is in the AI-AC. **Not part of this spec**; build only if the owner confirms. (Open question for Sarah Chen.)
- The mockup is grey with no tokens; do not copy its CSS.
- The mockup's AI-AC2 stale threshold and band edges are the same `[P]` values as above.

## Definition of Handoff Done

- [x] User story + base AC present (§1)
- [x] ≥ 3 AI-AC refined to component / variant / token / placement / visual gate (R1, R2, R3)
- [x] `06-context.md` covers feature + audience + environment + constraints + out-of-scope
- [x] SPEC lists ≥ 2 components with states + token references (§3, §4: six components)
- [~] Asset / data reference explicit and resolvable: files resolve; `store_phone`, `signal_age_min` and token values are `[A]` until engineering and design confirm. Honest status: **partly met**.
- [x] Negative AC carried into SPEC (§6)

## Assumptions and open points (confirm or edit)

- **A1. Token names and values are mine.** Meridian's real design system was not seen; names follow the kata's skeleton style (`color.text.warning-muted` etc.), but I avoided any warning/success colour on purpose.
- **A2. Placement** (under the store name, stamp then disclosure, call button first on `check-first`) is my proposal from the mockup, not a tested layout.
- **A3. `store_phone` and `signal_age_min`** may not exist in Meridian's data (same open point as A3/A5 in earlier artefacts).
- **A4. Precedence rule** (stale beats any band) is my reading of AI-AC2; AI-AC1 does not state it.
- **A5. The `low` band** next-step text "Ask the store before you travel" comes from the mockup, while AI-AC2 / C3 explicitly require it for `check-first`; applying it to `low` is my extension. Confirm.
- **A6. Not verified** by an AI coding agent run or a teammate cold read. The checkbox "enough to build without a follow-up question" is therefore a claim, not a result.
