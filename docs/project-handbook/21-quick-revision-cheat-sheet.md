# Quick revision cheat sheet

**Pitch** Guest-first INR retirement projections and one-change comparisons. Python Decimal engine, FastAPI API, React UI, Docker fallback and public free educational preview.

**Walkthrough** Browser form → shared UI validation and normalization → JSON POST → ASGI guard and Pydantic → immutable Inputs → recurrence → JSON strings → metrics and Recharts.

**Numbers** FIN-001 age 26→60, ₹5 lakh saved, ₹15,000 contributed per month, ₹35,000 present-day expenses, 10% return, 6% inflation. Corpus ₹5,89,49,977.83, target ₹7,61,35,765.40, ratio 77.43%, age-61 corpus ₹6,50,33,083.66.

**Math** `g=(1+R)^(1/12)`. Grow balance then add deposit. Expenses grow by `(1+inflation)^years`; target is 25× annual expenses. Divide only when the raw target is positive. Format paise at the output boundary.

**Security** 8 KiB guarded JSON limit, process-local rolling quota, exact CORS, no-store, safe errors, request IDs, payload-free sample logs, no durable guest data.

**Ship** Static Site + Docker Free on Render. Both deployments from `11032f9`. Auto-deploy and Blueprint sync off. ₹0 snapshot, free idle and quotas. RC1 is portable fallback, no previous hosted deploy.

**Evidence** 101 Pytest, two Vitest, six Chromium in verified CI, plus build, audits and Compose smoke. Deployed results and local video use fictional data. Professional financial sign-off pending.

**Trade-offs** Statelessness avoids data custody but cannot offer saved plans. Decimal accuracy costs CPU. Separate static and compute origins require CORS. Provider free metrics and availability are bounded.

[Bank](17-interview-question-bank.md) · [Hosted checks](../../codex-evidence/07-ship/RIQ-E0027-hosted-preview.md)
