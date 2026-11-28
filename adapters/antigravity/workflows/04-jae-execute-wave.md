---
description: Execute one approved JAE Phase 4 wave and enforce its verification gate
---

1. Read mandatory context and identify the requested wave A, B, C or D. Validate human Gate #1 evidence, frozen contract revision, assigned task paths and all prior wave verification results.
2. Use an isolated `jae/<wave-name>` branch or role-specific worktree. Confirm the canonical board has not changed; stop on conflicting ownership or contracts.
3. Execute only assigned work: A foundation/data/types; B repositories/services/API/auth; C frontend and typed clients; D infrastructure, approved cleanup and docs. Escalate unplanned changes to the orchestrator.
4. Run typecheck, lint/format, tests when present, clean production build and E2E linkage. Capture commands, exit codes, revision and redacted evidence. Mark inapplicable checks only with a specific reason.
5. Submit results for canonical queue reconciliation. A failed applicable check blocks the next wave. Mark tasks done and verification passed only with evidence. Never merge or push to main/master; request the next phase only after verification.
