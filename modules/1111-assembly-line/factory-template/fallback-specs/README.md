# Fallback Subagent Specs

Use these when you do not have a Final Kata spec for a role module or your source spec proves too
narrow for the Module 1111 subagent contract. Copy the matching file into `subagent-slots/` before the
run so all ten visible subagent slots are present. If you run Claude Code auto-dispatch, also copy
the adapted file into the matching `.claude/agents/` runtime adapter.

Fallback specs keep the capstone moving, but they are intentionally thin. Record every fallback you
use in `factory-passport.md`, the subagent header, and `runs/<feature-slug>/run-record.md`.

Canonical subagent order:

1. `100-consulting.md`
2. `200-product.md`
3. `300-design.md`
4. `400-architecture.md`
5. `500-engineering.md`
6. `700-data.md`
7. `800-infrastructure.md`
8. `900-security.md`
9. `600-qa.md`
10. `1000-delivery.md`
