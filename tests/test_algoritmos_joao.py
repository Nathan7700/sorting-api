from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_quick_sort_ordena_corretamente():
    resp = client.post("/sort", json={"algorithm": "quick", "numbers": [5, 2, 9, 1]})
    assert resp.status_code == 200
    body = resp.json()
    assert body["sorted"] == [1, 2, 5, 9]
    assert body["execution_time_ms"] >= 0


def test_merge_sort_ordena_corretamente():
    resp = client.post("/sort", json={"algorithm": "merge", "numbers": [5, 2, 9, 1]})
    assert resp.status_code == 200
    body = resp.json()
    assert body["sorted"] == [1, 2, 5, 9]
    assert body["execution_time_ms"] >= 0


def test_health_retorna_200():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}
