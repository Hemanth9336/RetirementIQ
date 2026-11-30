# RetirementIQ problem analysis

## Problem and audience

A working professional in India may know their current expenses and savings yet still struggle to answer a practical question: under these assumptions, will my savings support my planned retirement spending, and which change would make the biggest difference? The proposed primary audience is salaried professionals in early or mid-career who can estimate recurring spending and contributions. Near-retirement workers are a secondary audience for testing comprehension and limitations. See [working personas](user-personas.md).

**Evidence boundary.** This is desk research and product hypothesis development. No interviews, surveys, or hands-on competitor runs were conducted. The named Project Blueprint was unavailable in the standalone repository and original workspace. Confirm alignment with it before finalizing scope.

## Verified context and research hypotheses

| Verified context | Product hypothesis to validate |
| --- | --- |
| EPFO administers distinct provident fund and pension schemes. [EPFO overview](https://epfindia.gov.in/site_docs/PDFs/EPFO_FD/EPFO_Journey.pdf) | Some salaried users may mix up an accumulated balance and a future recurring benefit or count the same asset twice. Provide separate, plain-language input guidance and test it. |
| Official CPI measures price changes in a basket of household goods and services. [MoSPI CPI catalogue](https://esankhyiki.mospi.gov.in/catalogue-main/catalogue?product=CPI) | Users may confuse today's purchasing power with future rupees or assume one inflation rate describes their household. Label the date and units of every amount and allow inflation to vary by scenario. Historical CPI supplies context. A forecast assumption requires separate justification. |
| India's 2020–25 financial education strategy describes national financial literacy assessment and recommends using relatable life events in education. [National Strategy for Financial Education](https://www.rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=1156&UrlPage=) | Plain-language explanations and fictional examples may help users understand corpus, return, inflation, and the planning horizon. The strategy does not establish comprehension levels for this target audience. |

Competing commitments such as loan payments and family support, uncertainty about future costs, and the need to assemble balances from several places are plausible planning barriers. Their frequency and priority among the proposed users remain unverified.

## Existing calculator observations

The following is a narrow review of published fields and outputs. It provides no evidence about adoption, accuracy in use, or the broader market.

| Calculator | Observed strengths and scoped limitations |
| --- | --- |
| SEBI Cost of Delay | Collects expenses and separate inflation assumptions before and during retirement. Compares monthly contributions across start delays. The published comparison varies start timing, so it does not directly answer how changing retirement age or an existing balance changes the same scenario. [SEBI calculator](https://investor.sebi.gov.in/calculators/Cost_of_delay_Calculator.html) |
| SEBI Financial Goal Planner | Models several financial goals, current assets, EPF contributions, and cash flow. Its published form asks for multiple asset-class return and allocation inputs. The effort and comprehension required for first-time users are hypotheses to test. [SEBI planner](https://investor.sebi.gov.in/calculators/financial_goal_planner.html) |

## Proposed differentiation and 30-day scope

- Build one mobile-friendly flow using ages, expected monthly retirement expenses in today's INR, existing retirement savings, planned monthly contribution, and visible assumptions. Provide a fictional example and make editable advanced assumptions easy to find.
- Present projected and required corpus on the same date and money basis, a labeled gap or surplus, and a side-by-side baseline and edited scenario. Compare a single change in retirement age, contribution, or inflation at a time. Disclose what is held fixed.
- Label amounts as monthly or total, today’s rupees or rupees at retirement. Use Indian digit grouping and teach terms in context. Provide a readable text or table equivalent for charts. Test keyboard navigation, mobile readability, and whether error messages identify how to fix inputs.
- Independently test deterministic Python calculations before any release. Treat EPF or NPS balances as user-entered amounts only where usable under the scenario, and document exclusions. Defer automatic scheme entitlements, tax modeling, bank connections, investment recommendations, and stochastic analysis. An optional AI explanation may use verified results if time permits. The core flow works independently of AI.

These are proposed priorities for developer approval. Final formulas, assumption ranges, and sample values belong in the methodology stage.

## Proposed success criteria

These are targets, with measurement pending. Report counts and observed failures from the small usability sample. Any production metrics would require a separate decision.

| Metric | Measurement and target |
| --- | --- |
| First scenario completion | At least 4 of 5 participants complete the fictional baseline without a hint within 5 minutes from task handoff. |
| Results comprehension | At least 4 of 5 explain the gap or surplus, identify the money basis, and say why the projection may change, without prompting. |
| Scenario comparison | At least 4 of 5 change the requested input, find the comparison, and correctly explain the direction of the result without assistance. |
| Calculation verification | Every approved independent reference fixture passes at its documented precision, including edge cases. Identical validated inputs and model version yield identical outputs. |
| Core-flow accessibility | Complete the baseline and comparison by keyboard and at a 360 px viewport without blocked controls or loss of necessary information. |

See the [moderated research plan](user-personas.md#solo-usability-research-plan) for tasks and scoring.
