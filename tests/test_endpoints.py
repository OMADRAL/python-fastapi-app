from fastapi.testclient import TestClient

from app.main import app


def test_root_message():
    client = TestClient(app)
    res = client.get("/")
    assert res.status_code == 200
    assert res.json() == {"message": "Bonjour de Oumaima - version 2"}


def test_health_ok():
    client = TestClient(app)
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"ok": True}

def test_medicine():
    from fastapi.testclient import TestClient
    from app.main import app

    response = TestClient(app).get("/medicine")
    assert response.status_code == 200
    assert response.json() == {"message": "Medicine API is working"}