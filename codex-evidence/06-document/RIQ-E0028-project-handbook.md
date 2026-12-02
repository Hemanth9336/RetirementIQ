# RIQ-E0028 — Project handbook and interview preparation

On 2 December 2026 IST, the owner requested a beginner-to-advanced handbook and project-based interview preparation in the existing public RetirementIQ repository. The owner also asked to align submission and handoff materials with the deployed educational preview.

The [handbook](../../docs/project-handbook/README.md) has 22 numbered chapters and an index. The [consolidated guide](../../docs/RETIREMENTIQ-COMPLETE-PROJECT-GUIDE.md) brings the total to 24 new handbook documents. The [question bank](../../docs/project-handbook/17-interview-question-bank.md) contains 154 distinct answered questions. The [design exercises](../../docs/project-handbook/18-system-design-interviews.md) describe 15 hypothetical expansions separately from the deployed system. The [challenge case studies](../../docs/project-handbook/09-challenges-and-solutions.md) document eight observed engineering challenges. The handbook contains 20 diagrams.

- Read Git history, current sources, dependency manifests, workflow, release, approved PRD and ADRs, technical reports, prior evidence and hosted verification records.
- Wrote the handbook, linked it from README, and updated architecture, user, operations and submission documentation. Public docs use fictional numerical examples and public links only.
- Used PowerShell and Git/GitHub CLI for repository, release and CI verification; Python for relative links, counts and text checks; Playwright Chromium and Mermaid for parse-and-render verification. Checked 458 internal file-link occurrences across the handbook and affected public docs. Parsed and rendered all 20 handbook diagrams and two existing architecture diagrams.
- Repeated local regression checks against the existing Python 3.12 environment and healthy Compose services. Pytest passed 101 cases with one dependency deprecation warning; Vitest passed two; TypeScript/Vite and local Compose smoke passed.
- The default shell Python did not include Pytest. Switching to the existing project Python 3.12 environment resolved it. A Windows command-length limit required writing the question bank in bounded chunks.
- A local synthetic transport failure displayed the recovery message, preserved the form and passed on retry. The first assertion looked for the wrong wording and was corrected against the client source. This is a local failure simulation.
- Deployed application revision `11032f9d3d9831f4300458fdc5ee09f8a21f1fc5` remained unchanged. The original published [educational RC1](https://github.com/Hemanth9336/RetirementIQ/releases/tag/v1.0.0-rc.1) is preserved.

Model and reasoning were unverified. The handbook is educational and independent human financial sign-off remains pending for professional or real-decision use. Submission still requires the organizer's cohort-specific details and the owner's final confirmation.
