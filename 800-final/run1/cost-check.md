# Cost check: AI summarise step on cart-api

**Input read:** `800-final/inputs/cost-profile.txt` only. Arithmetic uses the profile's values. Prices and volumes were not checked against any provider price list or traffic data.

## Inputs as given

- AI calls per month: 3,000,000
- Input tokens per call: 1,200
- Output tokens per call: 200
- Input price: $2.50 per million tokens
- Output price: $10 per million tokens
- Cloud rent: about $1,500 per month (flat), for 3 pods, 1 Postgres, 1 Redis, 1 load balancer
- Ship threshold: UNKNOWN (not given)
- Budget owner: UNKNOWN — owner needed

## Line-by-line arithmetic

| Line | Calculation | Result | Share of $16,500 total |
|------|-------------|--------|------------------------|
| Input tokens per month | 3,000,000 × 1,200 = 3,600,000,000 = 3,600 M | 3,600 M tokens | n/a |
| Input cost (AI meter) | 3,600 M × $2.50 | **$9,000** | 54.5% |
| Output tokens per month | 3,000,000 × 200 = 600,000,000 = 600 M | 600 M tokens | n/a |
| Output cost (AI meter) | 600 M × $10 | **$6,000** | 36.4% |
| AI meter total | $9,000 + $6,000 | **$15,000** | 90.9% |
| Rent | flat | **$1,500** | 9.1% |
| Total per month | $15,000 + $1,500 | **$16,500** | 100% |

- Within the AI meter: input is 60% ($9,000 / $15,000) and output is 40% ($6,000 / $15,000).
- Per call: AI meter $15,000 / 3,000,000 = $0.0050. Including rent, $16,500 / 3,000,000 = $0.0055.

## Threshold

Threshold UNKNOWN. The request gives none, so no verdict is made. Headroom for two example thresholds, labelled as illustration only, not as a threshold:

- **Illustrative $10,000 per month (proposed example):** total $16,500 is $6,500 over (65% above).
- **Illustrative $20,000 per month (proposed example):** total $16,500 leaves $3,500 headroom (17.5% of the example).

Whether the feature is worth its cost, and any cap or threshold, are human decisions. The budget owner is UNKNOWN — owner needed.

## Sensitivity (arithmetic only, for reference)

- Each +100 input tokens per call adds 300 M tokens per month × $2.50 = $750 per month.
- Each +100 output tokens per call adds 300 M tokens per month × $10 = $3,000 per month.

## Not verified

- Prices, call volume, and token counts are the profile's figures, taken as given. Steady-state monthly volume is assumed.
- No cost cap is proposed. Cap changes are human-owned.
