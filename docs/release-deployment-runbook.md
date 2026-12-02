# RetirementIQ zero-cost deployment runbook

**Status** Educational preview live. Independent human financial sign-off remains pending. See the hosted verification below.

## Workspace verification

Select the intended workspace in the Render dashboard. Read the workspace plan, billing and payment-method status, outbound bandwidth, pipeline minutes and free instance hours. Confirm the GitHub integration can see Hemanth9336/RetirementIQ, both service types are offered on free plans, and the Blueprint preview includes only the expected services. Stop before applying the Blueprint during verification. Stop if a card, paid trial, paid plan or billing is required. Record actual included and remaining quotas without account identifiers.

Render documents 15-minute idle spin-down, roughly one-minute cold starts, 750 monthly free instance hours per workspace and shared bandwidth and build constraints. Workspace allowances and usage require direct verification. Avoid keep-alive traffic. [Render free limits](https://render.com/docs/free)

## Apply after authorization

1. Confirm green CI and the application SHA, close the reviewer gate, and obtain authorization naming the workspace and the two free services. Use the repository and main branch with the verified source SHA or its reviewed documentation-only descendant.
2. Preview render.yaml and confirm retirementiq-api is a Free Docker Web Service using the repository-root Dockerfile. Keep auto-deploy off. Render supplies PORT. Set the readiness health check to /health/ready. Use the allocated HTTPS onrender.com origin.
3. Confirm retirementiq-web is a Free Static Site with root frontend, Node 22.23.5, build npm ci && npm run build, and publish directory dist. Keep auto-deploy off. Set VITE_API_BASE_URL to the exact API HTTPS origin with no trailing path. Rebuild the static site whenever this build-time setting changes.
4. Set backend ALLOWED_ORIGINS to the exact allocated frontend HTTPS origin. If either hostname changed during provisioning, correct its counterpart before accepting traffic. Keep credentials disabled. Confirm there are no databases, external AI calls, custom paid domains or paid resources.

## Hosted smoke and rollback

- Verify HTTPS, readiness and liveness. Load the frontend at desktop and 360 px and complete the synthetic baseline and comparison from the browser.
- Check FIN-001 corpus INR 58,949,977.83 and required target INR 76,135,765.40. Verify the annual endpoint ends at the corpus and default request shape is preserved. Test supported comparison, rejected malformed input, allowed and unapproved CORS origins, and no-store headers.
- After an idle period verify cold-start retry and input preservation. Confirm synthetic request markers are absent from provider and application logs and durable browser storage. Verify spend remains zero and document results.
- Record each service deploy ID, SHA and environment configuration after a known-good deployment. For a subsequent failed release, roll back the affected services to the previous compatible deploy or manually redeploy the verified SHA under the same settings. Restore prior origins if they changed and rerun smoke checks. On an initial failure with no known-good deploy, stop release and suspend or remove resources only with owner approval. No data migration is required.

## Hosted verification record

See the hosted verification below for the deployed revision and both HTTPS origins.

| Area | Pass evidence |
| --- | --- |
| HTTPS and contract | Frontend loads via HTTPS; API liveness and readiness pass; browser uses the deployed API origin. Compare default and annual JSON with the versioned contract, and verify FIN-001 and one retirement-age change. |
| Safe errors and isolation | Confirm malformed input and disallowed CORS origin fail safely. Send a small simultaneous batch of two distinct synthetic profiles and compare each result to its reference. Check distinct request IDs and no-store on successful and error responses. |
| Privacy | Use synthetic inputs only. Confirm browser local and session storage, IndexedDB, cache storage and cookies contain no submitted values after calculation and reload. Review provider and app logs for synthetic markers. Record limits on access to infrastructure logs. |
| Cold and warm behavior | After normal idle, verify the recovery message, intact inputs and successful manual retry. Time a small set of warm requests separately. Record sample count, median and observed tail, with timestamps and method. Record unavailable memory metrics as unverified. |
| Frontend | Verify keyboard use, desktop and mobile widths and visible metric text alongside charts. Note chart timing if measurable. Capture only fictional values. |
| Rollback | Record the first known-good deploy and configuration for each service. Verify rollback options before release. After rollback, rerun the same HTTPS, FIN-001, comparison, CORS and privacy checks. On first-deploy failure, stop release if no known-good revision exists. |

Keep local benchmark values separate from hosted observations. Do not generate keep-alive traffic. Record any unobservable metric as unverified.

## Official Render terms checked 2026-12-01 IST

Render lists a $0 Free Web Service compute plan with 0.1 CPU and 512 MB RAM, and free static sites. Web services use provider subdomains and managed HTTPS. Configure the container to bind to 0.0.0.0 on the provider PORT. The Free Web Service has a shared 750-instance-hour monthly workspace allowance and can sleep after 15 idle minutes. The published Hobby workspace allowances are 5 GB outbound bandwidth and 500 Starter build minutes per month. Without a card, Render documents suspension or blocked new builds when the relevant quota is exhausted. These figures describe the public plans. Actual workspace eligibility, billing state, plan, GitHub access and remaining allowances require dashboard verification.

[Free services](https://render.com/docs/free) · [Compute plans](https://render.com/docs/compute-plans) · [Web services](https://render.com/docs/web-services) · [Bandwidth](https://render.com/docs/outbound-bandwidth) · [Build pipeline](https://render.com/docs/build-pipeline) · [Blueprint fields](https://render.com/docs/blueprint-spec)

## Final cost-control checklist

The mandatory infrastructure target is INR 0 per month. This excludes the owner's existing computer, internet, electricity and any existing personal ChatGPT subscription. The deployed app has no ChatGPT or OpenAI subscription requirement.

| Resource | Target and release check |
| --- | --- |
| React, TypeScript, Tailwind, Python, FastAPI and the financial engine | INR 0 through open-source tooling and local deterministic calculation. No external calculation API. |
| Render frontend and backend | INR 0 subject to the actual workspace offering a free Static Site and Free Docker Web Service without a required card, billing or trial. Check remaining quotas before provisioning. |
| Domain, HTTPS and monitoring | INR 0 using provider subdomains, managed TLS, included logs and on-demand health checks. No custom paid domain, monitoring subscription or keep-alive workflow. |
| GitHub and Actions | INR 0 using the public source repository and standard hosted runners within applicable free-use limits. |
| Docker | INR 0 subject to the owner's applicable Docker license eligibility. The local fallback has no cloud runtime requirement. |
| Azure, PostgreSQL and OpenAI API | None are required or provisioned by the application or its delivery configuration. |

The next repository action is to review and approve publication of the separate Ship packaging, Automate workflow and final evidence changes, then verify CI on the resulting public SHA. In parallel, finish Render sign-in and obtain independent financial sign-off. Stop before service creation until workspace eligibility and separate deployment approval are recorded. The organizer's eligibility and evaluation requirements remain unverified.

For the limited educational preview only, apply [ADR 0006](adr/0006-educational-preview-release.md) in place of the earlier internal human sign-off provision. The review remains pending. Actual no-card eligibility and hosted verification still apply.

## Hosted educational preview

[Frontend](https://retirementiq-web.onrender.com) · [API readiness](https://retirementiq-api.onrender.com/health/ready) · [OpenAPI](https://retirementiq-api.onrender.com/openapi.json) · [Deployment evidence](../codex-evidence/07-ship/RIQ-E0027-hosted-preview.md)

Both services deployed revision 11032f9. Both service auto-deploys and Blueprint Auto Sync are off. For an approved update, manually deploy a verified commit and repeat readiness, FIN-001, exact-origin CORS and billing checks. The initial deployment has no previous hosted rollback target. Use the [portable prerelease](https://github.com/Hemanth9336/RetirementIQ/releases/tag/v1.0.0-rc.1) during outages. Once a prior deploy exists, select the previous known-good deploy for each service and repeat the smoke checks. [Render free-tier limits](https://render.com/docs/free)
