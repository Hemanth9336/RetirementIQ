# RIQ-E0022 Automate-stage verification

**Lifecycle** Automate. **Date** 2026-12-01 IST. GPT-6.2-Astra High and GPT-6.2-Sol Medium were requested by prompt. Actual model settings are unverified.

| Capability | Status and evidence |
| --- | --- |
| Existing public CI | Verified. Workflow 46688549668 passed 101 Pytest, 2 Vitest and 6 Chromium tests on fb5a0ef1b13b6606020f516565d1032679ed1ce1. |
| Expanded CI | Pending hosted execution. Parsed YAML and verified read-only permissions, credential persistence off, standard Ubuntu runner, timeouts and concurrency cancellation. Added bounded Python correctness lint, pinned Python audit, frontend audit and Compose build. No workflow push in this stage. |
| Local command | Ran scripts/check.ps1 with an existing Python environment. 101 Pytest and 2 Vitest passed. Python compilation, strict TypeScript and Vite build passed. Existing TestClient warning remained. Optional browser mode was not rerun; published CI is separate. |
| Lint and audits | Ruff correctness rules passed. pip-audit 2.10.1 found no known Python runtime vulnerabilities. npm audit reported zero vulnerabilities. Dedicated frontend lint remains deferred. |
| Docker | Portable two-service build and smoke passed in the preceding Ship-stage check. Added Compose build to proposed CI. No hosted Docker execution yet. |
| Reusable skills | Authored six SKILL.md manifests and validated their names, metadata and evidence instructions. The first validator asserted a generic literal word and was corrected to check the documented evidence instruction. Ran the financial and API procedures directly: 77 passed, one existing warning. Native skill activation remains unverified. |
| Scheduling | Local automation tool is exposed. Cost and entitlement unverified. No schedule configured or executed. |
| Deployment automation | Manual, owner-approved Render deployment is documented. Auto-deploy is off. No deploy hooks, recurring workflows, cloud changes or deployment events. |

**Files** CI workflow, six repo skills, Windows verifier, review templates, operations runbook, capability records and traceability. No application changes. Previous Ship packaging edits remain separate.

**Disposition** Local automation preparation complete. Proposed commit: ci: complete reusable engineering and maintenance automation. Pending approval to publish and verify expanded CI. RELEASE BLOCKED on workspace eligibility, independent financial sign-off, separate deployment approval and hosted verification.

**Publication preflight follow-up.** Expanded CI now starts the isolated Compose app and runs scripts/compose_smoke.py before teardown. The exact script passed against both local containers, including FIN-001, annual details, default response shape, comparison and no-store. The bounded Ruff check also passed. This entry precedes the hosted run.
