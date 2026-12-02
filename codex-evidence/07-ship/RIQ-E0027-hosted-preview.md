# RIQ-E0027 — Hosted educational preview verification

On 2 December 2026 IST the owner-authorized Render Blueprint created exactly two services in My Workspace (Hobby) from the public repository. The deployed commit is [11032f9](https://github.com/Hemanth9336/RetirementIQ/commit/11032f9d3d9831f4300458fdc5ee09f8a21f1fc5), which changes only documentation and screenshots after the [published educational prerelease](https://github.com/Hemanth9336/RetirementIQ/releases/tag/v1.0.0-rc.1). The published tag was preserved. [GitHub Actions for the deployed revision](https://github.com/Hemanth9336/RetirementIQ/actions/runs/46916150662) passed.

| Service | Verified plan and deployment |
| --- | --- |
| Frontend | [retirementiq-web](https://retirementiq-web.onrender.com), Render Static Site, deploy `dep-dc83vaflot8c73fd7ogg` |
| Backend | [retirementiq-api](https://retirementiq-api.onrender.com/health/ready), Render Free Docker Web Service in Oregon, deploy `dep-dc83vaflot8c73fd7op0` |

Both services were Live. Each service's Auto-Deploy setting was Off. Blueprint Auto Sync was changed to No and verified. The backend readiness path is `/health/ready`, the frontend targets the hosted backend, and the API allows the exact frontend origin.

## Hosted verification

| Check | Observed result |
| --- | --- |
| HTTPS, health and OpenAPI | Frontend, liveness, readiness, OpenAPI JSON and Swagger all returned HTTP 200. The OpenAPI title and application version were RetirementIQ and 1.0.0. The hosted OpenAPI JSON matched the running portable API document exactly. |
| Financial references | The full FIN-001 fixture matched, including ₹5,89,49,977.83 corpus, ₹7,61,35,765.40 target and 77.43% funding ratio. The age-61 variant returned ₹6,50,33,083.66. The baseline spans 34 years and the variant spans 35. The optional annual endpoint returned 34 nominal year-end values, ending at the baseline corpus. Annual comparison returned 34 and 35 values ending at their respective corpora. |
| Isolation, cache and errors | Six concurrent alternating projections matched their own expected results and returned six distinct request IDs. Projection and comparison responses carried `Cache-Control: no-store`. Invalid age order returned 422 with `VALIDATION_FAILED` and `AGE_ORDER`. Malformed JSON returned 400 `MALFORMED_REQUEST` with a correlation ID and no-store. A disallowed origin received HTTP 400 on preflight without an allow-origin header. |
| Guest browser flow | Chromium at 1440 px and 390 px verified keyboard skip link, valid projection, chart, comparison, age-order validation, disclosures and no horizontal overflow. Reload cleared results. Browser storage checks found no local or session storage entries, IndexedDB databases, cache keys or cookies after submitting fictional inputs. |
| Log sample | In the sampled Render application logs, request entries showed request IDs, status and duration. No fixture-specific corpus figures or financial request field names appeared. This observation covers the visible sample. The Render connector returned no entries for the provider request-log stream in the queried window, so provider-level payload inspection was unavailable. |
| Client latency | Six warm projection requests took 277–836 ms from the verification machine, including network time. This is a smoke sample. The dashboard showed a 512 MB limit and hid the application usage charts. The authenticated Render connector returned 33 one-minute samples from 21:30 through 22:02 IST. Memory was 49,868,800–50,569,216 bytes (47.6–48.2 MiB) and CPU was 0.00159–0.00276 cores. This is a low-traffic observation. The instance count metric returned no samples. |
| Rollback | Both services had one deploy. There is no previous hosted deployment to roll back to. Preserve the verified Git revision and use the published portable package if the hosted preview becomes unavailable. See the [runbook](../../docs/release-deployment-runbook.md). |
| Billing and quota | After provisioning, Hobby billing showed no card, no invoices, $0.00 unbilled and $0.00 projected. Dashboard meters showed 0.62 of 750 free instance hours on refresh, 0 MB of 5 GB bandwidth, 0 of 500 pipeline minutes and 2 of 25 included services used. Values are dashboard snapshots and can lag. No trials, paid resources, databases or disks were provisioned. |

A 3:18 captioned demo recording showed the hosted guest flow, public Evidence Pack and deployed-revision CI from a fresh browser context. No browser console errors or uncaught page errors were observed. The video was kept local. Screenshots were captured with the fictional FIN-001 inputs and visually screened before publication. [Desktop](../../docs/screenshots/hosted/desktop.png) · [Mobile](../../docs/screenshots/hosted/mobile.png).

Commands and tools used included Git and GitHub CLI to check the published revision and CI, the authenticated Render Dashboard for Blueprint provisioning and account checks, the Render connector for service and usage verification, PowerShell and Python urllib for HTTPS smoke tests, and Playwright Chromium for guest verification and screenshots. The owner authorized this deployment under the zero-cost educational preview policy. Codex model and effort selection were unverified. Independent human financial sign-off remains pending. Organizer-specific cohort eligibility, deadline and form remain unverified. No external submission was made.

## Follow-up checks

[Documentation CI](https://github.com/Hemanth9336/RetirementIQ/actions/runs/46922597419) passed 101 Pytest, two Vitest and six Chromium tests, TypeScript and Vite build, both dependency audits and portable Compose smoke. The published RC1 archive was downloaded and its SHA256 independently matched the manifest. [Complete handbook](../../docs/project-handbook/README.md)

## Cold-start recovery

At 22:13 IST the Render idle robots.txt sentinel returned HTTP 200 with a disallow directive, the provider’s documented marker for spun-down Free compute. The first Chromium projection woke the backend and displayed FIN-001 in 14.18 seconds from the button click. The form contribution remained intact and no browser or page errors were observed. There was no manual retry on this successful hosted sample. An earlier probe found the backend active, and its test assertion used a locator that matched more than one contribution field after submission. The final check used the unique baseline field. A separate local injected transport failure verified the retry message, preserved inputs and successful retry. [Idle behavior](https://render.com/docs/free#automatic-robotstxt-responses)

**Release decision** Educational preview release ready under ADR 0006. The first Render deployment has no previous hosted rollback target. The tested portable prerelease is the fallback. Independent human financial sign-off and the external organizer submission remain pending.
