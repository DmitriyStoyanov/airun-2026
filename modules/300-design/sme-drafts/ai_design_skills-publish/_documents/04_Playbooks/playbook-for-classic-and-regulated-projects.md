# Constrained Mode Playbook — AI Design on Classic / Regulated Projects

> Many EPAM engagements are **classic projects** (no AI in the product) or **regulated projects** (banking, healthcare, government, defense) where AI exposure to the user or to client data is restricted by contract, regulation, or client policy. This playbook describes how an AI-augmented designer continues to deliver AI-driven value in these contexts — quietly, safely, and without violating constraints.
>
> **The principle:** AI in *your* workflow is independent of AI in the *product*. You can be an AI-Ready or Practitioner designer on a 100% classic project — the AI work moves from the user-facing surface to your own delivery layer.

---

## When to Use This Playbook

Use this document when one or more of the following are true for your engagement:

1. **AI is not in the product.** The client is not building AI features; the user never interacts with an AI-generated output.
2. **The client has a strict data policy.** Client data (PII, financial records, medical, legal, government) cannot be sent to external AI services. Some clients restrict AI use to fully on-premise / EPAM-internal tools only.
3. **The industry is high-risk regulated.** EU AI Act high-risk classification, GDPR Article 22 territory, HIPAA, PCI-DSS, banking compliance — all impose tight controls.
4. **The client is "AI-skeptical."** Some clients explicitly require no AI in delivery, sometimes due to past bad experience, IP concerns, or internal politics.

If none of these apply, you are not in Constrained Mode — use the standard [first-week-on-ai-project.md](first-week-on-ai-project.md).

---

## Three Constraint Scenarios

The Constrained Mode is not one shape. Identify which scenario applies to your engagement:

### Scenario A — Classic Product (no AI in scope)

The client's product has no AI features. The team is building standard software or UX. AI is optional in *your* delivery process.

**Permitted internally (designer's own workflow):**
- AI design tools (Figma AI, Midjourney, Adobe Firefly) for ideation, mood boards, concept exploration, non-client-facing assets
- AI prompt engineering for content drafting, synthesis, summarization (your notes only — not client deliverables)
- Machine-readable specs (4-1) for any dev team partner that uses AI coding tools (Cursor / Copilot / Claude Code)
- CodeMie for internal research, project onboarding, BA support
- AI heuristic evaluation in your own design review process

**Forbidden:**
- Pitching AI features to the client unless explicitly invited
- Using client data inside external AI services without explicit clearance
- Presenting AI-generated assets without disclosure if the client asked for human craft

**Active sub-skills:** 2-1 (AI Design Tools Mastery), 3-1 (AI Prompt Engineering), 4-1 (Machine-Readable Specs — if dev partner is AI-enabled), 8-3 (AI UX Heuristic Evaluation — for internal QA only). Skill 1 (literacy + risk) remains universally relevant.

### Scenario B — Strict Data Policy (regulated industry, PII restrictions)

The client has formal data handling policy that restricts what can be sent to external AI services. Often banking, healthcare, government, defense.

**Permitted internally:**
- CodeMie (EPAM-hosted, EPAM's internal compliance posture) — for research summaries, BA assistant work, project onboarding, Jira / Confluence integration. Designed for enterprise data handling.
- Figma AI on **non-client-data** content (mood boards, generic concepts, placeholder content). Never on screens containing real client data, PII, or confidential business logic.
- Midjourney / Firefly for **generic** visual exploration. Never for client-data-driven imagery.
- Prompt engineering using **anonymized** or **synthetic** examples. Never paste real PII into a prompt.

**Forbidden:**
- Uploading screens containing client data / PII / confidential information to Figma AI, Midjourney, Adobe Firefly, or any external AI service
- Using public LLM web interfaces (ChatGPT, Claude web) with client data
- Any AI tool that doesn't have a documented data-handling policy aligned with the client's restrictions

**Active sub-skills:** Skill 1 (literacy + risk + regulatory) — critical here. 2-1 with strict input hygiene. 3-1 with anonymization discipline. CodeMie as the primary safe AI surface.

### Scenario C — AI-Skeptical Client (explicit "no AI" policy)

The client has explicitly said "no AI in delivery." Past bad experience, IP concerns, internal politics. Honor the constraint completely.

**Permitted internally:**
- Skill 1 (literacy + risk) — applies to *any* designer regardless of project. You stay literate.
- Machine-readable spec format (4-1) — even without AI on the dev side, structured specs are a quality discipline. Don't call it "AI-ready" externally; call it "structured handoff."
- Internal-only AI use **outside the client engagement** for your own learning, research summaries that you read but don't share, etc.

**Forbidden:**
- Any AI use that touches client deliverables, even indirectly
- Suggesting AI to the client team unless they explicitly open the conversation
- Mentioning EPAM's AI competencies in a way that suggests we'll deploy them on this engagement

**Active sub-skills:** Skill 1 only is active. Other AI sub-skills stay in your competency portfolio but aren't activated on this engagement.

---

## Working in Constrained Mode — Day-to-Day

### What you tell the client team

For Scenarios A and B, frame your AI-augmented workflow as **delivery efficiency**, not as "AI capability."

- "We use structured spec formats so handoff to your dev team is faster and less ambiguous."
- "We use AI in our internal mood board and concept generation to give you more options early."
- "Our research synthesis uses CodeMie internally for speed; everything is anonymized before processing."

For Scenario C, don't bring it up at all. The constraint is the constraint.

### What you can present as proof of value

Even in Scenario C, your AI-augmented practice produces *non-AI artifacts* — sharper specs, broader concept exploration, faster turnaround. Present those outcomes, not the tools that produced them.

### What you can't present

- AI-generated assets without clear disclosure (against AI-Ready Skill 6-1 — always disclose AI involvement when delivering to a client, even in Constrained Mode)
- Client data processed through external AI as a "value-add" — this is a policy violation in Scenarios B and C
- AI capability you're not staffed to deliver — Tier 2 territory must be honestly flagged

---

## How Constrained Mode Affects Performance Review

Don't penalize a Practitioner who spent the year on a Scenario A or B project. They couldn't activate Skill 5 (Conversational), Skill 6 (Trustworthy AI at user-facing depth), Skill 7 (Feedback Signal), or Skill 8 (AI Experience Evaluation in product) because no AI was in the product.

**Adjusted performance signals for Constrained Mode Practitioners:**

- Did the designer maintain AI-Ready compliance in their own workflow (Skill 1)?
- Did they use AI design tools effectively for ideation, exploration, internal review?
- Did they produce machine-readable specs even without AI on the dev side, as a quality discipline?
- Did they cross-project mentor AI-Ready designers, contribute to internal Practitioner peer reviews, or take on internal AI design work?

If yes → Practitioner status maintained. If they want to demonstrate Practitioner skills that require AI-in-product (Skill 5, 7, 8 at Applied), they'll need to rotate to a project where AI is in scope — this is normal and expected for the Practitioner growth track.

---

## Constrained Mode and AI-Ready Compliance

AI-Ready compliance is **independent of the project's AI footprint.** Even on a Scenario C engagement, every designer is expected to maintain AI-Ready theory and risk competence — they may be staffed on an AI-touched engagement next quarter.

The [annual self-assessment](../03_Learning_Materials/ai-ready-self-assessment.md) runs the same way for Constrained Mode designers. The "Evidence" they show may be from internal practice, learning artifacts, or prior projects — not from the current engagement.

---

## Selling Constrained Mode to the Engagement

### To the client

"We respect your data / regulatory / AI policy completely. EPAM has a structured AI-Ready baseline for every designer — meaning they understand AI risks, disclosure obligations, and tooling — but our engagement here is fully [AI-free / data-compliant / AI-in-process-only], as agreed. The AI competency you're paying for is **risk awareness and quality discipline**, not feature delivery."

### To your team (BA, dev, PM)

"This is a [Scenario A / B / C] engagement. AI in our internal process is permitted up to [the boundary]. AI in the product is [out of scope / restricted to internal services / completely off the table]. Here is what we do and don't do."

### To Resource Management

"This designer is delivering on a Constrained Mode project. Their Practitioner skills are maintained via [internal mentoring / cross-project peer reviews / paired work on a non-engagement AI project]. Performance review uses Constrained Mode adjusted signals."

---

## Three Sub-Skills to Lean On in Constrained Mode

Across all scenarios, three AI sub-skills produce value silently without violating constraints:

1. **[6-2 AI Risk & Compliance Audit](../../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md)** — bring this discipline to every design review, even non-AI work. Identifying risk patterns is universal craft.
2. **[2-1 AI-Generated Assets](../../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md)** — internally accelerate asset generation (mood-board imagery, concept illustrations, dummy data). Output goes through normal human review before client delivery.
3. **[4-1 Agent-Ready Handoff](../../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md)** — even without AI on the dev side, structured machine-readable specs improve handoff quality and reduce ambiguity. Rebrand internally as "structured handoff" if needed.

If the engagement allows it, **[3-1 AI Prompt Engineering](../../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md)** is a fourth quiet-value sub-skill — used for personal research, synthesis, internal note-taking, even when client work doesn't touch AI.

---

## What NOT to Do in Constrained Mode

- **Don't smuggle AI into client deliverables.** If the client says no AI, that includes AI-generated copy in their final product, AI-generated assets shipped to production, AI synthesis presented as human research. Honest tracking of what was AI-assisted vs. human-only.
- **Don't violate data policy with "low-risk" examples.** "I'll just paste this user story into ChatGPT to clean it up" — that's a violation in Scenario B and C. Use CodeMie or anonymize first.
- **Don't over-pitch AI to a skeptical client.** If they've said no, the strongest sales move is to deliver excellent classic work and let them open the conversation when they're ready.
- **Don't stop maintaining AI-Ready competency.** Constrained Mode projects don't pause your AI growth. Self-assessment, learning, internal practice continue.

---

## Related Documents

- [first-week-on-ai-project.md](first-week-on-ai-project.md) — for AI-active engagements
- [ai-toolset-by-designer-profile.md](ai-toolset-by-designer-profile.md) — toolset reference (with CodeMie as the safe AI surface)
- [ai-ready-self-assessment.md](../03_Learning_Materials/ai-ready-self-assessment.md) — compliance applies regardless of project AI footprint
- [internal-selling-kit/](../05_Sales/Internal_Selling_Kit/) — framing AI value to BA / dev / PM
- [glossary.md § Regulatory References](../glossary.md#regulatory-references-one-liners) — EU AI Act, GDPR, FTC quick reference
