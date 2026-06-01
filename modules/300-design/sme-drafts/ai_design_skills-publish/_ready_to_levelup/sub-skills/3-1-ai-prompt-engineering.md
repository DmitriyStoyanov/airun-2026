# AI Prompt Engineering

**Parent skill:** [AI Prompt Engineering for Design](../skills/3-ai-prompt-engineering-for-design.md)
**Entry level:** Awareness

## Description

Writing and optimizing effective prompts to guide AI tools in design and content work. This sub-skill covers structuring instructions so that tools like ChatGPT, Claude, or Midjourney produce outputs that are accurate, on-brand, and usable — reducing the need for manual correction and iteration.

**See also:** Design Processes — extends the design process exploration of new methods and tools to the craft of writing AI tool instructions as a workflow efficiency practice.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what a prompt is and how large language models process natural language instructions
- ability to recognize the difference between a vague prompt ("make this better") and a specific one ("rewrite this microcopy in a friendly, direct tone for a mobile error message")
- knowledge of the basic components of a prompt: role, task, format, constraints
- ability to describe why prompt quality affects AI output quality

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write three variations of a prompt asking an AI to generate UX copy for a loading screen — one vague, one specific, one with a persona — and note the differences in output | On-the-job activity | Very Low |
| Read a colleague's prompt used in a Figma plugin or ChatGPT and identify which structural elements are present or missing | On-the-job activity | Low |

### Questions for self-check

- What is a system prompt and how does it differ from a user message? — A system prompt sets the AI's role, tone, and constraints before the conversation begins; a user message is the specific request sent each turn. System prompts persist across a session; user messages are per-interaction.
- Why does adding a format instruction (e.g., "return a bulleted list") improve AI output for design work? — Without format instructions, AI output arrives as unstructured prose, which is harder to use directly in design files or handoff documents. Format instructions make output immediately actionable.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to write prompts that produce usable first-draft outputs for UX copy, user flows, or research synthesis
- ability to use few-shot examples inside a prompt to constrain tone, format, or content style
- knowledge of common failure modes: hallucination, over-verbosity, misinterpreted constraints
- ability to iterate on a prompt when the first output misses the mark — adjusting one variable at a time

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write a prompt to generate five empty-state messages for a dashboard app; include a tone example, a character limit, and a call-to-action requirement | On-the-job activity | Low |
| Take an existing AI-generated UX copy output that missed the brief and rewrite the prompt to fix it — document what changed and why | On-the-job activity | Medium |
| Use few-shot prompting to produce consistently formatted user story acceptance criteria from a set of unstructured feature notes | On-the-job activity | Medium |

### Questions for self-check

- What is few-shot prompting and when should you use it in design work? — Few-shot prompting provides the AI with examples of the desired output format or style before asking for new content. Use it when you need consistent tone, structure, or length that is hard to describe in abstract instructions alone — for example, generating UX copy across many similar screens.
- How do you know when a prompt needs a constraint vs. when it needs a better example? — Add constraints (character limit, banned phrases, required structure) when the problem is scope. Add examples when the problem is quality or style — the AI understands patterns better than rules for subjective attributes like tone.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to independently design and maintain a prompt library for a product team, covering common design tasks such as copy generation, user research synthesis, and accessibility review
- ability to apply chain-of-thought prompting to decompose complex design problems — for example, breaking a feature brief into user goals, pain points, and edge cases before generating solutions
- ability to evaluate AI output against defined criteria (accuracy, tone, completeness) and adjust prompts to improve pass rate
- knowledge of token limits, context window constraints, and how to structure long prompts without degrading output quality

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Build a reusable prompt template for synthesizing usability test notes into a prioritized findings list — test it on real session notes and refine until the output requires minimal editing | On-the-job activity | Medium |
| Design a chain-of-thought prompt sequence for generating a complete onboarding flow: first user goals, then screen objectives, then copy per screen — validate with a PM | On-the-job activity | High |
| Audit a team's ad-hoc prompts for a recurring task and consolidate them into one documented, versioned template with usage instructions | On-the-job activity | Medium |

### Questions for self-check

- What is chain-of-thought prompting and when does it outperform a single direct prompt? — Chain-of-thought asks the AI to reason step by step before producing a final answer. It outperforms a single prompt when the task requires intermediate decisions — like evaluating user goals before writing copy — because it reduces errors caused by jumping to conclusions.
- How do context window limits affect prompt design for longer tasks? — When input plus expected output exceeds the model's token limit, the AI truncates or loses earlier context, producing lower-quality or incomplete output. Advanced practitioners split long tasks into sequential prompts or use summarization steps to preserve relevant context across rounds.

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to set prompt engineering standards for a design team or practice — including naming conventions, versioning, review processes, and deprecation
- ability to evaluate and select AI tools based on their sensitivity to prompt structure, with documented evidence from internal testing
- ability to coach designers on prompt failure diagnosis — identifying whether an output problem is a model limitation, a prompt structure issue, or a data/context problem
- ability to design prompt governance frameworks that prevent misuse, protect user data, and ensure brand-safe AI output at scale

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Establish a team prompt library with versioning, ownership, and a review cycle — present the governance model to a design leadership audience | On-the-job activity | High |
| Run a workshop for 6–10 designers on diagnosing prompt failures; include before/after examples from real project work and a decision tree for iterating | On-the-job activity | High |
| Define evaluation criteria for AI-generated UX copy at your organization — specify what "good output" means across accuracy, tone, and usability — and implement a lightweight scoring rubric | On-the-job activity | Very High |

### Questions for self-check

- How do you prevent prompt drift in a shared team library over time? — Treat prompts like code: version them, assign owners, and review them when the underlying task or product context changes. Track output quality over time and flag prompts that start producing worse results as model versions update.
- What is the difference between prompt engineering as a personal skill and as an organizational capability? — Personal skill is the ability to write effective prompts for your own work. Organizational capability means that the team has shared standards, documented templates, review processes, and governance — so prompt quality doesn't depend on individual expertise.
