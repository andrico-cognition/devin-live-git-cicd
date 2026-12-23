from fastapi import FastAPI

from app import __version__
from app.bookings import router as bookings_router
from app.models import Health

app = FastAPI(title="bookings-service", version=__version__)
app.include_router(bookings_router)


@app.get("/health", summary="Check service health", tags=["health"])
def health() -> Health:
    return Health(status="ok", version=__version__)
