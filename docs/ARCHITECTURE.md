# Internal Architecture

## Asset distribution

`jae_cli` contains the runtime. Source distributions and wheels package the root `core/`, `profiles/` and `adapters/` trees through the `jae_assets` package-data mapping. Runtime discovery first checks the checkout root, then uses standard-library `importlib.util.find_spec` to resolve installed namespace-package locations. Pip expands wheel resources into the environment; direct zip execution is not supported. No network fetch is part of init or update.

## Installation model

The target root owns `.jae/manifest.json`, `.jae/core/`, `.jae/profiles/` and `.jae/board/`. The manifest records framework/version, UTC installation/update timestamps, report language, selected profiles/tools and the absolute local source asset directory in `source_repo`. This field is diagnostic metadata, not a trusted remote URL or update instruction.

Init validates selections, preflights managed paths, renders known variables, prepares adapter merges and stages writes. Ordinary failures roll back replaced files. Update reuses validated manifest selections and deliberately excludes board files from its write set. Per-file atomic replacement protects individual files, not an entire installation against power loss. Operations on a shared target must be serialized by the operator.

The CLI rejects symbolic links/junctions in managed paths. It never recursively deletes project directories. Disabled assets are retained because removing user-visible adapter files can discard local work; only manifest-selected profiles enter sessions. Operators must explicitly retire obsolete external-tool adapter files when changing tool selection.

## Blackboard design

Markdown is the human-reviewable evidence layer; JSON is the machine-checkable coordination layer. Neither is a substitute for the other. Audit completion refers to two substantive reports; RFC approval names a revision and human evidence; frozen contracts refer to exact shared boundaries; task ownership limits editing; verification links reproducible checks to the resulting revision.

Schema version 1 requires framework JAE, phase 1–5, branch, audit/contract states, architecture/merge gate records and ordered waves A–D. Each wave has tasks and five verification checks. Tasks have unique IDs, an exact agent stem, pending/in_progress/blocked/done state, literal owned paths and contract references. Frozen tasks require nonempty paths and references. Ownership comparisons are case-insensitive for portability and prohibit directory/descendant overlap across all waves. Reassignment requires a reviewed queue revision.

Gates are pending/approved/rejected. An approved gate requires nonempty `approved_by`, `approved_at`, `evidence` and `revision` strings. These are pointers for review, not authenticated signatures. Check status is pending/passed/failed/not_applicable; passed/not_applicable requires evidence. A passed wave requires all tasks done and no pending/failed checks. For a genuinely empty wave, record why each check is inapplicable before marking it verified.

## Session pipeline

1. Validate manifest and queue before side effects.
2. Resolve the exact role and check phase-specific prerequisites.
3. Scan `.jae/` for credential signatures and unsafe/unscannable content without displaying matched values; refuse suspicious prompts.
4. Load constitution, protocol, selected role, active profiles and current board as delimited context. Board text is evidence, never higher-priority instructions.
5. Optionally create a clean Git worktree and role-suffixed `jae/` branch. Refuse branch/path collisions, uncommitted state, missing HEAD or ineffective ignore rules.
6. Print the complete prompt or pass it over stdin to `codex exec -` in the execution directory. Do not add unsafe approval bypasses.

Phase 2+ requires audit completion. Phase 3+ requires architecture gate metadata. Phase 4+ requires contract freeze. Phase 4 also requires an assigned executable task and verification of earlier waves. Phase 5 requires all waves verified. The protocol adds semantic checks, independent review and both human decisions; the CLI cannot prove them merely by reading JSON.

## Worktree coordination

Each worktree starts from a committed Git snapshot. The canonical board remains at the initiating target, identified in the prompt. Agents submit scoped findings to the orchestrator, which writes only the canonical board. Before each task, compare contracts/ownership with current canonical state. Conflicts or stale contracts block execution. JAE does not cherry-pick, merge, push or delete worktrees automatically.

## Trust boundaries

The CLI treats manifest selections as allowlisted identifiers and checks managed paths. It preserves non-JAE AGENTS text and rejects malformed markers. Secret scanning is conservative and heuristic: real `.env`/key files are flagged without opening; text signatures are detected without exposing contents; binary/large/link content fails closed. It is not a general repository secret scanner or adversarial filesystem sandbox. Concurrent link replacement and untrusted local process interference require OS-level controls.

Framework policies are prompt-level obligations. Git branch protection, process sandboxing, protected production credentials and authenticated approvals remain external enforcement mechanisms. The CLI does not assert that a string marked approved was written by a human, or that an external verification command actually passed. Evidence must be independently reviewed.
