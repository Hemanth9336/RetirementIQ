# Financial calculation specification

**Status:** Guest-first 25× baseline, age-derived horizon, timing, output rounding and zero-target semantics approved. Optional drawdown is deferred. Unspecified parameter defaults and input policy remain open under [PRD D-03 and D-04](PRD.md#approval-decisions-before-implementation). This specification covers FR-01, FR-03, FR-04 and NFR-01.

## Inputs, units and timing

| Input | Unit and proposed inclusive range |
| --- | --- |
| Current age, retirement age | Whole years, 18–100, with retirement age at least current age |
| Existing retirement savings S | INR at valuation, 0 to 1,000,000,000 |
| Monthly contribution C | INR per month, 0 to 100,000,000, constant in nominal terms |
| Current monthly retirement expenses E | INR per month in today's purchasing power, 0 to 100,000,000 |
| Effective annual accumulation return r | Decimal fraction, −0.90 to 0.30 |
| Effective annual pre-retirement inflation i | Decimal fraction, −0.10 to 0.25 |

Rates are effective annual values. Convert UI percentage values once, so 10% becomes 0.10. Accept finite plain decimal inputs, with up to two fractional digits for money and six for rates. Reject invalid precision, out-of-range values, missing required values, and non-finite values with field errors. Both effective rates must exceed −1. The proposed narrower bounds limit workload and output size. They are technical limits, with no implication about expected or suitable rates. Proposed baseline version is `baseline-25x-v1`.

Valuation is time zero. Use whole years Y = retirement age − current age, with N = 12 × Y months. Existing savings compound for N months. Contributions enter at month-end after that month's growth. The final contribution enters at retirement and earns no growth. Use fixed rates and no calendar-day accrual. Retirement duration has no effect on the baseline.

## Baseline formulas

1. Compute monthly effective return m = (1 + r)^(1/12) − 1.
2. Compute projected corpus P = S × (1 + m)^N + C × ((1 + m)^N − 1) / m when m ≠ 0. At zero return, P = S + C × N. An equivalent month-end recurrence starts at S and applies B[t] = B[t−1] × (1 + m) + C. It avoids division and cancellation near zero. At N = 0, P = S.
3. Compute monthly expenses at retirement M = E × (1 + i)^Y. Annualize with A = 12 × M. Zero inflation preserves expenses. Negative inflation reduces them for a positive horizon.
4. Compute required corpus R = 25 × A. **Label this the 25-times-expenses heuristic.** It is equivalent to an initial withdrawal equal to 4% of the target. It provides a simple benchmark and carries no guarantee of sustainability or applicability to Indian market conditions. For historical context on the withdrawal-rate approach, see [Bengen’s historical withdrawal-rate study](https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf).
5. Compute funding ratio F = 100 × P / R in percentage points for R > 0. Preserve ratios above 100%. Evaluate zero against unrounded R. For a positive R that rounds to INR 0.00, keep the ratio and display “Less than ₹0.01.” When R = 0, return null and display “Not applicable — zero expense target,” even when both P and R are zero.
6. Compute shortfall = max(0, R − P). For the signed funding position use P − R on the same valuation date and money basis. A zero target yields zero shortfall and should be labeled explicitly. When comparing retirement ages, label each scenario's date and omit nominal monetary deltas across different retirement dates unless an approved common basis is applied.

Valid negative returns compound savings and contributions using a positive growth factor below one. At retirement age equal to current age, expenses receive no inflation uplift and no contributions occur. Reversed or fractional ages are rejected. Do not clamp extreme inputs or return partial projections. Bound the horizon to 984 months with the proposed age limits. Support large outputs as decimal strings, including values above signed 64-bit integer capacity in paise.

## Precision and reproducibility

Use Python Decimal with an explicit context of at least 60 significant digits for approved ranges. Calculate the 12th root under that context and preserve the full working rate. Avoid binary floating-point money and intermediate rounding. For public results use round-half-even to INR 0.01 and 0.01 percentage points for the funding ratio. If the monthly rate is published, serialize the decimal fraction to 12 fractional digits. Keep money and percentage precision through serialization, using decimal strings. Independent rounding may cause displayed annual expenses to differ from 12 times the displayed monthly amount. Let the full-precision values drive formulas. If the gap or surplus rounds to zero, display “Balanced to the nearest paise” unless the target is zero.

Freeze calculation version, timing and decimal settings for reproducible results. Verify independent reference fixtures at published precision and reject unsupported cases explicitly. Treat future methodology changes as version changes so saved scenarios remain interpretable.

## Preventing double-counting

- Existing savings is the eligible balance already held at the valuation date. Contributions include only future new inflows. Exclude past deposits reflected in the balance.
- Enter either a combined eligible balance or its distinct components. Never add the combined figure to the same holdings listed separately. Apply the same rule to combined and itemized contributions.
- A transfer between modeled accounts changes where the money is held and contributes no new cash. Reinvested growth is already represented by the return assumption.
- Include employer or personal EPF/NPS amounts only once and only to the extent available under the scenario. Keep recurring pension benefits outside the baseline. Do not count a restricted lump sum as available cash or count the same benefit both as a balance and as income. A single aggregate input cannot detect overlap, so show clear input guidance.

## Proposed separate drawdown model

Keep the 25× heuristic as the baseline. A separate, optional deterministic model can estimate the corpus needed to fund a finite number of withdrawals. Use an explicit planning end age based on the user's life expectancy assumption, strictly greater than retirement age. Obtain approval for its supported age and rate bounds before implementation. The planning age is a scenario input and carries no mortality prediction.

At retirement, set D = 12 × (planning end age − retirement age). Start with baseline monthly expenses M. Assume the first withdrawal is one month after retirement. Withdraw M per month during year one and step that amount by the annual post-retirement inflation rate j at the start of each subsequent retirement year. For month t from 1 through D, W[t] = M × (1 + j)^floor((t − 1)/12). For post-retirement annual effective nominal return q > −1, convert to a monthly factor g = (1 + q)^(1/12). Required corpus equals the sum of W[t] / g^t over all withdrawal months. Assume no bequest and a zero terminal balance. At zero return, sum the withdrawals directly. No singular case arises when return and inflation match. Valid negative returns visibly increase the discounted cost relative to zero return for the same withdrawals.

Illustration: retire at 60, plan through 62, spend INR 1,000 monthly initially, apply 10% annual post-retirement inflation, and assume zero post-retirement return. Required corpus is 12 × INR 1,000 + 12 × INR 1,100 = INR 25,200. The baseline target for that initial spending remains INR 300,000. Present the drawdown result separately with its duration and assumptions.

## Independently derived examples and fixtures

[Reference fixtures](../tests/fixtures/financial-calculation-reference.json) contain baseline normal, boundary, and error cases and a separate proposed drawdown group. For the baseline examples, reference values were generated with 65-place fixed-point arithmetic, finding the monthly factor by bisection and accumulating each month. A separate closed-form calculation cross-checked the corpus and target for every successful baseline case. The [pure engine tests](../tests/test_finance_engine.py) exercise the independent successful fixtures without HTTP. The API tests exercise the invalid fixtures.

| Reference | Scenario | Projected corpus | Required corpus | Funding ratio | Shortfall |
| --- | --- | ---: | ---: | ---: | ---: |
| FIN-001 | Blueprint, age 26 to 60, INR 500,000 saved, INR 15,000 monthly contribution, INR 35,000 monthly expenses, 10% return and 6% inflation | INR 58,949,977.83 | INR 76,135,765.40 | 77.43% | INR 17,185,787.57 |
| FIN-002 | 12 months, INR 100,000 saved, INR 1,000 monthly contribution, INR 1,000 monthly expenses, zero rates | INR 112,000.00 | INR 300,000.00 | 37.33% | INR 188,000.00 |
| FIN-003 | 12 months, INR 100,000 saved, no contribution, INR 1,000 monthly expenses, −10% return and zero inflation | INR 90,000.00 | INR 300,000.00 | 30.00% | INR 210,000.00 |
| FIN-004 | 12 months, INR 1,000 saved, no contribution, zero expenses and rates | INR 1,000.00 | INR 0.00 | Not applicable | INR 0.00 |

The blueprint example spans 34 years or 408 months. Its monthly effective return is about 0.797414%, and estimated spending at retirement is INR 253,785.88 monthly or INR 3,045,430.62 annually.

## Annual growth projection

The standalone engine can return the nominal corpus at each completed accumulation year, starting at year one. It uses the same end-of-month contribution rule and full-precision monthly growth as the baseline. Round each displayed amount independently to paise without feeding rounded amounts back into the calculation. A zero horizon returns an empty series. The existing v1 response remains unchanged.

## Limitations

The 25× target is an expense-based heuristic. Its implied initial withdrawal rate does not establish an approved retirement income estimate from the projected corpus. A retirement income estimate and the separate drawdown model require approved withdrawal, duration and post-retirement assumptions.

Taxes, investment fees, and transaction costs are excluded explicitly. An input return can reflect the user's own net assumption if it is labeled consistently. Pension or annuity payments, EPF/NPS entitlement and tax rules, irregular contributions, changes in spending, and medical shocks are not modeled. Inflation is an assumption about future spending, with no forecast of individual expenses. Constant returns hide volatility, sequencing, and the risk of outliving a finite modeled horizon. Neither model predicts future outcomes or recommends an investment.
