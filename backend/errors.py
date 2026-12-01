"""Stable, payload-free HTTP error envelopes."""

from contextvars import ContextVar
from uuid import uuid4

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from starlette.exceptions import HTTPException

request_id: ContextVar[str | None] = ContextVar("request_id", default=None)


class FieldError(BaseModel):
    path: str
    code: str
    message: str


class ErrorDetail(BaseModel):
    code: str
    message: str
    request_id: str
    fields: list[FieldError] | None = None


class ErrorEnvelope(BaseModel):
    error: ErrorDetail


def error(
    status: int, code: str, message: str, fields: list[dict[str, str]] | None = None,
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    detail = ErrorDetail(
        code=code, message=message, request_id=request_id.get() or str(uuid4()), fields=fields or None
    )
    return JSONResponse(
        ErrorEnvelope(error=detail).model_dump(exclude_none=True),
        status_code=status,
        headers={**(headers or {}), "Cache-Control": "no-store"},
    )


FIELD_ERRORS = {
    "missing": ("REQUIRED_FIELD", "Provide this field."),
    "financial_range": ("OUT_OF_RANGE", "Use a value within the supported range."),
    "greater_than_equal": ("OUT_OF_RANGE", "Use a value within the supported range."),
    "less_than_equal": ("OUT_OF_RANGE", "Use a value within the supported range."),
    "scenario_age_order": ("AGE_ORDER", "Retirement age must be at least current age."),
    "scenario_unchanged": ("NO_SCENARIO_CHANGE", "Choose a value different from the baseline."),
    "extra_forbidden": ("UNSUPPORTED_FIELD", "Remove unsupported fields."),
    "age_order": ("AGE_ORDER", "Retirement age must be at least current age."),
    "union_tag_invalid": ("UNSUPPORTED_SCENARIO_FIELD", "Choose a supported scenario field."),
}


def validation_handler(known_fields: set[str]):
    async def handle_validation(_request: Request, exc: RequestValidationError) -> JSONResponse:
        if any(item["type"] == "json_invalid" for item in exc.errors()):
            return error(400, "MALFORMED_REQUEST", "Send a valid JSON request.")
        fields = []
        for item in exc.errors():
            location = item["loc"][1:]
            if item["type"] == "extra_forbidden":
                location = location[:1] if len(location) > 1 and location[0] in {"baseline", "change"} else ()
            elif item["type"] in {"scenario_age_order", "scenario_unchanged"}:
                location = ("change", "value")
            elif len(location) == 3 and location[0] == "change":
                location = (location[0], location[-1])
            path = "/" + "/".join(str(key) for key in location if key in known_fields)
            code, message = FIELD_ERRORS.get(
                item["type"], ("INVALID_FIELD", "Check the field type and format.")
            )
            fields.append({"path": path, "code": code, "message": message})
        return error(422, "VALIDATION_FAILED", "Check the submitted fields.", fields)
    return handle_validation


async def http_error(_request: Request, exc: HTTPException) -> JSONResponse:
    codes = {404: "NOT_FOUND", 405: "METHOD_NOT_ALLOWED"}
    # Preserve the framework-generated Allow header for method errors.
    headers = {name: value for name, value in (exc.headers or {}).items() if name.lower() == "allow"}
    return error(
        exc.status_code, codes.get(exc.status_code, "REQUEST_FAILED"),
        "The request could not be completed.", headers=headers,
    )
