---
name: retirement-financial-validation
description: Verify RetirementIQ baseline and annual results when financial logic or fixtures change.
---

# retirement-financial-validation

Read docs/financial-calculation-specification.md and tests/fixtures/financial-calculation-reference.json. Run python -m pytest tests/test_finance_engine.py tests/test_independent_review.py -q. Compare the results with independent fixed-point fixtures and the closed-form oracle. Check FIN-001, rounding, true zero and the zero-return limit. Report case IDs and observed outcomes. Obtain approval before changing methodology.

Record the actual commands, results, candidate SHA and limitations in the relevant Codex Evidence Pack record. Use verified model and reasoning settings only.
