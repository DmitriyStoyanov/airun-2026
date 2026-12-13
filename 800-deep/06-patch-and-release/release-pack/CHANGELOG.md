# CHANGELOG — support.ticket-summary release (DRAFT)

Grounding contract: every claim has an evidence tag. `UNKNOWN` = no evidence provided yet; claim cannot ship. Eval run output is not available in this kata, so no performance claim is made.

## Changed

- Prompt template moved from v17 to v18. `[diff: release-pack/bundle.yaml@artefacts.prompt_template]` Content of the template change: `UNKNOWN` (template diff not provided).
- Retrieval index refreshed. `[diff: release-pack/bundle.yaml@artefacts.retrieval_index]` Index id and document delta: `UNKNOWN`.
- Eval suite snapshot refreshed. `[diff: release-pack/bundle.yaml@artefacts.eval_suite]` Run id: `UNKNOWN`.

## Unchanged

- Model stays on the same pinned snapshot (`gpt-4o-mini-2024-07-18`, [A]). `[diff: release-pack/bundle.yaml@artefacts.model.changed=false]`

## Quality

- Eval pass-rate change: `UNKNOWN` `[eval: UNKNOWN#UNKNOWN]`. No number is quoted until an eval run exists. (The kata's "+2.3 pp on EU cohort" is an example of the *form* of a claim, not a result.)

## Not claimed (cut by the grounding contract)

- "Better summaries", "faster", "more accurate": no span or diff supports them.

## Gate

- Release is **not promotable**: bundle has 5 UNKNOWN fields (see `bundle.yaml` integrity_check).
