from fastapi.testclient import TestClient


def test_a_new_service_has_no_bookings(client: TestClient) -> None:
    assert client.get("/bookings").json() == []


def test_booking_a_room_returns_the_booking(
    client: TestClient, new_booking: dict[str, str]
) -> None:
    response = client.post("/bookings", json=new_booking)

    assert response.status_code == 201
    booking = response.json()
    assert booking["id"] == 1
    assert booking["room"] == "Lovelace"
    assert booking["booked_by"] == "ada@example.com"
    assert booking["status"] == "booked"


def test_a_booking_must_end_after_it_starts(
    client: TestClient, new_booking: dict[str, str]
) -> None:
    new_booking["ends_at"] = new_booking["starts_at"]

    assert client.post("/bookings", json=new_booking).status_code == 422


def test_a_room_cannot_be_booked_twice_for_the_same_time(
    client: TestClient, new_booking: dict[str, str]
) -> None:
    client.post("/bookings", json=new_booking)
    overlapping = new_booking | {
        "starts_at": "2030-01-15T10:30:00Z",
        "ends_at": "2030-01-15T11:30:00Z",
    }

    response = client.post("/bookings", json=overlapping)

    assert response.status_code == 409
    assert response.json() == {"detail": "The room is already booked for that time"}


def test_back_to_back_bookings_are_allowed(client: TestClient, new_booking: dict[str, str]) -> None:
    client.post("/bookings", json=new_booking)
    next_slot = new_booking | {
        "starts_at": "2030-01-15T11:00:00Z",
        "ends_at": "2030-01-15T12:00:00Z",
    }

    assert client.post("/bookings", json=next_slot).status_code == 201


def test_another_room_can_be_booked_for_the_same_time(
    client: TestClient, new_booking: dict[str, str]
) -> None:
    client.post("/bookings", json=new_booking)

    response = client.post("/bookings", json=new_booking | {"room": "Hopper"})

    assert response.status_code == 201


def test_bookings_are_listed(client: TestClient, new_booking: dict[str, str]) -> None:
    client.post("/bookings", json=new_booking)
    client.post("/bookings", json=new_booking | {"room": "Hopper"})

    assert [booking["id"] for booking in client.get("/bookings").json()] == [1, 2]


def test_one_booking_can_be_read_by_id(client: TestClient, new_booking: dict[str, str]) -> None:
    client.post("/bookings", json=new_booking)

    response = client.get("/bookings/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_reading_an_unknown_booking_returns_404(client: TestClient) -> None:
    response = client.get("/bookings/99")

    assert response.status_code == 404
    assert response.json() == {"detail": "Booking not found"}


def test_checking_in_sets_the_status(client: TestClient, new_booking: dict[str, str]) -> None:
    client.post("/bookings", json=new_booking)

    response = client.post("/bookings/1/check-in")

    assert response.status_code == 200
    assert response.json()["status"] == "checked_in"
    assert client.get("/bookings/1").json()["status"] == "checked_in"


def test_checking_in_to_an_unknown_booking_returns_404(client: TestClient) -> None:
    assert client.post("/bookings/99/check-in").status_code == 404


def test_deleting_a_booking_returns_204_with_no_body(
    client: TestClient, new_booking: dict[str, str]
) -> None:
    client.post("/bookings", json=new_booking)

    response = client.delete("/bookings/1")

    assert response.status_code == 204
    assert response.content == b""


def test_a_deleted_booking_can_no_longer_be_read_or_listed(
    client: TestClient, new_booking: dict[str, str]
) -> None:
    client.post("/bookings", json=new_booking)
    client.post("/bookings", json=new_booking | {"room": "Hopper"})

    client.delete("/bookings/1")

    assert client.get("/bookings/1").status_code == 404
    assert [booking["id"] for booking in client.get("/bookings").json()] == [2]


def test_a_room_can_be_booked_again_after_its_booking_is_deleted(
    client: TestClient, new_booking: dict[str, str]
) -> None:
    client.post("/bookings", json=new_booking)
    client.delete("/bookings/1")

    assert client.post("/bookings", json=new_booking).status_code == 201


def test_deleting_an_unknown_booking_returns_404(client: TestClient) -> None:
    response = client.delete("/bookings/99")

    assert response.status_code == 404
    assert response.json() == {"detail": "Booking not found"}


def test_a_checked_in_booking_cannot_be_deleted(
    client: TestClient, new_booking: dict[str, str]
) -> None:
    client.post("/bookings", json=new_booking)
    client.post("/bookings/1/check-in")

    response = client.delete("/bookings/1")

    assert response.status_code == 409
    assert response.json() == {"detail": "The booking is checked in"}
    assert client.get("/bookings/1").status_code == 200


def test_a_checked_out_booking_can_be_deleted(
    client: TestClient, new_booking: dict[str, str]
) -> None:
    client.post("/bookings", json=new_booking)
    client.post("/bookings/1/check-in")
    client.post("/bookings/1/check-out")

    assert client.delete("/bookings/1").status_code == 204


def test_checking_out_sets_the_status(client: TestClient, new_booking: dict[str, str]) -> None:
    client.post("/bookings", json=new_booking)
    client.post("/bookings/1/check-in")

    response = client.post("/bookings/1/check-out")

    assert response.status_code == 200
    assert response.json()["status"] == "checked_out"


def test_checking_out_of_an_unknown_booking_returns_404(client: TestClient) -> None:
    assert client.post("/bookings/99/check-out").status_code == 404
