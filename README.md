# bookings-service

A small API for booking meeting rooms. This repo is the demo app for the Devin Live session
"Git, CI/CD & Releases". Use the repo to practise pull requests, CI checks, merge conflicts,
review comments and releases with Devin.

## Run the service

You need [uv](https://docs.astral.sh/uv/). uv installs Python 3.12 for you.

```sh
uv sync
uv run uvicorn app.main:app --reload
```

The service listens on port 8000. Interactive API docs are at `http://localhost:8000/docs`.
Bookings live in memory and are gone after a restart.

## The API

| Method and path | What happens |
|---|---|
| `GET /health` | Returns the status and the version |
| `GET /bookings` | Lists bookings |
| `POST /bookings` | Books a room. 409 if the room is already booked for that time |
| `GET /bookings/{booking_id}` | Returns one booking, or 404 |
| `POST /bookings/{booking_id}/check-in` | Checks in to a booking, or 404 |
| `POST /bookings/{booking_id}/check-out` | Checks out of a booking, or 404 |

```sh
curl -X POST localhost:8000/bookings -H 'content-type: application/json' -d '{
  "room": "Lovelace",
  "booked_by": "ada@example.com",
  "starts_at": "2030-01-15T10:00:00Z",
  "ends_at": "2030-01-15T11:00:00Z"
}'
```

## The four required checks

Every pull request runs four independent checks. All four must pass before a merge.

| Check | What the check does | Run locally |
|---|---|---|
| `lint` | ruff lint rules and formatting | `uv run ruff check . && uv run ruff format --check .` |
| `typecheck` | mypy in strict mode | `uv run mypy` |
| `test` | pytest | `uv run pytest` |
| `contract` | `openapi.json` matches the API in the code | `uv run python scripts/openapi.py --check` |

### The API contract

`openapi.json` is the contract other teams build against. FastAPI generates the contract from
the code, and the committed file must match. After any change to a route, a model or the
version, regenerate the file and commit the result:

```sh
uv run python scripts/openapi.py --write
```

## Releases

A release is one pull request with the version and the changelog, then a tag. The tag starts
the `Release` workflow, which runs the checks, builds the package and creates the GitHub
release. The steps are in [RELEASING.md](RELEASING.md).

## Tickets

Tickets live in [docs/tickets](docs/tickets). `BOOK-1` is the ticket used in the live
session. The others are for practice afterwards.

## Demo scripts

For presenters. Both need the GitHub CLI and admin rights on the repo.

| Script | What the script does |
|---|---|
| `scripts/move-main.sh` | Merges a prepared change into `main`, so an open pull request touching the bookings routes gets a conflict |
| `scripts/reset-demo.sh` | Puts the repo back to the start of the demo |

See [DEMO_GUIDE.md](DEMO_GUIDE.md) for the full run.
