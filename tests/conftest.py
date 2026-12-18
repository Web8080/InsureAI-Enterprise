import os, sys, tempfile
# Isolated test DB and storage, set before app import
_tmp = tempfile.mkdtemp(prefix="insureai-test-")
os.environ["DATABASE_URL"] = f"sqlite:///{_tmp}/test.db"
os.environ["OBJECT_STORAGE_DIR"] = f"{_tmp}/storage"
os.environ["SEED_DEMO_DATA"] = "true"
os.environ["SEED_PASSWORD"] = "ChangeMe123!"
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))

import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture(scope="session")
def client():
    with TestClient(app) as c:
        yield c


def login(client, email, password="ChangeMe123!"):
    r = client.post("/api/v1/auth/login", json={"email": email, "password": password})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}, r.json()


@pytest.fixture(scope="session")
def handler(client):
    return login(client, "claims@example.test")[0]


@pytest.fixture(scope="session")
def manager(client):
    return login(client, "manager@example.test")[0]


@pytest.fixture(scope="session")
def customer(client):
    return login(client, "customer@example.test")[0]


@pytest.fixture(scope="session")
def admin(client):
    return login(client, "admin@example.test")[0]
