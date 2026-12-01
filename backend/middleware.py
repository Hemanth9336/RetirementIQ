"""HTTP guards and structured logging without request contents."""

import json
import logging
from collections import deque
from time import monotonic
from uuid import uuid4

from fastapi import Request
from starlette.datastructures import Headers, MutableHeaders
from starlette.middleware.cors import CORSMiddleware
from starlette.requests import ClientDisconnect
from starlette.responses import Response
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from backend.errors import error, request_id


class RequestContext:
    def __init__(self, app: ASGIApp, log_level: str) -> None:
        self.app = app
        self.logger = logging.getLogger("retirementiq.requests")
        self.log_level = logging.getLevelNamesMapping()[log_level]

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        correlation_id = str(uuid4())
        token = request_id.set(correlation_id)
        start = monotonic()
        status = None

        async def send_response(message: Message) -> None:
            nonlocal status
            if message["type"] == "http.response.start":
                status = message["status"]
                headers = MutableHeaders(scope=message)
                headers["X-Request-ID"] = correlation_id
                headers["Cache-Control"] = "no-store"
            await send(message)

        try:
            await self.app(scope, receive, send_response)
        finally:
            try:
                level = logging.ERROR if status is None or status >= 500 else logging.INFO
                if level >= self.log_level:
                    self.logger.log(level, json.dumps({
                        "event": "http_request",
                        "request_id": correlation_id,
                        "status": status,
                        "duration_ms": round((monotonic() - start) * 1000, 2),
                    }))
            finally:
                request_id.reset(token)


class JsonCORS(CORSMiddleware):
    def preflight_response(self, request_headers: Headers) -> Response:
        response = super().preflight_response(request_headers)
        if response.status_code != 400:
            return response
        headers = {
            name: value for name, value in response.headers.items()
            if name not in {"content-type", "content-length"}
        }
        return error(400, "CORS_REJECTED", "The browser request is not allowed.", headers=headers)


class RequestGuard:
    def __init__(self, app: ASGIApp, paths: frozenset[str], requests_per_minute: int) -> None:
        self.app = app
        self.paths = paths
        self.requests_per_minute = requests_per_minute
        self.recent_requests: deque[float] = deque()

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        started = False

        async def send_response(message: Message) -> None:
            nonlocal started
            if message["type"] == "http.response.start":
                started = True
            await send(message)

        try:
            if scope["method"] == "POST" and scope["path"] in self.paths:
                await self.guard_post(scope, receive, send_response)
            else:
                await self.app(scope, receive, send_response)
        except ClientDisconnect:
            return
        except Exception:
            if started:
                # Do not propagate the original exception message to server logs.
                raise RuntimeError("API response interrupted") from None
            response = error(500, "INTERNAL_ERROR", "The request could not be completed.")
            await response(scope, receive, send_response)

    async def guard_post(self, scope: Scope, receive: Receive, send: Send) -> None:
        now = monotonic()
        while self.recent_requests and now - self.recent_requests[0] >= 60:
            self.recent_requests.popleft()
        if len(self.recent_requests) >= self.requests_per_minute:
            response = error(
                429, "RATE_LIMITED", "The calculator is busy. Try again shortly.",
                headers={"Retry-After": str(max(1, int(61 - (now - self.recent_requests[0]))))},
            )
            await response(scope, receive, send)
            return
        self.recent_requests.append(now)

        request = Request(scope, receive)
        if request.headers.get("content-type", "").split(";", 1)[0].strip().lower() != "application/json":
            response = error(400, "MALFORMED_REQUEST", "Send an application/json request.")
            await response(scope, receive, send)
            return

        body = bytearray()
        async for chunk in request.stream():
            if len(body) + len(chunk) > 8192:
                response = error(413, "REQUEST_TOO_LARGE", "Request exceeds the size limit.")
                await response(scope, receive, send)
                return
            body.extend(chunk)

        delivered = False

        async def replay() -> Message:
            nonlocal delivered
            if delivered:
                return await receive()
            delivered = True
            return {"type": "http.request", "body": bytes(body), "more_body": False}

        await self.app(scope, replay, send)
