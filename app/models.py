from datetime import datetime
from enum import StrEnum
from typing import Self

from pydantic import BaseModel, Field, model_validator


class BookingStatus(StrEnum):
    BOOKED = "booked"
    CHECKED_IN = "checked_in"
    CHECKED_OUT = "checked_out"


class NewBooking(BaseModel):
    room: str = Field(min_length=1)
    booked_by: str = Field(min_length=1)
    starts_at: datetime
    ends_at: datetime

    @model_validator(mode="after")
    def ends_after_it_starts(self) -> Self:
        if self.ends_at <= self.starts_at:
            raise ValueError("ends_at must be after starts_at")
        return self


class Booking(BaseModel):
    id: int
    room: str
    booked_by: str
    starts_at: datetime
    ends_at: datetime
    status: BookingStatus
    created_at: datetime


class Health(BaseModel):
    status: str
    version: str
