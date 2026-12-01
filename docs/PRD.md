# RetirementIQ Product Requirements Document

**Status:** Guest-first P0 approved on 2026-11-30.\
**Basis:** [Approved problem analysis](problem-analysis.md), [working personas and research plan](user-personas.md), [engineering instructions](../AGENTS.md), and the priorities supplied for this PRD. The RetirementIQ Project Blueprint was unavailable in both inspected project directories. Reconciliation is pending under D-01.

## Vision and problem

Help working professionals in India understand whether a retirement savings plan could support their expected spending and how a change in assumptions would affect the outcome. Users may know what they currently spend and save but have difficulty comparing those amounts with a future retirement target. RetirementIQ will put projected and required savings on a shared money basis, explain the gap, and make scenario changes visible. Projections are illustrative and depend on the stated assumptions.

The primary audience is early- and mid-career salaried professionals who can estimate recurring expenses and contributions. Near-retirement workers are a secondary audience for evaluating clarity and limitations. The personas are hypotheses. The approved analysis did not include interviews or usability results.

## User journeys and stories

| Journey | Story and outcome | Requirements |
| --- | --- | --- |
| First projection | As a first-time planner, I want to use fictional numbers or enter my own estimates as a guest so I can understand a baseline before creating an account. | FR-01–03 |
| Compare a change | As a working professional balancing competing expenses, I want to change my contribution, retirement age, or inflation assumption and see how it affects my plan. | FR-03–04 |
| Save and return | As a returning planner, I want to register, sign in, and reopen my profile and saved scenarios so I can revisit the assumptions. | FR-01, FR-05–07 |
| Understand readiness | As a planner approaching retirement, I want to see the projected gap and understand the assumptions and limitations behind it. | FR-03, FR-09–10 |
| Control my data | As an account holder, I want to delete saved work or my account and associated data so I can control what the service retains. | FR-08, NFR-02–03 |
| Keep a report | As a planner reviewing a scenario offline, I want a PDF snapshot with dates and assumptions so I can interpret it later. | FR-11 |

## Priorities and scope

P0 is the release baseline. Financial profiles, the deterministic retirement projection engine, and scenario comparison are P0. The P0 profile is transient guest input. Essential result visualization is P0. Private accounts, sessions and saved scenarios are P1 candidates, pending D-02 and D-05. PostgreSQL and AI are excluded from P0. P1 adds the readiness dashboard and AI education assistant. P2 adds PDF generation. Release P1 and P2 in that order as time permits after P0 meets its acceptance criteria.

Scope is individual INR retirement planning from manual inputs. The initial comparison changes one variable at a time. Out of scope are bank connectivity, trading, personalised investment recommendations, tax or scheme entitlement calculations, household or advisor accounts, and probabilistic market simulation. Existing EPF or NPS balances may be included in aggregate inputs only to the extent usable under the chosen scenario. Scheme rules and recurring pension benefits are excluded pending D-04.

## Functional requirements and acceptance criteria

| ID | Priority | Requirement | Given | When | Then |
| --- | --- | --- | --- | --- | --- |
| FR-01 | P0 | Create and edit financial profiles using current age, target retirement age (which together derive the accumulation horizon), expected monthly retirement expenses in today's INR, current retirement savings, and planned monthly contributions. Expose configurable inflation and return assumptions. Validate all inputs server-side using approved rules. | A user enters a complete profile with supported values, or an invalid combination such as a retirement age below current age | They submit it | Valid inputs are accepted with displayed units. Invalid inputs are rejected with actionable field errors and no projection or partial saved update. |
| FR-02 | P0 | Offer guest projections and comparisons, plus a fictional starter profile. Guest inputs and results are transient by default. | A visitor has no account or session | They load the example or submit valid inputs and run a comparison | Both results are available without registration, and no profile or scenario is persisted against an identity or in the application database. |
| FR-03 | P0 | Produce a deterministic projection in Python. Show projected corpus, required corpus and signed gap or surplus at retirement, plus assumptions, units, model version, and limitations. | A validated profile and approved assumptions | The user runs a projection | The result matches the approved independent reference at documented precision. Both corpus values use the same date and money basis. The UI distinguishes a gap, surplus, or exact match. |
| FR-04 | P0 | Compare a baseline against a single changed retirement age, contribution, or inflation assumption. Preserve the baseline and label differences. | A completed baseline | The user changes one supported input and runs the variant | Both runs and the changed assumption appear side by side. Any different retirement dates and their money basis are labeled. Comparisons across dates use a common basis for monetary deltas or omit such deltas pending D-03. |
| FR-05 | P1 deferred | Register a private account via the approved identity flow. | A new visitor with a valid identifier or an existing account with the same identifier | The visitor submits the registration flow | Successful verification creates one account. Duplicate or invalid attempts create no second account and follow the approved response rules. |
| FR-06 | P1 deferred | Authenticate users, end sessions on sign-out, and require a valid session for private features. | A user has valid credentials, invalid credentials, or an expired session | They sign in, sign out, or access a private resource | Valid sign-in allows access to owned resources. Invalid credentials and expired or revoked sessions cannot access private resources. |
| FR-07 | P1 deferred | Save, list, and reopen named scenarios and an owned profile. Save the scenario inputs, assumptions, and model version independently of subsequent profile edits. | A signed-in user has a valid result | They save the scenario, later change their profile, and reopen the scenario | The saved snapshot retains its original input basis and version. A different user cannot list or read it. |
| FR-08 | P1 deferred | Delete a saved scenario or the account and its associated financial data after explicit confirmation. | An authenticated owner requests deletion | They cancel or confirm | Cancellation preserves the data. Confirmation removes the target from active storage, and account deletion invalidates access and removes owned financial records. Backup handling follows the approved retention policy. |
| FR-09 | P1 | Show a readiness dashboard that summarizes a selected projection and its key assumptions. Use the engine's outputs and describe readiness in terms of the modeled gap. | A user selects a current projection or supported saved scenario | They open readiness | The dashboard values match that result and communicate the assumption basis and limitations. With no result, it guides the user to create one. |
| FR-10 | P1 | Provide an optional AI education assistant that explains terminology and verified results. Restrict context to approved, sanitized content. | A verified result or educational question, including a request for a new projection | The user requests an explanation | The assistant explains available results or concepts and refers new projections to the simulator. It supplies no invented projections, inputs, or personal investment recommendations. Failure leaves the core flow usable. |
| FR-11 | P2 | Generate a user-requested PDF snapshot of a result or comparison with its date, model version, units, assumptions, and limitations. | A result the requester can access | They export a PDF | The PDF opens and matches the selected result and its labels. Exporting creates no public share link. |

## Non-functional requirements and acceptance criteria

| ID | Priority | Requirement | Given | When | Then |
| --- | --- | --- | --- | --- | --- |
| NFR-01 | P0 | Deterministic and independently verified engine | Approved fixtures covering ordinary, boundary, invalid, and rounding cases | The Python suite runs and repeats valid cases | All fixtures match their independent expected values or error conditions. Identical validated inputs and model version yield identical results. |
| NFR-02 | P0 | Safe guest request handling | A guest submits invalid JSON, unsupported fields or values, or calls an unmounted private route | The server handles the request | Invalid inputs receive safe 400 or 422 errors, private draft routes return 404, and error responses disclose no submitted values or internals. |
| NFR-03 | P0 | Privacy and data minimization | Guest flows use synthetic marker values | A projection or comparison is submitted and the page is refreshed | No financial payload is written to logs, telemetry, durable browser storage or server storage. Refresh clears transient guest input. |
| NFR-04 | P0 | Mobile, keyboard, and financial literacy support | A 360 px viewport and a separate keyboard-only check | A user completes baseline and comparison | Controls remain operable, chart information has a text or table equivalent, and inputs, errors, and INR amounts have clear units and labels. |
| NFR-05 | P0 proposed | Responsive core flow and recoverable failures | A representative deployed environment and synthetic P0 workload defined under D-06 | Projection latency is measured and a recoverable failure is simulated | P95 meets the approved budget. The UI preserves entered data on failure, shows a safe error, and lets the user retry. |
| NFR-06 | P0 | Maintainable and verifiable release | A fresh supported development environment and the release candidate | A developer follows the setup instructions and runs configured checks | The project starts through documented commands and relevant unit, integration, and browser checks trace to requirements and pass. |

## Project constraints

Guest-first P0 must be free to use and target ₹0/month. Use only free hosting and provider subdomains. Account eligibility and deployment verification are external release checks. See the [deployment strategy](deployment-strategy.md).

One developer has 30 days. Use React, TypeScript, Tailwind CSS and Recharts on Node.js 22, with Python 3.12, FastAPI, Pydantic and a deterministic Python engine. Use Pytest, Vitest, Playwright, local Docker and GitHub Actions within free allowances. Ship the static site and stateless API on the approved Render Free services with provider subdomains, HTTPS, sanitized logs and health checks. The INR 0 mandate excludes payment methods, billing, paid subscriptions, paid APIs, paid domains and trials that convert to paid plans. Azure and Application Insights are outside P0. PostgreSQL, SQLAlchemy, Alembic, authentication, persistent scenarios and OpenAI are deferred.

Document and approve financial formulas, rounding, units, validation ranges, and reference examples before engine implementation. The core simulator must function without AI. Keep release scope small enough to validate with synthetic data and a solo usability study.

## Product success metrics

Targets are proposed release or research measures. No results have been collected. Use the [usability protocol](user-personas.md#solo-usability-research-plan) and report raw counts for the convenience sample.

| ID | Target | Measurement | Requirements |
| --- | --- | --- | --- |
| M-01 | At least 4 of 5 complete the baseline unassisted within 5 minutes | Time from task handoff to locating the baseline result | FR-01–03 |
| M-02 | At least 4 of 5 explain gap or surplus, money basis, and why results may change | Score the participant's unprompted explanation against a synthetic result card | FR-03, NFR-04 |
| M-03 | At least 4 of 5 complete a comparison and explain the direction correctly without assistance | Observe a one-variable change and check interpretation | FR-04 |
| M-04 | All approved reference cases pass | Run the independent reference suite before release | FR-03, NFR-01 |
| M-05 | Both core tasks pass at 360 px and by keyboard | Complete the baseline and comparison in each condition | NFR-04 |

## Approval decisions before implementation

| ID | Proposed assumption or unresolved requirement | Approval needed |
| --- | --- | --- |
| D-01 | The PRD uses the approved analysis and supplied priorities. Blueprint alignment is unverified. | Owner approved the current PRD and supplied formulas. Separate Blueprint reconciliation remains unverified. |
| D-02 | Guest projections and comparisons ship without registration or persistent scenarios. | Guest-first scope approved. Identity, recovery, sessions and persistence require a separate deferred decision. |
| D-03 | The engine uses deterministic scenarios and compares one change at a time. | Approve the methodology, age and horizon bounds, return and inflation defaults, cash-flow timing, reference fixtures, rounding, and comparison money basis. |
| D-04 | Users enter aggregate eligible balances. Automatic pension eligibility, recurring pension income, and taxes are excluded. | Confirm exclusions and document how to treat balances that may be restricted or already included elsewhere. |
| D-05 | Account deletion revokes access and removes active records. | Approve reauthentication and retention rules for backups and logs, deletion timeline, and any separate obligations before launch. |
| D-06 | No representative latency baseline exists yet. | Approve the test environment, workload, performance budget, and release measurement procedure. |
| D-07 | P1 readiness uses gap-based wording and the assistant receives only minimum approved data. PDF is P2. | Approve dashboard wording, AI data allowlist and availability behavior, and PDF contents before implementing the relevant features. |

Use each requirement ID in implementation tasks, test names or test-plan entries, and relevant evidence. Track acceptance outcomes against those IDs. Keep the IDs stable when wording changes and document any scope or priority changes the solo developer approves.
