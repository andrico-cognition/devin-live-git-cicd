# BOOK-1: Delete a booking

## Why

People book a room and then the meeting moves. Today the booking stays and the room looks
taken. Callers need a way to remove a booking.

## What

Add `DELETE /bookings/{booking_id}`.

## Acceptance criteria

1. Deleting a booking returns 204 with no body.
2. After the delete, `GET /bookings/{booking_id}` returns 404 and the booking is gone from
   `GET /bookings`.
3. After the delete, the room can be booked again for the same time.
4. Deleting a booking that does not exist returns 404 with `{"detail": "Booking not found"}`.

## How we work on this one

- One pull request, no other changes.
- Push the endpoint and its tests first. Leave `openapi.json` until CI has run on the pull
  request.

## Done when

Every CI check on the pull request passes and the pull request is marked ready for review.
