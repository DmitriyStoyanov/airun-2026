# Your AI Factory — starter repo

A ready-to-wire AI software-delivery factory. Add your role-agent specs, write one feature, run
it through the line, and read where the handoffs break.

## What's here

- [`CLAUDE.md`](CLAUDE.md) — the **orchestrator**: the station order, the handoff map, and the run protocol.
- [`.claude/agents/`](.claude/agents/) — one **station slot** per role (`100-consulting.md` … `1000-delivery.md`), each a placeholder until you drop your spec in.
- [`feature.md`](feature.md) — the **task**: the one feature you run through the line.
- [`runs/`](runs/) — where each run writes its **artefact chain**, transcript, and run record.

## Four steps

1. **Add your specs.** For each role module you completed, replace the matching
   `.claude/agents/<station>.md` placeholder with your role-agent spec (your Final Kata output).
   Leave or delete the stations you did not build — they are marked *missing* at run time.
2. **Write the task.** Fill in [`feature.md`](feature.md) with one small-to-medium feature from your running case.
3. **Start the factory.** Open this repo in an agent runtime (Claude Code, Cursor, Codex) and say:
   *"Run `feature.md` through the factory."* The line runs station to station, writing to `runs/<feature-slug>/`.
   No agent runtime? Run it by hand — invoke each station in turn, paste the upstream file in, save its output.
4. **Read the seams and record the run.** Walk `runs/<feature-slug>/` and fill in the run record
   (template at [`runs/run-record.template.md`](runs/run-record.template.md)). Commit the whole repo.

## Keep it honest

Let the line stall where a handoff breaks — do not hand-feed missing context to keep it green.
A stall names the seam your team hardens first; that is the deliverable.
