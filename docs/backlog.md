# RetirementIQ backlog

Guest-first P0 is approved. B05–B07 and their 15 estimated hours move to deferred P1. The recovered time stays available for guest integration and release risk. Estimates are focused hours. P1 and P2 are optional and outside the 120-hour plan.

| Epic | Feature and user story | PRD trace | Tasks |
| --- | --- | --- | --- |
| E1 Discovery and design | As the developer, I need an agreed scope and model before implementation. | D-01–D-07 | U01–U02, P01, D01–D02 |
| E2 Guest simulator | As a planner, I want to enter a profile and compare projections without opening an account. | FR-01–FR-04, NFR-01, NFR-04 | B01–B04, T01–T02 |
| E3 Private planning | As a returning planner, I want to save, reopen and delete private data. | FR-05–FR-08, NFR-02–NFR-03 | B05–B07, T01, R01 |
| E4 Readiness and education | As a planner, I want to understand my modeled gap and assumptions. | FR-09–FR-10 | O01–O02 |
| E5 Reporting | As a planner, I want an offline snapshot of a scenario. | FR-11 | O03 |
| E6 Delivery | As the developer, I want a reproducible release with verifiable evidence. | NFR-05–NFR-06, M-01–M-05 | A01–A02, R01, X01–X02, BUF1–BUF2, S01–S02 |

| ID | Milestone | Priority | Hours | Dependencies | Engineering task | Acceptance criteria |
| --- | --- | --- | ---: | --- | --- | --- |
| U01 | M1 | P0 | 4 | - | Confirm research and source baseline | Record owner decision on blueprint or supplied baseline. |
| U02 | M1 | P0 | 4 | U01 | Resolve guest financial and scope decisions | Record approved guest methodology and scope. Track hosting, performance and private decisions at their respective gates. |
| P01 | M2 | P0 | 4 | U01 | Confirm scope and capacity | Approve P0 and scope-cut triggers. |
| D01 | M2 | P0 | 4 | U02,P01 | Design projection contract and UX | Approve units, errors, versioning, timing and comparison basis. |
| D02 | M2 | P0 | 4 | U02,P01 | Close guest-first architecture and local gates | Approve the transient API, no-card hosting target and local prerequisites. Account eligibility stays in Ship. |
| B01 | M3 | P0 | 6 | D01,D02 | Bootstrap local stack | Python 3.12, Node 22 and Docker run from documented guest-only commands. |
| A01 | M3 | P0 | 4 | B01 | Configure CI | Run configured checks and verify GitHub workflow after push approval. |
| B02 | M3 | P0 | 8 | B01,D01 | Implement deterministic engine and unit tests | Approved independent fixtures and repeatability checks pass. |
| B03 | M3 | P0 | 6 | B02 | Connect guest projection API and form | Accept fictional or manual inputs, label results, validate fields and keep guest data transient. |
| B04 | M4 | P0 | 5 | B03 | Compare scenarios | One changed input produces two labeled results and preserves the baseline. |
| B05 | Deferred | P1 | 6 | B01,D02 | Register and authenticate | Approved registration and session flows work. Invalid and revoked sessions cannot read private data. |
| B06 | Deferred | P1 | 5 | B04,B05 | Save and reopen private scenarios | Owner can save and reopen versioned snapshots after profile edits. Another user cannot access them. |
| B07 | Deferred | P1 | 4 | B06 | Delete private data | Cancellation preserves data. Confirmation removes active records and invalidates account sessions as applicable. |
| T01 | M5 | P0 | 6 | A01,B04 | Run integration and browser tests | Approved P0 flows pass including transient data, safe rejection, keyboard and mobile checks. |
| T02 | M5 | P0 | 4 | B04 | Run usability sessions | Attempt five fictional-data sessions. Record M-01–M-03 and M-05 checks and any missing sessions. |
| R01 | M5 | P0 | 6 | T01,T02 | Review calculation and security | Record findings on precision, guest privacy, unmounted private endpoints and release blockers. |
| X01 | M6 | P0 | 6 | R01,A01 | Rehearse Render deployment | With approval, verify workspace no-card eligibility and stage the candidate. Check synthetic smoke, sanitized logs, latency and rollback. |
| BUF1 | M6 | P0 | 6 | R01 | Reserve for unexpected defects | Close and retest blockers or record blockers explicitly. |
| X02 | M7 | P0 | 4 | X01,BUF1 | Release and verify | Release after production approval and verify P0 smoke checks. Preserve staged candidate if blocked. |
| A02 | M7 | P0 | 4 | X01 | Verify automation and runbook | Document authorized CI, release and recovery. Verify an authorized run or record local-only checks. |
| BUF2 | M7 | P0 | 4 | X02 | Reserve for deployment recovery | Recover and retest failed deployment or smoke steps or record the remaining blocker. |
| S01 | M8 | P0 | 10 | T02,R01 | Prepare submission package | Prepare synthetic demo, README, traceability and sanitized evidence. Confirm official deliverables and rubric where available. |
| S02 | M8 | P0 | 6 | S01,X02,A02,BUF2 | Audit and hand off | Verify artifact, links, scope, status and pending issues. Submit only with owner authorization. |
| O01 | Optional | P1 | 6 | M7,D-07 approval | Readiness dashboard | Summarize verified gap and assumptions with an empty state. |
| O02 | Optional | P1 | 10 | M7,D-07 approval | AI education assistant | Verify context allowlist and timeout fallback. Explain verified results only. |
| O03 | Optional | P2 | 6 | M7,O01,O02,D-07 approval | PDF report | Offline PDF matches inputs, results, units and model version without public sharing. |

Carry PRD and task IDs into implementation and tests. If guest-only scope is approved, remove B05–B07 from the release and update T01 to depend on A01 and B04. Record the scope and revised checks in the evidence.
