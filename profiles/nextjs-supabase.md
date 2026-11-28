# Next.js App Router + Supabase Profile

## Scope and version discipline
Detect installed Next.js, React, TypeScript, Supabase and Zod versions from manifests and lockfiles. Use their matching APIs; do not force a framework upgrade as part of an unrelated refactor. Keep TypeScript strict and shared validation schemas in an explicit contract-owned module.

## Server/client architecture
Use Server Components for server-rendered data orchestration and small Client Components for browser interactions. Keep client boundaries narrow and pass only serializable, nonsecret data. Isolate server-only code from browser imports. Do not place domain logic in page rendering or expose database access directly to frontend owners. Route server-side data access through domain services and repository adapters. [Next.js component guidance](https://nextjs.org/docs/app/getting-started/server-and-client-components).

Use Server Actions for application-bound form mutations when their transport fits the contract. Use Route Handlers for public/versioned HTTP APIs, webhooks and integrations requiring explicit status/header semantics. Both are untrusted entry points: validate inputs, authenticate and authorize each operation. Neither UI guards nor a hidden action identifier is authorization. [Next.js authentication guidance](https://nextjs.org/docs/app/guides/authentication).

## Supabase data boundaries
Generate database types from the approved schema using the project's established toolchain and import them into typed clients. Scope server clients to requests and preserve authenticated user context. Keep privileged service credentials server-only and separate administrative operations from user repositories. Supabase service-role credentials bypass RLS and must never reach a browser or be used to demonstrate user-policy correctness. [Supabase RLS guidance](https://supabase.com/docs/guides/database/postgres/row-level-security).

Enable RLS on exposed tables; define explicit per-operation ownership/tenant policies and matching grants. Test anonymous, authenticated, unauthorized and cross-tenant access with realistic user roles. Review view/function privileges, schema exposure and privileged execution separately. Add indexes justified by policy predicates and query plans. Require ordered migrations plus tested rollback or restore procedures.

## Shared contracts and UX
Use Zod at API/Action input boundaries and for external payloads; infer TypeScript types from the same schemas. Specify coercion, optionality and error mapping explicitly. Return stable typed error envelopes without database messages. Implement loading/error/empty states, accessible forms, RTL layout and locale-aware presentation. Define cache invalidation and mutation refresh behavior; never cache private responses across identities.

## Verification
Run the repository's explicit typecheck, lint/format, test and production-build commands; do not assume a build performs linting. Confirm client bundles exclude privileged modules, test authorization and RLS denial cases, and trace each feature from UI through services to the approved DB contract. Validate webhooks using raw-body signatures and replay controls before processing.
