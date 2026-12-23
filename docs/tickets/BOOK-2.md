# BOOK-2: Filter bookings by room

Practice ticket. Practises the contract check.

## What

`GET /bookings` takes an optional `room` query parameter and returns only that room's
bookings.

## Acceptance criteria

1. `GET /bookings?room=Lovelace` returns only bookings for the room Lovelace.
2. `GET /bookings` with no parameter returns every booking, as today.
3. A room with no bookings returns an empty list, not an error.

## Done when

Every CI check on the pull request passes, including `contract`, and the pull request is
marked ready for review.
