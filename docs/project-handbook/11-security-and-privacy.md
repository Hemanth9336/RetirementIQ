# Security and privacy model

The assets are financial inputs, calculation integrity, resource availability and public repository history. Browser inputs are untrusted and the published API is public. The app uses HTTPS and exact-origin CORS for compliant browser callers. CORS does not authenticate or stop a direct HTTP client.

- Guard only the relevant POST paths, require JSON, reject bodies over 8 KiB and apply a global per-process sliding request window. The mechanism is bounded and resets on restart or instance change.
- Reject unknown inputs and invalid types and ranges before expensive operations. Never return raw exception text or submitted values in a validation response.
- Attach a generated correlation UUID and `Cache-Control: no-store`. Application logs contain request ID, status and timing. Docker disables Uvicorn access logs. An authenticated provider dashboard sample showed no tested markers.
- Keep guest state transient. Synthetic hosted checks observed empty browser storage and cleared results after reload. No database, customer profiles, accounts or payment information are part of the service.
- Review old Git blobs before publication. Keep license and lockfiles reviewed and run Python and npm dependency audits.
- Use owner-approved educational text and communicate the heuristic, exclusions and unsettled human sign-off openly.

An 8 KiB body limit is a resource guard, not a distributed denial-of-service control. Independent human sign-off and commercial compliance assessment remain pending. Provider metrics and retention should be evaluated before collecting any sensitive account data. A future persistence feature also needs authorization, ownership checks and deletion.

[Threat model](../threat-model.md) · [Security review](../reviews/security-and-code-review.md) · [Middleware](../../backend/middleware.py)
