# RetirementIQ release checklist

**Assessment: RELEASE BLOCKED.** Local verification and external release are separate gates. The owner requires zero mandatory infrastructure cost.

| Gate | Status and evidence |
| --- | --- |
| Canonical repository and Phase 0 history | Verified. OneDrive root, commits local milestone 1 and local milestone 2, and an empty staging area were checked. |
| Guest-first scope and financial contract | Verified locally. See [independent financial validation](reviews/financial-validation.md). Required independent human/domain review, where applicable under the threat model, remains pending. |
| Automated checks, clean install and local smoke | Passed locally. Clean installs, 46 Python, 2 Vitest and 6 Chromium cases, production build and Docker smoke. See the [test execution report](reviews/test-execution.md). |
| Security, privacy, dependencies and performance | See [security and code review](reviews/security-and-code-review.md). Hosted log redaction, cold-start behavior and resource use remain unverified. |
| Codex configuration | Requested settings documented. Active model and reasoning effort remain unverified. |
| GitHub authentication | Verified as Hemanth9336. |
| GitHub Actions | [Workflow prepared](reviews/github-actions-readiness.md). Await first successful hosted run on the approved candidate. |
| Render ₹0 eligibility | [Configuration prepared](reviews/zero-cost-deployment-readiness.md). Account no-card eligibility and workspace quotas remain unverified. Stop if billing, a paid trial, or paid resources are required. |
| Public smoke and rollback | Pending authorized deployment. Verify exact origins, HTTPS subdomains, cold retry, provider log safety and rollback. |
| Commit, push, and deployment approval | Review the [proposed commits](reviews/proposed-commits.md). Commit only after approval. Push and deploy require separate approval. |

No account, database, saved-state or AI feature is part of the guest release. Keep synthetic data in tests and evidence. Record precise outcomes and candidate identifiers before closing release gates.

## Public history blocker

**Blocked before GitHub creation and push.** The existing history contains a workstation path and personal email. Review the [audit evidence](../codex-evidence/06-review/RIQ-E0009-publication-preflight.md) and obtain a separate decision about publication of those values or a sanitized publication history.

## Sanitized publication candidate

Privacy issues were addressed in this separate checkout. Local regressions passed. **RELEASE BLOCKED** pending organizer verification of the sanitized history, followed by hosted CI, no-card Render eligibility, authorized deployment, hosted smoke and any required human financial sign-off. [Publication evidence](../codex-evidence/06-review/RIQ-E0010-sanitized-publication.md)

## Current Test-stage decision

Technical Review can proceed. The historical publication notes above describe the private history preflight. The sanitized public repository and documentation successor passed hosted CI. See the [Test report](test-report.md). RELEASE BLOCKED remains in effect pending actual Render eligibility, human financial sign-off, deployment approval and hosted verification.

## Automate readiness

Existing public CI is green. Expanded CI and local engineering workflows are prepared and locally checked. Publication and hosted execution of the updated workflow are pending. Recurring tasks and remote deployment triggers are disabled. See the [Automate evidence](../codex-evidence/08-automate/RIQ-E0022-automation-closure.md).

## Current educational preview gates

[ADR 0006](adr/0006-educational-preview-release.md) governs the educational prerelease and supersedes earlier internal preview gating. Human financial sign-off is pending and remains required for professional or real-decision use. Verify visible disclosures, independent automated references and CI before prerelease publication. Render hosting is live under the verified Hobby allowances described below. The organizer submission gate is separate.

## Hosted educational preview status

**EDUCATIONAL PREVIEW RELEASE READY.** This limited release remains governed by ADR 0006.

- [x] Verify both free Render services, provider HTTPS, no payment card and $0.00 billing snapshot.
- [x] Verify service auto-deploy and Blueprint Auto Sync are off.
- [x] Verify the financial fixtures, hosted UX, validation, concurrency, no-store, exact CORS and application log sample.
- [x] Verify deployed-revision CI and inspect the fictional desktop and mobile screenshots.
- [x] Observe an actual cold start and successful FIN-001 projection with retained input.
- [x] Verify the checksum and availability of the portable fallback. A hosted rollback exercise awaits a previous deployment.
- [x] Record the provider memory and CPU sample through the Render connector.
- [ ] Independent human financial sign-off remains pending under the educational preview ADR.
- [ ] Confirm organizer-specific eligibility, cohort deadline, form and final owner approval.

See [hosted verification](../codex-evidence/07-ship/RIQ-E0027-hosted-preview.md).
