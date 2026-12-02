# RetirementIQ preliminary threat model

This models the proposed P0 guest simulator and conditional private account features, plus the optional P1 assistant. Design details remain subject to the [PRD decisions](PRD.md#approval-decisions-before-implementation). Risk ratings and verification are in the [risk register](risk-register.md). This document makes no determination of regulatory compliance.

## Assets and data flow

Protect identity and session data, private profiles and scenarios, formula integrity, service credentials, deployment permissions, and budget. Consider untrusted visitors, authenticated users acting outside their own accounts, compromised dependencies or credentials, and accidental operator disclosure.

1. The browser submits validated simulation inputs through the HTTPS API. The API calls the deterministic Python engine and returns a versioned result. The engine has no network, identity, or persistence dependency.
2. The private API resolves the account from the verified session and checks ownership before accessing PostgreSQL. Approved saved inputs remain separate from the transient guest flow.
3. The optional assistant receives only developer-approved, sanitized result facts or generic educational questions through a dedicated backend action. The Python result remains authoritative. The backend validates supported output or serves a static explanation.
4. CI builds and tests the candidate with synthetic data. Deployment uses an approved cloud identity and release authorization. Operational telemetry uses minimal metadata with redaction.

## Trust boundaries

| Boundary | Permitted access | Required protections and verification | Risks |
| --- | --- | --- | --- |
| Anonymous browser to public API | Load fictional data, project and compare transient inputs. | Validate types, limits and workload server-side. Apply request size and abuse limits. Confirm anonymous access cannot read or mutate private records, and guest inputs are absent from storage and telemetry. | R-01, R-02, R-04, R-10 |
| Authenticated browser to private API | Read, update, save, reopen and delete owned records where approved. | Derive identity from the session and enforce owner checks on each operation. Protect state changes from cross-site requests when using cookies. Verify expiration, sign-out, recovery and deletion. | R-02–R-04, R-06 |
| Application API to database | Read and write only required tables and operations. | Use a private connection where supported, managed credentials, separate runtime and migration privileges, parameterized queries and transaction boundaries. Verify grants and negative access checks. | R-02, R-04, R-05, R-09 |
| Browser and API response boundary | Display typed results and safe errors. | Enforce HTTPS and explicit allowed origins. Return only contracted fields, render untrusted strings as text, and prevent private responses from entering shared caches. Test behavior and headers in staging. | R-02, R-03, R-06 |
| Backend to OpenAI, optional | Send approved educational context for an explicit request. | Keep credentials server-side. Exclude identifiers, private financial information, credentials and unapproved free text from provider payloads. Treat inbound and outbound text as untrusted. Grant zero tool or data-store access. Apply limits, timeouts and output validation. Keep the P0 simulator independent. | R-02, R-07–R-10 |
| CI and cloud operations | Build, test and deploy with scoped identities. | Restrict deployment permissions, protect secrets and approvals, and verify the actual release artifact and rollback. Review sensitive evidence before publication. | R-02, R-09–R-13 |

Keep evidence, demos, screenshots, fixtures and staging checks synthetic. Use fictional account identifiers and fabricated balances. Do not paste financial statements, credentials or real personal financial data into Codex, OpenAI, tickets, or telemetry.

## Release blockers and approval

| Gate | Blocking condition | Required sign-off or validation |
| --- | --- | --- |
| P0 finance | Failed independent fixtures, unverified rounding or timing, inconsistent labels, or a projection that misstates its limitations. | Obtain independent financial methodology review of formulas, timing, fixtures, and 25× wording before a public release intended for real decisions. The solo developer approves the release scope and acceptance evidence. |
| Private features | Auth or ownership bypass, unsafe recovery or deletion, unresolved retention decisions, or private data exposure. | Owner approves identity, account scope and retention. Verify with two synthetic accounts and a guest. An explicitly approved guest-only release must omit private routes and persistence. |
| All delivery | Confirmed injection, XSS, leaked secrets or personal data, reachable critical dependency findings, or any unresolved finding that can expose data or corrupt results. | Fix and retest. If a secret leaked, revoke or rotate it and assess exposure before release. Document the owner decision and evidence for nonblocking residual issues. |
| Optional AI | Unauthorized provider data transfer, invented projections, misleading advice, unsafe rendering, or unavailable fallback. | Owner approves context allowlist, spending limit and evaluation results. Keep the assistant disabled until verification passes. |
| Cloud and external publication | Missing budget or abuse controls, failed smoke or rollback checks, unavailable approval, or evidence containing sensitive data. | Owner approves spend, remote push, production deployment and submission. Owner approval is also required for destructive operations. Keep an accurately labeled staged candidate when production is blocked. |
| Challenge submission | Missing mandatory artifacts, fabricated claims, or broken access to required evidence. | Owner verifies official submission requirements and approves the package. Pending verification is recorded explicitly. |

At M5, classify findings and assign follow-up. At M6, verify deployed controls using synthetic data. At M7, record approvals, retests, and remaining residual risks. When retention or disclosure obligations are uncertain, obtain qualified privacy or legal review before enabling the affected data flows.

## Educational preview boundary

For v1.0.0-rc.1-only educational distribution, the owner adopted the controls in [ADR 0006](adr/0006-educational-preview-release.md). Independent human sign-off remains pending and still gates professional or real-decision use. Any applicable external requirement takes precedence.
