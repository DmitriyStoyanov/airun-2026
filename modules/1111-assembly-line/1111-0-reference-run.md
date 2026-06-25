---
type: assembly-destination
module_id: 1111
title: Destination 0 — Example Run
created: 2026-06-23
last_reviewed: 2026-06-25
status: review
tags: [assembly-line, reference-run, golden-reference, destination-0, prep]
---

# Destination 0 — Example Run

**Time:** ~10 minutes · prep, before you build.

Before you wire your own factory, read one complete run that someone else already finished. It shows what "done" looks like — every subagent output and the evidence pack a reviewer expects — so your own run copies the *shape*, not the domain. Seeing a finished pack first is far cheaper than discovering that shape halfway through your own run.

**Required before the Engineering Path; previewed on the Non-Engineering Path.**

## Where the reference runs live

Two complete worked runs ship inside the starter repo:

| Run | Path | Read it to see |
|---|---|---|
| Meridian cart lookup | `factory-template/examples/meridian-cart-lookup/` | A clean end-to-end run — all ten subagent outputs and the full evidence pack. |
| Trial plan upgrade | `factory-template/examples/trial-plan-upgrade/` | A run with deliberate seam breaks, plus `backtrace-examples.md` tracing four of them to their source. |

Start with `meridian-cart-lookup/`; open `trial-plan-upgrade/` when you want to see what a *broken* handoff looks like before you read your own seams.

## What to read, in run order

In `meridian-cart-lookup/`, the files are numbered for reading order. Read them in this sequence:

1. `README.md` — what the run was and how to read the folder.
2. The inputs and frame — `00-feature.md` (what entered the line), `01-factory-run-brief.md` (the Delivery frame that names the decision this run should support and the **Human-in-the-Loop** (HITL) handoffs that should pause the line), and `02-subagent-registry.yaml` / `03-handoff-map.yaml` (who is on the line and how they connect).
3. `04-transcript.md` — the running log, subagent by subagent.
4. The ten subagent outputs (`100`–`1000`), in run order — Consulting's opportunity brief first, Delivery's release plan last.
5. The evidence pack (`E1`–`E7`) — `E1-seam-ledger.md`, `E2-human-gates.md`, `E3-eval-report.md`, `E4-cost-log.md`, `E5-risk-note.md`, `E6-final-recommendation.md`, and `E7-improvement-suggestions.md`.
6. `E8-run-record.md` — the structured record that ties it together.

![A finished reference run in reading order — README, the numbered inputs (00–03), the transcript (04), the ten subagent outputs (100–1000), the evidence pack (E1–E7), and the run record (E8) — with the evidence pack marked as the shape your own run fills.](diagrams/reference-run-reading-order.svg)

## What to look for

- **The evidence shape** — which files a run must produce, and in what order. This is the template your own run fills.
- **Where the seams are recorded** — read it as an *honest* run, not a clean demo to imitate. The value is in the handoff breaks the ledger names, not in polished outputs.
- **The backtrace pattern** (`trial-plan-upgrade/backtrace-examples.md`) — how a symptom that surfaced at one subagent traces back to the upstream subagent that should have carried the missing context.

**Done when.** You can name the files a run must produce and their order, point to one seam the reference run recorded, and explain which improvement the run recommends validating next.

**Stop if.** You start treating the example as a flawless demo to copy — it isn't. Note where its seams are; that's the point of reading it.

Next: pick your Destination 1 path — **1111:Non-Engineering** (`./modules/1111-assembly-line/1111-1-non-engineering.md`) or **1111:Engineering** (`./modules/1111-assembly-line/1111-1-engineering.md`).
