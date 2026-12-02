from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
ENTRADA = [5, 2, 9, 1, 5, 6]
ESPERADO = [1, 2, 5, 5, 6, 9]


def test_bubble_sort_ordena_corretamente():
    r = client.post("/sort", json={"algorithm": "bubble", "numbers": ENTRADA})
    assert r.status_code == 200
    assert r.json()["sorted"] == ESPERADO
    assert r.json()["comparisons"] > 0


def test_selection_sort_ordena_corretamente():
    r = client.post("/sort", json={"algorithm": "selection", "numbers": ENTRADA})
    assert r.status_code == 200
    assert r.json()["sorted"] == ESPERADO
    assert r.json()["comparisons"] > 0


def test_algoritmo_inexistente_retorna_400():
    r = client.post("/sort", json={"algorithm": "xyz", "numbers": [3, 1, 2]})
    assert r.status_code == 400
    assert "error" in r.json()
