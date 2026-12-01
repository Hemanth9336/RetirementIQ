"""FastAPI composition root and ASGI entry point."""

import logging
import sys

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException

from backend.api import API_PREFIX, GUEST_POST_PATHS, ProjectionInput, guest_router, health_router
from backend.config import Settings
from backend.errors import http_error, validation_handler
from backend.middleware import JsonCORS, RequestContext, RequestGuard


def configure_logging() -> None:
    logger = logging.getLogger("retirementiq")
    logger.setLevel(logging.DEBUG)
    if not logger.handlers:
        output = logging.StreamHandler(sys.stdout)
        output.setFormatter(logging.Formatter("%(message)s"))
        logger.addHandler(output)


def create_app(settings: Settings | None = None) -> FastAPI:
    if settings is None:
        settings = Settings.from_environment()
    api = FastAPI(title="RetirementIQ", version="1.0.0")
    api.include_router(guest_router, prefix=API_PREFIX)
    api.include_router(health_router)
    api.add_exception_handler(
        RequestValidationError,
        validation_handler(set(ProjectionInput.model_fields) | {"baseline", "change", "field", "value", "detail"}),
    )
    api.add_exception_handler(HTTPException, http_error)
    api.add_middleware(RequestGuard, paths=GUEST_POST_PATHS, requests_per_minute=settings.requests_per_minute)
    api.add_middleware(
        JsonCORS,
        allow_origins=settings.allowed_origins,
        allow_methods=["POST", "GET"],
        allow_headers=["Content-Type"],
        expose_headers=["X-Request-ID"],
    )
    api.add_middleware(RequestContext, log_level=settings.log_level)
    return api


configure_logging()
app = create_app()
