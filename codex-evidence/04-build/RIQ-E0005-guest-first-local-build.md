# RIQ-E0005 Guest-first local Build

- Evidence ID: RIQ-E0005
- Date: 2026-11-30, Asia/Calcutta. Exact start time unverified.
- Lifecycle stage: Build.
- Task: Implement the authorized guest-first calculator and comparison. Adopt a zero-cost deployment target while keeping external release gated.
- Actual model and reasoning effort: Pending verification.
- Owner decision: [RIQ-D-005](../decision-log.md) removes Azure and hosting-account checks from local Build. No remote push, deployment, billing enrollment or scope expansion was authorized.
- Artifacts: [README](../../README.md), [deployment strategy](../../docs/deployment-strategy.md), [financial and API tests](../../tests/test_finance.py), and [guest browser test](../../frontend/e2e/guest.spec.ts).
- Local verification: Pytest 24 passed. Vitest 2 passed. TypeScript and Vite production build passed. Docker readiness and FIN-001 smoke passed. Playwright 1 passed for projection and comparison at a 360 px viewport. npm runtime dependency audit reported zero vulnerabilities.
- Corrective actions: Used authorized network access for package downloads after sandbox DNS failed. Corrected body replay after initial HTTP test failures. Reran the browser test after the Chromium helper installation completed.
- Open items: GitHub authentication and CI run, Render no-card plan eligibility, public staging smoke, deployed log redaction, cold-start checks and independent financial release review. Full clean installation in CI remains unverified.
- Commit SHA: Pending. Prepared local changes without staging or committing.
- Status: Local guest-first P0 verified. Public release not authorized or performed.
