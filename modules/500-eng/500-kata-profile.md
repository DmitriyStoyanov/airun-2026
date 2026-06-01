---
type: module-kata-profile
module_id: 500
title: Engineering kata profile
created: 2026-06-01
last_reviewed: 2026-06-01
status: review
source_files: [500-wide-katas.md, 500-deep-katas.md, 500-final-kata.md]
---

# Module 500 Kata Profile — Engineering

**Purpose.** This profile defines the engineering learner artefacts: a non-engineer sees the whole AI coding loop on a small repo, while engineers produce an auditable PR evidence chain.

## Comparable Artefact Contract

| Track | Persona | Reference case | Series artefact | Kept output folder | Verification quota | Fallback rule |
|---|---|---|---|---|---|---|
| Wide | non-role-learner | learner-project | AI coding loop pack: rule file, spec, code, independent tests, CI, diff review, async-agent task, code Q&A, agent comparison | `artefacts/500-wide/` | Fresh-session tests and by-hand-vs-agent comparison | Every consuming kata names one sample input from `_fallbacks/` |
| Deep | role-specialist | learner-project | PR evidence chain: context bundle, Skill, CI gate, spec or delta, plan, session log, independent tests, review, adversarial pass, provenance | `artefacts/500-deep/` | Fresh-session spec audit, independent tests, seven-lens review, adversarial pass | Every consuming kata names one sample input from `_fallbacks/` |

## Seven-Property Standard

| Property | Wide profile | Deep profile |
|---|---|---|
| Real trigger | Team member needs to ship a tiny CLI with an AI coding client. | Engineer must merge AI-assisted code that a reviewer can audit cold. |
| Bounded AI move | Set context, spec, implement, test, run CI, refactor, query code, or replay by agent. | Build one durable engineering-control artefact at a time. |
| Kept artefact | Working sandbox repo plus `by-hand-vs-agent.md`. | PR with linked provenance and evidence files. |
| Verification move | Fresh-session tests and citation verification. | Fresh-session audit, independent tests, seven-lens review, adversarial pass. |
| Fallback | Sample files under `artefacts/500-*/_fallbacks/`. | Sample files under `artefacts/500-*/_fallbacks/`. |
| Role boundary | Wide learner experiences the loop; engineer owns code correctness and merge. | Engineer owns implementation, verification, and PR evidence; reviewers own merge decision. |
| Visible superpower | A non-engineer can explain how an agent ships, where it fails, and what evidence a PR needs. | A reviewer can audit an AI-assisted PR without reconstructing the session. |

## Kata Inventory

**Wide:** K 5.W.1 setup; K 5.W.2 write spec; K 5.W.3 implement; K 5.W.4 fresh-session tests; K 5.W.5 PR and CI; K 5.W.6 refactor review; K 5.W.7 hand a small task to an agent; K 5.W.8 ask code questions with citations; K 5.W.9 replay by agent and compare.

**Deep:** current shipped file carries thirteen katas: K 5.D.1 context; K 5.D.2 Skill; K 5.D.3 CI gate; K 5.D.4 spec; K 5.D.5 delta; K 5.D.6 tasks; K 5.D.7 supervised implementation; K 5.D.8 independent tests; K 5.D.9 seven-lens review; K 5.D.10 adversarial review; K 5.D.11 provenance; K 5.D.12 debate; K 5.D.13 replay packet. The structure spec lists a lean eight-kata Deep arc; this profile makes the divergence visible instead of hiding it.

## Module 1111 Contract

- Final Kata output: Engineering role-agent spec.
- Engine guide target: `.ai-run/guides/standards/code-quality.md`, topic `Code-quality standards + verification evidence`.
- Assembly use: contributes code-quality rules, evidence requirements, and escalation triggers for reviewers and maintainers.
