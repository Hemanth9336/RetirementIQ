# RetirementIQ REST API specification

**Status:** Guest-first v1 scope approved. Private, AI and PDF routes document deferred capabilities. The [OpenAPI document](openapi.json) defines request and response schemas, parameters, authentication and error responses. Based on the [PRD](PRD.md), [architecture](system-architecture.md), [database design](database-design.md), and [financial specification](financial-calculation-specification.md).

## Endpoints

Use the same-origin Vite proxy locally and HTTPS with exact-origin CORS and credentials disabled on Render. Request and response bodies are JSON except for PDF attachments and provider redirects. Health probes are unversioned.

| Method and path | Access | JSON body | Success |
| --- | --- | --- | --- |
| GET `/api/v1/auth/register` | Public | — | 303 |
| GET `/api/v1/auth/login` | Public | — | 303 |
| GET `/api/v1/auth/callback` | Public | — | 303 |
| GET `/api/v1/auth/csrf` | Session | — | 200 Csrf |
| POST `/api/v1/auth/logout` | Session + CSRF | — | 204 |
| GET `/api/v1/users/me` | Session | — | 200 User |
| DELETE `/api/v1/users/me` | Session + CSRF | — | 204 |
| POST `/api/v1/financial-profile` | Session + CSRF | Inputs | 201 Profile |
| GET `/api/v1/financial-profile` | Session | — | 200 Profile |
| PUT `/api/v1/financial-profile` | Session + CSRF | Inputs | 200 Profile |
| DELETE `/api/v1/financial-profile` | Session + CSRF | — | 204 |
| POST `/api/v1/projections` | Public | Inputs | 200 Projection |
| POST `/api/v1/scenario-comparisons` | Public | CompareInput | 200 Comparison |
| POST `/api/v1/scenarios` | Session + CSRF | ScenarioCreate | 201 Scenario |
| GET `/api/v1/scenarios` | Session | — | 200 Page |
| GET `/api/v1/scenarios/{scenario_id}` | Session | — | 200 Scenario |
| PATCH `/api/v1/scenarios/{scenario_id}` | Session + CSRF | ScenarioRename | 200 Scenario |
| DELETE `/api/v1/scenarios/{scenario_id}` | Session + CSRF | — | 204 |
| GET `/api/v1/education/topics` | Public | — | 200 Topics |
| GET `/api/v1/education/topics/{slug}` | Public | — | 200 Topic |
| POST `/api/v1/ai/explanations` | Public | AiInput | 200 AiExplanation |
| GET `/api/v1/scenarios/{scenario_id}/report` | Session | — | 200 PDF |
| GET `/health/live` | Public | — | 200 Live |
| GET `/health/ready` | Public | — | 200 Ready |

### Guest-first route disposition

| Route group | P0 disposition |
| --- | --- |
| `POST /api/v1/projections`, `POST /api/v1/scenario-comparisons`, `GET /health/live`, `GET /health/ready` | Active. Existing guest request and response contracts apply. |
| `/api/v1/auth/*`, `/api/v1/users/me`, `/api/v1/financial-profile`, `/api/v1/scenarios*` | Deferred draft, unmounted in P0. Edit guest inputs and compare in temporary application state. No private resource, session, deletion or report operation. |
| `/api/v1/education/topics*`, `/api/v1/ai/explanations` | API routes deferred. P0 can explain approved assumptions with deterministic frontend copy. |

The checked-in OpenAPI document retains deferred designs for traceability. The running service's OpenAPI shows the mounted contract.

### Accounts and authorization (deferred)

Registration and login start a browser navigation to the proposed managed identity provider. The provider handles credentials and verification. Verify the callback with state, nonce and PKCE. Redirect only to approved destinations. The callback establishes a Secure, HttpOnly, SameSite=Lax session cookie. Private writes send the session-bound token from `GET /auth/csrf` as `X-CSRF-Token`. Account deletion requires explicit confirmation via `X-Confirm-Account-Deletion: true` and recent reauthentication. Logout revokes the session and clears the cookie. Stale sessions must fail owner resolution and cannot recreate an account.

Derive ownership from the verified session for every private operation. Use the same 404 for missing and other-owner objects. Disabled features return 404 or have no route. Use `Cache-Control: no-store` for financial and authentication responses. Keep guest data transient and credentials and financial payloads out of logs. Rate-limit public computation and AI requests. Probes expose no dependency details. Readiness depends only on enabled required services, independent of AI.

### Profiles, scenarios and comparison

POST creates a singleton owned financial profile and returns 409 if it exists. PUT replaces its inputs and returns 404 when absent. Deleting the profile preserves independent saved scenarios. Deleting the account removes owned data under the approved retention and revocation policy.

Scenario creation accepts only a name and inputs. The backend computes and stores the versioned result. List summaries are ordered by `created_at DESC, id DESC`, with a default limit of 20 and allowed range of 1–100. Use an opaque, owner-bound cursor and return `next_cursor: null` on the last page. A PATCH may rename metadata only, if approved. To change financial inputs, save a new snapshot.

For comparison, submit baseline inputs and a `change` object, for example `{"field":"monthly_contribution_inr","value":"18000.00"}`. Accept exactly one genuinely different retirement age, monthly contribution, or inflation value. Recompute both runs with the same engine version. Preserve the baseline and label each result's horizon. Version 1 omits money deltas across scenarios. Use a lower or higher retirement age for early or delayed retirement, a lower or higher contribution, or a different inflation assumption within the approved limits. Investment return changes and multi-field variants require approval to expand the contract. Each request accepts one variant and the guest request guard caps the JSON body at 8 KiB.

Add `?detail=annual` to include `annual_projection_inr` and `annual_projection_basis` in both results. Each array starts at the first completed accumulation year and contains a nominal INR amount for each year-end. A zero-horizon run has an empty array. The default response remains unchanged. Compare additional variants through independent requests using the same baseline.

## Optional annual projection details

Use `POST /api/v1/projections?detail=annual` with the same guest request body. The response includes every baseline field plus `annual_projection_inr`, `annual_projection_basis`, `assumptions` and `limitations`. The series starts at the first completed accumulation year and each element is nominal INR at its own year-end. An immediate retirement gives an empty series. Input expenses are present-day INR. The baseline retirement expenses are inflation-adjusted to the retirement date. The baseline response is unchanged when the query is omitted. Estimated retirement income requires approved withdrawal assumptions and remains deferred.

## Financial validation and example

Ages must be integers from 18 through 100, with retirement age at least current age. Money inputs are nonnegative INR decimal strings with at most two fractional places. Existing savings are capped at INR 1 billion. Monthly contributions and expenses are capped at INR 100 million each. Annual rates are effective decimal fractions with at most six fractional places. Return is bounded by −0.90 and 0.30 and inflation by −0.10 and 0.25. Bounds are inclusive under the guest-first design closure. The [Pydantic models](../backend/api.py) enforce string types, decimal precision, numeric bounds and age order before running the engine. The guest contract has seven required inputs. Life expectancy, monthly income and post-retirement assumptions belong to deferred models. Unsupported fields are rejected and guest inputs are processed transiently.

Projection responses serialize INR amounts and funding percentages to two fractional digits. Monthly effective return is a decimal fraction with twelve fractional digits. A true zero target yields a null funding ratio. A positive target that rounds to INR 0.00 retains its numeric ratio. Response validation checks wire types and precision; the financial engine owns rounding and the calculation rules.

Example request to `POST /api/v1/projections`:

```json
{
  "current_age_years": 26,
  "retirement_age_years": 60,
  "existing_savings_inr": "500000.00",
  "monthly_contribution_inr": "15000.00",
  "monthly_expenses_today_inr": "35000.00",
  "annual_return": "0.10",
  "annual_inflation": "0.06"
}
```

Example response from the independent fixture:

```json
{
  "calculation_version": "baseline-25x-v1",
  "money_basis": "nominal_at_retirement",
  "currency": "INR",
  "retirement_age_years": 60,
  "years_to_retirement": 34,
  "months_to_retirement": 408,
  "monthly_effective_return": "0.007974140429",
  "projected_corpus_inr": "58949977.83",
  "monthly_expenses_at_retirement_inr": "253785.88",
  "annual_expenses_at_retirement_inr": "3045430.62",
  "required_corpus_inr": "76135765.40",
  "funding_ratio_percent": "77.43",
  "shortfall_inr": "17185787.57",
  "net_funding_position_inr": "-17185787.57",
  "funding_status": "shortfall"
}
```

Use the 25× annual expense heuristic, at least 60 significant decimal digits internally, and half-even rounding at output. Published money has two fractional digits. Funding ratio uses two percentage-point decimals, so `"77.43"` means 77.43%. An annual return of `"0.10"` means 10%. The monthly effective fraction uses 12 decimals. With a zero target, return null funding ratio, zero shortfall and `zero_target`. A small signed funding difference rounding to zero uses `balanced_to_paise` when the target is nonzero. Use decimal-safe frontend formatting and label nominal retirement values and today's INR inputs.

## Machine-readable errors

Errors handled by the API use this envelope. The optional `fields` array identifies known fields with JSON Pointers. The API uses `/` as its request-level marker. Unsupported keys are reported at the request or enclosing known section without echoing the key or value. Comparison value errors use `/change/value`.

The guest validation codes are `REQUIRED_FIELD`, `INVALID_FIELD`, `OUT_OF_RANGE`, `AGE_ORDER`, `UNSUPPORTED_FIELD`, `UNSUPPORTED_SCENARIO_FIELD` and `NO_SCENARIO_CHANGE`. The top-level code remains `VALIDATION_FAILED` for 422 responses. Malformed JSON returns 400 with `MALFORMED_REQUEST`.

```json
{
  "error": {
    "code": "VALIDATION_FAILED",
    "message": "Check the highlighted fields.",
    "request_id": "example-request",
    "fields": [
      {
        "path": "/retirement_age_years",
        "code": "AGE_ORDER",
        "message": "Retirement age must be at least current age."
      }
    ]
  }
}
```

| Status | Example stable code | Meaning |
| --- | --- | --- |
| 400 | MALFORMED_REQUEST, INVALID_CURSOR | JSON, callback or cursor cannot be read |
| 401 | SESSION_REQUIRED, IDENTITY_REJECTED | Authentication failed |
| 403 | CSRF_FAILED, REAUTH_REQUIRED | Private write precondition failed |
| 404 | NOT_FOUND | Resource unavailable to requester |
| 409 | PROFILE_EXISTS, SAVE_LIMIT_REACHED | Resource state conflict |
| 413 | REQUEST_TOO_LARGE | Body exceeds approved limits |
| 422 | VALIDATION_FAILED | A field or calculation is invalid |
| 429 | RATE_LIMITED | Wait for the Retry-After interval |
| 500 | INTERNAL_ERROR | Unexpected error |
| 503 | SERVICE_UNAVAILABLE | Required dependency unavailable |

Keep public errors safe and diagnostic detail redacted on the server. Preserve form inputs and allow retry after recoverable errors.

## Frontend and database review

- The SPA can run a fictional baseline and variant without signing in, display the engine's amounts and assumptions, and use the same result on the readiness dashboard. The profile maps to the singleton owner row and ages derive the represented accumulation horizon. A separate drawdown horizon remains out of the baseline.
- Scenario list ordering matches the proposed database index. Snapshots contain authoritative inputs, version and result. The proposed rename is metadata-only and needs approval because the database design currently calls for delete and resave. No calculation data changes during rename.
- Education returns bounded bundled plain text. The optional AI draft accepts only a reviewed topic slug and returns AI text or curated fallback. Result-specific explanation is pending FR-10/D-07 approval of a minimized context contract. The assistant cannot calculate projections. Keep the core flow usable when it is unavailable.
- The optional PDF draft renders one owned saved scenario on demand, including its date, monetary basis, model version and assumptions. There is no public link or persisted file. Comparison report coverage under FR-11 remains open.

Resolve identity and private feature scope (D-02), financial bounds and comparison conventions (D-03–D-04), retention and reauthentication (D-05), and optional AI and PDF scope (D-07) before implementation. The contract uses [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.0.html).
