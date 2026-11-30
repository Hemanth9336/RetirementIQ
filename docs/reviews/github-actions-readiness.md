# GitHub Actions readiness

Verified the canonical OneDrive Git root and Phase 0 commits local milestone 1 and local milestone 2. Read-only CLI and account API checks confirmed authentication as **Hemanth9336**.

The [workflow](../../.github/workflows/guest-p0.yml) uses one standard Ubuntu job with read-only repository contents permission, a 15-minute timeout and cancellation of stale runs for the same ref. It installs Python and npm dependencies, runs Pytest and Vitest, runs TypeScript and the production frontend build, and starts the local API for Chromium. It performs no publication or deployment.

Standard GitHub-hosted runners are free for public repositories. Validate target repository visibility and applicable quotas before enabling work that could use billable minutes. [GitHub Actions billing](https://docs.github.com/en/actions/concepts/billing-and-usage)

**GitHub run status:** Pending. No workflow execution on GitHub was triggered or verified. Local equivalent commands and GitHub account authentication do not establish a hosted CI pass. See [release checklist](../release-checklist.md).
