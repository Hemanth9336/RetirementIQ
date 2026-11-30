# RIQ-E0002 Financial calculation specification

- Evidence ID: RIQ-E0002
- Date and time: 2026-11-29 (Asia/Calcutta). Exact start time pending verification.
- Lifecycle stage: Understand
- Task and prompt: Specify the supplied retirement baseline, propose a separate drawdown model, and derive reference fixtures before implementation.
- Codex capability used: Repository inspection, public source lookup, numerical reference derivation, and documentation.
- Actual model selected: Pending verification.
- Actual reasoning effort selected: Pending verification.
- Reason for model and effort selection: Pending verification of actual selection.
- Commands and tools used: Node REPL repository inspection and fixed-point recurrence, independent JavaScript closed-form cross-check, web search for historical context, and PowerShell file verification.
- Files changed: [Specification](../../docs/financial-calculation-specification.md), [fixtures](../../tests/fixtures/financial-calculation-reference.json), this record, [prompt index](../prompt-index.md), and [model usage log](../model-usage-log.csv).
- Output summary: Specified the blueprint formulas supplied in the prompt, with a distinct proposed drawdown model and valid and invalid fixture cases.
- Verification performed: Cross-checked the corpus and target for nine successful baseline fixtures against closed-form calculation and checked the drawdown examples by direct sums. JSON and deliverable existence verified. No production-engine tests run.
- Errors and corrective actions: None observed during numerical verification.
- Human decisions and approval: Blueprint formulas supplied by the developer were retained. Validation bounds, output precision, and drawdown scope await approval.
- Related Git commit SHA: Pending verification.
- Status and outstanding issues: Specification and reference fixtures delivered for review. Production implementation remains outside this task.
- Evaluation criteria: Provisional C3 technical implementation and quality.
