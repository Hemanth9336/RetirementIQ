# How RetirementIQ estimates retirement readiness

The calculator starts with savings already held, then adds new contributions at the end of each month. It converts an annual return into a monthly rate that compounds back to the same annual rate. The last contribution arrives at retirement and earns no additional growth. At zero return the result is existing savings plus all new contributions. At zero horizon no new contributions are counted.

Current monthly spending is increased or reduced by the assumed annual inflation rate until retirement. The target is 25 times the resulting annual spending. This heuristic is equivalent to a 4% initial withdrawal from that target, but it does not model whether withdrawals can be sustained. The funding ratio expresses the projected corpus as a percentage of the target. A true zero spending target has no funding ratio. Display rounding does not create a true zero target.

The [worked guest example](user-guide.md#worked-example) gives verified results from FIN-001. The [calculation specification](financial-calculation-specification.md) explains Decimal precision, round-half-even, edge cases and independent reference fixtures. Annual balance details exposed in the API are nominal rupees at each year-end. Comparisons across different retirement ages use each run's own valuation date.

Returns and inflation are fixed scenario assumptions. The model excludes taxes, fees, pensions, market volatility, irregular contributions, post-retirement spending changes and drawdown. Enter eligible savings only once and separate existing balances from future new contributions. These educational estimates are not personal financial advice or guarantees. The application neither executes investments nor stores guest financial profiles.
