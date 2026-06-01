# ⭐ Optional — Run It on sdlc-factory

> Part of the [Final Assembly Line](1111-assembly-line.md) capstone — do this after you have run the line by hand.

⏱ ~30 minutes · optional · counted **outside** the 120-min capstone budget.

> You built and ran the line by hand. This optional challenge runs the *same* specs through a production engine — [sdlc-factory](../000-glossary.md#sdlc-factory), EPAM's AI-native delivery engine, which ships in this folder — and has you compare what the engine enforces against what you had to watch for by hand.

---

## Why bother

Your hand-wired line made you the orchestrator: every handoff was your discipline, every gate your judgement. An engine replaces that discipline with structure — each phase writes a named artefact, each gate has an explicit verdict, every decision is logged. Running your specs through it shows which of your hand-found seams the engine closes on its own, and which it still leaves to you.

## Run it

In your sandbox repo, in a plugin host (Claude Code or Codex CLI):

```text
/plugin marketplace add obra/superpowers
/plugin install superpowers
/plugin marketplace add https://gitbud.epam.com/epm-cdme/codemie-public-skills.git
/plugin install sdlc-factory@sdlc-factory
```

Full install detail, including the Codex CLI specifics, is in [INSTALL.md](sdlc-factory/INSTALL.md). Then:

1. **Bootstrap the guides** — `Use the knowledge-foundation skill`. It presents a plan and waits for your `approve` before writing.
2. **Copy each role-agent's rules into its guide.** A spec built to the current Final Kata form carries a delimited `<!-- chain:rules:start guide="…" -->` block; copy the text between the delimiters into the `guide=` path it names. About 5 minutes per spec.
3. **Run the same feature** — `Use the sdlc-start skill for "<your feature>"`. Decide each gate as it fires.
4. **Compare.** Put the engine's run beside your hand-run: which seams you marked *under-supply* did the engine catch at a gate? Which human gates did it make explicit that you had to remember on your own? Add one paragraph to your run record — *"hand-run vs engine: what the structure caught that my discipline didn't."*

That comparison is the star deliverable. It is the most informative seam of all: the gap between a line you hold together by hand and a line an engine holds together by structure.
