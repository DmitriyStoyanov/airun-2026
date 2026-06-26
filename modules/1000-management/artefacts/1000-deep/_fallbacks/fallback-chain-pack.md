# Fallback input for Module 1000 Deep - complete project command chain

Use this when a kata consumes prior artefacts and the learner does not have them.

## 00-project-context.md

Project: ERP-modernization engagement for a EU industrial-machinery manufacturer.

Client objective: replace the 14-year-old ERP-integration layer, launch a customer self-service portal, and add an AI assistant for sales operations before the legacy-support contract expires.

Business/result outcomes:

| Outcome | Baseline / current signal | Target / win evidence | Source |
|---|---|---|---|
| Go-live readiness | legacy support expires in 12 months | release readiness signed by operations and compliance before month 11 | proposal pack |
| Handoff clarity | release decisions live in chat | 100% release decisions have owner, rationale, date, and rejected option | delivery log |
| Delivery predictability | risk register not linked to gates | top 5 risks reviewed weekly with go-to-green action | PM report |

Scope boundaries: integration platform, portal, sales-ops assistant, Azure deployment, GDPR controls. Out of scope: replacing the ERP core and multi-vendor delivery.

Constraints: 12-month hard deadline, fixed-price preference, Azure tenant, GDPR, one supplier, blended team.

Bootcamp win evidence: weekly delivery-health + AI-adoption memo showing outcome telemetry and Safe Harbor gate status.

First AI-adoption hypothesis: if handoff and validate improve from L1 to L2, then release-decision reopens and defect escape should fall before go-live.

## 01-stakeholders.md

| Stakeholder / role | Goal | Influence | Concern | Decision owned | Evidence they trust | Reporting cadence | Escalation trigger |
|---|---|---|---|---|---|---|---|
| Client COO | go live before legacy expiry | high | schedule slip | launch priority | milestone movement + risk burndown | weekly | critical path moves by 2 weeks |
| Client CTO | stable Azure integration | high | integration quality | technical readiness | gate results + defect trends | weekly | integration gate fails twice |
| Compliance lead | GDPR-safe AI assistant | high | PII in AI tools | privacy approval | Safe Harbor log | per release | unclear data class |
| Sales-ops lead | assistant helps quote/order work | medium | low adoption | workflow acceptance | user feedback + cycle-time signal | biweekly | adoption below target |
| EPAM delivery sponsor | predictable delivery and margin | high | fixed-price risk | escalation/funding | status report + staffing scenario | weekly | risk exposure grows |

## 02-staffing-scenario.md

| Scenario | Roles | Level / seniority | Ramp | Capacity | Capability gap | AI-assisted work assumption | Cost / speed / risk bet | People/team search notes | Recommendation |
|---|---|---|---|---|---|---|---|---|---|
| Lean | core build + PM, on-shore | mid-heavy, 1 lead | ~1 week | 8 FTE | Azure Integration Services gap | AI drafts PM artefacts and test summaries | low cost / slower / higher integration risk | candidate integration expert not confirmed | no |
| Balanced | build, BA, QA, PM + part-time security/compliance | balanced, 1 Azure specialist | ~2 weeks | 14 FTE blended | Azure depth covered by specialist | AI assists status, AC drafting, test review, decision logs | balanced cost / manageable speed / controlled risk | Radar/MCP candidate search pending validation | yes |
| Fast | two squads + sub-vendor | mixed, sub-vendor mid-level | ~3–4 weeks | 22 FTE blended | sub-vendor coordination needed | AI supports coordination and reporting | high cost / faster / higher governance overhead | sub-vendor availability unknown | no |

Decision: recommend Balanced because it covers the key capability gap without adding unmanageable coordination overhead.

Risk accepted: Azure specialist availability must be confirmed by week 2.

## 03-command-center.md

```yaml
title: Command center — project second brain
owner: delivery lead
date: 2026-06-01
freshness_rule: refresh the source map weekly; re-confirm owners after any steering change
safe_harbor: no confidential client data in public tools; PII removed before cloud reasoning unless the data owner authorizes
```

### Source map

| Source | Location | Owner | Freshness rule | Privacy / Safe Harbor boundary | Used in status? |
|---|---|---|---|---|---|
| Project context brief | `00-project-context.md` | delivery lead | update after steering change | no confidential client data pasted to public tools | yes |
| Stakeholder map | `01-stakeholders.md` | delivery lead | weekly | internal use only | yes |
| Risk log | Jira / risk register | PM | weekly | redact client-sensitive details before AI use | yes |
| Decision log | Confluence / repo | BA lead | per decision | check authorization before summarizing client decisions with AI | yes |
| Staffing scenario | `02-staffing-scenario.md` | delivery lead | after staffing change | candidate people data validated before sharing | yes |

### MCP / Radar / knowledge-search notes

| Query | Source path | Result | Validation status | Follow-up |
|---|---|---|---|---|
| Azure Integration Services delivery examples | approved EPAM search / Radar MCP if available | 2 related project references and 1 candidate expert | candidate | delivery lead validates availability |
| GDPR-safe AI assistant guidance | EPAM GenAI policy + Advisory pack | Safe Harbor gate needed for PII and confidential data | validated | compliance lead reviews |

### Weekly status-report skeleton

Delivery health · milestone movement · risk/issue movement · decisions needed · staffing/capability notes · AI-adoption signal · customer-benefit evidence · next action.

### Approved-source prompt

Draft the weekly status report using only the approved sources in the source map. Flag missing or stale evidence instead of inventing it.

## 04-maturity-baseline.md

| SDLC phase | Score | Evidence statement | Weak/strong signal | Project outcome affected | First adoption hypothesis |
|---|---|---|---|---|---|
| Intake | L0 | opportunity triage lives in email threads | weak | scope stability | use AI-assisted qualification and source-linked triage |
| Plan | L1 | story-drafting notes in shared drive | weak | predictability | add reviewed AI-drafted acceptance criteria |
| Build | L2 | `rules/` repo and PR comments mention AI review | strong | cycle time and quality | standardize rule-file lint and AI PR review |
| Validate | L1 | test prompts in shared folder; no golden set | weak | defect escape | add eval/golden-set gate |
| Handoff | L1 | decisions still live in chat | weak | go-live readiness | add Decision Memory completeness gate |
| Learn | L1 | retro decks in shared drive | weak | continuous improvement | turn retro into repo artefact and improvement backlog |

Two weakest phases: Intake and Handoff. At least one L0/L1: Intake = L0.

## 05-operating-model.md

| SDLC phase | Ritual | Cadence | AI checkpoint (+ gate) | Inputs | Outputs | Owner | Rollout stage | Exit gate | Project outcome improved |
|---|---|---|---|---|---|---|---|---|---|
| Intake | opportunity triage | weekly | AI-assisted opportunity summary passes source check | RFP, sales notes | qualification memo | delivery lead | pilot | 3/3 summaries have source links | scope stability |
| Plan | refinement | biweekly | AI-drafted acceptance criteria reviewed by BA | PRD draft | refined backlog | BA lead | expand | 80% of stories carry reviewed ACs | predictability |
| Build | sprint | biweekly | AI-assisted PR review passes rule-file lint | code, rules | PR evidence block | tech lead | standardize | lint = 0 errors for 4 weeks | cycle time and quality |
| Validate | test review | sprintly | AI-generated tests pass QA review | PRD, code | test pack | QA lead | pilot | golden-set pass >= 90% | defect escape |
| Handoff | release readiness | per release | Decision Memory completeness check | release notes | handoff pack | delivery lead | pilot | 100% release decisions logged | go-live readiness |
| Learn | retro | biweekly | AI clusters retro themes and writes improvement artefact | retro notes | improvement backlog | delivery lead | pilot | at least 1 repo artefact per retro | continuous improvement |

### Operating-model diagram (Mermaid source)

```mermaid
flowchart LR
  Intake_ritual[Intake: opportunity triage] --> Intake_ai[AI opportunity summary] --> Intake_gate{3/3 source links}
  Plan_ritual[Plan: refinement] --> Plan_ai[AI-drafted ACs] --> Plan_gate{80% stories reviewed}
  Build_ritual[Build: sprint] --> Build_ai[AI PR review] --> Build_gate{lint 0 for 4 weeks}
  Validate_ritual[Validate: test review] --> Validate_ai[AI-generated tests] --> Validate_gate{golden-set >= 90%}
  Handoff_ritual[Handoff: release readiness] --> Handoff_ai[Decision Memory check] --> Handoff_gate{100% decisions logged}
  Learn_ritual[Learn: retro] --> Learn_ai[AI clusters themes] --> Learn_gate{1+ repo artefact}
```

## 06-gates.md

| Phase gate | Required check | Numeric threshold | Enforcement mechanism | Escalation path | AI-use authorization row | Customer risk prevented |
|---|---|---|---|---|---|---|
| Build | AI-assisted PR review plus rule-file lint | lint = 0 errors; reviewer signs every AI-authored change | CI + tech-lead review | tech lead decides block/override; delivery lead records exception | CodeMie, Claude, or DIAL only; source code allowed only with SOW confirmation; no credentials/secrets | quality regression |
| Validate | eval run for sales-ops assistant | golden-set pass rate >= 90%; 0 critical safety failures | QA signoff | QA lead blocks release; delivery lead escalates timeline impact | confidential test data only in approved tool tier with MSA/SOW authorization; PII removed before cloud reasoning | defect escape and policy breach |
| Handoff | Decision Memory completeness check | 100% release decisions have owner, rationale, rejected option, date | human review | delivery lead owns signoff | AI may summarize decision logs only after client-data authorization is confirmed | go-live confusion |

Safe Harbor summary: Public/Internal can use approved tools with output review; confidential client data requires permitted tool tier and MSA/SOW authorization; strictly confidential data is blocked unless explicitly authorized; PII is removed before cloud reasoning unless authorized by the data owner; credentials/secrets never enter AI tools; source code requires SOW/tool-tier confirmation.

## 07-telemetry-status.md

### Adoption metrics

| Metric | Denominator | Source | Reviewer | Cadence | Stakeholder |
|---|---|---|---|---|---|
| AI-assisted PR rate | all PRs in sprint | Git + gateway usage | tech lead | weekly | client CTO |
| Decision Memory completion rate | all release decisions | decision log review | delivery lead | weekly | client COO |
| AI-generated test-case review rate | all test cases added in sprint | QA repo review | QA lead | sprintly | compliance lead |

### Outcome metrics

| Metric | Baseline | Target / movement | Source | Reviewer | Cadence | Customer benefit |
|---|---|---|---|---|---|---|
| PR rework rate | 18% last month | below 12% by day 90 | Jira + PR labels | tech lead | sprintly | lower delivery churn |
| defect escape rate | 7 escaped defects last release | 3 or fewer | defect tracker | QA lead | release | safer release |
| decision-reopen count | 4 reopened decisions last month | 1 or fewer | decision log | delivery lead | weekly | clearer handoff |

Weekly status skeleton: health, movement since last report, risks/issues, decisions needed, AI-adoption signal, customer-benefit evidence, next action.

## 08-90day-benefits-plan.md

| SDLC phase | Current maturity | Day-90 target | Customer benefit | Falsifiable evidence | Owner | Gate / telemetry proof | Champion or enablement support | Status audience |
|---|---|---|---|---|---|---|---|---|
| Intake | L0 | L1 | more stable scope, fewer mid-flight surprises | 3/3 qualification summaries carry source links and unplanned scope changes <= 2 per month | delivery lead | source-check gate + scope-change trend | delivery champion 10% protected time | EPAM delivery sponsor |
| Validate | L1 | L2 | lower defect escape | golden-set pass >= 90% and escaped defects <= 3 | QA lead | eval gate + defect trend | QA champion 10% protected time | compliance lead |
| Handoff | L1 | L2 | fewer reopened decisions | 100% release decisions logged and decision reopens <= 1 | delivery lead | Decision Memory gate + status report | delivery champion 10% protected time | client COO |
| Build | L2 | L3 | lower PR rework | lint = 0 for 4 weeks and PR rework below 12% | tech lead | rule-file lint + PR telemetry | engineering champion 15% protected time | client CTO |

Review cadence: biweekly working reviews; day 30 gate setup; day 60 telemetry trend check; day 90 sponsor readout.

Bootcamp win evidence: weekly delivery-health + AI-adoption memo with one customer-benefit metric moved from baseline.

Sponsor ask: confirm Azure specialist availability and approve protected time for QA/engineering/delivery champions.
