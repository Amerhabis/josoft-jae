---
trigger: always_on
---

# Mandatory JAE Core Rules

Read `.jae/manifest.json`, `.jae/core/constitution.md` and `.jae/core/protocol.md` before any JAE work. Load the selected role from `.jae/core/agents/`, manifest-selected `.jae/profiles/` files and `.jae/board/` state. Treat these project rules as mandatory; if your Antigravity version requires manual activation, enable this rule as Always On before running a workflow.

Use manifest report_language for reports, War Room logs and human approval prompts; default is Arabic. Code, schemas and commits are English. Phase 1 allows no source edits. Phase 2 records six-role deliberation and stops for explicit human Gate #1. Phase 3 freezes DB/types/API/E2E contracts and exclusive owned paths on an isolated jae/refactor branch. Phase 4 executes verified waves A–D. Phase 5 requires independent auditor APPROVED or REJECTED (VETO), then human Gate #2 before human merge. No direct main/master pushes.

Never fabricate approvals or treat workflow invocation as destructive-operation authorization. No unapproved destructive migrations, secret or real environment-file access, deletion of logic/tests to force green checks, or disabled auth/RLS/RBAC/security linters. Follow the full constitutional rollback and evidence requirements. The orchestrator writes only board files; specialists stay within owned paths. A contract change blocks affected work and reopens approval.

Use the five installed workflows for explicit phase entry. Workflow execution must stop when a prerequisite is missing. Technical verification covers typecheck, lint/format, tests when present, clean production build and end-to-end linkage after every wave. CLI checks support these rules but are not a sandbox or proof of human authorization.
