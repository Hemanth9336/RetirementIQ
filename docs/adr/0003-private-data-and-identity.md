# ADR 0003 Owner-scoped storage and conditional identity

Status: Proposed

## Context and decision

Use PostgreSQL and SQLAlchemy with owner-scoped queries, transactional deletion, separate migration privileges, and immutable scenario snapshots. Prefer a managed identity provider for end-user sign-in if private P0 is approved. Keep guest data transient.

## Alternatives considered

Custom passwords and recovery maximize control but increase security and operational work. PostgreSQL row-level security could add defense in depth but introduces role and pooling complexity. Guest-only delivery avoids private data operations at the cost of saved work.

## Consequences and verification

Private scope requires explicit provider and retention decisions and cross-owner tests. App-level ownership is mandatory regardless of later database controls.
