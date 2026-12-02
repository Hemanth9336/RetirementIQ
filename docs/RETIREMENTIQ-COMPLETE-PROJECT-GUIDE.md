# RetirementIQ complete project guide

RetirementIQ helps working professionals in India compare today's retirement savings plan with an illustrative future spending target. A guest enters seven financial assumptions and sees projected savings, inflation-adjusted expenses, a funding ratio and any estimated shortfall. A one-change comparison makes the sensitivity to time, contributions or inflation visible. Results support education. Independent human financial sign-off for professional or real-decision use remains pending.

## Try the fictional journey

Open the [hosted preview](https://retirementiq-web.onrender.com), load the fictional example and run the projection. The baseline projects ₹5,89,49,977.83 for retirement at age 60. Change the retirement age to 61 to see ₹6,50,33,083.66 and different nominal expense and target values. Review the 25× annual-expense explanation and read the chart together with the exact INR metrics.

## Follow the engineering

1. Read the [problem and lifecycle](project-handbook/02-development-lifecycle.md) for the path from original Azure and PostgreSQL scope to a guest-first release.
2. Follow the [system diagrams](project-handbook/04-system-architecture.md) and inspect the [frontend](project-handbook/07-frontend-deep-dive.md), [backend](project-handbook/05-backend-deep-dive.md) and [financial engine](project-handbook/06-financial-engine.md).
3. Review [actual challenges](project-handbook/09-challenges-and-solutions.md), [verification](project-handbook/10-testing-strategy.md) and [privacy](project-handbook/11-security-and-privacy.md).
4. Trace delivery from [Docker](project-handbook/12-docker-and-local-deployment.md) and [CI](project-handbook/14-git-and-cicd.md) to the [free Render preview](project-handbook/13-cloud-and-production-readiness.md).
5. Rehearse the [project explanations](project-handbook/16-interview-project-explanations.md), [154 interview questions](project-handbook/17-interview-question-bank.md), [15 design exercises](project-handbook/18-system-design-interviews.md) and [seven-day plan](project-handbook/20-seven-day-mastery-plan.md).

## Verify the result

The deployed revision is `11032f9`, a docs-only successor of the [published educational prerelease](https://github.com/Hemanth9336/RetirementIQ/releases/tag/v1.0.0-rc.1). The two free Render services have automatic deployment disabled. The [hosted evidence](../codex-evidence/07-ship/RIQ-E0027-hosted-preview.md) records actual tests, metrics, workspace status and remaining caveats. The [portable instructions](portable-docker-release.md) let a reviewer run the system locally. The handbook keeps future accounts, saved scenarios, paid AI and higher-scale architectures distinct from the preview.

[All handbook chapters](project-handbook/README.md) · [Submission preparation](challenge-submission-preparation.md) · [Public repository](https://github.com/Hemanth9336/RetirementIQ)
