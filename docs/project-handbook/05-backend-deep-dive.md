# Backend deep dive

Uvicorn runs the ASGI app exported as `backend.main:app`. `create_app` configures logging, attaches middleware and exception handlers, and mounts guest and health routes. ASGI middleware handles request/response messages asynchronously. FastAPI executes the synchronous guest `def` handlers in its worker-thread mechanism. Decimal is CPU work. An async signature alone neither increases throughput nor makes CPU computation parallel.

| Module | Path from input to output | Failure and test surface |
| --- | --- | --- |
| [main](../../backend/main.py) | Constructs FastAPI from validated settings and registers context, CORS, guard and errors. | Configuration and health cases in [foundation tests](../../tests/test_api_foundation.py). |
| [config](../../backend/config.py) | Reads `ALLOWED_ORIGINS`, `LOG_LEVEL` and `REQUESTS_PER_MINUTE`. Checks HTTPS or HTTP loopback origins and rate bounds. | Startup failure names configuration fields and avoids echoing their raw values. |
| [api](../../backend/api.py) | Strict request fields, decimal string validation and discriminated scenario input become immutable domain data. Maps values into typed default and annual responses. | [Schema tests](../../tests/test_financial_schemas.py), [API tests](../../tests/test_finance.py). |
| [middleware](../../backend/middleware.py) | Provides request ID, metadata logging, no-store and guest request guards. Enforces bounded JSON and rate limits. | Guard tests cover bad length, media type and rate. Per-process limits reset on restart. |
| [errors](../../backend/errors.py) | Maps validation and HTTP errors into an envelope with machine codes, safe messages and field paths. | Error response masks request values. Correlate with the response request ID. |
| [finance](../../backend/finance.py) | Runs a local Decimal context and computes projection or two independent results. | Domain bounds, zero horizon, precision and known examples in [engine tests](../../tests/test_finance_engine.py). |

```python
inputs = payload.to_domain()
result = project(inputs)
```

That small boundary makes the engine usable by independent tests, and makes a change in API validation easier to localize. Clients may request `?detail=annual` without changing the default JSON shape. `/health/live` checks the process endpoint. `/health/ready` is the configured provider health route, with no external dependency to probe. Keep request metadata scoped and avoid logging full payloads or error objects.

[OpenAPI contract](../api-specification.md) · [Reference fixtures](../../tests/fixtures/financial-calculation-reference.json)

## Follow selected source excerpts

In [main.py](../../backend/main.py), route inclusion keeps API versioning distinct from infrastructure health:

```python
api.include_router(guest_router, prefix=API_PREFIX)
api.include_router(health_router)
```

In [config.py](../../backend/config.py), Pydantic validates environment-derived values before service construction. Invalid values surface a sanitized startup error. In [middleware.py](../../backend/middleware.py), an ASGI response wrapper sets the two contract headers before forwarding:

```python
headers["X-Request-ID"] = correlation_id
headers["Cache-Control"] = "no-store"
```

Read [errors.py](../../backend/errors.py) alongside an invalid-age test. Find where the field and machine code originate, then note which details are withheld from logs. For an interview, distinguish typed schema failures from infrastructure startup errors. Check the default and annual route decorators in [api.py](../../backend/api.py) to see how FastAPI documents both return shapes.
