# Test execution report

**Candidate:** Canonical OneDrive working tree, Phase 0 HEAD `local milestone 2` plus the proposed uncommitted changes. Checks used synthetic data on 2026-11-30 (Asia/Calcutta).

| Check | Observed result |
| --- | --- |
| Fresh Python 3.12 environment | Installed final requirements, `pip check` found no broken requirements, and Pytest passed all 46 tests. The test client emitted one upstream deprecation warning about httpx. |
| Fresh frontend setup | `npm ci` passed on the final lockfile. Vitest 5.1.2 passed both tests. |
| Production frontend | Strict TypeScript and Vite 7.3.8 build passed. JS was 484.10 kB raw, 151.87 kB gzip. CSS was 6.64 kB raw, 2.25 kB gzip. |
| Financial and API coverage | Independent Oracle: ten stored valid cases, six added boundaries and three comparisons. API tests cover valid and invalid fields, malformed JSON, capped bodies, status and error schemas, rate limiting, health and absent deferred routes. See [financial validation](financial-validation.md). |
| Docker smoke | Rebuilt final image. Verified liveness, readiness, FIN-001, exact-origin CORS, no-store and no synthetic financial marker in application logs. |
| Chromium | 6 passed in 10.6 s using the clean production preview and patched Docker backend. Covered 360, 768 and 1440 px, a keyboard-only journey, temporary storage checks and forced-error retry. |
| Accessibility limits | Manual assistive-technology testing and a full WCAG audit remain unverified. The browser suite covers tab order, field labels, input and action access, mobile layout, and visible exact financial values. |
| Hosted checks | No GitHub workflow or hosted Render test was executed. |

The first browser run confirmed that chart focus interrupted the keyboard path. The chart now leaves keyboard navigation to the visible result and controls. A later run exposed one ambiguous test locator, corrected by scoping it to the comparison region. Another run passed the keyboard case but timed out during browser page creation for a viewport case. The final successful suite used the production preview and a larger setup budget while preserving the assertions.

The first patched npm resolution hit an npm peer-resolution error. A newer patched Vitest release resolved with the audited Vite pin. See [security and code review](security-and-code-review.md).
