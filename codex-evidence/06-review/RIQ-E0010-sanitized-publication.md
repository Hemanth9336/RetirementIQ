# RIQ-E0010 Sanitized publication candidate

- Evidence ID: RIQ-E0010
- Lifecycle stage: Review and publication preparation.
- Actual model and reasoning effort: Unverified.
- Task: Prepare a separate publication history with approved privacy and licensing changes. Preserve the canonical project.
- History: Replayed eight chronological milestones from tracked snapshots into a fresh repository. Preserved commit messages and dates. Used the verified GitHub account identity and its documented ID-based no-reply address. Replaced workstation and private commit references in documentation. Stored the original-to-sanitized mapping privately outside this checkout.
- Audit: Compared replayed application source and tests with canonical blobs. Differences before publication documentation were confined to privacy redactions in nine documentation/evidence files. Verified the fresh history contains no original commit objects, private refs, or remotes.
- Licensing: Added MIT for original project material and documented upstream dependency terms. See the [license review](../../docs/reviews/publication-license-review.md).
- Local verification: Pytest 46, Vitest 2, Chromium 6. Clean npm install, strict TypeScript, Vite build and Docker liveness, readiness and FIN-001 all passed in the sanitized checkout.
- Challenge gate: The organizer's public challenge page does not describe whether sanitized Git history is accepted. Obtain the official submission instructions or written organizer confirmation before publishing.
- GitHub and Render: Authenticated destination lookup returned 404. No repository was created or pushed. No hosted Actions run or Render eligibility check was completed. No resources or billing were created.
- Status: RELEASE BLOCKED.
