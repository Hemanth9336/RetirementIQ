# RIQ-E0025 Educational preview policy

On 2026-12-02 IST the owner explicitly adopted the limited v1.0.0-rc.1 release policy. [ADR 0006](../../docs/adr/0006-educational-preview-release.md) records the external source check and boundaries. Added visible landing and methodology disclosures and mobile browser assertions. Financial engine, assumptions, fixtures and API were preserved. Actual model and reasoning are unverified. Human financial sign-off is pending. Organizer eligibility and Render workspace access remain separate checks.

Initial hosted CI surfaced new high-severity node-tar advisories in Tailwind's build dependency. The targeted override selects tar 8.0.5 for @tailwindcss/oxide on Node 22. Clean npm install, the CommonJS extract import, audit, two Vitest cases and the TypeScript/Vite build passed locally. The CI gate remains unchanged. [Initial run](https://github.com/Hemanth9336/RetirementIQ/actions/runs/46912256993)
