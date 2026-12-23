# BOOK-3: Reschedule a booking

Practice ticket. Practises a merge conflict.

## What

Add `PATCH /bookings/{booking_id}` taking a new `starts_at` and `ends_at`.

## Acceptance criteria

1. The booking keeps its ID and gets the new times.
2. 409 if the room is already booked by another booking for the new time.
3. A booking can move to a time overlapping its own old time.
4. 404 if the booking does not exist.
5. 422 if `ends_at` is not after `starts_at`.

## Practise the conflict

After the pull request is open, ask a repo admin to run `scripts/move-main.sh`, or merge any
other change to `app/bookings.py` into `main`. Then ask Devin to bring the pull request up to
date with `main` and resolve the conflicts.

## Done when

The pull request has no conflicts with `main`, every CI check passes and the pull request is
marked ready for review.
