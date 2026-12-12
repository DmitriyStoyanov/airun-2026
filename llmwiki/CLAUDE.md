# LLM Wiki rules (Meridian Retail, Case A discovery pack)

Built from `llm-wiki.md` (Karpathy seed). Layers:
- `raw/` immutable sources: the nine kata artefacts 00-08 and raw article text. Never edit. A wrong source gets a correcting source.
- `wiki/` generated pages, linked with [[wikilinks]]. The model owns these.
- `news/` one page per ingested external article, type `news`.
- `index.md` the catalogue. Read it first, follow the few relevant pages. `log.md` append-only history.

Rules:
1. Ingest one source at a time. Update neighbours and the index. Append to `log.md`.
2. Every page lists its raw sources and carries a trust tag per claim: sourced | unverified | test-data | assumption | cut. Keep tags from 03-research-audit.
3. Numbers from `06-roi.md` are fallback TEST DATA, not Meridian facts. Never present them as facts.
4. Never invent numbers. If a page does not hold it, say so in the answer.
5. Answers cite wiki pages and raw files. File good answers back under `wiki/queries/`.
6. Lint on request: contradictions, orphan pages, entity-name drift, low-confidence claims.
