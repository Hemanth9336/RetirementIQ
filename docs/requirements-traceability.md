# RetirementIQ requirements traceability

This matrix covers all 11 functional and six non-functional requirements, plus the five success metrics. D-01–D-07 are approval decisions rather than test requirements. Implementation references are planned [backlog tasks](backlog.md). Every evidence entry describes an artifact to collect. The table describes planned coverage. The implementation checks below report locally verified guest-schema coverage.

| PRD ID | Priority | Planned implementation | Planned test IDs | Planned evidence |
| --- | --- | --- | --- | --- |
| FR-01 | P0 | B02–B03 profile schema and UI | FIN-02,UI-01 | Validation and component reports |
| FR-02 | P0 | B03–B04 transient guest flow | API-02,E2E-01 | Guest browser report and database check |
| FR-03 | P0 | B02–B03 engine and projection output | FIN-01,API-01,E2E-01 | Fixture and projection reports |
| FR-04 | P0 | B04 scenario variant flow | CMP-01,E2E-01 | Comparison assertions and browser report |
| FR-05 | P1 deferred | B05 registration and verification | ID-01,E2E-02 | Identity integration and browser reports |
| FR-06 | P1 deferred | B05 session lifecycle | ID-02,SEC-01,E2E-02 | Session and denial assertions |
| FR-07 | P1 deferred | B06 owner-scoped snapshots | DB-01,SEC-01,E2E-02 | Persistence and cross-owner results |
| FR-08 | P1 deferred | B07 data deletion and revocation | DB-02,ID-02,SEC-01,E2E-02 | Deletion and session checks |
| FR-09 | P1 | O01 readiness view | DASH-01 | Component and API report |
| FR-10 | P1 | O02 restricted educational assistant | AI-01,AI-02,SEC-03 | Fallback, evaluation and redaction records |
| FR-11 | P2 | O03 PDF snapshot | PDF-01,SEC-01 | Synthetic PDF and scoped access output |
| NFR-01 | P0 | B02 deterministic Python engine | FIN-01,FIN-02 | Versioned fixtures and unit report |
| NFR-02 | P0 | B03 and B05–B07 validation and ownership | FIN-02,SEC-01,SEC-02 | Denial and safe input assertions |
| NFR-03 | P0 | B03 and B07 minimization; X01 telemetry | API-02,DB-02,SEC-03 | Synthetic marker and retention evidence |
| NFR-04 | P0 | B03–B04 accessible comparison UI | UI-01,A11Y-01 | Viewport and keyboard check records |
| NFR-05 | P0 proposed | B03 retry behavior and X01 staging | UI-01,PERF-01 | p95, error rate and retry results |
| NFR-06 | P0 | B01 setup, A01/A02 CI and T01 release verification | SETUP-01,E2E-01,FIN-01 | Clean install record and linked suite reports |
| M-01 | Research | T02 baseline task | UX-01 | Unassisted completion counts and timings |
| M-02 | Research | T02 interpretation task | UX-01 | Comprehension counts and observations |
| M-03 | Research | T02 scenario task | UX-01 | Comparison outcomes |
| M-04 | P0 | B02 and T01 fixture verification | FIN-01,FIN-02 | Approved baseline reference case results |
| M-05 | P0 | T01/T02 accessibility observation | A11Y-01 | Keyboard and 360 px evidence |

Use the [case catalog](test-cases.md) for expected behavior. Replace planned evidence with links to sanitized artifacts as tests run. Record the candidate identifier and actual outcome. If scope changes, retain the original requirement ID, link the owner decision, and record the revised coverage or reason for inapplicability.

## Verified guest schema coverage

| Requirement | Implementation | Executed checks |
| --- | --- | --- |
| FR-01, FR-02, NFR-02 | [Pydantic guest input and comparison models](../backend/api.py), [safe errors](../backend/errors.py) | FIN-02, API-02 and SEC-02 coverage for strict types, inclusive limits, unsupported fields and malformed requests |
| FR-03, NFR-01, M-04 | [Projection response model](../backend/api.py), [Decimal engine](../backend/finance.py) | FIN-01 and API-01 fixture checks plus response-format regressions |
| FR-04 | [Comparison input and output models](../backend/api.py) | CMP-01 coverage for invalid changes, no-op changes and independent valid variants |
| NFR-03 | [Guest routes](../backend/api.py), [request guard](../backend/middleware.py) | API-02 and SEC-03 coverage for safe error responses and request-log redaction |

See the [schema regressions](../tests/test_financial_schemas.py), [reference and independent checks](../tests/test_independent_review.py) and [reconciled candidate evidence](../codex-evidence/06-review/RIQ-E0016-reconciled-candidate.md). These checks cover the guest endpoints.

FR-02, FR-03, NFR-01 and NFR-03 also cover the optional annual projection response. The [API integration tests](../tests/test_independent_review.py) verify FIN-001, repeatability, unchanged default fields, zero horizon, structured errors and no-store responses.

Test-stage statuses and outstanding coverage gaps are recorded in the [Test report](test-report.md). The concurrent guest API regression passed locally and is not included in the hosted 100-test results.

NFR-06 local engineering automation is described in the [operations runbook](operations-runbook.md). The [Automate record](../codex-evidence/08-automate/RIQ-E0022-automation-closure.md) distinguishes local checks, published baseline CI and pending expanded workflow execution.
