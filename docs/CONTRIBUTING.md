# Contributing to JAE

## Development contract

Use Python 3.10+ and the standard library for runtime and regression tests. Keep all framework code, rules, roles, profiles, adapters and commits in English. Write all blackboard template prose in professional Arabic while retaining stable English JSON keys and technical identifiers. Do not introduce runtime dependencies, unfinished implementations or fabricated verification results.

Keep changes small enough to review, preserve documented CLI behavior and explain migrations for schema changes. Do not add project-specific secrets, real environment files or production fixtures. Use synthetic data for security tests and ensure output never reproduces matched credentials.

## Add or revise a role

Start with a distinct mandate, explicit write boundaries, required inputs, handoff evidence and stop conditions. Avoid overlap with existing roles; the orchestrator remains board-only and the auditor remains independent. For a new core role, update CLI AGENTS, queue validation, required-file diagnostics, role documentation, adapters and tests together. Changing the six-role public contract requires a documented release decision rather than silently adding a file.

## Add a stack profile

Create `profiles/<name>.md` with discovery, layering, validation, security, operational and verification guidance. Detect installed versions instead of assuming current APIs. Cite primary documentation for version-sensitive behavior. Add its identifier to CLI PROFILES and document it in README. Confirm it is packaged in a wheel and enters prompts only when selected. Profiles cannot weaken constitutional controls or silently install application dependencies.

## Add an adapter

Put complete templates under `adapters/<tool>/`. Specify discovery paths, activation prerequisites, managed-file ownership and a safe update strategy. Preserve unrelated user instructions; prefer unique block markers for shared files. Update CLI TOOLS, adapter installation, required-file diagnostics, package-data patterns and tests. Never enable autonomous deployment, unsafe approvals or hidden pushes. Report tool versions actually tested; generated-file checks are not live-tool certification.

## Change templates or queue schema

Keep `{{PROJECT_NAME}}`, `{{DATE}}` and `{{BRANCH}}` rendering safe for JSON strings and Markdown text. Templates must clearly distinguish planning state from completed evidence. Include unapproved gates and pending checks, with no invented project facts. A queue schema change must include explicit migration guidance and version handling; update must continue to preserve user board bytes. Never make a framework upgrade silently rewrite report history.

## Verification before a pull request

```bash
python -m py_compile jae_cli/main.py
python -m json.tool core/templates/04-TASKS-QUEUE.json
python -m unittest discover -s tests -v
python -m pip wheel . --no-deps --wheel-dir dist
```

Install the wheel into a clean environment, run outside the checkout and exercise init/doctor/status/update/session. Verify all assets are present. Also verify editable installation and console-script discovery. On Windows use `python` or the appropriate launcher rather than assuming a working `python3` alias.

Meaningful regressions include board preservation, safe AGENTS merging, malformed-marker refusal, invalid manifest/queue inputs, ownership overlap, secret redaction, gate rejection, actual worktree creation/collision behavior and package asset discovery. Do not invoke a real Codex agent or production service in automated tests.

## Review and release

Describe the concrete problem, resulting behavior, compatibility impact and commands actually run. Record supported-platform gaps honestly. Keep commits in English and avoid unrelated formatting changes. Before release, synchronize `jae_cli.__version__`, `pyproject.toml`, changelog and documentation, build and inspect distribution contents, and confirm installation from those artifacts. A maintainer approves publication and release tagging separately from code review; contributors must not push directly to protected main/master.
