# RetirementIQ

RetirementIQ is a retirement planning and financial simulation project for the GeeksforGeeks × OpenAI Build with Codex solo challenge.

## Planned stack

| Area | Technologies |
| --- | --- |
| Frontend | React, TypeScript, Tailwind CSS, Recharts |
| Backend | Python 3.12, FastAPI, Pydantic |
| Database | PostgreSQL, SQLAlchemy |
| Testing | Pytest, Vitest, Playwright |
| Optional AI assistant | OpenAI API |
| Infrastructure | Docker, GitHub Actions, Render Static Site and Free Web Service |
| Monitoring | Sanitized hosting logs and health checks |

## Project layout

| Directory | Purpose |
| --- | --- |
| `frontend/` | Web application |
| `backend/` | API and simulation engine |
| `tests/` | Cross-component and end-to-end testing |
| `docs/` | Requirements, financial methodology, and design decisions |
| `infra/` | Container and cloud configuration |
| `codex-evidence/` | Sanitized challenge evidence |
| `.github/workflows/` | Continuous integration and deployment workflows |

Guest-first P0 provides a deterministic calculator and one-change comparison. The optional account, database and AI capabilities are deferred.

## Local development

From the repository root, use Python 3.12 and Node.js 22. Start the API, then run the frontend in a second terminal. No environment file is required for local use.

```powershell
py -3.12 -m venv .venv
& .venv/Scripts/python.exe -m pip install -r backend/requirements-dev.txt
& .venv/Scripts/python.exe -m uvicorn backend.main:app --no-access-log
```

```powershell
cd frontend
npm ci
npm run dev
```

Open the Vite URL printed in your terminal. Run Python tests with `& .venv/Scripts/python.exe -m pytest` at the root, and `npm test` and `npm run build` in frontend. With the API running and the frontend production build completed, install Chromium using `npx playwright install chromium` and run `npm run test:e2e` in frontend. For the container API use `docker compose up --build`.

The [zero-cost deployment strategy](docs/deployment-strategy.md) describes Render configuration and the external approval gate.

## License

Original RetirementIQ code is available under the [MIT License](LICENSE). Dependencies retain their [upstream terms](docs/reviews/publication-license-review.md).

## Guest-first P0 release scope

The local tools and zero-cost hosting decisions are recorded in the [Build readiness report](docs/build-readiness.md) and [deployment strategy](docs/deployment-strategy.md). The API supports an optional annual projection and annual comparison mode. The current frontend uses the existing default responses. Authentication, persistent scenarios, post-retirement drawdown and estimated retirement income remain deferred.
