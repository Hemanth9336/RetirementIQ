# ADR 0004 Azure release topology and optional AI adapter

Status: Superseded for guest-first P0 by the [approved zero-cost Render strategy](../deployment-strategy.md). Azure remains a historical alternative.

## Context and decision

Use Azure Container Apps revisions, external PostgreSQL, runtime secret references, and sanitized Application Insights telemetry. Isolate OpenAI behind a restricted, optional adapter.

## Alternatives considered

VM hosting adds patching and operations. Kubernetes adds cluster management. A separate AI service could isolate scaling but is unnecessary for an optional low-volume dependency. Making AI part of the projection flow would jeopardize determinism and availability.

## Consequences and verification

Deployment needs networking, identity and budget validation. Staged smoke and rollback proof are required. AI outages do not affect the core simulator.
