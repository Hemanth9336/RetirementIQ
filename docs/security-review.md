# RetirementIQ security and privacy review

No critical or high security defect was confirmed in the reviewed guest-first scope. These findings do not establish regulatory compliance or certification.

| Severity | Evidence | Impact and treatment |
| --- | --- | --- |
| Medium | backend/middleware.py:105 uses a process-wide request budget, and line 126 bounds JSON at 8 KiB. The comparison schema accepts one change. | Concurrent visitors share the budget. Verify hosted retry and throttling with bounded synthetic checks. Do not load-test unrelated resources. |
| Medium | backend/middleware.py:35 adds no-store and generated IDs; line 50 logs only allowed metadata. Dockerfile:9 disables Uvicorn access logging. React state is temporary. | App-level privacy is supported by code and redaction tests. Hosted proxy logs, retention and durable browser storage have not been inspected. Verify with synthetic markers after deployment. |
| Medium | frontend/src/main.tsx:27 requests the configured API, and render.yaml defines separate origins. | Verify actual HTTPS, approved and unapproved CORS origins, provider headers and security policy on both hosted origins. Do not mistake local headers for provider enforcement. |
| Low | Dockerfile:7 uses an unprivileged user. .github/workflows/guest-p0.yml:6 limits workflow permissions to read-only contents access. | Keep test-time credentials out of workflows and retain the reviewed configuration. |

The API uses strict Pydantic inputs, safe error envelopes and exact allowed origins. Reviewed result rendering uses React content interpolation. The guest API has no application-level filesystem, database or cache persistence path for submitted profiles. The credential-pattern check found zero matching Git history commits and no tracked matching files for the checked token, AWS key and private-key markers. This is a limited regex screen, with no secret values printed. The earlier audited candidate used unchanged dependency manifests and reported zero npm vulnerabilities and no known Python runtime vulnerabilities. These results cover the audited versions and sources.
