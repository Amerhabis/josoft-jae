## Summary

Describe the problem and the change.

## Change type

- [ ] Bug fix
- [ ] Feature
- [ ] Documentation
- [ ] Security
- [ ] Maintenance

## Verification

List the exact commands run and their results. Do not claim checks passed unless they were run.

- [ ] `python -m py_compile jae_cli/main.py`
- [ ] `python -m json.tool core/templates/04-TASKS-QUEUE.json`
- [ ] `python -m unittest discover -s tests -v`
- [ ] `python -m pip wheel . --no-deps --wheel-dir dist`

## Safety and compatibility

- [ ] No secrets, credentials, or private user data added.
- [ ] Human approval gates and safety boundaries remain intact.
- [ ] User board data and existing project instructions are preserved.
- [ ] Documentation and changelog updated where needed.

## Additional context

Add screenshots, logs (with secrets redacted), or migration notes if relevant.
