from datetime import UTC, datetime

from app.models import Booking, BookingStatus, NewBooking


class RoomUnavailableError(Exception):
    """The room already has a booking overlapping the requested time."""


class BookingInUseError(Exception):
    """The booking is checked in, so the room is in use."""


class BookingStore:
    """Bookings held in memory. The service has no database."""

    def __init__(self) -> None:
        self._bookings: dict[int, Booking] = {}
        self._next_id = 1

    def list_bookings(self) -> list[Booking]:
        return list(self._bookings.values())

    def find_booking(self, booking_id: int) -> Booking | None:
        return self._bookings.get(booking_id)

    def add_booking(self, new_booking: NewBooking) -> Booking:
        for existing in self._bookings.values():
            if (
                existing.room == new_booking.room
                and new_booking.starts_at < existing.ends_at
                and existing.starts_at < new_booking.ends_at
            ):
                raise RoomUnavailableError
        booking = Booking(
            id=self._next_id,
            room=new_booking.room,
            booked_by=new_booking.booked_by,
            starts_at=new_booking.starts_at,
            ends_at=new_booking.ends_at,
            status=BookingStatus.BOOKED,
            created_at=datetime.now(UTC),
        )
        self._bookings[booking.id] = booking
        self._next_id += 1
        return booking

    def check_in(self, booking_id: int) -> Booking | None:
        booking = self._bookings.get(booking_id)
        if booking is None:
            return None
        booking.status = BookingStatus.CHECKED_IN
        return booking

    def delete_booking(self, booking_id: int) -> bool:
        booking = self._bookings.get(booking_id)
        if booking is None:
            return False
        if booking.status == BookingStatus.CHECKED_IN:
            raise BookingInUseError
        del self._bookings[booking_id]
        return True

    def check_out(self, booking_id: int) -> Booking | None:
        booking = self._bookings.get(booking_id)
        if booking is None:
            return None
        booking.status = BookingStatus.CHECKED_OUT
        return booking

    def clear(self) -> None:
        self._bookings.clear()
        self._next_id = 1


store = BookingStore()
