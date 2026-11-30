# RetirementIQ engineering instructions

## 1. Objectives and scope

RetirementIQ is a solo GeeksforGeeks × OpenAI Build with Codex challenge project. It helps users explore retirement scenarios, compare trade-offs, and understand how assumptions affect projections. Results are illustrative. Document their assumptions, uncertainty, limitations, and intended use.

Inspect the relevant code, tests, configuration, and documentation before editing. Work within the approved lifecycle stage and make focused changes. Preserve existing contracts unless the task requires a change. Ask the solo developer to resolve material product, financial methodology, architecture, and release decisions. The solo developer retains ownership of all decisions. Phase 0 covers repository setup, engineering standards, and evidence collection.

## 2. Stack and architectural boundaries

- Frontend: React, strict TypeScript, Tailwind CSS, and Recharts. Collect inputs, call the API, and display results. Keep financial calculation logic on the backend.
- Backend: Python 3.12, FastAPI, and Pydantic. Keep routes responsible for validation, authentication, and response mapping. Put orchestration in service code and keep calculation modules independent of HTTP, persistence, and AI.
- Persistence: PostgreSQL and SQLAlchemy. Keep queries and transaction management outside the financial engine.
- Testing: Pytest, Vitest, and Playwright. Use Node.js 22 for frontend tooling.
- AI: The optional OpenAI API assistant may explain verified results from the financial engine. AI must never calculate or invent financial projections, inputs, or assumptions. Provide only the minimum approved and sanitized context. Keep the simulator usable when AI is unavailable.
- Infrastructure: Docker, GitHub Actions within free limits, and Render free services for guest-first P0. Use sanitized logs and health checks. Verify no-card eligibility and obtain separate approval before external release.

### Financial engine

Use deterministic, independently tested Python logic for every financial calculation. The same validated inputs, model version, and explicit seed where applicable must produce the same results. Pass dates and assumptions explicitly. Keep calculations independent of system time, network access, and mutable global state.

Document formulas, currency and rate units, timing conventions, and precision and rounding rules before implementation. Use Decimal or integer minor units where money requires exact representation. Record the rationale and tolerances for any approximate numerical method. Reject invalid or unsupported inputs at the boundary.

## 3. Repository structure

| Path | Responsibility |
| --- | --- |
| `frontend/` | Web UI, frontend tooling, and component tests |
| `backend/` | API, financial engine, application services, persistence, and backend unit tests |
| `tests/` | Cross-component integration and browser end-to-end tests |
| `docs/` | Requirements, methodology, contracts, decisions, and runbooks |
| `infra/` | Container and cloud configuration |
| `codex-evidence/` | Sanitized lifecycle evidence |
| `.github/workflows/` | CI and deployment workflow definitions |
| `.env.example` | Configuration names and safe example values |

## 4. Python and TypeScript standards

- Python: Follow PEP 8 and the repository's configured formatter and linter. Type public functions and domain models. Use explicit imports, narrow exceptions, and small functions with clear responsibilities. Use Pydantic at external data boundaries.
- TypeScript: Keep strict checking enabled. Prefer specific types and use narrowing or runtime validation for external data. Avoid unchecked assertions, implicit coercion, and unnecessary use of `any`. Use accessible semantic controls and chart labels, and handle loading, empty, and error states.
- Use the package manager and lockfile established by the repository. Explain why a new dependency is needed and update the lockfile when changing dependencies.

## 5. Naming conventions

- Python modules, functions, variables, database tables, and columns use `snake_case`. Python classes and TypeScript types and React components use `PascalCase`.
- TypeScript functions, variables, and hooks use `camelCase`. Start React hook names with `use`. Use `UPPER_SNAKE_CASE` for environment variables and shared module constants where appropriate.
- Use plural resource names and kebab-case path segments for API routes. Encode important units in identifiers or schemas, such as `annual_return_bps`.

## 6. API and database conventions

- Define typed request, response, and error schemas. Use a versioned API prefix when introducing public endpoints. Document validation limits, units, status codes, and compatibility expectations. Keep error details safe to share.
- Enforce authorization and resource ownership server-side. Return only fields required by the contract.
- Use SQLAlchemy parameters for queries and explicit transaction boundaries for related writes. Use database constraints to enforce integrity. Store timestamps in UTC and use explicit units for currency and rates.
- Version schema changes with migrations. Verify migration behavior and document rollback or recovery before release. Review compatibility before changing persisted data or public contracts.

## 7. Testing requirements

- Add tests for every new functionality and bug fix. A regression test must exercise the failure that motivated the fix. Never weaken, disable, or rewrite assertions merely to make tests pass.
- Test Python financial calculations directly with Pytest, using independently derived expected values and deterministic fixtures. Cover representative scenarios, invalid inputs, boundary cases, and rounding. Use fixed seeds for stochastic scenarios and explicit tolerances for approximate results.
- Use Vitest for client logic and component behavior. Use Playwright for critical user flows. Cover API validation, authorization, and persistence with integration tests where those behaviors change.
- Use synthetic test data and mock external AI calls in automated tests. Run relevant checks and report exactly what passed, failed, or could not run.

## 8. Git and release conventions

- Keep `main` stable. When creating a branch, use a focused name such as `codex/retirement-engine-tests` unless the solo developer requests a different convention.
- Keep commits focused. Use an imperative subject and a Conventional Commits prefix such as `feat:`, `fix:`, `docs:`, or `test:`. Inspect the diff and check for unintended files before committing.
- Obtain explicit approval before destructive operations, production deployments, or any remote push. Preserve existing user changes and avoid history rewrites.

## 9. Security and privacy

- Never expose API keys, credentials, or personal financial information in source, tests, prompts, logs, telemetry, screenshots, or evidence. Keep secrets in local environment configuration or approved secret storage. Use placeholders in `.env.example`.
- Validate external inputs and enforce least privilege. Keep the OpenAI key server-side. Apply appropriate authorization, rate limits, timeouts, and safe error handling at exposed boundaries.
- Minimize data collection and retention. Use synthetic data in examples and tests. Review telemetry and AI payloads for sensitive fields before enabling an integration.

## 10. Documentation requirements

Maintain the README with verified setup, configuration, and run instructions as components become available. Update affected API contracts, methodology, database, and operational documentation alongside changes. Record material decisions and their rationale in `docs/` after the solo developer approves them. Label proposed behavior and known limitations explicitly.

## 11. Definition of Done

- The change meets the agreed scope and acceptance criteria and preserves affected existing behavior.
- Relevant tests and checks have run. Record failures or unavailable checks and their impact.
- Financial changes include documented assumptions and independently tested Python calculations. AI explanations use verified results.
- Affected contracts, docs, and configuration examples are current. The diff has been reviewed for unintended changes, secrets, and personal data.
- Evidence is recorded for meaningful milestones. Required approvals are obtained before restricted actions.

## 12. Codex evidence

Record meaningful milestones in dated entries under `codex-evidence/`. Include the lifecycle stage, task or sanitized prompt, actual model and reasoning effort when verified, changes made, checks run and their actual outcomes, and remaining blockers or decisions. Link to files or commits when available. Mark model settings as unverified when the active selection cannot be confirmed.

Never fabricate test results, logs, model usage, or completed work. Mark skipped and blocked checks explicitly. Redact secrets and personal information from text, logs, and screenshots before saving or sharing evidence.

## Phase 0 continuity

- Keep changes scoped to the active lifecycle stage. Phase 0 covers repository setup, development standards, and evidence collection.
- Use Python 3.12 and Node.js 22. Keep API contracts typed and validate inputs at system boundaries.
- Document financial assumptions, units, rounding, and calculation examples before implementing the financial engine. Use deterministic fixtures for simulation tests and cover boundary cases.
- Keep credentials and personal financial data out of source control, logs, tests, and challenge evidence. Use placeholders in environment examples.
- Verify changes with the relevant checks and record any checks that could not run. Obtain approval before pushing to GitHub.
