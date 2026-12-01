# RetirementIQ Codex evidence

Use this directory for dated milestones from the GeeksforGeeks × OpenAI Build with Codex solo challenge.

- [2026-11-29 · Phase 0 setup and validation](00-phase-0-setup.md)
- [2026-11-29 · Workspace migration verification](01-workspace-migration-verification.md)

Record the lifecycle stage, task or prompt, Codex contribution, changes, checks, and blockers. Record the selected model and reasoning effort only when independently verified. Mark each as unverified otherwise. Link to relevant files or commits when available. Review entries and screenshots for credentials, account identifiers, and personal financial data before sharing.

## Submission lifecycle

Use Understand, Plan, Build, Test, Review, Document, Ship and Automate. Historical Design records map to Plan and Deploy records map to Ship. Use the explicit Document stage for documentation records and link them from the [prompt index](prompt-index.md). Retain historical evidence paths.

## Capture evidence during each task

1. Before sending the prompt, copy the [evidence template](evidence-template.md) into the relevant stage folder. Name the file with the next unused ID (such as `RIQ-E####`) and a short task slug. Use the pack root for initialization tasks. Enter the observed start time with timezone in ISO 8601 format, the stage, and a sanitized copy of the prompt.
2. Check the active Codex model and reasoning effort in the picker. Record the exact labels, how they were confirmed, and why the selection suits the task. Add one row to the [model log](model-usage-log.csv) per observed configuration, including changes mid-task. Mark unavailable values pending verification. A recommended configuration cannot establish actual usage.
3. During the task, record Codex capabilities actually used, commands actually run, files changed, relevant outputs, and errors with corrective actions. Save only sanitized excerpts or links. Keep secrets, personal information, and real financial inputs out of the pack.
4. At closeout, record the checks you actually ran and their outcomes. Mark checks as passed, failed, skipped, blocked, or pending verification as appropriate. Record the solo developer’s material decisions and any explicit approval. Link the decision record where applicable.
5. Add the record to the [prompt index](prompt-index.md). Link it in the [evaluation mapping](evaluation-mapping.md) where it supports a criterion. Record the full related SHA once a commit containing the work exists and you have verified it. Leave it blank or pending until then.
6. Before sharing, check links, redact sensitive details, and confirm that claims match the recorded evidence. Keep unfinished work and open issues visible.

Reference links may be private during development. Check their accessibility and redact any linked material before submission.
