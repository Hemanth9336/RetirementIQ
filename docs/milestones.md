# RetirementIQ milestones

Cutoff days are relative to kickoff. All gates are planned. Pass a gate only after verifying applicable checks or obtaining explicit approval for revised scope and verifying the corresponding checks.

| Gate | Cutoff day | Tasks | Acceptance | Evidence |
| --- | ---: | --- | --- | --- |
| M1 | 2 | U01, U02 | Planning basis, decisions and blockers recorded. | Owner decisions and access checks |
| M2 | 5 | P01, D01, D02 | Scope, contracts and data design accepted. | Design review and draft contracts |
| M3 | 11 | B01, A01, B02, B03 | Guest baseline works through the verified engine. | Fixture results, guest smoke and CI status |
| M4 | 16 | B04 | Guest comparison works locally without private routes or storage. | Variant demo, applicable ownership and deletion checks |
| M5 | 20 | T01, T02, R01 | Test and usability outcomes captured and release blockers identified. | Test logs, usability counts and review findings |
| M6 | 23 | X01, BUF1 | Staging and recovery verified and blocking defects resolved or reported. | No-card eligibility, rollback, smoke and retest results |
| M7 | 26 | X02, A02, BUF2 | Release approved and verified, or staged status recorded. | Approval, workflow status and smoke results |
| M8 | 30 | S01, S02 | Audited submission package ready for the owner. | Demo, traceability and submission checklist |

Private features are deferred. At M5, classify outstanding findings before staging. At M7, review optional work without consuming submission time. Pending approval or failed verification leaves the release staged or blocked. Record the exact status in the final audit.
