# Learning Outcomes

> Consolidated learning-outcome list for Module 900. The canonical sources stay the index Objectives block (`../900-index.md` § 2) and the per-surface LO lists in `../900-wide-theory.md` and `../900-deep-theory.md`; this file mirrors them in one place. If they diverge, the theory files win.

## Theory: Wide (~45 min)

- W1. Identify which of the four security principles (CIA, least privilege, defense in depth, secure by design) a given design decision violates, and score the resulting threat on a Likelihood × Impact rubric.
- W2. Map a feature to the OWASP LLM Top 10 (2025) categories, name the two with the strongest fit, and write a concrete attacker scenario for one.
- W3. Draw a Level-1 DFD with two AI trust boundaries (Application ↔ Model, User ↔ Retrieved content), and run a STRIDE-per-Element pass that identifies at least one threat per applicable category.
- W4. Locate your team on the L1 / L2 / L3 maturity ladder for Security, and name three decisions that expand the security blast radius for an AI feature you ship today.
- W5. Design a mitigation that names one preventive, one detective, and one responsive control for a chosen threat, with a residual-risk statement that names an accountable owner and a policy-based expiry.
- W6. Name one tool or framework for each of: threat modeling automation, AI-aware SAST/DAST, license/SBOM scanning, AI SecOps, and AI governance; and identify which adjacent role owns each on your team.
- W7. Identify the anti-pattern that breaks each stage of the K 9.W.1 → K 9.W.6 chain (DFD without internal boundaries, STRIDE by the book, 3×3 scoring trap, control without verification, evidence "tested manually") in a system you ship today.

---

## Theory: Deep (~180 min)

Observable-verb outcomes, tier-grouped; each maps to one chapter and one Deep kata (see `../900-deep-theory.md` § 1.2).

_Intermediate_

- D1. Classify the eight AI artefact classes of one system into business class + a FIPS 199 triple, and name the highest-source-class promotion path. *(Ch 1 · K 9.D.1)*
- D2. Write an enforceable usage policy: allowed / disallowed / borderline uses with the EU AI Act Article 5 list verbatim, a named escalation path, and a telemetry clause per rule. *(Ch 2 · K 9.D.2)*
- D3. Configure the four runtime controls (input rail, retrieval scoping, PII redaction, output rail) and name the failure mode each one catches. *(Ch 3 · K 9.D.3)*

_Advanced_

- D4. Build a CycloneDX 1.7 AI bill of materials (AIBOM), verify it against signed SLSA v1.2 provenance, and account for licence inheritance across the supply chain. *(Ch 4 · K 9.D.4)*
- D5. Specify a tamper-evident audit trail — six JSON event schemas, retention bands, redaction-before-log — and write a SIEM correlation rule for confirmed exploitation. *(Ch 5 · K 9.D.5)*
- D6. Tune the layered defence to the system's autonomy tier and score residual risk as false-negative-rate × blast-radius × tool-authority. *(Ch 3 / Ch 6 · K 9.D.3 / K 9.D.6)*

_Expert_

- D7. Run a red-team session across at least six of the V1–V15 vector classes and produce a findings register with severity, named owner, and deadline per finding. *(Ch 6 · K 9.D.6)*
- D8. Quantify the chain-of-actions blast radius of an autonomous agent and set the red-team programme cadence by autonomy tier. *(Ch 6 · K 9.D.6)*
- D9. Name the AI Security Champion role and the six human-owned decisions that never move to the model. *(Ch 6)*

---

## Wide Kata Chain (~120 min, six 15-min katas)

- K 9.W.1. Model the system. Draw a Level-1 DFD with at least two AI trust boundaries (Application ↔ Model, User ↔ Retrieved content) and produce an asset inventory ranked by sensitivity. **Artifacts:** `00-dfd.mmd` (Mermaid source) + `00-assets.md`.
- K 9.W.2. Run STRIDE on the DFD. Produce a threat list using STRIDE-per-Element — at least one concrete threat per applicable category per element type, 8–15 distinct threats. **Artifact:** `01-threats.md`.
- K 9.W.3. Score the risks. Score every threat from K 9.W.2 on the Likelihood × Impact rubric (W1 §1.1), justify each score against shared evidence anchors, identify the top critical risk, and map its blast radius using the lethal trifecta. **Artifact:** `02-risks.xlsx`.
- K 9.W.4. Design a mitigation. For the top critical risk, design one preventive, one detective, and one responsive control — each closing at least one lethal-trifecta leg, each with a named accountable owner and a policy-based deadline. Produce a residual-risk statement using the five-field contract from W5 §5.3. **Artifact:** `03-mitigation.md`.
- K 9.W.5. Implement one control + verify. Implement one of the controls from K 9.W.4 (output filter / input validation / secrets scanner / Codemie `/security-review` fix / IAM scope verification) and produce a verification log proving the bypass case is blocked. **Artifacts:** working control + `04-verification-log.md`.
- K 9.W.6. Compile the evidence pack. Produce a 1-page evidence pack for the implemented control with all four blocks (Control identity / Test method / Monitoring / Audit trail) per W5 §5.4 — readable by a SOC 2 Type II auditor in under two minutes. **Artifact:** `05-evidence.md`.

## Final Kata (~60 min, all learners)

- K 9.3. Specify a **Threat Modeling Assistant** — a deployable AI agent / skill specification that automates the K 9.W.1 → K 9.W.3 chain (DFD generation, STRIDE-per-Element, L×I scoring) for an arbitrary AI feature description. Spec includes the system prompt, tool definitions with IAM scope limits, and at least 5 evaluation cases (happy path + STRIDE discipline + boundary enforcement + bypass attempt + refusal case). Security specialists add the Deep-specialist extension: V1–V15 threat-enumeration, autonomy-tier branching, eval-of-evals. **Artifact:** `final-spec.md` — composes into Module 1111 portfolio assembly.

---

## Deep Kata Chain (~180 min, six 30-min katas)

The Deep series chains into one six-file **responsible-AI governance pack** for a system chosen from the Deep reference pack (S1 / S2 / S3). See `../900-deep-katas.md`.

- K 9.D.1. Build the data-class register. Classify the eight AI artefact classes into business class + FIPS 199 triple with source / processing / re-exposure class and reclassification triggers. **Artifact:** `00-data-classes.md`.
- K 9.D.2. Write the enforceable usage policy. Allowed / disallowed / borderline uses with the EU AI Act Article 5 list verbatim, named escalation, a data-class × tool matrix, and a telemetry clause per rule. **Artifact:** `01-usage-policy.md`.
- K 9.D.3. Deploy the four-control layered defence. Input rail, per-user retrieval scoping, retrieval-time PII redaction, and output rail — each with a passing smoke test, the indirect-injection seam closed. **Artifacts:** `02-controls.md` + `02-controls-impl/`.
- K 9.D.4. Produce the AI bill of materials. A licence accounting plus a schema-valid CycloneDX 1.7 AIBOM verified against signed SLSA v1.2 build provenance. **Artifacts:** `03-ip-license.md` + `aibom.cdx.json`.
- K 9.D.5. Specify the tamper-evident audit trail. Six JSON event schemas, retention bands, redaction-before-log, append-only object lock, and a Wazuh confirmed-exploitation correlation rule. **Artifact:** `04-audit.md`.
- K 9.D.6. Run the diversified red-team session (fresh session). Exercise ≥ 6 distinct V1–V15 vector classes against the deployed control stack; produce a findings register with CVSS-style severity, named owner, and deadline per finding. **Artifact:** `05-red-team.md`.

**Specialist outcome:** the six-file responsible-AI governance pack (`00-data-classes.md` → `05-red-team.md`), carried forward to Module 1000 (AI-readiness gate) and Module 1111 (Security subagent).
