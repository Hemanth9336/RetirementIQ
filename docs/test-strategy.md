# RetirementIQ test strategy

**Status:** Planned. No executable tests were run for this deliverable. The [PRD](PRD.md), [calculation specification](financial-calculation-specification.md), [risk register](risk-register.md), and [threat model](threat-model.md) define the basis for verification. Use [test IDs](test-cases.md) and the [traceability matrix](requirements-traceability.md) to link work to evidence.

## Scope and test levels

| Level | Approach |
| --- | --- |
| Unit | Pytest covers deterministic financial calculations directly, using independently derived reference values and exact published rounding. Exercise rate conversion, cash-flow timing, repeatability, bounds, near-zero rates and zero expenses. |
| Integration | Run isolated PostgreSQL with actual migrations. Verify transactional saves, snapshot versions, ownership, deletion and session invalidation with synthetic accounts. |
| API | Use Pytest against FastAPI to verify contracts, field errors, authentication and authorization, response units, and side effects. Include negative tests through normal API entry points. |
| Component | Use Vitest for form states, error and retry behavior, comparison labels, readiness and optional AI fallback rendering. |
| End to end | Use Playwright in CI and against the staged release candidate. Cover baseline and variant plus the approved account lifecycle, and repeat the core flow with AI unavailable. |
| Accessibility | Combine automated checks with manual keyboard and 360 px viewport flows. Verify focus, labels, errors, chart alternatives and readable results. |
| Performance | Measure projections on representative staging using a synthetic, approved workload. Record configuration, sample size, request rate, p95 and error rate. D-06 must supply the workload, limits and procedure before the proposed gate can pass. |
| Security | Run defensive contract and ownership checks against controlled test environments, inspect safe rendering and database binding, review session and deployment configuration, and triage scans of the actual release artifact. |

Add a test for each feature and bug fix. For bugs, demonstrate the failure and verify the correction through the normal entry point. Keep independent expected values separate from engine output. Drawdown cases are outside the baseline gate until that model is approved. Use isolated synthetic data and controlled provider stubs. A live AI quality check, if approved, uses a small synthetic evaluation set. Keep optional AI independent of the core simulator.

## Execution and evidence

Run relevant unit and component tests during development, the configured suites in CI, integration and browser checks at M5, and staging smoke, telemetry and applicable performance checks at M6–M7. Rerun affected release gates after a fix or artifact change. Measure M-01–M-03 through the [usability plan](user-personas.md#solo-usability-research-plan) and report raw counts and missed sessions separately from automated tests.

For each run, record the case ID, timestamp with timezone, commit or artifact identifier, environment, command, expected and actual results, and sanitized output. Use Planned, Pass, Fail, Blocked, or Not applicable with a reason where relevant. Link evidence from the matrix and the applicable lifecycle folder. Record flaky or skipped applicable checks and investigate before marking a gate passed.

## Release gates

| Gate | Pass condition | Cases and required evidence |
| --- | --- | --- |
| G1 Financial correctness | 100% of approved critical baseline cases pass at published precision, including invalid-input behavior and repeatability. | FIN-01, FIN-02, API-01. Versioned fixture and test reports plus required financial review. |
| G2 Security and privacy | Zero unresolved release-blocking security defects. Applicable ownership, privacy, and session tests pass, and scan findings are triaged against the threat model. | SEC-01–03, applicable ID-02 and DB-02. Staging results, scan review and blocker disposition. |
| G3 Core journeys | 100% of approved critical browser scenarios pass against the candidate. Guest baseline and comparison work, along with the approved private lifecycle when shipped. Both core flows complete at 360 px and with keyboard alone. | E2E-01, applicable E2E-02, A11Y-01. Browser report and manual notes. |
| G4 Clean install | One clean environment installs, migrates where applicable, starts, and completes a health and guest projection smoke check using the README. Configured required suites are green. | SETUP-01 and linked suite results tied to the candidate. |
| G5 AI independence | Both guest flows succeed with AI disabled or unavailable. If AI ships, every approved outage mode falls back safely and P1 grounding checks pass. | AI-01 and applicable AI-02. Browser, outage and evaluation results. |
| G6 Performance and recovery | If NFR-05 is included in scope, measured p95 and error rate meet the approved D-06 budget, and recoverable failures preserve input and allow retry. | PERF-01 and approved workload, measurement and retry evidence. |

A failed or blocked applicable gate prevents release. An approved scope cut must be implemented and the revised candidate retested. For a guest-only release, verify private routes and persistence are absent and document private-only cases as not applicable. Production release still requires owner approval.

For the Render release, verify the exact allowed frontend origin, warm versus cold response behavior, anonymous retry, provider log redaction, and no-card free eligibility. Hosting checks are external to local Build. See [deployment strategy](deployment-strategy.md).
