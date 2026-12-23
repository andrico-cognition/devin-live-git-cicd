# BOOK-4: Release the next version

Practice ticket. Practises a release.

## What

Release everything merged to `main` since the last tag, following RELEASING.md.

## Acceptance criteria

1. One pull request named `Release <version>` with the version, the regenerated
   `openapi.json` and the changelog entry. Nothing else.
2. The version number follows the rule in RELEASING.md for what changed.
3. Devin stops after opening the pull request and waits for a person to merge.
4. After the merge, Devin pushes the tag and watches the `Release` workflow.

## Done when

The GitHub release exists with the changelog entry and the built package, and Devin has
reported the result.
