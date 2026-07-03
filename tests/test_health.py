import pytest
from fastapi.testclient import TestClient

from backend.app.main import app


@pytest.fixture(scope="module")
def client():
    return TestClient(app)


def test_health_endpoint(client):
    r = client.get('/api/')
    assert r.status_code in (200, 404)  # root may not be defined; ensure app loads
