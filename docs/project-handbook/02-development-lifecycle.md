# From scratch to release

```mermaid
flowchart LR
  U[Understand] --> P[Plan] --> B[Build] --> T[Test] --> R[Review] --> D[Document] --> S[Ship] --> A[Automate]
  T -->|Regression found| B
```

| Stage | Input, work and challenge | Evidence and lesson |
| --- | --- | --- |
| Understand | Blueprint and India-focused problem framing. Defined users and independent numerical references. Interviews remained proposed. | [Problem analysis](../problem-analysis.md) and [calculation contract](../financial-calculation-specification.md). Separate empirical findings from assumptions. |
| Plan | Converted PRD and risks into a solo backlog and requirement links. Compared Azure/PostgreSQL design with feasible free hosting. | [Scope ADR](../adr/0005-zero-cost-guest-first.md), [backlog](../backlog.md) and [traceability](../requirements-traceability.md). Keep design intent and approval visible. |
| Build | Implemented a pure engine, typed guest API and React form. Reconciled variant behavior, financial bounds and error surfaces. | [Reconciled candidate](../../codex-evidence/06-review/RIQ-E0016-reconciled-candidate.md) and `aa1f149`. Keep UI, HTTP and arithmetic contracts distinct. |
| Test | Ran independent fixtures, invalid input and browser journeys; tested concurrent isolation. | [Test report](../test-report.md) and `ba8e4f5`. A default-response compatibility test catches changes fixtures alone miss. |
| Review | Reviewed privacy, history, dependency risks and educational policy. Produced a sanitized publication checkout while preserving the private one. | [Review evidence](../../codex-evidence/06-review/RIQ-E0019-review-consolidation.md), [educational ADR](../adr/0006-educational-preview-release.md). Check Git history, including old blobs. |
| Document | Consolidated user, API and operations docs with fictional screenshots; tagged evidence gaps. | [Document evidence](../../codex-evidence/06-document/RIQ-E0020-document-stage.md). Never infer runtime verification from a draft. |
| Ship | Built the portable package, resolved a local port conflict, published the educational tag and applied a two-service free Blueprint. | [Local runtime](../../codex-evidence/07-ship/RIQ-E0026-local-runtime-verification.md) and [hosted record](../../codex-evidence/07-ship/RIQ-E0027-hosted-preview.md). Verify plans and exact URLs in the account. |
| Automate | Added read-only CI checks, Docker smoke and reusable repo guidance. Kept deployment manual. | [Automation evidence](../../codex-evidence/08-automate/RIQ-E0022-automation-closure.md) and `88c7d15`. Automation can be useful without new infra or persistent triggers. |

The first design included accounts, persistence, optional AI and Azure. The approved cost and delivery boundary shifted to a stateless guest app on Render with a portable Docker fallback. That cuts data custody and operational work, while giving up saved plans and giving the public preview cold starts.
