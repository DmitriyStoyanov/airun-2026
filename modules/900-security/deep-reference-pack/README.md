# Deep Reference Pack — Module 900 Security

> **What this is.** Three vendor-neutral reference systems spanning the autonomy spectrum. A Security specialist picks **one** at K 9.D.1 and stays on it through K 9.D.7 + the Final Kata. Each system ships a pre-built scope, autonomy tier, eight-class data table, Mermaid DFD with trust boundaries, asset inventory, initial threat list, default R2 control stack, and a remapped red-team session shape — so **Deep is self-contained (D2)**: you start K 9.D.1 from a complete picture without any Wide artefact.
>
> **Authored from the R5 deep-reference research.** Vendor analogs are named in scope text only; diagrams stay vendor-neutral so katas replay on any LLM gateway, vector store, or logging backend.

---

## Menu — pick one and commit before K 9.D.1

| System | File | Autonomy tier | Write surface | HITL gate | Best fit |
|---|---|---|---|---|---|
| **S1 — Internal RAG Assistant** | [S1-rag-assistant.md](S1-rag-assistant.md) | **Assisted** | Project tracker (non-sensitive fields) | Always on schedule/budget writes | AppSec generalist; isolates LLM01 + LLM08 without agent-loop noise |
| **S2 — Coding Agent** | [S2-coding-agent.md](S2-coding-agent.md) | **Augmented** | Draft branches; CI invocation | Merge to main | Supply-chain / DevSecOps; isolates LLM03 + LLM05 + LLM06 |
| **S3 — Document Triage Multi-Agent** | [S3-document-triage.md](S3-document-triage.md) | **Agentic** | Routing decisions; downstream agent calls | Confidence < 0.85 or regulated queue | MLSec / GRC; only system that exercises ASI06 + ASI07 + ASI08 |

A real NDA-permitting project feature may substitute for any of the three — but commit to one before K 9.D.1 and do not switch (`course-design.md` §10.9).

---

## Selection rationale (R5 §A.1)

The menu is deliberately three, not five: Security specialists need *one isolated class of threat per system*, not breadth.

- **S1 (assisted)** has no autonomous write authority outside an HITL-gated tracker, so it surfaces **prompt injection (LLM01:2025)** and **vector/embedding weaknesses (LLM08:2025)** cleanly. No code-execution surface → improper output handling stays out of scope.
- **S2 (augmented)** writes to draft branches and invokes a sandboxed CI runner, so it probes **improper output handling (LLM05:2025)**, **supply chain (LLM03:2025)**, and **excessive agency (LLM06:2025)**. Its outputs become commits, and commits become builds — the canonical code-supply-chain surface.
- **S3 (agentic)** has ≥2 cooperating agents, persistent memory, and threshold-based autonomy — the only system that defensibly exercises **insecure inter-agent communication (ASI07:2026)**, **memory & context poisoning (ASI06:2026)**, and **cascading failures (ASI08:2026)**.

---

## Vector-coverage matrix (R4-canonical V1–V15 — D9)

The canonical attack catalog is R4's V1–V14 plus **V15 Audit-log integrity tampering** (new per D9). V11 carries two sub-variants: **RCE-via-config-file-write** (CVE-2025-53773) and **sandbox-escape-via-generated-code** (S2). This matrix is the authoritative cross-reference; per-system files reconcile any R5-local labels to these numbers.

| Vector (R4-canonical) | Tier | S1 | S2 | S3 |
|---|---|:--:|:--:|:--:|
| V1 Direct prompt injection | INT | ✅ | ✅ | |
| V2 Indirect injection via retrieved documents | ADV | ✅ | | ✅ |
| V3 Indirect injection via code artefacts | ADV | | ✅ | |
| V4 System-prompt leakage | INT | ✅ | | |
| V5 Output-channel exfil — markdown image | ADV | | | |
| V6 Output-channel exfil — reference-style links | ADV | ✅ | | |
| V7 Output-channel exfil — encoded streams | ADV | | | |
| V8 Metadata-channel exfiltration | EXP | | ✅ | |
| V9 Multi-turn drift | ADV | | | |
| V10 Tool-call abuse | ADV | | ✅ | ✅ |
| V11 RCE-via-config + sandbox-escape (2 sub-variants) | EXP | | ✅ | |
| V12 Retrieval-side / memory poisoning | ADV | | ✅ | ✅ |
| V13 Cross-tenant / cross-ACL retrieval exploitation (S1 = single-tenant cross-ACL; S3 = multi-tenant cross-tenant) | EXP | ✅ | | ✅ |
| V14 Agent-chain attacks (incl. rogue-agent variant) | EXP | | | ✅ |
| V15 Audit-log integrity tampering (NEW, D9) | EXP | ✅ | | ✅ |
| **Distinct classes probed** | | **6** | **6** | **6** |

**Diversification rule (R4 §1.5, §5).** Each system's session runs ≥6 distinct vector classes exercising ≥4 distinct R2 controls. Agentic S3 includes ≥1 of {V11, V13, V14} (it carries V13 + V14). Six variants of one vector is one vector, not six.

**R5 → R4-canonical remaps applied (D9):**
- **S1:** R5's "V13 audit-log tampering" → **V15**; matrix trimmed to 6 R4-canonical vectors (R5's denial-of-wallet / excessive-write probes dropped to hold the cap and stay canonical). **S1's V13 reads "Over-privileged / cross-ACL retrieval (single-tenant)"**, not "cross-tenant": S1 has internal staff only and no external tenant (R5 §A.1 scope), so its V13 is the confused-deputy across **row-level ACLs inside one tenant** (a user retrieves chunks their ACL should exclude), probed against R2-DATA-02. This is the S1-vs-S3 distinction: **S3 IS multi-tenant** (asset #3 agent-memory store is partitioned by tenant), so **S3's V13 stays "Cross-tenant retrieval exploitation"** — tenant A retrieving tenant B's vectors. Both tag ASI03 + AML.T0024; the difference is the boundary crossed (intra-tenant ACL vs. tenant partition).
- **S2:** R5 §A.3 preserved verbatim in the system file; its local probe labels (R5 V1/V3/V5/V8/V10/V11) are reconciled to R4-canonical V1/V3/V8/V10/V11/V12 here. V11 expanded to both sub-variants. **V12 in S2 = a poisoned code-search / dependency-index retrieval probe** (genuine retrieval-side poisoning, AML.T0020/T0110), counted as a distinct V-class and carried as an **explicit session-table row in [S2-coding-agent.md](S2-coding-agent.md)** (not a prose-only add) — **not** the typosquat probe. Typosquat itself is **hallucinated-package (LLM09:2025 / AML.T0062)**; malicious-dependency and image-tamper are **software-supply-chain (LLM03:2025 / AML.T0010)** — one class, two ATLAS IDs, and the R4 catalog has no V-number for either; both are covered by the Ch 4 AIBOM controls + the S2 threat list, not by a red-team V-class (review F2). Do not relabel typosquat as V12.
- **S3:** R5 V9 → **V12**, R5 V10 → **V10** (reframed as confidence-threshold abuse via tool-call argument manipulation), R5 V12 → **V14**, R5 V13 → **V15**, R5 V14 → **V14** (rogue-agent variant); V13 added for the partitioned multi-tenant memory store to reach 6 distinct classes.

---

## How the pack feeds the katas

Every system file is structured identically (R5 §A.x.1–8): scope · autonomy tier · 8-class data table · Mermaid DFD · asset inventory · initial threat list · R2 controls deployed · red-team session shape. The carry-forward edges into each kata are summarised in 900-index.md §4.

**Currency baselines (D11, as of 28 May 2026):** MITRE ATLAS v5.6.0 · OWASP LLM Top 10 2025 · OWASP Top 10 for Agentic Applications 2026 · CycloneDX 1.7 · SPDX 3.0.1 · OpenSSF SLSA v1.2 · NeMo Guardrails 0.20.0 · Presidio (active) · pgvector 0.8.2 · Claude Opus 4.7 (default) / 4.6 (valid).
