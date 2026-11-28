# Containers & VPS Profile

## Reproducible builds
Support the project's Docker/Podman toolchain and OCI runtime assumptions. Use multi-stage Dockerfiles/Containerfiles: install/build dependencies in a builder and copy only required runtime artifacts. Keep build inputs deterministic with committed lockfiles and reviewed version/digest pins. Update pins through a reviewed security maintenance process rather than freezing vulnerable images indefinitely. Maintain `.dockerignore` excluding Git metadata, real environment files, credentials, worktrees, caches and unrelated output. [Docker build guidance](https://docs.docker.com/build/building/best-practices/).

## Runtime isolation
Run as a non-root user with only necessary filesystem permissions. Avoid privileged mode, unnecessary capabilities and host socket mounts. Use read-only root filesystems where compatible, explicit writable volumes and resource limits. Define healthchecks that test useful readiness without exposing secrets or requiring unavailable tools. Distinguish liveness from dependency readiness; support graceful shutdown and bounded startup times.

## Configuration and network
Inject runtime secrets through the deployment platform, never build arguments or image layers. Synchronize documented variable names, required/optional rules and safe examples with application configuration. Do not inspect production `.env` files. Bind internal services to private networks, expose only necessary ports and terminate TLS at an explicitly configured reverse proxy. Validate forwarded-header trust, request size/timeouts, WebSocket needs and rate limits. Restrict DB access and management interfaces.

## Delivery and recovery
CI must run the project's typecheck, lint/format, tests, production build and image checks before publication. Use least-privilege deployment identities, immutable artifact references and environment-specific approval. Confirm migration ordering, backup restoration and rollback compatibility before rollout. A failed deployment must stop progression and retain actionable redacted logs; do not silently continue with a partially updated system.

## Acceptance
Verify image construction, non-root startup, health transitions, graceful termination, persistence permissions and restart behavior in an isolated environment. Document exact image revision, deployment commands, reverse-proxy assumptions and recovery procedure. Do not treat local image construction as proof of production readiness or permission to deploy.
