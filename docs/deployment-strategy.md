# Zero-cost deployment strategy

The approved guest-first P0 target is ₹0 per month and free public access. Use Render Static Site for the React frontend and Render Free Web Service for the FastAPI backend, subject to actual no-card eligibility. Use provider HTTPS and free subdomains. Standard GitHub-hosted runners are free for public repositories. Private repositories have plan-dependent quotas. [GitHub Actions billing](https://docs.github.com/en/actions/concepts/billing-and-usage). No deployment, push, account setup or billing changes are part of local Build.

## Proposed Render settings

The review prepared a [Render Blueprint](../render.yaml) with both auto-deploy triggers off. Obtain separate approval and verify no-card eligibility before importing or creating either service.

| Service | Setting |
| --- | --- |
| Static site | Root directory `frontend`. Build with `npm ci && npm run build`. Publish `dist`. Set `VITE_API_BASE_URL` to the exact HTTPS backend origin. |
| Free web service | Repository root and `Dockerfile`. Render supplies PORT. Set `ALLOWED_ORIGINS` to the exact HTTPS frontend origin. Health check path `/health/ready`. |
| Privacy | No database, AI provider or secrets are needed. Disable API access logs and inspect hosting logging and telemetry for synthetic marker leakage before release. Keep the backend CORS allowlist exact. |
| Release | Manual authorized deployment. Run synthetic projection and comparison, check preflight and readiness, and verify cold-start recovery. Record the source SHA and confirm rollback to a previously tested compatible image. |

The browser uses a same-origin dev proxy locally. The two hosted origins use explicit CORS with credentials disabled. No personal financial data persists in the app, browser storage, or logs. Cap JSON bodies and use a process-wide guest request budget without storing IP addresses. Verify warm and cold requests and browser recovery.

## Free-tier limitations and gate

Provider documentation rechecked on 2026-12-01 IST. The public plans are documented. The actual Render workspace, remaining bandwidth and build minutes, and ability to provision both services without a card remain pending verification.

Render documents spin-down after 15 idle minutes, a wake-up of about one minute, 750 monthly free instance hours shared across a workspace, and bandwidth and build quotas. The service filesystem is ephemeral. Exceeding usage without a payment method can suspend service or disable builds. The free tier is suited to hobby or preview use and comes with availability constraints. [Render free service limits](https://render.com/docs/free).

Before deployment, check the actual account and workspace allow the selected plans without a card, billing enablement or paid trial. Verify current included bandwidth and pipeline usage. Stop if the workspace requires a card, billing, paid resources, a paid subscription or a trial that converts to paid. Keep auto-deploy off until the owner approves release. Validate an anonymous cold request and a retry. Do not run keep-alive jobs. Verify GitHub authentication and free CI eligibility before remote publishing. If no-card eligibility fails, request approval for a different free host. Docker and the stateless API allow migration to an equivalent host without database migration.
