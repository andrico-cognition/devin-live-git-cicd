# AGENTS.md

Guidance for AI agents and people changing this repo.

## What this is

bookings-service is a small FastAPI service for booking meeting rooms. It is the demo app
for the Devin Live session on Git, CI/CD and releases.

## Commands

| Task | Command |
|---|---|
| Install | `uv sync` |
| Lint and format check | `uv run ruff check . && uv run ruff format --check .` |
| Fix formatting | `uv run ruff format .` |
| Typecheck | `uv run mypy` |
| Tests | `uv run pytest` |
| Run the API on port 8000 | `uv run uvicorn app.main:app --reload` |

Run lint, typecheck and tests before every push.

CI runs four required checks on every pull request: `lint`, `typecheck`, `test` and
`contract`. The `contract` check compares `openapi.json` with the API in the code. See
README.md for how to regenerate the file.

## Layout

```
app/
  __init__.py   the version, and nowhere else
  main.py       the FastAPI app and GET /health
  bookings.py   the /bookings routes
  models.py     request and response models
  store.py      bookings in memory, and the booking rules
tests/          pytest tests, one behaviour per test
scripts/        the contract check and demo scripts
docs/tickets/   tickets
openapi.json    the committed API contract
```

## Conventions

- Routes stay thin. Booking rules live in `app/store.py`.
- Responses are the models in `app/models.py`.
- Errors the caller can act on are an `HTTPException` with a short, plain `detail`.
  Not found is 404. A request the current state does not allow is 409.
- Name tests as sentences describing behaviour. Every acceptance criterion in a ticket maps
  to at least one test.
- No new dependencies without saying why in the pull request.

## Pull requests

- One ticket per pull request. Put the ticket ID in the title.
- Open the pull request as a draft. Mark the pull request ready for review only when every
  CI check passes.
- After each push, watch the CI run. If a check fails, read the job log, fix the cause and
  push again. Never skip, disable or weaken a check to make CI pass.
- If `main` moves and the pull request has conflicts, merge `main` into the branch and
  resolve the conflicts. Keep both changes. Do not force push.
- When a reviewer comments, make the change in a new commit and reply on the comment with
  what changed.
- A person merges. Do not merge your own pull request.

## Releases

Follow RELEASING.md step by step.
