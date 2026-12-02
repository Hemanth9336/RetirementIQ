# Frontend deep dive

[main.tsx](../../frontend/src/main.tsx) contains the guest application. Controlled inputs keep text in React state while a guest types, including incomplete values. [finance.ts](../../frontend/src/finance.ts) supplies types, the synthetic example and normalization. Submission builds an API-oriented payload. Display formatting groups INR through text formatting. Chart rendering converts the decimal strings to BigInt paise, normalizes each bar against the larger amount, then converts only the bounded relative percentage to Number. Exact textual metrics remain available.

A successful projection captures the submitted baseline independently of edits to the live form. The comparison posts that baseline plus a change. A new baseline clears the old comparison. Busy state inhibits overlapping visible submissions. Error state and field feedback are distinct from network or waking errors. A request uses `cache: 'no-store'` and a 75-second abort signal. Failures keep the form intact so the guest can retry.

| Concern | Implementation and trade-off |
| --- | --- |
| Validation | Frontend feedback helps before submitting. API repeats all enforcement for clients that bypass UI. |
| State | React state intentionally disappears on reload. It avoids storing sensitive inputs but excludes saved plans. |
| API origin | Vite build variable sets the public backend; local Vite or Nginx can proxy relative endpoints. |
| Accessible UX | Labels, field errors, skip link, live feedback and text metrics supplement the chart. A manual keyboard spot check is narrower than accessibility certification. |
| Responsive design | Layout stacks on mobile. Hosted 1440 and 390 px checks confirmed readable charts and no horizontal overflow. |
| Architectural growth | Small cohesive app modules are sufficient now. Extract a feature component only when it makes behavior easier to isolate and test. |

Practice by tracing one valid click and one age-order error in DevTools on localhost. Verify request headers without logging or copying private input. Inspect [frontend helper tests](../../frontend/src/finance.test.ts), [browser tests](../../frontend/e2e) and [hosted screenshots](../screenshots/hosted).
