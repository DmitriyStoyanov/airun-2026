# 04 — Evidence pack: T-10 ownership check (IDOR), cart-api stand-in

**Kata:** K 9.W.5 — Implement one control and document it (`modules/900-security/900-wide-katas.md`)
**Running case:** Case A — Meridian Retail Group, `cart-api` (`modules/001-reference-cases.md`)
**Input:** `900-wide/03-mitigation.md` (Preventive control, T-10)
**Path:** menu path 4 (API auth), object-level ownership variant
**Status:** DRAFT (write mode). The control is implemented in a **sandbox stand-in** (`~/git/cart-api-sandbox`), not in Meridian's real `cart-api`. Written by the tutor; not reviewed.

## 1. Control identity

| Field | Content |
|---|---|
| Control | Object-level ownership check on cart and order reads |
| Framework mapping | SOC 2 CC6.1 (logical access) **[assumption: not confirmed with the security champion; ISO 27001 Annex A.8.3 is the alternative]** |
| Description | The service takes the caller's identity from the validated token. A cart or order is returned only if its `customer_id` equals the token subject. Otherwise the answer is the same 404 body as for a missing id, so the response does not reveal whether an object exists. |
| Scope | `GET /carts/{id}`, `GET /orders/{id}` in the sandbox. **Not covered:** random/non-sequential ids (in the K 9.W.4 design, not built), the detective and responsive controls, real token validation (sandbox tokens are fake: `token-<user>`), any other route. |
| Owner | Tomás Reyes, Lead Architect (design and review) **[role proposal from K 9.W.4, not confirmed]**. Implementer: `cart-api` engineering lead, unnamed in Case A. Residual-risk approver: Asha Sundaram **[proposed, not confirmed]**. |
| Residual risk | Per `03-mitigation.md` §3-4: est. 4x5 = 20 Critical → 2x5 = 10 High, **only valid once the same test passes on the real service**. Expiry 2027-01-12. This sandbox run does not lower the real risk. |

## 2. Test method

Bypass case, not the happy path: account `bob` (token `token-bob`) requests `alice`'s cart `c-1001` and order `o-2001` by id.

- **Procedure:** `cd ~/git/cart-api-sandbox && python3 -m unittest -v tests.test_idor`
- **Test file:** `tests/test_idor.py` (5 tests: owner reads own cart and order = 200; bob reads alice's cart = must not leak; bob reads alice's order = must not leak; denial body identical to a missing id; no token = 401).
- **Before the fix** (`evidence/app.vulnerable.py.txt`, lookup by id only): **3 of 5 failed**. `bob` got `200 {'customer_id': 'alice', 'items': ['kettle']}` for alice's cart. IDOR reproduced. Log: `evidence/test-before-fix.log`.
- **After the fix** (`evidence/fix.diff`, one condition: `or obj["customer_id"] != subject`): **5 of 5 passed**. Log: `evidence/test-after-fix.log`.
- **Test date:** 2026-12-13, Python 3.12.7, run by the tutor.
- **Commit SHA:** `<fill in after your commit: git -C ~/git/cart-api-sandbox rev-parse --short HEAD>` (not committed by the tutor; until then the reference is the files above, timestamped 2026-12-13).

## 3. Monitoring (design intent — NOT implemented)

- Metric: distinct customer ids read per token per window, and count of ownership denials (404s from the ownership check) per token.
- Threshold: more than N distinct ids or M denials in a window. **N, M and the window are placeholders** until a normal-traffic baseline exists.
- Paged: Dmitry Stoyanov, Infrastructure & Ops (per `03-mitigation.md`) **[role proposal]**.
- Nothing in the sandbox logs or alerts today. The sandbox silences request logging.

## 4. Audit trail

| Field | Content |
|---|---|
| Log location | Test output only: `~/git/cart-api-sandbox/evidence/*.log`. No application audit log exists. |
| Retention and legal basis | None — kata artefact. For production: **UNKNOWN**, needs Privacy & Legal (Asha Sundaram's office) and the DIAL/log platform owner. |
| Immutability | None — kata artefact. |
| Access control | Local files on the learner's machine. |

## 5. Assumptions and open items

1. The sandbox is a stand-in written for this kata. A pass here proves the logic, not that Meridian's `cart-api` has the flaw or the fix.
2. The first real action stays the two-account test against the real service (`03-mitigation.md` §5 item 4).
3. SOC 2 CC6.1 mapping is my assumption.
4. Random ids, audit log, alerting and kill-switch flag are not built.
5. Nothing is committed yet; SHA is a blank to fill. No push.
6. Optional: run `/security-review` on the sandbox diff (the kata mentions it); not done.
7. Written by the tutor in one pass; no review.

## 6. Sources

- `modules/900-security/900-wide-katas.md`, Kata K 9.W.5
- `modules/900-security/900-wide-theory.md`, Block 4 (control classes, residual-risk contract)
- `900-wide/03-mitigation.md`, `900-wide/02-risks-notes.md`
