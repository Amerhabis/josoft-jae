# Security Policy

## Supported versions

Security fixes are prioritized for the latest published release of JAE. Users should upgrade to the latest release before reporting an issue where practical.

## Reporting a vulnerability

Please do not publish exploitable vulnerability details in a public issue or pull request.

Use GitHub's **Report a vulnerability** / private vulnerability reporting feature for this repository if it is enabled. If that option is unavailable, contact the maintainer through the GitHub profile at https://github.com/Amerhabis and request a private channel before sharing technical details.

Include, where possible:

- A concise description of the affected behavior and its impact.
- The affected JAE version, Python version and operating system.
- Minimal reproduction steps or a proof of concept that does not expose real credentials or user data.
- Any suggested mitigation.

Please allow the maintainer reasonable time to investigate and coordinate a fix before public disclosure. Do not include live secrets, private customer data or production credentials in reports.

## Scope and security boundaries

JAE is a local workflow and prompt framework. It is not an operating-system sandbox, a credential vault, an authenticated approval service or a guarantee that external agents will obey instructions. Reports about the CLI's file handling, credential scanning, unsafe writes, prompt construction, package distribution and documented security controls are in scope.

The credential scanner is heuristic and must not be treated as a complete secret-detection product. Continue to use least-privilege credentials, OS-level isolation, protected branches and independent review.
