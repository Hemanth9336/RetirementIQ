# Production troubleshooting playbook

Use fictional inputs. Record time, commit, route, HTTP status and correlation ID. Preserve working local services. Confirm whether an issue is local, browser-only or visible to direct HTTPS before restarting or redeploying.

| Symptom | Diagnose and correct | Verify |
| --- | --- | --- |
| Static site blank or HTTP error | Check deploy event, publish path, asset responses and browser console. Confirm Vite output exists. | Load the live URL and rerun desktop/mobile guest flow. |
| API 502/503 | Inspect health, deploy events, provider quota and logs. Check PORT and container bind, or allow for genuine cold startup. | Readiness then FIN-001 with no-store. |
| Port in use | Identify process with `Get-NetTCPConnection -LocalPort 8000 -State Listen`, verify ownership. This occurred locally with an obsolete Uvicorn process. | Compose healthy and unrelated PostgreSQL remains running. |
| Docker unhealthy | Inspect `docker compose ps` and bounded logs. Confirm port, route and parsed configuration. | Both services healthy and portable smoke passes. |
| HTTP 422 | Check machine error code and receiving field. Confirm age order, API fractions and decimal string inputs. | Invalid test safely rejects and corrected fixture passes. |
| HTTP 500 | Correlate sanitized request ID with logs, reproduce locally with synthetic input and isolate the failing module. | Add focused regression before an approved rebuild. |
| CORS rejection | Check exact origin and preflight. Verify environment variable and deployment tier. | Allowed origin passes; disallowed origin receives no allow-origin header. |
| Invalid configuration | Check names and expected format, avoiding exposure of values that are secret. | Report known service settings and healthy startup. |
| Frontend cannot reach API | Confirm the build-time origin, HTTP status and exact CORS. | UI projection uses real API, not an old dev proxy. |
| CI or dependency failure | Inspect failing job, runner and lockfile. Separate registry outages from package changes. | Rerun on the intended SHA and confirm all jobs complete. |
| Numerical mismatch | Check financial version, horizon, nominal basis, unit formatting and independent expected values. | FIN-001, age 61 and annual series match. |
| Broken chart | Confirm returned values, text metrics and chart container dimensions. | SVG bars and no horizontal overflow at both widths. |
| Slow warmed API | Separate network and application durations, request volume and potential saturation. | Repeat bounded synthetic sample and document methodology. |
| Cold start | Check for genuine idle state and allow the normal wake-up interval. Keep the form intact, then retry when offered. | Record whether idle was observed and time to verified projection. |
| Free quota exhausted | Inspect workspace meters. Stop avoidable builds and share the portable option if suspended. | Restore only within the approved zero-cost strategy. |
| Failed deploy or rollback | Compare SHA and config with last good deploy. First deploy has no older Render target; use portable fallback. | Health, results, headers, logs and cost after recovery. |

Except the port bind and prior workflow compatibility incident, these are diagnostic scenarios rather than claims of production incidents. [Verified challenges](09-challenges-and-solutions.md) · [Operations runbook](../operations-runbook.md)
