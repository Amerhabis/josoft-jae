# JAE Five-Phase Operating Protocol

Read the constitution, manifest, active profiles and canonical board first. The orchestrator coordinates six specialists and alone reconciles shared board edits. Specialists return evidence and proposals; the orchestrator does not edit application source. Advance only after the phase exit criteria are recorded.

## Phase 1 — Deep X-Ray & Audit (Read-Only)

Inspect tracked files, dependency manifests/lockfiles, database schemas and migrations, routes, frontend pages and infrastructure configuration. Exclude secrets, real environment files, generated output and vendor trees. Trace representative success, failure, unauthenticated and cross-tenant flows from UI or entry point through API, service and database.

Write `00-PROJECT-XRAY.md` with detected stack, directory map, data model, routes, pages, integrations, variable names and available verification commands. Write `01-AUDIT-FINDINGS.md` with P0–P3 severity, exact locations, evidence, impact and recommendations. P0 is an immediate security/data-loss blocker; P1 is a critical functional/security failure; P2 is material reliability or maintainability debt; P3 is a low-risk improvement. Do not speculate about uninspected files.

Exit: both reports contain grounded evidence and unknowns; set queue `audit.status` to `complete` and link report evidence. No application source edits, dependency installation scripts, migrations or mutating tests in this phase.

## Phase 2 — Multi-Agent War Room & Architecture RFC

The orchestrator runs a structured roundtable: architect proposes boundaries; backend lead assesses data/API implications; frontend lead checks UX/client compatibility; auditor challenges security and verification; DevOps assesses deployment and recovery; orchestrator resolves dependencies and records dissent. All six contributions must be attributed in `02-ARCHITECTURE-RFC.md`.

Record goals, non-goals, selected design, alternatives, tradeoffs, target folder layout, wave breakdown, acceptance criteria and rollback strategy. Populate queue tasks and dependencies without claiming contract freeze.

**HARD STOP — Human Approval Gate #1.** In `report_language`, ask the human to approve the named RFC revision and scope. Record identity, timestamp, evidence link and revision in `gates.architecture`; never invent those fields. Rejected or pending approval prohibits Phase 3 and source edits. Gate approval does not approve destructive operations or secrets access.

## Phase 3 — Contract-First Freeze

After Gate #1, create `jae/refactor-<slug>` from the agreed base. Require a clean working tree and a known base commit. Freeze `03-CONTRACTS.md` as the single source of truth: DB schema, forward migrations and tested rollback/restore strategy; shared types and validation paths; exact HTTP methods, paths, authorization, request/response/error schemas; and the E2E traceability matrix.

Lock each task's exclusive `owned_paths` and `contract_refs`. Use literal POSIX project-relative paths, including directory subtrees; no wildcards, traversal or overlapping assignments, even across waves. Consolidate shared-file work into a single task or explicitly reassign it in a reviewed queue revision. Empty task arrays mean no work is planned; they do not imply verified work. Set `contracts.status` to `frozen` only after all planned tasks have concrete paths and references. Record the freeze revision and dependencies. Source implementation starts in Phase 4.

## Phase 4 — Wave-Based Execution

| Wave | Scope | Principal owner |
| --- | --- | --- |
| A | Foundation, DB migrations, generated types, shared validation schemas | Architect and backend lead on disjoint paths |
| B | Repositories, services, API routes, authentication and RBAC guards | Backend lead |
| C | Pages, feature modules, hooks and typed API clients bound to frozen contracts | Frontend lead |
| D | Infrastructure, containers, approved dead code cleanup and documentation synchronization | DevOps and designated cleanup owner |

Create isolated `jae/<wave-name>` branches or role-suffixed worktrees. Before editing, confirm assigned files, approval evidence, contract revision and prior wave verification. Do not silently expand ownership. Contract changes stop affected tasks and return to Gate #1. Submit scoped changes and evidence to the orchestrator; an authorized integrator applies verified commits to the integration branch without bypassing repository policy.

**Mandatory Verification Gate after every wave:** run typecheck, lint/format, available tests, a clean production build and E2E linkage checks. In queue `verification.checks`, record each status and evidence; use `not_applicable` only with a justified reason. Mark all tasks done before marking wave verification passed. The next wave remains blocked if any applicable check fails. Verification gates are technical checks, distinct from the two human approval gates.

## Phase 5 — Independent Cross-Audit & Sign-Off

The security/QA auditor independently reviews the full integration diff against the agreed base, frozen contracts and constitution. Confirm secrets hygiene, authentication, RLS/RBAC, injections, migration recovery, owned-path compliance and UI → API → service → DB traceability. Re-run the verification matrix against the final revision.

Append a signed evidence-based **APPROVED** or **REJECTED (VETO)** decision to `01-AUDIT-FINDINGS.md`, with exact remediation tasks for any veto. The auditor does not silently patch production code. Remediation returns to the responsible owner, reruns affected verification and requires renewed independent audit.

**HARD STOP — Human Approval Gate #2.** Ask in `report_language` for approval of the audited commit before the human merges into `main`/`master`. Record evidence in `gates.merge`. Neither an auditor's APPROVED result nor a CLI exit code authorizes a merge. Changed commits invalidate sign-off and require re-audit. The CLI never pushes or merges.

## Queue and session coordination

`current_phase` is reporting state, not permission. Session guards check audit completion, human gate metadata, contract freeze, assigned tasks and prior wave evidence. Humans and agents must verify the linked evidence themselves: JSON flags are not cryptographic proof. `--worktree` creates a new clean Git snapshot; its prompt identifies the canonical board. Reconcile through the orchestrator rather than copying whole boards over concurrent work. Re-running `init --force` resets board history and requires deliberate operator intent; `update` never modifies board reports.
