# RetirementIQ guest user guide

Open the locally running application using the [setup instructions](../README.md#run-locally-on-windows). There is no registration. Begin with **Load fictional example** or enter your own assumptions.

| Field | What to enter |
| --- | --- |
| Current and retirement age | Whole years. Retirement age must be at least your current age. |
| Existing retirement savings | INR already held for retirement. Include each eligible balance once. |
| Monthly contribution | New INR added each month. Exclude transfers and amounts already counted as savings. |
| Monthly expenses | Estimated retirement spending expressed in today's rupees. |
| Annual return and inflation | Annual percentages. Enter 10 for 10%. These are assumptions, not forecasts. |

Choose **Run projection**. The result shows the projected savings at retirement, the estimated target, the percentage of that target covered, and any positive gap. The funding ratio is a comparison with the target, not a probability of success.

### Worked example

Load the fictional example: age 26, retirement at 60, ₹5,00,000 already saved, ₹15,000 contributed each month, ₹35,000 in monthly expenses, 10% annual return and 6% inflation. The verified model uses 34 years and reports:

| Result | Amount |
| --- | ---: |
| Projected corpus | ₹5,89,49,977.83 |
| Required corpus | ₹7,61,35,765.40 |
| Monthly expenses at retirement | ₹2,53,785.88 |
| Funding ratio | 77.43% |
| Shortfall | ₹1,71,85,787.57 |

These amounts are in nominal rupees at retirement. The input expenses are in today's rupees.

Under **Input to change**, select retirement age, monthly contribution or inflation. Enter one different value and choose **Run comparison**. Changing retirement age changes the valuation date, so each result displays its own future-rupee basis. To clear the current session, reload the page. This returns to the fictional defaults and clears prior results. When the service is unavailable, use the on-screen retry after the backend is ready.

Use the [methodology guide](financial-methodology-guide.md) to understand what the estimate covers. RetirementIQ does not execute investments, provide personalized advice or guarantee outcomes.

## Open the educational preview

Use the [live calculator](https://retirementiq-web.onrender.com) with the fictional example. The free backend may need time to wake after inactivity. Keep the form open and retry if it offers a retry message. Use [Swagger](https://retirementiq-api.onrender.com/docs) only with fictional profiles when demonstrating the API. [Desktop screenshot](screenshots/hosted/desktop.png) · [Mobile screenshot](screenshots/hosted/mobile.png)
