# JAE — Josoft Agentic Engineering

[![CI](https://github.com/Amerhabis/josoft-jae/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Amerhabis/josoft-jae/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/josoft-jae)](https://pypi.org/project/josoft-jae/)
[![Python](https://img.shields.io/pypi/pyversions/josoft-jae)](https://pypi.org/project/josoft-jae/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)


**Contract-first engineering. Six accountable roles. Two human approval gates.**

JAE is an open-source engineering framework that installs an auditable operating model into an existing repository. It connects discovery, architectural decisions, contracts, scoped implementation and independent verification through a shared blackboard. Its Python 3.10+ CLI has **zero third-party runtime dependencies**.

**العربية:** إطار هندسي من Josoft لتنظيم عمل وكلاء الذكاء الاصطناعي، يبدأ بفحص المشروع، ثم موافقة بشرية على البنية، ثم تنفيذ بعقود وملكية ملفات واضحة، وينتهي بتدقيق مستقل وموافقة قبل الدمج. التقارير بالعربية افتراضيًا، مع دعم الإنجليزية.

License: MIT · Release: 1.0.0 · Reports: العربية / English · Adapters: Codex / Antigravity

## Why JAE

Uncoordinated agents can change interfaces, overlap files and mistake a passing build for permission to ship. JAE gives each role a bounded mandate, freezes shared contracts before implementation and makes verification evidence visible. The CLI checks installation integrity and session prerequisites; project rules govern the remaining engineering decisions.

```text
                 Human scope and approval
                           |
                  CTO Orchestrator
                    (board writes only)
                           |
        +------------------+------------------+
        |        .jae/board/ — Blackboard     |
        | X-Ray -> Findings -> RFC -> Contracts|
        |          Task ownership + gates     |
        +------------------+------------------+
                           |
       Architect -- Backend -- Frontend -- DevOps
                           |
              Isolated branches / worktrees
                 A -> B -> C -> D
               verify after every wave
                           |
               Independent Security / QA
                           |
                 Human approval + merge
```

## Install and quickstart

From this repository, with Python 3.10+ and pip available:

```bash
python -m pip install -e .
jae --version
jae init --target ../my-project --profile generic,nextjs-supabase --lang ar --tools codex,antigravity
jae doctor --target ../my-project
jae status --target ../my-project
jae session --target ../my-project --agent 01 --phase 1 --run print
```

Use `python3` instead of `python` where that is your Python 3 executable. A user-scoped installation is `python -m pip install --user -e .`; ensure that interpreter's user Scripts directory (Windows) or user bin directory (Unix) is on PATH. Inside a virtual environment omit `--user`. Editable installations reference this checkout, so keep it available. A regular `python -m pip install .` bundles all framework assets and works outside the checkout. Setuptools is a **build-time** requirement installed by pip's build isolation; it is not a CLI runtime dependency.

No installation is needed to run from the checkout:

```bash
python -m jae_cli.main init --target ../my-project
python -m jae_cli.main doctor --target ../my-project
```

Git is optional for installation and reports. Worktrees require Git, a repository-root target, an initial commit, a clean working tree and an effective `.jae-worktrees/` ignore rule. Codex is needed only for `--run codex`; Antigravity must already be installed to consume its project rules/workflows. JAE does not install either agent tool.

## Commands

| Command | Behavior |
| --- | --- |
| `jae init --target .` | Install core, generic profile, both adapters and Arabic board templates |
| `jae init --profile generic,python-backend --lang en --tools codex` | Select stack standards, report language and adapters |
| `jae init --force` | Explicitly reset all five board files from templates; use only when discarding their history is intended |
| `jae update --target .` | Refresh managed core, selected profiles and enabled adapters; preserve board bytes |
| `jae doctor --target .` | Check manifest, files, queue schema/ownership, adapters, ignore hygiene and credential signatures |
| `jae status --target .` | Show phase, branch, human gate states and per-wave task completion |
| `jae session --agent 03 --phase 4 --wave A --run print` | Produce the complete scoped prompt after checking prerequisites |
| `jae session --agent 05 --phase 5 --run codex` | Send the scoped prompt to `codex exec -` over stdin after final-wave checks |
| `jae session --agent 03 --phase 4 --wave A --worktree` | Create a clean isolated worktree and print its scoped prompt |

`init` without explicit settings retains existing manifest selections. Unknown/duplicate profiles and tools fail before writing. `update` consumes assets from the installed framework; upgrade the package or checkout first to obtain a newer release. It does not fetch remote code. Previously selected profile or adapter files are retained when disabled, but only manifest-selected ones are active; remove obsolete adapter files deliberately if the external tool still loads them.

`doctor` returns 0 when healthy and 1 for errors; warnings do not change a healthy exit status. Invalid CLI syntax returns 2. Sessions accept `01`–`06`, a full role filename stem, or its name without the numeric prefix. Phase 4 requires a wave and an executable task assigned to that agent. Other phases reject `--wave`. JAE never manufactures approval evidence.

## Five phases, two human gates

1. **Deep X-Ray & Audit:** read-only source inspection; record architecture, data/API/UI maps and P0–P3 findings. Only board writes are allowed.
2. **War Room & RFC:** six attributed role perspectives, alternatives, target boundaries and wave plan. **Stop at human Gate #1** on a specific RFC revision.
3. **Contract Freeze:** create `jae/refactor-<slug>`; freeze DB/rollback, shared schemas, API contracts and E2E traceability. Lock exclusive task paths.
4. **Wave Execution:** A foundation/data/types; B backend/auth; C frontend; D infrastructure/approved cleanup/docs. Verify after every wave.
5. **Independent Cross-Audit:** review the full diff, re-run verification and issue APPROVED or REJECTED (VETO). **Stop at human Gate #2** before human merge.

The [constitution](core/constitution.md) defines hard stops and the [protocol](core/protocol.md) specifies transitions. The orchestrator records actual human decisions in the board; writing `approved` alone does not constitute authorization. Material scope/contract changes reopen Gate #1; changed final commits invalidate sign-off.

## Blackboard and task ownership

| Installed file | Purpose |
| --- | --- |
| `.jae/manifest.json` | Version, timestamps, language, profiles, tools and local asset source |
| `.jae/board/00-PROJECT-XRAY.md` | Stack, directories, DB, API, pages, integrations and verification map |
| `.jae/board/01-AUDIT-FINDINGS.md` | Severity-ranked findings and independent final verdict |
| `.jae/board/02-ARCHITECTURE-RFC.md` | Goals, six-role minutes, architecture and human Gate #1 evidence |
| `.jae/board/03-CONTRACTS.md` | Frozen DB/types/API contracts and E2E traceability |
| `.jae/board/04-TASKS-QUEUE.json` | Phase, gates, waves, exclusive ownership and verification evidence |

Templates are deliberately unapproved and unverified. They contain Arabic authoring guidance and planning tasks, not fabricated project facts. Populate literal relative `owned_paths` and stable `contract_refs` before freeze. A directory owns its descendants; overlapping paths are rejected across all tasks. Set each verification check to `passed` with evidence, or `not_applicable` with a reason; a wave cannot pass with unfinished tasks or pending checks.

Report prose follows `report_language`; template source is Arabic even for English installations. On an English project, author reports in English without renaming files, IDs or JSON keys. Template variables for project name, date and branch are resolved at initialization. Dates are UTC; a missing Git branch is explicitly labeled rather than invented.

## Codex usage

The adapter adds a managed block to root `AGENTS.md`. Existing instructions outside `<!-- JAE:START -->` and `<!-- JAE:END -->` are retained. Duplicate or malformed markers cause a safe failure. JAE updates only its block.

| Type in Codex | Outcome |
| --- | --- |
| `Run JAE Phase 1 Audit` | Read-only inventory and ranked findings |
| `Start JAE Phase 2 War Room` | Six-role RFC and stop for Gate #1 |
| `Run JAE Phase 3 Contract Freeze` | Approval validation and contract/ownership freeze |
| `Execute JAE Wave A` | Foundation wave with verification; B, C and D follow in order |
| `Run JAE Phase 5 QA Sign-Off` | Independent review and stop for Gate #2 |

`--run print` is the default and performs no agent invocation. `--run codex` uses non-interactive `codex exec -`, preserving the external CLI's configured sandbox and approval policies; no bypass flags are added. Use a regular interactive Codex session when a workflow needs an interactive human decision. JAE supplies the full prompt through stdin to avoid command-length limits.

## Antigravity usage

JAE installs `.agent/rules/jae-core.md` and five `.agent/workflows/` Markdown files with YAML metadata. Confirm the core rule is active/Always On in your installed Antigravity version; project-rule discovery and slash UI are controlled by that tool.

| Workflow slash name | Phase |
| --- | --- |
| `/01-jae-audit` | Read-only X-Ray and audit |
| `/02-jae-war-room` | RFC and Gate #1 |
| `/03-jae-contracts` | Contract and ownership freeze |
| `/04-jae-execute-wave` | Execute a selected wave and verify |
| `/05-jae-qa-signoff` | Independent sign-off and Gate #2 |

If a tool version does not discover workflows automatically, open the corresponding installed workflow and explicitly follow its steps. JAE's verified integration surface is the generated files; tool-specific behavior must be checked in the installed agent application.

## Safe isolation and updates

Worktree branches use `jae/wave-a-03` or `jae/phase-1-01` naming, including the agent number to separate different roles. Existing destinations or branches are refused instead of reused implicitly. A second session for the same role can target an explicitly reviewed existing worktree without `--worktree`. Worktrees share Git objects but isolate checked-out files; this does not isolate external databases or services.

Commit the initialized framework and clean approved project state before creating a worktree. The prompt identifies the original canonical board. The orchestrator reconciles findings and verified commits; JAE does not merge branches or synchronize concurrent boards. Clean up a finished worktree with `git worktree remove <path>` after preserving its work, then delete its branch deliberately when no longer needed.

Managed writes are preflighted and staged, replaced atomically per file, and rolled back on ordinary write failures. Board updates are never part of `jae update`. Avoid concurrent install/update commands on the same target; there is no cross-process transaction lock, and power loss is not a whole-directory transaction. Linked managed paths and malformed adapter blocks are rejected rather than followed or overwritten.

## Safety guarantees and boundaries

- No CLI push, merge, migration, credential-store access or automatic approval action.
- No source implementation before audit, human RFC approval and contract freeze under the protocol.
- No unapproved destructive data operations, secret access, deletion of logic/tests to force passing checks, or disabled security controls.
- Every wave requires typecheck, lint/format, tests where present, production build and E2E linkage evidence.
- Credential scanning suppresses values, skips real environment/key files and fails closed on suspicious, linked, oversized or unreadable binary content in `.jae/`.

The scanner is heuristic, not a complete secret detector. Session checks validate structured metadata, not the authenticity of human evidence or the semantic completeness of reports. External agents remain responsible for following instructions. Use repository branch protection, restricted credentials, sandboxing and independent review for enforcement beyond JAE's launch checks.

## Repository map

```text
jae_cli/                 Standard-library CLI and console entry point
core/constitution.md     Engineering and safety rules
core/protocol.md         Five-phase lifecycle and gates
core/agents/             Six bounded specialist roles
core/templates/          Arabic blackboard templates
profiles/                Generic, Next.js/Supabase, Python, containers/VPS
adapters/codex/          Managed AGENTS.md template
adapters/antigravity/    Mandatory rule and five workflows
docs/                    Architecture and contribution guidance
tests/                   Standard-library regression and smoke coverage
```

## Development and verification

```bash
python -m py_compile jae_cli/main.py
python -m json.tool core/templates/04-TASKS-QUEUE.json
python -m unittest discover -s tests -v
python -m pip wheel . --no-deps --wheel-dir dist
```

Tests use temporary Git repositories and never require a live Codex session, real credentials or a production service. For a manual smoke run, initialize a disposable Git repository, then run `init`, `doctor`, `status`, `update` and `session --agent 01 --phase 1 --run print` against it. Confirm both adapters and board files exist before removing the disposable directory.

Read [architecture](docs/ARCHITECTURE.md), [contributing](docs/CONTRIBUTING.md), [security policy](SECURITY.md), [code of conduct](CODE_OF_CONDUCT.md) and [release notes](CHANGELOG.md). See [GitHub Issues](https://github.com/Amerhabis/josoft-jae/issues) for bugs and proposals. MIT licensed, Copyright 2026 Josoft.
