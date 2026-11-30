# ADR 0002 Pure versioned financial engine

Status: Proposed

## Context and decision

Place projection formulas in a deterministic Python domain module with explicit inputs. Return typed decimal outputs and model version. Keep the 25× baseline and isolate any future drawdown model.

## Alternatives considered

Calculating in React duplicates authority. Database functions couple finance to storage. AI calculation sacrifices reproducibility. A remote engine adds deployment and network costs.

## Consequences and verification

Reference tests run without HTTP, PostgreSQL or credentials. Changes require versioning support and independently derived fixture updates.
