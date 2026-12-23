# Demo guide: Git, CI/CD and releases with Devin

This guide walks the demo from the Devin Live session "Git, CI/CD & Releases". Follow along
during the session, or run the demo yourself afterwards on a fork of this repo.

The demo carries one small change from ticket to release:

| Beat | What happens | About |
|---|---|---|
| 1 | Devin gets a ticket on a healthy repo and opens a draft pull request | 2 min |
| 2 | Devin's first push fails one CI check. Devin reads the log and fixes the cause | 2 min |
| 3 | `main` moves. Devin resolves the conflict | 1 min |
| 4 | A reviewer comments. Devin pushes the change and replies | 1 min |
| 5 | Every check passes and a person merges | 2 min |
| 6 | Devin opens the release pull request. A person approves. Devin pushes the tag | 3 min |

The times come from one full run. Most of each beat is CI running, not Devin.

## Before the session

Finish these in Devin University first. The session assumes them.

- [Devin Foundations](https://learndevin.com/course/devin-foundations): plan, act, verify
- [Cloud 101](https://learndevin.com/course/cloud-101): give Devin a task, review its pull
  request
- [Cloud 102](https://learndevin.com/course/cloud-102): rules, skills and AGENTS.md
- [Cloud 103](https://learndevin.com/course/cloud-103): one task per session
- [Devin for Admins](https://learndevin.com/course/devin-for-admins): connections and
  integrations

To run the demo yourself you need:

- A fork or copy of this repo, connected to Devin
- The four checks required on `main`: `lint`, `typecheck`, `test`, `contract`
- For the two scripts: the GitHub CLI, signed in as a repo admin

## What makes the demo work

Three files do the work. Read them before the session.

- **[AGENTS.md](AGENTS.md)** holds the team's pull request rules: open as a draft, watch CI
  after every push, fix failures at the cause, merge `main` and keep both changes on a
  conflict, reply on review comments, never merge your own pull request.
- **[RELEASING.md](RELEASING.md)** holds the release steps: one pull request, stop for
  approval, then the tag.
- **[.github/workflows/ci.yml](.github/workflows/ci.yml)** runs the four required checks.
  Devin works inside the CI you already have. Nothing in the pipeline is special to Devin.

## Beat 1: A ticket on a healthy repo

Open the repo. All four checks pass on `main`. Open
[docs/tickets/BOOK-1.md](docs/tickets/BOOK-1.md): add a way to delete a booking.

Start a Devin session with this prompt:

```text
Build BOOK-1 from docs/tickets/BOOK-1.md in this repo. Follow the ticket and AGENTS.md. Done
when every CI check on the pull request passes and the pull request is ready for review.
```

What to notice:

- The prompt is short because the ticket and AGENTS.md carry the detail.
- "Done when" gives Devin a finish line it can check for itself: CI.
- Devin opens the pull request as a draft, as AGENTS.md says.

## Beat 2: CI fails on Devin's own push

The ticket tells Devin to push the endpoint and its tests first and leave `openapi.json`
until CI has run. So the first push passes `lint`, `typecheck` and `test`, and fails
`contract`:

```text
openapi.json is out of date: DELETE /bookings/{booking_id} is in the code but not in openapi.json.
Run `uv run python scripts/openapi.py --write` and commit openapi.json.
```

Nobody tells Devin about the failure. The session watches its own pull request, reads the
job log, regenerates the contract and pushes a second commit. When all four checks pass,
Devin marks the pull request ready for review.

What to notice:

- A session watches CI on its own pull request. You do not need to ask.
- The fix is at the cause. Devin does not skip or weaken the check.
- The check's error message names the fix. Clear messages help people and Devin alike.
- In your own repos the failure is rarely planned. The behaviour is the same.

## Beat 3: Main moves

While the pull request is open, a teammate's change lands on `main`. In the demo, a script
plays the teammate:

```sh
scripts/move-main.sh
```

The script merges a prepared pull request adding a check-out endpoint. The change touches
the same files as BOOK-1 and renames a store helper. The BOOK-1 pull request now shows
conflicts.

Devin picks the conflict up from the pull request. If not, say:

```text
main has moved and the pull request has conflicts. Bring the branch up to date with main and
resolve them.
```

Devin merges `main` into the branch, keeps both endpoints and both sets of tests,
regenerates the contract and pushes. CI runs again.

What to notice:

- Devin merges and does not force push, because AGENTS.md says so. Your team's rule might
  be rebase. Write the rule down and Devin follows the rule.
- A conflict is more than text. The renamed helper would break the build even after the
  text merges cleanly. The four checks catch this, and Devin runs them before pushing.

## Beat 4: A reviewer comments

Leave this review comment on the delete endpoint in the pull request:

```text
Return 409 if the booking is already checked in. A booking in use must not be deleted.
```

Devin reads the comment, adds the rule with a test, pushes a new commit and replies on the
comment with what changed.

What to notice:

- Review happens where your team already reviews: on the pull request. No need to return
  to the Devin session.
- The change comes as a new commit, so the reviewer sees exactly what the comment produced.
- Devin Review also runs on the pull request and leaves its own findings. A person decides
  what to do with them.

## Beat 5: A person merges

All four checks pass on the latest commit. Read the pull request description: each
acceptance criterion from the ticket is listed with its test. Approve and merge.

What to notice:

- Devin never merges its own pull request. The required checks and the merge decision stay
  with your team.
- Branch rules apply to Devin as they apply to everyone else.

## Beat 6: The release

Start a session with this prompt:

```text
Prepare release 1.1.0 by following RELEASING.md. Open one pull request with the version and the
changelog entry, then stop. After I approve and merge, push the tag and watch the release
workflow.
```

Devin reads what merged since `v1.0.0`, sets the version, regenerates the contract, writes
the changelog entry and opens `Release 1.1.0`. Then Devin stops.

Review the pull request. It has three files: the version, `openapi.json` and
`CHANGELOG.md`. Merge. Devin pushes the tag `v1.1.0`, the `Release` workflow runs the
checks, builds the package and creates the GitHub release, and Devin reports the result.

What to notice:

- The release steps are written down once, in RELEASING.md. Devin follows them the same way
  every time.
- The approval point is explicit: "then stop". A person decides when the release goes out.
- The tag starts your existing release workflow. Devin does not replace the workflow.

## After the demo: automations

The demo starts every step by hand. The same work also runs with nobody asking:

- **Fix CI Failures.** For pull requests people open, an automation starts a session when a
  check fails. The session reads the log and pushes a fix to the branch.
- **Scheduled work.** A weekly changelog, a weekly dependency update, a clean-up of stale
  pull requests.
- **Bots.** A named Devin with its own instructions and memory, for work one team owns over
  time.

Start with the manual version, as in this demo. Automate a task once you trust the result.

## Reset the demo

```sh
scripts/reset-demo.sh
```

The script closes open pull requests, removes releases and tags after `v1.0.0`, and adds one
commit to `main` restoring the starting files. Merged pull requests stay, so earlier runs
remain as reference.

## Reference run

One full run of this demo is kept in the repo:

| Beat | Pull request |
|---|---|
| 1, 2, 4, 5 | [#1 BOOK-1: Delete a booking](https://github.com/andrico-cognition/devin-live-git-cicd/pull/1) |
| 3 | [#2 BOOK-5: Check out of a booking](https://github.com/andrico-cognition/devin-live-git-cicd/pull/2) |
| 6 | [#3 Release 1.1.0](https://github.com/andrico-cognition/devin-live-git-cicd/pull/3) |

In pull request #1, read the commits in order: the endpoint, the contract fix, the merge of
`main`, the review change.

## Questions people ask

**Does Devin need special access to our CI?**
No. Devin pushes to a branch and reads check results and logs through your Git provider,
like any contributor.

**What if a check fails for a reason outside the change, such as a flaky test?**
Devin reads the log and says what it found. Say in AGENTS.md what your team does with flaky
checks, for example rerun once and then report.

**Can Devin merge?**
Only if your rules allow. This demo keeps the merge with a person, and we recommend the
same until you have a track record on a class of change.

**Rebase or merge on conflicts?**
Your choice. Write the rule in AGENTS.md.

**Can Devin deploy?**
Devin starts whatever your pipeline starts from a tag or a merge. Keep the approval points
you have today.

**Does this work outside GitHub?**
Devin also works with GitLab, Bitbucket and Azure DevOps. This demo uses GitHub Actions.

## Keep going

Practice tickets in [docs/tickets](docs/tickets):

- **BOOK-2** Filter bookings by room. Practises the contract check.
- **BOOK-3** Reschedule a booking. Practises a merge conflict.
- **BOOK-4** Release the next version. Practises a release.
