# Independent financial validation

**Result:** Locally verified against the approved 25× guest-first contract. Independent human or domain-expert confirmation remains pending where the release threat model requires it.

The [reference regression](../../tests/test_independent_review.py) uses 100 significant digits, annual powers and the closed-form ordinary-annuity factor. It derives the effective monthly rate with log and exponential. The application uses a 65-digit Decimal context and a month-end recurrence. This checks the engine with a different method and working precision. In addition to the ten valid stored cases, six independent cases cover near-zero positive and negative rates, −90% return with contributions, both directions of half-even rounding ties, and zero horizon under negative return. Also check all three scenario overrides using independent expected outputs for both sides. Invalid cases exercise the HTTP boundary.

| Scope | Result |
| --- | --- |
| Baseline heuristic | Required corpus is 25 × annual spending at retirement. The baseline remains distinct from optional drawdown. |
| Compounding and timing | End-of-month contributions, effective monthly return and age-derived months agree with the reference. Zero rate sums contributions and zero horizon leaves only opening savings. |
| Zero targets | Genuine zero has null funding ratio. FIN-010 keeps 188361.86% when the positive target publishes as ₹0.00. The UI design instructs the display to say “Less than ₹0.01”. |
| Precision | Independent checks match each published decimal result. Exact money stays in strings on the API and UI. Tax, fees, pension entitlements and volatile returns are excluded. |
| Comparisons | One supported override per request. No-op changes are rejected. Age changes retain both horizons without a nominal cross-date delta. |

The synthetic FIN-001 result is **₹5,89,49,977.83 projected**, **₹7,61,35,765.40 target**, **77.43% funded**, and **₹1,71,85,787.57 shortfall** over 34 years. Values use future rupees at age 60. This is an educational estimate based on stated assumptions.

See the [approved financial methodology](../financial-calculation-specification.md) and [release checklist](../release-checklist.md).
