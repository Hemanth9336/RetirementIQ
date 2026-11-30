# Security and code review

**Disposition:** Local fixes verified as recorded in the [test execution report](test-execution.md). Public release remains blocked by external checks in the [release checklist](../release-checklist.md).

| Review area | Findings and verification |
| --- | --- |
| Repository and secrets | Verified canonical OneDrive root, an empty staging area and both Phase 0 commits. Reviewed modified and untracked paths. Signature checks found no recognizable credential tokens, private keys or authenticated HTTP URLs in the candidate. Examples use placeholders and synthetic data. This was a limited static scan. |
| Input handling and errors | Backend checks strict input syntax, decimal bounds and age order. Requests over 8 KiB are rejected. Fixed comparison validation paths so JSON pointers address the submitted field and omit the discriminator's internal segment. Malformed JSON, denied types, oversize requests and invalid inputs are covered. |
| Request budget and CORS | Process-local limit is 120 requests per minute, with 429 and Retry-After verified using a reduced test limit. Docker tests accepted the exact configured origin, denied an unapproved origin and returned no credentialed CORS header. A shared limit controls total work and can throttle legitimate guests during bursts. |
| Sensitive data | No P0 database or identity routes. Browser regression checks found empty local and session storage during guest flows. API returns no-store. Uvicorn access logging is disabled in the container. No synthetic marker or reference output was found in the local container log sample. Provider ingress and hosted log settings remain pending. |
| Keyboard access | Found a chart with a text equivalent could still capture keyboard focus inside an aria-hidden region. Disabled Recharts’ accessibility layer for this decorative chart. Exact figures remain available in the adjacent definition list. |
| Dependency security | Initial Python audit found known advisories in Starlette and Pytest. Updated FastAPI to 0.165.0, pinned Starlette 1.10.0, and moved Pytest to 9.0.3. Final pip-audit reported no known vulnerabilities. Initial npm audit flagged Vite and the Vitest toolchain. Updated to Vite 7.3.8 and Vitest 5.1.2. Final full npm audit reported zero vulnerabilities. No vulnerability reproduction was attempted. |
| Resource use | The patched Docker API, capped at 0.1 CPU and 512 MiB for a local approximation, returned 30 sequential warm FIN-001 responses with p95 104.88 ms and zero errors. The post-run memory snapshot was 36.35 MiB. This sample does not establish peak use, concurrent throughput or hosted cold-start behavior. See the test report for the frontend production size. |

Approved P0 scope and financial formulas are preserved. No registry push, billable resource, external deployment, or GitHub workflow execution was performed.
