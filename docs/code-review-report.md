# RetirementIQ repository code review

Reviewed public main at ba8e4f525da0ff48423e2d822734266f8f13b15d and the guest financial application at aa1f149c27a462b2687adcf0e93b0865c13e8e3b. No critical or high application defect was confirmed in this pass. Review findings describe limited evidence and residual risks.

| Severity | Finding and evidence | Impact and disposition |
| --- | --- | --- |
| Medium | frontend/src/main.tsx:24 decodes successful JSON into the caller's TypeScript type without runtime response validation. Backend schemas and integration tests check the normal response. | A version mismatch or malformed successful upstream response can reach rendering. Verify deployed API alignment and recovery before release. Runtime decoding remains maintenance unless a release defect is reproduced. |
| Low | backend/finance.py:109 creates an immutable-input copy per comparison; backend/api.py:199 exposes only the approved single-change guest contract. | Optional annual data remains compatible with default clients. Keep the independent financial oracle and default-shape regressions as contract gates. |
| Low | frontend/src/main.tsx:75 uses a visual corpus chart with metric text as the equivalent. The two Vitest cases cover formatting and conversion. | Existing browser coverage is useful but isolated chart and component verification remains limited. See the accessibility review. |

The financial engine uses end-of-month contributions, Decimal working precision and output-only rounding. The 25× target and annual nominal series remain covered by independent fixtures and an annuity oracle. The pinned dependency files and source entry points have no database, authentication, Azure or paid API runtime dependency. The Render Blueprint selects free hosting and disables auto-deploy. Human sign-off and actual workspace eligibility remain pending.

## Pull request review handoff

GitHub authentication verified as Hemanth9336. The local and remote branch inventory contains main and the public repository returned no pull requests. No head branch or approved pull request exists for an authentic @codex review. Integration availability remains unverified. This is a local Codex review.

If validated remediation needs review, use a focused codex/review-remediation branch from current main. Proposed title: **Verify hosted guest response compatibility and privacy**. A PR should cite FR-02 through FR-04 and NFR-02 through NFR-05, list only the fixes actually made, include the affected regressions and hosted smoke evidence, and disclose remaining provider and financial gates. Obtain separate publication approval before pushing the branch or posting a review request.
