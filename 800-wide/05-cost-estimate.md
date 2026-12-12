# 05 — Cost estimate: `cart-api` for a month, and the cap

**Kata:** K 8.W.5 — Cost the app for a month and set a cap (`modules/800-infra-oper/800-wide-katas.md`)
**Running case:** Case A — Meridian Retail Group (MRG), service `cart-api` (`modules/001-reference-cases.md`)
**Consumes:** `01-stack-map.md` (K 8.W.1: components, ops/product split)
**Status:** DRAFT (write mode). Written by the tutor; arithmetic re-checked by hand below. Prices, threshold, cap and owner are assumptions to confirm (see end).

## 1. Cost profile (kata input, unchanged)

| Item | Value |
|---|---|
| Cloud rent | 3 pods + 1 Postgres + 1 Redis + 1 load balancer ≈ $1,500 / month (flat) |
| AI input tokens / call | 1,200 |
| AI output tokens / call | 200 |
| AI calls / month | 3,000,000 |
| AI price | $2.50 / M input · $10 / M output |

## 2. Line-by-line breakdown

| Line | Arithmetic | Result |
|---|---|---|
| Cloud rent (flat) | given | **$1,500** |
| AI input tokens | 3,000,000 × 1,200 = 3,600,000,000 tokens = 3,600 M | |
| AI input spend | 3,600 M × $2.50 | **$9,000** |
| AI output tokens | 3,000,000 × 200 = 600,000,000 tokens = 600 M | |
| AI output spend | 600 M × $10 | **$6,000** |
| **AI meter subtotal** | $9,000 + $6,000 | **$15,000** |
| **Monthly total** | $1,500 + $15,000 | **$16,500** |

**Hand check (kata step 2):** input alone is 3,000,000 × 1,200 × $2.50 / 1,000,000 = $9,000, so a total under $5,000
would mean the volume was dropped. It was not. Note the theory's "~$9,000 of AI" figure is the **input side only**
(`modules/800-infra-oper/800-wide-theory.md`, Block 3); output adds $6,000, so the real meter is $15,000.
Output is 1/6 of the tokens but 40% of the AI bill, because it costs 4× per token.

## 3. Shape: rent vs meter

| | $ / month | Share | Behaviour |
|---|---|---|---|
| Cloud rent | 1,500 | 9% | Sticky, flat; an overspend here is rightsizing |
| AI meter | 15,000 | 91% | Scales with calls × tokens; an overspend here is a runaway or a traffic jump |

The meter is ten times the rent. A $1,500 error in rent is noise; a 10% error in volume or tokens is $1,500.

**If traffic doubles** (theory's check-your-thinking): rent stays ≈ $1,500, the meter goes to ≈ $30,000, total ≈ $31,500.
**With retries:** every retried model call is billed again. The incident in `04-incident-runbook.md` (H3, slow gateway
piles up requests) is exactly the case where a struggling feature costs *more than double*: +20% retried calls = +$3,000.

## 4. Attribution owner

- **Spend owner (P&L):** the team that owns the `cart-api` summarise feature — the Checkout / cart product team at MRG,
  budget line labelled `cart-summarise`. **Not** "the platform team": platform runs the floor and the gateway, the feature
  team decides the feature is worth its cost (theory Block 3, "Where you still own the call").
- **Named person:** TBD. Case A lists no checkout product owner; Lena Park (internal Product Lead) is a candidate but is
  my guess, not a fact from the case.
- **Cap configuration owner:** platform / ops (DIAL budget limit on the `cart-summarise` key). Decision on the number: product owner.

## 5. Threshold and verdict

- **Threshold (assumption):** ship if monthly cost < **$20,000** *and* the summarise step clears a usefulness check.
  The kata gives no threshold; $20,000 is my placeholder for MRG, not a number from the case.
- **Result:** $16,500 < $20,000 → under the line, but with only **$3,500 (17.5%) headroom**, and 91% of the bill is the
  unbounded part.
- **Verdict: `ship-with-mitigation`.**
  1. Set the gateway cap and alert below (the mitigation that makes the verdict safe).
  2. Cut input tokens: 1,200 → 800 saves 3,000,000 × 400 × $2.50 / 1M = **$3,000/month** (illustrative; needs a prompt
     check that quality holds, owner: product).
  3. Decide the value side: whether the summarise step earns $15,000/month is not an ops call — it is the usefulness check.

## 6. Gateway cost cap (DIAL budget limit)

The cap bounds the **AI meter only** (rent is not billed through DIAL), so it is set against the $15,000 baseline.

| Control | Value | Reasoning |
|---|---|---|
| Expected AI spend | $15,000 / month (≈ $500 / day) | Section 2 |
| **Alert (soft)** | **$16,500 / month** (110%) | Must sit *under* the cap, and above baseline so it does not fire every month |
| **Hard cap** | **$18,000 / month** (120%) | Room for ~20% retries/seasonal rise; stops the Team A style loop ($18,000 month in the theory) at one month's expected spend |
| Daily alert | > $750 / day (1.5× daily baseline) | Catches a runaway in a day, not at month-end |
| On breach | Gateway refuses the call; `cart-api` falls back to the full cart without summary | Needs the fallback path from the guardrails list (theory Block 4); confirm it exists |

**Trade-off to decide:** at doubled traffic the cap ($18,000) is hit around mid-month and the summarise feature stops for
real customers. That is the cap working as designed, but the product owner must accept it or raise the number
beforehand. Better a planned limit than a surprise one. Also note Black Friday style peaks in a retail case.

## Assumptions and open items (please confirm or correct)

1. **Prices ($2.50 / $10 per M tokens)** are the kata's numbers. I did **not** verify them against the current provider
   list in this session — kata says "verify against the current list". Which model sits behind DIAL for `cart-api` is
   not stated either.
2. **Cloud rent $1,500** is given, not derived from instance prices; the 3-pod count matches the fallback sample, not the
   Case A brief. Autoscaling headroom is not included.
3. **$20,000 threshold, 110%/120% alert and cap, $750 daily alert** are my proposals, not MRG policy.
4. **Spend owner** is a role, not a named person.
5. **Retry share (+20%)** is an illustrative figure; no real retry rate exists in this pack.
6. **Cache hit / prompt-trim savings** ($3,000) are illustrative and untested.
7. Not included: Postgres/Redis growth, data transfer, observability stack cost, AI-gateway platform cost.

## Check against the kata

- Line-by-line breakdown, hand-checked: **yes**
- Total split into cloud rent and AI meter: **yes**
- Spend owner named: **role only**
- Ship / ship-with-mitigation / reject line vs threshold: **yes (threshold assumed)**
- Gateway cap with alert under it: **yes**
- Not done: price list not re-verified; no agent/AI run (arithmetic done by the tutor).
