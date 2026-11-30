"""Guest HTTP adapter. Requests are transient and never logged with their payloads."""

import os
import re
from collections import deque
from decimal import Decimal
from time import monotonic
from typing import Annotated, Literal
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field
from starlette.exceptions import HTTPException
from starlette.datastructures import MutableHeaders

from backend.finance import Inputs, compare, project

Money = Annotated[str, Field(pattern=r"^(0|[1-9][0-9]{0,9})(\.[0-9]{1,2})?$")]
Rate = Annotated[str, Field(pattern=r"^-?(0|[1-9][0-9]*)(\.[0-9]{1,6})?$", max_length=12)]
Age = Annotated[int, Field(ge=18, le=100)]


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class ProjectionInput(StrictModel):
    current_age_years: Age
    retirement_age_years: Age
    existing_savings_inr: Money
    monthly_contribution_inr: Money
    monthly_expenses_today_inr: Money
    annual_return: Rate
    annual_inflation: Rate

    def to_domain(self) -> Inputs:
        values = self.model_dump()
        return Inputs(**{
            field: value if isinstance(value, int) else Decimal(value)
            for field, value in values.items()
        })


class RetirementAgeChange(StrictModel):
    field: Literal["retirement_age_years"]
    value: Age


class ContributionChange(StrictModel):
    field: Literal["monthly_contribution_inr"]
    value: Money


class InflationChange(StrictModel):
    field: Literal["annual_inflation"]
    value: Rate


class ComparisonInput(StrictModel):
    baseline: ProjectionInput
    change: Annotated[RetirementAgeChange | ContributionChange | InflationChange, Field(discriminator="field")]


app = FastAPI(title="RetirementIQ")
recent_requests: deque[float] = deque()
REQUESTS_PER_MINUTE = 120
origins = [value.strip() for value in os.getenv("ALLOWED_ORIGINS", "").split(",") if value.strip()]
if any(not re.fullmatch(r"https://[A-Za-z0-9.-]+(?::[0-9]+)?|http://(?:localhost|127\.0\.0\.1)(?::[0-9]+)?", value) for value in origins):
    raise ValueError("ALLOWED_ORIGINS must contain exact HTTPS or loopback origins")


def error(status: int, code: str, message: str, fields=None) -> JSONResponse:
    payload = {"code": code, "message": message, "request_id": str(uuid4())}
    if fields:
        payload["fields"] = fields
    return JSONResponse({"error": payload}, status_code=status, headers={"Cache-Control": "no-store"})


class RequestGuard:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        async def send_no_store(message):
            if message["type"] == "http.response.start":
                MutableHeaders(scope=message)["Cache-Control"] = "no-store"
            await send(message)

        if scope["method"] != "POST" or scope["path"] not in {
            "/api/v1/projections", "/api/v1/scenario-comparisons",
        }:
            await self.app(scope, receive, send_no_store)
            return

        now = monotonic()
        while recent_requests and now - recent_requests[0] >= 60:
            recent_requests.popleft()
        if len(recent_requests) >= REQUESTS_PER_MINUTE:
            response = error(429, "RATE_LIMITED", "The calculator is busy. Try again shortly.")
            response.headers["Retry-After"] = str(max(1, int(61 - (now - recent_requests[0]))))
            await response(scope, receive, send_no_store)
            return
        recent_requests.append(now)

        request = Request(scope, receive)
        if request.headers.get("content-type", "").split(";", 1)[0].strip().lower() != "application/json":
            await error(400, "MALFORMED_REQUEST", "Send an application/json request.")(scope, receive, send_no_store)
            return

        body = bytearray()
        async for chunk in request.stream():
            if len(body) + len(chunk) > 8192:
                await error(413, "REQUEST_TOO_LARGE", "Request exceeds the size limit.")(scope, receive, send_no_store)
                return
            body.extend(chunk)

        delivered = False

        async def replay():
            nonlocal delivered
            if delivered:
                return await receive()
            delivered = True
            return {"type": "http.request", "body": bytes(body), "more_body": False}

        await self.app(scope, replay, send_no_store)


app.add_middleware(RequestGuard)
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["POST"], allow_headers=["Content-Type"])


@app.exception_handler(RequestValidationError)
async def validation_error(_request, exc):
    if any(item["type"] == "json_invalid" for item in exc.errors()):
        return error(400, "MALFORMED_REQUEST", "Send a valid JSON request.")
    fields = []
    known = ProjectionInput.model_fields.keys() | {"baseline", "change", "field", "value"}
    for item in exc.errors():
        if item["type"] == "extra_forbidden":
            continue
        location = item["loc"][1:]
        if len(location) == 3 and location[0] == "change":
            location = (location[0], location[-1])
        path = "/" + "/".join(str(key) for key in location if key in known)
        fields.append({"path": path, "code": "INVALID_FIELD", "message": "Check the format and supported range."})
    return error(422, "VALIDATION_FAILED", "Check the submitted fields.", fields)


@app.exception_handler(HTTPException)
async def http_error(_request, exc):
    codes = {404: "NOT_FOUND", 405: "METHOD_NOT_ALLOWED"}
    return error(exc.status_code, codes.get(exc.status_code, "REQUEST_FAILED"), "The request could not be completed.")


@app.exception_handler(Exception)
async def unexpected_error(_request, _exc):
    return error(500, "INTERNAL_ERROR", "The request could not be completed.")


def domain_error(field: str, prefix: str = ""):
    return error(422, "VALIDATION_FAILED", "Check the submitted fields.", [
        {"path": f"{prefix}/{field}", "code": "INVALID_FIELD",
         "message": "Use a supported value and check the age order or scenario change."},
    ])


@app.post("/api/v1/projections")
def run_projection(payload: ProjectionInput):
    try:
        inputs = payload.to_domain()
    except ValueError as exc:
        return domain_error(str(exc))
    return project(inputs)


@app.post("/api/v1/scenario-comparisons")
def run_comparison(payload: ComparisonInput):
    try:
        baseline = payload.baseline.to_domain()
    except ValueError as exc:
        return domain_error(str(exc), "/baseline")
    change = payload.change
    value = change.value if isinstance(change.value, int) else Decimal(change.value)
    try:
        return compare(baseline, change.field, value)
    except ValueError:
        return domain_error("value", "/change")


@app.get("/health/live")
def liveness():
    return {"status": "live"}


@app.get("/health/ready")
def readiness():
    return {"status": "ready"}
