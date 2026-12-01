# ADR 0005 Zero-cost guest-first delivery

**Decision.** The project owner explicitly reaffirmed the INR 0 mandate on 2026-12-01 IST. Use Render Free Static Site and Render Free Web Service, provider HTTPS subdomains, Docker locally and GitHub Actions within free allowances. The React SPA calls a stateless FastAPI API with exact CORS origins. The deterministic financial engine stays independent of hosting, HTTP and storage.

**Rationale.** Guest profiles and comparisons work without registration or persistent storage. This limits operational dependencies and meets the approved costs. Azure and Application Insights are outside P0. PostgreSQL, SQLAlchemy, Alembic, identity, persistent scenarios and OpenAI are deferred with their existing designs retained.

**Consequences.** Validate free-tier sleep, quotas and log handling during Ship. Keep the local Build gate independent of external account access. Stop deployment if a payment method, billing or a converting paid trial is required. See the [deployment strategy](../deployment-strategy.md) and [approval record](../../codex-evidence/decision-log.md).
