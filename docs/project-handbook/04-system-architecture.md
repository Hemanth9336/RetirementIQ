# System architecture

## Context and trust boundary

```mermaid
flowchart LR
  U[Guest browser] -->|HTTPS GET| CDN[Render Static Site]
  U -->|HTTPS JSON POST| API[Render Free Docker API]
  API --> V[Pydantic boundary]
  V --> F[Deterministic Decimal module]
  API --> L[Metadata logs]
  G[Public GitHub] -->|Approved manual deployment| CDN
  G -->|Approved manual deployment| API
```

The browser origin is public and input is untrusted. Interface state lives only for the current page session. The API enforces exact-origin CORS for browser access and validates requests regardless of origin. Python calculation functions take typed inputs and contain no HTTP, storage or AI dependencies. There is no service-to-service HTTP call within the API container.

## Projection sequence

```mermaid
sequenceDiagram
  participant G as Guest
  participant R as React
  participant A as FastAPI
  participant F as Engine
  G->>R: Enter INR and assumptions
  R->>R: Validate and normalize input
  R->>A: POST projection JSON
  A->>A: Guard, validate and map
  alt Valid profile
    A->>F: project immutable Inputs
    F-->>A: Rounded projection
    A-->>R: HTTP 200 with no-store
    R-->>G: Metrics and chart
  else Invalid profile
    A-->>R: Safe error envelope and request ID
    R-->>G: Field or submission feedback
  end
```

## Scenario sequence

```mermaid
sequenceDiagram
  participant U as Guest
  participant R as React
  participant A as API
  participant F as Finance
  U->>R: Edit one assumption
  R->>A: Submit prior baseline and typed change
  A->>F: Compare baseline and immutable variant
  F->>F: Project each independently
  F-->>A: Both results and horizon flag
  A-->>R: Separate nominal amounts
  R-->>U: Compare and disclose different horizons
```

## Portable deployment and CI

```mermaid
flowchart TD
  P[Git push or pull request] --> T[Verify source and Chromium]
  P --> A[Audit pins and Compose smoke]
  L[Local browser] --> N[Nginx container]
  N -->|API proxy| F[FastAPI container]
  O[Owner-approved deploy] --> S[Render static CDN]
  O --> W[Render Docker service]
```

The local Compose setup uses an Nginx proxy. The hosted browser calls the configured API origin directly. Separating static delivery and API compute keeps caching of assets distinct from private calculation responses. One modular backend makes release and debugging simpler. The constraints are one free instance, in-process limits and no durable shared state. New services would need a measured scaling, ownership or reliability boundary.

[Architecture](../system-architecture.md) · [Threat model](../threat-model.md) · [ADR index](../adr/README.md)
