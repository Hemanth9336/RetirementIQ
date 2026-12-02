# Seven-day mastery plan

Allow about two hours per day. Run only local checks unless using the public site with fictional data. Start in the repository root unless noted.

| Day | Study and objective | Command and exercise | Interview practice |
| --- | --- | --- | --- |
| 1 | [Overview](01-project-overview.md), [architecture](04-system-architecture.md). Explain requirements and trust boundaries. | `git log --oneline -10`. Draw the request route and annotate what remains transient. | Questions 1–7, 57–63. Explain scope change in 60 seconds. |
| 2 | [Backend](05-backend-deep-dive.md). Trace ASGI, schemas, middleware and HTTP errors. | `python -m pytest tests/test_api_foundation.py tests/test_financial_schemas.py`. Match one rejected input to the error path. | Questions 8–35. Distinguish validation from configuration. |
| 3 | [Finance](06-financial-engine.md). Derive month-end compounding. | `python -m pytest tests/test_finance_engine.py`. Reproduce zero return and explain raw versus rounded target. | Questions 36–42. Calculate FIN-001 independently. |
| 4 | [Frontend](07-frontend-deep-dive.md). Follow form state and comparison. | `npm --prefix frontend test` and `npm --prefix frontend run build`. Edit the form after baseline and identify the submitted comparison fields. | Questions 43–56. Describe CORS and build-time origin. |
| 5 | [Docker](12-docker-and-local-deployment.md), [CI](14-git-and-cicd.md) and [cloud](13-cloud-and-production-readiness.md). | `docker compose config --quiet`, `gh run list --limit 2`. Sketch local proxy versus hosted origins. | Questions 71–98. Explain portable fallback for a first deploy. |
| 6 | [Tests](10-testing-strategy.md), [security](11-security-and-privacy.md), [scaling](18-system-design-interviews.md). | `python -m pytest tests/test_independent_review.py`. Design synthetic error/ownership checks for a proposed persistence feature. | Questions 99–133. Practice the 502 triage story. |
| 7 | [Project explanations](16-interview-project-explanations.md) and [question bank](17-interview-question-bank.md). | `gh release view v1.0.0-rc.1`. Rehearse synthetic browser demo and a technical panel walkthrough. | Questions 134–154 plus three weak areas. |

## Self-assessment

- [ ] Explain the project in nontechnical terms and draw the architecture from memory.
- [ ] Derive the recurrence and explain zero return, true zero target and different horizons.
- [ ] Trace a successful and rejected request through code and tests.
- [ ] Describe how deployment, CI, privacy and approval are verified.
- [ ] Discuss a real incident and design a next feature without overstating readiness.
- [ ] Complete a timed mock interview. Ask for one question at a time, answer before looking at the bank, and score accuracy, depth, communication and evidence separately.

## Mock interview prompt

Use the public source and this handbook to conduct a project-based mock interview for a senior Python, backend or Forward Deployed Engineer role. Ask one question and wait. Start with the stakeholder problem, then cover request handling, financial arithmetic, frontend state, architecture, debugging, security, deployment and evidence. Score technical accuracy, depth and communication out of 10, identify an unsupported claim if present, and offer a better response with a source reference. Ask follow-ups that require an example from the project. After 50 questions, summarize strengths and high-priority revision topics.
