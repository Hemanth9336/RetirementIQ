# RetirementIQ system architecture

See the [implemented guest technical reference](technical-reference.md) for active runtime diagrams and configuration. Private module designs below are deferred.

**Status:** Guest-first P0 approved. The local and deployed guest app needs no PostgreSQL, identity provider or OpenAI integration. The full topology illustrates deferred capabilities. Based on the [PRD](PRD.md), [financial specification](financial-calculation-specification.md), [threat model](threat-model.md), and [requirements traceability](requirements-traceability.md). The separate Project Blueprint remains unavailable. The calculation baseline supplied in the task history is reflected in the financial specification.

## P0 deployment decision

The approved [zero-cost Render strategy](deployment-strategy.md) supersedes the earlier same-origin Azure deployment proposal. The React static site calls the free backend using an exact CORS allowlist. The guest topology below is the active P0 design. Account and persistence module descriptions document deferred scope.

## Architectural overview

Build the React and TypeScript SPA with Node.js 22. Serve its static assets on Render. Deploy a small FastAPI container with Python 3.12. The financial engine is pure Python and depends on neither storage nor external services. The local Vite proxy keeps development same-origin. PostgreSQL and identity adapters in the module descriptions are deferred.

```mermaid
flowchart LR
    User[Guest browser] -->|HTTPS| UI[Render Static Site]
    User -->|HTTPS JSON with exact CORS origin| API[Render Free Web Service]
    API --> Routes[FastAPI projection and comparison]
    Routes --> Engine[Deterministic Python engine]
    API --> Health[Health probes and redacted service logs]
```

## Module ownership and dependency rules

| Module | Owns | Uses |
| --- | --- | --- |
| Authentication | Identity integration, trusted current actor, session lifecycle and account deletion coordination. Enabled only for approved private scope. | Identity and session adapters. Calls profile and scenario deletion services through an explicit account-deletion use case. |
| Financial profiles | Input descriptions and profile commands, one owned profile per account if approved, and owner-scoped persistence. | Shared projection input contract and its repository. |
| Retirement projections | Pure inputs and result types, validation of calculation invariants, and deterministic, versioned computation. Application service maps requests to domain inputs and exposes results. | Pure financial engine. No HTTP, persistence, AI, environment reads, or implicit clock inside the engine. |
| Scenario management | Transient comparison, one-variable changes, saved scenario ownership and immutable result snapshots. | Projection service and scenario repository. |
| Educational resources | Reviewed static glossary and limitations keyed by topic. Asset and input explanations use authored content. | Bundled content. No financial or personal data needed. |
| AI explanations | Optional educational requests, approved context selection, output constraints, timeout and static fallback. | Educational resources, authorized structured result facts, and an outbound OpenAI client. No autonomous tools or database access. |
| Report generation | Optional PDF rendering from an authorized result, including units, assumptions and version. | Scenario read service and local PDF adapter. No new calculations or public share URL. |
| Health and monitoring | Startup, liveness and readiness signals, request correlation and sanitized operational metrics. | Infrastructure probes, logger and telemetry exporter. |

Organize backend code by module, with routers, services, and repositories where needed. A common composition root wires dependencies. Routes delegate to services, services use module contracts, and adapters implement external access. Prevent modules from joining another module's tables through ad hoc queries. Use simple in-process calls and a shared transaction only for coordinated writes, such as deleting an account and its owned records. Keep React features grouped by journey with a typed API client. Use the API's decimal strings and approved display formatting. Keep calculations on the server.

## Data and request flow

Use Pydantic for parsing and field errors. Validate domain invariants again at the engine boundary. FastAPI validates request and session, then calls the corresponding application service. For guests, projections and comparison use in-memory results and cause no database writes. A variant derives from the supplied baseline and one allowed override. When retirement dates differ, label both dates and omit nominal deltas unless a common basis is approved.

Private writes use an explicit transaction with SQLAlchemy, ownership filters tied to the authenticated actor, constraints and parameterized queries. Store profile data, scenario input and result snapshots, and model version separately from ephemeral guest state. Open private scenarios by owner and record ID. React renders approved results and exposes assumptions. Authentication is required for saved state, with no automatic guest data transfer.

```mermaid
sequenceDiagram
    actor User
    participant Web as React SPA
    participant API as FastAPI
    participant Scenario as Scenario service
    participant Engine as Pure Python engine
    participant DB as SQLAlchemy and PostgreSQL

    User->>Web: Enter inputs and request a baseline
    Web->>API: Submit inputs
    API->>API: Parse and validate request
    alt Invalid inputs
        API-->>Web: Typed field errors
    else Valid inputs
        API->>Engine: Compute through projection service
        Engine-->>API: Versioned baseline result
        API-->>Web: Labeled amounts and assumptions
        User->>Web: Change one supported input
        Web->>API: Submit baseline inputs and variant change
        API->>Scenario: Validate variant and request comparison
        Scenario->>Engine: Compute both through projection service
        Engine-->>Scenario: Deterministic results
        Scenario-->>API: Comparison and changed fields
        API-->>Web: Baseline and variant
        opt Signed-in user explicitly saves an owned scenario
            Web->>API: Submit save request
            API->>API: Verify session and resolve owner
            API->>Scenario: Save validated snapshot for owner
            Scenario->>Engine: Recompute through projection service
            Engine-->>Scenario: Authoritative versioned result
            Scenario->>DB: Commit owner-scoped snapshot
            DB-->>Scenario: Saved or rolled back
            Scenario-->>API: Save outcome
            API-->>Web: Confirmation or safe error
        end
    end
```

## Errors, security and configuration

- Return a versioned error shape with stable machine code, safe message, optional field errors, and request ID. Map invalid input to 422, missing or expired authentication to 401, and missing or inaccessible private object to a consistent 404 where enumeration is a concern. Use 409 for defined state conflicts and 429 for rate limiting. Return generic 5xx responses and keep redacted diagnostic context server-side. Preserve form input on a recoverable failure.
- Use HTTPS with an exact hosted frontend origin allowlist and credentials disabled for the guest API. The local Vite proxy is same-origin. In deferred private scope, if using cookie sessions, require secure and HTTP-only attributes and CSRF protection for state changes. Resolve ownership server-side. Set private responses to avoid shared caching. Render untrusted text safely, including AI output. Rate-limit public requests and bound inputs, database timeouts and inference cost. Validate private access with two synthetic accounts and a guest.
- Read typed environment configuration through a composition root. Validate required database and identity settings when their features are enabled. Keep local placeholders in `.env.example` and inject approved secrets at runtime. Keep auth and AI settings out of static browser bundles. Feature flags default optional capabilities off. If AI is offline, keep projection, comparison and approved private flows operational.
- Keep logs, prompts, telemetry, demos and evidence free of credentials and personal financial information. Use an approved allowlist for AI context and block arbitrary sensitive text from provider payloads. Render authoritative amounts from structured results and use curated explanation when output cannot be validated.

## P0 delivery and operations

Use Docker locally and build the approved source for the Render Free Web Service. Render Static Site serves the React production bundle. Keep provider HTTPS, exact CORS and manual release control. Standard GitHub Actions runners verify the candidate within free allowances. The guest API runs without a database, identity service, migrations or outbound provider calls.

Use `/health/live` and `/health/ready` and sanitized application logs. Verify hosted health, cold-start recovery, privacy and rollback with synthetic inputs before release. Azure and Application Insights are outside P0. See the [deployment strategy](deployment-strategy.md) for external gates.

## Requirements review

| Requirements | Design coverage and verification |
| --- | --- |
| FR-01–FR-04, NFR-01 | Validated profile inputs, transient guest flow, pure financial domain, and one-variable comparison. FIN-01, FIN-02, CMP-01 and E2E-01. |
| FR-05–FR-08, NFR-02–NFR-03 | Conditional identity, snapshots and transactional deletion with owner-scoped access. ID-01, ID-02, DB-01, DB-02, SEC-01 and SEC-03. |
| FR-09–FR-10 | Readiness view uses the structured result. Optional education assistant uses approved context and safe fallback. DASH-01, AI-01 and AI-02. |
| FR-11 | Authorized local PDF generation with no public share link. PDF-01. |
| NFR-04–NFR-06 | Accessible SPA, bounded calls and retry, reproducible container setup. A11Y-01, PERF-01 and SETUP-01. |

## Decisions required before implementation

| Decision | Owner review needed |
| --- | --- |
| D-01 | Obtain the Project Blueprint or approve this repository baseline for design and scope. |
| D-02 | Confirm guest versus private P0 scope, identity provider, session and recovery behavior, save limits and registration policy. |
| D-03–D-04 | Approve bounds, constants, fixtures, timing, precision and cross-date presentation. Confirm pension and scheme exclusions. |
| D-05 | Approve delete reauthentication, backup retention, restored-data handling and deletion verification. |
| D-06 | Confirm Render Free eligibility, quotas, environment and rollback. Approve performance workload and targets. |
| D-07 | Before optional implementation, approve AI context and fallback, readiness wording, and PDF content and route scope. |

See the [ADR index](adr/README.md) for alternatives and tradeoffs. Design proposals and production readiness remain subject to developer approval and verification.

## Verified hosted topology

[Render Static Site](https://retirementiq-web.onrender.com) calls the [Free Docker API](https://retirementiq-api.onrender.com/health/ready) over HTTPS. Both deployed revision 11032f9. Exact-origin CORS, readiness and manual-only deployments were verified. See the [hosted evidence](../codex-evidence/07-ship/RIQ-E0027-hosted-preview.md) and [handbook diagrams](project-handbook/04-system-architecture.md).
