from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.store import store


@pytest.fixture
def client() -> Iterator[TestClient]:
    store.clear()
    yield TestClient(app)
    store.clear()


@pytest.fixture
def new_booking() -> dict[str, str]:
    return {
        "room": "Lovelace",
        "booked_by": "ada@example.com",
        "starts_at": "2030-01-15T10:00:00Z",
        "ends_at": "2030-01-15T11:00:00Z",
    }
