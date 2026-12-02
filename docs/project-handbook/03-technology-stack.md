# Technology stack

Read versions from [Python pins](../../backend/requirements.txt) and [frontend manifest](../../frontend/package.json). The deployed frontend builds with Node 22 and the backend runs Python 3.12.

| Technology | Role, mechanism and trade-off | Source |
| --- | --- | --- |
| Python and Decimal | Python expresses domain rules directly. Base-10 arbitrary precision with local context supports paise and reproducibility. It costs more CPU than binary float. Integer paise helps storage but fractional compounding still needs a numerical policy. | [Engine](../../backend/finance.py) |
| FastAPI, Starlette and ASGI | FastAPI builds route and schema contracts over Starlette. ASGI hands each request scope and message streams to the app. Flask is simpler for a small synchronous app. Django's integrated ORM and admin bring more surface than guest P0 needs. | [App](../../backend/main.py) |
| Uvicorn | ASGI server translates network HTTP into ASGI. In Docker it binds all interfaces inside the container. An alternative production server must preserve readiness, logs and timeouts. | [Dockerfile](../../Dockerfile) |
| Pydantic | Boundary models validate rates, units, lengths and a discriminated change. Domain validation still protects non-HTTP callers. | [Schemas](../../backend/api.py) |
| REST, HTTP, JSON and OpenAPI | Methods and status communicate outcomes. JSON strings preserve exact amounts. OpenAPI describes the models and Swagger lets a reviewer try synthetic inputs. | [API contract](../api-specification.md) |
| React and TypeScript | React renders from ephemeral state. TS guards client code at compile time. Native HTML labels, CSS media queries and browser JavaScript provide behavior, layout and accessibility. Runtime data still crosses HTTP. Angular's fuller conventions are useful for larger teams. | [UI](../../frontend/src/main.tsx) |
| Tailwind CSS and Recharts | Utility styles define spacing and responsive layout. Recharts renders SVG within measured space. Text metrics remain available independently of the chart. Plain CSS and hand-built charts offer finer control at a maintenance cost. | [Styles](../../frontend/src/styles.css), [UI](../../frontend/src/main.tsx) |
| Vite, Node, npm | Node runs tooling and npm installs the lock. Vite serves development and bundles static output. Browser code runs without a Node production server. | [Manifest](../../frontend/package.json) |
| Nginx, Docker and Compose | Nginx serves the local container frontend and proxies API paths. Linux containers isolate runtime dependencies. Compose assembles two services. WSL2 can underpin Docker Desktop on Windows; it is a local environment option, not a hosted dependency. | [Local release](../portable-docker-release.md) |
| Pytest, fixtures, Vitest, Playwright and Chromium | Independently derived data checks arithmetic. Test clients check HTTP. Vitest checks frontend helpers. Chromium tests real layout and behavior. A numerical coverage percentage is unverified. | [Tests](../../tests), [browser suite](../../frontend/e2e) |
| Ruff, TypeScript compiler, pip-audit and npm audit | Catch selected Python correctness defects, type mismatches and known package advisories. These tools address distinct failure classes and do not prove general security. | [Workflow](../../.github/workflows/guest-p0.yml) |
| Git, GitHub, CLI and Actions | Git records changes. GitHub publishes scrubbed code; gh verifies releases and runs. Actions uses hosted Linux jobs with read-only workflow contents permission. | [CI](14-git-and-cicd.md) |
| Render, HTTPS and environment variables | Static CDN and free Docker runtime deliver public TLS URLs. Public build configuration sets API origin; backend validates the exact allowed origin on startup. Free limits trade always-on behavior for cost. | [Blueprint](../../render.yaml) |
| Codex, AGENTS.md and Skills | Codex helped engineering tasks. Repo instructions and reusable workflows guide changes, with tests and human gates as evidence. Runtime includes no API calls to an LLM. | [Instructions](../../AGENTS.md), [capability record](../../codex-evidence/capabilities) |

PostgreSQL, SQLAlchemy, Alembic and Azure were earlier design options. Accounts, runtime AI, agent workflows, RAG and managed data services are outside the deployed scope. Try questions 17–42 and 79–108 in the [bank](17-interview-question-bank.md).
