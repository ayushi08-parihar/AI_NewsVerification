from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    app_name: str = "VeriNews API"
    environment: Literal["development", "test", "production"] = "development"
    api_prefix: str = "/api/v1"
    database_path: Path = BACKEND_DIR / "data" / "verinews.db"
    cors_origins: str = "http://localhost:3000"
    jwt_secret: SecretStr = SecretStr("change-me-before-production")
    jwt_expire_minutes: int = 60 * 24
    openai_api_key: SecretStr | None = None
    openai_model: str = "gpt-5.5"
    verification_provider: Literal["auto", "openai", "local"] = "auto"
    max_article_characters: int = 50_000
    max_download_bytes: int = 2_000_000
    request_timeout_seconds: float = 15.0
    verification_max_claims: int = 5
    verification_concurrency: int = 3
    verification_max_tool_calls: int = 4

    model_config = SettingsConfigDict(
        env_file=(".env", "backend/.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def allowed_origins(self) -> list[str]:
        return [
            origin.strip() for origin in self.cors_origins.split(",") if origin.strip()
        ]

    @property
    def use_openai(self) -> bool:
        if self.verification_provider == "local":
            return False
        if self.verification_provider == "openai":
            return True
        return bool(
            self.openai_api_key
            and self.openai_api_key.get_secret_value().strip()
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()
