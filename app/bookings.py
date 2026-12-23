from fastapi import APIRouter, HTTPException, status

from app.models import Booking, NewBooking
from app.store import BookingInUseError, RoomUnavailableError, store

router = APIRouter(prefix="/bookings", tags=["bookings"])


@router.get("", summary="List bookings")
def list_bookings() -> list[Booking]:
    return store.list_bookings()


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    summary="Book a room",
    responses={409: {"description": "The room is already booked for that time"}},
)
def create_booking(new_booking: NewBooking) -> Booking:
    try:
        return store.add_booking(new_booking)
    except RoomUnavailableError:
        raise HTTPException(
            status.HTTP_409_CONFLICT, "The room is already booked for that time"
        ) from None


@router.get(
    "/{booking_id}",
    summary="Get one booking",
    responses={404: {"description": "Booking not found"}},
)
def get_booking(booking_id: int) -> Booking:
    booking = store.find_booking(booking_id)
    if booking is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Booking not found")
    return booking


@router.delete(
    "/{booking_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a booking",
    responses={
        404: {"description": "Booking not found"},
        409: {"description": "The booking is checked in"},
    },
)
def delete_booking(booking_id: int) -> None:
    try:
        deleted = store.delete_booking(booking_id)
    except BookingInUseError:
        raise HTTPException(status.HTTP_409_CONFLICT, "The booking is checked in") from None
    if not deleted:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Booking not found")


@router.post(
    "/{booking_id}/check-in",
    summary="Check in to a booking",
    responses={404: {"description": "Booking not found"}},
)
def check_in(booking_id: int) -> Booking:
    booking = store.check_in(booking_id)
    if booking is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Booking not found")
    return booking


@router.post(
    "/{booking_id}/check-out",
    summary="Check out of a booking",
    responses={404: {"description": "Booking not found"}},
)
def check_out(booking_id: int) -> Booking:
    booking = store.check_out(booking_id)
    if booking is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Booking not found")
    return booking
