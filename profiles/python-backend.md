# Python Backend Profile

## Scope
Apply to FastAPI, Django, background jobs and CLI services after detecting actual versions and tooling. This profile describes target application standards; the JAE CLI itself remains standard-library-only. Do not introduce FastAPI, Pydantic or pytest into a project solely because this profile is active.

## Layering
Keep routes, Django views and CLI commands thin: parse, validate, authorize, call a service and map typed outcomes. Place domain decisions in services; isolate ORM/query access in repositories. Define explicit transaction ownership, domain exceptions and transport error mapping. Avoid broad catch-and-ignore blocks, shared mutable request state and import-time side effects.

## Validation
Where Pydantic v2 is in use, define boundary models with explicit field constraints and deliberate extra-field/coercion policies. Use v2 validation/serialization methods such as `model_validate` and `model_dump`; migrate v1 APIs only in approved scope. Use strict validation where coercion would conceal invalid business input. Keep ORM objects and internal errors out of public responses. In Django, use established forms/serializers and model constraints rather than adding a second competing validation system. [Pydantic migration reference](https://pydantic.dev/docs/validation/latest/get-started/migration/).

## Persistence and concurrency
Create and close DB sessions within request/job scope. Do not share an async session across concurrently running tasks. Keep transactions bounded, roll back on failure and separate network calls from held DB locks. Avoid blocking I/O on an event loop; use compatible async drivers or the framework's supported sync boundary. Parameterize queries and prevent N+1 access with measured eager loading or query consolidation. Use database constraints for invariants that must survive concurrency.

## Operations and verification
Use structured logging with correlation IDs, severity, stable event names and redacted fields. Configure timeouts, graceful cancellation and retry-safe idempotency. Keep settings metadata in `.env.example` without real values.

Use pytest when it is the established runner; retain Django unittest or standard unittest where appropriate. Cover services, repository integration, permission denial, tenant isolation, invalid input and migration recovery using disposable databases. Run configured typechecking, lint/format, tests and packaging/production startup checks. For a CLI, verify exit codes, stderr, machine-readable output and failure behavior as the entry-point equivalent of UI E2E tests.
