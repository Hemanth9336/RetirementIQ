# RIQ-E0027 — Hosted educational preview verification

On 2 December 2026 IST the owner-authorized Render Blueprint created exactly two services in My Workspace (Hobby) from the public repository. The deployed commit is [11032f9](https://github.com/Hemanth9336/RetirementIQ/commit/11032f9d3d9831f4300458fdc5ee09f8a21f1fc5), which changes only documentation and screenshots after the [published educational prerelease](https://github.com/Hemanth9336/RetirementIQ/releases/tag/v1.0.0-rc.1). The published tag was preserved. [GitHub Actions for the deployed revision](https://github.com/Hemanth9336/RetirementIQ/actions/runs/46916150662) passed.

| Service | Verified plan and deployment |
| --- | --- |
| Frontend | [retirementiq-web](https://retirementiq-web.onrender.com), Render Static Site |
| Backend | [retirementiq-api](https://retirementiq-api.onrender.com/health/ready), Render Free Docker Web Service in Oregon |

Both services were Live. Each service's Auto-Deploy setting was Off. Blueprint Auto Sync was changed to No and verified. The backend readiness path is `/health/ready`, the frontend targets the hosted backend, and the API allows the exact frontend origin.

## Hosted verification

| Check | Observed result |
| --- | --- |
| HTTPS, health and OpenAPI | Frontend, liveness, readiness, OpenAPI JSON and Swagger all returned HTTP 200. The OpenAPI title and application version were RetirementIQ and 1.0.0. |
| Financial references | The full FIN-001 fixture matched, including ₹5,89,49,977.83 corpus, ₹7,61,35,765.40 target and 77.43% funding ratio. The age-61 variant returned ₹6,50,33,083.66. The baseline spans 34 years and the variant spans 35. The optional annual endpoint returned 34 nominal year-end values, ending at the baseline corpus. Annual comparison returned 34 and 35 values ending at their respective corpora. |
| Isolation, cache and errors | Six concurrent alternating projections matched their own expected results and returned six distinct request IDs. Projection and comparison responses carried `Cache-Control: no-store`. Invalid age order returned 422 with `VALIDATION_FAILED` and `AGE_ORDER`. A disallowed origin received HTTP 400 on preflight without an allow-origin header. |
| Guest browser flow | Chromium at 1440 px and 390 px verified keyboard skip link, valid projection, chart, comparison, age-order validation, disclosures and no horizontal overflow. Reload cleared results. Browser storage checks found no local or session storage entries, IndexedDB databases, cache keys or cookies after submitting fictional inputs. |
| Log sample | In the sampled Render application logs, request entries showed request IDs, status and duration. No fixture-specific corpus figures or financial request field names appeared. This observation covers the visible sample. |
| Client latency | Six warm projection requests took 277–836 ms from the verification machine, including network time. This is a smoke sample. Render showed a 512 MB limit and reserves actual memory and CPU usage metrics for paid compute. |
| Rollback | Both services had one deploy. There is no previous hosted deployment to roll back to. Preserve the verified Git revision and use the published portable package if the hosted preview becomes unavailable. See the [runbook](../../docs/release-deployment-runbook.md). |
| Billing and quota | After provisioning, Hobby billing showed no card, no invoices, $0.00 unbilled and $0.00 projected. Dashboard meters showed 0.08 of 750 free instance hours, 0 MB of 5 GB bandwidth, 0 of 500 pipeline minutes and 2 of 25 included services used. Values are dashboard snapshots and can lag. No trials, paid resources, databases or disks were provisioned. |

Screenshots were captured with the fictional FIN-001 inputs and visually screened before publication. [Desktop](../../docs/screenshots/hosted/desktop.png) · [Mobile](../../docs/screenshots/hosted/mobile.png).

Commands and tools used included Git and GitHub CLI to check the published revision and CI, the authenticated Render Dashboard for Blueprint provisioning and account checks, PowerShell and Python urllib for HTTPS smoke tests, and Playwright Chromium for guest verification and screenshots. The owner authorized this deployment under the zero-cost educational preview policy. Codex model and effort selection were unverified. Independent human financial sign-off remains pending. Organizer-specific cohort eligibility, deadline and form remain unverified. No external submission was made.
