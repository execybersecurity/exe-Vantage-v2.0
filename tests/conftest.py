import pytest
from fastapi.testclient import TestClient
from vantage.api import app
from vantage.store import store

@pytest.fixture
def client():
    store._events.clear()
    return TestClient(app)
