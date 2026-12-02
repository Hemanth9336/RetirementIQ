# Deterministic financial engine

RetirementIQ estimates what a guest could accumulate before retirement and compares it with an illustrative spending target. With current age `a` and retirement age `r`, the horizon is `y = r − a` years and `12y` months. Return and inflation are decimal fractions in the API, such as `"0.10"` for 10%.

| Step | Formula and meaning |
| --- | --- |
| Monthly growth | `g = (1 + annual_return)^(1/12)`. Monthly rate is `g − 1`. |
| Corpus | Starting balance is existing retirement savings. Each month uses `B_next = B*g + contribution`. The current balance grows before the end-of-month contribution. |
| Closed form | When `g ≠ 1`, `B_n = S*g^n + C*(g^n − 1)/(g − 1)`. When `g = 1`, `B_n = S + C*n`. The recurrence handles both without division. |
| Expenses | `monthly_today*(1+inflation)^y`, then multiply by 12 for annual expense. |
| Target, ratio and shortfall | Target is 25× annual expense. Ratio is `100*corpus/target` for a positive raw target. Shortfall is `max(0,target−corpus)`. |
| Annual series | Optional API result uses first completed year through retirement. Entries are nominal at each year end. |

The [engine](../../backend/finance.py) uses a fresh 65-digit local Decimal context, half-even and paise output. It displays monthly rate to 12 decimal places. The supported horizon is at most 82 years. A zero horizon has no growth or contributions, and an empty annual series. Valid negative return still yields a positive growth multiplier below one. Zero input expenses give a true zero target and null ratio. A positive target that rounds to zero still gets a ratio. Signed zero is normalized. Monetary inputs have at most two decimals and rate strings at most six fractional digits. Domain bounds and input limits are in the contract.

FIN-001 expects 408 months, ₹2,53,785.88 monthly expenses, ₹30,45,430.62 annual expenses, a ₹7,61,35,765.40 target and ₹1,71,85,787.57 shortfall. Age 61 yields ₹6,50,33,083.66 in savings. Tests use independently derived values and an independent closed form. Count each eligible balance once and enter only future new contributions. The heuristic excludes cash flows such as fees, taxes and pension, variability and post-retirement spending duration. A separate drawdown model would require explicit assumptions and approval.

[Financial specification](../financial-calculation-specification.md) · [Fixtures](../../tests/fixtures/financial-calculation-reference.json) · [Independent validation](../reviews/financial-validation.md)

## Reproduce the timing choice

Trace `_advance_year` in [finance.py](../../backend/finance.py):

```python
for _ in range(12):
    balance = balance * growth + contribution
```

Try a zero-return, one-year calculation without the API. The recurrence adds exactly 12 contributions. Then change the annual return to a valid negative assumption and verify that the growth multiplier stays positive. At the approved extreme ages, the recurrence does at most 984 monthly steps per projection. In an interview, explain that the closed form is an independent oracle, while the recurrence naturally handles the zero-rate branch and supplies the annual time points.
