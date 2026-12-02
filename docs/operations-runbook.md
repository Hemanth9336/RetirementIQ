# RetirementIQ engineering operations

## Local commands

- Use the [README](../README.md) for Windows setup and native startup. Use the [portable Docker guide](portable-docker-release.md) for Compose startup and shutdown.
- Run scripts/check.ps1 from PowerShell after installing the pinned dependencies. It checks Python syntax, Pytest, Vitest, TypeScript and the production build. Add -Browser with the local API running and Chromium installed, or -Docker to validate and build Compose without starting services.
- Run the bounded correctness lint used by CI with uvx --from ruff==0.11.13 ruff check --select E9,F63,F7,F82 backend tests. Use npm run build in frontend for strict typing. Dedicated frontend lint remains deferred.
- Verify the release using synthetic FIN-001 only. Check local health and the scenario endpoint according to the portable guide. For authorized hosted checks use the [deployment runbook](release-deployment-runbook.md).
- Audit relative links in changed Markdown and confirm the evidence index points to existing records. Apply the repository evidence-audit skill and leave missing model settings, commit links and human approvals pending.

## CI and deployment control

CI uses standard Ubuntu 24.04 hosted runners in the public GitHub repository. GitHub documents free standard-runner usage for public repositories. CI uses checkout with no persistent credentials, read-only permissions, concurrency cancellation and 15-minute job limits. It retains no custom artifacts. The proposed pipeline adds pinned correctness lint, package builds and dependency audits. It has no cloud credentials, release jobs or deploy targets. [GitHub Actions billing](https://docs.github.com/en/actions/concepts/billing-and-usage)

Use tested branches and owner-approved merges. Confirm the exact release SHA, green CI, account eligibility and the scope-specific gates in [ADR 0006](adr/0006-educational-preview-release.md). Keep pending independent human sign-off visible. Trigger Render manually for only the authorized release, keep Blueprint auto-deploy explicitly off and record each service deploy ID. Verify smoke and roll back or stop release through the [runbook](release-deployment-runbook.md). Deploy hooks and CI-triggered deployments remain deferred. [Render deploy behavior](https://render.com/docs/deploys)

## Proposed recurring maintenance

| Cadence | Work | Failure response |
| --- | --- | --- |
| Weekly, off-peak | Review dependency audit output and the default branch's latest CI. Run a fresh regression only if missing, stale or relevant dependencies changed. | Record SHA, advisory or failing check, severity and owner action. Reproduce locally before proposing a targeted fix. |
| Weekly, same pass | Check documentation links, dirty worktree and evidence completeness. | Record broken targets or missing sources. Keep unverified values explicitly pending. |
| Monthly after hosting | Review Render usage, payment requirements and current plan limits from the dashboard. | If terms require charges or quotas are exhausted, pause release operations and ask the owner how to proceed. |

Record only sanitized metadata, candidate SHA, failed check and next human action. Never send financial bodies to monitoring. Review provider logs and one-off health probes only in an authorized incident or smoke check. Do not schedule availability probes or keep-alives.

## Current live deployment

- [Hosted frontend](https://retirementiq-web.onrender.com) and [readiness](https://retirementiq-api.onrender.com/health/ready) on the free workspace.
- Auto-deploy is Off on both services, and Blueprint Auto Sync is No. The deployed SHA is 11032f9.
- For a prolonged outage, use the verified [portable RC1](https://github.com/Hemanth9336/RetirementIQ/releases/tag/v1.0.0-rc.1). The first deployment has no earlier hosted rollback target. Preserve no-card billing and avoid periodic keep-alive probes.
- Consult the [hosted evidence](../codex-evidence/07-ship/RIQ-E0027-hosted-preview.md) and [troubleshooting playbook](project-handbook/19-troubleshooting-playbook.md) for synthetic check results and failure paths.
