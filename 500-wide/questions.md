# K 5.W.8 — Ask the code questions with citations

Status: DRAFT (write mode). Repo: `~/git/logsum-sandbox`, `main` at e888c86 (after PR #2 merge).
Answers were written by the tutor from a read of `src/logsum.py`, `spec.md`, `CLAUDE.md`,
`.github/workflows/ci.yml` and `docs/ci.md` with line numbers shown (`cat -n`). This was not a
separate AI chat session over the repo. Line numbers match that state; they drift after any edit
to `src/logsum.py`, so re-open them before you rely on them.

## Q&A

### Q1. Where is the grouping rule?

- **Files read:** `src/logsum.py`, `spec.md`
- **Answer:** The key is the tuple (level, service, message). Each part is normalised first. Level is stripped, lowercased, and empty becomes `unknown`. Service is stripped only, so case is kept. Message has its whitespace runs collapsed to single spaces, case kept, digits not masked. Rows with the same key share one entry in the `groups` dict, which holds the counter and the first/last timestamps.
- **Citations:**
  - Key built: `src/logsum.py:90-94`
  - Level normalisation: `src/logsum.py:42-43`
  - Message normalisation: `src/logsum.py:46-47`
  - Group entry created and counted: `src/logsum.py:63-64`
  - Rule as specified: `spec.md:24-33`
- **Could not verify:** Whether the key matches the spec on inputs I did not run. Only the tests (31 + 14) back that, and I did not re-read them for this kata.

### Q2. How is missing level handled?

- **Files read:** `src/logsum.py`, `spec.md`
- **Answer:** An empty or whitespace-only level is kept as a row and its level becomes the string `unknown`. It is then grouped like any other level. The `.strip()` happens before the `or`, so `"   "` also gives `unknown`. A row is only dropped if it has fewer fields than the header, which is a different case.
- **Citations:**
  - Rule in code: `src/logsum.py:43`
  - Call site: `src/logsum.py:91`
  - Short rows skipped (not the same case): `src/logsum.py:87-89`
  - Spec: `spec.md:44`
- **Could not verify:** A level column missing from the header. That is a different path: `read_header` raises BadInput and the exit code is 2 (`src/logsum.py:55-57`, `src/logsum.py:127-129`).

### Q3. How do I run tests and CI locally?

- **Files read:** `.github/workflows/ci.yml`, `CLAUDE.md`, `src/logsum.py`, `docs/ci.md`
- **Answer:** CI does three things. It installs `ruff` and `pytest` (unpinned), runs `ruff check .`, then runs `pytest -v`, on Python 3.11. Locally you run the same two commands from the repo root after the same `pip install`. The tool itself is run as `python -m src.logsum [--min-count N] INPUT.csv OUTPUT.csv`. There is no README in the sandbox, so the usage line is in the module docstring.
- **Citations:**
  - Install: `.github/workflows/ci.yml:16`
  - Lint: `.github/workflows/ci.yml:18`
  - Test: `.github/workflows/ci.yml:20`
  - Python version: `.github/workflows/ci.yml:14`
  - Tool usage: `src/logsum.py:4`
  - Tool choice (ruff, pytest): `CLAUDE.md:17`
- **Could not verify:** That a fresh clone works with exactly these commands on Python 3.11. I used 3.12.7 earlier (`docs/ci.md:16`), and CI's green run is the only 3.11 evidence.

## Verification

I opened each cited line in the numbered file view and checked it against the claim. You still need to do this yourself. The kata is about your check, not mine. Re-open each row below and overwrite my verdict if you disagree.

| # | Citation | Verdict (tutor) | Note |
|---|----------|-----------------|------|
| Q1 | `src/logsum.py:90-94` | Correct | Key tuple. |
| Q1 | `src/logsum.py:42-43` | Correct | `norm_level`. |
| Q1 | `src/logsum.py:46-47` | Correct | `norm_message`. |
| Q1 | `src/logsum.py:63-64` | Correct | `setdefault` plus count. |
| Q1 | `spec.md:24-33` | Correct | Normalisation plus grouping rule. |
| Q2 | `src/logsum.py:43` | Correct | `or "unknown"`. |
| Q2 | `src/logsum.py:91` | Correct | Call site. |
| Q2 | `src/logsum.py:87-89` | Correct | Short-row skip. |
| Q2 | `spec.md:44` | Correct | Edge-case table row. |
| Q3 | `ci.yml:14`, `:16`, `:18`, `:20` | Correct | One line each. |
| Q3 | `src/logsum.py:4` | Correct | Usage in docstring. |
| Q3 | `CLAUDE.md:17` | Correct | Tool choice only, not commands. |

Result: 17 of 17 citations correct on the current file state. None are off by N lines.

## Imprecision found and fixed (step 5)

- My first answer to Q1 cited only `src/logsum.py:90-94`. Those lines build the key but do not do the grouping. The grouping itself happens in `add_to_group` at `src/logsum.py:63`, where `setdefault` puts equal keys into the same entry. The rule is split across two places. Citation `:63-64` added to Q1.
- First draft of Q3 would have said "CI commands are in `README.md`", like the fallback sample does. There is no README in this repo (`ls` shows only `CLAUDE.md data docs spec.md src tests`). Replaced with the docstring and `ci.yml` lines.

## Open

- Not an independent check. The same author wrote the answers and checked the citations. A second pass by you, or by a fresh session that sees only the repo, would be stronger.
- `docs/ci.md` still contains stale text (draft status, "never run on GitHub Actions", unpinned ruff). I did not cite it for anything factual. Not edited here.
- Citations are line-number based and will break after the next edit to `src/logsum.py`. For a lasting record, pin them to commit e888c86.
