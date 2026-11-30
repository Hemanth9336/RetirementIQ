# RetirementIQ Codex Prompt Playbook V3.1

Zero-cost development, deployment and competition submission for the approved guest-first P0.

## How to use this playbook

Use the canonical OneDrive repository at `the local project checkout`. Preserve its Phase 0 history, prior prompts, approved requirements, and local Build work. Read [AGENTS.md](../AGENTS.md), the [PRD](PRD.md), [Build readiness](build-readiness.md), and the [decision log](../codex-evidence/decision-log.md). Prompts 15–50 are intended for separate Codex tasks. Include the relevant prompt and apply these common instructions each time.

1. Select the indicated model and reasoning effort in the Codex picker. Record the actual setting in the [Evidence Pack](../codex-evidence/README.md), or mark it unverified. A recommended setting does not establish which model ran.
2. Inspect the repository and current evidence before editing. If the prompt's deliverable already exists, verify it, record what was checked and fix only verified gaps. Previous runs are historical evidence. A test is counted as a fresh pass only when run on the current candidate.
3. Preserve approved scope, calculation formulas and test coverage. Use synthetic data. Temporary scenario state stays in page memory. No private accounts, database, SQLAlchemy, Alembic, or AI integration are required for P0. Use static educational explanations.
4. Keep the infrastructure target at ₹0. Render Static Site and Free Web Service are the proposed destinations, with GitHub Actions within free limits, Docker for portability, and free HTTPS subdomains. Verify terms, quotas and actual no-card eligibility before deployment. Never enable billing, sign up for a paid trial or assume free availability is guaranteed.
5. At closeout, report files, commands, actual checks, evidence links, blockers and the next authorized step. Record human decisions and SHA only when verified. Separate local Build, hosted release and competition submission. Get separate authorization before push, deployment, external submission, or scope changes.

The supplied SVG describes the browser, Render static frontend, stateless FastAPI backend, deterministic engine and engineering tools. Use it as an architecture reference. [Deployment strategy](deployment-strategy.md)

| Configuration | Exact model name | Reasoning |
| --- | --- | --- |
| Luna – Low | GPT-6-Luna | `low` |
| Sol – Medium | GPT-6.2-Sol | `medium` |
| Astra – High | GPT-6.2-Astra | `high` |
| Astra – Extra High | GPT-6.2-Astra | `xhigh` |

For Prompt 36, use Astra – High if the review does not justify Extra High. Record which configuration was actually selected. Model selection and tool access vary by session.

## Understand

Preserve the completed [problem analysis](problem-analysis.md), [personas](user-personas.md), [PRD](PRD.md), and [financial methodology](financial-calculation-specification.md). Keep earlier Design work under its original evidence paths. The revised playbook follows the eight lifecycle labels supplied for the Google Form.

## Plan

Preserve the existing [roadmap](project-roadmap.md), [backlog](backlog.md), and [milestones](milestones.md). When a later prompt exposes a gap, amend the affected requirement or plan with traceability and owner approval where required. The latest [local Build evidence](../codex-evidence/04-build/RIQ-E0005-guest-first-local-build.md) reports working guest flows and local tests. Hosted verification, repository publication and competition submission remain separate.

## Build

### Prompt 15 – Resume the existing guest-first build

**Configuration:** Sol – Medium.\
**Read first:** README.md, AGENTS.md, the decision log and Build evidence.

Verify the canonical Git root, Phase 0 history, working-tree changes and current milestones. Reconcile only stale P0 labels and identify the smallest unfinished task. Preserve tracked and untracked work.

**Acceptance:** A baseline note distinguishes observed state, prior evidence and tasks still open. No repository reinitialization or repeated discovery.

### Prompt 16 – Strengthen independent financial references

**Configuration:** Astra – High.\
**Read first:** Financial specification and FIN-001–010.

Inspect the fixture derivations. Add independently calculated cases only for missing zero and near-zero returns, negative returns with contributions, rounding ties and extreme supported inputs. Keep the 25× baseline and age-derived horizon.

**Acceptance:** Expected values cite their independent derivation. True zero and positive sub-paise targets are distinguishable.

### Prompt 17 – Verify the pure Python engine

**Configuration:** Astra – High.\
**Read first:** backend/finance.py and approved fixtures.

Review the existing engine and correct verified deviations in contribution timing, Decimal context, bounds, reproducibility or output rounding. Keep all dependencies outside the domain layer.

**Acceptance:** Every approved fixture matches at published precision. No HTTP, database, AI or time dependency enters the engine.

### Prompt 18 – Align guest routes with the API contract

**Configuration:** Sol – Medium.\
**Read first:** FastAPI adapter and OpenAPI.

Compare live projection, comparison and health routes against the approved P0 subset. Check status codes, request limits, typed errors and financial response units. Repair confirmed drift and keep deferred routes absent.

**Acceptance:** Contract tests exercise ordinary and invalid requests. Guest input is transient and errors contain no financial payload.

### Prompt 19 – Polish the financial input flow

**Configuration:** Sol – Medium.\
**Read first:** Calculator, UI guide and FR-01–02.

Improve visible labels, the fictional example, validation focus and recovery after an unavailable response. Keep in-page temporary state and preserve inputs on retry.

**Acceptance:** Keyboard users can complete the form. Invalid values receive actionable errors and no request proceeds with invalid inputs.

### Prompt 20 – Present results and essential charts

**Configuration:** Sol – Medium.\
**Read first:** FR-03, UI design and calculation spec.

Verify Indian digit grouping, decimal-safe display, today's INR versus future INR, full assumptions and 25× heuristic wording. Keep a visible equivalent for charts.

**Acceptance:** Results match API values including zero target and sub-paise cases. No guaranteed readiness or investment claims.

### Prompt 21 – Finish one-variable comparison

**Configuration:** Astra – High.\
**Read first:** FR-04, comparison code and fixtures.

Verify contribution, retirement-age and inflation variants. Preserve the submitted baseline and reject no-op or unsupported changes. Label different horizons and omit cross-date nominal deltas.

**Acceptance:** Tests show changed and unchanged inputs, baseline immutability, retry behavior and correct results.

### Prompt 22 – Review deterministic educational content

**Configuration:** Sol – Medium.\
**Read first:** Glossary wording in the UI, FR-10 deferrals and architecture reference.

Review existing static explanations for inflation, target and funding ratio. Improve P0 inline help where needed. Keep a standalone education feature deferred unless approved.

**Acceptance:** Core terms are plain-language and accurate. No inference, AI SDK, credential or new remote endpoint is required.

### Prompt 23 – Harden frontend–backend integration

**Configuration:** Astra – High.\
**Read first:** Local Vite proxy, Render strategy and risk register.

Verify permitted origins, no credentialed cross-origin requests, bounded payloads, API URL configuration, non-JSON responses and cold-start retry behavior. Keep localhost defaults local.

**Acceptance:** Local integration passes and hosted configuration is explicit. No deployment or provider enrollment.

### Prompt 24 – Verify portable local packaging

**Configuration:** Sol – Medium.\
**Read first:** Dockerfile, Compose and README.

Build the current image, run a temporary local readiness and FIN-001 smoke test and tear down only test resources created by this run. Check the frontend production output.

**Acceptance:** Record build and smoke outcomes with artifact identifiers where available. No registry push.

## Test

### Prompt 25 – Run deterministic unit regression

**Configuration:** Astra – High.\
**Read first:** FIN fixtures, finance tests and NFR-01.

Run the backend suite and independently check a representative sample of published amounts, zero targets and rounding rules. Add regression coverage for verified gaps and rerun.

**Acceptance:** All required fixture cases pass or the failure remains blocking with an evidence link.

### Prompt 26 – Test API behavior and abuse limits

**Configuration:** Sol – Medium.\
**Read first:** OpenAPI, SEC-02 and SEC-03.

Exercise guest success, invalid payloads, unknown fields, error pointers, oversized requests, rate limits and absence of deferred routes in a controlled local environment.

**Acceptance:** Expected status and safe error envelope are verified, with no echoed sensitive marker or body persistence.

### Prompt 27 – Test React components and client formatting

**Configuration:** Sol – Medium.\
**Read first:** Vitest and UI requirements.

Run existing unit tests and cover important gaps in input correction, errors, loading, stale state, comparison labels and large INR values.

**Acceptance:** Report actual tests and outcomes. Keep financial calculations out of the client.

### Prompt 28 – Run browser journeys at mobile and desktop widths

**Configuration:** Sol – Medium.\
**Read first:** Playwright, E2E-01 and NFR-04.

Run the real guest form → projection → comparison through the local API at 360 px and a desktop width. Verify no login or AI dependency and test a recoverable API failure.

**Acceptance:** Result agrees with the reference case, layout fits and retry retains inputs. Report exact browser and run outcome.

### Prompt 29 – Check accessibility and comprehension

**Configuration:** Sol – Medium.\
**Read first:** A11Y-01 and persona research plan.

Verify keyboard-only completion, focus order, visible labels, error announcements, contrast and accessible chart alternatives. If real sessions are available, use the existing synthetic script and report only observed findings.

**Acceptance:** Document check-by-check results. Participant outcomes remain pending unless sessions occurred.

### Prompt 30 – Rehearse a clean installation

**Configuration:** Sol – Medium.\
**Read first:** README, lockfile and NFR-06.

Use an isolated clean environment to install from documented setup, build frontend, run the API and complete a synthetic smoke. Avoid modifying the working environment unnecessarily.

**Acceptance:** Record tool versions, commands, checks, missing prerequisites and whether the setup is reproducible.

### Prompt 31 – Assess local performance and cold-start UX

**Configuration:** Astra – High.\
**Read first:** D-06, PERF-01 and deployment strategy.

Measure local warm latency with an approved synthetic workload and exercise a simulated delayed or unavailable backend. Define hosted cold-start checks separately.

**Acceptance:** Record sample size, p95, error rate and environment. Mark measured local and unverified hosted outcomes distinctly.

## Review

### Prompt 32 – Independently review financial correctness

**Configuration:** Astra – High.\
**Read first:** Engine, fixtures and FIN acceptance criteria.

Review formulas, units, assumptions and code without relying on author summaries. Check replayability, horizon labeling and limits. Record any required independent domain validation separately.

**Acceptance:** Classify discrepancies by severity and preserve the blocker if expert sign-off is still required.

### Prompt 33 – Review privacy and security of the guest release

**Configuration:** Astra – High.\
**Read first:** Threat model, risk register and planned deployed topology.

Review secret handling, synthetic marker redaction, CORS, safe rendering, input limits, dependency findings and any leaked browser storage. Use local defensive tests only.

**Acceptance:** Document actual findings and corrective checks. No public release with unresolved blocking defects.

### Prompt 34 – Review P0 scope and release consistency

**Configuration:** Astra – High.\
**Read first:** PRD, OpenAPI, UX, backlog and traceability.

Confirm approved guest-only scope across docs, routes and tests. Check deferred features and public acceptance criteria. Resolve only unambiguous drift.

**Acceptance:** Trace each applicable P0 requirement to an implementation and test artifact. Obtain approval for scope changes.

### Prompt 35 – Fix and rerun release blockers

**Configuration:** Astra – High.\
**Read first:** Open findings and failing checks.

Make focused fixes with regression tests in approved scope. Retest affected integration and financial boundaries. Escalate unresolved methodology or release decisions.

**Acceptance:** Every closed finding links to verified retest evidence. Open blockers stay visible.

### Prompt 36 – Perform final cross-system readiness review

**Configuration:** Astra – Extra High.\
**Read first:** Current candidate, gates, open risks and evidence.

Use extra-high reasoning if justified by cross-system complexity. Review local Build, financial and privacy sign-off, deployment dependencies and submission readiness as separate gates.

**Acceptance:** Publish a factual go, conditional go or hold for each gate and identify the next authorized action.

## Document

### Prompt 37 – Finalize the README and setup instructions

**Configuration:** Luna – Low.\
**Read first:** Verified commands and deployment strategy.

Update setup, architecture, test and synthetic showcase steps from verified results. Explain guest scope, timing and free hosting limits in plain language.

**Acceptance:** A fresh reader can reproduce documented setup. Pending URLs and unsupported setup steps remain labeled.

### Prompt 38 – Document the financial model for users

**Configuration:** Sol – Medium.\
**Read first:** Approved model and independent examples.

Write a short methodology and limitations guide with worked INR numbers, return and inflation inputs, and scenario interpretation.

**Acceptance:** Published values match fixtures. Terms and money basis are explicit, and the model is presented as educational.

### Prompt 39 – Complete the evidence pack and traceability

**Configuration:** Sol – Medium.\
**Read first:** Evidence template, logs and requirements matrix.

Reconcile actual tasks, model settings, test runs and artifact links. Mark unavailable items pending and remove sensitive values or unauthorized sharing links.

**Acceptance:** Evidence is consistent, sanitized and follows the organizer rubric only where independently verified.

### Prompt 40 – Prepare the technical demo and submission narrative

**Configuration:** Luna – Low.\
**Read first:** PRD, verified outcomes and official instructions if available.

Draft a concise demo using fictional data and explain the problem, the build, the limits and the role of Codex. Prepare screenshot and link placeholders for items still pending.

**Acceptance:** Demo is reproducible. Every claim has support and the draft reflects the real submission fields.

### Prompt 41 – Prepare the design closure and release notes

**Configuration:** Luna – Low.\
**Read first:** Decision log, Git status and verified gates.

Group design and application changes for review, draft commit messages and note unresolved or deferred items. Check the commit contents for credentials and generated artifacts.

**Acceptance:** Present proposed local commits with clean scope. Commit only as authorized. No push, deployment or submission.

## Ship

### Prompt 42 – Verify free hosting eligibility

**Configuration:** Sol – Medium.\
**Read first:** Official Render and GitHub documentation and account settings where available.

Verify current zero-cost eligibility, no mandatory card or paid trial, workspace quotas, cold-start limits, free HTTPS and CI allowance. Use authorized read-only account checks and record actual findings.

**Acceptance:** Report provider policy separately from account eligibility. Stop before provisioning if terms are incompatible and ask before proposing a host switch.

### Prompt 43 – Prepare and review Render deployment configuration

**Configuration:** Astra – High.\
**Read first:** Render deployment strategy and Docker build.

Set the intended service roots, build commands, static output, API base URL, bind port, explicit CORS origin, health check path and logs. Define rollback and test plan.

**Acceptance:** Validate the configuration locally and identify remaining settings. No remote changes without separate approval.

### Prompt 44 – Prepare authorized GitHub publication

**Configuration:** Sol – Medium.\
**Read first:** Canonical Git repository and closure proposal.

Verify branch, history, tracked files, secrets, confirmed repository visibility and GitHub authentication. Present exact commit, remote and expected effect before any push not yet approved.

**Acceptance:** History is preserved and candidate is reviewed. Proceed with remote push only if explicitly authorized.

### Prompt 45 – Deploy the approved candidate on Render

**Configuration:** Astra – High.\
**Read first:** Release approval, GitHub candidate and no-card eligibility.

After separate deployment authorization, configure only the verified Free Static Site and Free Web Service. Track deployment to a terminal state and recover within approved free scope.

**Acceptance:** Record the source SHA, HTTPS URLs, plan confirmation and status. Stop if billing, a card or a paid plan is required.

### Prompt 46 – Verify the hosted application

**Configuration:** Astra – High.\
**Read first:** Authorized public candidate and synthetic fixture.

Smoke-check actual public links, projection, comparison, CORS, secret and payload redaction, cold-start recovery and rollback availability. Check from a guest browser.

**Acceptance:** Record tested URL, timing and outcomes. Report availability limits and stop release on blocking defects.

### Prompt 47 – Audit competition submission and handoff

**Configuration:** Astra – High.\
**Read first:** Official Google Form details supplied by the owner, demo and verified artifacts.

Validate required form fields, public URL and repository access, evidence and final narrative. Request any missing official details and submit only with separate authorization.

**Acceptance:** Deliver an exact submission checklist and draft. Report submission confirmation only after observing it.

## Automate

### Prompt 48 – Verify and refine free CI checks

**Configuration:** Sol – Medium.\
**Read first:** Existing GitHub Actions workflow and required suites.

Review runner eligibility, read-only permissions and timeout. Verify local equivalents and inspect a hosted run only after authorized publication. Keep tests, typecheck, build and browser checks within free limits.

**Acceptance:** Record workflow status and artifact links or a concrete blocker. No auto-deploy or paid runner.

### Prompt 49 – Create a lightweight release and monitoring runbook

**Configuration:** Sol – Medium.\
**Read first:** Health endpoints, deployment and risk register.

Document manual on-demand smoke checks, Render usage review, safe logs, cold-start triage, rollback and migration triggers. Avoid keep-alive jobs and unnecessary automation services.

**Acceptance:** The owner can reproduce recovery steps without spending money. No monitoring automation is silently created.

### Prompt 50 – Perform the final evidence and lifecycle audit

**Configuration:** Astra – High.\
**Read first:** All eight lifecycle stages, final gate results and submission draft.

Check end-to-end evidence, traceability, approvals, costs, deadlines and claimed publication or submission status. Reconcile automation results with the release candidate.

**Acceptance:** Deliver a truthful final handoff and exact pending actions. Archive or submit only if separately authorized.
