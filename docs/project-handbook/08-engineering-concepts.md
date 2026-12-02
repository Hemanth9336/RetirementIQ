# Engineering concepts through this project

| Concept | Concrete example | Interview angle |
| --- | --- | --- |
| Separation of concerns | Pydantic speaks JSON and the financial engine speaks typed values. | How would you reuse the engine in a batch calculator? |
| Immutable domain data | Frozen `Inputs` and `replace` isolate the variant. | What would shallow immutability miss if a mutable list were added? |
| Determinism | A local Decimal context prevents external rounding state from changing results. | What exactly is deterministic: values or request identifiers? |
| DTO and bounded contracts | API schemas separate monetary strings, integer ages and scenario tags. | How would you evolve the format without breaking consumers? |
| Defensive validation | UI usability and server enforcement address different trust boundaries. | Where would malformed JSON fail? |
| Observability | Correlation IDs link requests to metadata logs. | Which fields help debug latency without exposing values? |
| Stateless processing | Guest data can stay transient and each compute request has its own inputs. | What still changes in memory when rate limiting is enabled? |
| Fail fast | Configuration validates on construction and fails safely on invalid origin. | How would you distinguish startup failure from an idle API? |
| Reproducibility | Lockfiles, pinned runtime requirements and independent fixtures stabilize builds. | What is still nondeterministic even with pinning? |
| Progressive scope | Avoided storage, runtime AI and service orchestration while solving the main problem. | What usage data would justify expanding scope? |
| Expand without breaking | Optional annual query leaves default response unchanged. | What contract tests catch accidental fields or changed rounding? |
| Recovery | A known revision and release checksum are retained independently of provider state. | How is portability different from high availability? |

[Architecture](04-system-architecture.md) · [Engine](06-financial-engine.md) · [System design drills](18-system-design-interviews.md)
