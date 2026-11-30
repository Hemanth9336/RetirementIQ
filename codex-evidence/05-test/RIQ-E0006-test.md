# RIQ-E0006 Local Test execution

- Evidence ID: RIQ-E0006
- Date: 2026-11-30, Asia/Calcutta. Exact start time unverified.
- Lifecycle stage: Test.
- Task: Recheck guest-first P0, independent financial outputs, clean installs, API, responsive interface, accessibility and Docker.
- Actual model and reasoning effort: Unverified. Requested routine configuration GPT-6.2-Sol Medium.
- Commands and tools: Fresh Python venv, pip install and pip check, Pytest, npm ci, Vitest, strict TypeScript and Vite production build, local Docker and Chromium Playwright.
- Observed results: 46 Pytest, 2 Vitest and 6 Chromium passed. Clean dependency installs, production build, Docker probes and reference smoke passed.
- Corrections: Added independent oracle and API checks. Fixed the chart tab stop and scoped a duplicated form label in the test. A browser setup timeout was followed by a successful production-preview rerun.
- Related commit SHA: Pending. No commit created.
- Evidence: [Test report](../../docs/reviews/test-execution.md), [financial validation](../../docs/reviews/financial-validation.md).
- Status: Local verification complete. GitHub Actions and hosted checks pending.
