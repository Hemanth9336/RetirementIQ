# RIQ-E0026 Local runtime verification

**Status** Local runtime gate passed. Verified running services on 2026-12-02 IST against local publication checkout 7115d7d6fbf48b727d815a6d04b1815ddc2d35e5. Actual Codex model and effort unverified.

- **Prior correction reported by the owner** Obsolete Uvicorn process PID 25704 was stopped to release port 8000. During this verification, both existing Compose services were already healthy and were left running. The existing PostgreSQL container also remained running.
- **HTTP and health** The frontend returned HTTP 200 at localhost:8080. The API on localhost:8000 returned live and ready, and OpenAPI reported RetirementIQ 1.0.0.
- **Browser** Playwright drove Chromium at 1440 px and 390 px. Verified the landing educational-use notice and method disclaimer, valid guest FIN-001 outputs against all expected fixture fields, a visible Recharts bar and no horizontal overflow. The age-61 variant returned INR 65,033,083.66 and the baseline remained INR 58,949,977.83. The interface disclosed that each scenario uses a different retirement date.
- **Invalid input** Retirement age 25 was rejected in the UI and returned HTTP 422 with VALIDATION_FAILED and Cache-Control no-store when submitted to the API.
- **Capture** [Desktop](../../docs/screenshots/local-runtime/local-desktop.png) and [mobile](../../docs/screenshots/local-runtime/local-mobile.png) show fictional data from the local app.
- **Scope** No app change or restart was required. The published RC1 educational preview and [ADR 0006](../../docs/adr/0006-educational-preview-release.md) remain in effect. Independent human financial sign-off remains pending and is separate from automated verification. No authenticated Render eligibility, hosting or rollout result was obtained in this check.

- **Console follow-up** Valid FIN-001 and age-61 workflows emitted zero browser console errors and no uncaught page exceptions at 1440 and 390 px. Both services remained healthy. The GitHub RC1 is already public and marked as a prerelease.
