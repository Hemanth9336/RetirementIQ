# RIQ-E0018 Test-stage coverage and concurrency

- **Stage and date** Test, 2026-12-01 IST. Requested models GPT-6.2-Astra High and GPT-6.2-Sol Medium by task. Actual settings unverified.
- **Task** Assess prompts 26–30 against verified candidate tests and add independent concurrent guest API coverage. Application scope remained frozen.
- **Commands** Executed the complete Pytest suite under Python 3.12 with uv and isolated coverage dependencies using coverage run --branch --source=backend -m pytest -q, followed by coverage report -m.
- **Result** 101 passed, one pre-existing warning, 94% combined backend coverage, 89% for backend/finance.py. The new six-request concurrency case checks separate correlation IDs, no-store and independent closed-form results.
- **Prior hosted verification** Application and documentation commits each passed 108 tests. The new local test is not included in those counts.
- **Files** Independent API tests, Test report, requirements traceability, release checklist and this evidence record.
- **Status** Ready for technical Review, RELEASE BLOCKED. No commit or push. See the [Test report](../../docs/test-report.md) for unexecuted and deferred checks.
- **Review rerun** Shared one ASGI event loop across the six barrier-synchronized requests. Rerun passed 101 tests in 5.72 seconds with unchanged 94% backend and 89% finance-module coverage.
