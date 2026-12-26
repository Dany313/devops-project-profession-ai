import pytest
from starlette.testclient import TestClient as TestClient
from app.main import app

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as client:
        yield client


def test_predict_valid_review(client):
    response = client.post(
        "/predict",
        json={"review": "This product is amazing! I love it."},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["sentiment"] == "positive"
    assert 0.0 <= data["confidence"] <= 1.0

def test_empty_review(client):
    response = client.post("/predict", json={"review": ""})
    assert response.status_code == 400
    assert response.json() == {"detail": "La recensione non può essere vuota"}

def test_missing_field(client):
    response = client.post("/predict", json={})
    assert response.status_code == 422

def test_status(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_metrics(client):
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "text/plain" in response.headers["content-type"]
    assert "prediction_total" in response.text
    assert "prediction_errors_total" in response.text
    assert "prediction_latency_seconds" in response.text
