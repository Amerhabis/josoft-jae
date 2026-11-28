---
description: Independently audit the final JAE diff and stop at human Gate 2
---

1. Read mandatory context, frozen contracts, completed task queue and all wave verification evidence. Stop if a wave is unverified or the audited revision is ambiguous.
2. Assign the independent security/QA auditor to the full base-to-head diff. Review secrets without exposing values, authentication, RLS/RBAC, injections, rollback, ownership and constitutional compliance.
3. Re-run the verification matrix and trace UI or entry point → API → service → DB across success, denial and failure paths. Record exact revision, commands and evidence.
4. Issue APPROVED or REJECTED (VETO) in `01-AUDIT-FINDINGS.md` through the orchestrator. For a veto, create precise remediation tasks for responsible owners; do not silently patch production code during sign-off.
5. HARD STOP: after APPROVED, ask the human in report_language to approve merging the audited commit. Record actual Gate #2 evidence in the queue. Only the human merges; changed commits require renewed audit and approval.
