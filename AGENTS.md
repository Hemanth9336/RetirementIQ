# RetirementIQ development standards

- Keep changes scoped to the active lifecycle stage. Phase 0 covers repository setup, development standards, and evidence collection.
- Use Python 3.12 and Node.js 22. Keep API contracts typed and validate inputs at system boundaries.
- Document financial assumptions, units, rounding, and calculation examples before implementing the financial engine. Use deterministic fixtures for simulation tests and cover boundary cases.
- Keep credentials and personal financial data out of source control, logs, tests, and challenge evidence. Use placeholders in environment examples.
- Verify changes with the relevant checks and record any checks that could not run. Obtain approval before pushing to GitHub.

## Challenge evidence

Record meaningful milestones in `codex-evidence/` using dated entries. Include the lifecycle stage, task or prompt, selected model and reasoning effort when verified, changes made, verification results, and any blockers. Link to relevant files or commits when available. Review entries and screenshots for secrets and personal information before sharing them.
