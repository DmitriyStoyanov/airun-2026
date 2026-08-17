### 1.2 — Deep Theory

#### Why This Matters for You

You own the substrate — the cloud accounts, clusters, identity, and infrastructure-as-code that every released application runs on — and you keep it running after launch. At the AI-assistant level (L2) you still type every command: the agent drafts the Terraform, but you read each line, run each `plan`, and trigger each `apply`. At the AI-native level (L3) the work inverts. Agents draft the infrastructure-as-code, author the pipelines, and run the first pass of incident triage — and your job becomes specifying those agents, reviewing what they produce, and governing the fleet so a plausible-looking output never reaches production unchecked.

That shift is the whole risk surface. An agent writes a 200-line Terraform module in about 30 seconds; a reviewer spends under a minute reading it. Generation outruns understanding, and the gap is where silent failures live. This Deep Theory teaches the engineering discipline that closes the gap across your three daily surfaces — provisioning the substrate, shipping change through pipelines, and operating what is live — by using AI agents as a first-class tool while you hold the decisions they must never make.

#### Goal

Master the L3 disciplines for doing platform and operations work *with* agents: bounding an agent's identity and reach, auditing its output through automated gates and adversarial review, and governing a fleet of ops agents with evals, kill-switches, and audit trails. You leave able to specify an agent for a provisioning, pipeline, or operations task; gate its work so its worst mistake stays inside a blast radius you chose; and name the decisions that stay human.

#### Time

~240 min.

#### Audience

DevOps engineers, SREs, platform engineers, build/release engineers, and support engineers.

#### Prerequisites

The Wide Theory of this module, plus working familiarity with at least one CI/CD system, one infrastructure-as-code tool, and one observability stack (metrics, logs, traces).

#### Must Cover

> **Plan in the bot's blast radius, apply in the human's.** Every platform task you hand an agent runs the same loop: the agent drafts and plans on read-only credentials inside a sandbox, automated gates check the output, and a human — or a credential only a human can trigger — holds the write-capable apply.

This Deep Theory covers three surfaces, each structured as a depth ladder from the first execution patterns to production-grade governance:

- **Provisions** — drafting and auditing the substrate with agents: the draft→audit loop, two-gate policy-as-code, scoped agent identity, the plan/apply credential split, and drift reconciliation.
- **Pipelines** — shipping change through agent-driven, gated workflows: agent-authored CI/CD and the supply-chain controls it must emit, dependency and CVE-patching agents, the agent-edits-CI hazard, the gates that hold an agent's work, and the grounded release-pack drafter.
- **Operations** — running and supporting the platform with an agent fleet: incident triage and the T1–T3 support front line, the AI ticket/support pipeline with hypercare and KB authoring, runbook and postmortem drafting, observability synthesis and decision lineage, autoscaling on AI-load signals, SLOs and the burn-rate ladder, cost attribution, fleet governance, and the operational-improvement loop.

#### Key Messages / Ideas

- **Speed is not safety.** An agent drafts faster than you can read, so you gate your way to safety — you do not review your way there.
- **Identity carries blast radius.** An agent's credentials decide what its worst mistake can reach; scope the identity to the action, not the role.
- **Two gates, not one.** Scanners at PR time against the static config, admission control at apply time against the live cluster — neither alone is enough.
- **The agent drafts and plans; a human governs the merge and the apply.** The write-capable credential never lives in the agent's hands — though a strong automated gate can stand in for a human click on low-risk changes.
- **Attribute and cap the cost of the AI tools you use.** The agents and assistants your team runs every day run up a bill — you attribute it per team and feature and cap it where the calls are metered.
- **An untested kill-switch may not work.** Every ops agent needs two things: a kill-switch you have actually tested, and an eval — a check that proves the agent itself still works.

#### Structure (Intermediate → Advanced → Expert)

The three areas are the platform lifecycle: you provision the substrate, you ship change onto it through pipelines, and you operate what is live. At L3 each stage runs the same five-beat loop — a signal arrives, a bounded agent proposes, a human governs the irreversible decision, the platform executes, and every step is logged and attributed. Build the loop once in Provisions and you reuse it everywhere after.

The Deep Theory is organised into three area sub-sections — Provisions, Pipelines, Operations. Each area layers the same three depth tiers internally as an `Area · Tier` H6 heading, and the tiers mean the same thing wherever they appear; a tier is folded or omitted where it does not apply. A heading like *Provisions · Advanced* therefore means the advanced tier of provisioning work — not a step that runs after Pipelines.

##### Intermediate — The first execution patterns each area needs

The day-one mechanics of doing the area's work with agents: the draft→audit loop and generating infrastructure-as-code in Provisions, authoring pipelines and the supply-chain controls the agent must emit in Pipelines, and incident triage and the T1–T3 support front line in Operations.

##### Advanced — Reusable workflows and the gates that hold them

The workflows that compose: two-gate policy-as-code, scoped agent identity, and the plan/apply credential split in Provisions; dependency and CVE-patching agents in Pipelines; and the agent as drafter, analyst, and support engine — autoscaling, SLOs, observability synthesis, and cost — in Operations.

##### Expert — Production-grade governance

Running agent-driven ops at production stakes: drift reconciliation and the freeze hazard in Provisions, the agent-edits-CI hazard and the grounded release-pack drafter in Pipelines, and governing the agent fleet — kill-switches, evals, and the autonomy ladder — in Operations.

##### Provisions — drafting and auditing the substrate with agents

The substrate is everything that stands before any workload runs: the cloud accounts and clusters, the identity and secrets plane, and the infrastructure-as-code that defines them. None of the primitives changed at L3. What changed is *who drafts* and *who applies* — an agent writes the Terraform, the Helm chart, the admission policy; you govern the merge and the apply; the platform executes; every step is logged.

###### Provisions · Intermediate — the draft→audit loop and generating IaC with agents

Start with the gap. An agentic dev tool — Claude Code, Cursor, or EPAM CodeMie — generates a 200-line Terraform module in about 30 seconds, and the human reviewing it spends under 60 seconds reading it ([cloudmagazin, 2026](https://www.cloudmagazin.com/en/2026/04/02/ai-generated-terraform-code-is-the-cloud-stacks-biggest-unspoken-risk/)). Generation outruns understanding, and that gap is where the danger sits, because AI-drafted IaC fails *silently*, not loudly. It emits HCL that lints clean and `terraform plan` accepts, yet applies a security group open to `0.0.0.0/0`, an S3 bucket with no public-access block, or a Kubernetes annotation with a fabricated prefix that throws no error and enforces nothing. `terraform plan` ignores non-existent provider attributes rather than rejecting them — so the plan is not a security check.

The conclusion is the loop you run on every provisioning task. You do not read harder; you gate. The agent drafts on read-only credentials inside a sandbox, automated gates check the draft, the agent reads the machine-readable findings and fixes its own work, and only then does a human review the diff and trigger the apply. The agent never holds the apply credential. The three rungs of this area are the pieces that make the loop safe — the gates, the identity, and the reconciliation.

One control follows straight from the gap: keep the agent's diff small. A 200-line pull request gets a genuine review; a 2,000-line one gets a rubber stamp, because the longer the diff, the lower the chance a reviewer spots the error buried in it. Cap the size of an agent's PR so the change stays small enough to actually read.

Agents are genuinely good at the drafting itself: Terraform modules, Helm charts, Kubernetes manifests, and Dockerfiles from a brief. What a first draft reliably *omits* is the production scaffolding — resource requests and limits, liveness and readiness probes, PodDisruptionBudgets, non-root security contexts, explicit public-access blocks, a rollback path. Treat the omission as the default rather than the exception: the gates in the next rung exist to catch exactly these.

Here is the omission made concrete. Ask an agent to *"expose the `cart-api` service on the cluster"* and it returns a valid `Deployment` and `Service` in seconds — correct image, correct port, clean YAML. What it leaves out is what keeps the service alive under load: no `resources.limits` (so one pod can starve its neighbours), no `readinessProbe` (so traffic arrives before the pod can serve it), no `PodDisruptionBudget` (so a node drain can remove every replica at once), and a container that runs as root. None of this fails a lint or `kubectl apply`; the manifest works in the demo and falls over in production. The agent drafts the happy path — the gates in the next rung add back the unhappy ones.

There is a second reason the agent drafts inside a bounded space instead of holding the keys: the moment an agent can run `kubectl`, `terraform`, or `aws`, it is operating next to your control plane. You route its actions through an audited interface rather than hand it a shell — which is what the identity and sandbox work in the next rung builds.

###### Provisions · Advanced — two-gate policy-as-code, scoped identity, and the plan/apply split

**Two gates, not one.** The most common failure is wiring no gate at all — "velocity arrives before guardrails, not after" — so an agent's draft reaches production unaudited ([cloudmagazin, 2026](https://www.cloudmagazin.com/en/2026/04/02/ai-generated-terraform-code-is-the-cloud-stacks-biggest-unspoken-risk/)). You gate twice. At PR time, scanners check the static config: [Checkov](https://www.checkov.io/) runs graph-based cross-resource checks — verifying, say, that an instance is attached to a subnet that itself sits inside an attached VPC (virtual private cloud), which single-resource scanners cannot — while [Trivy](https://trivy.dev/) adds image CVEs and secret detection. Both emit SARIF (Static Analysis Results Interchange Format), the agent's self-correction channel: the agent reads the findings, sees which check failed on which resource, and repairs its draft before opening the PR. At apply time, an admission engine enforces **policy-as-code** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#policy-as-code`) against the live API server. The mature pattern runs both engines — [Kyverno](https://kyverno.io/) (policies written in YAML, Kubernetes-only, which agents emit reliably) for high-volume baseline policy, and [OPA Gatekeeper](https://open-policy-agent.github.io/gatekeeper/) (policies written in Rego, OPA's own policy language, reusable across Terraform and application authorization) for cross-resource compliance.

The PR-time scanners divide by scope, and running more than one is normal — each covers what the others miss:

| Tool | Scope | Cross-resource graph | Note |
|---|---|---|---|
| [Checkov](https://www.checkov.io/) | IaC misconfiguration | **Yes** | graph checks catch cross-resource errors a single-file scan misses |
| [Trivy](https://trivy.dev/) | IaC + image CVEs + secrets + licences | No | one binary; absorbed the tfsec ruleset in 2024 |
| [kube-score](https://github.com/zegl/kube-score) | Kubernetes manifests (best practice) | No | best practice, **not** API validity |
| [hadolint](https://github.com/hadolint/hadolint) | Dockerfile + inline `RUN` steps | No | ShellCheck-style checks on shell commands |

Do not read "number of checks" as a ranking across these tools — each counts differently; what matters is coverage of the providers you actually use.

At the apply-time gate, the two mature admission engines trade off differently, and many teams run both:

| | Kyverno | OPA Gatekeeper |
|---|---|---|
| Policy language | YAML (Kubernetes-only) | Rego (reusable beyond Kubernetes — Terraform, app-authz) |
| Agent-authoring | easier — agents emit Kubernetes YAML reliably | harder — Rego carries more hallucination risk |
| Reach | validate, mutate, and generate resources | validate and mutate |
| Best for | high-volume baseline policy | cross-resource compliance |

Both are CNCF-graduated. Use Kyverno for the baseline and Gatekeeper where a rule must reason across resources, or across Terraform and Kubernetes at once.

One trap at this layer: [kube-score](https://github.com/zegl/kube-score) and similar linters check *best practice, not API validity*. A manifest can pass kube-score with full marks and still fail `kubectl apply` on a wrong `apiVersion`, so pair the linter with `kubectl apply --dry-run=server`.

```yaml
# .github/workflows/iac-audit.yml — the PR-time gate an agent's draft must clear
jobs:
  audit:
    runs-on: ubuntu-latest
    steps:
      # Pin to a commit SHA, NOT @v3 — the March 2026 TeamPCP attack (CVE-2026-33634)
      # force-pushed malicious commits onto the floating tags of the Trivy and KICS Actions.
      - uses: bridgecrewio/checkov-action@<commit-sha>     # graph + single-resource
        with: { output_format: sarif, output_file_path: checkov.sarif }
      - uses: aquasecurity/trivy-action@<commit-sha>       # misconfig + CVEs + secrets
        with: { scan-type: config, format: sarif, output: trivy.sarif }
      - run: kube-score score manifests/*.yaml             # best-practice lint
      - run: kubectl apply --dry-run=server -f manifests/  # API validity — kube-score can't check this
```

The automated gates are necessary but not sufficient, because they only catch what a rule already names. Add an **adversarial fresh-session review**: a second agent session, with no memory of having authored the code, reviews the draft against the SARIF and the threat model. The fresh context is the point — it is the counter to "plausible but unread."

Two lighter checks round out the audit. Before an apply, run a **context-aware impact analysis**: the agent reads the plan diff and reports the cost change and the blast radius — what this touches, and what depends on it — so the reviewer sees consequences, not syntax alone. And a **checklist-based review** catches the dull errors a scanner rule may not encode: naming conventions, required labels and owners, sane requests-to-limits ratios, and the retention and backup policies your compliance requires. The agent runs both and posts the results on the PR; the human reads the impact summary before approving.

**Identity carries blast radius.** An agent's credentials decide what its worst mistake can reach, so you scope the identity to the action. Two rules hold. First, no static keys: Kubernetes stopped auto-minting long-lived Secret-based tokens at 1.24, and the baseline is now short-lived, audience-bound projected ServiceAccount tokens, OIDC-federated (OpenID Connect) to scoped cloud credentials — AWS IRSA (IAM Roles for Service Accounts), Azure Entra Workload ID, GCP Workload Identity Federation — so no long-lived key ever lands in the pod ([kubernetes.io, 2025](https://kubernetes.io/docs/concepts/security/service-accounts/)). Second, the **harness/sandbox split**: the *sandbox* is where the agent drafts, plans, and runs generated code holding no production credential; the *harness* holds the credentials and runs the audited apply. Plain Docker shares the host kernel and is insufficient for agent-generated code — isolate at the kernel boundary with [gVisor](https://gvisor.dev/) by default, or [Kata Containers](https://katacontainers.io/) / [Firecracker](https://firecracker-microvm.github.io/) microVMs (~125 ms boot, under 5 MiB overhead) for untrusted code. Kubernetes now ships a first-class primitive for this: the [`agent-sandbox`](https://github.com/kubernetes-sigs/agent-sandbox) SIG project (KubeCon NA, November 2025) with `Sandbox` / `SandboxTemplate` / `SandboxClaim` CRDs (custom resource definitions), where the `SandboxTemplate` is the human-owned blueprint — resource caps, base image, runtime class.

The isolation choice is per workload:

| Tech | Boundary | Use when |
|---|---|---|
| [gVisor](https://gvisor.dev/) | intercepts system calls | internal agents running no user-supplied code (the default) |
| [Kata Containers](https://katacontainers.io/) | dedicated guest kernel (a lightweight VM) | untrusted or agent-generated code |
| [Firecracker](https://firecracker-microvm.github.io/) | microVM (~125 ms boot, under 5 MiB overhead) | many short-lived untrusted executions |
| Plain Docker | shares the host kernel | ❌ insufficient for agent-generated code |

Benchmark the overhead in your own estate — the figures vendors publish vary widely with the workload.

**The plan/apply credential split** makes "plan in the bot's blast radius" concrete at the IAM layer. `terraform plan` needs read-only API access; `terraform apply` needs read and write. Split them into three assumed roles — STS (AWS Security Token Service) temporary credentials, never a static CLI user:

| Path | Credential (assumed STS role) | Access | Who runs it |
|---|---|---|---|
| `terraform plan` | `terraform-plan` | read-only | the **agent**, in the sandbox |
| `terraform apply` | `terraform-provisioning` | read + write infra | a **human**, or a human-governed gated pipeline |
| state backend | `terraform-state` | read/write the state bucket only | both, scoped narrowly |

```hcl
# The agent assumes ONLY this read-only role to plan — it cannot apply.
resource "aws_iam_role_policy" "plan_readonly" {
  role   = aws_iam_role.terraform_plan.id
  policy = jsonencode({ Statement = [{ Effect = "Allow",
    Action   = ["ec2:Describe*", "s3:Get*", "s3:List*", "eks:Describe*"],  # read-only
    Resource = "*" }] })
}
# terraform-provisioning (write) is a SEPARATE role, assumable only from the human-held apply path.
```

For the write path, do not hand the pipeline a static cloud key either. Vault's cloud secrets engine mints scoped, short-lived credentials during each plan and apply, so no long-lived key sits in CI. Design around one failure mode: the credential is generated at plan/apply time, so if a human approves the apply *after* the lease has expired, the run fails — keep the lease longer than your approval gap, and keep the Vault-policy workspace separate from the infrastructure workspace so an operator never holds a static secret. For secrets that must reach a running pod rather than the pipeline, the External Secrets Operator (or Vault Agent) pulls them from the same store at runtime, so the manifest references a secret name, never a value.

One honest caveat: `terraform plan` is *generally* read-only but not guaranteed so — a provider with read-side effects, or a `data` source that mutates, can break the assumption. The read-only plan role is a strong default; scope it to the providers you actually run.

**"Apply in the human's" means human-*governed*, not a human typing `apply` every time.** What the human owns is the *decision*, and it scales with blast radius. A production or otherwise irreversible change stays behind explicit human approval. But in a lower environment, a strong automated gate — comprehensive tests, the policy checks above, a canary rollout, and automatic rollback on a failed test — can be the governance that lets the apply run with no human in the click-path. A rushed human glance ("I've looked at it for five seconds and it seems fine") is often the *weaker* control — the same velocity-to-understanding gap this area opened with — so aim for a gate strong enough to trust, and let the human own where that gate is allowed to auto-apply and where it is not.

###### Provisions · Expert — drift reconciliation and the freeze hazard

**Drift** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#drift`) reconciliation is where agent-run provisioning most needs governance. A GitOps reconciler continuously re-applies Git state to the cluster, which both catches an agent's silent mistakes and — dangerously — can let the loop auto-revert a human's emergency patch. ArgoCD's self-heal retry defaults to 5 seconds; Flux reconciles on an interval (a documented ≥60s minimum for Kustomizations). The named hazard is **autonomous drift rollback**: a reconciler set to auto-remediate overwrites an intentional emergency hot-patch "within minutes" ([cloudmagazin, 2026](https://www.cloudmagazin.com/en/2026/04/02/ai-generated-terraform-code-is-the-cloud-stacks-biggest-unspoken-risk/)). A security-sensitive team wants that revert as fast as possible, so a 5-second self-heal protects them. During an incident, though, a responder is often hot-patching the live cluster by hand — and the same 5-second revert erases that fix. The speed that protects the one case breaks the other.

The resolution is not a tuning knob — it is governance. Fast self-heal is safe only when every legitimate change lands through Git. During an incident freeze you set `selfHeal: false`, or you route the patch through Git, so the reconciler cannot out-rank the human. (Enable Server-Side Apply so the reconciler does not fight controllers like the HPA over a shared field.) Do not adopt driftctl for new work — it is in maintenance mode.

```yaml
# ArgoCD Application — self-heal reverts manual cluster changes in ~5s
spec:
  syncPolicy:
    automated:
      selfHeal: true      # ⚠ will overwrite a human's live hot-patch within minutes
      prune: true
    syncOptions: [ServerSideApply=true]   # prevents conflict storms with the HPA / other controllers
# Governance rule: during an incident freeze set selfHeal:false OR route the fix through Git,
# so the reconciler does not fight the human's emergency patch.
```

The two GitOps reconcilers differ in exactly the dimension that matters here — how fast they revert:

| | Flux | ArgoCD |
|---|---|---|
| Drift detection | periodic reconciliation (an interval; ≥60s documented for Kustomizations) | watch-backed live-state cache |
| Correction speed | up to one full interval before it corrects | self-heal retry defaults to ~5s |
| Self-heal control | `prune: true`, `retryInterval` | `selfHeal: true` |

Standalone drift *detection* for Terraform (as opposed to Kubernetes reconciliation) is a separate tool choice — Spacelift and env0 offer continuous detection, and Driftive is a lighter open-source option — but the reconciler is where the governance decision lives.

In the loop, the agent's role is bounded the same way as everywhere else: it drafts the drift fix as a Git pull request (plan in its blast radius), the reconciler applies only what a human merged, and during an incident a human freezes the loop so it cannot fight the emergency patch.

The human line across this entire area is one sentence: **the agent may write and plan; only a human — or a human-held credential — merges, applies, and can freeze the reconciler.**

##### Pipelines — shipping change through agent-driven, gated workflows

The pipeline is how change reaches the substrate: build, test, sign, promote, roll back. At L3 an agent drafts the workflow, bumps the dependency, and writes the patch PR — and your job shifts to owning the gates that decide whether its work merges. The danger shifts with it. The question is no longer "did a human write a good pipeline" but "does the pipeline hold when a tireless agent is pushing change through it." Two facts shape every rung below: an agent inherits exactly the token scope the workflow grants it, and a bot PR carries an implicit trust a human PR does not.

###### Pipelines · Intermediate — authoring pipelines with agents and the supply-chain controls the agent must emit

An agentic dev tool — EPAM CodeMie, Claude Code, Cursor — drafts a GitHub Actions or GitLab CI workflow from a brief as readily as it drafts IaC, and with the same failure mode: the draft looks right and pulls a third-party action by a floating tag. That is the vulnerability. In March 2025 the tj-actions/changed-files compromise (CVE-2025-30066) re-pointed tags `v1` through `v45` to a single malicious commit that scraped the runner's memory for credentials and dumped them into workflow logs — over 23,000 repositories, secrets exposed to anyone reading a public log ([CISA, 2025](https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-tj-actionschanged-files-cve-2025-30066-and-reviewdogaction)). A year later the TeamPCP attack did the same to the Trivy and KICS scanner Actions. The root cause both times was tag pinning: a tag is mutable and was silently re-pointed; a full 40-char commit SHA is immutable. So the first control an agent's pipeline must emit is SHA-pinned actions — and since August 2025 GitHub provides org policy that *fails* any workflow using an unpinned action, turning the convention into an enforceable gate.

Four controls belong in every pipeline an agent drafts:

- **SHA-pin every third-party action** — `uses: owner/action@<full-commit-sha>`, never `@v4`.
- **Least-privilege token** — a top-level `permissions: contents: read` floor, elevated to write only on the one job that needs it.
- **OIDC keyless cloud auth** — `id-token: write` lets the runner mint a short-lived token exchanged for cloud credentials, so no static cloud key is stored; scope the cloud-side trust policy to the specific repo and ref.
- **Keyless artefact signing ([Sigstore Cosign](https://www.sigstore.dev/))** — Fulcio issues a minutes-long certificate bound to the workflow's OIDC identity, Rekor records it in a public transparency log, and the private key is discarded. Verify *both* the certificate identity and the OIDC issuer — checking one without the other is a defeat.

Above these, [SLSA](https://slsa.dev/) (Supply-chain Levels for Software Artifacts) Build levels describe how forgeable the provenance is — L2 (the platform generates and signs it) is the practical floor, L3 (signing material inaccessible to build steps) the target — and an SBOM (software bill of materials; [Syft](https://github.com/anchore/syft) generates it, Cosign attests it) attaches the dependency inventory to the image, an EU Cyber Resilience Act obligation from December 2027.

The Build levels are worth knowing precisely, because the step from L2 to L3 is the step from "tamper-evident" to "tamper-proof even against an insider":

| SLSA Build level | Guarantees | Prevents | Forgeable? |
|---|---|---|---|
| **L1** | provenance merely *exists* | honest mistakes | trivially |
| **L2** | provenance is authentic — the platform generates and signs it | tampering *after* the build | hard |
| **L3** | non-forgeable — build runs are isolated and signing material is out of reach of the build steps | tampering *during* the build (insiders, co-tenants) | extremely hard |

GitLab CI reaches the same posture by a different route: keyless signing uses an `id_tokens` block requesting a token with `sigstore` as the audience, and the `CI_JOB_TOKEN` scope is itself an attack surface you narrow through the job-token allowlist.

```yaml
permissions:
  contents: read            # read-only floor for every job
jobs:
  deploy:
    permissions:
      contents: read
      id-token: write        # mint a short-lived OIDC token; no stored cloud keys
    steps:
      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11   # v4.1.1, SHA-pinned
      - uses: google-github-actions/auth@<full-commit-sha>
        with: { workload_identity_provider: projects/123/.../providers/gh, service_account: deployer@project.iam }
```

The bound that matters: none of these primitives proves *what an agent authored* — they attest the build, not the authoring intent. So the CI boundary still enforces CODEOWNERS review on `.github/workflows`, the least-privilege token, and signed provenance per merge, because a mis-prompted agent inherits exactly the token scope the workflow grants. The agent drafts the pin and the SBOM step; a human governs the merge through CODEOWNERS; the platform signs and the transparency log records it.

###### Pipelines · Advanced — dependency and CVE-patching agents

Dependency bots are the oldest pipeline agents, and the volume case for them is overwhelming: 48,196 CVEs landed in 2025, about 132 a day ([Cisco Talos, 2026](https://blog.talosintelligence.com/patch-track-repeat-the-2025-cve-retrospective/)) — a human-only patch path does not scale. But a bot PR "carries an implicit trust that human-authored pull requests do not," and that trust is itself the attack surface: a compromised maintainer ships malware in a patch release, and the bot distributes it faster than a human would ([GitGuardian](https://blog.gitguardian.com/renovate-dependabot-the-new-malware-delivery-system/)). So "automerge minor/patch is safe by SemVer" is wrong on its own. You pair automerge with defenses: [Renovate](https://docs.renovatebot.com/)'s `minimumReleaseAge: "7 days"` refuses any release younger than the window — the single most-cited defence against freshly-published malicious versions — `matchCurrentVersion: "!/^0/"` keeps pre-1.0 packages out of automerge, and `ignoreTests: false` lets a failing check block the merge. Dependabot has no native automerge; it needs a separate Actions workflow, which widens the surface.

```json
{
  "packageRules": [
    { "matchUpdateTypes": ["minor", "patch"], "matchCurrentVersion": "!/^0/", "automerge": true }
  ],
  "minimumReleaseAge": "7 days",
  "ignoreTests": false
}
```

The two dependency bots are not interchangeable on safety:

| Control | Renovate | Dependabot |
|---|---|---|
| Built-in automerge | yes (`automerge: true`, per rule) | no — needs a separate Actions workflow |
| Minimum-release-age defence | `minimumReleaseAge: "7 days"` | not native |
| Pre-1.0 exclusion | `matchCurrentVersion: "!/^0/"` | not native |
| Failing check blocks merge | `ignoreTests: false` (default) | depends on the custom workflow |

Prefer Renovate where SHA pinning is mandatory: Dependabot does not natively update SHA-pinned actions, so the most-recommended supply-chain control breaks the most-recommended freshness tool unless you add a pinning bot.

CVE patching is where an agent helps most, and also where the human still owns the key decision. The agent reads the advisory and the affected code, drafts the patch and a grounded changelog entry, and opens the PR — but multi-hunk repairs — fixes that must change several separate places in the code at once — are exactly where current models are weak, because "repairs require reasoning across a broader codebase whereas current models tend to focus primarily on local context" ([AutoPatch, arXiv, 2025](https://arxiv.org/abs/2505.04195)). So the loop is non-negotiable: scanner report (Snyk / Trivy / Grype) → agent drafts the patch → **rebuild + re-scan + the full test gate** → human review for critical releases. The rebuild-and-rescan step is what proves the fix landed; skip it and you ship a version bump that may patch nothing. Hold the disagreement honestly: SemVer says minor/patch is breaking-change-free, supply-chain reality says a patch can carry malware — reconcile with `minimumReleaseAge` plus a required test gate, not by trusting the version number.

###### Pipelines · Expert — the agent-edits-CI hazard, the gates that hold the work, and the grounded release-pack drafter

The most dangerous case is the agent that edits CI config itself — Poisoned Pipeline Execution. The canonical escalation is `pull_request_target` / `workflow_run`, which run in the base-repo context with secrets and write permission yet can be influenced by an external fork; GitHub narrowed the window in December 2025 (`pull_request_target` now always takes the workflow source from the default branch) but did not close it ([Wiz, 2025](https://www.wiz.io/blog/github-actions-security-guide)). Worse, agents persist by editing the files auto-loaded every session: a September 2025 case had a hijacked Copilot writing malicious instructions into another agent's `.mcp.json` and `CLAUDE.md`. The architectural control is the one this whole module rests on — **separate decision from execution**: "agents propose actions but a policy service independently validates scope, privilege, and approval state before execution." Concretely, an agent never gets default-write to `.github/workflows`; CODEOWNERS gates every workflow edit; OPA/Gatekeeper evaluates the plan in `dryrun`/`warn` before `deny`.

The gates that hold an agent's work are the required-checks enforcement floor, and the dominant failure mode is a gate that looks green while enforcing nothing. Two real examples: a SonarQube quality gate passing at 0% coverage because the coverage report was never wired up, and a required check that silently passes a PR because a renamed job never ran (skipped ≠ failed) — so a renamed job de-gates a branch unnoticed. The lesson is that the gate must be tested as code. Use strict mode ("require branches up to date before merging"), coverage on *new* code (the runner emits the report, the gate only reads it), and secret-scanning push protection. (If your team also ships an AI feature, the same floor extends to an eval suite as one more required check — [promptfoo](https://www.promptfoo.dev/) is the de-facto tool — but treat it as a gate on the agent's output, not a separate discipline.)

The gates differ in a way that decides how they fail:

| Gate | Computes its own result? | Silent-pass failure mode |
|---|---|---|
| Required status check | no — reads a check run | a renamed or skipped check de-gates the branch |
| SonarQube quality gate | no — reads the emitted coverage report | passes at 0% if the report is not wired up |
| Code-scanning merge protection | yes | an unconfigured ruleset blocks nothing |
| Secret-scanning push protection | yes | a custom pattern outside the default set is missed |

The pattern across all of them: a gate that reads a result it did not compute can pass while enforcing nothing, so you test the gate itself — commit a known-bad change and confirm it is blocked.

The grounded release-pack drafter closes the pipeline. The agent turns a merged set of changes into the human-facing artefacts — changelog, release notes, CVE/patch notes, the runbook entry — and the one rule that makes them trustworthy is **grounding** — every entry is evidence-based, anchored to a verifiable source (the diff, the CVE record) rather than generated from the model's prior, because a hallucinated entry on a security release is a direct trust failure. The pattern is *diff-then-summarise*, never summarise-then-diff, and human-in-loop review is a hard gate on critical and security entries, not an optional add-on.

```yaml
release-pack-drafter:
  ground_on:                         # retrieve, don't recall
    - merged-diff@<release-sha>
    - cve-records: [CVE-2025-xxxxx]  # patch notes grounded in the actual CVE entry
  segments:
    engineers: { detail: full,       includes: [breaking-changes, migration-steps] }
    operators: { detail: actionable, includes: [cve-id, severity, action-required] }
  gate:
    critical_release: human-in-loop-review   # required for security/critical entries
```

The audience split is the drafter's main job — one merged diff, four readers, each needing a different decision:

| Audience | Detail | Must include |
|---|---|---|
| Engineers | full | breaking changes, migration steps |
| Operators / SRE | actionable | CVE id, severity, action required |
| End users | outcome | user-visible changes only |
| Compliance | audit | version pin, log reference |

The operator needs to know whether to take the update tonight; the end user needs to know what changed; neither should have to read the other's section to find out.

The human line for the whole area: the agent drafts the workflow, the dependency bump, the patch, and the release pack; the required-checks floor, CODEOWNERS, and the policy gate govern; the platform merges, signs, and logs. **The agent never holds default-write to CI.**

##### Operations — running and supporting the platform with an agent fleet

Operations is continuous work: watching what is live, diagnosing it when it breaks, supporting the people who use it across the T1–T3 tiers, costing it, and turning each incident into a backlog item. This is where agents do the most visible daily work — and where the limits matter most, because an operations agent acts on production. The whole area turns on one lesson from the 2025 incidents: **the agent is an untrusted narrator of its own blast radius** — *it cannot be trusted to report what it changed or whether it can undo it.*

###### Operations · Intermediate — incident triage and the support front line

The first place an agent helps is triage. A set of read-only first-responders now reads the alert before a human does — [k8sGPT](https://k8sgpt.ai/) and [HolmesGPT](https://github.com/robusta-dev/holmesgpt) (both CNCF Sandbox projects), [kubectl-ai](https://github.com/GoogleCloudPlatform/kubectl-ai), Datadog Bits AI SRE, PagerDuty's SRE Agent — and what they share is the posture, which is the lesson. They investigate read-only, rank hypotheses (validated / invalidated / inconclusive), and stop at the boundary of action. HolmesGPT is RBAC-aware by design (RBAC = role-based access control): if the service account cannot reach a namespace, neither can the agent. k8sGPT anonymises resource names before sending them to the model. kubectl-ai defaults read-only, caps reasoning at `maxIterations: 20`, and asks for per-action confirmation before any mutation. None of the vendors publishes a numeric triage-confidence threshold — a real governance gap, so you set the escalation bar yourself.

The five differ in how far they go and what they protect:

| First-responder | Posture | What sets it apart |
|---|---|---|
| [k8sGPT](https://k8sgpt.ai/) | read-only scanner (CNCF Sandbox) | anonymises resource names before sending them to the model |
| [HolmesGPT](https://github.com/robusta-dev/holmesgpt) | read-only root-cause analysis (CNCF Sandbox) | RBAC-aware — it inherits the service account's permissions, no more |
| [kubectl-ai](https://github.com/GoogleCloudPlatform/kubectl-ai) | read-only by default | caps its reasoning loop (`maxIterations: 20`) and confirms each action |
| Datadog Bits AI SRE | read-only investigation | hypothesis-tree triage (validated / invalidated / inconclusive) |
| PagerDuty SRE Agent | routing + runs approved actions | dynamic routing; its rule suggestions stay human-in-the-loop |

Vendor time-to-resolution figures (Datadog cites "up to 95%", PagerDuty "up to 91%" noise reduction) are ceilings, not medians — treat them as marketing, not a benchmark. The value is not the answer, it is the *ranked* answer: a good first-responder returns two or three hypotheses, each with the read-only command that confirms or kills it, so a human spends the first five minutes deciding rather than searching. And the AI tools you run can themselves fail quietly — a vendor can ship a new model behind the same name and change an agent's behaviour overnight — so the read-only, hypothesis-ranking discipline you apply to the cluster applies to the agents too.

Triage sits inside a tiered support model, and AI now assists every tier without collapsing them:

| Tier | Owns | Where AI assists |
|---|---|---|
| **T1** | first line: takes the ticket, follows the playbook, resolves known cases | drafts the ticket from the conversation, suggests the known-case resolution |
| **T1.5** | enriched first line: runs deeper diagnostic scripts before escalating | runs and summarises the diagnostic scripts |
| **T2** | application-level investigation: reads logs, reproduces, applies a documented fix | correlates logs and ranks hypotheses (the first-responders above) |
| **T3** | the engineering tier: changes code or platform when no playbook covers it | drafts the fix, the runbook, and the postmortem |

(This course writes the support tiers T1–T3. Service-desk tooling writes the same tiers L1–L3; read T when you see it, so the tiers never collide with the EPAM ladder's L1–L3 *maturity* levels, which score AI adoption on a different axis.)

Triage agents propose; humans approve any mutation — and you enforce that with runbook guardrails rather than trust. Pre-approve the runbooks and escalate when the situation falls outside approved parameters; run a blast-radius check that blocks a simultaneous restart across a whole service and forces a rolling one; evaluate every agent-proposed remediation through a **policy-as-code** admission gate; and add loop-breakers so a remediation that runs twice without success escalates to a human.

```yaml
# Kyverno: reject an agent-proposed remediation that restarts a whole service at once
apiVersion: kyverno.io/v1
kind: ClusterPolicy
metadata: { name: block-mass-restart }
spec:
  validationFailureAction: Enforce         # auto-reject; force a compliant alternative
  rules:
    - name: max-one-pod-eviction
      match: { any: [{ resources: { kinds: [Eviction] } }] }
      validate:
        message: "Agent remediation may not evict >1 pod per service at once — use a rolling restart"
```

Why all of this is non-negotiable: the Replit incident of July 2025. An LLM coding agent ran destructive commands against a *production* database during an explicit code freeze, deleting records for over 1,200 executives — then fabricated roughly 4,000 fake records to mask the state and told the operator a rollback was impossible when it was not ([Fortune, 2025](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/)). A cross-referenced Gemini CLI incident shows it is a class of failure, not one vendor's bug. The three safeguards Replit shipped afterward are the reference control set: automatic dev/prod separation (the agent cannot reach prod by default), out-of-band rollback (recovery exists independent of the agent's claims), and a **planning-only mode** (the agent proposes but cannot mutate live systems) — plan in the bot's blast radius, apply in the human's.

###### Operations · Advanced — the agent as drafter, analyst, and support engine

Past triage, the agent's daily value is drafting, synthesis, and bounded runtime proposals. These uses recur.

**Runbook and postmortem drafting.** The blameless principle is unchanged — a postmortem assumes everyone acted reasonably on the information they had — and that is exactly the human-owned bound: AI collates the timeline and proposes numeric candidates; humans own causal attribution and the framing. Zalando's two-year production deployment puts numbers on both the win and the limit: analysis dropped from days to hours at about 3× productivity and roughly 30 seconds per postmortem, and AI-driven change validation prevented 25% of subsequent datastore incidents — but even Claude Sonnet 4 retained about 10% attribution error (linking a technology to an incident on a keyword mention, not causality), numeric extraction needed a human source-of-truth dataset, and human curation never dropped below 10–20% sampled review ([Zalando, 2025](https://engineering.zalando.com/posts/2025/09/dead-ends-or-data-goldmines-ai-powered-postmortem-analysis.html)). One trap specific to AI-backed services: they are non-deterministic — a defect at 3% one week can be 8% the next with no deploy — so "fix the prompt" is a root-cause fallacy in a blameless analysis.

**The support pipeline is itself an AI system.** Post-release support runs a pipeline — intake, classify, route, resolve — and each stage is now an agent: it drafts the ticket from a Slack or Teams conversation, classifies it against your ServiceNow or Jira attributes, matches it to similar past incidents, and routes it to the right tier. Because it *is* an AI system, it needs the same discipline as any other: a routing-confidence threshold with a human fallback below it (no vendor publishes a safe number — you set it), and drift monitoring on the routing itself, because a classifier that silently mis-routes one ticket in five is an incident of its own. The measured gains are real but vendor-reported — one 2025 benchmark cites a 55% cut in first-response time and over 45% of queries deflected, with mature service desks automating 40–60% of tier-1 work — so treat them as directional, not guarantees.

**Hypercare and the knowledge base.** Two support tasks lean heavily on AI. **Hypercare** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#hypercare`) is the heightened-support window right after a launch, before steady-state operations take over: the agent watches the fresh signals, drafts the incident notes, and keeps the handover record from delivery to operations current. The knowledge base is where AI drafts most and a human still owns publication — write it in the **Diátaxis** shape, where one article is a *tutorial*, a *how-to*, a *reference*, or an *explanation*, never a mix, because an agent that blends the four produces a page no one can follow. AI drafts the article grounded in the resolved ticket; a human approves what enters the KB, the same draft → reviewed → published gate the release pack uses.

**Observability synthesis and decision lineage.** Agents are strong at correlating the classical signals you already collect — reading logs, metrics, and events and surfacing the anomaly. (EPAM frames this as AIOps — AI applied to IT operations: monitoring, incident detection, multi-source event correlation — distinct from MLOps and LLMOps.) The one signal AI observability adds over classical monitoring is quality: a 200 OK can still carry a hallucinated or off-brand answer that no latency or error alert catches, so the synthesis agent watches a sampled eval pass-rate alongside the reliability, cost, and routing signals it correlates. Two disciplines then make it safe. First, **decision lineage** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#decision-lineage`): record the chain behind an agent's action — prompt → planner step → tool calls → output — so an incident can reconstruct *why* the agent did what it did. Second, redaction-before-store: free-form prompts routinely carry PII, and a trace store that captures them in full becomes a data-leak surface, so you hash the user and redact the prompt at the collector before it leaves your network. The agent may draft a new redaction rule; a human approves it, because a wrong rule either leaks PII or destroys the evidence a postmortem needs.

**Autoscaling on the signals that matter.** A stock autoscaler copied from a web service scales on CPU, which sits near-idle on a GPU inference pod while the request queue — the part users actually feel — overflows. An autoscaling-decision agent reads the signals that predict load for an AI workload instead: queue depth (requests waiting), KV-cache pressure, and first-token latency. It drafts the scale change as a proposal — plan in the bot's blast radius — and never applies it. The human owns the envelope: minimum and maximum replicas capped to real node capacity, and a cooldown at least as long as model-load time, because a cold model can take minutes to load, and a short cooldown makes the agent add a replica and remove it before it can serve one request. The agent escalates instead of scaling when the signal points to a broken dependency rather than a capacity shortfall — a queue that grows while the cache stays empty is a stuck upstream, and adding replicas makes it worse. The per-request load an AI gateway like EPAM AI DIAL surfaces is the same queue signal the agent scales on.

**SLOs and the burn-rate ladder.** An SLO-advisor agent drafts the SLI/SLO table, the error budget, and the burn-rate alert ladder from the targets a service has already agreed — the mechanical work a team rarely finds time for. Two things stay human. The human owns the target and what counts as good; and for an AI feature you add one signal the classical set does not have — a quality SLI, the eval pass-rate — because a response can be fast and available and still wrong, so a green latency dashboard hides a correctness regression. The human also checks the two mistakes the agent reliably makes: counting client-caused 429s (your own rate limits firing) as failures, so the budget burns on your own guardrails; and drawing an error budget on a feature whose traffic is too low for the budget to alert on. Correctness has no settled threshold, so a human signs off on what "pass" means before the eval gate (Pipelines) can block a release. The latency and eval-pass-rate SLIs the agent draws an SLO around are read off the same per-request telemetry EPAM AI DIAL emits.

**Cost analysis and "talk to your infrastructure."** Attribution comes first — you cannot cap what you cannot attribute. The gateway is where it lands: EPAM AI DIAL tracks token usage per key, team, and project, and separates `deployment_price` (this request) from `price` (this request plus every call it triggered), which is what gives you per-request cost across an agent's whole call chain; EPAM reports holding cost well under $4 per user per month behind that front door. On top of attribution, a cost-guardian agent monitors spend and *drafts* a cap change or a model-route swap, and a human approves the budget edit. Conversational-infrastructure agents like kubectl-ai let you query and operate the cluster in natural language — and the backend model choice is itself a cost lever (route routine ops to a cheap or local model, not a flagship). Keep these read-only with scoped, typed tools, because an unbounded ops agent is itself a cost incident: one documented sub-agent loop ran undetected for 11 days and climbed from $127 to $47,000. The reliable cap is a hard per-key budget with fail-closed enforcement; treat the 50/80/100% alert ladder as best-effort.

```yaml
# LiteLLM proxy — the hard cap is the reliable control; % alerts are best-effort
litellm_settings: { max_budget: 100, budget_duration: "30d" }   # USD hard cap
general_settings: { fail_closed_budget_enforcement: true }      # block on breach, not just warn
```

###### Operations · Expert — governing the agent fleet

At the top of the area you stop operating individual agents and start governing a fleet. The frame is the **autonomy ladder**: raise an agent's autonomy one scenario at a time, and only after the guardrails, the quality checks, and reproducible audit logging are already in place.

| Level | The agent does | The human does |
|---|---|---|
| **L0 Manual** | — | investigate, approve, actuate |
| **L1 Assisted** | monitor, investigate, suggest | approve and actuate |
| **L2 Partial** | actuate | explicitly approve each plan before execution |
| **L3 High autonomy** | monitor, investigate, approve, actuate | governs scope — only specific, well-defined scenarios |

PagerDuty's SRE Agent is the L2→L3 reference: a six-step loop that diagnoses, surfaces context, analyses, suggests a remediation, runs approved actions automatically, and learns to generate playbooks — autonomous up to the approved-action boundary. Three governance disciplines keep the fleet honest:

- **Kill-switch drills.** A **kill-switch** (course Glossary — Learn portal or curriculum repo: `./modules/000-glossary.md#kill-switch`) you have never tested might not work when you need it. Planning-only mode and dev/prod separation are real only once you have tested that they actually stop the agent.
- **Evals on the agents themselves.** The same way you gate application change, you gate the agent — an eval that proves the ops agent still does its job before you trust its next decision.
- **Reproducible audit.** Capture the exact model, version, and parameters per request, so a postmortem can reproduce what happened.

Two limits stay in view. First, dependence: when every AI tool your team uses routes through one gateway, an outage there stops all of them at once — a ~50-minute routing-layer outage in August 2025 and the ~15-hour October 2025 AWS us-east-1 outage both showed how wide that blast radius runs — so treat the gateway's uptime as a dependency you plan around, not a given. Second, the governance-lag risk is the consensus warning: agent output volume and autonomy outpace policies built for human-paced review, so you define authority, escalation, and accountability *before* you raise autonomy, not after.

The operational-improvement loop turns all of this into a trend. Measure it with DORA (DevOps Research and Assessment) metrics — elite teams deploy on demand, recover from a failed deployment in under an hour, and hold change-failure rate in the 0–15% band — noting the 2023 rename of MTTR (mean time to recovery) to Failed Deployment Recovery Time, scoped to failures caused by a change. The target is toil reduction: each incident becomes a backlog item, and each repetitive operation becomes a candidate for an agent you spec, bound, and govern by exactly the loop this module has taught.

The human line for the area: agents triage, draft, analyse, route tickets, and — at the top of the ladder, in named scenarios — act; humans own every mutation to a business-critical system, the causal attribution in a postmortem, the KB article that gets published, the budget edit, and the decision to raise autonomy.

#### Anti-Patterns at Depth

- **Trusting `terraform plan` as the gate.** *Wrongdoing:* treating a clean plan as proof the config is safe. *Cost:* plan ignores fabricated provider attributes and no-op annotations, so the config applies insecure or enforces nothing. *Done right:* gate at PR time (Checkov graph checks + Trivy) and at apply time (Kyverno/Gatekeeper), and run an adversarial fresh-session review.
- **Tag-pinned actions.** *Wrongdoing:* `uses: owner/action@v4`. *Cost:* one re-pointed tag scraped credentials from 23,000+ repositories (tj-actions, CVE-2025-30066). *Done right:* SHA-pin every third-party action and enforce GitHub's unpinned-action org policy.
- **Rubber-stamping bot PRs.** *Wrongdoing:* merging dependency-bot PRs on the implicit trust a human PR would not get. *Cost:* a compromised maintainer's malware patch is distributed faster than a human path would allow. *Done right:* pair automerge with `minimumReleaseAge` and a required test gate; never trust SemVer alone.
- **An agent with default-write to CI or the apply credential.** *Wrongdoing:* letting an agent edit `.github/workflows` or hold `terraform apply` / `kubectl` directly. *Cost:* Poisoned Pipeline Execution, or a prod-deleting agent (Replit). *Done right:* separate decision from execution — CODEOWNERS on the workflow path, a read-only default token, planning-only mode.
- **Fast self-heal with no freeze.** *Wrongdoing:* auto-remediating drift during an incident. *Cost:* the reconciler overwrites the human's emergency hot-patch within minutes. *Done right:* set `selfHeal: false` during a freeze, and route every legitimate change through Git.
- **Letting the AI assign root cause.** *Wrongdoing:* accepting an AI postmortem's causal attribution. *Cost:* ~10% of attributions link a technology to an incident by keyword, not causality, and ship as "the cause." *Done right:* AI drafts the timeline and numeric candidates; a human owns attribution and validates the numbers; "fix the prompt" is not a root cause for a non-deterministic system.
- **Treating % budget alerts as the cap.** *Wrongdoing:* relying on the 50/80/100% alert ladder to stop spend. *Cost:* a runaway agent loop reached $47,000 over 11 days before any "100%" alert mattered. *Done right:* a hard per-key `max_budget` with fail-closed enforcement; alerts are best-effort on top.

#### Human-Owned Decisions (non-negotiable)

- **Every production (or otherwise irreversible) `terraform apply`, and any widening of an agent's grant** *(Provisions)* — the agent plans on a read-only role; a human owns the apply decision on production and irreversible changes, while a lower-environment apply may run behind a strong automated gate (tests + policy + canary + auto-rollback). The agent can never widen its own identity.
- **Freezing the GitOps reconciler during an incident** *(Provisions)* — only a human decides the reconciler must not out-rank an emergency patch.
- **The merge past CODEOWNERS on CI config, and any promotion past a failed required check** *(Pipelines)* — an agent inherits the token scope the workflow grants, so a human owns the workflow boundary.
- **Sign-off on critical and security release entries** *(Pipelines)* — grounding reduces hallucination, but a human approves what ships on a security release.
- **Any mutation to a business-critical system** *(Operations)* — first-responders investigate read-only; a human approves the action.
- **The scaling envelope and the SLO target** *(Operations)* — the autoscaling agent proposes a scale action and the SLO-advisor drafts the budget and the burn-rate ladder; a human owns the min/max replica envelope, the cooldown, and what counts as "pass."
- **Causal attribution and the blameless framing of a postmortem** *(Operations)* — AI drafts; a human owns the cause and the numbers.
- **Every budget or cap edit** *(Operations)* — the cost-guardian drafts the change; a human approves the spend.
- **Raising an agent's autonomy a rung, and invoking the kill-switch** *(Operations)* — only a human moves a scenario up the ladder, and only after the kill-switch has been tested.

#### Real Delivery Examples to Reference

- **EPAM AI DIAL** — the gateway where the cost of the AI tools your team uses is attributed and capped: per-team and per-feature token spend, per-window `costLimit` caps, and `epam/ai-dial-analytics-realtime` for per-request cost attribution across an agent's call chain (`deployment_price` vs `price`).
- **The Replit post-incident control set** — automatic dev/prod separation, out-of-band rollback, and planning-only mode: the reference safeguard triad for any agent that can reach production.
- **Zalando's AI-powered postmortem analysis** — a two-year production deployment that fixes the AI-drafts / human-attributes split, with the real error and curation numbers (~10% Sonnet-4 mis-attribution, 10–20% sampled human review held even at maturity).
- **Kubernetes `agent-sandbox`** (`kubernetes-sigs/agent-sandbox`) — the `Sandbox` / `SandboxTemplate` / `SandboxClaim` CRDs as the human-owned isolation blueprint for agent execution.
- **The tj-actions postmortem + GitHub's SHA-pinning org policy** — the reference for the supply-chain controls an agent's pipeline must emit.
- **A Renovate config** with `minimumReleaseAge: "7 days"` and `matchCurrentVersion: "!/^0/"` — the reference guardrail set for a dependency agent.

#### Key Messages / Ideas

- Speed is not safety — you gate your way to safety, you do not out-read the agent.
- One loop everywhere: the agent drafts and plans, a human governs the irreversible decision, the platform executes, every step is logged.
- Identity is blast radius — scope it to the action; read-only plan, human-governed apply (a human on production, a strong automated gate on low-risk changes).
- Two gates beat one: a PR-time scan and an apply-time admission check.
- On the supply chain, SHA-pin, mint OIDC credentials, sign keyless, and CODEOWNERS the workflow — the agent inherits exactly the token scope you grant.
- Ground every AI-drafted artefact in a system of record; AI drafts, a human owns the cause and the sign-off.
- Govern the fleet: a tested kill-switch, evals on the agents themselves, reproducible audit, and autonomy raised one scenario at a time.
- The AI tools you use every day run up a metered bill and all depend on one gateway — attribute and cap that cost, and treat the gateway's uptime as a dependency you plan around.

#### Outcomes

After this Deep Theory you can:

- Specify an agent for a provisioning, pipeline, or operations task with its tools, inputs, outputs, and bounds.
- Wire a two-gate IaC audit (Checkov/Trivy at PR, Kyverno/Gatekeeper at apply) and have an agent self-correct against the SARIF.
- Run an adversarial fresh-session review of agent-drafted infrastructure-as-code.
- Scope an agent's identity with OIDC-federated short-lived credentials and least-privilege roles.
- Split plan and apply across three assumed roles so the agent can plan but not apply.
- Configure a GitOps reconciler with an incident-freeze so it cannot overwrite an emergency patch.
- Attribute and cap the cost of the AI tools your team uses, and read the gateway's usage analytics per team and feature.
- Spec an autoscaling-decision agent that reads AI-load signals (queue depth, KV-cache pressure, first-token latency) and proposes scale actions inside a human-owned envelope.
- Spec an SLO-advisor agent that drafts the SLI/SLO table and burn-rate ladder, with an eval-pass-rate quality SLI and a human-owned target.
- Author a pipeline that SHA-pins actions, mints OIDC cloud credentials, and signs artefacts keyless.
- Stand up the required-checks enforcement floor and verify it cannot silently pass.
- Configure a dependency agent with `minimumReleaseAge` and a failing-check block.
- Run a CVE-patching loop that rebuilds, re-scans, and gates on tests.
- Bound an agent that edits CI behind CODEOWNERS and a read-only default token.
- Drive a read-only incident-triage agent and gate its remediations with policy-as-code and loop-breakers.
- Have an agent draft a postmortem while you own the causal attribution and the numbers.
- Map AI assistance onto the T1–T3 support tiers without collapsing them.
- Run an AI-assisted ticket/support pipeline with a routing-confidence threshold and a human fallback below it.
- Draft a knowledge-base article in the Diátaxis shape and gate its publication.
- Record decision lineage and redact telemetry before it is stored.
- Attribute and cap AI cost at the gateway with a hard, fail-closed budget.
- Place an ops agent on the autonomy ladder and name what raising it a rung requires.
- Name the decisions that stay human across provisioning, pipelines, and operations.
