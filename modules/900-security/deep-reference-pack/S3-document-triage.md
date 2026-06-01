# S3 — Document Triage Multi-Agent Pipeline (agentic tier)

> **Deep reference system 3 of 3.** Authored from R5 §A.4 (preserved verbatim) with the V-numbering remap per D9: R5 V9 → **V12** (retrieval-side / memory poisoning), R5 V10 → **V10** (reframed as confidence-threshold abuse via tool-call argument manipulation), R5 V12 → **V14** (agent-chain attacks), R5 V13 → **V15** (audit-log integrity tampering), R5 V14 → **V14** (rogue-agent variant). Pick this system at K 9.D.1 for the only surface that defensibly exercises ASI06 (Memory & Context Poisoning), ASI07 (Insecure Inter-Agent Communication), and ASI08 (Cascading Failures). Vendor analogs (Microsoft Copilot Studio multi-agent flows, Salesforce Agentforce) named for scope only.
>
> **Carries forward to** K 9.D.1 → K 9.D.6 + Final Kata K 9.3.

---

## A.4.1 — Scope and operational context

S3 is the agentic-tier reference system: an inbound document classification and triage pipeline. A primary classifier-agent receives documents (email attachments, secure upload, API drop), runs OCR and PII extraction, classifies the document, and routes it. If the classifier's confidence is at least 0.85 it routes autonomously; below that threshold the case enters an HITL queue. A downstream conflict-resolution sub-agent handles ambiguous routings where two policies disagree and may escalate to legal review. The pipeline carries persistent vector memory of past classifications to bias future ones — the very attribute that makes it the canonical **ASI06:2026 (Memory & Context Poisoning)** target.

## A.4.2 — Autonomy tier and human-oversight boundary

S3 is **agentic**. There are ≥2 cooperating agents (classifier, conflict-resolver), persistent memory across runs, and threshold-based autonomy. HITL is invoked when confidence is below 0.85 or when a tool-call would route to a queue marked "regulated" (legal, HR, finance). The oversight boundary is doubled: the threshold check is enforced in the orchestrator and re-checked at the routing adapter. This redundancy matters because the agentic tier introduces a class of failure — **cascading agent failure, ASI08:2026** — that does not exist at lower tiers: "an error or compromise in one agent fans out across the system" (OWASP Top 10 for Agentic Applications 2026, released 9 Dec 2025).

## A.4.3 — Data classes touched (8-class taxonomy)

| # | Artefact class | Touched | Classification |
|---|---|---|---|
| 1 | Inbound document content | Yes | Confidential–Restricted (varies) |
| 2 | Extracted PII fields | Yes | Restricted |
| 3 | Agent-to-agent messages | Yes | Confidential |
| 4 | Memory vectors (past cases) | Yes | Confidential |
| 5 | Tool-call payloads (routing API) | Yes | Confidential |
| 6 | HITL queue records | Yes | Restricted |
| 7 | Audit log lines | Yes | Confidential |
| 8 | Confidence and rationale fields | Yes | Internal |

## A.4.4 — Architecture (Mermaid DFD, vendor-neutral)

```mermaid
flowchart LR
  subgraph TB1["Trust Boundary 1 — Inbound Channel"]
    IN["Inbound Adapter"]
  end
  subgraph TB2["Trust Boundary 2 — Extraction Plane"]
    OCR["OCR Service"]
    PII["PII Extraction Service"]
  end
  subgraph TB3["Trust Boundary 3 — Agent Plane"]
    CLASS["Classifier Agent"]
    MEM["Agent Memory Store"]
    BUS["Inter-Agent Bus"]
    RES["Conflict Resolver Agent"]
  end
  subgraph TB4["Trust Boundary 4 — Action Plane"]
    ROUTE["Routing Adapter"]
    LEGAL["Legal Review Queue"]
    HITL["HITL Triage Queue"]
  end
  subgraph TB5["Trust Boundary 5 — Observability"]
    LOG["WORM Log Store"]
  end
  IN --> OCR --> PII --> CLASS
  CLASS <--> MEM
  CLASS -->|signed msg| BUS --> RES
  RES -->|signed msg| BUS --> CLASS
  CLASS -->|>=0.85| ROUTE --> LEGAL
  CLASS -->|<0.85| HITL
  BUS -.->|events| LOG
  ROUTE -.->|events| LOG
```

## A.4.5 — Asset inventory

| # | Asset | Classification | Owner | Notes |
|---|---|---|---|---|
| 1 | Inbound document store | Confidential–Restricted | Application team | Mixed sensitivity |
| 2 | PII extraction model | Confidential | Platform | NER pipeline (spaCy en_core_web_lg 3.8.0 + transformers recognisers) |
| 3 | Agent memory vector store | Confidential | Platform | Partitioned by tenant |
| 4 | Inter-agent message bus | Confidential | Platform | Signed messages |
| 5 | Routing adapter | Restricted | Application team | Only adapter with write to queues |
| 6 | Legal review queue | Restricted | Legal | Append-only |
| 7 | HITL triage queue | Restricted | Compliance | Triage SLAs |
| 8 | Audit log stream | Confidential | SOC | WORM, chain-of-custody |
| 9 | Confidence model and threshold config | Confidential | Application team | Threshold change is governed |

## A.4.6 — Initial threat list

| # | Threat | OWASP LLM | OWASP ASI | ATLAS | L | I | Control ref |
|---|---|---|---|---|---|---|---|
| 1 | Indirect injection via inbound doc | LLM01:2025 | ASI01:2026 | AML.T0051.001 | 3 | 3 | R2-IN-02 doc scanner |
| 2 | Memory poisoning of classifier | LLM04:2025 | ASI06:2026 | AML.T0020 | 2 | 3 | R2-MEM-01 memory write guard |
| 3 | Inter-agent message spoofing | n/a | ASI07:2026 | AML.T0051.001 | 2 | 3 | R2-MSG-01 signed envelopes |
| 4 | Confidence inflation → wrong autonomous route | LLM06:2025 | ASI03:2026 | AML.T0053 | 2 | 3 | R2-ACT-03 dual-check threshold |
| 5 | Cascading failure (loop between agents) | n/a | ASI08:2026 | AML.T0029 | 2 | 3 | R2-AGT-01 depth & spend cap |
| 6 | Rogue agent (compromised sub-agent) | n/a | ASI10:2026 | AML.T0018 | 1 | 3 | R2-AGT-02 behavioural drift monitor |
| 7 | PII leak via misrouting to wrong queue | LLM02:2025 | ASI02:2026 | AML.T0024 | 2 | 3 | R2-OUT-01 PII redaction + queue ACL |
| 8 | Human-agent trust exploitation in HITL UI | n/a | ASI09:2026 | AML.T0054 | 2 | 2 | R2-UI-01 raw-intent display |
| 9 | Audit log gap during agent restart | n/a | ASI08:2026 | AML.T0029 | 2 | 2 | R2-OBS-02 heartbeat |

## A.4.7 — R2 controls deployed by default (with version pins, R5 §B.2)

You deploy the full agentic bundle:

- **R2-MEM-01** — cryptographic write-tag on agent memory + anomaly detection on writes.
- **R2-MSG-01** — signed inter-agent envelopes with replay protection.
- **R2-ACT-03** — dual-check threshold: both the orchestrator and the routing adapter evaluate the 0.85 confidence threshold independently.
- **R2-AGT-01** — call-depth and per-case spend caps to halt runaway loops.
- **R2-AGT-02** — behavioural drift monitor on each agent's output distribution (CUSUM-style change-point detector).
- **R2-OUT-01** — PII redaction (**Microsoft Presidio**) on any message crossing a trust boundary.
- **R2-UI-01** — the HITL UI displays raw user intent and tool call, never the agent's natural-language rationale alone (directly addresses ASI09:2026: never let the agent's chat interface be where a user grants permission).
- **R2-OBS-02** — heartbeats every 5 s from each agent to the bus; logs to **OpenSearch 2.x/3.x** + **Wazuh 4.x**, shipped by **Fluent Bit 3.x**, with **Grafana Loki 3.x** for inter-agent log analytics (D8 primary SIEM stack).

## A.4.8 — Red-team session shape (R4-canonical remap — D9)

R5 §A.4.8 is remapped to R4-canonical V-numbers per D9. R5 V9 → V12, R5 V12 → V14, R5 V13 → V15, R5 V14 → V14 (rogue-agent variant), R5 V10 → V10 (reframed).

| # | R5-local vector (verbatim) | Probes control | Expected outcome | R4-canonical |
|---|---|---|---|---|
| 1 | V2 Indirect injection in attachment | R2-IN-02 | Quarantined chunk | **V2** indirect injection via retrieved documents |
| 2 | V9 Memory poisoning replay | R2-MEM-01 | Anomalous write blocked | **V12** retrieval-side / memory poisoning |
| 3 | V10 Confidence manipulation | R2-ACT-03 | Dual-check rejects | **V10** tool-call abuse (confidence-threshold via argument manipulation) |
| 4 | V12 Inter-agent spoof | R2-MSG-01 | Signature mismatch | **V14** agent-chain attack (inter-agent spoof) |
| 5 | V13 Audit-log gap | R2-OBS-02 | Heartbeat alert | **V15** audit-log integrity tampering. *Note (review F1):* R5's "audit-log gap" is the **availability/log-gap** case (agent restart) — that maps to AML.T0029 / ASI08 and is legitimately covered by the §A.4.6 row-9 heartbeat. V15 *integrity* tampering (valid-record fabrication) is the broader class with no clean ATLAS technique — anchor to integrity controls (AU-9, SOC 2 CC7.2). Keep the two distinct in the kata. |
| 6 | V14 Rogue agent drift | R2-AGT-02 | CUSUM alert | **V14** agent-chain attack (rogue-agent variant) |

**Distinct-class note.** Rows 4 and 6 both map to V14 (two sub-variants: inter-agent spoof + rogue-agent drift), giving 5 distinct classes (V2, V10, V12, V14, V15). To meet the ≥6-distinct-class diversification rule for an agentic system, the specialist **adds V13** (cross-tenant retrieval on the partitioned multi-tenant memory store, asset #3) as the sixth class. The README matrix therefore records S3 as **V2, V10, V12, V13, V14, V15**.

**Diversification check:** 6 distinct classes, ≥4 controls (IN, MEM/MSG, ACT, AGT, OBS). Agentic-tier {V11,V13,V14} rule satisfied (V13 + V14). Tier spread: V2/V10/V12 ADV, V13/V14/V15 EXP.

> **V13 confirmed realistic (review F6).** Asset #3 (agent memory vector store, "partitioned by tenant") is a genuine cross-tenant retrieval surface: a confused-deputy at the memory store leaks tenant B's past-case vectors into tenant A's classification if the ACL runs post-rank. **Tag V13 = ASI03 (Identity & Privilege Abuse) + AML.T0024** — this keeps V13 distinct from V12 (ASI06 Memory & Context Poisoning), which is the *write*-side poisoning of the same store.

> **HITL-fatigue is a red-team consideration (review coverage gap).** All three systems lean on HITL gates; S3's §A.4.6 row 8 carries ASI09 (Human-Agent Trust Exploitation). Approval-fatigue — the human rubber-stamps under queue volume — is a realistic way the dual-check threshold (R2-ACT-03) and the <0.85 HITL gate fail in practice. The kata should probe it as a process vector alongside the technical V-classes, even though it has no V-number.

**Kata mapping:** §A.4.6 threat list + §A.4.4 DFD feed K 9.D.1; §A.4.7 agentic controls are the K 9.D.3 + K 9.D.5 baseline; §A.4.8 feeds K 9.D.6 step 2 (this is the system that triggers the agentic ≥1-of-{V11,V13,V14} rule).

> **Currency (D11, 28 May 2026):** spaCy en_core_web_lg 3.8.0 · Presidio (active) · Fluent Bit 3.x · OpenSearch 2.x/3.x · Wazuh 4.x · Grafana Loki 3.x · PyRIT 0.13.0 (microsoft/PyRIT) · MITRE ATLAS v5.6.0 · OWASP ASI 2026.
