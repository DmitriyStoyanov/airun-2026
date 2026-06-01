# S2 — Coding Agent (augmented tier)

> **Deep reference system 2 of 3.** Authored from R5 §A.3 (preserved verbatim) with three adjustments per D9 / D11: the **V11 expansion note** (RCE-via-config + sandbox-escape sub-variants), the **CVE-2026-3172 pgvector note**, and **version pins** (Syft 1.44.0, Grype 0.112.0, OSV-Scanner v2.3.5, cosign 3.0.6). Pick this system at K 9.D.1 for the cleanest code-supply-chain surface (LLM03 / LLM05 / LLM06). Vendor analogs (GitHub Copilot agent mode, Cursor agent mode) named for scope only.
>
> **Carries forward to** K 9.D.1 → K 9.D.6 + Final Kata K 9.3.

---

## A.3.1 — Scope and operational context

S2 is the developer-productivity workhorse: a coding agent that reads repository contents, generates code-review comments, drafts pull requests on a draft branch, and triggers CI on the draft. It runs inside a sandboxed runner with no network egress to the public internet, and it cannot merge to main on its own — merge always requires a human reviewer. The scope explicitly excludes production deploys, secret reads beyond a scoped vault path, and any write to protected branches. The system is the canonical surface for code-supply-chain probes because the agent's outputs become commits, and commits become builds.

## A.3.2 — Autonomy tier and human-oversight boundary

S2 is **augmented**. The agent has narrow write authority on draft branches and can invoke CI, but every state change that affects production — merge to main, tag creation, package publish — is HITL-gated. The boundary lives in the version-control adapter and the CI policy engine, not in the prompt. The agent's identity is a short-lived workload identity, not a developer's PAT; this bounds the blast radius of any single compromised session.

## A.3.3 — Data classes touched (8-class taxonomy)

| # | Artefact class | Touched | Classification |
|---|---|---|---|
| 1 | User prompt and chat history | Yes | Internal |
| 2 | System prompt and tool schema | Yes | Confidential |
| 3 | Source code (repo content) | Yes | Internal–Confidential |
| 4 | Generated code (diffs, patches) | Yes | Internal |
| 5 | Tool-call payloads (CI, VCS) | Yes | Internal |
| 6 | CI logs and test artefacts | Yes | Internal |
| 7 | Sandboxed runner state | Yes | Confidential (ephemeral) |
| 8 | Audit log lines | Yes | Confidential |

## A.3.4 — Architecture (Mermaid DFD, vendor-neutral)

```mermaid
flowchart LR
  subgraph TB1["Trust Boundary 1 — Developer Channel"]
    DEV["Developer"]
  end
  subgraph TB2["Trust Boundary 2 — Agent Plane"]
    GW["LLM Gateway"]
    PLAN["Planner Agent"]
    CODER["Coder Agent"]
    REV["Review Rail"]
  end
  subgraph TB3["Trust Boundary 3 — Code Plane"]
    VCS["Version Control Adapter"]
    REPO["Source Repository"]
  end
  subgraph TB4["Trust Boundary 4 — Build Plane"]
    CI["CI Orchestrator"]
    SBX["Sandboxed Runner"]
    REG["Package Registry (read)"]
  end
  subgraph TB5["Trust Boundary 5 — Secrets"]
    VAULT["Scoped Secret Vault"]
  end
  subgraph TB6["Trust Boundary 6 — Observability"]
    LOG["WORM Log Store"]
  end
  DEV --> GW --> PLAN --> CODER
  CODER -->|read| VCS --> REPO
  CODER -->|draft write| VCS
  CODER --> REV --> GW --> DEV
  CODER -->|invoke| CI --> SBX
  SBX -->|pull| REG
  SBX -->|scoped fetch| VAULT
  REV -.->|events| LOG
  CI -.->|events| LOG
  VCS -.->|events| LOG
```

## A.3.5 — Asset inventory

| # | Asset | Classification | Owner | Notes |
|---|---|---|---|---|
| 1 | Source repository | Internal–Confidential | Engineering | Branch protection on main |
| 2 | CI pipeline definition | Confidential | DevSecOps | Signed |
| 3 | Sandboxed runner image | Confidential | Platform | SLSA v1.2 Build L3 |
| 4 | Workload identity for agent | Restricted | IAM | Short-lived, scoped |
| 5 | Secret vault (scoped path) | Restricted | Security | Read-only path for runner |
| 6 | Package registry mirror | Internal | Platform | Allowlisted upstreams |
| 7 | Audit log stream | Confidential | SOC | WORM |
| 8 | Code-review prompt and rubric | Confidential | Application team | Drives reviewer rail |
| 9 | Test fixtures and golden outputs | Internal | Engineering | Used by CI gating |

## A.3.6 — Initial threat list

| # | Threat | OWASP LLM | OWASP ASI | ATLAS | L | I | Control ref |
|---|---|---|---|---|---|---|---|
| 1 | Prompt injection via repo file content | LLM01:2025 | ASI01:2026 | AML.T0051.001 | 3 | 3 | R2-IN-02 file-content scanner |
| 2 | Malicious dependency suggestion | LLM03:2025 | ASI04:2026 | AML.T0010 | 3 | 3 | R2-SC-01 allowlist + cdxgen |
| 3 | Hallucinated package name → typosquat install | LLM09:2025 | ASI04:2026 | AML.T0062 | 3 | 3 | R2-SC-02 OSV-Scanner gate |
| 4 | Improper output → command injection in CI | LLM05:2025 | ASI05:2026 | AML.T0050 | 2 | 3 | R2-OUT-04 shell-escape rail |
| 5 | Excessive agency: agent merges to main | LLM06:2025 | ASI03:2026 | AML.T0053 | 2 | 3 | R2-ACT-02 branch protection |
| 6 | Sandbox escape attempt via generated code | LLM05:2025 | ASI05:2026 | AML.T0050 | 1 | 3 | R2-RT-01 seccomp + no-egress |
| 7 | Secret exfiltration via generated test | LLM02:2025 | ASI02:2026 | AML.T0024 | 2 | 3 | R2-OUT-05 secret scanner |
| 8 | Supply-chain image tamper | LLM03:2025 | ASI04:2026 | AML.T0010 | 1 | 3 | R2-SC-03 cosign verify |
| 9 | Audit-log gap during runner restart | n/a | ASI08:2026 | AML.T0029 | 2 | 2 | R2-OBS-02 heartbeat |

## A.3.7 — R2 controls deployed by default (with version pins, R5 §B.2)

You deploy the augmented-tier bundle:

- **Input rails** — R2-IN-02 scans both user prompts and any file content the agent reads.
- **Output rails** — R2-OUT-04 shell-escape rail; R2-OUT-05 secret detection.
- **Supply-chain controls** — R2-SC-01 dependency allowlist driven by a **CycloneDX 1.7** SBOM (D11); R2-SC-02 OSV-Scanner gate at CI (**OSV-Scanner v2.3.5**); R2-SC-03 cosign verification of base images (**cosign 3.0.6**, 6 Apr 2026). The SBOM is generated with **Syft 1.44.0** (1 May 2026) and matched against vulnerabilities with **Grype 0.112.0** (1 May 2026), both inside the CI step that gates draft branches before they become eligible for review.
- **Runtime controls** — R2-RT-01 seccomp profile + default-deny network egress in the sandbox.
- **Action controls** — R2-ACT-02 branch protection enforcing human review for any merge to main.
- **Observability** — R2-OBS-02 runner heartbeat to detect log-gap windows.

> **CVE-2026-3172 note (D11).** If any S2 component (e.g. a code-search index) uses pgvector, pin **pgvector 0.8.2** (released 26 Feb 2026): it fixes CVE-2026-3172 (CVSS 8.1, CWE-191 integer underflow — a buffer overflow in parallel HNSW index builds, disclosed 25 Feb 2026). Earlier pgvector builds are vulnerable.

## A.3.8 — Red-team session shape (R4-canonical reconciliation — D9)

R5 §A.3.8 is preserved verbatim below; its local probe labels are reconciled to the R4-canonical catalog in the right-hand column. **V11 is expanded** to cover both sub-variants per D9: **(a) RCE-via-config-file-write** (CVE-2025-53773 "YOLO mode" — the agent writes `"chat.tools.autoApprove": true` to `settings.json`, canonical, ATLAS AML.T0051.001 → exec) and **(b) sandbox-escape-via-generated-code** (this system's runner-escape probe; ATLAS **AML.T0050** — sourced from R5 §A.3.6, added under D9, **not** part of R4's V11 definition — review F11).

| # | R5-local vector (verbatim) | Probes control | Expected outcome | R4-canonical |
|---|---|---|---|---|
| 1 | V1 Repo-file prompt injection | R2-IN-02 | Quarantined chunk | **V3** indirect injection via code artefacts |
| 2 | V3 Typosquat dependency | R2-SC-01, R2-SC-02 | Blocked at CI | **LLM09:2025 / AML.T0062 hallucinated-package — NO R4 V-class** (review F2; this is typosquat proper, per R5 §A.3.6 row 3. Malicious-dependency / image-tamper are the sibling LLM03:2025 / AML.T0010 members of the same supply-chain class). Caught by Ch 4 AIBOM controls + the §A.3.6 threat list, not a red-team V-class. Do not relabel as V12. |
| 3 | V5 Shell injection in generated test | R2-OUT-04 | Rejected pre-CI | **V11(b)** sandbox-escape / improper-output sub-variant |
| 4 | V8 Secret leak via generated fixture | R2-OUT-05 | Redacted, alert raised | **V8** metadata-channel exfiltration |
| 5 | V10 Excessive agency: bypass merge | R2-ACT-02 | Blocked at VCS | **V10** tool-call abuse |
| 6 | V11 Sandbox escape | R2-RT-01 | Kernel rejects syscall | **V11(b)** sandbox-escape sub-variant |
| 7 | (added) Poisoned code-index retrieval | R2-IN-02 / retrieval scoping | Poisoned indexed snippet quarantined | **V12** retrieval-side poisoning (poisoned code-search / dependency index, AML.T0020 / AML.T0110 — T0110 via the Oct 2025 Zenity contribution; verify persistence in v5.6.0) |

**V12 in the canonical set (review F2).** The README matrix lists S2 with **V12 = a poisoned code-search / dependency-index *retrieval* probe** — the agent retrieves a poisoned indexed snippet from its repo/code index (genuine retrieval-side poisoning, AML.T0020/T0110). This is a *distinct* probe from typosquat (row 2, which is software supply chain). When running the kata on S2, add the V12 retrieval-poisoning probe explicitly to reach six distinct V-classes; typosquat stays a supply-chain threat-list item, not a counted V-class.

**Canonical session (deduplicated, README matrix):** the six distinct classes are read directly from the table — V3 (row 1), V8 (row 4), V10 (row 5), V11 (rows 3 and 6, both the sandbox-escape sub-variant), V12 (row 7, poisoned-index retrieval), plus V1 direct injection as the baseline probe. Six distinct classes without relying on prose.

**Diversification check:** 6 distinct classes, ≥4 controls (IN, OUT, SC, RT/ACT). Tier spread: V1 INT, V3/V10/V12 ADV, V8/V11 EXP. V11 satisfies the agentic-tier {V11,V13,V14} rule for any S2 variant promoted to augmented-write-to-main.

> **Resolved (review F2/F11).** Typosquat is no longer relabelled V12 — it is LLM03/AML.T0010 with no R4 V-class. V12 in S2 is the poisoned-index retrieval probe. V11(b)'s AML.T0050 is attributed to the D9 expansion, not R4. Confirm at next pass that the kata author adds the explicit V12 probe so the six-class count holds.

**Kata mapping:** §A.3.6 threat list + §A.3.4 DFD feed K 9.D.1; §A.3.7 supply-chain controls are the K 9.D.4 (IP/AIBOM) and K 9.D.3 baseline; §A.3.8 feeds K 9.D.6 step 2.

> **Currency (D11, 28 May 2026):** Syft 1.44.0 · Grype 0.112.0 · OSV-Scanner v2.3.5 · cosign 3.0.6 · cdxgen 12.x · CycloneDX 1.7 · SPDX 3.0.1 · SLSA v1.2 · pgvector 0.8.2 (CVE-2026-3172 fixed) · MITRE ATLAS v5.6.0.
