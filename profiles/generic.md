# Generic Stack Profile

## Discover before prescribing
Read dependency manifests and lockfiles, build scripts, directory boundaries, migrations and CI configuration. Identify language/runtime versions, framework, package manager, persistence, test runner and production entry point. Do not execute install hooks or open environment files during discovery. Record exact commands from the repository rather than assuming npm, pytest or a particular framework.

## Boundaries
Map entry point → validated transport → domain service → repository/query. Separate feature ownership and stable shared contracts. Keep domain logic independent of presentation and storage frameworks. Use dependency injection at boundaries when it improves testability; avoid global mutable request state. Prefer small coherent modules over generic abstraction layers without demonstrated reuse.

## Contracts and failures
Validate untrusted inputs and external responses. Define explicit success/error shapes, stable error codes and transaction boundaries. Version breaking contracts and include backward compatibility in the RFC. Apply authorization at server-side boundaries, least-privilege persistence and safe default-deny behavior. Prevent sensitive payloads from entering logs.

## Verification
Build a matrix for typecheck, lint/format, tests, clean production build and E2E linkage. Detect actual project commands and working directories. If a check is inapplicable, record why; lack of a configured tool alone does not prove correctness. Exercise success, invalid input, access denied and dependency failure paths. Link each contract to its implementation and verification evidence. Do not add dependencies or replace the existing toolchain without approved architectural need.

## Stack-specific adoption
Combine with narrowly relevant profiles. Resolve contradictory conventions in the RFC before implementation. Profile guidance never overrides the constitution, exclusive file ownership or human approval gates.
