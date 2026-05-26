import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.repository import get_repository


@pytest.fixture(autouse=True)
def _reset_repo():
    get_repository().clear()
    yield
    get_repository().clear()


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)
