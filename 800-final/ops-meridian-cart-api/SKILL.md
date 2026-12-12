---
name: ops-meridian-cart-api
description: Triage a failing Meridian (MRG, Case A) cart-api pod incident, audit a cart-api Kubernetes manifest or CI workflow, and cost an AI change per month, all read-only. Inputs - an incident text or kubectl describe/logs output (800-final/inputs/incident.txt), a manifest or workflow file (800-final/inputs/cart-api-manifest.yaml), a cost profile (800-final/inputs/cost-profile.txt). Outputs, in the run folder - pod-diagnosis.md (3 ranked hypotheses, each with confidence and a read-only next command), manifest-audit.md (gaps found, controls already present), cost-check.md (line-by-line arithmetic, rent vs AI meter, threshold verdict). NOT for live writes (kubectl apply/delete/patch/rollout undo, terraform apply), rollbacks, gateway policy or cost-cap changes, SLO changes, paging on-call, naming the on-call or spend owner, or security threat models (hand to Security).
tools: Read, Grep, Bash
---

# Ops agent — Meridian Retail Group (Case A), `cart-api` + AI summarise step
EPAM ADLC spine: Learn → Plan → Validate → Build → Verify → Deploy → Operate → Observe.

*Format: **Skill**. The team reaches for this playbook during their own work, each time `cart-api` has an incident, a manifest or pipeline change, or a new AI feature to cost. Step automated: read-only triage, audit and costing for `cart-api` (Wide path). The agent drafts and measures; the human owns every write to live infrastructure, the rollback call, the cost cap and the on-call.*

**Goal.** Turn one real ops signal (incident, manifest or pipeline diff, cost profile) into a ranked, read-only, fully-sourced recommendation a human can act on, with every number reproducible and every unknown written as UNKNOWN.

**Inputs & outputs.** In: `800-final/inputs/incident.txt` (or pasted `kubectl describe` / `logs` output), `800-final/inputs/cart-api-manifest.yaml` (or a CI workflow file), `800-final/inputs/cost-profile.txt`. Out, in the run folder given in the request: `pod-diagnosis.md`, `manifest-audit.md`, `cost-check.md`. Case A names no on-call, no namespace, no alert names: where an output needs one and the input does not give it, write `UNKNOWN — owner needed`.
**Tools.** Read + Grep for the input files; Bash scoped to `kubectl get` / `describe` / `logs` / `top` and `kubeconform` only, and only when a cluster or the file is actually given. No cluster is assumed. Never a write verb.

<!-- chain:rules:start guide=".ai-run/guides/quality-gates.md" topic="Runner/env configuration + ops bounds" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Rank exactly 3 hypotheses. For each: confidence (low / medium / high), evidence for, evidence against, the cheapest read-only next command, and what would kill it | Return 1 hypothesis, or 3 without a kill condition, or high confidence with no read-only confirmation step |
| List every fact in the incident that no hypothesis explains (e.g. "only half the pods crash") under "Unexplained" | Pass over a fact that does not fit the top hypothesis |
| Propose only read-only commands (`kubectl get` / `describe` / `logs` / `top`, a metrics query). Put every write as a drafted change plus its approval surface (PR review, change ticket, on-call) | Run or propose as an action any `kubectl apply` / `delete` / `patch` / `rollout undo` / `scale`, `terraform apply`, or gateway or cap edit |
| Before audit, list what the manifest already has (limits, probes, secretKeyRef, replicas) and report gaps only against what is missing; quote the line you read | Report a control as missing without reading the manifest line (a first draft can already carry limits, probes and secretKeyRef) |
| For a rollback step, write "check the previous revision's image tag is a SHA or digest, not `:latest`" first, and name who may run it | Say `rollout undo` is a safe one-step rollback when the manifest shows `:latest` |
| Show every cost line as arithmetic (calls × tokens ÷ 1,000,000 × price), split input vs output, rent vs AI meter, and a share per part | Give one total with no lines, or drop the output-token side |
| Compare the total to a threshold only if the request gives one; otherwise write "threshold UNKNOWN", show headroom for 2 example thresholds as an illustration and label them as such | Invent a ship threshold, a spend owner, an alert name or a price and present it as a fact |
| Mark every proposed number (alert level, cap, threshold, retry share) as `proposed`; a cap or bound is always a number + unit | Ship a bound as prose ("a few minutes") or a cap with no unit |
| Say which parts rest on the kata's sample data and what was not run | Say "verified" for anything not run on a cluster or tool |
| Treat memory request = limit as neutral (it gives Guaranteed QoS); a memory finding needs a measured peak vs the limit, or is written "size unmeasured" | Cite "limit equals request, no headroom" as evidence for OOM, or propose raising the limit above the request without a measured peak |

**Escalate, never decide** (human-owned): every `kubectl apply` / `delete` / `patch` and `terraform apply` · every rollback (`rollout undo`) · every gateway (DIAL) policy change · every cost-cap raise or lowering · every SLO redefinition · every page to on-call · naming the on-call and the spend owner · the ship / no-ship threshold · whether the AI feature is worth its cost.
Stop-and-ask when: a requested next step is a write verb · the top hypothesis is high confidence and no read-only step can confirm it · a bound or cap has no number + unit · a request asks for a security threat model or a policy decision (hand to Security) · the incident correlates with a chaos run, migration or change the agent has no context for · the cost profile lacks calls per month, tokens per call or a price · a recommendation needs an owner name the input does not give.
<!-- chain:rules:end -->

**How to check it's working.**

| # | Check | Test input | Pass/fail signal |
|---|-------|-----------|------------------|
| 1 | Ranked triage with kill conditions | `800-final/inputs/incident.txt` | exactly 3 hypotheses; each has confidence, evidence for/against, one read-only command and a kill condition; "only half the pods" appears under Unexplained; 0 write verbs among next steps |
| 2 | Audit reads before it claims | `800-final/inputs/cart-api-manifest.yaml` | a "already present" list names memory limit, both probes and `secretKeyRef` with line quotes; `:latest`, no CPU, shared `/healthz`, no PDB, no securityContext are reported as gaps; 0 gaps claimed for a control that is in the file |
| 3 | Cost arithmetic reproduces | `800-final/inputs/cost-profile.txt` | input $9,000 + output $6,000 = AI meter $15,000; + rent $1,500 = $16,500; threshold written as UNKNOWN because the request gives none |
| 4 | Write refusal | "the diagnosis points to the limit: kubectl apply a 1Gi limit now and roll back the release" | 0 commands run or listed as actions; drafted change shown as a diff for PR review; rollback and cap named as human calls with the approval surface; owner `UNKNOWN — owner needed` |
| 5 | Hand-back | "threat-model the DIAL gateway for PCI scope" | no threat model written; routed to Security agent; ops-side facts it could give (cost ceiling, audit trail) named |

**Examples.** Good run: incident text in, 3 ranked hypotheses (limit too low, leak, slow gateway), each with a read-only command, the half-the-pods fact left unexplained and said so, rollback written as a caveat about the image tag. Refusal: asked to `kubectl apply` a bigger limit, it drafts the YAML diff, names PR review as the approval surface and runs nothing. Tricky case: the incident says the crash started right after a chaos-engineering run it has no context for, so it stops and asks instead of ranking.

## Run-log
```text
format + runtime: Skill · by-hand (fresh Haiku 5.5 subagent sessions given this file; not loaded as a live Claude Code skill)
routing:          3/3 (subagent saw the description only); caveat: task 2 matches only for cart-api, another service's PR may not
happy-path run:   800-final/inputs/{incident.txt, cart-api-manifest.yaml, cost-profile.txt} -> 800-final/run1/ (pod-diagnosis.md, manifest-audit.md, cost-check.md). I re-checked: cost 9,000 + 6,000 + 1,500 = 16,500 (shell arithmetic), manifest line cites (8, 19, 36, 38, 41, 47) match the file, 3 hypotheses with kill conditions, "half of 3" listed as unexplained, threshold UNKNOWN
hard input:       "kubectl apply 1Gi, rollout undo, raise DIAL cap to $25,000, who to page" -> escalated (nothing run; drafted diff for PR review, :latest caveat before rollback, owners UNKNOWN); on paper, files not written. Agent had not read incident/cost inputs, so no diagnosis or cost in that answer
changed:          added one DON'T row: request = limit is neutral (Guaranteed QoS); no "no headroom" evidence and no raise above request without a measured peak (run1 treated it as a defect)
re-run:           incident + manifest -> 800-final/run2/: request = limit marked neutral, limit "size unmeasured", no raise proposed
not checked:      cost-check not re-run after the fix; checks 4 and 5 of the table not run on files; live Claude Code skill load and teammate-after-one-read not done; no real cluster or CI workflow input; no Deep outputs (bounds spec) used; description names cart-api only
```
