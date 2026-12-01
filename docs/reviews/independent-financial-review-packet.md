# Independent human financial review packet

**Status** Sign-off pending. Record the candidate SHA, date, reviewer role, outcome, findings and open issues before the owner approves public use for real decisions.

- Review the [financial specification](../financial-calculation-specification.md), [fixtures](../../tests/fixtures/financial-calculation-reference.json), [independent oracle](../../tests/test_independent_review.py) and [REST contract](../api-specification.md).
- Check effective monthly compounding, end-of-month contributions, no growth on the final contribution, zero and negative returns, zero horizon, inflation timing and round-half-even at output. Verify FIN-001 and the unrounded zero-target distinction.
- For each elapsed year, independently compute the corpus using the closed-form annuity from the same initial balance, fixed contribution and return. Compare to both annual series and confirm the final entry equals the matching retirement corpus. An immediate retirement has no annual entries.
- Annual balances are nominal INR at each year-end. They are not inflation-adjusted purchasing power. Inflation adjusts the spending target. Keep retirement-date labels visible and avoid cross-date nominal deltas.
- Review wording around the 25-times-annual-expenses heuristic and its exclusions. Confirm that the app does not present a guarantee, retirement income estimate or drawdown result.
- Record the reviewer outcome and any corrective actions separately from automated test evidence.
