import pytest
from fastapi.testclient import TestClient

from week_two.app import app


@pytest.fixture
def client():
    return TestClient(app)
