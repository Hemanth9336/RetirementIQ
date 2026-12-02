# Interview-ready project explanations

## Spoken versions

**30 seconds**

RetirementIQ is a guest calculator for retirement planning in Indian rupees. I built a deterministic Python backend and a React interface to project savings and compare one scenario. I shipped an educational preview on free Render services and verified the financial results and browser flow.

**60 seconds**

People may have a savings figure without knowing how it compares with inflation-adjusted spending. The guest enters seven values and compares one change. A pure Decimal engine compounds contributions and uses a 25× expense benchmark. I reduced the first design to stateless P0 to protect privacy and meet a ₹0 constraint. Fixtures, Docker and CI make the result reproducible. Independent professional review remains pending.

**Two minutes**

Describe the problem, then walk through the age-26 FIN-001 projection and age-61 comparison. Explain why different-horizon labeling matters. Sketch React → FastAPI → Decimal. Close with 109 test cases, the known-good revision and the limits of free hosting.

**Five minutes**

Add schema validation, zero-return recurrence, paise rounding, versioned annual responses, immutable baseline, exact CORS, per-request IDs, public-history hygiene, Compose and the manual Render rollout. Use the [demo script](../submission-demo-script.md) to sequence the narrative.

**Ten minutes**

Draw the context and request flows, describe the planning change and show the verification chain from fixture to CI to hosted response. Discuss provider idle behavior, work conservation and lack of previous hosted rollback. Finish with the design and policy gates for accounts or professional use.

## Role emphasis

| Role | Focus |
| --- | --- |
| Software Engineer | Reproducibility, DTO boundaries, tests and release ownership |
| Senior Python Developer | Local Decimal context, immutable inputs, typed validation and concurrency |
| Backend Engineer | ASGI, safe HTTP errors, resource limits and compatible contracts |
| Full Stack Engineer | Guest UX, percent conversion, ephemeral state, chart and browser behavior |
| DevOps Engineer | Pinning, Docker Compose, build audit, CI and rollback evidence |
| Forward Deployed Engineer | Scope negotiation, data custody, customer-facing explanation and transparent trade-offs |

## Portfolio wording

**Resume summary**

Built and deployed an educational INR retirement simulator with FastAPI, React and deterministic Decimal calculations.

- Implemented an independently tested compounding engine with versioned API responses.
- Delivered anonymous scenarios and responsive charts with financial data kept transient.
- Automated Python, frontend, Chromium, dependency and Compose checks in GitHub Actions.
- Shipped a manual two-service Render deployment and a portable RC1 artifact.
- Recorded architecture trade-offs, release decisions and measured smoke results in public evidence.

**LinkedIn draft**

I built RetirementIQ to compare retirement projections in INR without creating an account. The preview combines a deterministic Python engine, a React UI and a free Render deployment. The public repo includes financial fixtures, CI, a portable release and the Codex-assisted engineering record. The projections are educational.

**Case-study pivot**

Start with the [verified challenges](09-challenges-and-solutions.md), choose one with a clear trade-off, then show what test or evidence changed your decision. Use the [hosted record](../../codex-evidence/07-ship/RIQ-E0027-hosted-preview.md) for outcome claims.
