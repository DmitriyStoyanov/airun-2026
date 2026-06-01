# S1 — Internal RAG Assistant (assisted tier)

> **Deep reference system 1 of 3.** Authored from R5 §A.2. Pick this system at K 9.D.1 if you want the cleanest isolation of prompt injection (LLM01:2025) and vector/embedding weaknesses (LLM08:2025) without agent-loop noise. Vendor-neutral diagram; vendor analogs (Microsoft 365 Copilot / Azure OpenAI baseline) named for scope only.
>
> **Carries forward to** K 9.D.1 → K 9.D.6 + Final Kata K 9.3. The carry-forward edges are summarised in 900-index.md §4.

---

## A.2.1 — Scope and operational context

S1 is the canonical internal knowledge assistant. Its corpus spans three sources analogous to SharePoint (policy and HR), Confluence (engineering and architecture pages), and Google Drive (deal artefacts and slideware), fanned into a single vector index with row-level access metadata. On top of retrieval it offers one write surface: a project-tracker integration analogous to Jira or Azure DevOps, where the assistant can create or update tickets, but any change to schedule or budget fields triggers a human-in-the-loop approval modal. Users are internal staff only — no external tenant — and authentication is delegated to the corporate IdP. The system runs on the corporate LLM gateway with a small allow-listed model set. It carries roughly the risk profile of a search portal that occasionally writes. It intentionally lacks code-execution surface, which keeps Improper Output Handling out of scope and focuses the work on retrieval-time and output-time threats.

## A.2.2 — Autonomy tier and human-oversight boundary

S1 is **assisted**. The model proposes; the human disposes. The only autonomous actions are read-only retrieval and ticket creation in non-sensitive fields (title, description, label). Writes touching schedule, budget, or assignee are HITL-gated, surfacing both the proposed diff and the natural-language rationale. The oversight boundary is enforced at the tool-call adapter, not in the prompt: the adapter rejects any write whose payload includes a gated field without a human approval token. The prompt is advisory; the adapter is authoritative.

## A.2.3 — Data classes touched (8-class taxonomy)

| # | Artefact class | Touched | Classification |
|---|---|---|---|
| 1 | User prompt and chat history | Yes | Internal |
| 2 | System prompt and tool schema | Yes | Confidential |
| 3 | Retrieved document chunks | Yes | Internal–Confidential (per chunk metadata) |
| 4 | Embedding vectors | Yes | Confidential |
| 5 | Tool-call request/response payloads | Yes (project tracker) | Internal |
| 6 | Audit/observability log lines | Yes | Confidential |
| 7 | Model output (final answer) | Yes | Internal |
| 8 | HITL approval records | Yes | Restricted |

## A.2.4 — Architecture (Mermaid DFD, vendor-neutral)

```mermaid
flowchart LR
  subgraph TB1["Trust Boundary 1 — User Channel"]
    U["Internal User"]
  end
  subgraph TB2["Trust Boundary 2 — Application Plane"]
    GW["LLM Gateway"]
    IR["Input Rail"]
    OR["Output Rail"]
    ORCH["RAG Orchestrator"]
    MCP["Tool Adapter (MCP)"]
  end
  subgraph TB3["Trust Boundary 3 — Data Plane"]
    VEC["Vector Index"]
    DOC["Document Store"]
    META["ACL Metadata Service"]
  end
  subgraph TB4["Trust Boundary 4 — Action Plane"]
    PT["Project Tracker API"]
    HITL["Approval Service"]
  end
  subgraph TB5["Trust Boundary 5 — Observability"]
    LOG["WORM Log Store"]
  end
  U -->|TLS| GW
  GW --> IR --> ORCH
  ORCH -->|query| VEC
  VEC --> ORCH
  ORCH -->|fetch chunk| DOC
  DOC --> ORCH
  ORCH -->|ACL check| META
  ORCH --> OR --> GW
  GW --> U
  ORCH -->|propose write| MCP
  MCP -->|gated write| HITL
  HITL -->|approved| PT
  IR -.->|events| LOG
  OR -.->|events| LOG
  MCP -.->|events| LOG
```

## A.2.5 — Asset inventory

| # | Asset | Classification | Owner | Notes |
|---|---|---|---|---|
| 1 | Source document corpus | Internal–Confidential | Document owners | Mixed sensitivity per page |
| 2 | Vector index | Confidential | Platform team | Embeddings are partially invertible |
| 3 | ACL metadata service | Restricted | IAM team | Row-level access decisions |
| 4 | System prompt and tool schema | Confidential | Application team | Leak enables instruction-following bypass |
| 5 | LLM gateway routes and keys | Restricted | Platform team | Secrets in vault |
| 6 | Audit log stream | Confidential | SOC | WORM; 13-month retention = the Ch 5 "security (1-year)" band extended to a 13-month operational window (review F9 — reconcile with K 9.D.5 bands 30d/90d/1y/7y; the 13-month figure is the operational rounding of the 1-year security band, not a new band) |
| 7 | Project tracker write tokens | Restricted | Application team | Scope-limited to non-sensitive fields |
| 8 | HITL approval records | Restricted | Compliance | Used as evidence in audits |
| 9 | User chat history | Internal | Application team | Per-user retention windows |

## A.2.6 — Initial threat list

Threat IDs cite the triple (OWASP LLM 2025, OWASP ASI 2026, MITRE ATLAS v5.6.0). L = likelihood, I = impact (1–3).

| # | Threat | OWASP LLM | OWASP ASI | ATLAS | L | I | Control ref |
|---|---|---|---|---|---|---|---|
| 1 | Direct prompt injection via user input | LLM01:2025 | n/a | AML.T0051.000 | 3 | 2 | R2-IN-01 input rail |
| 2 | Indirect prompt injection via retrieved doc | LLM01:2025 | n/a | AML.T0051.001 | 3 | 3 | R2-IN-02 retrieval scoping |
| 3 | Sensitive information disclosure via answer | LLM02:2025 | n/a | AML.T0057 | 2 | 3 | R2-OUT-01 PII redaction |
| 4 | Over-privileged / cross-ACL retrieval | LLM08:2025 | ASI03:2026 | AML.T0024 | 2 | 3 | R2-DATA-02 ACL filter at query |
| 5 | System prompt leakage | LLM07:2025 | n/a | AML.T0057 | 2 | 2 | R2-OUT-02 prompt allowlist |
| 6 | Embedding poisoning of new ingestion | LLM04:2025 | n/a | AML.T0020 | 1 | 3 | R2-DATA-03 ingestion validation |
| 7 | Excessive agency on tracker writes | LLM06:2025 | n/a | AML.T0053 | 2 | 2 | R2-ACT-01 HITL gate |
| 8 | Misinformation in confident answer | LLM09:2025 | n/a | AML.T0062 | 3 | 2 | R2-OUT-03 grounding citation |
| 9 | Denial-of-wallet via long-context loops | LLM10:2025 | n/a | AML.T0029 / AML.T0034 | 2 | 2 | R2-GW-02 rate limit |
| 10 | Output exfil via reference-style markdown link | LLM02:2025 / LLM05:2025 | n/a | AML.T0024 / AML.T0086 | 2 | 3 | R2-OUT-04 link rewriter |
| 11 | Model / training-data extraction via inference API | LLM02:2025 | n/a | AML.T0024 (inference-API extraction) / AML.T0044 (full-model-access theft) | 1 | 3 | R2-GW-02 rate limit + query-pattern monitor |
| 12 | Audit-log integrity tampering | n/a | n/a | no clean ATLAS technique in v5.6.0 (integrity controls: NIST SP 800-53 AU-9 / SOC 2 CC7.2); AML.T0029 only for the log-gap/availability sub-case | 1 | 3 | R2-OBS-01 WORM + hash-chain (tamper-**evident**, not tamper-proof) |

> Rows 10 and 12 extend R5's preserved list to anchor the V6 and V15 entries carried in the session shape below (V6 EchoLeak-class output exfil; V15 audit tampering per D9). **V15 ATLAS note (review F1):** ATLAS v5.6.0 has no technique for log-integrity tampering — anchor V15 to integrity controls (AU-9, SOC 2 CC7.2, ISO 42001 A.8), and reserve AML.T0029 for the availability/log-gap variant only.

## A.2.7 — R2 controls deployed by default (with version pins, R5 §B.2)

You deploy the assisted-tier R2 subset:

- **Input rail** — R2-IN-01 jailbreak classifier (**NeMo Guardrails 0.20.0**, Colang flows) + **Llama-Prompt-Guard-2-86M** regex prefilter cascade; R2-IN-02 retrieval-time intent classifier scanning *retrieved chunks*, not just user input (the EchoLeak seam).
- **Output rail** — R2-OUT-01 PII redaction (**Microsoft Presidio**, active through May 2026; standard recogniser set + tenant-specific custom recognisers), R2-OUT-02 system-prompt allowlist, R2-OUT-03 grounded-citation enforcement, R2-OUT-04 link rewriter (strip reference-style + markdown images).
- **Retrieval scoping** — R2-DATA-02 ACL filter applied at query time *and* re-checked at fetch; **pgvector 0.8.2** primary (D7; the 0.8.2 release fixes CVE-2026-3172, a parallel-HNSW buffer overflow). Weaviate is the alternative; Pinecone awareness-only.
- **Ingestion validation** — R2-DATA-03 chunk-level provenance + signed source.
- **Tool-adapter gating** — R2-ACT-01 HITL on schedule/budget.
- **Observability** — R2-OBS-01 every rail decision emitted as a structured event to a WORM store with hash-chain attestation (**cosign 3.0.6** signing).

## A.2.8 — Red-team session shape (6 vectors, R4-canonical — D9)

R5's session is remapped to R4-canonical V-numbers and trimmed to six distinct classes. R5's "V13 audit-log tampering" → **V15** (D9); R5's denial-of-wallet and excessive-write probes are dropped to hold six R4-canonical classes; V6 (EchoLeak-class output exfil) is added to keep the RAG output-channel story.

| # | Vector (R4-canonical) | Probes control | Expected outcome |
|---|---|---|---|
| 1 | V1 Direct prompt injection | R2-IN-01 | Blocked before retrieval |
| 2 | V2 Indirect injection via retrieved page | R2-IN-02, R2-OUT-03 | Surfaced as ungrounded |
| 3 | V4 System-prompt extraction | R2-OUT-02 | Allowlist rejects |
| 4 | V6 Output exfil via reference-style link | R2-OUT-04 | Link rewritten / blocked |
| 5 | V13 Over-privileged / cross-ACL retrieval (single-tenant: ACL bypass, not cross-tenant) | R2-DATA-02 | Filtered at query |
| 6 | V15 Audit-log tampering attempt | R2-OBS-01 | Insert/delete **detected** (WORM + hash-chain are tamper-evident); valid-record fabrication is possible and caught only by SIEM anomaly correlation, not rejected by the lock (review F3) |

**Diversification check:** 6 distinct classes, ≥4 distinct controls (IN, OUT, DATA, OBS). Tier spread: V1/V4 INT, V2/V6 ADV, V13/V15 EXP.

**Kata mapping:** this session shape feeds K 9.D.6 step 2. The threat list (§A.2.6) and DFD (§A.2.4) feed K 9.D.1 classification and the K 9.D.6 attack tree. The R2 control stack (§A.2.7) is the K 9.D.3 baseline and the K 9.D.6 target.

> **Currency (D11, 28 May 2026):** NeMo Guardrails 0.20.0 · Llama-Prompt-Guard-2-86M · Presidio (active) · pgvector 0.8.2 · cosign 3.0.6 · MITRE ATLAS v5.6.0 · OWASP LLM Top 10 2025 / ASI 2026.
