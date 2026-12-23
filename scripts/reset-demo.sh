#!/usr/bin/env bash
# Puts the repo back to the start of the demo.
#
#   - closes open pull requests and deletes their branches, except pull requests labelled
#     "reference"
#   - deletes releases and tags newer than v1.0.0
#   - adds one commit to main restoring the files to the demo-start tag
#
# Merged and closed pull requests stay as they are, so reference runs survive a reset.
# main is never force pushed. Needs the GitHub CLI, signed in as a repo admin.
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
REPO="${REPO:-$(gh repo view --json nameWithOwner --jq .nameWithOwner)}"
KEEP_TAGS="demo-start v1.0.0"

echo "Resetting $REPO to demo-start. Press Enter to continue, Ctrl-C to stop."
read -r _

gh pr list --repo "$REPO" --state open --json number,headRefName,labels \
  --jq '.[] | select([.labels[].name] | index("reference") | not) | "\(.number) \(.headRefName)"' |
  while read -r number branch; do
    echo "Closing pull request #$number"
    case "$branch" in
      main | demo/*) gh pr close "$number" --repo "$REPO" ;;
      *) gh pr close "$number" --repo "$REPO" --delete-branch ;;
    esac
  done

git fetch --quiet --tags --prune --prune-tags origin
for tag in $(git tag --list); do
  case " $KEEP_TAGS " in *" $tag "*) continue ;; esac
  echo "Deleting release and tag $tag"
  gh release delete "$tag" --repo "$REPO" --yes --cleanup-tag 2>/dev/null ||
    git push --quiet origin ":refs/tags/$tag"
  git tag -d "$tag" >/dev/null
done

git fetch --quiet origin main
if [ "$(git rev-parse 'origin/main^{tree}')" = "$(git rev-parse 'demo-start^{tree}')" ]; then
  echo "main already matches demo-start."
else
  commit="$(git commit-tree 'demo-start^{tree}' -p origin/main -m "Reset the demo to demo-start")"
  git push --quiet origin "$commit:refs/heads/main"
  echo "main restored to demo-start."
fi

echo "Done. Wait for the four checks to pass on main before the next run."
