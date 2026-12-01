# Guest-first technical reference

The [PRD](PRD.md) is the requirements baseline. The [traceability matrix](requirements-traceability.md) maps each requirement to tests and evidence. The [test report](test-report.md) records the verified public application and test successor separately. This page describes the active guest implementation. Historical alternatives remain in the [architecture decision records](adr/README.md), including the superseded Azure proposal.

## Components

```mermaid
flowchart LR
  Browser["React guest session"] -->|"JSON"| API["FastAPI routes and Pydantic"]
  API --> Engine["Deterministic Decimal engine"]
  API --> Logs["Payload-free request summaries"]
```

```mermaid
sequenceDiagram
  participant G as Guest browser
  participant A as FastAPI
  participant F as Decimal engine
  G->>A: POST financial inputs or baseline and one change
  A->>A: Check body, request budget and input schema
  A->>F: Pass immutable validated inputs
  F-->>A: Rounded projection results
  A-->>G: Typed JSON, no-store and correlation ID
  Note over G: Results are held in temporary React state
```

The two POST routes are /api/v1/projections and /api/v1/scenario-comparisons. Both support the optional detail=annual query. Health probes are /health/live and /health/ready. See [REST contract and OpenAPI](api-specification.md) and [financial specification](financial-calculation-specification.md). The frontend does not calculate authoritative results. No app-level financial persistence or external API calls are required.

## Configuration

| Setting | Purpose |
| --- | --- |
| ALLOWED_ORIGINS | Backend comma-separated exact allowed origins. Leave empty for the same-origin local proxy. In hosting use the exact frontend HTTPS origin. |
| LOG_LEVEL | Payload-free application log threshold. Default INFO. |
| REQUESTS_PER_MINUTE | Process-wide guest request budget. Default 120. |
| PORT | Runtime port for the Docker API. Default 8000 for the image. |
| API_PROXY_TARGET | Optional Vite dev and preview proxy destination. Defaults to the loopback API on port 8000. |
| VITE_API_BASE_URL | Frontend build-time API origin for separate hosted origins. Leave empty for the local proxy. |

Accounts and durable private scenarios require identity and data retention controls. They are outside the approved ₹0 release. PostgreSQL and paid AI dependencies remain deferred. The [Render deployment runbook](release-deployment-runbook.md) covers the planned static frontend and Docker backend, with provider HTTPS and auto-deploy disabled. Hosting and external privacy checks remain pending.

## Repository layout for this release

| Area | Actual path and role |
| --- | --- |
| Frontend | frontend/src/ contains the React entry point, utilities and Vitest coverage. Browser tests live in frontend/e2e/. The portable frontend image uses frontend/Dockerfile. |
| Backend | backend/ contains FastAPI routes, schemas, settings, middleware and the independent finance module. The app entry point is backend.main:app. Dependencies are pinned in backend/requirements.txt and backend/requirements-dev.txt. The backend image uses the root Dockerfile. |
| Shared tests | tests/ contains Python unit and API suites. tests/fixtures/ contains the independent financial fixtures. |
| Packaging | Root compose.yaml packages local services. Root render.yaml is the planned Render Blueprint. Neither requires a separate Compose filename alias. |
| Documentation | docs/build-readiness.md is the existing readiness report. docs/adr/ preserves design decisions. |
| Evidence and tools | codex-evidence/ retains historical folder names and maps them to the eight stages in its lifecycle audit. Project skills use .agents/skills/. GitHub automation and templates are under .github/. Local verification is under scripts/. Some packaging and automation files await publication approval. |

Keep these paths for this release. A directory split or packaging migration would change tested entry points and references and should be proposed separately if needed.
