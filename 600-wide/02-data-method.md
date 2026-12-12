---
case: Meridian Retail Group — Click & Collect
kata: K 6.W.3 — Generate realistic, varied, PII-safe test data
consumes: 600-wide/01-test-cases.md
date: 2026-12-12
author: Dmitry Stoyanov (draft written by the tutor in write mode; review and edit)
---

# Data method — `02-test-data.json`

1. **Tool:** records written directly by the tutor (Claude Code) and built with a Python script, then re-loaded to check JSON validity. No separate AI-chat run with the kata's step 2/3 prompts.
2. **Fields:** the 5 kata fields (`customer_id`, `order_id`, `store_id`, `payment_method`, `loyalty_number`) plus `customer_name`, `email`, `phone`, `order_lines`, `loyalty_status`, `loyalty_tier`. Added because the edge cases (long name, scripts, stitch pair, expired card) need them.
3. **Obfuscation:** nothing was derived from production, so every value is invented, not masked. Names, emails (`.test` TLD), phones (555 ranges) and payment tokens (`tok_fict_*`) are fictional; shape is kept, no field is dropped.
4. **Payment shape:** no card numbers. German SEPA uses an IBAN-shaped `DE00 …` placeholder with an invalid checksum; a checksum-validating system will reject it.
5. **Variety:** 5 market bands (IT, DE, JP, UK, US) plus SE/DK/FR; 8 payment types (Postepay, SEPA, PayPay, Visa, Apple Pay, Satispay, Klarna split-pay, none); tiers none/basic/silver/gold/platinum; 1 to 20 order lines.
6. **Edge categories:** boundary (empty fields, 128-char name, 20-line order); special characters (ü vs ue, ß, apostrophe, half-width kana); scripts (Latin, kana, kanji, Arabic); cross-region (IT customer in Berlin, SE customer in Copenhagen); semantic (one loyalty number on two customer IDs, tiers conflicting); malformed (impossible store ID, expired loyalty card).
7. **Traceability:** each record lists the rows of `01-test-cases.md` it feeds in `_cases`; all 20 cases are referenced at least once.
8. **Intentionally missing:** regions not live in Phase 1 (out of scope per `00-test-plan.md`); PCI-scope card data; QR images and ID documents (cases 12, 17, 20 need scenario setup, not input records).
9. **Weak spots:** case 06 (country not live) has no matching record, since Case A names no such country; case 20 maps only loosely.
10. **Reproduce:** re-run the kata's step 2 and 3 prompts with the field list above, then compare against the categories in line 6.

## Assumptions to confirm (mine, not facts from Meridian)
- **A1.** ID, order, store (`IT-MI-014`) and loyalty-number formats are invented; Case A defines none. Replace with the real patterns before any harness validates them.
- **A2.** 128 characters as the maximum name length and 20 as the maximum order lines are my choices, not Meridian limits.
- **A3.** Store codes `DE-BE-011`, `DK-CP-004`, `JP-OS-005` and others are made up; whether those stores exist and offer Click & Collect is unknown (Case A only says the Nordics are covered).
- **A4.** Whether a Swedish customer can use Klarna split-pay in a Danish store is an assumption (same as A4 in `01-test-cases.md`).
- **A5.** GDPR Art. 30 record: the kata expects Asha Sundaram's office to hold a record for data derived from production. This set is fully synthetic, so the record is this file; confirm with her office that it suffices.
- **A6.** The method note is 10 lines; the assumption list above is outside that budget.
