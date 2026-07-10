#!/usr/bin/env bash
# check-freshness.sh — SessionStart freshness probe for the curriculum.
#
# Read-only: it never mutates the repo and never pushes. It compares the learner's
# local `main` against `origin/main` and, when behind, prints a short note that the
# SessionStart hook feeds into the tutor's context so it can nudge the learner.
#
# Design constraints:
#   * Fast — fetches at most once per throttle window (state in .tutor/.last-fetch);
#     the behind/ahead comparison runs off local refs, so it works offline too.
#   * Non-blocking & offline-safe — a bounded, batch-mode ssh fetch that fails silently.
#   * Quiet when current — prints nothing unless the checkout is actually behind.
#   * Always exits 0 — a freshness probe must never disrupt a session.

set -u

THROTTLE_SECONDS=$(( 4 * 60 * 60 ))   # fetch at most once every 4 hours
STAMP=".tutor/.last-fetch"

# Resolve the repo root no matter where the hook was invoked from.
ROOT="${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel 2>/dev/null)}"
[ -n "$ROOT" ] && cd "$ROOT" 2>/dev/null || exit 0

# Not a git checkout (e.g. a downloaded zip) → nothing to compare against.
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || exit 0

# --- Throttled, bounded, offline-safe fetch ---------------------------------
now="$(date +%s 2>/dev/null || echo 0)"
last=0
[ -f "$STAMP" ] && last="$(cat "$STAMP" 2>/dev/null || echo 0)"
if [ "$(( now - last ))" -ge "$THROTTLE_SECONDS" ] 2>/dev/null; then
  # BatchMode: fail fast rather than prompt. ConnectTimeout: cap the hang offline.
  GIT_SSH_COMMAND='ssh -o BatchMode=yes -o ConnectTimeout=5' \
    git fetch --quiet origin main 2>/dev/null || true
  mkdir -p .tutor 2>/dev/null
  printf '%s' "$now" > "$STAMP" 2>/dev/null || true
fi

# --- Compare against last-fetched refs (works even when the fetch was skipped) -
behind="$(git rev-list --count HEAD..origin/main 2>/dev/null || echo 0)"
[ "$behind" -gt 0 ] 2>/dev/null || exit 0   # up to date, or can't tell → stay silent

# Can we fast-forward safely? Needs a clean tree, on main, with no local commits.
branch="$(git rev-parse --abbrev-ref HEAD 2>/dev/null)"
ahead="$(git rev-list --count origin/main..HEAD 2>/dev/null || echo 0)"
dirty="$(git status --porcelain 2>/dev/null)"

if [ -z "$dirty" ] && [ "$ahead" -eq 0 ] && [ "$branch" = "main" ]; then
  cat <<EOF
[curriculum-freshness] The learner's course materials are $behind update(s) behind the latest (origin/main), and the working tree is clean so a fast-forward is safe. Before anything else, open your reply with a one-line heads-up that they're behind and offer to update by running \`bash tutor/scripts/update.sh\`. If they agree, run it, then continue the session on the fresh materials.
EOF
else
  reason="you have local edits to tracked course files"
  [ "$branch" != "main" ] && reason="you are on branch '$branch', not main"
  [ "$ahead" -gt 0 ] && reason="you have $ahead local commit(s) not on origin/main"
  cat <<EOF
[curriculum-freshness] The learner's course materials are $behind update(s) behind origin/main, but auto-updating is NOT safe ($reason). Tell the learner they're behind and that you won't auto-update to avoid touching their local state; suggest they run \`bash tutor/scripts/update.sh\`, which explains how to resolve it. Never discard or overwrite their local changes.
EOF
fi
exit 0
