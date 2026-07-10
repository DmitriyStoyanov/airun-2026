#!/usr/bin/env bash
# update.sh — pull the latest curriculum. Pull-only, fast-forward-only, never pushes.
#
# This repo is read-only for learners: the script only ever *pulls*. It fast-forwards
# the local `main` to `origin/main` when the working tree is clean, and refuses (with a
# plain-English explanation) when it isn't. It never stashes, force-updates, discards
# local work, or pushes anything.

set -u

ROOT="${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel 2>/dev/null)}"
if [ -z "$ROOT" ] || ! cd "$ROOT" 2>/dev/null; then
  echo "Couldn't find the curriculum repo. cd into your course folder and try again."
  exit 1
fi

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "This folder isn't a git checkout, so there's nothing to pull."
  echo "You probably downloaded a zip — re-clone the course with git to receive updates."
  exit 1
fi

BRANCH="$(git rev-parse --abbrev-ref HEAD 2>/dev/null)"

echo "Checking for curriculum updates…"
# BatchMode: fail fast instead of prompting. ConnectTimeout: don't hang when offline.
if ! GIT_SSH_COMMAND='ssh -o BatchMode=yes -o ConnectTimeout=8' \
     git fetch --quiet origin main 2>/dev/null; then
  echo "Couldn't reach the remote (you're offline, or your access / SSH key needs attention)."
  echo "Nothing was changed — try again once you're back online."
  exit 1
fi

behind="$(git rev-list --count HEAD..origin/main 2>/dev/null || echo 0)"
if [ "$behind" -eq 0 ] 2>/dev/null; then
  echo "✓ Already up to date with the latest materials."
  exit 0
fi

# --- Guardrails: only fast-forward a clean main that is strictly behind. -----
if [ "$BRANCH" != "main" ]; then
  echo "You're on branch '$BRANCH', not 'main'. This course expects you on main."
  echo "Switch back with:   git switch main     then re-run this script."
  exit 1
fi

ahead="$(git rev-list --count origin/main..HEAD 2>/dev/null || echo 0)"
if [ "$ahead" -gt 0 ] 2>/dev/null; then
  echo "You have $ahead local commit(s) that aren't upstream. This course is read-only —"
  echo "you shouldn't need to commit here, and pushing isn't part of the workflow."
  echo "Your notes and progress live in .tutor/profile.md, which git never touches."
  echo "If you're unsure what these commits are, ask your tutor before updating."
  exit 1
fi

if [ -n "$(git status --porcelain 2>/dev/null)" ]; then
  echo "You have uncommitted local edits to course files, so I won't auto-update"
  echo "(I'd never discard your work). The files with changes are:"
  git status --short
  echo
  echo "Your personal profile (.tutor/profile.md) is safe — git ignores it, so updating"
  echo "would never touch it. The files above are tracked course files."
  echo "If those changes are ones you don't need, undo them with:  git restore <file>"
  echo "then re-run this script. If you want to keep them, ask your tutor first."
  exit 1
fi

# Clean, on main, strictly behind → a fast-forward is safe. Local only; no push.
if git merge --ff-only origin/main >/dev/null 2>&1; then
  echo "✓ Updated to the latest curriculum — pulled $behind new update(s)."
  echo "  Your profile and progress in .tutor/profile.md were left untouched."
  exit 0
else
  echo "The update couldn't fast-forward cleanly, so nothing was changed."
  echo "No work was lost — ask your tutor to help sort it out."
  exit 1
fi
