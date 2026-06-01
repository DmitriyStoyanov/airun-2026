# AI-Ready Self-Assessment

> **Self-check by the designer.** A short yes/no checklist for designers to self-evaluate AI-Ready coverage. Designed to take **~15 minutes**. Anchored to the AI-Ready profile in [ai-profiles.md](../02_Profiles/ai-augmented-designer-profiles.md).
>
> **This is self-assessment only.** Formal evaluation (manager-led walkthrough, portfolio review, RM sign-off) is a separate process — see [`ai-skill-assessment-framework.md`](ai-skill-assessment-framework.md) for the Lens A + B + C flow. This document is purely Lens A.

---

## How to Use

1. **Walk through items honestly** — yes/no with one-line evidence per item. Mandatory items should all be "Yes" to qualify yourself as AI-Ready. Optional items count toward an "AI-Ready+" self-verdict.
2. **Read your self-verdict** at the bottom (§ Self-Verdict) — this is what you tell yourself and bring into a career conversation.
3. **Optional:** schedule a 30-min joint walkthrough with your RM or Lead Designer to discuss the result together. This is **not** a separate evaluation step — just a sanity-check conversation. The formal evaluation (if needed) is the separate process described in [`ai-skill-assessment-framework.md`](ai-skill-assessment-framework.md).

This is a **portable PDP artifact** — keep it on your profile, revisit every six months, update as regulations and tools evolve.

---

## Self-Assessment

### Mandatory: Skill 1 (AI Literacy) + Skill 6 (AI Trust UX Patterns)

Three anchor sub-skills together form the AI-Ready Mandatory baseline:

- [1-1 AI Feasibility Assessment](../../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md) — knowing what AI is and how it works *(Skill 1)*
- [6-1 Algorithmic Risk & Bias Analysis](../../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md) — spotting and mitigating algorithmic risks *(Skill 6)*
- [6-2 AI Transparency, Disclosure & Labeling](../../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md) — applying disclosure patterns in UI *(Skill 6)*

| # | Question | Yes / No | Evidence (one line) |
|:---:|---|:---:|---|
| 1 | I can explain in one minute the difference between a generative model (LLM, image generator), a predictive model (recommendation, ranking), and a rule-based system — and identify which one powers a feature when I see it. | ☐ | |
| 2 | I can name the four common AI failure modes (hallucination, bias, confidence drift, privacy leakage) and give one concrete UX consequence of each. | ☐ | |
| 3 | When I see "AI" in a product brief, I write down clarifying questions about which AI type is involved and where it can fail — before I start designing. | ☐ | |
| 4 | I have run at least one informal algorithmic risk review for a feature: listed three risks, classified them (bias / error / privacy), and named the affected user groups. | ☐ | |
| 5 | I can distinguish a one-off system error (model returned a wrong output once) from a systemic risk (model consistently fails for a specific group). | ☐ | |
| 6 | I have annotated at least one Figma file with risk flags at points where model error is most likely to surface. | ☐ | |
| 7 | I can name the regulatory baseline for AI disclosure in a product I have worked on (EU AI Act, GDPR, FTC, or equivalent) and the type of disclosure it requires. | ☐ | |
| 8 | I can choose the right disclosure pattern for context — inline label vs. tooltip vs. persistent banner vs. watermark — and explain why one fits a situation better than another. | ☐ | |
| 9 | I have audited at least one screen for missing disclosure and proposed at least one new disclosure pattern with copy. | ☐ | |

**Mandatory self-verdict:** AI-Ready requires all of Q1–Q9 marked "Yes" with one-line evidence on at least six of them. If you have any "No" on Mandatory — you are not yet AI-Ready; build the missing item before claiming the status.

---

### Optional: Skills 2 / 3 / 4 — Hands-On AI in the Designer's Workflow

Anchor sub-skills: [2-1 AI-Generated Assets](../../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md) · [3-1 AI Prompt Engineering](../../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md) · [4-1 Agent-Ready Handoff](../../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md)

| # | Question | Yes / No | Evidence (one line) |
|:---:|---|:---:|---|
| 10 | I have used at least two AI design tools (Figma AI, Midjourney, Firefly, or equivalent) in a real sprint task and can describe when each is the right choice. | ☐ | |
| 11 | I have written at least five production prompts that produced reliable output, and I keep a prompt log for at least one project. | ☐ | |
| 12 | I have generated handoff annotations or specs using an AI tool and reviewed them for accuracy before sharing with the dev team. | ☐ | |
| 13 | I can recognize hallucinated UI components in AI-generated output — missing states, broken logic, design system mismatches — and decide whether to fix, regenerate, or discard. | ☐ | |
| 14 | I have written at least one basic `SPEC.md` or equivalent structured spec that an AI coding tool (Cursor, Copilot, Claude Code) can consume. | ☐ | |

**Optional self-verdict:** AI-Ready+ requires at least four of Q10–Q14 marked "Yes" with one-line evidence.

---

## Self-Verdict

Apply your scores to the table below:

| Verdict | Self-criteria | What to do next |
|---|---|---|
| **☐ AI-Ready+ — I'm here** | All Q1–Q9 "Yes" with evidence on ≥6 · plus ≥4 of Q10–Q14 "Yes" with evidence | Bring this self-assessment into your next career conversation; you are operating above baseline |
| **☐ AI-Ready — I'm here** | All Q1–Q9 "Yes" with evidence on ≥6 | Bring this self-assessment into your next career conversation; you meet the 2026 baseline |
| **☐ Gap — Not yet AI-Ready** | One or more of Q1–Q9 marked "No" | Build the missing items via [`ai-ready-4-week-training-plan.md`](ai-ready-4-week-training-plan.md); self-reassess after the training |

**My growth plan (if Gap):**
- Sub-skills to focus on: ____________________________________
- Target self-reassessment date: __________________
- Mentor / supporting Practitioner I'll consult: __________________

---

## Optional: Joint Walkthrough with RM / Lead Designer

After completing self-assessment, you may schedule a **30-min walkthrough call** with your RM or Lead Designer to discuss your verdict together. This is **not** a formal evaluation step — it's a sanity-check conversation:
- You walk through your answers and the evidence behind them
- They probe 2–3 items where you marked "Yes" (to confirm understanding) and any "No" items (to identify growth path)
- You leave with shared alignment on your AI-Ready status and any next steps

**This is informal.** The formal AI-Ready evaluation (manager-led walkthrough + artifact review + RM confirmation) is a separate process — see [`ai-skill-assessment-framework.md`](ai-skill-assessment-framework.md). Use this self-assessment as input to that formal process when AI-Ready confirmation is on the table.

---

## Notes on Use

- **Lens reference:** This document is **Lens A only** (self-assessment) from [`ai-skill-assessment-framework.md`](ai-skill-assessment-framework.md). Lens B (artifact review) and Lens C (RM sign-off) are separate processes the framework describes.
- **Frequency:** Run this self-assessment **before your first AI-Ready confirmation** and then **every 12 months** as part of self-orientation. Regulations (EU AI Act, GDPR) and AI tools evolve quickly; what counts as "literate" in 2026 will not be sufficient in 2027.
- **Designer effort:** ~15 minutes, self-paced.
- **Self-check questions inside each sub-skill card** are richer than the yes/no above — if you marked "No" on a Mandatory item, the relevant sub-skill card has deeper self-check questions and learning anchors.
- **Going to Practitioner:** Use [`ai-practitioner-self-assessment.md`](ai-practitioner-self-assessment.md) — this file is for AI-Ready baseline only.

---

## Related Documents

- [ai-profiles.md](../02_Profiles/ai-augmented-designer-profiles.md) — full profile definitions
- [ai-ready-4-week-training-plan.md](ai-ready-4-week-training-plan.md) — how to reach AI-Ready
- [ai-toolset-by-designer-profile.md](../04_Playbooks/ai-toolset-by-designer-profile.md) — tools expected at this level
- [ai-skills-alignment-with-levelup-skill-matrix.md](ai-skills-alignment-with-levelup-skill-matrix.md) — how AI-Ready maps to classic LevelUp skills
