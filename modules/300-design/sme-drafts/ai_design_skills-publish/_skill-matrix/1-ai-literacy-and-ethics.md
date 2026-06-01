# AI Literacy and Ethics

> AI Forward Workgroup definition. Reference-only — tracks the company's perspective on this skill.

**Module:** M1 — AI Tooling & Delivery
**Scope:** All roles

## Description

Understanding how AI is used in products, what it can and cannot do, and the risks it can introduce. Includes how AI supports product and business requirements, and how to design for safety, fairness, privacy, and clear user understanding.

## Sub-skills

| Sub-skill                                                                                                                                         | Entry Level | Description                                                                                                              |
| ------------------------------------------------------------------------------------------------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------ |
| [AI Feasibility Assessment](../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md)                         | Awareness   | Evaluating AI technical feasibility and strategic value; contributing UX analysis to AI feature decisions                |
| [AI Trust & Guardrail Design](../_ready_to_levelup/sub-skills/1-2-ai-trust-and-guardrail-design.md)                                               | Awareness   | Designing safe and ethical AI interfaces: behavioral constraints, consent flows, and privacy-preserving patterns         |
| [Responsible AI Governance](../_ready_to_levelup/sub-skills/1-3-responsible-ai-governance.md)                                     | Advanced    | Establishing cross-team governance standards and designing for EU AI Act, GDPR, and other regulatory frameworks          |

---

## Proficiency Levels

**Awareness:** Recognizes where AI is used in the product, understands basic limitations and risks such as incorrect or biased outputs, and makes AI involvement visible to users.

**Applied:** Translates business and product requirements into appropriate AI use, defines guardrails to reduce risk, and ensures solutions meet expectations for trust, privacy, and clarity.

**Advanced:** Shapes how AI is used across systems, sets standards for responsible design, and ensures outputs and experiences meet business, regulatory, and user trust requirements.

## Design Outputs

- Feature prioritization documents

## Integrated Capabilities

- AI feature prioritization

## Change Log

> Official reference: `40_Archive/20260511-wip-insights/_wip_skills/1-ai-literacy-and-ethics.md`.


#### Sub-skills table — row removed
*Before:* `1-2 Algorithmic Risk Mapping` (Awareness) — "Identifying where AI introduces bias, errors, or privacy risks in a product"
*After:* (removed; consolidated into Skill 6 as `6-1 Algorithmic Risk & Bias Analysis`)
*Reason:* This sub-skill is a UI-pattern execution activity (designing the risk-and-bias review artifact in design reviews), not a literacy-layer activity. It now lives under Skill 6 (AI Trust UX Patterns) alongside other design-pattern execution sub-skills. Skill 1 owns AI knowledge + ethics + governance; Skill 6 owns the design patterns.

#### Sub-skills table — row removed
*Before:* `1-3 AI Transparency & Disclosure UX` (Awareness) — "Making AI involvement visible through labels, watermarks, and explainability patterns"
*After:* (removed; consolidated into Skill 6 as `6-2 AI Transparency, Disclosure & Labeling`)
*Reason:* Same reasoning as row #1. Disclosure UX is a UI-pattern execution activity. It lives more cleanly under Skill 6 alongside related disclosure / provenance / consent patterns.

#### Design Outputs — items removed
*Before:* "Risk mapping matrices" · "AI disclosure UI components"
*After:* (removed)
*Reason:* These outputs are produced by sub-skills 1-2 and 1-3, which moved to Skill 6. Their outputs follow them.

#### Integrated Capabilities — item removed
*Before:* "Basic risk mapping"
*After:* (removed)
*Reason:* Same as row #3 — risk mapping capability is now Skill 6's.

#### Sub-skill links
*Before:* `sub-skills/...` (relative to original `_wip_skills/` folder)
*After:* `../_ready_to_levelup/sub-skills/...` (points to current sub-skill location)
*Reason:* Operational path update — links must resolve to the actual sub-skill files. Not a content change.


#### Sub-skills table — 6 rows consolidated to 3
*Before:* `1-1 AI Capability Literacy` (Awareness) + `1-4 AI Value Prioritization` (Applied)
*After:* `1-1 AI Feasibility Assessment` (Awareness)
*Reason:* Literacy without prioritization is untestable as a design artifact; both sub-skills feed the same deliverable (feature capability assessment). Novice level retains the literacy scaffold; higher levels apply it to prioritization judgment.

#### Sub-skills table — 6 rows consolidated to 3
*Before:* `1-5 AI Behavioral Guardrails` (Applied) + `1-6 Ethical AI Experience Design` (Applied)
*After:* `1-2 AI Trust & Guardrail Design` (Awareness)
*Reason:* Same product, same audience, same goal — safe and trustworthy AI UX. Guardrails are the technical implementation; ethical design is the values framework. Designers apply both simultaneously. Entry level lowered to Awareness to allow Novice exposure.

#### Sub-skills table — 6 rows consolidated to 3
*Before:* `1-7 AI Ethics & Governance` (Advanced, stub) + `1-8 Regulatory AI Compliance` (Advanced, stub)
*After:* `1-3 Responsible AI Governance` (Advanced)
*Reason:* Same role (AI Experience Architect / compliance lead), same stakeholders, same enterprise scope. Internal governance standards and external regulatory compliance are two faces of one organizational process. Both originals were stubs; merged card is fully developed.

#### Summary of impact on Skill 1 scope:

Skill 1 now focuses on the **knowledge and policy layer** — AI literacy, value prioritization, ethical design judgment, governance, and regulatory awareness. The **design pattern execution layer** (risk-review artifacts, disclosure labels, transparency patterns) moves to Skill 6. The two skills together cover the same overall territory but with cleaner separation: Skill 1 = "what to know and decide"; Skill 6 = "what to design in the UI."

**Mandatory baseline note:** When this redefinition is adopted, the AI-Ready Mandatory baseline for every designer spans Skill 1 + Skill 6 — specifically `1-1 AI Feasibility Assessment` (Skill 1) + `6-1 Algorithmic Risk & Bias Analysis` + `6-2 AI Transparency, Disclosure & Labeling` (Skill 6).
