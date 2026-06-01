# Synthetic Persona Testing

**Parent skill:** [AI Experience Evaluation](../skills/8-ai-experience-evaluation.md)
**Entry level:** Applied

## Description

Using **AI-generated simulated users** (synthetic personas) to test AI features at scale, especially in constrained-mode contexts where real-user access is restricted (regulated industries, pre-launch state, sensitive domains). Synthetic personas work as active testing agents — defined by demographic attributes, goals, behavior patterns, and bias-risk profiles — to run large-scale simulated usability sessions that would be impractical with real participants.

**Consolidation history (2026-05-13):** This sub-skill renumbered from former 8-6 (Synthetic Persona UX Testing) to new 8-4 under shorter name. Kept distinct from 8-1 AI UX Evaluation Methods per K.H. clarification 2026-05-13: synthetic personas have specific artifact form (persona card template), specific use case (constrained-mode evaluation), and different credibility methodology (synthesis from real signals, NOT real-user replacement). Old card preserved at [`40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/`](../../../40_Archive/sub-skills-archives/2026-05-13-skill-8-consolidation/).

**Anchor template:** [`_documents/templates/synthetic-persona-card.md`](../../_documents/06_Design_Outcome_Templates/synthetic-persona-card.md).
**Quality rubric:** see artifact #11 in [`_documents/04_Playbooks/requirements-to-ai-artifacts.md`](../../_documents/04_Playbooks/requirements-to-ai-artifacts.md).

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what a **synthetic persona** is: AI-generated user profile with defined attributes, goals, input behaviors used to simulate user interactions at scale
- ability to distinguish synthetic personas from conventional design personas: synthetic = active testing agents; conventional = static empathy tools
- ability to identify when synthetic persona testing is more appropriate than conventional testing: large-scale coverage, edge-case demographics, early-stage concepts, constrained-mode (regulated industries, no user access)
- knowledge of limitations: synthetic inputs may not match real user behavior; AI-generated personas inherit biases from generating models

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define 3 synthetic personas for an AI-powered language learning app: name, age, language background, prior tech proficiency, primary goal, 2 input behaviors per persona. Describe what each could expose that typical participant might not | On-the-job activity | Very Low |
| Research one published example of synthetic user testing in AI product (academic paper, blog post, tool docs). Summarize what was used, how inputs generated, findings, limitations | On-the-job activity | Very Low |

### Questions for self-check

- Why is synthetic persona testing considered "at scale"? — Moderated usability: 5-12 participants in 1-2 weeks. Synthetic: hundreds/thousands in hours, each generating different input sequence. Allows coverage of rare user types, statistical confidence, stress-testing across input distribution.
- Primary risk of synthetic-only without real-user sessions? — Synthetic personas cannot replicate emotional responses, unexpected contextual inputs, tacit knowledge, genuine confusion. Synthetic testing supplements but does not replace real user research.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to define **synthetic persona profile** in enough detail for AI testing input: demographic attributes, task goal, communication style, prior AI experience, 2-3 characteristic input patterns
- ability to use general-purpose LLM (GPT-4, Claude) to generate synthetic user inputs using structured prompt
- ability to evaluate quality of AI-generated synthetic inputs: plausible? diverse enough? representative of intended edge cases?
- ability to document synthetic persona test findings in usable format: finding, persona type, input that triggered, AI output produced
- ability to fill the [synthetic persona card template](../../_documents/06_Design_Outcome_Templates/synthetic-persona-card.md) per project

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Write structured LLM prompt to generate 20 synthetic user inputs for AI expense reporting feature. 3 synthetic personas with distinct input styles (high-tech / low-tech / non-native English). Review for plausibility | On-the-job activity | Medium |
| Run mini synthetic persona test: 5 synthetic user inputs fed into live AI feature; document AI output per input; rate correct / partial / incorrect / unsafe | On-the-job activity | Low |

### Questions for self-check

- How do you write a prompt to generate useful synthetic inputs (not generic / idealized)? — Specify persona's constraints: vocabulary level, prior knowledge, goal (not system's intended task — user's actual goal), 1-2 realistic limitations ("misspells technical terms", "asks follow-up questions"). Generic prompts produce idealized inputs that never expose edge cases.
- What should you check evaluating whether AI-generated synthetic inputs are adequate? — Coverage (span intended categories), plausibility (would real user phrase this way?), diversity (genuinely different from each other vs same cluster).

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to design a **synthetic persona test suite**: persona taxonomy, input generation methodology, output evaluation rubric, pass/fail criteria
- ability to build a **reusable synthetic persona library** for a product: well-defined profiles covering demographic, behavioral, accessibility dimensions
- ability to combine synthetic + real user sessions: use synthetic for candidate failure mode identification, then targeted real sessions to validate
- ability to critically evaluate limitations of specific synthetic persona test; communicate what it can and cannot prove

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design synthetic persona test suite for AI-powered onboarding flow for B2B SaaS: 8 personas covering role, seniority, industry, language, prior AI experience; input generation protocol per persona; 5-criterion output evaluation rubric; pass threshold | On-the-job activity | High |
| Build reusable synthetic persona library for consumer AI product: 12 personas covering age range, tech proficiency, language, accessibility needs. Per persona: input style guide + 3 seed inputs | On-the-job activity | Medium |

### Questions for self-check

- How do you design a synthetic persona that exposes accessibility-related AI failures? — Define specific accessibility context: screen reader user who can't see confidence indicators; dyslexia with transpositions; low digital literacy fragmented sentences. Generate inputs probing different failure modes through that lens.
- What makes a synthetic persona test finding credible enough to present as launch risk? — Specific input + AI output + why it's a problem for the persona + estimate of how many real users fit. NOT "the AI gave confusing response". YES "AI gave 400-word technical response when input was simple yes/no — affecting ~30% of users who prefer concise answers".

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to design **scaled synthetic persona testing infrastructure**: automated input generation pipelines, output evaluation systems, reporting dashboards for continuous synthetic testing
- ability to evaluate **validity of synthetic methodology**: when inputs are representative enough to trust, when findings require real user validation
- ability to set **organizational standard for synthetic persona testing**: when required, mandatory persona coverage, documentation, escalation
- ability to coach teams on synthetic persona design; identify methodologically flawed test designs

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design continuous synthetic persona testing pipeline for AI feature updated weekly: persona library (versioned), automated input generation trigger (on each model update), automated scoring + designer spot-check, deployment-block threshold, reporting format | On-the-job activity | Very High |
| Write synthetic persona testing standard for product organization: when required, minimum persona coverage per modality, quality criteria for synthetic inputs, documentation, process for validating with real user sessions | On-the-job activity | High |

### Questions for self-check

- How do you validate synthetic test measures real-world failure risk (not just AI-to-AI behavior)? — Run parallel validation: top 5 findings from synthetic testing → targeted real user session with 5 participants fitting persona profile. Compare rate of real users encountering same failures. Match = predictive validity for that persona. Mismatch = recalibrate persona / input generation.
- Ethical risk of relying heavily on synthetic personas for launch decisions? — Synthetic personas encode generating-model biases. "Elderly user with low tech proficiency" may not reflect actual demographic behavior — reflects model's stereotype. Decisions based entirely on synthetic risk optimizing for simulated population diverging from real one. Must validate with real users especially for underrepresented / vulnerable populations.
