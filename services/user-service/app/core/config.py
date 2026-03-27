import json
from pathlib import Path
from typing import Any
from typing import Annotated

from pydantic import field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


USER_SERVICE_ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    DATABASE_URL: str
    CORS_ORIGINS: Annotated[list[str], NoDecode]
    PRODUCT_GRPC_TARGET: str
    AUTH_COOKIE_SECURE: bool

    model_config = SettingsConfigDict(
        env_file=USER_SERVICE_ENV_FILE,
        extra="ignore",
        case_sensitive=False,
    )

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: Any) -> Any:
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value


env = Settings()
