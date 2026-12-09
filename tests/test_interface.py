from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_interface_web_e_servida_na_raiz():
    resp = client.get("/")
    assert resp.status_code == 200
    assert "text/html" in resp.headers["content-type"]
    assert "Sorting API" in resp.text


def test_version_retorna_versao():
    resp = client.get("/version")
    assert resp.status_code == 200
    assert "version" in resp.json()


def test_lista_acima_de_10000_itens_e_rejeitada():
    resp = client.post("/sort", json={"algorithm": "quick", "numbers": list(range(10001))})
    assert resp.status_code == 400


def test_lista_de_10000_itens_e_aceita():
    resp = client.post("/sort", json={"algorithm": "merge", "numbers": list(range(10000, 0, -1))})
    assert resp.status_code == 200
    assert resp.json()["sorted"][:3] == [1, 2, 3]
