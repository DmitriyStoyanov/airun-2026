---
type: kata-series
series_id: 8.W
module_id: 800
title: "Wide kata series — read and ready one cloud-hosted app end-to-end"
created: 2026-05-30
last_reviewed: 2026-08-05
status: review
persona: non-role-learner
reference_case: learner-project
superpower_moment: "I can take any app my team runs and say where it lives, how it deploys and rolls back, what it costs, how it fails, and how it's supported after release — and write the one-page brief that proves it's ready."
end_to_end_artefact_folder: artefacts/800-wide/
tool_surface: [2, 5, 7]
mechanic_surface: [diagram, config-file, runbook, markdown, spreadsheet]
input_surface: [text, table, code]
output_surface: [diagram, markdown, yaml]
katas: [8.W.1, 8.W.2, 8.W.3, 8.W.4, 8.W.5, 8.W.6]
---

### 3.1 — Wide kata series (all learners)

Six katas, ~15 min each, ~90 min total. None requires a cloud account, a credit card, Docker, or `kubectl` — only the AI surface you already have (the EPAM DIAL chat / CodeMie / your one agentic dev tool), a published price list, and a text editor. You read one cloud-hosted app like an operator: map where it runs, generate and audit its deployment manifest and pipeline, diagnose an incident and write its runbook, cost it for a month, and assemble a one-page readiness brief the security and delivery teams downstream can act on.

*Goal:* produce a **Cloud Operations & Support Pack** for one service your team runs — a cloud stack/ownership map, a deployment manifest with a fresh-session audit, a CI/CD workflow with a supply-chain audit, an incident diagnosis with a drafted runbook, a monthly cloud + AI cost estimate, and a one-page readiness-and-support readout.

*Persona:* non-role-learner — a reader with no platform or operations role, who has shipped or specified software and used an AI tool, but has never read an app from the operations side.

*Superpower moment:* "I can take any app my team runs and say where it lives, how it deploys and rolls back, what it costs, how it fails, and how it's supported after release — and write the one-page brief that proves it's ready."

*Reference case:* **Pick one and stay on it across all six katas.**

- **Your own project** (best, highest-signal) — one service your team runs and supports. Use this whenever you can; an NDA that blocks committing artefacts to a shared repo is the only reason to fall back.
- **Reference Cases** — Case A (Learn portal or curriculum repo: `./modules/001-reference-cases.md`) — Meridian Retail Group: `cart-api`, a checkout service that calls an AI "summarise my cart" step. This is the worked illustration the six katas below run on.
- **Reference Cases** — Case B — Kepler Insurance: a migrating app from the Azure cutover portfolio, e.g. the **Claims API** or a **Policy Admin** service.

The artefacts compound into one pack, so switching subject mid-series breaks the chain. The worked inputs below use `cart-api` as the illustration; **if you picked Case B or your own project, read "`cart-api`" as your chosen service** (the Claims API, a Policy Admin app, or your own) and substitute its real shape throughout — its replicas, dependencies, and whether it has an AI step.

*Artefact folder (curriculum repo):* `./modules/800-infra-oper/artefacts/800-wide/` — you can find output examples there.

---

> **Katas are offered for inspiration, not direct reuse in production setup.** If not adjusted and grounded in your context, they may produce unpredictable and unverified results.

##### Kata K 8.W.1 — Map where the app runs

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** reading a released app's brief and naming the cloud components it runs on, then labelling which ones the operations team owns.

**Tools, cost, and access:**
- Primary tool: your AI chat surface — the [EPAM DIAL chat](https://chat.lab.epam.com/) or CodeMie (EPAM staff); any general AI chat works.
- Diagram: [Mermaid Live](https://mermaid.live) — free, no account; or ask the AI to emit Mermaid and paste it.
- If you don't have access: sketch the boxes on paper from the component list in Wide Theory.

**Challenge.** Before you can judge what an app costs or how it fails, you have to see the floor it runs on. `cart-api` is not one box — it is a request crossing a load balancer, hitting a container on a cluster, reading a database and a cache, and (for the summarise step) calling a model through the gateway, all watched by an observability stack. Most of that is owned by a team that is not you.

**Input.** The service brief: *"`cart-api`, a checkout service. Runs as containers on a Kubernetes cluster behind a load balancer; reads and writes a Postgres database; caches in Redis; for the 'summarise my cart' step it calls a language model through the company AI gateway (at EPAM, DIAL). ~3,000,000 AI calls/month."* (Substitute your own service's shape if you have one.)

**Goal.** One file, `artefacts/800-wide/01-stack-map.md`, holding a Mermaid diagram of the components a request passes through, with each component tagged **[ops]** or **[mine/Product]**.

**Superpower moment.** You can look at any app and name the moving parts the platform team keeps alive on your behalf.

**Steps.**
1. Paste the brief into your AI tool and ask it to list the components a single request touches, front to back. Replace `{{BRIEF}}` with the **Input** brief above (your own service's shape if you have one):
   ```
   Here is a service brief:
   {{BRIEF}}

   List the cloud components one request passes through, from the user to the
   database/model and back. For each, say in one line what it does.
   Then render the flow as a Mermaid flowchart.
   ```
2. Render the Mermaid in [Mermaid Live](https://mermaid.live) and confirm it shows: load balancer → container on cluster → database + cache → gateway → model call → back to the user, with observability watching.
3. Tag each component `[ops]` (the platform team owns it) or `[mine/Product]` (you do). The app's *behaviour* is yours; the *floor* is ops.
4. Save the diagram and the tags to `01-stack-map.md`.

**Tips:**
- The map stops at "the app" — push for the load balancer, the database, the cache, and the gateway, or you have a black box, not a map.
- Everything tagged `[ops]` — the app's behaviour and the acceptance bar are yours; tag at least one box `[mine/Product]`.
- A diagram with no observability box — add it; "what watches this?" is the question the rest of the series builds on.

**Outcome.** You can read an app's brief and produce a component map that names what operations owns versus what you own.

**Links.**
- Wide Theory → Block 1 — What Infrastructure & Operations owns (**800-INFRA-OPER:Wide:Theory**, curriculum repo: `./modules/800-infra-oper/800-wide-theory.md`)
- [Mermaid Live editor](https://mermaid.live)

---

##### Kata K 8.W.2 — Generate a deployment manifest, then audit it in a fresh session

```yaml
kata_id: 8.W.2
consumes_from: 8.W.1
dependency_fallback: artefacts/800-wide/_fallbacks/8.W.1.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** generating a Kubernetes deployment manifest with an AI tool, then auditing it in a fresh session for the production controls a first draft leaves out.

**Tools, cost, and access:**
- Primary tool: your one agentic dev tool (Claude Code / CodeMie CLI / Cursor / Copilot) — any AI chat that writes YAML works.
- If you don't have access: read a sample manifest from the Kubernetes docs and audit it by hand against the checklist below.

**Challenge.** An AI will hand you a Kubernetes manifest in seconds — and the first draft almost always ships without the controls that keep a service alive in production: no resource limits, no health probes, no rollback strategy, secrets in plaintext. The skill is not generating the YAML; it is reading it back, in a clean session, and naming what is missing before it reaches a customer.

**Input.** The service shape from your stack map: *"`cart-api`: 3 replicas, ~512Mi memory each, listens on port 8080, has a `/healthz` endpoint, needs a `DATABASE_URL` and an `AI_GATEWAY_API_KEY`."*

> If you skipped K 8.W.1, paste the sample stack map from `artefacts/800-wide/_fallbacks/8.W.1.sample.md` for context.

**Goal.** One file, `artefacts/800-wide/02-deploy-manifest.md`, holding the generated manifest *and* a fresh-session audit table: each missing production control, why it matters, and the one-line fix.

**Superpower moment.** You can read a deployment manifest and name what it is missing before it costs you an outage.

**Steps.**
1. Ask your tool to generate the manifest:
   ```
   Write a Kubernetes Deployment + Service manifest for cart-api from this shape: {{SHAPE}}.
   ```
2. Open a **fresh session** (no shared context — this is the adversarial review) and paste only the manifest:
   ```
   Audit this manifest for production-readiness. For each gap, name the control,
   why it matters, and the one-line fix. Check at least: resource requests/limits,
   liveness/readiness probes, rollback strategy, secret handling, replica count.
   ```
3. Confirm the audit caught the usual suspects — no `resources.limits`, no `readinessProbe`, secrets as plaintext env, no `strategy: RollingUpdate` with a rollback path.
4. Save the manifest and the audit table to `02-deploy-manifest.md`.

**Tips:**
- Auditing in the same session that wrote it — the model defends its own draft; open a clean session or the review is theatre.
- "Looks fine" with no table — force the four-column gap list; an audit with no findings on a first-draft manifest missed them.
- Treating a missing readiness probe as cosmetic — it is the difference between a rolling deploy and a customer-visible outage; that gap returns in K 8.W.4.

**Outcome.** You can generate a deployment manifest and audit it in a fresh session for the controls that keep a service alive.

**Links.**
- Wide Theory → Block 2 — Getting a released app onto the floor (**800-INFRA-OPER:Wide:Theory**, curriculum repo: `./modules/800-infra-oper/800-wide-theory.md`)
- Wide Theory → Block 4 — What stops it when it fails (the same fresh-session move, run against the seven guardrails) (**800-INFRA-OPER:Wide:Theory**, curriculum repo: `./modules/800-infra-oper/800-wide-theory.md`)

---

##### Kata K 8.W.3 — Generate a CI/CD workflow, then audit its supply chain in a fresh session

```yaml
kata_id: 8.W.3
consumes_from: 8.W.2
dependency_fallback: artefacts/800-wide/_fallbacks/8.W.2.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** generating a CI/CD workflow and auditing it in a fresh session against six supply-chain controls.

**Tools, cost, and access:**
- Primary tool: your one agentic dev tool or EPAM DIAL / CodeMie.
- If you don't have access: audit a sample GitHub Actions workflow from the docs against the six controls by hand.

**Challenge.** The pipeline is the only path your code takes to production, which makes it the highest-value thing for an attacker to compromise — and a first-draft workflow usually trusts unpinned third-party actions and long-lived secrets. You generate the workflow, then check it against the six controls that stop a poisoned build from shipping.

**Input.** The pipeline ask: *"Build, test, security-scan, and deploy `cart-api` as a container image on every push to `main`."* Plus the manifest from K 8.W.2 as the deploy target.

> If you skipped K 8.W.2, paste the sample manifest from `artefacts/800-wide/_fallbacks/8.W.2.sample.md`.

**Goal.** One file, `artefacts/800-wide/03-ci-workflow.md`, holding the generated workflow *and* a fresh-session audit of the six supply-chain controls: pinned action versions, short-lived OIDC credentials (not stored long-lived secrets), image signing/provenance, dependency + image scanning, least-privilege token scope, and a rollback gate.

**Superpower moment.** You can look at any CI/CD pipeline and say which of the six supply-chain controls it has and which let a bad build through.

**Steps.**
1. Ask your tool to generate a GitHub Actions (or GitLab CI) workflow for the ask above.
2. Open a **fresh session** and paste only the workflow:
   ```
   Audit this CI/CD workflow against six supply-chain controls: pinned action versions,
   OIDC short-lived credentials vs long-lived secrets, image signing/provenance,
   dependency and image scanning, least-privilege token permissions, a rollback gate.
   For each: present / missing / partial, and the one-line fix.
   ```
3. Flag the two or three the first draft almost always misses — unpinned `@v4` action tags, a long-lived registry password in a secret, no image signing.
4. Save the workflow and the six-control audit to `03-ci-workflow.md`.

**Tips:**
- Pinning to a tag (`@v4`) and calling it pinned — a tag moves; pin to a commit SHA for a third-party action.
- Treating "it has a secret" as secure — a long-lived registry credential is the thing OIDC exists to remove; flag it.
- No rollback gate — a pipeline that can only roll forward turns a bad deploy into a long incident (the one you diagnose next).

**Outcome.** You can generate a CI/CD workflow and audit it against the six supply-chain controls that keep the build path trustworthy.

**Links.**
- Wide Theory → Block 2 — Getting a released app onto the floor (**800-INFRA-OPER:Wide:Theory**, curriculum repo: `./modules/800-infra-oper/800-wide-theory.md`)

---

##### Kata K 8.W.4 — Diagnose a production incident and draft its runbook

```yaml
kata_id: 8.W.4
consumes_from: 8.W.2
dependency_fallback: artefacts/800-wide/_fallbacks/8.W.2.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** diagnosing a production incident from symptoms and logs with ranked hypotheses, then drafting the runbook entry a first-line engineer would follow next time.

**Tools, cost, and access:**
- Primary tool: your AI chat surface — the EPAM DIAL chat or CodeMie; any general AI chat works.
- If you don't have access: rank the hypotheses and draft the runbook by hand from the symptoms below.

**Challenge.** At 2 a.m. the page says `cart-api` is unhealthy. The job is not to guess — it is to rank the likely causes against the evidence, take the cheapest diagnostic step first, and then write down what you found so the next person (or the T1 agent) does not start from zero. A diagnosis nobody writes down is paid for in full every time the incident recurs.

**Input.** The incident: *"Half of `cart-api`'s pods are in `CrashLoopBackOff`. The events show `OOMKilled`. The crash started 20 minutes after a deploy that added the AI summarise step. Error rate is climbing; latency on healthy pods is rising as they absorb the load."*

> If you skipped K 8.W.2, paste the sample manifest from `artefacts/800-wide/_fallbacks/8.W.2.sample.md` — its missing resource limits are a clue.

**Goal.** One file, `artefacts/800-wide/04-incident-runbook.md`: three ranked hypotheses with the evidence for each, the cheapest next diagnostic step, the fix, and a reusable runbook entry (detection signal → diagnosis steps → fix → rollback → which support tier owns it).

**Superpower moment.** You can take a production page, rank the likely causes against the evidence, and leave behind a runbook the next person can follow without you.

**Steps.**
1. Paste **both** the incident *and* the deployment manifest from K 8.W.2 into your AI tool — the diagnosis is only as good as the evidence you give it. Replace `{{INCIDENT}}` with the **Input** above and `{{MANIFEST}}` with your `02-deploy-manifest.md` (or the fallback sample):
   ```
   Here is a production incident:
   {{INCIDENT}}

   And here is the deployment manifest for the affected service:
   {{MANIFEST}}

   Give three ranked hypotheses for the root cause. For each, cite the evidence
   (from the incident or the manifest) and the cheapest next step to confirm or kill it.
   ```
2. Push back on any hypothesis with no evidence — `OOMKilled` after a memory-hungry new step points hard at a missing/too-low memory limit, not a network blip.
3. Name the immediate mitigation (roll back the deploy — the pipeline from K 8.W.3 should make this one step) and the durable fix (set the right resource limits — the gap K 8.W.2 flagged).
4. Write the runbook entry in five rows — detection, diagnosis, fix, rollback, owning support tier — and save to `04-incident-runbook.md`.

**Tips:**
- Jumping to a fix before ranking causes — write the three hypotheses first; the cheapest confirming step usually settles it.
- A runbook with no detection signal — if it doesn't name the alert or symptom that starts it, the next person won't find it in time.
- Assigning every step to T3 — the recovery (roll back, bump the limit) is a T2 runbook step; reserve T3 for the code change.

**Outcome.** You can diagnose a production incident with ranked hypotheses and leave a runbook that lets a lower support tier handle the recurrence.

**Links.**
- Wide Theory → Block 4 — What stops it when it fails (**800-INFRA-OPER:Wide:Theory**, curriculum repo: `./modules/800-infra-oper/800-wide-theory.md`)
- Wide Theory → Block 5 — Supporting it after release (**800-INFRA-OPER:Wide:Theory**, curriculum repo: `./modules/800-infra-oper/800-wide-theory.md`)

---

##### Kata K 8.W.5 — Cost the app for a month and set a cap

```yaml
kata_id: 8.W.5
consumes_from: 8.W.1
dependency_fallback: artefacts/800-wide/_fallbacks/8.W.1.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** tasking an agent to estimate and attribute an app's monthly running cost — cloud rent plus metered AI calls — then checking its numbers and setting the gateway cost cap.

**Tools, cost, and access:**
- Primary tool: your one agentic dev tool (to compute and write the file) — a calculator works too.
- Reference price list: your cloud provider's instance pricing + [OpenAI pricing](https://openai.com/api/pricing) or [Anthropic pricing](https://claude.com/pricing) — free, no account.
- If you don't have access to a coding agent: do the multiplications in a spreadsheet or by hand.

**Challenge.** Cloud cost is rent plus a meter. The rent (compute, database, load balancer) is roughly flat; the AI meter scales with traffic and is where the surprises live. Team A in the theory discovered an $18,000 month from an uncapped AI loop. The estimate an agent drafts in seconds would have caught it — your job is to check the agent's math and set the gateway cap that bounds it.

**Input.** The cost profile (paste this to your tool):

| Item | Value |
|---|---|
| Cloud rent | 3 pods + 1 Postgres + 1 Redis + 1 load balancer ≈ $1,500 / month (flat) |
| AI input tokens / call | 1,200 (system + cart contents) |
| AI output tokens / call | 200 |
| AI calls / month | 3,000,000 |
| AI price | $2.50 / M input · $10 / M output (verify against the current list) |

> If you skipped K 8.W.1, paste the sample stack map from `artefacts/800-wide/_fallbacks/8.W.1.sample.md` for the component list.

**Goal.** One file, `artefacts/800-wide/05-cost-estimate.md`, with the agent's line-by-line breakdown (which you check), the monthly total split into **cloud rent** and **AI meter**, the team that owns the spend, a *ship / ship-with-mitigation / reject* line against a threshold, and the **gateway cost cap** you would set (at EPAM, the DIAL budget limit).

**Superpower moment.** You can put a defensible monthly dollar figure on any app — and name the cap that stops the meter running away.

**Steps.**
1. Paste the cost profile into your tool and have it compute and show each line. Replace `{{COST_PROFILE}}` with the **Input** table above:
   ```
   Here is a monthly cost profile for a cloud-hosted service:
   {{COST_PROFILE}}

   Compute and show each line: cloud rent (flat), AI input (tokens × calls × price/1M),
   AI output, and the monthly total. Keep cloud rent and the AI meter as separate subtotals.
   ```
2. Check the agent's math by hand on one line — `3,000,000 × 1,200 × $2.50/M` is ~$9,000 input alone, so a total under $5,000 means the agent dropped the volume.
3. Split the total: how much is sticky cloud rent, how much is the AI meter that scales with traffic? Name the **attribution owner** — the feature's team and P&L, not "the platform team".
4. Write the recommendation and set the **gateway hard cap** (e.g. "cap AI spend at $12,000/month, alert at $9,000") so the loop that hit Team A can't recur. Save to `05-cost-estimate.md`.

**Tips:**
- A total that "feels small" — recheck the AI volume; per-call cost hides the scale until you multiply by calls/month.
- Lumping cloud and AI into one number — they behave differently; the split is what tells you whether an overspend is rightsizing or a runaway meter.
- A cap with no alert below it — set the alert under the cap, or the first you hear of it is a hard refusal in production.

**Outcome.** You can task an agent to estimate an app's monthly cost, check its numbers, split rent from meter, and set the gateway cap that bounds the AI spend.

**Links.**
- Wide Theory → Block 3 — What it costs to run (**800-INFRA-OPER:Wide:Theory**, curriculum repo: `./modules/800-infra-oper/800-wide-theory.md`)
- [OpenAI pricing](https://openai.com/api/pricing) · [Anthropic pricing](https://claude.com/pricing)

---

##### Kata K 8.W.6 — Assemble the readiness-and-support brief

```yaml
kata_id: 8.W.6
consumes_from: 8.W.5
dependency_fallback: artefacts/800-wide/_fallbacks/8.W.5.sample.md
```

**Time:** ~15 min | **Difficulty:** Beginner
**Audience:** all learners
**Micro-skill:** assembling the prior artefacts into a one-page brief that answers the questions deciding whether an app is ready to operate and support.

**Tools, cost, and access:**
- Primary tool: your AI chat surface — the EPAM DIAL chat or CodeMie — plus a text editor.
- If you don't have access: assemble the brief by hand from the five prior files.

**Challenge.** The stack map, the manifest audit, the pipeline audit, the runbook, the cost — they only matter if someone acts on them. The deliverable a security or delivery lead can use is one page that answers six questions and flags the ones nobody can answer yet, because an unanswered question is the actual finding.

**Input.** Your files `01`–`05` from this series. The six readiness questions: how it deploys and rolls back · who gets paged · what's monitored · per-month cost and the cap · the kill-switch · which support tier owns the top two ticket types.

> If you skipped K 8.W.5, paste the sample cost estimate from `artefacts/800-wide/_fallbacks/8.W.5.sample.md`.

**Goal.** One file, `artefacts/800-wide/06-readiness-brief.md` — a one-page **Cloud Operations & Support Pack** readout: the deploy/rollback path, the top failure and its runbook, the monthly cost and cap, the weakest maturity dimension with the file that evidences it, the T1–T3 support handover for the top tickets, and the six questions answered or flagged `UNKNOWN — owner needed`.

**Superpower moment.** You can hand a one-page brief to a security or delivery lead that says, for any app, how it deploys, what it costs, how it fails, and who supports it — and what nobody can yet answer.

**Steps.**
1. Pull the headline from each prior file: deploy/rollback (02, 03), top failure + runbook (04), monthly cost + cap (05), on one page.
2. Answer the six questions for your service from your artefacts. Where the answer is not in your files, write `UNKNOWN — owner needed` — do not invent it.
3. Add a **T1–T3 support handover** line: for the top two ticket types, name the tier that should resolve each and the playbook or runbook it follows.
4. Score the maturity row: name the weakest of the five dimensions, the file from `01`–`05` that evidences that score, and the **one agent you would spec to move it** (Block 6 maps dimension → agent). A dimension you cannot evidence is scored `UNKNOWN`, not L2.
5. Write a two-line verdict: is this app ready to operate and support, and what is the one blocker? Save as `06-readiness-brief.md` — this is the carry-forward into the Security and Delivery & Project Management modules.

**Tips:**
- Filling every answer with a guess — an honest `UNKNOWN — owner needed` is the most valuable line in the brief; it names the next conversation.
- A brief that restates the five files — compress to one headline each; the reader has two minutes.
- A maturity score with no file behind it — that is the workshop answer this module exists to replace; cite the artefact or write `UNKNOWN`.
- No verdict — end with "ready / not ready, because…"; a brief with no call is a status update.

**Outcome.** You can assemble a Cloud Operations & Support Pack brief and run the readiness conversation that decides whether an app is safe to operate and support.

**Links.**
- Wide Theory → Block 6 — the per-role readiness questions (**800-INFRA-OPER:Wide:Theory**, curriculum repo: `./modules/800-infra-oper/800-wide-theory.md`)
- Security module — consumes this brief (**900-SECURITY:Index**, curriculum repo: `./modules/900-security/900-index.md`)

---

#### Optional appendix — see one container run (no account, ~15 min)

This is **optional** and not graded. It exists only to remove the mystery from "the cloud": you run a real container and open its live URL, with no cloud account, no credit card, and automatic teardown.

- **Tool:** [Google Cloud Shell](https://docs.cloud.google.com/shell/docs) — a Google account, no billing, no card; a container engine (Docker Engine) is pre-installed. To use Podman instead: `sudo apt-get install -y podman`. Fallback: [GitHub Codespaces](https://github.com/features/codespaces).
- **Why Podman matters on your own machine:** Docker *Desktop* needs a paid licence at EPAM's size; **Podman** is open-source and free for commercial use — the house default. (The pre-installed Docker *Engine* here is the free CLI, so this one-off is fine either way.)
- **Steps:** (1) open Cloud Shell; (2) run a hello-world web container on port 8080 (`docker run -p 8080:80 …` or `podman run …`); (3) click **Web Preview → port 8080** and open the live URL; (4) close the tab — the sandbox tears itself down on timeout.
- **The point:** a deployed container is a process on a machine behind a URL — nothing more. Running it once retires "the cloud" as a mystery; it does not change your maturity score (adoption does, not provisioning).

---

### What you walk out with

By the end of the six katas, `artefacts/800-wide/` holds the **Cloud Operations & Support Pack** for your chosen service: a cloud stack/ownership map (`01`), a deployment manifest with a fresh-session audit (`02`), a CI/CD workflow with a supply-chain audit (`03`), an incident diagnosis with a drafted runbook (`04`), a monthly cloud + AI cost estimate with a cap (`05`), and the one-page readiness-and-support brief (`06`). None of it needed a cloud account, Docker, or `kubectl` — only your AI surface, a price list, and the discipline to ask what a green dashboard cannot tell you. This pack carries forward into the Security module (which threat-models it) and the Delivery & Project Management module (which reports on its cost and readiness).
