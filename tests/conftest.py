import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture(scope="module")
def acme_token(client):
    response = client.post(
        "/auth/login",
        json={"email": "admin@acme.com", "password": "password123"}
    )
    return response.json().get("access_token")

@pytest.fixture(scope="module")
def apex_token(client):
    response = client.post(
        "/auth/login",
        json={"email": "admin@apex.com", "password": "password123"}
    )
    return response.json().get("access_token")
