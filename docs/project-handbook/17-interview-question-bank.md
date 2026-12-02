# Interview question bank

154 project-grounded questions. Start with the short response, then use the technical detail, repository reference and follow-up to expand.

## Product and scope

### 1. Who is the intended guest?

**Evaluates** product and scope judgment. **Short answer** Working professionals in India who want to compare illustrative plans.

INR labels and inflation connect present-day budgets to future needs. [Evidence and source](01-project-overview.md)

**Follow-up** How would you validate demand? **Avoid** Confusing assumptions with research.

### 2. What job does a guest complete?

**Evaluates** product and scope judgment. **Short answer** Compare the effect of changing one assumption on retirement funding.

Age 60 and age 61 use the same saved baseline but different horizons. [Evidence and source](01-project-overview.md)

**Follow-up** What would signal completion? **Avoid** Confusing assumptions with research.

### 3. Why choose a 25× target?

**Evaluates** product and scope judgment. **Short answer** It is a simple planning heuristic for comparing estimated savings with spending.

It uses inflation-adjusted annual expenses and excludes drawdown dynamics. [Evidence and source](01-project-overview.md)

**Follow-up** How would you add a separate drawdown model? **Avoid** Confusing assumptions with research.

### 4. What does the funding ratio convey?

**Evaluates** product and scope judgment. **Short answer** Projected corpus as a percentage of the heuristic target.

77.43% describes a ratio of values and is no probability of success. [Evidence and source](01-project-overview.md)

**Follow-up** How would you communicate uncertainty? **Avoid** Confusing assumptions with research.

### 5. Why avoid accounts in P0?

**Evaluates** product and scope judgment. **Short answer** Guest access reduces friction and removes account and data-retention work.

The UI sends the full profile per calculation and loses it on reload. [Evidence and source](01-project-overview.md)

**Follow-up** When would saved plans justify identity? **Avoid** Confusing assumptions with research.

### 6. What is the strongest product limitation?

**Evaluates** product and scope judgment. **Short answer** The model is educational and omits significant real-world uncertainties.

Fees, taxes, pensions and drawdown are excluded; return and inflation are constant. [Evidence and source](01-project-overview.md)

**Follow-up** Which omission matters most to your stakeholder? **Avoid** Confusing assumptions with research.

### 7. How would you measure usability?

**Evaluates** product and scope judgment. **Short answer** Observe completion, correction and comparison comprehension with fictional tasks.

Measure time to first result and ask guests to explain future versus current rupees. [Evidence and source](01-project-overview.md)

**Follow-up** How would you avoid collecting their actual budget? **Avoid** Confusing assumptions with research.

## Python

### 8. Why use a frozen dataclass?

**Evaluates** python judgment. **Short answer** It prevents reassignment of fields on domain input instances.

An age variant uses dataclasses.replace so the baseline stays unchanged. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** Would this freeze a nested list? **Avoid** Relying on annotations as runtime checks.

### 9. Why use a local Decimal context?

**Evaluates** python judgment. **Short answer** It controls precision and rounding within the calculation.

A 65-digit context avoids inheriting the caller's default precision. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** What happens after leaving the context? **Avoid** Relying on annotations as runtime checks.

### 10. How is the variant copied?

**Evaluates** python judgment. **Short answer** Use dataclasses.replace on the immutable profile.

Validation runs on the new instance, which can reject an invalid retirement age. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** How would adding a shared mutable field change this? **Avoid** Relying on annotations as runtime checks.

### 11. Which Python types preserve money?

**Evaluates** python judgment. **Short answer** Use Decimal during calculation and numeric strings at the JSON boundary.

FIN-001 cents are retained without a client float deciding authoritative output. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** When could integer minor units be sufficient? **Avoid** Relying on annotations as runtime checks.

### 12. Why distinguish bool from int for ages?

**Evaluates** python judgment. **Short answer** In Python, bool is a subclass of int.

The domain checks exact integer type so True cannot become age one. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** What does strict Pydantic mode add? **Avoid** Relying on annotations as runtime checks.

### 13. What makes a function deterministic here?

**Evaluates** python judgment. **Short answer** Same validated inputs and methodology version produce the same numerical outputs.

There is no database, clock, network call or random number in the engine. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** Is the HTTP request ID deterministic? **Avoid** Relying on annotations as runtime checks.

### 14. What is the role of a type hint?

**Evaluates** python judgment. **Short answer** It describes expected values for maintainers and static tools.

The Inputs constructor still validates values because hints do not enforce themselves at runtime. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** Why validate in both HTTP and domain layers? **Avoid** Relying on annotations as runtime checks.

## FastAPI and ASGI

### 15. How does a request reach a calculation?

**Evaluates** fastapi and asgi judgment. **Short answer** Uvicorn converts HTTP to ASGI; Starlette and FastAPI route and validate it.

run_projection maps a validated payload to Inputs, calls project and serializes a typed result. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** Where would a request ID be added? **Avoid** Confusing async and parallel compute.

### 16. Why FastAPI instead of Flask?

**Evaluates** fastapi and asgi judgment. **Short answer** FastAPI supplies typed validation and generated OpenAPI with little glue.

The engine would remain reusable with Flask; API boundary plumbing would change. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** When would Django be a better fit? **Avoid** Confusing async and parallel compute.

### 17. Why use regular def handlers?

**Evaluates** fastapi and asgi judgment. **Short answer** The projection is local synchronous computation and no external I/O must be awaited.

FastAPI dispatches sync route work through a worker thread mechanism. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** What performance limits remain? **Avoid** Confusing async and parallel compute.

### 18. Does async speed up Decimal computation?

**Evaluates** fastapi and asgi judgment. **Short answer** Async improves scheduling for waiting work, with no automatic CPU parallelism.

Benchmark before changing thread or process counts for the small bounded recurrence. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** What would you measure before adding workers? **Avoid** Confusing async and parallel compute.

### 19. Why an application factory?

**Evaluates** fastapi and asgi judgment. **Short answer** The factory assembles middleware and accepts validated settings for test isolation.

create_app can be supplied test settings without requiring Render environment state. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** What belongs at import versus startup? **Avoid** Confusing async and parallel compute.

### 20. What is an ASGI scope?

**Evaluates** fastapi and asgi judgment. **Short answer** It holds metadata for a connection or request; receive and send exchange ASGI messages.

RequestContext intercepts the response-start message to attach headers. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** How is streaming different from buffering? **Avoid** Confusing async and parallel compute.

### 21. How do health endpoints differ?

**Evaluates** fastapi and asgi judgment. **Short answer** Liveness reports a responding process; readiness is the configured traffic gate.

The current app has no external database, so readiness has no dependency network check. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** How would this change after adding persistence? **Avoid** Confusing async and parallel compute.

## Pydantic and validation

### 22. How do you model scenario changes?

**Evaluates** pydantic and validation judgment. **Short answer** Use a discriminated union keyed by the changed field.

An age variant carries an integer while contribution and inflation carry validated strings. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** How would you add a new field compatibly? **Avoid** Trusting the client to validate.

### 23. Why forbid extra fields?

**Evaluates** pydantic and validation judgment. **Short answer** Catch unsupported inputs and accidental contract drift.

A life expectancy value cannot silently affect this accumulation-only model. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** When might accepting extra fields be useful? **Avoid** Trusting the client to validate.

### 24. Why require bounded rate precision?

**Evaluates** pydantic and validation judgment. **Short answer** Keep computations and wire interpretation predictable.

The engine accepts up to six fractional places for investment return and inflation. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** How do you communicate percentage versus fraction? **Avoid** Trusting the client to validate.

### 25. What validates age order?

**Evaluates** pydantic and validation judgment. **Short answer** A model/domain check links the two integer fields.

Age 25 with current age 26 yields 422 with AGE_ORDER. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** Why does checking each age range alone fail? **Avoid** Trusting the client to validate.

### 26. How are malformed JSON and invalid fields different?

**Evaluates** pydantic and validation judgment. **Short answer** A malformed body cannot be parsed; semantically invalid values can be mapped to fields.

RequestGuard and API error handlers expose different safe machine codes. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** What status codes would a frontend distinguish? **Avoid** Trusting the client to validate.

### 27. Why validate outside HTTP as well?

**Evaluates** pydantic and validation judgment. **Short answer** The financial module may be called by unit tests, scripts or future interfaces.

Frozen Inputs enforces type, range and finiteness without depending on FastAPI. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** How do you avoid drift between layers? **Avoid** Trusting the client to validate.

### 28. What is a response DTO for?

**Evaluates** pydantic and validation judgment. **Short answer** It makes planned output shape and formats explicit.

Annual results have a separate response model and keep default projection shape stable. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** How would you handle a server-side response validation error? **Avoid** Trusting the client to validate.

## REST and HTTP

### 29. Why POST for projections?

**Evaluates** rest and http judgment. **Short answer** The profile is structured input sent in the body; calculation creates no stored resource.

POST avoids placing financial values in query strings and browser history. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** Does POST alone prevent caching? **Avoid** Treating POST as sufficient privacy.

### 30. What does no-store instruct caches to do?

**Evaluates** rest and http judgment. **Short answer** Avoid storing the response for later reuse.

The middleware sets it on guest responses, including safe errors. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** How is no-cache different? **Avoid** Treating POST as sufficient privacy.

### 31. When does the app return 429?

**Evaluates** rest and http judgment. **Short answer** When recent guarded requests exceed the per-process window.

The response carries a retry hint without disclosing another request. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** Would this limit be shared by multiple workers? **Avoid** Treating POST as sufficient privacy.

### 32. Why return request IDs?

**Evaluates** rest and http judgment. **Short answer** To correlate responses with operational logs.

A different UUID is assigned to each independent request in the hosted parallel smoke. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** Would you use the request ID to authorize users? **Avoid** Treating POST as sufficient privacy.

### 33. Why opt in to annual detail?

**Evaluates** rest and http judgment. **Short answer** It adds a richer response without breaking default clients.

detail=annual returns completed nominal year-end balances. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** When would you bump an API version? **Avoid** Treating POST as sufficient privacy.

### 34. What should a 422 response contain?

**Evaluates** rest and http judgment. **Short answer** A stable error code and safe information on which fields need attention.

AGE_ORDER gives a field path and no raw profile. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** What should be recorded in a support ticket? **Avoid** Treating POST as sufficient privacy.

### 35. Why expose OpenAPI?

**Evaluates** rest and http judgment. **Short answer** It gives clients and evaluators a machine-readable contract and Swagger UI.

The public app exposes the 1.0.0 document and versioned guest routes. [Evidence and source](05-backend-deep-dive.md)

**Follow-up** Which constraints still require narrative documentation? **Avoid** Treating POST as sufficient privacy.

## Finance and precision

### 36. How do you convert annual return to monthly?

**Evaluates** finance and precision judgment. **Short answer** Take the twelfth root of one plus annual rate, then subtract one.

10% annual becomes about 0.797414% effective per month. [Evidence and source](06-financial-engine.md)

**Follow-up** Why is dividing by 12 different? **Avoid** Rounding intermediate values.

### 37. How do end-of-month contributions work?

**Evaluates** finance and precision judgment. **Short answer** Grow the existing balance before adding the new contribution.

In the first month only existing savings earns that month's return. [Evidence and source](06-financial-engine.md)

**Follow-up** What would beginning-of-month contributions change? **Avoid** Rounding intermediate values.

### 38. How is zero return handled?

**Evaluates** finance and precision judgment. **Short answer** The recurrence reduces to adding each contribution without compounding.

A one-year example with ₹1,000 monthly adds ₹12,000. [Evidence and source](06-financial-engine.md)

**Follow-up** How does the closed form behave near zero? **Avoid** Rounding intermediate values.

### 39. What happens at zero horizon?

**Evaluates** finance and precision judgment. **Short answer** The corpus equals existing savings and an annual series is empty.

Current and retirement age may be equal; there are no future month-end deposits. [Evidence and source](06-financial-engine.md)

**Follow-up** What happens to the expense target? **Avoid** Rounding intermediate values.

### 40. How are tiny positive targets handled?

**Evaluates** finance and precision judgment. **Short answer** Check raw target before rounding to paise.

Deflation and a long horizon can yield a displayed zero without a null ratio. [Evidence and source](06-financial-engine.md)

**Follow-up** What does a true zero target return? **Avoid** Rounding intermediate values.

### 41. How are mixed horizons represented?

**Evaluates** finance and precision judgment. **Short answer** Each result is nominal at its own retirement date.

The age-61 amount is compared visually with an explicit horizon warning. [Evidence and source](06-financial-engine.md)

**Follow-up** How would you add a present-value comparison? **Avoid** Rounding intermediate values.

### 42. Why round only at the output boundary?

**Evaluates** finance and precision judgment. **Short answer** Intermediate rounding accumulates drift and misstates ratios.

The 25× target uses raw annual expenses and the annual series rounds display values only. [Evidence and source](06-financial-engine.md)

**Follow-up** Why might 12× displayed monthly expenses differ by paise? **Avoid** Rounding intermediate values.

## React and TypeScript

### 43. Why React for this interface?

**Evaluates** react and typescript judgment. **Short answer** State-driven rendering fits the transition from input to projection and comparison.

Controlled inputs and returned results update dependent sections naturally. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** What changes with a framework that includes routing and forms? **Avoid** Treating the client as authoritative.

### 44. What does strict TypeScript add?

**Evaluates** react and typescript judgment. **Short answer** It catches mismatched client types during the build.

A changed assumption is one of a constrained set of keys. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** Can it prove an HTTP response has the intended shape? **Avoid** Treating the client as authoritative.

### 45. Why keep form input as strings?

**Evaluates** react and typescript judgment. **Short answer** Users must be able to type incomplete decimal values before submission.

An empty field stays editable and normalization happens on submission. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** How would you handle locale input? **Avoid** Treating the client as authoritative.

### 46. How does the baseline survive edits?

**Evaluates** react and typescript judgment. **Short answer** The app captures the submitted profile separately from the live form.

Scenario requests use the captured profile and one change. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** When is the comparison cleared? **Avoid** Treating the client as authoritative.

### 47. What does busy state do?

**Evaluates** react and typescript judgment. **Short answer** It represents an in-progress request to the user and guards duplicate UI submissions.

The client shows waiting behavior and preserves input on network errors. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** Can a direct API client bypass it? **Avoid** Treating the client as authoritative.

### 48. What happens on refresh?

**Evaluates** react and typescript judgment. **Short answer** Ephemeral app state resets.

Profiles and results are absent from browser local/session storage in the observed test. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** What if the product needed persistence? **Avoid** Treating the client as authoritative.

### 49. Where does API URL come from?

**Evaluates** react and typescript judgment. **Short answer** Vite reads the public build-time environment value.

On Render it points to the hosted API; local proxy operation can use relative paths. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** Does changing the dashboard setting update an old static bundle? **Avoid** Treating the client as authoritative.

## Frontend architecture and charts

### 50. Who computes the financial result?

**Evaluates** frontend architecture and charts judgment. **Short answer** The Python engine computes it; React renders returned values.

The bar chart visualizes corpus and target already returned by the API. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** Why keep exact text alongside SVG? **Avoid** Relying on the chart alone.

### 51. How does responsive layout work?

**Evaluates** frontend architecture and charts judgment. **Short answer** CSS changes layout for the available viewport.

Hosted checks at 1440 and 390 px observed no overflow. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** Which real device conditions are still untested? **Avoid** Relying on the chart alone.

### 52. What helps a keyboard user?

**Evaluates** frontend architecture and charts judgment. **Short answer** Labels, focus states, a skip link and textual results.

The hosted test used Tab to focus the skip link before computing. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** How would you test error announcements? **Avoid** Relying on the chart alone.

### 53. How should charts present null concepts?

**Evaluates** frontend architecture and charts judgment. **Short answer** Use text and semantics appropriate to missing or undefined values.

A true zero target yields a null ratio, which is not displayed as a probability or zero ratio. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** Which chart axiom helps avoid misleading scales? **Avoid** Relying on the chart alone.

### 54. What happens on a wake-up failure?

**Evaluates** frontend architecture and charts judgment. **Short answer** The UI reports a service error and preserves fields for retry.

The fetch timeout is 75 seconds and a failed call leaves the fictional inputs intact. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** What should trigger a retry? **Avoid** Relying on the chart alone.

### 55. Why separate display formatting from transport?

**Evaluates** frontend architecture and charts judgment. **Short answer** Human-readable INR and API decimal strings have different conventions.

The chart and labels can group Indian digits, while the API consumes simple decimal strings. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** How would you test round-tripping user input? **Avoid** Relying on the chart alone.

### 56. How would you modularize the UI as scope grows?

**Evaluates** frontend architecture and charts judgment. **Short answer** Separate features and state when they need independent tests or ownership.

Extract projection form and chart boundaries while preserving current guest flow. [Evidence and source](07-frontend-deep-dive.md)

**Follow-up** How would you prove the refactor preserved behavior? **Avoid** Relying on the chart alone.

## High-level design

### 57. Why a modular monolith for backend?

**Evaluates** high-level design judgment. **Short answer** One deployable process keeps operation manageable while modules separate responsibilities.

Transport and financial logic share a process but avoid cross-layer dependencies. [Evidence and source](04-system-architecture.md)

**Follow-up** What threshold would justify a second service? **Avoid** Claiming deferred infrastructure is deployed.

### 58. Why split frontend and backend hosting?

**Evaluates** high-level design judgment. **Short answer** Static assets benefit from CDN delivery while Python needs a compute process.

Render serves the React site globally and the API runs a bounded Docker service. [Evidence and source](04-system-architecture.md)

**Follow-up** What is the CORS trade-off? **Avoid** Claiming deferred infrastructure is deployed.

### 59. Why no PostgreSQL?

**Evaluates** high-level design judgment. **Short answer** Current requirements do not need durable guest state.

The backend can process a full profile without a user or record identifier. [Evidence and source](04-system-architecture.md)

**Follow-up** Which future feature creates a persistence need? **Avoid** Claiming deferred infrastructure is deployed.

### 60. What does stateless mean here?

**Evaluates** high-level design judgment. **Short answer** Projection correctness does not depend on prior requests or saved guest data.

Local rate counters exist without becoming part of the financial result. [Evidence and source](04-system-architecture.md)

**Follow-up** What would multiple instances change? **Avoid** Claiming deferred infrastructure is deployed.

### 61. Where are trust boundaries?

**Evaluates** high-level design judgment. **Short answer** Browser, public network, application boundary and provider control plane.

Treat JSON as untrusted and keep deployment permissions separate from public source. [Evidence and source](04-system-architecture.md)

**Follow-up** Where would an identity boundary be inserted? **Avoid** Claiming deferred infrastructure is deployed.

### 62. How is offline fallback possible?

**Evaluates** high-level design judgment. **Short answer** The portable release packages both components and runs without the cloud service.

Compose uses local Nginx to proxy to FastAPI. [Evidence and source](04-system-architecture.md)

**Follow-up** What dependencies must the evaluator already have? **Avoid** Claiming deferred infrastructure is deployed.

### 63. How would you defend ₹0 scope?

**Evaluates** high-level design judgment. **Short answer** Show the measured pricing and quote the product trade-offs explicitly.

Render no-card Hobby is suitable for a preview with idle sleep and limits. [Evidence and source](04-system-architecture.md)

**Follow-up** When could reliability justify spending? **Avoid** Claiming deferred infrastructure is deployed.

## Low-level design

### 64. What happens in project before rounding?

**Evaluates** low-level design judgment. **Short answer** Advance balance by completed months and compute expenses, target and position from raw values.

Output amounts are quantized only after raw financial relationships are computed. [Evidence and source](08-engineering-concepts.md)

**Follow-up** What is the complexity bound? **Avoid** Combining calculation and transport.

### 65. How are independent scenarios enforced?

**Evaluates** low-level design judgment. **Short answer** Use immutable inputs and run the same function separately.

Only one discriminated change passes through replace and both outputs keep their own horizons. [Evidence and source](08-engineering-concepts.md)

**Follow-up** What would you do for multiple simultaneous alternatives? **Avoid** Combining calculation and transport.

### 66. Why a ContextVar for request ID?

**Evaluates** low-level design judgment. **Short answer** It scopes correlation data to request execution context.

Middleware restores the prior value in finally, avoiding accidental cross-request IDs. [Evidence and source](08-engineering-concepts.md)

**Follow-up** What happens when offloading threads? **Avoid** Combining calculation and transport.

### 67. What is the request guard order?

**Evaluates** low-level design judgment. **Short answer** Bound process work, check media type and count body bytes before endpoint validation.

It can return 429, 400 or 413 with a safe envelope. [Evidence and source](08-engineering-concepts.md)

**Follow-up** Which path would skip guarded POST logic? **Avoid** Combining calculation and transport.

### 68. Why compute a precise position separately?

**Evaluates** low-level design judgment. **Short answer** Signed surplus or shortfall can be needed for status and reporting.

Status distinguishes surplus, shortfall, balanced to displayed paise and a true zero target. [Evidence and source](08-engineering-concepts.md)

**Follow-up** Can a positive raw difference be balanced to paise? **Avoid** Combining calculation and transport.

### 69. Why replay buffered ASGI body?

**Evaluates** low-level design judgment. **Short answer** The guard needs to inspect and bound the body before downstream parsing.

The endpoint receives a replay of the bounded bytes through the modified receive interface. [Evidence and source](08-engineering-concepts.md)

**Follow-up** What would change for a streaming upload? **Avoid** Combining calculation and transport.

### 70. How should config errors be sanitized?

**Evaluates** low-level design judgment. **Short answer** Report the category or field name and suppress untrusted values.

An invalid origin produces a startup configuration error without echoing the raw input. [Evidence and source](08-engineering-concepts.md)

**Follow-up** How would you add a secret safely? **Avoid** Combining calculation and transport.

## Docker

### 71. What is the difference between image and container?

**Evaluates** docker judgment. **Short answer** An image is a packaged template and a container is a running instance.

Compose builds images then runs one API and one frontend container. [Evidence and source](12-docker-and-local-deployment.md)

**Follow-up** What survives when a free container restarts? **Avoid** Confusing network and runtime boundaries.

### 72. Why bind to 0.0.0.0 in a container?

**Evaluates** docker judgment. **Short answer** Requests from the runtime network must reach the process.

Binding only to container loopback makes host port publishing ineffective. [Evidence and source](12-docker-and-local-deployment.md)

**Follow-up** Which address should the developer use in a browser? **Avoid** Confusing network and runtime boundaries.

### 73. What is PORT for?

**Evaluates** docker judgment. **Short answer** It lets the platform and process agree on the listening port.

The Render container uses the provider port and readiness path. [Evidence and source](12-docker-and-local-deployment.md)

**Follow-up** How would a port mismatch look? **Avoid** Confusing network and runtime boundaries.

### 74. What does Compose provide?

**Evaluates** docker judgment. **Short answer** Configuration and coordination for several local containers.

The local proxy talks to FastAPI using its Compose service address. [Evidence and source](12-docker-and-local-deployment.md)

**Follow-up** Why can a browser not use a Compose hostname directly? **Avoid** Confusing network and runtime boundaries.

### 75. Why is Nginx in the local frontend image?

**Evaluates** docker judgment. **Short answer** It serves build output and proxies API traffic in a single local topology.

Render instead builds and serves static assets through its Static Site product. [Evidence and source](12-docker-and-local-deployment.md)

**Follow-up** Where would you debug a proxy outage? **Avoid** Confusing network and runtime boundaries.

### 76. How was the port conflict diagnosed?

**Evaluates** docker judgment. **Short answer** Determine the listener and verify ownership before stopping the old process.

An obsolete Uvicorn process held host 8000 while the Docker API wanted it. [Evidence and source](12-docker-and-local-deployment.md)

**Follow-up** Why preserve unrelated PostgreSQL? **Avoid** Confusing network and runtime boundaries.

### 77. How do you smoke-test a portable stack?

**Evaluates** docker judgment. **Short answer** Validate Compose, wait for services then exercise normal entry points with synthetic data.

scripts/compose_smoke.py checks frontend, health and financial behavior. [Evidence and source](12-docker-and-local-deployment.md)

**Follow-up** What does a health check alone miss? **Avoid** Confusing network and runtime boundaries.

## Git and publication

### 78. Why review the complete tracked history?

**Evaluates** git and publication judgment. **Short answer** Deleted working-tree files can remain in earlier commits.

The project stopped publication after finding machine-specific material in history. [Evidence and source](14-git-and-cicd.md)

**Follow-up** How would you separate private and public history? **Avoid** Equating a local commit with public release.

### 79. Why preserve the RC1 tag?

**Evaluates** git and publication judgment. **Short answer** A tag identifies the exact educational candidate and its checksum provenance.

Docs-only commits can advance main without changing RC1 or its release assets. [Evidence and source](14-git-and-cicd.md)

**Follow-up** What if a code defect is found? **Avoid** Equating a local commit with public release.

### 80. What distinguishes local and remote HEAD?

**Evaluates** git and publication judgment. **Short answer** HEAD is the checked-out revision; the remote ref is the published revision.

Compare git rev-parse HEAD with git ls-remote origin refs/heads/main. [Evidence and source](14-git-and-cicd.md)

**Follow-up** What if remote moved after fetch? **Avoid** Equating a local commit with public release.

### 81. Why use a targeted docs-only commit?

**Evaluates** git and publication judgment. **Short answer** It keeps audit scope small and release artifact identity clear.

The hosted evidence push changed docs and screenshots, not runtime configuration. [Evidence and source](14-git-and-cicd.md)

**Follow-up** How do you prove that from Git? **Avoid** Equating a local commit with public release.

### 82. How do you confirm release visibility?

**Evaluates** git and publication judgment. **Short answer** Check repository and release through a public view or API.

RC1 is a published prerelease with source and SHA256 manifest. [Evidence and source](14-git-and-cicd.md)

**Follow-up** What can a local tag not prove? **Avoid** Equating a local commit with public release.

### 83. What use is GitHub CLI here?

**Evaluates** git and publication judgment. **Short answer** It queries authenticated identity, checks releases and monitors Actions.

Its structured output links exact CI results to a SHA. [Evidence and source](14-git-and-cicd.md)

**Follow-up** How do you avoid exposing auth tokens? **Avoid** Equating a local commit with public release.

### 84. Why avoid force-push to public main?

**Evaluates** git and publication judgment. **Short answer** History consumers rely on existing ancestry and provenance.

Normal pushes append evidence and preserve unrelated remote work. [Evidence and source](14-git-and-cicd.md)

**Follow-up** When might history rewriting require separate approval? **Avoid** Equating a local commit with public release.

## GitHub Actions

### 85. What triggers the current workflow?

**Evaluates** github actions judgment. **Short answer** Pushes and pull requests.

The hosted evidence commit triggered verification without deploying Render. [Evidence and source](14-git-and-cicd.md)

**Follow-up** How would you add a tag release workflow safely? **Avoid** Calling an incomplete run green.

### 86. What do the two CI jobs cover?

**Evaluates** github actions judgment. **Short answer** One verifies implementation, the other audits dependencies and tests the portable stack.

The verify job ran 101 Python, two Vitest and six Chromium tests. [Evidence and source](14-git-and-cicd.md)

**Follow-up** What does the package job catch that unit tests cannot? **Avoid** Calling an incomplete run green.

### 87. Why install with npm ci?

**Evaluates** github actions judgment. **Short answer** It uses the lockfile and fails if it conflicts with the manifest.

CI produces a reproducible frontend dependency graph. [Evidence and source](14-git-and-cicd.md)

**Follow-up** When do you intentionally update the lockfile? **Avoid** Calling an incomplete run green.

### 88. Why pin Ubuntu 24.04?

**Evaluates** github actions judgment. **Short answer** Playwright and browser system libraries depended on runner compatibility.

A recorded workflow correction pinned the runner for Playwright 1.56. [Evidence and source](14-git-and-cicd.md)

**Follow-up** What remaining moving pieces can affect builds? **Avoid** Calling an incomplete run green.

### 89. Why use contents: read?

**Evaluates** github actions judgment. **Short answer** It grants only the repository read access needed by the checks.

No job needs to publish the application or edit repository state. [Evidence and source](14-git-and-cicd.md)

**Follow-up** Where would signing need more explicit permissions? **Avoid** Calling an incomplete run green.

### 90. What does a green dependency audit mean?

**Evaluates** github actions judgment. **Short answer** No known findings under the command and data available at that run.

The successful run reported no known backend vulnerabilities and zero npm findings. [Evidence and source](14-git-and-cicd.md)

**Follow-up** Can an audit replace manual review? **Avoid** Calling an incomplete run green.

### 91. How do you know hosted CI passed?

**Evaluates** github actions judgment. **Short answer** Read the completed run conclusion and successful jobs for the exact SHA.

A package job can finish while Chromium still runs. [Evidence and source](14-git-and-cicd.md)

**Follow-up** How would you recover from temporary browser install failure? **Avoid** Calling an incomplete run green.

## Render and cloud

### 92. Why use a Static Site for React?

**Evaluates** render and cloud judgment. **Short answer** The Vite output is static and needs no React server process.

Render builds frontend/dist and serves it through HTTPS. [Evidence and source](13-cloud-and-production-readiness.md)

**Follow-up** When would server-side rendering need a different service? **Avoid** Assuming free services are always warm.

### 93. Why use Docker on the backend?

**Evaluates** render and cloud judgment. **Short answer** It makes Python runtime and startup portable.

The Render Blueprint uses the root Dockerfile with the Free web plan. [Evidence and source](13-cloud-and-production-readiness.md)

**Follow-up** What service runtime alternatives exist? **Avoid** Assuming free services are always warm.

### 94. How is CORS wired across services?

**Evaluates** render and cloud judgment. **Short answer** Backend configuration allows the exact allocated frontend origin.

The guest browser uses the static bundle's API base URL and successful preflight. [Evidence and source](13-cloud-and-production-readiness.md)

**Follow-up** What if a provider adds a suffix to one slug? **Avoid** Assuming free services are always warm.

### 95. Why disable Auto-Deploy and Auto Sync?

**Evaluates** render and cloud judgment. **Short answer** Keep chosen code and resource configuration from changing on later commits.

The service settings are Off and the Blueprint sync is paused. [Evidence and source](13-cloud-and-production-readiness.md)

**Follow-up** What do the two switches protect separately? **Avoid** Assuming free services are always warm.

### 96. What does free-tier exhaustion imply?

**Evaluates** render and cloud judgment. **Short answer** The provider may suspend service or block new builds under the no-card constraints.

Use documented checks and the portable fallback instead of enabling billing. [Evidence and source](13-cloud-and-production-readiness.md)

**Follow-up** Which quotas are workspace shared? **Avoid** Assuming free services are always warm.

### 97. What does a cold start mean?

**Evaluates** render and cloud judgment. **Short answer** Free compute wakes after a period without external traffic.

A guest request can face delayed readiness and must preserve inputs on retry. [Evidence and source](13-cloud-and-production-readiness.md)

**Follow-up** How would you measure it without keep-alives? **Avoid** Assuming free services are always warm.

### 98. How would you roll back the first deployment?

**Evaluates** render and cloud judgment. **Short answer** There is no prior hosted deployment, so retain the known-good source and portable fallback.

The RC1 archive checksum was independently verified. [Evidence and source](13-cloud-and-production-readiness.md)

**Follow-up** How would this change after a second release? **Avoid** Assuming free services are always warm.

## Security and privacy

### 99. Is CORS authentication?

**Evaluates** security and privacy judgment. **Short answer** No. It constrains browser cross-origin behavior.

Direct clients still need validation and resource controls on public endpoints. [Evidence and source](11-security-and-privacy.md)

**Follow-up** Where would OAuth tokens enter? **Avoid** Treating CORS as access control.

### 100. How do you prevent payload logging?

**Evaluates** security and privacy judgment. **Short answer** Restrict log events to IDs, status and duration and disable access logging in runtime startup.

Hosted application logs were sampled for fictional markers. [Evidence and source](11-security-and-privacy.md)

**Follow-up** What remains unknown about provider retention? **Avoid** Treating CORS as access control.

### 101. Why reject large requests early?

**Evaluates** security and privacy judgment. **Short answer** Limit memory and parsing cost before financial code runs.

Guest requests exceeding 8 KiB are rejected at the guard. [Evidence and source](11-security-and-privacy.md)

**Follow-up** Is this enough to stop a distributed flood? **Avoid** Treating CORS as access control.

### 102. What does private financial data persistence mean here?

**Evaluates** security and privacy judgment. **Short answer** Inputs and results have no durable app store.

Browser state ends on reload, and logs omit request bodies. [Evidence and source](11-security-and-privacy.md)

**Follow-up** Does browser memory still temporarily hold values? **Avoid** Treating CORS as access control.

### 103. How do dependency controls help?

**Evaluates** security and privacy judgment. **Short answer** Pin versions and inspect advisory feeds before publication.

A transitive archive dependency was patched and the lockfile re-audited. [Evidence and source](11-security-and-privacy.md)

**Follow-up** How do you check exposure beyond advisories? **Avoid** Treating CORS as access control.

### 104. What makes an error response safe?

**Evaluates** security and privacy judgment. **Short answer** Stable fields, sanitized messages and generated request ID.

The backend does not echo malformed JSON or invalid input values in responses. [Evidence and source](11-security-and-privacy.md)

**Follow-up** What details should server logs contain? **Avoid** Treating CORS as access control.

### 105. What security issues arise if accounts are added?

**Evaluates** security and privacy judgment. **Short answer** Authentication, object ownership, deletion, session controls and data retention.

Saving a scenario would add a sensitive persistence boundary absent today. [Evidence and source](11-security-and-privacy.md)

**Follow-up** How would you test cross-user access defensively? **Avoid** Treating CORS as access control.

## Testing and QA

### 106. Why independent financial fixtures?

**Evaluates** testing and qa judgment. **Short answer** They detect copied errors in implementation and tests.

FIN-001 and edge cases use separately derived expected values. [Evidence and source](10-testing-strategy.md)

**Follow-up** What other independent oracle would you use? **Avoid** Calling an unexecuted check a pass.

### 107. How do you test negative returns?

**Evaluates** testing and qa judgment. **Short answer** Use bounded negative-rate cases with expected decrease or lower growth.

A valid negative annual rate still has a positive monthly growth multiplier. [Evidence and source](10-testing-strategy.md)

**Follow-up** Which rates are invalid? **Avoid** Calling an unexecuted check a pass.

### 108. Why test default and annual shape separately?

**Evaluates** testing and qa judgment. **Short answer** Opt-in detail must not disturb existing API consumers.

Check baseline keys and ensure the final annual balance equals the corpus. [Evidence and source](10-testing-strategy.md)

**Follow-up** How would you test zero-horizon series? **Avoid** Calling an unexecuted check a pass.

### 109. What distinguishes Vitest from Playwright?

**Evaluates** testing and qa judgment. **Short answer** Vitest tests small JS/TS units; Playwright drives an actual Chromium browser.

Helpers and browser form flows are covered independently. [Evidence and source](10-testing-strategy.md)

**Follow-up** What test would catch a chart width issue? **Avoid** Calling an unexecuted check a pass.

### 110. How do you test concurrency safely?

**Evaluates** testing and qa judgment. **Short answer** Send a small batch of distinct fictional profiles and assert results and IDs.

Six hosted projections alternated age 60 and 61 with their own corpora. [Evidence and source](10-testing-strategy.md)

**Follow-up** Why is this not a load benchmark? **Avoid** Calling an unexecuted check a pass.

### 111. What release gate catches install drift?

**Evaluates** testing and qa judgment. **Short answer** Lockfile installation and pinned Python dependency installation in clean CI.

Compose builds and smoke-tests an independent packaged runtime. [Evidence and source](10-testing-strategy.md)

**Follow-up** What could still differ from Render? **Avoid** Calling an unexecuted check a pass.

### 112. What remains unverified despite passing tests?

**Evaluates** testing and qa judgment. **Short answer** Sustained load, broad coverage percent, formal accessibility and human financial approval.

Tests establish bounded evidence for this preview. [Evidence and source](10-testing-strategy.md)

**Follow-up** How would you prioritize the next test? **Avoid** Calling an unexecuted check a pass.

## Performance and concurrency

### 113. What is calculation complexity?

**Evaluates** performance and concurrency judgment. **Short answer** Time grows linearly with years times 12 months; iteration count is bounded.

An optional annual series uses one entry per completed year, at most 82. [Evidence and source](08-engineering-concepts.md)

**Follow-up** How does a larger horizon change the trade-off? **Avoid** Calling smoke checks capacity measurements.

### 114. Is response latency all computation?

**Evaluates** performance and concurrency judgment. **Short answer** No. It includes network, routing and client timings.

Hosted warm samples ranged 277–836 ms while metadata reports server duration independently. [Evidence and source](08-engineering-concepts.md)

**Follow-up** What timing would you use for SLOs? **Avoid** Calling smoke checks capacity measurements.

### 115. Where is memory used?

**Evaluates** performance and concurrency judgment. **Short answer** Python runtime, app and bounded request payloads plus small result arrays.

The plan allocates 512 MB, while measured provider memory use is unavailable on Free compute. [Evidence and source](08-engineering-concepts.md)

**Follow-up** How would you benchmark memory locally? **Avoid** Calling smoke checks capacity measurements.

### 116. What is shared across requests?

**Evaluates** performance and concurrency judgment. **Short answer** Configuration and process-global rate state are shared; financial data is request-local.

The backend does not keep user profiles in module-level objects. [Evidence and source](08-engineering-concepts.md)

**Follow-up** How would process scaling affect rate budgets? **Avoid** Calling smoke checks capacity measurements.

### 117. Why avoid retries on every failure?

**Evaluates** performance and concurrency judgment. **Short answer** Retries can amplify traffic or hide deterministic validation problems.

A 422 needs input repair; waking or transport failure can support bounded retry. [Evidence and source](08-engineering-concepts.md)

**Follow-up** When would you add jitter? **Avoid** Calling smoke checks capacity measurements.

### 118. What makes a request idempotent in effect?

**Evaluates** performance and concurrency judgment. **Short answer** Repeating the same stateless calculation produces the same financial values.

Request UUID and latency change but there is no created financial record. [Evidence and source](08-engineering-concepts.md)

**Follow-up** Why is POST still appropriate? **Avoid** Calling smoke checks capacity measurements.

### 119. How would you profile before optimizing?

**Evaluates** performance and concurrency judgment. **Short answer** Separate wall latency, server elapsed time, CPU and memory with synthetic cases.

Measure warm and cold and compare bounded worst-case projections. [Evidence and source](08-engineering-concepts.md)

**Follow-up** What is the first optimization to decline without evidence? **Avoid** Calling smoke checks capacity measurements.

## Incident response

### 120. How do you debug 502 or 503?

**Evaluates** incident response judgment. **Short answer** Check status, readiness, service events, startup logs and provider quota.

A sleeping Free API differs from a container failing to bind its platform port. [Evidence and source](19-troubleshooting-playbook.md)

**Follow-up** What evidence tells these apart? **Avoid** Acting before verifying cause.

### 121. What if a browser reports CORS?

**Evaluates** incident response judgment. **Short answer** Compare origins and preflight response against the allowlist.

Confirm the static bundle targets the actual backend and the backend allows the exact frontend hostname. [Evidence and source](19-troubleshooting-playbook.md)

**Follow-up** Why avoid wildcard as a shortcut? **Avoid** Acting before verifying cause.

### 122. What do you do for a 422 spike?

**Evaluates** incident response judgment. **Short answer** Check safe field codes and recent client schema changes.

Fraction/percent mapping or age input constraints can cause legitimate validation rejection. [Evidence and source](19-troubleshooting-playbook.md)

**Follow-up** What sample can you use without storing user values? **Avoid** Acting before verifying cause.

### 123. How do you investigate a financial mismatch?

**Evaluates** incident response judgment. **Short answer** Reproduce with known fixture, compare methodology version and trace raw versus rounded values.

The age-61 result has a different valuation horizon than FIN-001. [Evidence and source](19-troubleshooting-playbook.md)

**Follow-up** What would trigger rollback? **Avoid** Acting before verifying cause.

### 124. How do you see why pages render nothing?

**Evaluates** incident response judgment. **Short answer** Check the deployment event, static asset HTTP statuses and browser console.

A bad publication path and a client runtime exception need different fixes. [Evidence and source](19-troubleshooting-playbook.md)

**Follow-up** What evidence validates the corrected site? **Avoid** Acting before verifying cause.

### 125. How would you handle failed CI Chromium install?

**Evaluates** incident response judgment. **Short answer** Read runner and dependency logs, isolate environmental errors and rerun if transient.

A prior compatibility correction used Ubuntu 24.04. [Evidence and source](19-troubleshooting-playbook.md)

**Follow-up** When is changing tests inappropriate? **Avoid** Acting before verifying cause.

### 126. How do you confirm recovery?

**Evaluates** incident response judgment. **Short answer** Repeat the exact failing path, related controls and one known-good reference.

After a deploy check HTTPS, health, FIN-001 and comparison, then billing and logs. [Evidence and source](19-troubleshooting-playbook.md)

**Follow-up** How would you document residual risk? **Avoid** Acting before verifying cause.

## Scale and system design

### 127. How would you approach 10,000 concurrent users?

**Evaluates** scale and system design judgment. **Short answer** Define arrival patterns and latency objectives, then benchmark before sizing.

Static CDN already offloads assets; scale stateless workers from measured requests per second. [Evidence and source](18-system-design-interviews.md)

**Follow-up** How would you map concurrency to throughput? **Avoid** Scaling before measuring.

### 128. When should PostgreSQL enter the design?

**Evaluates** scale and system design judgment. **Short answer** When approved features require durable profiles or scenarios.

Add user ownership, migrations, encryption and deletion before storing financial values. [Evidence and source](18-system-design-interviews.md)

**Follow-up** What is your smallest schema? **Avoid** Scaling before measuring.

### 129. How could Redis help safely?

**Evaluates** scale and system design judgment. **Short answer** Use shared quotas or caching of public model metadata with bounded TTL.

Avoid caching guest financial inputs or outputs by default. [Evidence and source](18-system-design-interviews.md)

**Follow-up** Which keys would be sensitive even if hashed? **Avoid** Scaling before measuring.

### 130. How would you generate PDFs?

**Evaluates** scale and system design judgment. **Short answer** Queue an approved session or account-bound report job with controlled artifact retention.

Deterministic result inputs and methodology version anchor the report. [Evidence and source](18-system-design-interviews.md)

**Follow-up** How would retry avoid duplicate reports? **Avoid** Scaling before measuring.

### 131. How would you migrate to Azure or AWS?

**Evaluates** scale and system design judgment. **Short answer** Reuse the container, establish secrets policy and infrastructure configuration in a separate approved plan.

Azure Container Apps or an equivalent AWS service can run the API; static hosting stays separate. [Evidence and source](18-system-design-interviews.md)

**Follow-up** What cost controls would you require? **Avoid** Scaling before measuring.

### 132. How do you add reliable monitoring?

**Evaluates** scale and system design judgment. **Short answer** Start with status, duration and request ID, then define user-facing SLOs and alerts.

A trace must never embed profile values. [Evidence and source](18-system-design-interviews.md)

**Follow-up** What alert distinguishes saturation from malformed requests? **Avoid** Scaling before measuring.

### 133. How would you design optional AI explanations?

**Evaluates** scale and system design judgment. **Short answer** Send approved, minimized verified results to a constrained explanation service.

The financial engine remains authoritative and the product works without AI. [Evidence and source](18-system-design-interviews.md)

**Follow-up** How would you prevent generated output from inventing numbers? **Avoid** Scaling before measuring.

## Codex

### 134. What did Codex contribute?

**Evaluates** codex judgment. **Short answer** Planning, implementation assistance, verification, documentation and deployment support recorded in the Evidence Pack.

Authoritative test results come from executed checks. [Evidence and source](15-codex-engineering-workflow.md)

**Follow-up** Can you substantiate a percentage of authorship? **Avoid** Claiming unverified model usage.

### 135. How did you verify generated code?

**Evaluates** codex judgment. **Short answer** Inspect diffs, use independent fixtures and execute relevant tests.

Optional annual behavior and default compatibility were validated separately. [Evidence and source](15-codex-engineering-workflow.md)

**Follow-up** What would you do if generated tests mirrored the implementation? **Avoid** Claiming unverified model usage.

### 136. Why AGENTS.md?

**Evaluates** codex judgment. **Short answer** It preserves project constraints and engineering expectations across sessions.

The repository sets deterministic arithmetic, safe logging and approval rules. [Evidence and source](15-codex-engineering-workflow.md)

**Follow-up** What takes precedence when the owner changes scope? **Avoid** Claiming unverified model usage.

### 137. What is a reusable skill?

**Evaluates** codex judgment. **Short answer** Project-specific instructions that support repeatable tasks.

The evidence records reusable workflows while omitting unverified execution claims. [Evidence and source](15-codex-engineering-workflow.md)

**Follow-up** How would you measure whether a skill helps? **Avoid** Claiming unverified model usage.

### 138. How is model selection recorded?

**Evaluates** codex judgment. **Short answer** Use actual verified selection data or mark it unverified.

A requested effort in a prompt does not show the setting used. [Evidence and source](15-codex-engineering-workflow.md)

**Follow-up** What evidence could verify it? **Avoid** Claiming unverified model usage.

### 139. What evidence should you avoid exposing?

**Evaluates** codex judgment. **Short answer** Credentials, private paths, employer material and real profiles.

Synthetic screenshots and scrubbed Git history were reviewed before publication. [Evidence and source](15-codex-engineering-workflow.md)

**Follow-up** What do you screen besides the latest tree? **Avoid** Claiming unverified model usage.

### 140. Why are Codex and app AI separate?

**Evaluates** codex judgment. **Short answer** Codex helps build the product; runtime architecture has no LLM dependency.

Disclosures and financial methodology are deterministic product content. [Evidence and source](15-codex-engineering-workflow.md)

**Follow-up** What controls would runtime AI add? **Avoid** Claiming unverified model usage.

## Architecture decisions

### 141. Why keep original architecture ADRs?

**Evaluates** architecture decisions judgment. **Short answer** They show why later decisions superseded earlier assumptions.

Azure and PostgreSQL options remain historical, with guest scope approved in ADR 0005. [Evidence and source](04-system-architecture.md)

**Follow-up** How would you write a superseding ADR? **Avoid** Omitting the decision trade-off.

### 142. Why avoid microservices for this MVP?

**Evaluates** architecture decisions judgment. **Short answer** More deployment, network and observability overhead would not solve a current requirement.

FastAPI modules give code boundaries in one deployable service. [Evidence and source](04-system-architecture.md)

**Follow-up** What signals justify a split? **Avoid** Omitting the decision trade-off.

### 143. Why use separate domains despite CORS?

**Evaluates** architecture decisions judgment. **Short answer** The free hosting products fit their workloads and have provider subdomains.

The exact CORS allowlist is the cost of direct hosted browser-to-API communication. [Evidence and source](04-system-architecture.md)

**Follow-up** How would a same-origin proxy affect the design? **Avoid** Omitting the decision trade-off.

### 144. Why defer a professional financial launch?

**Evaluates** architecture decisions judgment. **Short answer** The model is educational and independent domain sign-off remains pending.

The current release policy makes limitations visible and avoids professional claims. [Evidence and source](04-system-architecture.md)

**Follow-up** What evidence would be needed to change scope? **Avoid** Omitting the decision trade-off.

### 145. Why avoid deploying on every commit?

**Evaluates** architecture decisions judgment. **Short answer** Protect the reviewed revision and provider usage budget.

Documentation publication advances Git without changing Render service code. [Evidence and source](04-system-architecture.md)

**Follow-up** What controls would support automated production deploys later? **Avoid** Omitting the decision trade-off.

### 146. What design would you change first for commercialization?

**Evaluates** architecture decisions judgment. **Short answer** Start with user and governance requirements before architecture expansion.

Define reviewer approval, privacy, availability and incident obligations before adding accounts. [Evidence and source](04-system-architecture.md)

**Follow-up** How would you balance those costs? **Avoid** Omitting the decision trade-off.

### 147. What did a feature freeze buy?

**Evaluates** architecture decisions judgment. **Short answer** It made verification and publishing possible within a bounded time and cost.

The one-change comparison and annual API stayed within the approved contract. [Evidence and source](04-system-architecture.md)

**Follow-up** How would you evaluate a late defect versus a new feature? **Avoid** Omitting the decision trade-off.

## Behavioral and FDE

### 148. Tell me about the hardest reconciliation.

**Evaluates** behavioral and fde judgment. **Short answer** Explain differing local lines of work and how you used the approved contract to decide.

Strict schemas, deterministic variants and default response shape were verified after integration. [Evidence and source](16-interview-project-explanations.md)

**Follow-up** What was your own decision? **Avoid** Claiming personal credit without evidence.

### 149. How did you manage competing requirements?

**Evaluates** behavioral and fde judgment. **Short answer** State the retirement comparison objective, cost constraint and options before choosing.

The owner approved dropping account and paid cloud dependencies for P0. [Evidence and source](16-interview-project-explanations.md)

**Follow-up** What did stakeholders give up? **Avoid** Claiming personal credit without evidence.

### 150. Describe a time you stopped a release.

**Evaluates** behavioral and fde judgment. **Short answer** Describe detecting sensitive history and isolating it before publication.

Sanitized public history was approved while private history was retained. [Evidence and source](16-interview-project-explanations.md)

**Follow-up** What trigger made it release-blocking? **Avoid** Claiming personal credit without evidence.

### 151. How did you work through a runtime incident?

**Evaluates** behavioral and fde judgment. **Short answer** Explain symptom, evidence, smallest correction and verification.

Identify the obsolete port listener and preserve unrelated services. [Evidence and source](16-interview-project-explanations.md)

**Follow-up** How did you know the fix was safe? **Avoid** Claiming personal credit without evidence.

### 152. How would you explain uncertainty to a customer?

**Evaluates** behavioral and fde judgment. **Short answer** Separate what is calculated from assumptions and observed evidence.

Use the 25× heuristic and the two horizon labels to show scope clearly. [Evidence and source](16-interview-project-explanations.md)

**Follow-up** How do you handle a request for investment advice? **Avoid** Claiming personal credit without evidence.

### 153. What would you do differently?

**Evaluates** behavioral and fde judgment. **Short answer** Prioritize deployment and environment verification earlier and measure usability with synthetic tasks.

Independent fixture and fixture-backed demo remain strong practices. [Evidence and source](16-interview-project-explanations.md)

**Follow-up** What improvement would you fund first? **Avoid** Claiming personal credit without evidence.

### 154. How does this demonstrate FDE skills?

**Evaluates** behavioral and fde judgment. **Short answer** It links user needs to a bounded solution, verifies it and documents how to operate it.

The free-tier transition combined product trade-offs, architecture and delivery. [Evidence and source](16-interview-project-explanations.md)

**Follow-up** How would you adapt it to one client's constraints? **Avoid** Claiming personal credit without evidence.
