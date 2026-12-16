"""Application settings loaded from environment variables (never from code)."""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


class Settings(BaseSettings):
    """Runtime configuration. Secrets come from the environment / secrets manager (NFR-17)."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

    app_env: Literal["local", "test", "staging", "production"] = "local"
    log_level: LogLevel = "INFO"
    api_prefix: str = Field(default="/api/v1", pattern=r"^/[a-z0-9/_-]*$")
    service_name: str = "wealthpilot-api"
    service_version: str = "0.1.0"


@lru_cache
def get_settings() -> Settings:
    return Settings()
