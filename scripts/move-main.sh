#!/usr/bin/env bash
# Demo beat: main moves while a pull request is open.
#
# Merges the prepared change on demo/main-moves into main through a pull request. The change
# adds a check-out endpoint and renames a store helper, so any open pull request touching the
# bookings routes gets a conflict.
#
# Needs the GitHub CLI, signed in as a repo admin. Safe to run twice.
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
REPO="${REPO:-$(gh repo view --json nameWithOwner --jq .nameWithOwner)}"
SOURCE="demo/main-moves"

git fetch --quiet origin main "$SOURCE"

if git show origin/main:app/bookings.py | grep -q "check-out"; then
  echo "main already has the check-out change. Nothing to do."
  exit 0
fi

branch="main-moves-$(date +%s)"
worktree="$(mktemp -d)"
trap 'git worktree remove --force "$worktree" >/dev/null 2>&1 || true' EXIT

git worktree add --quiet -b "$branch" "$worktree" origin/main
git -C "$worktree" cherry-pick "origin/$SOURCE" >/dev/null
git -C "$worktree" push --quiet origin "$branch"

url="$(gh pr create --repo "$REPO" --base main --head "$branch" \
  --title "BOOK-5: Check out of a booking" \
  --body "Adds \`POST /bookings/{booking_id}/check-out\` and renames the store helper \`get_booking\` to \`find_booking\`.")"

gh pr merge "$url" --repo "$REPO" --squash --admin --delete-branch
git branch -D "$branch" >/dev/null 2>&1 || true

echo "main moved: $url"
