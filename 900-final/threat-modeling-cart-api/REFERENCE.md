# REFERENCE — platform compatibility / governance matrix

Reference for the deployment team. **Not** part of the agent's rules; the decision rules stay
inline in `SKILL.md`. Source of the platform list and notes:
`modules/900-security/900-final-kata.md` ("Security teams — one extra file") and
`modules/900-security/materials/old-therory-katas/kata-final.md` (Tools table).

**Status:** DRAFT. Cells marked UNKNOWN were not checked by the tutor. Fill them from each vendor's
current trust page and EPAM's approved-tools list before you rely on this. The compliance notes
are as stated in the course material; vendor certifications change, so re-check them.

| # | Platform | Form this skill takes | Data residency | Audit logging | Compliance posture (per course material) | Cleared for this skill? |
|---|----------|-----------------------|----------------|---------------|-------------------------------------------|-------------------------|
| 1 | EPAM DIAL | custom assistant: paste the SKILL.md body as system prompt | UNKNOWN (per DIAL deployment) | yes, gateway audit trail (contents UNKNOWN, see `900-wide/01-threats.md` T-9) | strongest posture inside the company; default choice | proposed: yes |
| 2 | EPAM CodeMie (Claude Code) | Skill folder `.claude/skills/threat-modeling-cart-api/` | UNKNOWN | UNKNOWN | EPAM default runtime for the course | proposed: yes |
| 3 | Anthropic Claude Code | Skill folder (same file) | UNKNOWN (depends on API route: direct / Bedrock / Vertex) | UNKNOWN | SOC 2 Type II, ISO 27001, ISO 42001; FedRAMP High via Bedrock GovCloud | proposed: yes, via EPAM-approved route |
| 4 | GitHub Copilot | `.github/copilot-instructions.md` | UNKNOWN | UNKNOWN | Microsoft compliance estate | UNKNOWN |
| 5 | Amazon Q Developer | customization / agent config | UNKNOWN | UNKNOWN | AWS compliance pathway incl. GovCloud | UNKNOWN |
| 6 | GitLab Duo | agent definition | UNKNOWN | UNKNOWN | use when GitLab is the SCM | UNKNOWN |
| 7 | Cursor | `.cursor/rules/threat-modeling-cart-api.mdc` | UNKNOWN | UNKNOWN | SOC 2 Type II only; no public ISO 27001 / FedRAMP / HIPAA BAA claim; 2025 CVEs in MCP/agent surface | proposed: no for PCI/GDPR inputs |
| 8 | Tabnine | workspace config + custom command | on-prem option | UNKNOWN | fits air-gapped / regulated setups | UNKNOWN |

Governance scope of the skill: internal-only (see `SKILL.md`). Real customer data or PCI-scope
documents must not go into any platform not cleared above.
