---
description: Freeze JAE Phase 3 contracts and exclusive ownership after human approval
---

1. Read the mandatory context and verify Gate #1 against actual human evidence and the approved RFC revision. Stop on stale, missing or rejected approval.
2. Have an authorized implementer create `jae/refactor-<slug>` from the agreed clean base. The orchestrator remains restricted to board writes.
3. Define ordered DB migrations and rollback/restore scripts, shared types/validation paths, exact API requests/responses/errors and the E2E traceability matrix in `03-CONTRACTS.md`.
4. Assign literal exclusive owned_paths and stable contract_refs to every queue task. Check parent/child directory overlaps and dependencies. Record acceptance criteria and verification commands.
5. Review compatibility and recovery evidence, identify the freeze revision and mark contracts frozen only when complete. No Phase 4 implementation before the freeze. Destructive operations require separate environment-specific approval.
