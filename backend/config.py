"""Validated settings for local use and Render."""

import os
import re
from typing import Literal
from urllib.parse import urlsplit

from pydantic import BaseModel, Field, ValidationError, field_validator


class Settings(BaseModel):
    allowed_origins: tuple[str, ...] = ()
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    requests_per_minute: int = Field(default=120, ge=1, le=3600)

    @field_validator("allowed_origins")
    @classmethod
    def validate_origins(cls, origins: tuple[str, ...]) -> tuple[str, ...]:
        for origin in origins:
            try:
                parts = urlsplit(origin)
                port = parts.port
            except ValueError:
                raise ValueError("Use exact HTTPS or HTTP loopback origins.") from None
            if not re.fullmatch(
                r"https://[A-Za-z0-9.-]+(?::[0-9]+)?|http://(?:localhost|127\.0\.0\.1)(?::[0-9]+)?", origin
            ) or port == 0:
                raise ValueError("Use exact HTTPS or HTTP loopback origins.")
        return tuple(dict.fromkeys(origins))

    @classmethod
    def from_environment(cls) -> "Settings":
        values = {
            "allowed_origins": tuple(
                value.strip() for value in os.getenv("ALLOWED_ORIGINS", "").split(",") if value.strip()
            ),
            "log_level": os.getenv("LOG_LEVEL", "INFO").upper(),
            "requests_per_minute": os.getenv("REQUESTS_PER_MINUTE", "120"),
        }
        try:
            return cls.model_validate(values)
        except ValidationError as exc:
            # Configuration errors can include the original environment value.
            invalid = ", ".join(str(error["loc"][0]) for error in exc.errors(include_input=False))
            raise RuntimeError(f"Invalid API configuration: {invalid}") from None
