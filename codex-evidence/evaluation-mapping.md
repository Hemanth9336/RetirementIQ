# Competition evaluation mapping

The labels and weights below were supplied by the owner for the Build with Codex One-Month Challenge. The organizer's Google Form and exact grading text were not independently verified. This is an evidence-based self-assessment. No numerical marks are assigned to unverified work.

| Criterion | Weight | Evidence and conservative assessment |
| --- | ---: | --- |
| Lifecycle coverage and depth | 30% | [Eight-stage audit](lifecycle-audit.md) shows all stages and explicit human gates. Ship includes the [verified public deployment](07-ship/RIQ-E0027-hosted-preview.md) and the portable fallback. |
| Codex capability use and fit | 25% | [Test evidence](05-test/RIQ-E0018-test-stage-coverage.md), [publication and CI](06-review/RIQ-E0017-candidate-publication-ci.md), [visual documentation](06-document/RIQ-E0020-document-stage.md) and [automation](08-automate/RIQ-E0022-automation-closure.md). Credit only observed repository inspection, editing, test execution, Docker, screenshots and CI monitoring. Native skill activation, scheduled runs and GitHub PR review earn no claimed credit. |
| Model and reasoning-effort discipline | 20% | [Prompt index](prompt-index.md) and [model log](model-usage-log.csv). Requested configurations distinguish routine work and financial review. Actual model choices and reasoning settings are unverified where the picker was not recorded. |
| Working result and engineering craft | 15% | [Independent fixtures](../tests/fixtures/financial-calculation-reference.json), [local Docker fallback](07-ship/RIQ-E0021-portable-ship-preparation.md) and [109 passing published tests](https://github.com/Hemanth9336/RetirementIQ/actions/runs/46688549668). Hosted checks and expanded CI are verified. Independent human financial sign-off remains pending. |
| Problem worth solving and originality | 10% | [Problem analysis](../docs/problem-analysis.md) and [guest guide](../docs/user-guide.md). INR and present-versus-future money labels, transient guest inputs and reproducible one-change scenarios address the stated problem. No user-study validation or independent originality finding is claimed. |
