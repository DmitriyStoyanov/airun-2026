# Conversational Design

> AI Forward Workgroup definition. Reference-only — tracks the company's perspective on this skill.

**Module:** M2 — AI Product & System Logic
**Scope:** UX Design, Content Strategy

## Description

Designing how users interact with AI assistants, copilots, and multi-agent systems. Four coordinated practice areas: **Conversational Happy-Path Design** (intent mapping, dialogue flow, latency UX), **Conversational Sad-Path Design** (error / refusal / runtime HITL escalation / Transfer of Control), **Agentic Governance & Monitoring** (HOTL/HOOTL dashboards for autonomous agents — Tier 2), **Multi-Agent System Orchestration** (architecture maps for multi-agent coordination — Tier 2).

## Sub-skills

| Sub-skill                                                                                          | Entry Level | Description                                                                                                                  |
| -------------------------------------------------------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------------------------------- |
| [Conversational Happy-Path Design](../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md) | Awareness   | Intent mapping + multi-turn flow + latency UX + cold-start onboarding (happy-path conversational moments)                    |
| [Conversational Sad-Path Design](../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md) | Awareness   | Error states + graceful refusal + runtime HITL escalation + Transfer of Control (sad-path / handoff moments). Runtime HITL — distinct from training-time HITL in 7-3. |
| [Multimodal AI Experience Design](../_ready_to_levelup/sub-skills/5-3-multimodal-ai-experience-design.md) | Applied     | Designing experiences combining text, image, audio, and video AI inputs/outputs. *Relocated from Skill 3 (former 3-6) on 2026-05-15; renumbered 5-5 → 5-3 on 2026-05-26.* |
| [Agentic Governance & Monitoring](../_ready_to_levelup/sub-skills/5-4-agentic-governance-monitoring.md) | System      | HOTL / HOOTL monitoring dashboards for autonomous AI operations (Tier 2 — AI Experience Architect)                           |
| [Multi-Agent System Orchestration](../_ready_to_levelup/sub-skills/5-5-multi-agent-system-orchestration.md) | System      | Multi-agent orchestration maps, communication protocols, handoff conditions (Tier 2 — AI Experience Architect)               |

## Proficiency Levels

**Awareness:** Creates simple chatbot conversations, including prompts and basic error messages. Maps user intents (what users want to achieve) and designs straightforward responses. Recognizes when AI fails and what fallback is needed.

**Applied:** Designs complete multi-turn conversational flows with happy path + sad path (error / refusal / HITL escalation). Authors intent inventory from real source. Designs latency UX and graceful refusal copy. Specifies Transfer of Control patterns at engagement scope.

**Systemic:** *Designs HOTL/HOOTL monitoring dashboards for autonomous agent operations · designs multi-agent orchestration architectures. These are **AI Experience Architect (Tier 2) territory** — Practitioner has recognize/brief/integrate capability.*

## Design Outputs

**Conversational Happy-Path Design (anchor: 5-1):**
- Intent inventory / intent map (≥40 intents from real source)
- Conversational state diagram
- Decision tree for intent routing
- Latency / streaming / progress UX patterns
- Cold-start / onboarding conversational design

**Multimodal AI Experience Design (anchor: 5-5):**
- Modality selection rationale and input/output channel map
- Multimodal failure state map (per modality)
- Cross-modal context handoff spec
- Multimodal UX evaluation framework

**Conversational Sad-Path Design (anchor: 5-2):**
- Error state library (no-match / low-confidence / timeout / out-of-scope)
- Graceful refusal copy library
- HITL escalation flow (conversational handoff)
- Transfer of Control patterns (AI ↔ human ↔ specialist-AI)
- Agent persona / brand voice per agent (when multi-agent context)

**Agentic Governance & Monitoring (anchor: 5-3, Tier 2 territory):**
- HOTL / HOOTL monitoring dashboards
- Anomaly threshold definitions and alert UX
- Intervention control patterns for human operators

**Multi-Agent System Orchestration (anchor: 5-4, Tier 2 territory):**
- Multi-agent orchestration maps (authority hierarchy, communication protocols)
- Cross-agent coordination diagrams
- Multi-agent service flow architectures

## Integrated Capabilities

**5-1 Conversational Happy-Path Design:**
- Maps user intents and routes them through conversational logic
- Designs multi-turn dialogue flows with state and context carry-over
- Designs latency / streaming / progress UX for AI responses
- Designs cold-start and onboarding conversational moments

**5-2 Conversational Sad-Path Design:**
- Designs conversational error and refusal flows
- Designs HITL escalation flows for conversational AI
- Designs Transfer of Control patterns between AI and human / system / specialist-agent

**5-4 Agentic Governance & Monitoring:**
- *Recognizes when HOTL / HOOTL monitoring is needed for autonomous agent workflows; briefs AI Experience Architect; integrates resulting dashboard / intervention patterns* — Tier 2 boundary

**5-5 Multi-Agent System Orchestration:**
- *Recognizes when multi-agent orchestration design is needed; briefs AI Experience Architect; integrates orchestration model into per-agent SPEC* — Tier 2 boundary

## Related Company Skills

- **[Natural Language Understanding](https://levelup.epam.com/skill/externalUserId=4060741400383826258&skillId=4060741400383812246&skillLevelId=7770000000000001001)** — technical foundation for conversational interfaces: intent recognition, entity extraction, slot filling, and dialogue management. Advanced and Expert designers benefit from understanding NLU mechanics when designing intent maps and fallback hierarchies.

---

## Change Log

> Official reference: `40_Archive/20260511-wip-insights/_wip_skills/5-conversational-design.md`.


#### Sub-skill links
*Before:* `sub-skills/...`
*After:* `../_ready_to_levelup/sub-skills/...`
*Reason:* Operational path update. Not a content change.

#### **Sub-skill consolidation 9 → 4 (2026-05-13 Skill 5 redesign)**
*Before:* **Before (9):**
  5-1 AI Intent Mapping
  5-2 AI Conversational Flow
  5-3 AI Error State Design
  5-4 AI Graceful Refusal Design
  5-5 AI Latency & Progress UX
  5-6 Human-in-the-Loop (HITL) Design
  5-7 AI Transfer of Control (ToC)
  5-8 Agentic Governance & Monitoring
  5-9 Multi-Agent System Orchestration
*After:* **After (4):**
  **5-1 Conversational AI Flow Design** ← former 5-1 Intent Mapping (merged) + 5-2 Conversational Flow (promoted to anchor) + 5-5 Latency & Progress UX (merged)
  **5-2 Conversational Error & HITL Design** ← former 5-3 Error State (merged) + 5-4 Graceful Refusal (merged) + 5-6 HITL (promoted to anchor) + 5-7 Transfer of Control (merged)
  **5-4 Agentic Governance & Monitoring** ← former 5-8 (renumbered, kept separate)
  **5-5 Multi-Agent System Orchestration** ← former 5-9 (renumbered, kept separate)
*Reason:* Per "same job + same tool + same use case → consolidate" principle. Happy-path conversational design (intent + flow + latency UX) shares intent inventory + state diagram + flowchart tooling → one anchor (5-1). Sad-path conversational design (error + refusal + HITL + ToC) shares copy library + state machine work → one anchor (5-2). 5-8 (interface design for HOTL/HOOTL dashboards) and 5-9 (architecture design for multi-agent coordination) are different work types — kept separate despite both being Tier 2 territory, per K.H. clarification 2026-05-13. Cascading updates: `_documents/ai-profiles.md`, `_documents/ai-practitioner-self-assessment.md`, `_documents/ai-practitioner-growth-plan.md`, `_documents/ai-artifact-quality-rubric.md`. **Removed (purely): none.**

#### **Archive relocation (2026-05-13)**
*Before:* Old 9 sub-skill cards at `_ready_to_levelup/sub-skills/_archive-2026-05-13-skill-5-consolidation/`
*After:* Moved to `40_Archive/sub-skills-archives/2026-05-13-skill-5-consolidation/`
*Reason:* Keep `_ready_to_levelup/sub-skills/` clean — only active sub-skills exported to LevelUp portal; archived versions consolidated under `40_Archive/sub-skills-archives/`.

#### **Sub-skill 5-1 + 5-2 naming alignment (2026-05-15)**
*Before:* 5-1 *Conversational AI Flow Design* + 5-2 *Conversational Error & HITL Design*
*After:* 5-1 **Conversational Happy-Path Design** + 5-2 **Conversational Sad-Path Design**
*Reason:* Both cards already used Happy-Path / Sad-Path terminology in their Description sections (from the 2026-05-13 consolidation), but file-level names did not reflect it — naming debt. Trigger: Skill 7 consolidation 2026-05-15 added a new "HITL Interface Design" (training-time HITL) sub-skill; "& HITL" in the 5-2 name created proximity ambiguity. Investigation found 5-2 already covered four sad-path patterns (error / refusal / HITL / Transfer of Control), so the HITL-anchor in the name was imprecise from the start. Rename to Happy/Sad symmetry fixes both at once: name matches scope, HITL term freed for 7-3. Card content unchanged. Pre-rename snapshot at `40_Archive/sub-skills-archives/20260515-skill-5-naming-alignment/`.


#### **5-3 Multimodal AI Experience Design added (2026-05-15)**
*Before:* Skill 5 had 4 sub-skills
*After:* Added 5-3 Multimodal AI Experience Design (Applied entry, full proficiency levels)
*Reason:* Multimodal AI interaction design relocated from Skill 3 (former 3-6). Skill 3 consolidation 2026-05-15 identified multimodal as an interaction-modality concern rather than a content architecture concern — Skill 5 (Conversational / Interaction Design) is the correct home. Corresponding Design Outputs block added.

#### Summary of impact on Skill 5 scope (2026-05-13, 2026-05-15):

Net sub-skill count: 9 → 4 (2026-05-13 consolidation), 4 → 5 (2026-05-15 multimodal addition from Skill 3). 5-1 / 5-2 renamed 2026-05-15 for naming-content alignment; substance unchanged.

> *Note on AI Practitioner profile:* In `_documents/ai-profiles.md`, the AI Practitioner profile holds full Applied across new 5-1 and 5-2 (replacing the former 5-1 through 5-6 + 5-7 Awareness listing). New 5-3 and 5-4 remain Tier 2 territory. 5-3 Multimodal is Applied — same as its former position in Skill 3.
