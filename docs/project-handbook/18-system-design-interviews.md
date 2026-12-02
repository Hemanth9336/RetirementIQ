# System-design interview exercises

All 15 designs below are hypothetical. Start each exercise with constraints and quantify expected load or data responsibilities before committing to a design. The deployed application remains the [guest preview](13-cloud-and-production-readiness.md).

## Scale to 1,000 concurrent

**Requirements and assumptions** 1000 guests could be many idle opens or sustained compute. Specify RPS from arrival and latency; benchmark each request class.

**Architecture and contract** Keep CDN and stateless replicas. Bound queued requests; coordinate rate policy as needed. Document limits in 429 and Retry-After.

**Security, cost and failure modes** Warm capacity and extra instances may cost money. Watch queueing and saturation, and shed load before allowing cascading timeouts.

```mermaid
flowchart LR
  U[Guest browsers] --> CDN[Static CDN]
  U --> LB[Load balancer]
  LB --> A[API replicas]
  A --> O[Capacity metrics]
```

## Scale to 10,000 concurrent

**Requirements and assumptions** Define traffic distribution, geographic audience and response budget. Benchmark at 1,000 first.

**Architecture and contract** Front stateless worker replicas with a load balancer. Separate health and asset traffic, use shared quotas and isolate deployment rings.

**Security, cost and failure modes** Avoid caching profiles. Account for provider egress and multi-zone costs. Control retry fan-out when one zone fails.

```mermaid
flowchart LR
  U[Guest] --> G[API gateway]
  G --> A[Zone A pool]
  G --> B[Zone B pool]
  G --> Q[Shared quotas]
```

## Scale to 100,000 concurrent

**Requirements and assumptions** Quantify peak, regional demand, abuse exposure, SLO and budget per region.

**Architecture and contract** Use regional ingress, global static delivery, stateless fleets, capacity reservations if needed and trace sampling.

**Security, cost and failure modes** Prepare region evacuation and traffic shedding. Prove performance with synthetic test data. Consider continuing single-region service during partial failures.

```mermaid
flowchart LR
  U[Regional clients] --> E[Global edge]
  E --> A[Regional ingress A]
  E --> B[Regional ingress B]
  A --> X[Stateless fleet A]
  B --> Y[Stateless fleet B]
```

## Accounts and authentication

**Requirements and assumptions** Define tenant model, registration eligibility, deletion and session lifetime first.

**Architecture and contract** Use an approved identity provider and securely validated sessions. Add /me and account deletion. Keep guest projection independently usable.

**Security, cost and failure modes** Validate issuer and audience; use CSRF controls for cookie sessions. Failure mode is broken or expired identity; enforce a clear re-login flow.

```mermaid
flowchart LR
  U[Guest] --> P[Guest projection]
  U --> I[Approved identity provider]
  I --> S[Validated session]
  S --> A[Account API]
```

## Saved scenarios with PostgreSQL

**Requirements and assumptions** Approve durable financial records and retention. Scope each record to its owner.

**Architecture and contract** Use user, scenario and calculation version tables with UUIDs, Decimal columns and user_id foreign keys. CRUD reads must filter by owner.

**Security, cost and failure modes** Test ownership, transactions and deletion. Backups and migrations introduce cost. Reject incompatible versions explicitly.

```mermaid
flowchart LR
  U[Signed-in client] --> O[Owner-scoped scenario route]
  O --> D[(PostgreSQL)]
  O --> F[Versioned finance engine]
```

## Multi-tenant platform

**Requirements and assumptions** Define whether organizations, advisers or guests can access scenarios and establish audit requirements.

**Architecture and contract** Add tenant membership and scoped role checks; include tenant key in stored records and requests. Keep tenant isolation in both queries and tests.

**Security, cost and failure modes** Discuss pooled versus isolated databases. Cross-tenant data exposure is a release blocker and requires defense in depth.

```mermaid
flowchart LR
  U[Organization user] --> A[Identity and membership]
  A --> T[Tenant authorization]
  T --> D[(Tenant-scoped data)]
```

## Redis cache and rate limiting

**Requirements and assumptions** Choose a measured need for distributed limits or public metadata caching.

**Architecture and contract** Use TTL and atomic increments for quota keys. Cache versioned public glossary or methodology only. Do not store guest calculations by default.

**Security, cost and failure modes** Use a bounded fallback when the shared store fails. Measure false positives and operating cost.

```mermaid
flowchart LR
  U[Client] --> A[API replica]
  A -->|Atomic TTL keys| R[(Shared quota)]
  A --> F[Transient computation]
```

## Async report generation

**Requirements and assumptions** Document input consent, size limits, identity binding and expected completion time.

**Architecture and contract** POST jobs returns job ID and 202; a worker processes a private queue; GET status uses owner checks.

**Security, cost and failure modes** Use idempotency keys and finite retries. Handle write failures cleanly. Charge estimates include worker and storage.

```mermaid
flowchart LR
  U[Approved client] --> A[Job API]
  A --> Q[Private queue]
  Q --> W[Worker]
  W --> S[Job state and expiry]
```

## PDF reporting

**Requirements and assumptions** Define which calculation version, terms and assumptions appear in printable output.

**Architecture and contract** Render a deterministic report from verified model values and include units and snapshot date. Offer a short-lived protected download.

**Security, cost and failure modes** Patch renderer, sanitize text and constrain resources. Delete objects at expiry; avoid logging artifact links.

```mermaid
flowchart LR
  F[Verified calculation] --> R[Report renderer]
  R --> S[Private expiring artifact]
  U[Authorized client] --> D[Protected download]
  D --> S
```

## Reliable background execution

**Requirements and assumptions** Classify retryable errors and establish how long jobs remain valid.

**Architecture and contract** Use job states, leases, bounded exponential backoff, idempotent writes and a dead-letter queue with manual redrive.

**Security, cost and failure modes** Track retries and dropped messages without logging profiles. Queue delay can exceed SLA under worker saturation.

```mermaid
flowchart LR
  A[Job producer] --> Q[Queue and lease]
  Q --> W[Idempotent worker]
  W --> S[Job result state]
  W --> D[Dead letter queue]
```

## Azure Container Apps migration

**Requirements and assumptions** Obtain separate cost and infrastructure approval; define feature parity and rollback.

**Architecture and contract** Use current Docker image for Container Apps, separate static host, managed TLS and verified revisions. Keep exact CORS.

**Security, cost and failure modes** Plan image access, logs, secrets and scale-to-zero costs. Re-run synthetic smoke before traffic cutover.

```mermaid
flowchart LR
  U[Guest browser] --> C[Static host]
  U --> I[Azure HTTPS ingress]
  I --> A[Container Apps revisions]
```

## Observability and tracing

**Requirements and assumptions** Agree on request health, latency and error indicators and data limits.

**Architecture and contract** Collect service durations, status, queueing and sampled traces. Carry request IDs across approved services.

**Security, cost and failure modes** Hashing a financial payload is still sensitive if the inputs can be inferred. Log retention and cardinality can raise cost.

```mermaid
flowchart LR
  U[Request] --> A[API]
  A --> L[Metadata and metrics]
  L --> M[SLO evaluation]
  M --> P[Operator alert]
```

## HA and disaster recovery

**Requirements and assumptions** Set RTO/RPO from business needs. Current guest compute can be rebuilt without financial storage.

**Architecture and contract** Replicate deploy artifacts and configuration; route around unhealthy instances, rehearse recovery and preserve a portable release.

**Security, cost and failure modes** Multiple locations cost more. Saved data would change recovery targets and backup requirements.

```mermaid
flowchart LR
  U[Guest] --> R[Traffic router]
  R --> P[Primary deployment]
  R --> S[Standby deployment]
  O[Operator] --> D[Portable release]
```

## Financial document extraction

**Requirements and assumptions** Require explicit consent and retention policy for highly sensitive uploads.

**Architecture and contract** Use an access-controlled upload, bounded file parsing, quarantined processing and a review step before acceptance.

**Security, cost and failure modes** Use fictional fixtures. Reject unsafe formats and handle failed extraction without leaking file content. Storage and scanning need budget.

```mermaid
flowchart LR
  U[Consenting user] --> A[Authorized upload]
  A --> Q[Quarantine and parser]
  Q --> H[Human confirmation]
  H --> V[Approved fields]
```

## Optional AI explanation

**Requirements and assumptions** Define non-authoritative educational purpose, opt-in and minimum data.

**Architecture and contract** Deterministic engine emits verified result fields. Explanation service handles approved values and constrained templates. Keep app usable when AI is down.

**Security, cost and failure modes** Prevent fabricated figures with output validation and fallback text. A paid provider and data sharing require separate approval.

```mermaid
flowchart LR
  U[Guest] --> F[Authoritative engine]
  F --> R[Verified results]
  R --> M[Optional explanation]
  R --> T[Deterministic fallback]
```
