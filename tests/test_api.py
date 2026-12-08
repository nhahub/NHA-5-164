import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from api.app import app

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


def example():
    return json.loads(
        (ROOT / "models/example_request.json").read_text(
            encoding="utf-8"
        )
    )[0]


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["selected_model"] == "random_forest"


def test_prediction(client):
    response = client.post("/predict", json=example())
    assert response.status_code == 200

    result = response.json()[0]
    assert 0 <= result["churn_probability"] <= 1
    assert result["churn_prediction"] == int(
        result["churn_probability"] >= result["threshold"]
    )


def test_batch_prediction(client):
    response = client.post(
        "/predict", json=[example(), example()]
    )
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_missing_field(client):
    record = example()
    del record["Contract"]

    response = client.post("/predict", json=record)
    assert response.status_code == 422


def test_invalid_category(client):
    record = example()
    record["Contract"] = "invalid"

    response = client.post("/predict", json=record)
    assert response.status_code == 422


def test_empty_payload(client):
    response = client.post("/predict", json=[])
    assert response.status_code == 422


def test_malformed_json(client):
    response = client.post(
        "/predict",
        content="{",
        headers={"Content-Type": "application/json"}
    )
    assert response.status_code == 422
    assert client.get("/health").status_code == 200
