# Testing strategy and quality

The expected cost of financial mistakes is high, so independent numerical tests anchor the suite. The tests use synthetic inputs throughout.

| Layer | Contract and typical failure | Evidence |
| --- | --- | --- |
| Pure engine | Formula, zero returns, rounded versus true zero target, negative rates, annual final value and boundary behavior. Independent closed form verifies recurrence behavior. | [Engine tests](../../tests/test_finance_engine.py), [fixtures](../../tests/fixtures/financial-calculation-reference.json) |
| Schema | Bad ages, unexpected keys, amount and rate precision, invalid variant and value bounds. | [Schema tests](../../tests/test_financial_schemas.py) |
| HTTP and privacy | Health, structured errors, headers, request size and simultaneous guest results. | [Foundation](../../tests/test_api_foundation.py), [review cases](../../tests/test_independent_review.py) |
| Frontend unit | Money and assumption helper behavior. | [Vitest](../../frontend/src/finance.test.ts) |
| Browser | Chromium guest path, invalid input, response rendering and responsive width. | [E2E](../../frontend/e2e) |
| Release | Compose in CI checks readiness, API proxy, FIN-001, annual result, comparison and no-store. Hosted smoke adds real CORS, CDN and account settings. | [Compose smoke](../../scripts/compose_smoke.py), [hosted evidence](../../codex-evidence/07-ship/RIQ-E0027-hosted-preview.md) |

CI confirmed 101 Pytest, two Vitest and six Chromium cases, plus production build, audits and packaged Compose. A green test suite is bounded evidence. Formal accessibility assessment, sustained load and a broad coverage percentage remain unverified.

Run `python -m pytest` in an environment with dev dependencies installed, `npm --prefix frontend test`, and `npm --prefix frontend run build`. Browser tests need the project’s Playwright prerequisites and a running API. See [test report](../test-report.md) and [traceability](../requirements-traceability.md).
