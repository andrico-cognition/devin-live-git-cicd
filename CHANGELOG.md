# Changelog

Newest release first. One section per release, in the form `## <version> (<date>)`.

## 1.1.0 (2026-12-23)

### Added

- Check out of a booking with `POST /bookings/{booking_id}/check-out`. A booking's `status`
  can now be `checked_out`. (#2)
- Delete a booking with `DELETE /bookings/{booking_id}`, which frees the room for that time.
  A checked-in booking cannot be deleted and returns 409. (#1)

## 1.0.0 (2026-12-23)

### Added

- Book a room, list bookings and read one booking.
- Check in to a booking.
- A room cannot be booked twice for the same time.
- Health endpoint reporting the service version.
