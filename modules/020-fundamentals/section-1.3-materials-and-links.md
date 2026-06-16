# Section 1.3 — Materials & Links

This section collects all external and internal references used in Theory: Wide (Section 0.2). Organized by block and by type of use: required reading, pre-reading, and go deeper.

**Legend:**
- 📌 **Required** — referenced directly in the course content
- 📖 **Pre-reading** — recommended before the relevant block
- 🔎 **Go deeper** — optional, for participants who want more detail

---

## Internal EPAM Resources

| # | Resource | URL | Used in | Type |
|---|----------|-----|---------|------|
| 1 | I-1 EPAM AI Maturity Program Framework | [link](https://leap.epam.com/sp/ai-maturity-program/framework) | Block 1, Block 3 | 📌 Required |
| 2 | I-2 EPAM AI Maturity Model — Official Video Walkthrough (L1/L2/L3) | [link](https://videoportal.epam.com/video/2JwQzQla) | Block 3 | 📌 Required |
| 3 | I-3 EPAM MCP Hub (EPAM Digital Platform / MCP gateway) | [link](https://mcp.lab.epam.com/) | Block 2, Block 6 | 🔎 Go deeper |
| 4 | I-4 EPAM CodeMie (coding assistant platform) | [link](https://codemie.lab.epam.com/) | Block 0, Block 2 | 🔎 Go deeper |
| 5 | I-5 EPAM ELITEA (AI agent platform) | [link](https://next.elitea.ai/) | Block 0, Block 2 | 🔎 Go deeper |
| 6 | I-6 EPAM DIAL (multi-model chat platform) | [link](https://chat.lab.epam.com/) | Block 0, Block 2 | 🔎 Go deeper |
| 7 | I-7 SDLC Factory bundle (*CodeMie — AI Native Delivery*, owner: AI Run) — reference implementation of the AI Factory | [link](https://leap.epam.com/ai-bundles/sdlc-factory) | Block 2 | 📌 Required |
| 8 | I-8 SDLC Factory components repository (codemie-public-skills) | [link](https://gitbud.epam.com/epm-cdme/codemie-public-skills) | Block 2 | 🔎 Go deeper |

---

## External Resources — by Block

### Block 1 — AI-Native vs AI-Assisted. Software 3.0. L3 as an Operating Model

**E-1 — Andrej Karpathy, "Software Is Changing (Again)"** Y Combinator talk, June 17, 2025

The primary source for the Software 1.0 / 2.0 / 3.0 framework used in Block 1. Karpathy describes LLMs as a new programming paradigm and introduces the concept of natural language as a programming language.

- 📌 **Required** — referenced directly in Block 1.1
- ▶️ [YouTube](https://www.youtube.com/watch?v=LCEmiRjPEtQ)
- ⏱ ~40 minutes

---

**E-2 — Hugging Face Blog: "What's Software 3.0? (Spoiler: You're Already Using It)"** Florent Daudens, June 19, 2025

A concise written summary of Karpathy's YC talk. Covers Software 1.0/2.0/3.0, the "partial autonomy" framing, and the generation-verification loop. Useful if you prefer reading over watching.

- 📖 **Pre-reading** — Block 1, section 1.1
- 🔗 https://huggingface.co/blog/fdaudens/karpathy-software-3
- ⏱ ~5 minutes

---

**E-3 — Andrej Karpathy, "LLM Wiki" (gist)**

The concept of an agent-maintained, compounding markdown knowledge base — distinct from RAG because new sources are read and integrated by the LLM, not merely indexed. Useful for understanding how prompts and context behave as software artefacts that accumulate value over time.

- 🔎 **Go deeper** — Block 1, section 1.1
- 🔗 https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- ⏱ ~5 minutes

---

### Block 2 — AI Factory. Key SDLC Stages. Artefacts as the Unit of Delivery

**E-4 — DeepLearning.AI: "Generative AI for Software Development"** Instructor: Laurence Moroney (former AI Lead at Google)
Professional Certificate — Beginner level, ~32 hours

Covers AI-assisted coding, testing, documentation, and dependency management across the full development lifecycle. Directly relevant to understanding how AI applies at each SDLC stage in the AI Factory model. Available free to audit (no certificate). Certificate requires DeepLearning.AI Pro ($25/mo).

- 📖 **Pre-reading** — Block 2 (AI across SDLC stages)
- 🔗 https://www.deeplearning.ai/courses/generative-ai-for-software-development/
- Also on [Coursera](https://www.coursera.org/professional-certificates/generative-ai-for-software-development)
- ⏱ Full certificate: ~32 hours. Audit relevant modules: 3–5 hours

---

**E-11 — Anthropic: "Prompt caching"** Official API documentation

The primary source for the cache-read economics referenced in Block 2.4 (spec spend vs run spend) and Block 6 (Term 9). Documents cache write/read pricing (1.25× / 0.10× for the 5-minute TTL), the 1,024 / 4,096-token minimums, breakpoint placement rules, and the byte-exact prefix invariant. Read this before designing any agent workflow that reuses context.

- 📌 **Required** — referenced directly in Block 2.4 and Block 6 (Term 9)
- 🔗 https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching
- ⏱ ~15 minutes

---

**E-12 — Anthropic Engineering: "How we built our multi-agent research system"** Anthropic, June 13, 2025

The primary source for the multi-agent token-multiplier referenced in Block 2.4 and Block 6 (Term 10): *"agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats."* Also covers the economic-viability test: multi-agent only pays back when task value justifies the multiplier.

- 📌 **Required** — referenced directly in Block 2.4 and Block 6 (Term 10)
- 🔗 https://www.anthropic.com/engineering/multi-agent-research-system
- ⏱ ~20 minutes

---

**E-13 — Anthropic: "Manage costs effectively (Claude Code)"** Official documentation

The primary source for the $13/day/dev baseline and the 90%-below-$30/day distribution referenced in Block 2.4 and Block 3 (Dimension 1 sub-table). Also documents the ≤200-line `CLAUDE.md` guidance and the role of Skills in keeping the system prompt small.

- 📌 **Required** — referenced directly in Block 2.4 and Block 3 (Dimension 1)
- 🔗 https://code.claude.com/docs/en/costs
- ⏱ ~10 minutes

---

**E-14 — Anthropic Engineering: "Effective context engineering for AI agents"** Anthropic, September 29, 2025

Deep dive on the "context as finite resource" framing used in Block 2.5 (Context engineering). Covers just-in-time retrieval, structured note-taking, and sub-agent context isolation. The most comprehensive primary source on how to keep cached prefixes stable and tool outputs small — the practical foundation for the L3 signals in Block 3.

- 📖 **Pre-reading** — Block 2.5, Block 6 (Term 3 — Context Window)
- 🔗 https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- ⏱ ~20 minutes

---

### Block 3 — AI Maturity Matrix

**E-5 — GitHub: "AI Maturity Model for Software Engineering Teams"** Gigacore, open source

A practical community-built framework to assess and guide how engineering teams adopt AI across tooling, practices, and governance. Useful as an external reference point alongside the EPAM AI Maturity Matrix.

- 🔎 **Go deeper** — Block 3 (external validation of maturity dimensions)
- 🔗 https://github.com/Gigacore/AI-Maturity-Model
- ⏱ ~15 minutes

---

### Block 5 — Anti-Patterns That Block Progression

**E-15 — GitHub: Spec Kit (spec-driven development toolkit)** GitHub, open source

The primary source for the spec-driven workflow recommended as the fix for AP-6 (Babysitting the Agent). Implements `specify` → `plan` → `tasks` → `analyze` → `implement` as slash commands, with a `constitution.md` for non-negotiable principles and committed `.specify/` templates. The lowest-friction way to convert a long interactive session into a non-interactive, spec-driven run.

- 🔎 **Go deeper** — Block 5 (AP-6 fix)
- 🔗 https://github.com/github/spec-kit
- ⏱ ~30 minutes to read the README and run the tutorial

---

**E-16 — agents.md (open format specification)** Community standard

The cross-vendor format for committed agent specs referenced in Block 3 (Dimension 1 sub-table) and Block 5 (AP-6 / AP-7 fix). Adopted by GitHub Copilot, Cursor, Codex, and others. A working `AGENTS.md` is the single clearest L3 signal in a repository.

- 🔎 **Go deeper** — Block 3, Block 5
- 🔗 https://agents.md/
- ⏱ ~10 minutes

---

### Block 6 — Shared Vocabulary: 10 Terms

**E-6 — Anthropic Engineering: "Building Effective Agents"** Anthropic, December 19, 2024

The primary source for the definitions of **agent**, **sub-agent**, **evaluator**, and **orchestration** used in Block 6. Written by Anthropic's engineering team based on working with dozens of production agent deployments. Covers workflows vs. agents, agentic design patterns, and practical guidance on when (and when not) to use agents.

- 📌 **Required** — referenced directly in Block 6 (Terms 1, 2, 4, 6)
- 🔗 https://www.anthropic.com/engineering/building-effective-agents
- ⏱ ~20 minutes

---

**E-7 — Wikipedia: "Retrieval-Augmented Generation"**

Clear, sourced definition of RAG used in Block 6 (Term 5). Covers the mechanism, use cases, and limitations.

- 📌 **Required** — referenced directly in Block 6 (Term 5)
- 🔗 https://en.wikipedia.org/wiki/Retrieval-augmented_generation
- ⏱ ~5 minutes

---

**E-8 — AWS: "What is Retrieval-Augmented Generation (RAG)?"**

Practical explanation of RAG with enterprise use cases. Complements the Wikipedia definition with concrete implementation context.

- 📌 **Required** — referenced directly in Block 6 (Term 5)
- 🔗 https://aws.amazon.com/what-is/retrieval-augmented-generation/
- ⏱ ~5 minutes

---

**E-9 — Anthropic Academy: "AI Fluency: Framework & Foundations"** Instructors: Prof. Joseph Feller (University College Cork), Prof. Rick Dakan (Ringling College) Free course with certificate

Covers practical skills for effective, efficient, ethical, and safe AI interaction. Introduces the 4D Framework (Delegation, Description, Discernment, Diligence). Relevant to Block 6 vocabulary and to the broader AI-Native mindset introduced in Block 1. Free to register and complete. Certificate of completion available.

- 📖 **Pre-reading** — Block 1 and Block 6
- 🔗 https://anthropic.skilljar.com/ai-fluency-framework-foundations
- ⏱ ~3–4 hours

---

**E-10 — DeepLearning.AI: "Agentic AI"** Instructor: Andrew Ng Intermediate level, ~7 hours 45 minutes

Covers the four core agentic design patterns: reflection, tool use, planning, and multi-agent workflows. Directly relevant to Block 6 vocabulary (agent, sub-agent, orchestration, evaluator) and to understanding how agents operate in the AI Factory. Free to audit (videos only). Certificate and graded assignments require DeepLearning.AI Pro ($25/mo).

- 📖 **Pre-reading** — Block 6 (Terms 1, 2, 4, 6)
- 🔗 https://www.deeplearning.ai/courses/agentic-ai/
- ⏱ Full course: ~7h 45min. Audit Modules 1 and 5 for vocabulary context: ~1 hour

---

**E-17 — OpenAI: "Prompt Caching in the API"** OpenAI, official announcement

Cross-vendor reference for Block 6 (Term 9 — Prompt Caching). Documents the 50% input discount on cached prompts ≥1,024 tokens, the 128-token cache-prefix increment, and the 5–10 minute idle TTL. Use alongside E-11 for a vendor-neutral view of caching mechanics.

- 🔎 **Go deeper** — Block 6 (Term 9)
- 🔗 https://openai.com/index/api-prompt-caching/
- ⏱ ~5 minutes

---

## Summary Table — All Materials

| # | ID | Title | Source | Block | Type | Free? | Time |
|---|----|-------|--------|-------|------|-------|------|
| 1 | I-1 | EPAM AI Maturity Program Framework | EPAM LEAP | 1, 3 | 📌 Required | Internal | — |
| 2 | I-2 | EPAM AI Maturity Model — Video Walkthrough | EPAM Video Portal | 3 | 📌 Required | Internal | ~5 min |
| 3 | I-3 | EPAM MCP Hub (Digital Platform / MCP gateway) | EPAM | 2, 6 | 🔎 Go deeper | Internal | — |
| 4 | I-4 | EPAM CodeMie (coding assistant) | EPAM | 0, 2 | 🔎 Go deeper | Internal | — |
| 5 | I-5 | EPAM ELITEA (AI agent platform) | EPAM | 0, 2 | 🔎 Go deeper | Internal | — |
| 6 | I-6 | EPAM DIAL (multi-model chat) | EPAM | 0, 2 | 🔎 Go deeper | Internal | — |
| 7 | I-7 | SDLC Factory bundle (CodeMie — AI Native Delivery) | EPAM LEAP / AI Run | 2 | 📌 Required | Internal | — |
| 8 | I-8 | SDLC Factory components repo (codemie-public-skills) | EPAM GitBud | 2 | 🔎 Go deeper | Internal | — |
| 9 | E-1 | "Software Is Changing (Again)" — Karpathy YC talk | YouTube | 1 | 📌 Required | ✅ Yes | ~40 min |
| 10 | E-2 | "What's Software 3.0?" — HuggingFace blog | Hugging Face | 1 | 📖 Pre-reading | ✅ Yes | ~5 min |
| 11 | E-3 | "LLM Wiki" — Karpathy gist | GitHub Gist | 1 | 🔎 Go deeper | ✅ Yes | ~5 min |
| 12 | E-4 | Generative AI for Software Development | DeepLearning.AI | 2 | 📖 Pre-reading | ✅ Audit | ~32 hrs |
| 13 | E-5 | AI Maturity Model for Software Engineering Teams | GitHub | 3 | 🔎 Go deeper | ✅ Yes | ~15 min |
| 14 | E-6 | "Building Effective Agents" | Anthropic Engineering | 6 | 📌 Required | ✅ Yes | ~20 min |
| 15 | E-7 | Retrieval-Augmented Generation | Wikipedia | 6 | 📌 Required | ✅ Yes | ~5 min |
| 16 | E-8 | What is RAG? | AWS | 6 | 📌 Required | ✅ Yes | ~5 min |
| 17 | E-9 | AI Fluency: Framework & Foundations | Anthropic Academy | 1, 6 | 📖 Pre-reading | ✅ Yes | ~3–4 hrs |
| 18 | E-10 | Agentic AI | DeepLearning.AI | 6 | 📖 Pre-reading | ✅ Audit | ~7h 45min |
| 19 | E-11 | Prompt caching (official docs) | Anthropic | 2, 6 | 📌 Required | ✅ Yes | ~15 min |
| 20 | E-12 | How we built our multi-agent research system | Anthropic Engineering | 2, 6 | 📌 Required | ✅ Yes | ~20 min |
| 21 | E-13 | Manage costs effectively (Claude Code) | Anthropic | 2, 3 | 📌 Required | ✅ Yes | ~10 min |
| 22 | E-14 | Effective context engineering for AI agents | Anthropic Engineering | 2 | 📖 Pre-reading | ✅ Yes | ~20 min |
| 23 | E-15 | Spec Kit (spec-driven development toolkit) | GitHub | 5 | 🔎 Go deeper | ✅ Yes | ~30 min |
| 24 | E-16 | agents.md (format specification) | Community standard | 3, 5 | 🔎 Go deeper | ✅ Yes | ~10 min |
| 25 | E-17 | Prompt Caching in the API | OpenAI | 6 | 🔎 Go deeper | ✅ Yes | ~5 min |
