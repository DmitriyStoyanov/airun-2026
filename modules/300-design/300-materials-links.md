## 2 — Materials and Links

Three EPAM repositories anchor everything referenced in this module. Bookmark all three before starting Practice.

### Required Materials

- **[Design Outcome Templates](https://git.epam.com/epmc-uxd/ai_design_skills/-/tree/publish/_documents/06_Design_Outcome_Templates?ref_type=heads)** — canonical templates for every artifact produced in design delivery (SPEC.md, AC, persona cards, audit checklists, handoff packs). Pull these into your engagement instead of inventing format from scratch.
- **EPAM platform anchors** — the delivery surfaces the katas assume you can reach:
  - [CodeMie](https://codemie.lab.epam.com/) — EPAM's agent-based dev environment (e.g. **CodeMie Claude**).
  - [DIAL](https://chat.lab.epam.com/) — multi-LLM platform; Claude / GPT / proprietary models from one interface.
  - [LEAP](https://leap.epam.com/) — AI/Run framework portal; SDLC tooling + methodology hub.
  - [EPAM Prompts Library](https://prompt.lab.epam.com/explore-prompts) — reusable prompts approved for EPAM use.

### Internal Knowledge

- **[AI Design Skill Matrix](https://git.epam.com/epmc-uxd/ai_design_skills/-/tree/publish/_ready_to_levelup?ref_type=heads)** — the full 9-skill / 45-sub-skill matrix with Novice → Intermediate → Advanced → Expert cards. Every sub-skill linked in [1.2 Deep Theory](300-deep-theory.md) has its full card here. Go here when you want to push past the L3 floor this module gives you.
- **[Design Playbooks](https://git.epam.com/epmc-uxd/ai_design_skills/-/tree/publish/_documents/04_Playbooks?ref_type=heads)** — operational guides for project delivery (first week on an AI project, AI toolset by designer profile, classic / regulated project playbook, AI project discovery questions, requirements-to-artifacts mapping). Read the one that matches your next engagement's shape.

### External References (Optional)

Tools the katas exercise. EPAM teams confirm allow-list status against the internal data-class matrix before pasting non-public material; external learners pick whichever vendor they can access.

| Capability | Tools | Used in |
|---|---|---|
| Journey mapping (diagram-as-code) | Mermaid · Whimsical · draw.io | K 3.W.2 |
| Vision heuristic review | Claude (vision) · ChatGPT (vision) | K 3.W.2 |
| Workshop / HMW / synthesis | CodeMie Claude · [DIAL](https://chat.lab.epam.com/) · Claude · ChatGPT · Google Sheets / Excel | K 3.W.3–4 |
| Lo-fi prototype (vibe-coding) | [v0](https://v0.dev) · [Lovable](https://lovable.dev) · Claude Artifacts · pen + paper | K 3.W.6 |
| Trust artifacts / error states | Figma (free) · Excalidraw · v0 | K 3.D.2 / K 3.D.4 |
| UI concept generation | [Figma Make](https://www.figma.com/make/) · Lovable · v0 · Builder.io | Deep craft |
| Visual asset generation | Figma AI · Adobe Firefly · Midjourney · DALL·E | Deep craft |
| Agent-driven design (Day 2) | Claude Code · CodeMie Claude · Cursor (via Figma MCP + Code Connect) | Deep / 4-3 |

### Methodology & primary sources

Read these directly — they are the canonical sources behind the patterns this module teaches:

- [NN/G — Promptframes](https://www.nngroup.com/articles/promptframes/) — NN/G's term for a *wireframe with per-element prompts attached*: the Day 1 / Day 2 technique for directing generation per UI block. Name-collision warning — this is **not** the same as this module's **Promptframe** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#promptframe`), which is a structured prompt (Role / Context / Style / Scope / Constraints). NN/G's is a wireframe annotation; the course's is a reusable prompt artifact. Reach for NN/G's technique when directing per-block UI generation; reach for the course Promptframe for any prompt you commit to the team library.
- [NN/G — Synthetic Users](https://www.nngroup.com/articles/synthetic-users/) — the canonical framing for synthetic-persona use and its limits.
- [NN/G — 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) — the baseline set you load into an AI-assisted heuristic review.
- [Microsoft HAX Toolkit](https://www.microsoft.com/en-us/haxtoolkit/) — Microsoft Research's Human-AI Interaction guidelines (the 18 Amershi et al. guidelines) + design library; pair these with Nielsen's 10 when evaluating an AI feature.
- [Shape of AI](https://www.shapeof.ai/) — an AI-UX pattern library for confidence, refusal, attribution, and feedback — maps directly to the six AI-AC layers and the trust surface.
- [Model Context Protocol (MCP) — docs](https://modelcontextprotocol.io/) — the open protocol that lets an AI agent read your live Figma file, repo, and Storybook (the Day 2 loop).
- [Anthropic — Claude Code docs](https://docs.claude.com/en/docs/claude-code/overview) — the CLI agent that consumes the handoff pack.

### EPAM templates & playbooks to pull in

Reuse these EPAM artefacts (in the Design Outcome Templates and Design Playbooks repos linked above) instead of inventing format from scratch:

- **Templates:** AI-specific Acceptance Criteria (10 sections incl. confidence bands + refusal triggers), SPEC.md for an AI feature (14 sections), machine-readable state-diagram, synthetic-persona card (with a bias-risk profile + coverage matrix — ≥ 3 personas per feature), prompt-library structure, and the edit-distance tracker.
- **Playbooks:** AI Project Discovery Questions (AI footprint · data / compliance · confidence-fallback-oversight · tooling / maturity / cost), the first-week-on-an-AI-project checklist (Day-1 brief · team→skill matrix · tool readiness · AI baseline · Sprint-1 plan · a "We Will / We Won't" list), and the classic / regulated-project playbook (the constrained-mode scenarios).
- **Edit Distance** as a post-launch AI-quality signal: bands of 0 % (used as-is) · 1–15 % (healthy) · 16–40 % (acceptable) · 41–70 % (warning — tune the prompt) · > 70 % (critical — the AI is low-value); investigate any shift > 5 pp sprint-on-sprint.
- **Prompt-library governance:** one folder per use case; patch / minor / major versioning; two owners (content + integration) before a prompt goes Active; a quarterly review cadence; ≥ 3 test cases per Active prompt.

### Reference Cases and task menu

Use a real AI feature from your current project first — it's the highest-signal practice. Otherwise run the whole module on **Reference Cases** — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md`) (omnichannel commerce; design-rich, customer-facing, multi-region), which also keeps your carry-forward chain intact with Product Management & BA (the spec package) and Engineering (which expects your prototype). **Case B** (Kepler migration) works but is internal/compliance-heavy and thinner on journeys; **Case C** is Data-module only. **Pick one feature and stay on it across all eight Wide katas + the Deep series.**

**Case A — Meridian design task menu** (pick one feature; the series anchor is the first):

1. **Cross-channel availability / click-&-collect assistant** *(series anchor)* — redesign the journey where online stock doesn't match the shelf (~7% pickup cancellations), and design the AI trust surface that estimates real availability without over-promising.
2. **Unified loyalty enrolment** — redesign the journey that merges a shopper's 3–4 fragmented regional loyalty accounts into one, with points reconciliation.
3. **Web↔in-store identity link** — design the flow that lets a web account be recognised at the POS (today staff retype emails), as a service blueprint + journey.
4. **Cross-channel returns & exchange** — redesign returning an online order to any store, across 22 countries' rules.
5. **Peak-season graceful degradation** — design the UX for when the app is overloaded (the Black Friday 2024 EU outage), an error-states-first brief.
6. **AI next-best-offer surface (Phase 3)** — design the trust/transparency surface for personalised recommendations (Deep-leaning; pairs with the trust katas).

For features 1 and 6, the AI sits *in the product*, so they exercise the full feasibility → AI-AC → trust/HITL arc. Features 2–5 are journey-redesign-led; add an AI sub-capability if you want the AI-AC and Deep katas to bite.
