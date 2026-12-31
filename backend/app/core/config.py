from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    app_name: str = "CampusASK API"
    environment: str = "development"
    api_v1_prefix: str = "/api/v1"
    database_url: str | None = None

    model_config = SettingsConfigDict(
        env_prefix="CAMPUSASK_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
