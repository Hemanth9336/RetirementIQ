# Proposed Git commits

Approval requested. Nothing is staged or committed. Review existing tracked changes before staging any of these files. Stage only the paths listed for the approved commit. Phase 0 history stays intact. Do not push without separate authorization.

## 1. docs: finalize guest-first design and zero-cost deployment strategy

- `AGENTS.md`
- `codex-evidence/01-understand/.gitkeep`
- `codex-evidence/01-understand/RIQ-E0001-problem-analysis.md`
- `codex-evidence/01-understand/RIQ-E0002-financial-methodology.md`
- `codex-evidence/01-workspace-migration-verification.md`
- `codex-evidence/02-plan/.gitkeep`
- `codex-evidence/03-design/.gitkeep`
- `codex-evidence/03-design/RIQ-E0003-system-architecture.md`
- `codex-evidence/03-design/RIQ-E0004-guest-first-closure.md`
- `codex-evidence/04-build/.gitkeep`
- `codex-evidence/05-test/.gitkeep`
- `codex-evidence/06-review/.gitkeep`
- `codex-evidence/07-deploy/.gitkeep`
- `codex-evidence/08-automate/.gitkeep`
- `codex-evidence/README.md`
- `codex-evidence/decision-log.md`
- `codex-evidence/evaluation-mapping.md`
- `codex-evidence/evidence-template.md`
- `docs/PRD.md`
- `docs/adr/0001-modular-monolith.md`
- `docs/adr/0002-pure-financial-engine.md`
- `docs/adr/0003-private-data-and-identity.md`
- `docs/adr/0004-azure-and-optional-ai.md`
- `docs/adr/README.md`
- `docs/api-specification.md`
- `docs/backlog.md`
- `docs/codex-prompt-playbook-v3.1.md`
- `docs/database-design.md`
- `docs/deployment-strategy.md`
- `docs/design-review.md`
- `docs/financial-calculation-specification.md`
- `docs/milestones.md`
- `docs/openapi.json`
- `docs/problem-analysis.md`
- `docs/project-roadmap.md`
- `docs/requirements-traceability.md`
- `docs/risk-register.md`
- `docs/system-architecture.md`
- `docs/test-cases.md`
- `docs/test-strategy.md`
- `docs/threat-model.md`
- `docs/ui-ux-design.md`
- `docs/user-personas.md`
- `docs/wireframes/assistant.html`
- `docs/wireframes/authentication.html`
- `docs/wireframes/comparison.html`
- `docs/wireframes/dashboard.html`
- `docs/wireframes/landing.html`
- `docs/wireframes/profile.html`
- `docs/wireframes/projection.html`
- `docs/wireframes/report.html`
- `docs/wireframes/saved.html`
- `docs/wireframes/settings.html`
- `docs/wireframes/styles.css`

## 2. feat: implement guest retirement projections and scenario comparison

- `.dockerignore`
- `Dockerfile`
- `README.md`
- `backend/__init__.py`
- `backend/finance.py`
- `backend/main.py`
- `backend/requirements.txt`
- `compose.yaml`
- `frontend/index.html`
- `frontend/package-lock.json`
- `frontend/package.json`
- `frontend/src/finance.ts`
- `frontend/src/main.tsx`
- `frontend/src/styles.css`
- `frontend/tsconfig.json`
- `frontend/vite.config.ts`

## 3. test: verify financial contracts and responsive guest journeys

- `backend/requirements-dev.txt`
- `frontend/e2e/guest.spec.ts`
- `frontend/e2e/review.spec.ts`
- `frontend/playwright.config.ts`
- `frontend/src/finance.test.ts`
- `tests/fixtures/financial-calculation-reference.json`
- `tests/test_finance.py`
- `tests/test_independent_review.py`

## 4. docs: record test and review outcomes and release gates

- `codex-evidence/04-build/RIQ-E0005-guest-first-local-build.md`
- `codex-evidence/05-test/RIQ-E0006-test.md`
- `codex-evidence/06-review/RIQ-E0007-review.md`
- `codex-evidence/model-usage-log.csv`
- `codex-evidence/prompt-index.md`
- `docs/build-readiness.md`
- `docs/release-checklist.md`
- `docs/reviews/financial-validation.md`
- `docs/reviews/github-actions-readiness.md`
- `docs/reviews/proposed-commits.md`
- `docs/reviews/security-and-code-review.md`
- `docs/reviews/test-execution.md`
- `docs/reviews/zero-cost-deployment-readiness.md`

## 5. ci: prepare free-tier checks and Render configuration

- `.github/workflows/guest-p0.yml`
- `render.yaml`
