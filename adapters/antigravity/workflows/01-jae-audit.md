---
description: Run the read-only JAE Phase 1 X-Ray and severity-ranked audit
---

1. Read `.jae/manifest.json`, constitution, protocol, all six roles and active profiles. Use report_language for reports. Do not read real environment files or credentials.
2. Inventory source, manifests/lockfiles, schemas/migrations, API routes, pages and infrastructure. Inspect scripts before considering execution; avoid mutating commands during audit.
3. Trace success, denial and failure flows from UI or CLI/job through services to persistence. Record exact files/lines and distinguish unknowns from facts.
4. Submit role-specific evidence to the orchestrator, which writes `.jae/board/00-PROJECT-XRAY.md` and `01-AUDIT-FINDINGS.md` with P0–P3 findings.
5. Verify both reports are substantive, then record audit completion and evidence in the queue. No source edits. Summarize blockers and readiness for Phase 2 without claiming human approval.
