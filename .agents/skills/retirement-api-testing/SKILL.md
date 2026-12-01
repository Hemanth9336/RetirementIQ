---
name: retirement-api-testing
description: Verify stateless RetirementIQ API contracts and request isolation after backend changes.
---

# retirement-api-testing

Read docs/api-specification.md and docs/openapi.json. Run python -m pytest tests/test_api_foundation.py tests/test_financial_schemas.py tests/test_independent_review.py -q. Use synthetic payloads to check error envelopes, CORS, no-store, correlation, body limits and comparison isolation. Report actual cases and failures without logging financial inputs.

Record the actual commands, results, candidate SHA and limitations in the relevant Codex Evidence Pack record. Use verified model and reasoning settings only.
