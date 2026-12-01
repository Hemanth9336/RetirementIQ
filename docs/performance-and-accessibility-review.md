# Performance and accessibility review

Measured locally on Windows with Python 3.12, a synthetic FIN-001 profile, a contribution-change comparison, five warm-ups and 50 measured calls per operation. The annual comparison used FastAPI TestClient in-process. Summary values are illustrative and exclude public network and cold-start costs.

| Measurement | Result |
| --- | --- |
| Baseline financial engine | Median 0.496 ms; p95 0.638 ms |
| Annual comparison API | Median 11.737 ms; p95 15.180 ms |
| Comparison JSON request | 287 bytes, below the 8 KiB cap |
| Candidate Vite asset output | 484.10 kB JS / 151.87 kB gzip and 6.64 kB CSS / 2.25 kB gzip from the recorded Linux candidate build |

Backend RSS, browser rendering timing and hosted latency were not measured in this pass. The timings are not evidence of Render capacity. No optimization was made.

The published Chromium checks cover 360, 768 and 1440 px layouts, keyboard-only guest use and failure recovery. frontend/src/main.tsx:149 announces busy status and line 156 associates hints and errors with form controls. At line 75 the chart is hidden from assistive technology and the same corpus metrics are shown in text. A comprehensive assistive-technology audit remains open.

The frontend already uses a 75-second bounded fetch timeout and a manual retry that preserves inputs. In hosted smoke, measure a warm request and a cold request after normal idle, check that the wait message and recovery work, and record workspace resource use. Do not add keep-alive traffic.
