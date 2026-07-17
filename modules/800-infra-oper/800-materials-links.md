## 2 — Materials and Links

### Required Materials

- The cloud-floor mental model and the deploy assembly line (container → deployment manifest → CI/CD pipeline → one-click rollback) — the wide theory file.
- The support tiers (L1 · L1.5 · L2 · L3) and the post-release support loop (incident & request management · hypercare · operational improvement) — the wide and deep theory files.
- The seven runtime bounds vocabulary (time budget · cost cap · retry cap · checkpointing · fallback · circuit breaker · kill-switch).
- The three classical observability signals (metrics · logs · traces), plus the per-request cost and response signals the gateway adds for an AI workload.
- **EPAM AI DIAL** — the open-source, vendor-agnostic AI gateway: access control, per-team cost caps, and usage analytics for LLMs and agents ([dialx.ai](https://dialx.ai/); EPAM staff at [chat.lab.epam.com](https://chat.lab.epam.com/)). Built on in Wide Kata 8.W.5 (cost) and Deep Kata 8.D.2 (cost-guardian).
- The **EPAM AI SDLC Maturity framework** — the five dimensions (AI Capabilities · Reusability · AI Champions · Performance Tracking · Daily Active Users) scored L1–L3 — on [EPAM LEAP](https://leap.epam.com/sp/ai-maturity-program/framework). Assessed in the readiness brief (Wide Kata 8.W.6).
- The running-cost estimation method (Wide Kata 8.W.5) — cloud rent plus tokens/call × calls/month × published per-million price.
- The four-artefact release bundle definition (model snapshot + prompt version + retrieval index version + eval-suite version) — for the Deep release-lifecycle topic.
- The Honest README template — what an artefact *does*, *doesn't*, and *would need* to harden.

### Internal Knowledge

- Your team's allow-list of agentic dev tools (Claude Code, Cursor, GitHub Copilot, EPAM DIAL — whichever your project has approved). EPAM DIAL is the EPAM-owned general-AI gateway used as the first AI option for gateway routing, cost attribution, and observability work in this module's katas; confirm allow-list status against your data-class matrix before pasting any non-public material.
- The data-classification rule for AI surfaces — per EPAM's *Acceptable use of AI at EPAM* guidelines, DIAL is approved for public and generally-available-confidential EPAM data; strictly confidential data and PII require approval, and client data requires the MSA/SOW to permit AI plus formal client approval.
- **[`mrg-platform/`](./materials/seed-repos/mrg-platform/)** — Kubernetes manifests for the MRG platform namespace: `recommendation-api`, `support-ticket-summary`, the mock vLLM metrics server, and the Prometheus rules + Grafana dashboard (including the `ticket-summary-latency-14x-burn` alert and `Row 1 — p95 TTFT` panel). Used in Deep katas K 8.D.1, K 8.D.4, and K 8.D.5. The Wide series needs no repo, cloud account, or container runtime; it runs on your AI surface plus a text editor.
- **[`mrg-infra-seed/`](./materials/seed-repos/mrg-infra-seed/)** — Terraform module for the MRG platform (AWS provider 5.31, pre-migration state) with three intentional plan-clean defects. Used in Deep katas K 8.D.6 (patch-and-release) and K 8.D.7 (IaC audit). Includes `CHANGELOG-aws-provider.md` with the 5.35 breaking-change migration table the patch agent reads. The Wide series needs no repo, cloud account, or container runtime; it runs on your AI surface plus a text editor.

🏛 **EPAM perspective.** [EPAM DIAL](https://chat.lab.epam.com/) is EPAM's open-source, vendor-agnostic AI gateway (EPAM staff sign in at `chat.lab.epam.com`); it is the first-choice AI surface for the gateway-routing, cost-cap, and observability katas in this module, and the place your model-tier routing and audit trail can live.

### External References (Optional)

- [Google SRE Book / Workbook](https://sre.google/books/) — canonical SLO, error-budget, alerting-on-SLOs material.
- [DORA Four Keys](https://dora.dev/) — delivery health metrics.
- [OpenGitOps](https://opengitops.dev/) — the four GitOps principles.
- [The Twelve-Factor App](https://12factor.net/) — the baseline for an app that runs cleanly on a cloud platform.
- [Google SRE — Managing Incidents](https://sre.google/sre-book/managing-incidents/) — incident, request, and post-release support practice (the L1–L3 escalation, runbooks, hypercare).
- [DIAL documentation](https://docs.dialx.ai/) — the EPAM open-source AI gateway: access control, cost limits, usage analytics, and provider routing.
- [OpenTelemetry](https://opentelemetry.io/docs/) — the metrics/logs/traces instrumentation contract (incl. the [GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) for an AI workload).
- [LiteLLM](https://docs.litellm.ai/), [KEDA](https://keda.sh/), [Grafana](https://grafana.com/docs/) — the OSS surfaces the **Deep** kata series exercises (a local gateway stand-in, autoscaling, dashboards).
- [OpenAI pricing](https://openai.com/api/pricing) · [Anthropic pricing](https://claude.com/pricing) — published price lists for the Wide cost kata (8.W.5). Free, no account.
- [Podman](https://podman.io/) — open-source, commercial-use-free container engine (the Docker Desktop alternative, which is paid at EPAM's size); used only in the optional Wide "see it run" appendix.
- [Google Cloud Shell](https://docs.cloud.google.com/shell/docs), [GitHub Codespaces](https://github.com/features/codespaces) — no-account, no-credit-card, ephemeral sandboxes for that optional appendix.

### Reference Cases and task menu

**Pick one subject and stay on it across every kata and the Final Kata** — the carry-forward chain only works if your artefacts compound on the same project. **First choice is always your own current project.** Otherwise pick a standard reference case — **Case A (Meridian Retail Group / MRG)** or **Case B (Kepler Insurance)**. The katas are written to run on whichever you pick; the worked examples throughout this module use Case A (MRG) as the illustration, so substitute your own service names if you are on your project or Case B.

- **Case A — Omnichannel Commerce Platform for a Global Retailer (Meridian Retail Group / MRG).** *The illustration this module's worked examples use.* A 22-country headless commerce build (commercetools, Apollo GraphQL, EKS, Kafka, Next.js, React Native) with a strangler-fig rollout against a legacy SAP ERP and six regional CRMs. The katas use the MRG `cart-api` / `recommendation-api` / `support.ticket-summary` services. Best when your project resembles a high-traffic, multi-region, customer-facing platform with a mix of services and AI features at checkout, search, and support.
- **Case B — Cloud-to-Cloud Migration of 50 Legacy Applications.** *Acceptable alternative for regulated-migration-shaped projects.* A regulated-industry migration with claims-processing SLOs, SOX-audit trail requirements, compliance governance, and observability gaps post-cutover — a fit for ops/SRE work on a heterogeneous estate: capacity planning under SLA pressure, IaC across many services, and agent-assisted patching.

Full case details (scenario, stakeholders, scope, constraints, sample inputs): **Reference Cases** (Learn portal or curriculum repo: `./modules/001-reference-cases.md`).

#### Role-specific task menu

When a kata asks you to "name a real, recurring task," pick from this menu — these are tasks the Infrastructure & Operations role would actually handle on each case.

**Case A — recurring tasks for this role:**
- Author the Helm chart and `cart-api` Kubernetes manifests for one Phase 1 microservice, with cost-attribution labels.
- Draft the GitHub Actions workflow that builds, scans, and signs the `cart-api` image, then promotes it to staging.
- Configure the EPAM DIAL / LiteLLM gateway for the AI recommendations feature (model tier per squad, soft/hard cost caps, usage analytics, audit trail).
- Wire the three observability signals (metrics, logs, traces) for `cart-api` into the platform Grafana, with one SLO burn-rate alert.
- Define the L1–L3 support tiers and the first-line playbook for the top two `cart-api` ticket types, and set the hypercare window for the next release.
- Stand up the autoscaling-decision agent for the `recommendation-api` against load signals (queue depth, latency, token throughput), then run a tabletop drill on the *latency spike* runbook with the incident-and-support commander agent as first responder, ending in an L1 support note.

**Case B — recurring tasks for this role:**
- Inventory the IaC across 50 legacy apps and produce the migration prioritisation matrix (an agent reads the seed repos and proposes the order).
- Draft and review the per-app Terraform plan for cutover, with `moved` blocks and a clean `plan` diff.
- Define the SLO + burn-rate ladder for the claims-processing service post-cutover.
- Stand up the cost-guardian agent across the 50-app estate with per-team attribution.
- Stand up the patch+release agent that reads release notes, greps call sites, and drafts the migration PR for breaking dependency bumps.
- Run a tabletop drill on the *post-cutover observability gap* runbook with the observability-synthesis agent acting as first responder.
