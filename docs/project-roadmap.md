# RetirementIQ 30-day roadmap

Plan for **120 focused hours over 30 calendar days** for one developer, averaging four hours daily. The [backlog](backlog.md) gives task estimates and dependencies. The [milestones](milestones.md) define completion gates.

The owner approved guest-first P0 using the current PRD and supplied formulas. Private work in the original schedule is deferred. See [Build readiness](build-readiness.md) for the active scope, execution sequence, and remaining gate.

| Days | Stage | Hours | Outcome |
| --- | --- | ---: | --- |
| 1–2 | Understand | 8 | Planning basis, decisions and blockers recorded. |
| 3–5 | Plan and Design | 12 | Scope, contracts and data design accepted. |
| 6–11 | Build and Automate | 24 | Guest baseline works through the verified engine. |
| 12–16 | Build | 20 | Guest comparison and approved private flows work locally. |
| 17–20 | Test and Review | 16 | Test and usability outcomes captured and release blockers identified. |
| 21–23 | Deploy rehearsal and defect recovery | 12 | Staging and recovery verified and blocking defects resolved or reported. |
| 24–26 | Deploy and Automate | 12 | Release approved and verified, or staged status recorded. |
| 27–30 | Final review and submission | 16 | Audited submission package ready for the owner. |

## Critical path

1. Confirm the planning basis and decisions (U01–U02), agree scope and contracts (P01, D01–D02), then bootstrap (B01). Check Azure, GitHub, identity provider and runtime access by M2. Recruit usability participants early.
2. Verify the engine and connect the guest baseline and comparison (B02–B04). Establish CI after bootstrap (A01). The account work (B05) joins the guest flow at persistence (B06) and deletion (B07). Sequence these tasks for one developer.
3. Run verification and review (T01–T02, R01), then stage and fix blockers (X01, BUF1). Obtain approval before release (X02). Verify release automation and allow time for recovery (A02, BUF2).
4. Prepare the demo and submission (S01), then audit the verified release or clearly labeled staged candidate (S02).

Protect six hours for defects, four for deployment recovery, and sixteen for final submission. Capture actual check outcomes and verified model settings at each gate.

## Scope cuts

- Defer PDF first, then the AI education assistant, then the readiness dashboard. P1 adds 16 hours and P2 adds six. Consider optional work after the P0 release gate only if capacity remains beyond the protected submission hours.
- If identity or deletion cannot be completed safely by M4, seek approval for a guest-only release. Defer registration, authentication, private persistence and account deletion together. Keep guest data transient and private routes absent.
- Defer the optional drawdown model, automatic scheme and tax calculations, and broader comparisons. Keep the 25× baseline and one-variable comparison.
- If deployment automation slips, retain CI and use an approved manual release with documented rollback. A staged candidate or reproducible local demo can support submission preparation while cloud release is blocked. Preserve correctness, accessibility, privacy and release approval gates.
