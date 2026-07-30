from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pydantic import SecretStr

from app.core.config import Settings
from app.main import create_app


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    settings = Settings(
        environment="test",
        database_path=tmp_path / "test.db",
        verification_provider="local",
        jwt_secret=SecretStr("test-secret-that-is-long-enough-for-tests"),
    )
    with TestClient(create_app(settings)) as test_client:
        yield test_client
