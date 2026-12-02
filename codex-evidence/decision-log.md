# Decision log

Record material decisions owned by the solo developer. Link the source evidence and record explicit approval when required. Leave unknown dates or approvals blank or mark them pending verification.

| Decision ID | Observed date and time | Decision and rationale | Alternatives considered | Developer decision or approval | Evidence link | Status |
| --- | --- | --- | --- | --- | --- | --- |
| RIQ-D-001 | 2026-11-30 Asia/Calcutta | Guest-first P0, current PRD and supplied formulas. Private accounts and saved scenarios deferred to P1. PostgreSQL and OpenAI excluded from P0. | Private P0 | Explicit owner approval in pasted request | [PRD](../docs/PRD.md) | Approved |
| RIQ-D-002 | 2026-11-30 Asia/Calcutta | Keep 25× baseline, derive accumulation horizon, round at output, distinguish true zero, omit cross-date monetary deltas and require independent fixtures. | Drawdown in baseline | Explicit owner approval in pasted request | [Methodology](../docs/financial-calculation-specification.md) | Approved |
| RIQ-D-003 | 2026-11-30 Asia/Calcutta | OneDrive is canonical. Preserve Phase 0 commits and bring over later design files. | Public as canonical | Explicit owner approval in pasted request | [Readiness](../docs/build-readiness.md) | Approved |
| RIQ-D-004 | 2026-11-30 Asia/Calcutta | Build is authorized after mandatory readiness. Push, deployment and expanded scope require separate approval. | Start before readiness | Explicit owner approval in pasted request | [Readiness](../docs/build-readiness.md) | Conditional, gate open |
| RIQ-D-005 | 2026-11-30 Asia/Calcutta | Target ₹0 mandatory cost. Use Render Static Site and Free Web Service subject to actual no-card eligibility. Remove Azure and hosting accounts from local Build gate. | Azure P0 hosting | Explicit owner approval in pasted request | [Strategy](../docs/deployment-strategy.md) | Approved, external readiness pending |

| RIQ-D-007 | 2026-12-02 IST | Limit v1.0.0-rc.1 to educational preview | Preserve the professional use gate | Explicit owner approval | [ADR 0006](../docs/adr/0006-educational-preview-release.md) | Human financial review pending |
