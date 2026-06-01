# Internal Objection Map — Selling AI Design to the Engagement Team

> Common objections from BA / dev / PM / QA when a designer proposes an AI-augmented approach. Each objection has a short response anchored to a concrete artifact or skill. Use these as starting points; adapt to the room.

---

## From the Project Manager (PM)

### "AI is risky. What if the model hallucinates and the client sees it?"

**Response:** Hallucination is a known failure mode, and we design for it explicitly. We do (a) algorithmic risk mapping in week 1 [Skill 1-2], (b) UX disclosure of AI involvement at every output point [Skill 1-3], (c) edge case testing before release [Skill 8-2], and (d) explicit feedback loops for users to flag wrong output [Skill 7-1]. We're not pretending the risk doesn't exist; we're designing the system to handle it.

### "How do we estimate AI work? Token cost? Sprint capacity?"

**Response:** Token cost is part of the Day 1 discovery probe — see [ai-project-discovery-questions.md § Block 4](../../04_Playbooks/ai-project-discovery-questions.md). For sprint capacity: AI feature design adds roughly +20-30% to traditional design effort in the first sprint (because of risk mapping and disclosure work), then stabilizes. We use [first-week playbook](../../04_Playbooks/first-week-on-ai-project.md) for the Day 1–5 sequence so the team isn't guessing.

### "We've never delivered AI before. Are we sure our team can do it?"

**Response:** We don't need a new team. Our Practitioner-track designer handles the AI feature scope; the rest are AI-Ready (mandatory baseline for every EPAM designer in 2026). See [ai-profiles.md](../../02_Profiles/ai-augmented-designer-profiles.md) for the profile structure. If we don't have a Practitioner on staff for this engagement, that's a staffing call I'll make explicit; it's not a hidden gap.

### "Can we just skip the AI features and ship classic UX?"

**Response:** If the client agreed to AI in the contract, no. If it's optional and the team isn't confident, we can scope down — but explicitly, in writing, with the client. We don't quietly drop AI scope; we negotiate it. Use [playbook-for-classic-and-regulated-projects.md](../../04_Playbooks/playbook-for-classic-and-regulated-projects.md) if the project ends up de-scoped to classic.

---

## From the Business Analyst (BA)

### "AI requirements are vague — 'the AI should be helpful.' How do I write acceptance criteria?"

**Response:** AI acceptance criteria look different from classic ones. We anchor on (a) behavior boundaries ("the AI must refuse off-topic requests with [pattern]"), (b) confidence thresholds ("output below 70% confidence triggers fallback UI"), (c) edge case coverage ("for these 10 inputs, output must be …"), and (d) disclosure compliance ("every AI-generated output must show [label]"). I can pair with you on the first 2-3 stories to set the pattern — anchor: [4-2 AI User Stories & Acceptance Criteria](../../../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md).

### "What if requirements change because the model behaves unexpectedly?"

**Response:** Expected. AI behavior is probabilistic, not deterministic. We build in **review cycles** — heuristic evaluation after each sprint, edge case testing before launch. Requirements may shift; we handle that through normal change control, not panic. The first sprint defines the baseline; iterations refine.

### "Do I need to learn AI to write these stories?"

**Response:** No, you need the **AI vocabulary** — see [glossary.md](../../glossary.md), a one-pager. After that, you and I co-write the first few stories. After 2-3, you'll have the pattern. EPAM's CodeMie has BA assistants that can help draft AI-aware user stories — see [ai-toolset-by-designer-profile.md](../../04_Playbooks/ai-toolset-by-designer-profile.md).

---

## From the Developer / Engineering Lead

### "Designers don't write code. Why are you giving me a `SPEC.md`?"

**Response:** Because your team uses Cursor / Copilot / Claude Code, and those tools work better with structured input. A `SPEC.md` is a machine-readable design spec — same content as a Figma redline, but in a format your AI coding agent can parse. Less ambiguity, fewer "what did the designer mean" cycles. Anchor: [4-1 Agent-Ready Handoff](../../../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md). If your team isn't using AI coding tools, the SPEC.md is still valuable as structured handoff — but the urgency is lower.

### "I don't want to read 3 markdown files per component. Just give me Figma."

**Response:** Reasonable. The SPEC.md doesn't replace Figma; it adds machine-readable structure on top. Component-level specs only for components with non-trivial AI behavior (conditional logic, confidence states, error handling). Static UI keeps standard Figma handoff.

### "Confidence states / streaming / refusal — these add a lot of states to build."

**Response:** They do. They're not optional for AI features — they're the difference between a usable AI product and one that confuses or misleads users. We design them once in a shared component pattern; you build them once, reuse them across the project. The alternative — skipping them — produces a brittle product that fails first usability review. See [5-1 Conversational Happy-Path Design](../../../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md), [5-2 Conversational Sad-Path Design](../../../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md).

### "Can we use AI to generate the UI itself? Skip the design step?"

**Response:** Not for production. AI-generated UI is useful for behavioral prototypes [Skill 2-4 AI Behavioral Prototyping] — concept exploration, fast iteration. Production UI needs design judgment for brand fit, accessibility, design system compliance, and the AI-specific patterns above. We use AI to accelerate the design process, not skip it. See [ai-toolset-by-profile.md § Optionality Principle](../../04_Playbooks/ai-toolset-by-designer-profile.md#optionality-principle).

---

## From QA

### "How do I test something that gives different output each time?"

**Response:** AI testing isn't unit-test pass/fail. We test (a) **boundary behavior** — model refuses off-topic correctly, (b) **edge cases** — out-of-distribution inputs produce safe fallback, (c) **bias / fairness** — outputs are equitable across user groups, (d) **disclosure compliance** — UI always discloses AI involvement correctly. Anchor: [8-1 AI UX Evaluation Methods](../../../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md), [8-3 AI Red-Teaming & Edge Case Analysis](../../../_ready_to_levelup/sub-skills/8-3-ai-edge-case-error-analysis.md). Practitioner designer can pair with you to set up the test plan.

### "What about regression testing? Did this AI feature work last sprint?"

**Response:** Yes — and we track **Edit Distance** [Skill 2-7] as a proxy. If devs are correcting AI-generated output more this sprint than last, something drifted. The metric isn't perfect but it's leading-indicator. Track over time.

---

## From Account Leadership / Stakeholders

### "Our competitor said they have an AI Strategist. Do we?"

**Response:** EPAM has a **Team Lead Designer** profile that covers AI service blueprinting and business value identification — see [ai-profiles.md § Team Lead Designer](../../02_Profiles/ai-augmented-designer-profiles.md#3-team-lead-designer). A dedicated AI Strategy Consultant role exists as a Future Roadmap profile but isn't active in 2026. For C-level transformation work, we partner with adjacent EPAM strategy practices.

### "How is our AI design different from [BCG / IDEO / Accenture]?"

**Response:** We anchor on **same-job continuity** — designers don't learn a new profession; classic UX skills evolve. Our [alignment table](../../03_Learning_Materials/ai-skills-alignment-with-levelup-skill-matrix.md) shows 16 explicit pairs of classic skills that map to AI counterparts. That's a different narrative from "AI Designers are unicorns." It scales better and produces less reskilling debt.

### "How many AI-Ready / Practitioner designers do we have?"

**Response:** AI-Ready is the baseline for every EPAM designer in 2026 — that's the company commitment, not a recruiting filter. Practitioner is a selective track — see hr-level-to-ai-profile.md for the per-grade mapping. Specific numbers per account are available via [Resource Management].

---

## When None of These Apply

If you encounter an objection not on this list, the underlying pattern is usually one of:

- **"Risk you haven't named"** → run risk mapping with the team [Skill 1-2]; the act of mapping it usually surfaces the concern.
- **"Effort you haven't priced"** → bring the first-week playbook + sprint estimates; concrete numbers move the conversation.
- **"Trust you haven't earned"** → bring an artifact. A SPEC.md, a behavioral prototype, an audit checklist. Concrete artifacts win abstract debates.

Update this map after every project — patterns repeat across engagements.

---

## Related Documents

- [internal-mini-script.md](internal-mini-script.md) — proactive framing for Sprint 1 kickoff
- [first-week-on-ai-project.md](../../04_Playbooks/first-week-on-ai-project.md) — Day 1–5 playbook this kit supports
- [ai-project-discovery-questions.md](../../04_Playbooks/ai-project-discovery-questions.md) — for the first kickoff conversation
- [ai-skills-alignment-with-levelup-skill-matrix.md](../../03_Learning_Materials/ai-skills-alignment-with-levelup-skill-matrix.md) — same-job evidence
- [glossary.md](../../glossary.md) — terminology
