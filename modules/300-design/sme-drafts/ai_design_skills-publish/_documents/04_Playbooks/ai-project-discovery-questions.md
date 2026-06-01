# AI Project Discovery Questions Template

> A reusable list of probing questions for Day 1 on a new AI-touched engagement. Use it in the kickoff call with PM, BA, engineering lead, and (where available) the client product owner.
>
> Goal: by end of the call, you can classify the project type, identify the AI footprint, scope the regulatory baseline, and spot the top three unknowns to resolve in the first week.
>
> Use alongside [first-week-on-ai-project.md](first-week-on-ai-project.md).

---

## How to Use

- **Don't ask all 15 questions in one session.** Split across PM (scope & business), BA (data & requirements), engineering lead (technical & infrastructure).
- **Pace the conversation.** Questions are grouped — a fluent kickoff calls run in 30–45 minutes total.
- **Capture answers in a Day 1 brief** (one page, in the project working space). Use "Open" for questions that need follow-up.
- **Adapt language to audience.** A non-technical PM may not know "RAG vs predictive ML." Translate. The glossary helps — see [glossary.md](../glossary.md).

---

## Block 1 — AI Footprint in the Product

*Ask the PM and BA together. ~10 minutes.*

1. **Is AI part of what the user sees or interacts with?** If yes, what features, screens, or flows? *(Anchors project type: AI-Native Product vs. Classic Product vs. Modernization.)*
2. **What type of AI is in scope?** Generative (LLM, chatbot, content generation), Predictive (recommendation, ranking, scoring), Rule-based, or a mix? *(Distinct failure modes per type. See [glossary.md § AI System Types](../glossary.md#ai-system-types).)*
3. **Is this a new AI feature, a replacement of an existing one, or a modernization of legacy logic?** *(Affects scope of discovery — Greenfield vs Brownfield vs Migration.)*
4. **Does the client have AI-related success metrics?** Accuracy, hallucination rate, user adoption, cost-per-request, latency targets? *(These drive evaluation design — Skill 8 territory.)*

---

## Block 2 — Data Flow and Compliance

*Ask the BA and engineering lead. ~10 minutes. **Critical for regulated industries.***

5. **What data flows through the AI?** User input, internal documents, third-party data, public sources? Are any of those PII, PHI, financial records, or regulated content?
6. **Is the AI hosted by the client, by EPAM, or by a third-party provider (OpenAI, Anthropic, Google)?** *(Implies data exposure scope. Some clients allow only internal hosting.)*
7. **What's the data retention policy for AI interactions?** Are prompts and responses logged, stored, retained for training, anonymized? *(Affects user disclosure obligations and GDPR posture.)*
8. **Which regulatory frameworks apply to this product?** EU AI Act (risk classification?), GDPR (Article 22 automated decision-making?), HIPAA, PCI-DSS, FCA / SEC, industry-specific? *(Sets the regulatory baseline — Skill 1 territory.)*

If the answer to Question 5 is "yes, regulated data" or to Question 8 is "high-risk industry" — review the [playbook-for-classic-and-regulated-projects.md](playbook-for-classic-and-regulated-projects.md) before proceeding.

---

## Block 3 — Confidence, Fallback, and Human Oversight

*Ask the engineering lead and the product / design partner. ~10 minutes.*

9. **What's the AI's confidence indicator?** Does the model expose a confidence score? Probability? Source attribution? *(Drives confidence calibration UX — Skill 6-1 AI Trust UI Patterns.)*
10. **What happens when AI is uncertain or refuses?** Is there a fallback path? Human escalation? Default response? *(Drives 5-2 Conversational Sad-Path Design — error states, graceful refusal, runtime HITL escalation.)*
11. **Where do humans stay in the loop?** Review before publish? Audit after the fact? Real-time approval? No human review? *(High-stakes use cases require HITL by EU AI Act in many cases — Article 14.)*
12. **What's the worst-case failure scenario?** What harm could occur if the AI hallucinates, leaks data, exhibits bias, or breaks? Who is most exposed? *(Anchors risk mapping — Skill 1-2.)*

---

## Block 4 — Tooling, Team Maturity, Cost

*Ask the engineering lead and PM. ~10 minutes.*

13. **What AI tools is the dev team using?** Cursor, Copilot, Claude Code, in-house? Is the team AI-fluent or learning? *(Drives 4-1 handoff conventions.)*
14. **What's the token cost / inference budget?** Is this a $100/month side-feature or a $50k/month production system? *(Cost shapes UX choices: streaming vs batch, model choice, retry budget.)*
15. **What's the team's prior AI delivery experience?** First AI feature ever, third, twentieth? Has the team handled bias / hallucination incidents before? *(Drives onboarding intensity and where to set guardrails.)*

---

## Closing Probe — The Unknown Unknowns

After Blocks 1–4, ask one final question to surface what you didn't ask about:

> **"What about this AI engagement worries you most as we start? What's the thing you'd want a senior designer to push back on if they spot it?"**

This typically surfaces governance, contract, or political concerns the structured questions miss.

---

## Output: Day 1 Brief Structure

By end of the call, populate a one-page brief with:

```
PROJECT: [name]
DATE: [date]
PARTICIPANTS: [names + roles]

1. AI FOOTPRINT
   - In product: [Yes / No / Partial]
   - Type: [Generative / Predictive / Rule-based / Mix]
   - Engagement type: [Discovery / New Features / Modernization]

2. DATA & COMPLIANCE
   - Data sensitivity: [PII / PHI / Financial / Generic / Other]
   - AI hosting: [Client / EPAM / 3rd party]
   - Retention: [...]
   - Regulatory frameworks: [...]
   - Constrained Mode: [Yes — Scenario A/B/C / No]

3. AI BEHAVIOR & OVERSIGHT
   - Confidence indicator: [Score / None / Probability / Source]
   - Fallback path: [...]
   - HITL points: [...]
   - Worst-case scenario: [...]

4. TOOLING & TEAM
   - Dev team AI tools: [Cursor / Copilot / etc.]
   - Token budget: [...]
   - Team AI maturity: [Low / Mid / High]

5. TOP 3 UNKNOWNS (resolve by end of week)
   - [...]
   - [...]
   - [...]

6. NEXT STEPS
   - [Day 2 actions]
```

---

## When to Skip Questions

- **Classic product (no AI in product):** Skip Block 3 entirely. Run Blocks 1, 2, 4 in 15 minutes. Move quickly to [playbook-for-classic-and-regulated-projects.md](playbook-for-classic-and-regulated-projects.md).
- **Quick fix / small AI feature:** Run an abbreviated Block 1 + Block 3 only. ~15 minutes.
- **Modernization with no AI features in scope:** Block 1 question 3 confirms this; then jump to Block 4 (tooling, team AI maturity, handoff conventions).

---

## Common Anti-Patterns

1. **Asking the questions in writing only.** Email replies are short and miss nuance. Run the kickoff conversation; capture in writing afterward.
2. **Letting "we don't know yet" stand.** If the client hasn't decided the AI hosting or regulatory framework, that's a Top 3 Unknown — escalate.
3. **Stopping at Block 1.** The exciting "what AI features?" question is the easiest. The data / compliance / fallback questions are where risk lives.
4. **Not adapting language to a non-technical PM.** "What's the model confidence indicator?" doesn't land. "When the AI is unsure, how does the user know?" lands. Same question, accessible phrasing.

---

## Related Documents

- [first-week-on-ai-project.md](first-week-on-ai-project.md) — full Day 1–5 playbook (this template is the Day 1 probe)
- [playbook-for-classic-and-regulated-projects.md](playbook-for-classic-and-regulated-projects.md) — when answers indicate regulated / classic project
- [ai-toolset-by-designer-profile.md](ai-toolset-by-designer-profile.md) — for Block 4 tool decisions
- [glossary.md](../glossary.md) — terminology if the client uses unfamiliar terms
- [internal-selling-kit/](../05_Sales/Internal_Selling_Kit/) — for objection handling during the call
