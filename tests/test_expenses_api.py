from fastapi.testclient import TestClient


def _sample(**overrides) -> dict:
    payload = {
        "amount": 12.5,
        "category": "food",
        "description": "lunch",
        "date": "2026-05-26",
    }
    payload.update(overrides)
    return payload


def test_health(client: TestClient) -> None:
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_create_and_list(client: TestClient) -> None:
    r = client.post("/expenses", json=_sample())
    assert r.status_code == 201
    created = r.json()
    assert created["amount"] == 12.5
    assert "id" in created

    r = client.get("/expenses")
    assert r.status_code == 200
    assert len(r.json()) == 1


def test_get_by_id(client: TestClient) -> None:
    created = client.post("/expenses", json=_sample()).json()
    r = client.get(f"/expenses/{created['id']}")
    assert r.status_code == 200
    assert r.json()["id"] == created["id"]


def test_get_not_found(client: TestClient) -> None:
    r = client.get("/expenses/00000000-0000-0000-0000-000000000000")
    assert r.status_code == 404


def test_update(client: TestClient) -> None:
    created = client.post("/expenses", json=_sample()).json()
    r = client.put(
        f"/expenses/{created['id']}",
        json={"amount": 99.0, "category": "travel"},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["amount"] == 99.0
    assert body["category"] == "travel"
    assert body["description"] == "lunch"


def test_update_not_found(client: TestClient) -> None:
    r = client.put(
        "/expenses/00000000-0000-0000-0000-000000000000",
        json={"amount": 1.0},
    )
    assert r.status_code == 404


def test_delete(client: TestClient) -> None:
    created = client.post("/expenses", json=_sample()).json()
    r = client.delete(f"/expenses/{created['id']}")
    assert r.status_code == 204
    assert client.get(f"/expenses/{created['id']}").status_code == 404


def test_delete_not_found(client: TestClient) -> None:
    r = client.delete("/expenses/00000000-0000-0000-0000-000000000000")
    assert r.status_code == 404


def test_validation_amount_must_be_positive(client: TestClient) -> None:
    r = client.post("/expenses", json=_sample(amount=-1))
    assert r.status_code == 422
