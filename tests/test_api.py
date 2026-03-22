from fastapi.testclient import TestClient

from faststreamlitproject.api.main import app

client = TestClient(app)


def test_health() -> None:
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_get_item() -> None:
    r = client.get("/items/42")
    assert r.status_code == 200
    body = r.json()
    assert body["item_id"] == 42
    assert body["name"] == "Sample item"


def test_create_item() -> None:
    r = client.post("/items", json={"name": "A", "price": 2.5})
    assert r.status_code == 200
    assert r.json()["received"]["name"] == "A"
