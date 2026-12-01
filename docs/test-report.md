# RetirementIQ Test-stage closure

**Technical decision** Ready for Review within the frozen guest-first P0. Public application release remains blocked. The published application SHA under review is aa1f149c27a462b2687adcf0e93b0865c13e8e3b. Documentation-only main is 35aeb9ebc2d5058cfea483189cc2454005412f80. The new concurrency check was executed locally and is pending commit.

| Check | Classification | Evidence |
| --- | --- | --- |
| FR-01 and FR-02 guest inputs and flow | Verified within P0 | Strict schema tests, independent API fixtures and Chromium guest journey. |
| FR-03, NFR-01 and M-04 financial results | Verified for approved cases | Independent closed-form oracle and reference fixtures, including FIN-001, negative and zero rates, timing, annual balances and rounding. |
| FR-04 comparison | Verified for approved one-change API | Independent variant values, annual series and repeatability; keyboard and responsive comparison browser checks. Full early and delayed retirement coverage is at the API level. |
| NFR-02 guest safety | Verified locally and in candidate CI | Health, safe 400/422, limits, safe 500 errors, correlation, precise CORS and deferred endpoint rejection. Concurrent isolation passed locally. |
| NFR-03 privacy | Partially verified | Guest implementation holds temporary input and emits redacted logs. No dedicated persistent-browser-storage or filesystem instrumentation was executed in these checks. Provider logging remains a hosted gate. |
| NFR-04 accessibility | Partially verified | Keyboard flow, labels and 360/768/1440 px layout covered. A comprehensive accessibility audit was outside the executed suite. |
| NFR-05 hosting performance | Partially verified | Local/browser retry preserves values. Hosted cold start and latency checks remain pending. |
| NFR-06 repeatable setup | Verified within P0 | Clean hosted Python and npm installs, strict TypeScript, Vite production build and local Docker smoke. |
| FR-05 through FR-11 additional feature scope | Deferred as applicable | No private accounts, durable scenarios, AI or PDF reporting. Essential P0 result metrics remain available. |

## Executed checks

- Isolated local Python 3.12 via uv, pinned test requirements and coverage tooling: 101 passed, one existing Starlette TestClient warning. Combined statement and branch coverage was 94% for backend modules and 89% for the financial engine. This is coverage of exercised code paths, not a guarantee of accuracy.
- [Application CI](https://github.com/Hemanth9336/RetirementIQ/actions/runs/46682776727) and [documentation CI](https://github.com/Hemanth9336/RetirementIQ/actions/runs/46684140624) each passed 100 Pytest, two Vitest, six Chromium tests, clean installs, strict TypeScript and production build. No frontend suite was rerun for the local test-only change.
- [Local candidate evidence](../codex-evidence/06-review/RIQ-E0016-reconciled-candidate.md) records Docker probes, PORT override, independent numerics, and dependency audits.
- The Vitest suite covers formatting and conversion. Isolated React component tests for loading, metric cards, charts and form reset, full manual entry and reset walkthrough, and fresh screenshots were not executed. The repository has no dedicated Python or frontend lint script.

## Defect and gap register

| Severity | Finding and reproduction | Cause and disposition | Verification |
| --- | --- | --- | --- |
| Low | Run Pytest and observe Starlette TestClient warning. | Test transport currently uses httpx. Keep dependency pins under the feature freeze. | Suite passed with one warning. |
| Low | Inspect hosted job annotations for action-runtime warning. | Existing GitHub action versions declare Node 20 and GitHub runs them on Node 24. Track maintenance separately. | Both hosted workflows concluded success. |
| Coverage gap | Run the two Vitest tests and inspect registered scripts. | Utility tests and browser integration are present; several isolated component cases and dedicated lint tooling are absent. | Open. No failures inferred. |
| Release gate | Inspect actual provider log redaction, cold-start recovery and rollback after separately authorized hosting. | Hosting is pending, so production checks cannot run. | Pending. |

Estimated retirement income and post-retirement duration or drawdown are deferred. Independent human financial sign-off remains pending even though the automated numerical checks passed.

## Final technical Review

- **Critical and high:** No confirmed application defects at these severities in the reviewed scope. Independent human financial sign-off and Render workspace eligibility remain release gates.
- **Medium:** Provider log privacy, durable-storage instrumentation, cold-start behavior and rollback remain unverified. The request budget is process-wide; the hosted smoke must confirm recovery under free-tier constraints. The guest routes use exact-origin CORS, no-store responses, generated correlation IDs and no persistence or external services. The reviewed Docker configuration uses a non-root user and provider PORT.
- **Low:** Existing TestClient and action-runtime deprecation warnings, missing dedicated lint tooling and limited isolated component tests. Responsive and keyboard journeys passed Chromium. Annual details remain API-only. No application remediation was needed in this review.
