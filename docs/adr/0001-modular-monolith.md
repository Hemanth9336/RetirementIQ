# ADR 0001 Modular monolith and same-origin delivery

Status: Proposed

## Context and decision

Bundle the SPA and FastAPI in one application image. Organize backend services by product capability.

## Alternatives considered

Microservices offer independent scaling and releases, but add network failure modes, distributed authorization, observability overhead and delivery coordination. A flat monolith starts quickly but makes financial and security boundaries hard to verify. Separately hosting the SPA can improve independent delivery but adds deployment and cross-origin configuration.

## Consequences and verification

The solo MVP can release and roll back one application artifact. Modules share a deployment and scaling unit. Revisit separate services only if measured scaling or independent release needs warrant the overhead.
