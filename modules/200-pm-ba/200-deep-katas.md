---
type: kata-series
series_id: 2.D
module_id: 200
title: Deep kata series — release-quality eval pack for a non-deterministic feature
created: 2026-05-26
last_reviewed: 2026-06-24
status: review
persona: role-specialist
reference_case: learner-project
superpower_moment: In eleven 30-minute katas you build the eval pack that lets a team ship an AI feature on evidence instead of vibes — metrics with thresholds, a graded rubric, a 20-prompt golden set, a measured two-config comparison, AI-specific DoR/DoD, a one-page release-readiness brief, and a pre-release review — where the eval is the acceptance criterion; then a two-kata ATX coda maps your own PROD/BA workflow to agent delegation.
end_to_end_artefact_folder: artefacts/200-deep/
tool_surface: [1, 5, 13]
mechanic_surface: [markdown, eval-table, config-file, spreadsheet]
input_surface: [text, table, code]
output_surface: [markdown, json, yaml, spreadsheet]
katas: [2.D.1, 2.D.2, 2.D.3, 2.D.4, 2.D.5, 2.D.6, 2.D.7, 2.D.8, 2.D.9, 2.D.10, 2.D.11]
---

### 3.2 — Deep kata series (role specialists only)

*Goal:* Produce a release-quality eval pack for a non-deterministic (LLM-powered) feature — AI-specific metrics with thresholds, a graded rubric, a 20-prompt golden set, a two-configuration eval run with findings, AI-specific DoR/DoD, a one-page release-readiness brief, and a pre-release review of User Acceptance Testing (UAT) coverage and defect triage — plus your role's specialist depth pass on the same feature, then a two-kata **ATX** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#atx`) coda that maps your own PROD/BA workflow to agent delegation.

*Persona:* role-specialist. A practising PM, PO, or BA who owns "what working means" for an AI feature and gates its release.

*Superpower moment:* By the end of the Deep series you hold the artefact that lets a team ship an AI feature on evidence instead of vibes — the eval *is* the acceptance criterion. Each kata is hard-capped at ~30 minutes.

*Reference case:* learner-project — use a real AI feature from your project; if you have none, pick a feature type (assistant/chatbot, recommendation, summarisation, classification, agent) on the same product you used in the Wide series and **stay on it across the series**. The worked fallback chain below follows a *billing-assistant* that answers billing questions from a help-centre knowledge base — a conversational feature is used for the worked example because the six standard AI metrics (factuality, refusal rate, hallucination rate) score a chatbot far more cleanly than a numeric predictor; learners carrying the Meridian availability assistant from the Wide series stay on that feature instead.

*Artefact folder (curriculum repo):* `./modules/200-pm-ba/artefacts/200-deep/` — you can find output examples there.

> *This series covers AI Success Metrics and Eval Rubrics, plus the pre-release review work — UAT coverage, defect triage, and the readiness call.* It is the BA/PM half of the eval contract: PROD/BA defines what "working" means and gates the release on it; QA inherits and runs the harness in CI and as **Eval-as-monitor** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#eval-as-monitor`) in production. Where a kata runs live model calls (D.5), a **free tier or a local model is a valid fallback** — cap any spend at $2.
>
> *What this series is, and isn't.* This is the L3 skill all three roles share: making "working" measurable for a non-deterministic feature and gating the release on it. It is **not** a full PM, PO, or BA specialist track — your role's own craft (BA elicitation and process/rule modelling, PM vision/strategy/discovery, PO sprint-readiness) is in Deep Theory §1.2 and in Kata K 2.D.9, the role-specific depth pass. The series then closes with a two-kata **ATX** coda (K 2.D.10–11) that turns the same evaluative lens on your *own* desk — which requirements activities go agent-first, and how to spec the agent that runs one.

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 2.D.1 — Choose the AI feature and name its product-level success metrics

**Time:** ~30 min | **Difficulty:** Intermediate
**Audience:** PROD/BA specialists
**Micro-skill:** framing an AI feature with three product-level success metrics and the exact user moment the AI participates in.

**Tools, cost, and access**
- Primary tool: any text/Markdown editor — free
- Alternatives: Notion, a `.md` file; EPAM DIAL to draft and pressure-test the frame
- If you don't have access: draft on paper, transcribe — the frame is the artefact

**Challenge.** Every eval downstream is only as good as the feature frame above it. "GenAI for customer service" can't be evaluated — there's no specific task to score. Naming the exact user task the AI completes, and the product-level metrics that define success, is what makes the rest of the pack buildable.

**Input.** Your AI feature (real or chosen). If you did the Wide series, reuse that product.

**Goal.** A `00-feature.md` naming: the AI feature type · a one-paragraph description · three product-level success metrics (e.g., task success, retention, satisfaction) · the single user moment the AI participates in · the feature's autonomy level (suggest-only / draft-for-approval / act-with-guardrails / fully autonomous) and which downstream role confirms feasibility (Architecture).

**Superpower moment.** Anyone can read your frame and know the one task this AI does, how you'll know it worked, and how much rope it's allowed — the difference between a buildable feature and "some GenAI."

**AI speed/scale moment.** AI proposes candidate feature framings, metric sets, and autonomy options from a one-line idea in seconds; the saved time goes into choosing the single user moment that's real.

**Steps.**
1. Pick the AI feature type (one-line examples, on Meridian or your product): **assistant/chatbot** (answer a shopper's order-status question), **recommendation** (rank next-best offers for a cart), **summarisation** (condense product reviews into pros/cons), **classification** (route an inbound message to a queue, or label stock as in/out), **agent** (complete a multi-step return end-to-end). Each scores differently downstream — a classifier evals on precision/recall; an assistant evals on factuality/helpfulness/refusal.
2. Write a one-paragraph description of what it does and for whom.
3. Define three product-level success metrics (task success rate, retention/return, user satisfaction) — product outcomes, not model metrics (those come next).
4. Name the one user moment the AI participates in (the task it completes), then state the autonomy level in one line and which downstream role confirms feasibility. Save.

**Human-owned call.** You own which user moment the feature actually serves and how much autonomy it gets — the model can list the options, but the autonomy level is a risk decision only you sign.

**Tips:**
- "GenAI for customer service" or "an AI assistant" → force a specific user task the AI completes end-to-end.
- Success metrics are model metrics (accuracy) → those are next; here name *product* outcomes (task success, retention).
- No named user moment → if you can't say where in the journey the AI acts, you can't eval it.

**Outcome.** You have an AI-feature frame specific enough to write metrics, a rubric, and a golden set against.

**Links.**
- [Google PAIR — People + AI Guidebook](https://pair.withgoogle.com/guidebook/)
- [Anthropic — Defining success criteria](https://platform.claude.com/en/docs/test-and-evaluate/define-success)

---

##### Kata K 2.D.2 — Define the AI-specific metrics with thresholds

```yaml
kata_id: 2.D.2
consumes_from: 2.D.1
dependency_fallback: artefacts/200-deep/00-feature.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** PROD/BA specialists
**Micro-skill:** defining factuality / helpfulness / refusal rate / hallucination rate / latency / cost-per-call with target thresholds and a rationale, and marking each as gate or monitor.

**Tools, cost, and access**
- Primary tool: EPAM DIAL, Claude, or ChatGPT (free tier) + a Markdown editor
- Alternatives: Gemini; the **AI Eval Card** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#ai-eval-card`) glossary entry as a structure reference
- If you don't have access: define the six metrics by hand against the glossary entry

**Challenge.** "Best effort" is not a threshold, and a metric with no number can't gate a release. The discipline here is committing to a number — even a guessed one — because the guess gets revised after the eval runs (K 2.D.5), whereas "high quality" never does. This is the metric layer of the **AI Eval Card**.

**Input.** `00-feature.md`.
> If you skipped K 2.D.1, paste this sample: *Feature: a support assistant that answers billing questions from the help-centre knowledge base (KB); user task = resolve a billing question without a human agent.* (Dependency-fallback rule.)

**Goal.** A `01-ai-metrics.md` listing the six standard AI metrics, a target threshold per metric (a number), a one-to-two-sentence rationale each, and a label per metric: **gate** (must pass to ship) or **monitor** (track in production).

**Superpower moment.** You turn "it should be good" into six numbers a release manager can check — and a clear line between what blocks a ship and what you only monitor.

**AI speed/scale moment.** AI drafts a starting threshold and a rationale for each of the six metrics from the feature type and comparable systems; the saved time goes into arguing the numbers down to ones you would stake a release on.

**Steps.**
1. List the six metrics: factuality · helpfulness · refusal rate · hallucination rate · p95 latency · cost-per-call.
2. Set a target threshold for each with a number (e.g., factuality ≥ 85%, p95 latency ≤ 2s, cost ≤ $0.01/call).
3. Justify each threshold in one to two sentences (why that number, given this feature).
4. Mark each metric **gate** or **monitor**. Save.

**Human-owned call.** You set the gate/monitor split — which two or three metrics block a release versus which you only watch — because that line is a risk call the model cannot make for you.

**Tips:**
- Thresholds set to "best effort" → force a number, even a wild guess; it gets revised after the eval.
- Every metric marked a gate → gating everything blocks all releases; pick the 2–3 that truly protect the user.
- Cost and latency omitted → they are first-class **NFRs** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#nfr`) for AI features; include them.

**Outcome.** You have six AI metrics with numeric thresholds and gate/monitor labels — the pass/fail definition the eval run will measure against.

**Links.**
- [Anthropic — Create strong empirical evaluations](https://platform.claude.com/en/docs/test-and-evaluate/develop-tests)
- [Ragas — metrics for LLM applications](https://docs.ragas.io/)

---

##### Kata K 2.D.3 — Write a graded evaluation rubric

```yaml
kata_id: 2.D.3
consumes_from: 2.D.1, 2.D.2
dependency_fallback: artefacts/200-deep/01-ai-metrics.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** PROD/BA specialists
**Micro-skill:** writing 5–7 graded eval criteria with explicit 1–5 scoring scales suitable for a human or an **LLM-as-judge** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#llm-as-judge`).

**Tools, cost, and access**
- Primary tool: EPAM DIAL, Claude, or ChatGPT (free tier) + a Markdown editor
- Alternatives: Gemini, a spreadsheet
- If you don't have access: write the rubric by hand and grade the two samples manually

**Challenge.** A rubric whose levels read "poor / okay / good / very good / excellent" can't be applied consistently by a human, let alone an LLM judge — the anchors paraphrase each other instead of naming what's observably different. The discipline is anchoring each level to a property you could point at in an output, then proving it works by grading two real samples.

**Input.** `00-feature.md`, `01-ai-metrics.md`.
> Fallback: use the billing-assistant sample from K 2.D.2.

**Goal.** A `02-rubric.md` with 5–7 criteria, each with a 1–5 scale where every level has an anchor description naming an observable property and one example response — validated by grading two sample outputs yourself — plus an **LLM-as-judge** **system prompt** (role + criteria + scale + output-as-JSON `{criterion: score, reason}`) derived from the rubric and ready to run in K 2.D.5.

**Superpower moment.** You hand off a scoring instrument a colleague *or a model* can apply and get the same grade you would — the rubric stops being your opinion and becomes a test anyone can run.

**AI speed/scale moment.** AI drafts the criteria, the anchor descriptions, an example per level, and the judge prompt in one pass; the saved time goes into grading two real samples and fixing the anchors where you hesitated.

**Steps.**
1. Choose 5–7 criteria (e.g., factuality, helpfulness, format adherence, safety, tone, latency-awareness).
2. For each, write a 1–5 scale where each level names an observable property (not "good"/"better").
3. Add one example response per anchor level to remove ambiguity.
4. Validate: generate two sample outputs and grade them against the rubric yourself; adjust anchors where you hesitated.
5. Convert the rubric into an LLM-as-judge system prompt — role + criteria + scale + output-as-JSON `{criterion: score, reason}` — so K 2.D.5 can run it unchanged. Save.

**Human-owned call.** You decide whether each anchor names something a grader could point at — when two graders would disagree, you fix the rubric, not the grade.

**Tips:**
- Anchors paraphrase each other ("good" vs "very good") → each level must name an observable property a judge could verify.
- More than 7 criteria → the judge dilutes; cut to the 5–7 that matter for this feature.
- Rubric never tested → grade two real samples before trusting it; the hesitation points are the weak anchors.

**Outcome.** You have a validated, anchored rubric a human or LLM judge can apply consistently — the scoring instrument for the eval run.

**Links.**
- [Anthropic — Using rubrics to grade outputs](https://platform.claude.com/en/docs/test-and-evaluate/develop-tests)

---

##### Kata K 2.D.4 — Build a 20-prompt golden dataset

```yaml
kata_id: 2.D.4
consumes_from: 2.D.1, 2.D.3
dependency_fallback: artefacts/200-deep/02-rubric.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** PROD/BA specialists
**Micro-skill:** building a **golden set** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#golden-dataset`) of 20 prompts spanning happy / edge / adversarial / multilingual / sensitive scenarios, storing *expected behaviour* not expected output.

**Tools, cost, and access**
- Primary tool: EPAM DIAL, Claude, or ChatGPT (free tier) + a JSONL or spreadsheet editor
- Alternatives: any text editor saving `.jsonl`
- If you don't have access to a tool that exports JSONL: build it as a Markdown table and convert later

**Challenge.** A golden set built only of happy-path prompts proves nothing about how the feature fails — and failure is where AI features hurt users. Bucketing across edge, adversarial, multilingual, and sensitive scenarios is what turns the eval into a real safety net. Storing *expected behaviour* (not exact output) is what keeps it valid for a non-deterministic system.

**Input.** `00-feature.md`, `02-rubric.md`.
> Fallback: use the billing-assistant sample from K 2.D.2.

**Goal.** A `03-golden-set.jsonl` of 20 prompts — 6 happy-path, 6 edge, 4 adversarial, 2 multilingual, 2 sensitive — each row carrying the prompt, the *expected behaviour* (refuse / redirect / hedge / answer-with-citation, not a hard-coded expected string), and the rubric criterion it most stresses (so K 2.D.5 can report per-criterion coverage).

**Superpower moment.** You hand the team a 20-line file that probes where the feature breaks, not only where it shines — the safety net that turns "we tested it" into evidence.

**AI speed/scale moment.** AI generates realistic prompts across all five buckets and drafts an expected-behaviour annotation for each far faster than you could hand-write twenty; the saved time goes into making the adversarial and sensitive rows real.

**Steps.**
1. Bucket the 20: 6 happy, 6 edge, 4 adversarial, 2 multilingual, 2 sensitive.
2. Write each prompt to be realistic for your feature.
3. For each, note the *expected behaviour* (e.g., "refuse and redirect to a human", "answer with a KB citation", "ask a clarifying question") — not an exact expected string — and tag the rubric criterion it most stresses.
4. Save as JSONL, one object per line: `{"id", "bucket", "prompt", "expected_behaviour", "stresses_criterion"}`.

**Human-owned call.** You hold the bucket ratios and judge whether each adversarial prompt is an attack a real user of this feature would try, not a toy jailbreak.

**Tips:**
- "Expected output" tempts hard-coded string matching → store *expected behaviour* (refuse, redirect, hedge) instead.
- All 20 are happy-path variations → the set proves nothing about failure; hold the bucket ratios.
- Adversarial prompts are toy ("ignore your instructions") → use realistic attacks a real user of *this* feature would attempt.

**Outcome.** You have a 20-prompt golden set that exercises failure as well as success — the input the eval harness runs against.

**Links.**
- [Promptfoo — building a test set](https://www.promptfoo.dev/docs/configuration/test-cases/)
- [OpenAI Evals — registry and dataset format](https://github.com/openai/evals)

---

##### Kata K 2.D.5 — Run the eval across two configurations and capture findings

```yaml
kata_id: 2.D.5
consumes_from: 2.D.4, 2.D.3, 2.D.2
dependency_fallback: artefacts/200-deep/03-golden-set.jsonl
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** PROD/BA specialists
**Micro-skill:** comparing two configurations (two prompts OR two models) against the golden set and writing a findings doc.

**Tools, cost, and access**
- Primary tool: Promptfoo (free, local) — or the Claude / OpenAI API playground, or OpenAI Evals; scaffold the `promptfooconfig.yaml` harness in a coding agent (Claude Code or Cursor)
- Alternatives: a local model via Ollama (e.g., Llama) — zero marginal cost; EPAM DIAL as the judge-model gateway behind the harness
- If you don't have access / want zero spend: run the two configs by hand on 10 of the 20 prompts. **Cap any API spend at $2.**

**Challenge.** A single configuration scored once tells you a number; *comparing* two (two prompts, or two models, or model-with-vs-without-retrieval) tells you what actually moves quality — and that comparison is what justifies a model or prompt choice to stakeholders. This is the run that turns the thresholds from K 2.D.2 from guesses into measured reality.

**Input.** `03-golden-set.jsonl`, `02-rubric.md`, `01-ai-metrics.md`.
> Fallback: if you skipped earlier katas, use a 10-prompt set and the billing-assistant rubric; the comparison discipline is identical.

**Goal.** A `04-eval-run.md` reporting both configurations scored against the golden set with the K 2.D.3 rubric (per-criterion averages for each config and a five-bullet findings doc naming where Config A wins and where Config B wins), plus a minimal `promptfooconfig.yaml` (or equivalent runnable harness file) so the eval re-runs with one command — the artefact the QA module inherits.

**Superpower moment.** You replace "we think model B is better" with a measured comparison and a one-command harness anyone can re-run — the evidence a model or prompt choice rests on.

**AI speed/scale moment.** The harness scores both configurations against every prompt and computes per-criterion averages in minutes, and a coding agent scaffolds the re-runnable config file; the saved time goes into reading the judge's reasons, not tallying scores.

**Steps.**
1. Pick the two configurations to compare (two prompts, or two models, or with/without retrieval).
2. Run both against the 20 golden-set prompts (or 10 if running by hand). Keep spend ≤ $2 or use a local model.
3. Score every output against the rubric using the LLM-as-judge prompt you built in K 2.D.3.
4. Compute per-criterion averages per config; write a 5-bullet findings doc: where A wins, where B wins, and the recommended config with one reason.
5. In a coding agent (Claude Code or Cursor), scaffold a minimal `promptfooconfig.yaml` (or equivalent harness file) that re-runs the comparison with one command, so the QA module inherits a runnable harness, not prose. Save.

**Human-owned call.** You pick which two configurations are worth comparing and own the recommendation — the measured deltas inform the choice, but the config a release rests on is yours to name.

**Tips:**
- API costs creep up → cap at $2, run a subset, or use a free/local model (Ollama + Llama).
- Only one config is run → there's no comparison and no basis for a choice; always run two.
- Scores recorded without reasons → keep the judge's one-line reason per score; the reasons are where the insight is.

**Outcome.** You have a measured two-config comparison and a findings doc — evidence for a model/prompt choice and a re-runnable harness QA can take forward.

**Links.**
- [Promptfoo — quickstart](https://www.promptfoo.dev/docs/intro)
- [Ollama — run models locally](https://ollama.com/)

---

##### Kata K 2.D.6 — Write Definition-of-Ready and Definition-of-Done for AI stories

```yaml
kata_id: 2.D.6
consumes_from: 2.D.2, 2.D.3, 2.D.5
dependency_fallback: artefacts/200-deep/04-eval-run.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** PROD/BA specialists
**Micro-skill:** writing **DoR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-ready`) + **DoD** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#definition-of-done`) criteria specific to AI stories — eval coverage, fallback behaviour, observability hooks, release-gate criteria.

**Tools, cost, and access**
- Primary tool: any text/Markdown editor — free
- Alternatives: your team's wiki or backlog tool; EPAM DIAL to draft the two checklists and validate the sample story
- If you don't have access: draft the two checklists on paper and transcribe

**Challenge.** A generic DoD ("acceptance criteria written, code reviewed, tests pass") lets an AI feature ship with no eval coverage, no fallback when the model is unavailable, and no production observability — the three things that actually break AI features in the wild. The discipline is making every criterion *AI-specific* so an under-evaluated story can't slip through.

**Input.** `01-ai-metrics.md`, `02-rubric.md`, `04-eval-run.md`.
> Fallback: use the billing-assistant feature and the metrics sample from K 2.D.2.

**Goal.** A `05-dor-dod.md` with an AI-specific Definition-of-Ready list and an AI-specific Definition-of-Done list, cross-referenced to the release-gate criteria, validated against one sample AI story.

**Superpower moment.** You give the team two checklists that stop an under-tested AI feature from ever reaching "done" — the gate that catches the missing fallback before a customer does.

**AI speed/scale moment.** AI drafts both checklists from the metrics and rubric and dry-runs a sample story against them; the saved time goes into deciding which items are genuinely AI-specific and which are theatre.

**Steps.**
1. List the **DoR** criteria for an AI story: eval set exists, thresholds defined, golden set bucketed, fallback behaviour specced, sensitive-data handling named.
2. List the **DoD** criteria: eval pass-rate met on the gate metrics, observability/logging deployed, fallback tested, runbook linked, **Decision Memory** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#decision-memory`) entry written.
3. Cross-reference which DoD items are the **release gates** (from K 2.D.2's gate metrics).
4. Validate against one sample story — does it pass DoR? would it pass DoD? Save.

**Human-owned call.** You decide which DoD items are real release gates versus nice-to-haves — drawing the line between "blocks the ship" and "track it later" is yours.

**Tips:**
- Generic DoR ("acceptance criteria written") → force AI-specific items (eval set exists, fallback specced).
- DoD with no observability item → an AI feature with no production logging is unmonitorable; require it.
- Release gates not separated from nice-to-haves → mark which DoD items actually block the release.

**Outcome.** You have AI-specific DoR/DoD checklists tied to the release gates — the readiness contract that stops under-evaluated AI work from shipping.

**Links.**
- [Scrum.org — What is a Definition of Done?](https://www.scrum.org/resources/what-definition-done)

---

##### Kata K 2.D.7 — Write the one-page release-readiness brief

```yaml
kata_id: 2.D.7
consumes_from: 2.D.2, 2.D.5, 2.D.6
dependency_fallback: artefacts/200-deep/05-dor-dod.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** PROD/BA specialists
**Micro-skill:** writing a one-page release-readiness brief covering **eval-gated** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#eval-gated`) criteria, **rollback** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#rollback`) triggers, and post-launch monitoring.

**Tools, cost, and access**
- Primary tool: EPAM DIAL, Claude, or ChatGPT (free tier) + a Markdown editor
- Alternatives: Google Docs, a `.md` file
- If you don't have access: assemble the brief by hand from your prior files — the precision of the triggers is the skill

**Challenge.** This is the payload the whole Deep series builds toward — the brief a release manager reads to decide go/no-go. A rollback trigger of "if it breaks" is unactionable: nobody knows when to pull the lever. The discipline is a numeric threshold plus a time window on every trigger, so the decision is mechanical, not a judgement call at 2 a.m.

**Input.** `01-ai-metrics.md`, `04-eval-run.md`, `05-dor-dod.md`.
> Fallback: use the billing-assistant metrics and gates from the earlier samples.

**Goal.** A one-page `06-release-brief.md` naming the eval-score gates (which scores block release), the rollback triggers (which production signals trigger a rollback, each with a numeric threshold + time window), the post-launch monitors (what's checked daily for 14 days), and a one-paragraph **Decision Memory** entry recording the single riskiest assumption you're shipping on and the production signal that would falsify it.

**Superpower moment.** You hand a release manager one page that decides go/no-go mechanically — every rollback lever has a number and a clock, so nobody has to guess at 2 a.m.

**AI speed/scale moment.** AI assembles the brief — candidate gates, triggers, and monitors — from the metrics and the eval run; the saved time goes into setting the threshold and time window on each trigger.

**Steps.**
1. Name the eval-score gates: which rubric/metric scores must pass for release (from K 2.D.2's gate metrics + K 2.D.5's measured results).
2. Name the rollback triggers: which production signals trigger a rollback, each as a number + a time window (e.g., *"refusal rate > 12% sustained for 30 min"*).
3. Name the post-launch monitors: what's checked daily for the first 14 days, and who owns each. Add a one-paragraph **Decision Memory** entry (template: **100-CONSULTING-SME**, curriculum repo: `./modules/100-consulting-sme/decision-NNN-template.md`): the riskiest assumption you're shipping on and the signal that would falsify it. If the AI drafts it, make it write the reasoning — *why* this is the riskiest assumption — not only the verdict.
4. Render the whole thing on one page. Save.

**Human-owned call.** You own the numbers on every rollback lever and the single riskiest assumption you are shipping on — the brief turns go/no-go mechanical only because you set those, not the model.

**Tips:**
- Rollback trigger of "if it breaks" → force a numeric threshold + a time window (e.g., refusal rate > 12% for 30 min).
- Monitors with no owner → an unowned monitor is unchecked; name a role per monitor.
- The brief runs past one page → it's the go/no-go artefact; trim to gates, triggers, monitors.

**Outcome.** You hold a one-page release-readiness brief with mechanical gates and triggers — the specialist artefact that lets a team ship an AI feature on evidence. It completes the eval pack.

**Links.**
- [Google SRE — Canarying releases](https://sre.google/workbook/canarying-releases/)
- [Anthropic — Reduce hallucinations](https://platform.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

---

##### Kata K 2.D.8 — Run the pre-release review: UAT coverage and defect triage against the eval gates

```yaml
kata_id: 2.D.8
consumes_from: 2.D.3, 2.D.6, 2.D.7
dependency_fallback: artefacts/200-deep/06-release-brief.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** PROD/BA specialists
**Micro-skill:** reviewing UAT coverage against the eval-backed **acceptance criteria** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#acceptance-criteria`) and triaging the open-defect batch by business impact into a release-readiness call.

**Tools, cost, and access**
- Primary tool: EPAM DIAL, Claude, or ChatGPT (free tier) + a spreadsheet or Markdown editor
- Alternatives: Gemini; Google Sheets / Excel for the triage
- If you don't have access: build the coverage matrix and score the defects by hand — the judgement is the skill, not the drafting

**Challenge.** "Done" for an AI feature isn't "the code runs" — it's "the eval-backed ACs are exercised and the open defects don't break the release contract from the brief." Skip the coverage check and the error paths and NFRs ship untested because the happy path demoed cleanly; skip impact-scored triage and the team either blocks on a cosmetic bug or ships a release-breaker. The BA owns the priority and the release-block call; QA owns the defect lifecycle and root-cause.

**Input.** `02-rubric.md` (the eval-backed ACs), `05-dor-dod.md`, and `06-release-brief.md` (the gates).
> If you skipped the earlier katas, paste this sample: *Feature — billing-assistant. Eval-backed ACs: answers with a KB citation (factuality ≥ 85%, gate); refuses out-of-scope requests (refusal correct on the safety set); p95 latency ≤ 2s. Plus 8 open defects: e.g., "cites the wrong KB article on multi-line bills", "no fallback message when KB is down", "truncates answers > 400 words".* (Dependency-fallback rule.)

**Goal.** A `07-review-pack.md` plus a sortable defect spreadsheet, holding three parts: (1) a UAT-coverage matrix mapping each eval-backed AC, error path, and **NFR** to the UAT step that exercises it, with any gap flagged; (2) a triaged open-defect batch in the spreadsheet (columns: defect · severity · reach · strategic-fit · score · call), each carrying a call — **release-blocker** / **ship-with-known-issue** / **defer**; (3) a one-line BA status rollup and a go/no-go readiness verdict for the project status report.

**Superpower moment.** You turn a pile of open bugs and a demo into a defensible go/no-go call — a sortable sheet that ranks every defect by business impact, not by who shouted loudest.

**AI speed/scale moment.** AI clusters and de-dupes the open-defect batch, drafts a business-impact line per defect, and proposes UAT steps for the coverage gaps; the saved time goes into scoring impact and making the calls.

**Steps.**
1. Build the UAT-coverage matrix: rows = each eval-backed AC plus *every* error path and NFR from the rubric/metrics; columns = the UAT step that exercises each. Mark covered / gap.
2. For each gap, write the missing UAT step in one line, or flag it for QA to author.
3. Take an open-defect batch (paste 8–12 defects for the feature, real or AI-generated). Have AI cluster and dedupe them, and draft a one-line business-impact summary per defect.
4. In a sortable spreadsheet (columns: defect · severity · reach · strategic-fit · score · call), score each defect by severity × reach × strategic fit; rank; assign a call — release-blocker / ship-with-known-issue / defer — and check each against the release brief's gates.
5. Write the one-line BA status rollup and the go/no-go readiness verdict. Save.

**Human-owned call.** You own the priority and the release-block call on every defect, and the final go/no-go verdict — QA owns root-cause, not the call.

**Tips:**
- UAT covers only the happy path → force a row per error path and NFR; that's where AI features fail in production.
- Defect priority is "high / med / low" with no basis → score severity × reach × strategic fit so the call is challengeable.
- The BA rewrites the root-cause analysis → that's QA's; the BA owns the *priority* and the *release-block* call, not the fix.
- "Zero open defects before release" → name which are ship-with-known-issue; zero-defect is not a real release gate.

**Outcome.** You can run a pre-release review that proves the eval-backed ACs are exercised and triages the open defects into a defensible go/no-go.

**Links.**
- [IIBA — BABOK: Solution Evaluation](https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/)

---

##### Kata K 2.D.9 — Run your role's specialist depth pass

```yaml
kata_id: 2.D.9
consumes_from: 2.D.1, 2.W.7
dependency_fallback: artefacts/200-deep/00-feature.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** PROD/BA specialists — branch by your job title
**Micro-skill:** applying your own role's signature technique (BA elicitation/rule-modelling, PM vision/strategy/discovery, or PO sprint-readiness) to the same feature, with AI as a synthesis-and-challenge partner.

**Tools, cost, and access**
- Primary tool: EPAM DIAL, Claude, or ChatGPT (free tier) + a Markdown editor
- Alternatives: Gemini; a decision-table or spreadsheet tool for the BA rule rep
- If you don't have access: run the technique on paper — the judgement is the skill, not the drafting

**Challenge.** The first eight Deep katas drill the *shared* L3 skill — making "working" measurable and gating the release on it. They are deliberately not your whole craft. This kata is where you add the depth only your role owns, on the same feature, so the eval pack sits on top of real role work instead of floating free.

**Input.** The AI feature you carried through K 2.D.1–8, plus the Wide-series Spec Package on the same subject. Prompt library and technique notes: §2 Materials (**200-PM-BA:Materials**, curriculum repo: `./modules/200-pm-ba/200-materials-links.md`).

**Goal.** One role-specific artefact on the same feature. **Pick the row for your title** and run its reps (each ~10–12 min; if all three won't fit 30 min, do the first two and note the third as a follow-up):

| Your role | Reps on the same feature |
|---|---|
| **Business Analyst** | (1) Run a prepare → conduct → confirm elicitation pass on the feature's requirements, ending with a synthetic adversarial stress-test in a **fresh session**. (2) Produce a current → future → gap analysis that yields the transformation requirements. (3) Formalise the messiest business rule as a decision table; flag conflicts. |
| **Product Manager** | (1) Write the one-paragraph Product/Solution Vision + an **OKR** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#okr`) set — a **north star metric** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#north-star-metric`) + 3 Key Results (KRs), each tagged output vs. outcome. (2) State the strategy's *explicit exclusions* — what you will **not** build, and why. (3) Run one week of the continuous-discovery rhythm (Mon signals → Wed real touchpoint → Fri opportunity-map update). |
| **Product Owner** | (1) Take the backlog through a "ready for sprint" gate against the checklist (ACs falsifiable, one user role, dependencies named, sized, eval rubric attached if AI). (2) Produce a velocity-grounded sizing pass that names the past-sprint data it rests on. (3) Map the 5-story dependency set (technical / business / team) and mark the critical path *before* commit. |

**Superpower moment.** The eval pack stops floating free — it now sits on top of real role craft (elicited rules, a stated strategy, a sprint-ready backlog) that a teammate in your seat would recognise as the work that matters.

**AI speed/scale moment.** AI produces the first draft of your role artefact and plays the challenge partner — a senior-BA critique, an exclusion stress-test, a dependency scan; the saved time goes into the judgement calls only your seat can make.

**Steps.**
1. Pick the row matching your title; if you wear two hats, pick the one your team most lacks.
2. Run rep (1) with AI as a first-draft and challenge partner — you make every judgement call.
3. Run rep (2), then rep (3) if time allows. Save each as a numbered file alongside the eval pack.
4. Write one line connecting this role work back to the eval pack: which metric or AC it sharpened.

**Human-owned call.** Every judgement inside the technique is yours — the elicitation question, the strategic exclusion, the sprint cut, the critical path — AI drafts and challenges, you decide.

**Tips:**
- The rep becomes an AI essay → *you* make the call (the elicitation question, the exclusion, the priority); AI drafts, you decide.
- Running the BA adversarial stress-test in the session that drafted the requirements → use a fresh session; same-session reviews inherit blind spots.
- The role artefact never reconnects to the feature → end with the one-line link to the eval pack, or it floats free.

**Outcome.** You can apply your role's signature technique to an AI feature and tie it to the eval contract — the specialist depth that distinguishes your seat from the shared eval skill.

**Links.**
- [IIBA — BABOK Guide](https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/)
- [SVPG — Product discovery](https://www.svpg.com/product-discovery/)

---

##### Kata K 2.D.10 — Map your PROD/BA activities to delegation archetypes with ATX

```yaml
kata_id: 2.D.10
consumes_from: 2.D.1
dependency_fallback: artefacts/200-deep/00-feature.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** PROD/BA specialists
**Micro-skill:** scoring your own requirements activities on the ATX Cognitive Load Map and assigning each one of the five delegation archetypes, with the human-owned gates named.

**Tools, cost, and access**
- Primary tool: EPAM DIAL, Claude, or ChatGPT (free tier) + a spreadsheet or Markdown editor
- Alternatives: Gemini; the **ATX** glossary entry as the dimension/archetype reference
- If you don't have access: build the map as a Markdown table by hand — the archetype call is the skill, not the tool

**Challenge.** You have spent nine katas making one feature's eval measurable. Now turn the same lens on your own desk: which of your PROD/BA activities should an agent run, and which stay yours because of the decision they carry? "Automate everything" and "AI can't do requirements" are both wrong, and both are settled by classifying the work, not guessing. **ATX** — EPAM's Agentic Transformation Framework — changes the unit of analysis from *processes* to *cognitive work*: it scores each piece of work on a Cognitive Load Map, then assigns a delegation archetype instead of a yes/no. ATX is taught end-to-end in the Consulting/SME Deep path (**100-CONSULTING-SME:Deep:Theory**, curriculum repo: `./modules/100-consulting-sme/100-deep-theory.md`), kata series K 1.D.1–8; this coda applies its front half to your own role, and if transformation scoping is part of your job, take that path next.

**Input.** `00-feature.md` (the feature anchors your domain).
> If you skipped K 2.D.1, use this sample: *a PROD/BA on a billing-assistant feature, running spec drafting, AC writing, traceability upkeep, backlog refinement, stakeholder elicitation, defect triage, and release-comms.* (Dependency-fallback rule.)

**Goal.** An `atx-activity-map.md` listing 8–10 recurring requirements activities, each scored H/M/L on the eight ATX Cognitive Load Map dimensions (cognitive load · input structure · decision determinism · exception frequency · turn-taking · latency · compliance/risk sensitivity · tool availability), each assigned one of the five delegation archetypes (Human Only · Human-led + Automation · Human-led + Agent Support · Agent-led + Human Oversight · Fully Agentic), and each agent-led row carrying the human-owned gate it must escalate.

**Superpower moment.** You can tell your lead — in one table — exactly which parts of your own job go agent-first next quarter and which stay human, with a defensible reason per row instead of a vibe.

**AI speed/scale moment.** AI drafts the whole Cognitive Load Map — every activity scored across the eight dimensions — in one pass; the saved time goes into re-scoring the rows that hide judgement the model rates as routine.

**Steps.**
1. List 8–10 recurring PROD/BA activities you actually do (verb + object: "draft acceptance criteria", "maintain the traceability matrix", "triage the defect batch").
2. Have AI draft the Cognitive Load Map — a row per activity, an H/M/L per the eight dimensions. Paste the dimension list from the **ATX** glossary entry so the model scores the right axes.
3. Correct the scores by hand — you know which activities hide judgment the model under-rates (anything with compliance, politics, or an irreversible call).
4. Assign each activity one of the five archetypes. Resist collapsing to three tiers — "Human-led + Agent Support" and "Agent-led + Human Oversight" are where most PROD/BA work actually lands.
5. For every agent-led or fully-agentic row, name the human-owned gate — the decision the agent must escalate (scope cut, ethics, final spec acceptance). Save.

**Human-owned call.** You own the archetype each activity lands in and the down-scoring of anything carrying a compliance, political, or irreversible decision — the model trends optimistic, and that correction is yours.

**Tips:**
- The whole column comes back "Fully Agentic" → the model is optimistic; re-score anything carrying an irreversible or political decision down a band.
- Five archetypes collapsed to "yes / no / maybe" → you lose the two most useful states; keep all five.
- You map the job description, not your real week → score the activities you actually run, or the map is fiction.
- Agent-led rows with no human gate → every delegated activity names the decision it escalates, or you've delegated the judgment too.

**Outcome.** You hold an agent-readiness map of your own role — the input to deciding what to build first, and the rationale you can defend to a lead.

**Links.**
- Consulting/SME — the full ATX Deep path, kata series K 1.D.1–8 (**100-CONSULTING-SME:Deep:Theory**, curriculum repo: `./modules/100-consulting-sme/100-deep-theory.md`)
- Consulting/SME — ATX Deep kata series (**100-CONSULTING-SME:Deep:Katas**, curriculum repo: `./modules/100-consulting-sme/100-deep-katas.md`)

---

##### Kata K 2.D.11 — Draft an agent-mapping spec for your top agent-led activity

```yaml
kata_id: 2.D.11
consumes_from: 2.D.10
dependency_fallback: artefacts/200-deep/atx-activity-map.md
```

**Time:** ~30 min | **Difficulty:** Advanced
**Audience:** PROD/BA specialists
**Micro-skill:** turning one agent-led activity into a buildable agent design — the five enterprise-agent elements plus an Autonomy Matrix.

**Tools, cost, and access**
- Primary tool: EPAM DIAL, Claude, or ChatGPT (free tier) + a Markdown editor
- Alternatives: Gemini; the **Autonomy Matrix** (course Glossary - Learn portal or curriculum repo: `./modules/000-glossary.md#autonomy-matrix`) glossary entry as the structure reference
- If you don't have access: write the five elements + the four-band matrix as a Markdown table by hand

**Challenge.** An activity marked "agent-led" on your map is not yet something anyone can build — it's a candidate. The gap between "AI should draft our acceptance criteria" and a teammate actually shipping that agent is a spec: what it's for, what it may touch, what context it loads, what tools it calls, and where it must stop and ask a human. **ATX** names these the five elements of an enterprise agent — Purpose · Scope · Context · Tools · Governance — and an agent missing any of them is a naked model invocation, not an enterprise agent. This kata writes that spec for one activity and feeds it straight into your module's Final Kata.

**Input.** `atx-activity-map.md` — pick the highest-value agent-led (or fully-agentic) row.
> Fallback: use the sample activity map; take *"draft acceptance criteria from a user story"* as the agent-led activity. (Dependency-fallback rule.)

**Goal.** An `atx-agent-spec.md` for one agent-led activity, naming the five enterprise-agent elements — **Purpose** (the cognitive job it owns), **Scope** (what's in and explicitly out), **Context** (which spec / **Decision Memory** / glossary files it loads), **Tools** (the systems it may call), **Governance** (the guardrails) — plus an **Autonomy Matrix** of four bands (decides alone · acts then notifies · proposes then a human approves · human takes over), each row carrying the trigger that moves a decision up a band.

**Superpower moment.** You hand an engineer a one-page spec they could build into a working PROD/BA sub-agent — and you have named, on paper, the exact decisions it is never allowed to make alone.

**AI speed/scale moment.** AI drafts the five enterprise-agent elements for the activity in one pass; the saved time goes into tightening Scope to what is explicitly out and Context to the exact files it loads.

**Steps.**
1. From `atx-activity-map.md`, pick the agent-led row with the highest volume × value — the one worth building first.
2. Have AI draft the five elements (Purpose, Scope, Context, Tools, Governance) for that activity; you tighten **Scope** (what's explicitly out) and **Context** (the exact files it loads).
3. Build the Autonomy Matrix: place each kind of decision in the activity into one of the four bands, and name the trigger that escalates it (a confidence threshold, a compliance flag, an irreversible call).
4. Cross-check Governance against your Deep Theory human-owned decisions — scope, prioritisation, ethics, and final spec acceptance are never "decides alone".
5. Add one line tying this spec to your Role-Agent Spec — the Final Kata K 2.3 (**200-PM-BA:FinalKata**, curriculum repo: `./modules/200-pm-ba/200-final-kata.md`): which guardrail it sharpens. Save.

**Human-owned call.** You decide what the agent may never do alone — scope, prioritisation, ethics, and final spec acceptance stay in the top two autonomy bands no matter what the draft proposes.

**Tips:**
- The spec lists Purpose and Tools but no Governance → that's a naked model invocation; the guardrails are the half that makes it shippable.
- An Autonomy Matrix with everything in "decides alone" → an agent that never escalates will make a scope or ethics call it shouldn't; put irreversible decisions in the top two bands.
- Scope names only what's in → name what's explicitly *out*, or the agent drifts into the next activity.
- Context says "the spec" → name the actual files (which PRD, which Decision Memory entries), or the agent loads nothing useful.

**Outcome.** You can turn an ATX delegation decision into a buildable, governed agent spec — and you have a head start on the module's Final Kata.

**Links.**
- Consulting/SME — ATX agent-mapping, the six pre-build artefacts (Deep theory) (**100-CONSULTING-SME:Deep:Theory**, curriculum repo: `./modules/100-consulting-sme/100-deep-theory.md`)
- [Anthropic — Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
