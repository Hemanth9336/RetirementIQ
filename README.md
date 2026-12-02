# RetirementIQ

RetirementIQ is a guest-first retirement planner for working professionals in India. It estimates whether today's savings and planned contributions could cover future expenses, then compares the baseline with one change in retirement age, contribution or inflation.

## What you can do

- Calculate an illustrative retirement corpus, future expenses, funding ratio and shortfall in INR.
- Compare one scenario at a time without an account. Inputs and results stay in temporary browser state.
- Request annual nominal wealth projections through the API. The current frontend displays the baseline and comparison metrics.

See the [user guide](docs/user-guide.md) and [financial methodology guide](docs/financial-methodology-guide.md).

## Screenshots

Screenshots use fictional data. [Hosted desktop](docs/screenshots/hosted/desktop.png) · [Hosted mobile](docs/screenshots/hosted/mobile.png).

![Guest retirement projection using the fictional FIN-001 profile](docs/screenshots/guest-projection.png)

[View the fictional retirement-age comparison](docs/screenshots/guest-comparison.png).

## Architecture

React, strict TypeScript, Tailwind CSS and Recharts make up the Vite frontend. FastAPI and Pydantic validate inputs before calling an independent Python Decimal engine. The frontend lives in frontend/, the API in backend/, tests and fixtures in tests/ and frontend/, and delivery configuration in render.yaml, Dockerfile and .github/workflows/. See the [technical reference](docs/technical-reference.md) for diagrams and contracts.

## Run locally on Windows

Use Python 3.12, Node.js 22 with npm, and Git. Docker is optional for the container setup. In the repository root:

```powershell
py -3.12 -m venv .venv
& .venv/Scripts/python.exe -m pip install -r backend/requirements-dev.txt
& .venv/Scripts/python.exe -m uvicorn backend.main:app --no-access-log
```

In a second terminal:

```powershell
cd frontend
npm ci
npm run dev
```

Open the URL printed by Vite. The local Vite proxy forwards requests to the API at localhost:8000. API documentation is at /docs on the backend. No environment file is required. The [configuration reference](docs/technical-reference.md#configuration) explains API origins and optional settings.

To run the verified Docker API instead of the native API:

```powershell
docker build -t retirementiq:local .
docker run --rm -e PORT=8000 -p 127.0.0.1:8000:8000 retirementiq:local
```

To start both services together, use the [portable Docker release](docs/portable-docker-release.md).

## Run tests

From the repository root run `& .venv/Scripts/python.exe -m pytest`. In frontend/ run `npm test` and `npm run build`. With the API running and the frontend built, run `npx playwright install chromium` and `npm run test:e2e` in frontend/. The [verified workflow](https://github.com/Hemanth9336/RetirementIQ/actions/runs/46686028272) passed 101 Pytest, 2 Vitest and 6 Chromium tests. Docker smoke was verified locally.

## Method and privacy

The deterministic model compounds eligible savings and new month-end contributions, adjusts expenses for inflation, and uses 25 times annual retirement expenses as a simplified target. Returns and inflation are fixed assumptions. Estimates are educational and the app does not execute investments. Taxes, fees, pensions, market volatility and post-retirement drawdown are outside the model.

The API sends no-store headers and uses payload-free request logs. Guest financial information is not persisted by the application. The hosted application log sample exposed request metadata only. Provider retention follows Render settings and policies.

## Hosting and scope

**Hosted educational preview.** [Open RetirementIQ](https://retirementiq-web.onrender.com). The [API](https://retirementiq-api.onrender.com/health/ready) runs on Render Free Docker and the frontend uses Render Static Site. Render showed $0.00 in charges with no payment card after deployment. The free API can take about a minute to wake after inactivity. Independent financial review remains pending. See the [hosted verification](codex-evidence/07-ship/RIQ-E0027-hosted-preview.md). See the [deployment runbook](docs/release-deployment-runbook.md).

Accounts, private profiles, persistent scenarios, PostgreSQL, Azure deployment, AI, PDFs and retirement-income estimates are deferred. Annual charts, isolated component coverage and dedicated lint tooling remain future work.

## Evidence and license

[Codex Evidence Pack](codex-evidence/README.md) · [MIT License](LICENSE) · [Third-party terms](docs/reviews/publication-license-review.md)

## Educational preview policy

RetirementIQ v1.0.0-rc.1 is an educational portfolio preview. Verify assumptions and results independently before making financial decisions. Independent human financial review remains pending. See the [release policy](docs/adr/0006-educational-preview-release.md) for intended use and release gates.

The [v1.0.0-rc.1 educational prerelease](https://github.com/Hemanth9336/RetirementIQ/releases/tag/v1.0.0-rc.1) includes a verified portable package. See the [local runtime evidence](codex-evidence/07-ship/RIQ-E0026-local-runtime-verification.md) for browser verification. The hosted preview is live on the verified free workspace.

## Project handbook and interview preparation

- [Complete project guide](docs/RETIREMENTIQ-COMPLETE-PROJECT-GUIDE.md) and [architecture and engineering handbook](docs/project-handbook/README.md)
- [Challenges and solutions](docs/project-handbook/09-challenges-and-solutions.md)
- [Project interview explanations](docs/project-handbook/16-interview-project-explanations.md) and [154 answered questions](docs/project-handbook/17-interview-question-bank.md)
- [Seven-day mastery plan](docs/project-handbook/20-seven-day-mastery-plan.md) and [quick revision sheet](docs/project-handbook/21-quick-revision-cheat-sheet.md)
- [Troubleshooting playbook](docs/project-handbook/19-troubleshooting-playbook.md)
