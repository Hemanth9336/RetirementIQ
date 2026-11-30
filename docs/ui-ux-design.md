# RetirementIQ UI and UX design

**Status:** Proposed. Open the [landing wireframe](wireframes/landing.html) and use the footer index to view all ten screens. These are static HTML/CSS wireframes with synthetic data. Links navigate between screens. Buttons show intended controls and do not submit, authenticate, download, or delete anything.

The design follows the [PRD](PRD.md), [API contract](api-specification.md), [financial calculation specification](financial-calculation-specification.md), and [test strategy](test-strategy.md). It prioritizes a usable guest projection and comparison, with private features deferred. Hide unavailable controls in the guest release.

## Screens and flows

| Screen | Primary flow | Priority and constraints |
| --- | --- | --- |
| [Landing](wireframes/landing.html) | Try as guest → start with a fictional example or enter a profile → see a projection. | P0. Place guest entry first. |
| [Registration and login](wireframes/authentication.html) | Choose sign-in or registration → approved provider → verified return → account or recoverable error. | Conditional P0. Provider handles credentials. Offer the guest route if sign-in is unavailable. |
| [Financial profile wizard](wireframes/profile.html) | Timeline → savings and spending → return and inflation → review → explicitly save or use the inputs. | P0. Allow Back and preserve edits within the current flow. Only signed-in users can save. |
| [Retirement dashboard](wireframes/dashboard.html) | Open a current or saved result → review the modeled funding gap and assumptions → compare or revise. | P1 dashboard. The P0 calculator shows the same essential results. Keep the dashboard empty state actionable. |
| [Projection calculator](wireframes/projection.html) | Enter or review inputs → run projection → inspect estimate, assumptions and limitations → compare or save. | P0. Server supplies all financial projections. |
| [Scenario comparison](wireframes/comparison.html) | Keep baseline → select one supported change → run variant → compare results and horizons. | P0. Show which input changed and what stayed fixed. Omit nominal cross-date deltas. |
| [Educational assistant](wireframes/assistant.html) | Choose approved topic → read an explanation → continue to the simulator. | P1. Current API is topic-only. Curated material remains available on AI failure. Result-context mode awaits approval. |
| [Saved scenarios](wireframes/saved.html) | Sign in → view owned snapshots → reopen or delete. Load next page when available. | Conditional P0. Name-only rename awaits approval. Financial inputs and results remain fixed. |
| [Report](wireframes/report.html) | Open an owned saved scenario → preview assumptions and limits → download PDF. | P2. Single-scenario report is proposed. Comparison export remains open. |
| [Account and privacy](wireframes/settings.html) | Review data controls → choose profile or account deletion → review consequences → reauthenticate where required → confirm. | Conditional P0. Cancel preserves data. Account deletion signs the user out after successful completion. |

After provider return, take the user to an approved same-origin destination and recheck the session. Never transfer guest inputs automatically. A failed comparison preserves the baseline and the pending change. A failed save leaves the form and result intact. A successful save announces the result and exposes an Open link.

## Design system and React implementation

| Area | Design and implementation guidance |
| --- | --- |
| Typography | Inter with system sans-serif fallback. Body 16 px with 1.55 line height, small text 14 px minimum, section headings 20 px, page headings 28–42 px. Use tabular numbers and allow large INR amounts to wrap without truncation. |
| Spacing and layout | Use a 4 px base. Prefer 8, 12, 16, 24 and 32 px increments. In Tailwind these align with `gap-2`, `gap-3`, `p-4`, `p-6` and `gap-8`. Use a single column below 768 px and a two-column form/results split at `md` where it fits. Cap content at 1200 px. |
| Color | Ink `#152438`, muted `#42566C`, surface `#FFFFFF`, canvas `#F4F7FA`, control border `#687D91`, action `#075B55`, danger `#9F251E`, focus `#124F9C`. Map to semantic CSS variables and Tailwind theme tokens. Use text and symbols with color to communicate status. |
| Navigation | Use one page heading, a skip link, landmarks and current-page indicators. Public navigation prioritizes calculator and education. Show saved scenarios and account controls when available. Use a wrapping nav or labeled disclosure on narrow screens. |
| Cards and controls | Use cards for grouped inputs, results and assumptions. Use native buttons, links, inputs and fieldsets. Use one prominent action per task region. Minimum control height 44 px. Show persistent labels with units and concise hints. |
| Charts and tables | For Recharts, start with projected savings versus estimated target on a common zero-based INR axis. Label both values, use distinct fills and text labels, and provide a visible text or table equivalent. Avoid using hover as the sole source of information. When retirement ages differ, label each horizon and present the outcomes separately. |
| Components | Reuse a page shell, field wrapper, validation summary, status message, financial amount, result card, comparison table and confirmation dialog. Keep browser formatting separate from calculation. Connect components to the typed API and preserve server error pointers. |

Target WCAG AA contrast for text. Sampled token pairs meet at least 4.5:1 for text and 3:1 for the listed focus and control-border examples. Interaction and screen reader checks remain planned. At a 360 px viewport put inputs before results in DOM order, keep controls and essential content within the viewport, and stack comparison rows when necessary. Use readable table headers if displaying the comparison as a table. Respect reduced motion and avoid motion-dependent meaning.

## Money and language

Format INR with Indian grouping, for example `₹35,000.00` today and `₹2,53,785.88` monthly at age 60. Keep full decimal strings without converting large amounts to JavaScript Number. Label every monetary value with its timing and basis. Use “in today’s rupees” for purchasing-power inputs and “future rupees at retirement” for nominal outputs. Inflation increases estimated spending in the example, while savings are projected using the return assumption. Publish percentage values with explicit units, including the funding ratio.

Use “estimated target,” “estimated shortfall,” and “modeled surplus.” Explain that the target is a **25× annual spending heuristic**. Use “Less than ₹0.01” for a positive target rounded to zero and “Funding ratio not applicable” for a true zero target and “Balanced to the nearest paise” when a nonzero target and signed gap round to equality. Avoid guarantees, countdowns, unexplained scores, and language that implies investment advice. Display the source assumptions alongside results and reports.

## Interaction and state behavior

| State | Behavior |
| --- | --- |
| Keyboard and focus | Keep focus order consistent with reading order. Use a visible focus ring and native activation. Set focus to the page heading on navigation and to the error summary after invalid submit. In a confirmation dialog, focus Cancel first, contain focus, support Escape to cancel, and restore focus on close. |
| Validation | Validate on submit and after a relevant correction. Give an actionable summary with links to fields. Set `aria-invalid` and connect hint and error text through `aria-describedby`. Keep entered values on screen. |
| Loading | Keep the original result or baseline visible as appropriate. Mark the result region `aria-busy` and announce progress through a polite status region. Prevent repeated submission while a request is active. |
| Empty | Provide a next action for an empty dashboard, result panel or saved list. Offer a fictional example in the calculator. Hide PDF actions when the feature is disabled. |
| Error | Explain what failed and offer retry or return. Retain form data and protect private information in messages. On session expiry, offer sign-in and clearly identify what has and has not been saved. |
| Success | Announce a new projection, save, deletion or download through a status region. On successful account deletion, return to a public screen and clear local private state. |

## Verification and scope decisions

Use E2E-01, A11Y-01 and UX-01 from the [test cases](test-cases.md). Verify keyboard-only and 360 px use, field labeling, alert and focus behavior, large and zero-target amounts, and comparison understanding. Test account deletion only with synthetic accounts. Confirm private P0, display basis across different horizons, account retention wording, AI context and PDF scope before implementing their dependent flows.
