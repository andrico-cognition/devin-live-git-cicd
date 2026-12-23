# Releasing bookings-service

A release is one pull request, then one tag. A person approves the pull request. The tag
starts the release workflow.

Versions follow semantic versioning: a new endpoint or field is a minor release, a fix is a
patch release, a breaking change to the API is a major release.

## 1. Open the release pull request

1. Start from an up to date `main`. Every CI check on `main` must pass.
2. Find what changed since the last release:
   `git log --merges --oneline v<last version>..main`, plus the merged pull requests.
3. Set the new version in `app/__init__.py`. The version lives nowhere else in the code.
4. Regenerate the contract, since the version is part of the contract:
   `uv run python scripts/openapi.py --write`
5. Add a section at the top of `CHANGELOG.md`: `## <version> (<today's date>)`, with the
   changes under `### Added`, `### Changed` or `### Fixed`. One line per merged pull
   request, written for someone who uses the API.
6. Open one pull request named `Release <version>`. The pull request has only the version,
   `openapi.json`, `uv.lock` if the lock file changed, and the changelog.
7. Stop. A person reviews and merges the pull request.

## 2. Tag the release

Only after the release pull request is merged:

1. Check `main` has the merged release commit and every CI check on that commit passes.
2. Tag that commit and push the tag:
   `git tag v<version> && git push origin v<version>`
3. The `Release` workflow starts from the tag. The workflow checks the tag matches the
   version, runs the four checks, builds the package and creates the GitHub release with the
   changelog entry.
4. Watch the workflow until it finishes. Report the result with a link to the release, or
   the failing step and the cause from the log.

## Rules

- Never tag before the release pull request is merged.
- Never move or delete a tag after the push. If a release is wrong, release a new patch
  version.
- No other changes ride along in a release pull request.
