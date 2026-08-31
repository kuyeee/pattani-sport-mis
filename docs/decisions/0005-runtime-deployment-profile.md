# ADR-0005: Portable OCI runtime and explicit process roles

- **Status:** Proposed
- **Decision date:** 2026-08-28
- **Decision:** Deploy one immutable Laravel artifact to a supported 64-bit Linux OCI environment with separately supervised web, worker, scheduler, and migration roles
- **Required review:** Independent operations, security, architecture, and recovery review

## Context

The application stack needs a provider-neutral runtime contract. No provider inventory is available, so a vendor service cannot be selected and runtime feasibility cannot yet be asserted.

## Decision

Adopt [the runtime and deployment profile](../runtime-profile.md) as the minimum host contract. PHP-FPM serves web requests behind a trusted HTTPS reverse proxy. A worker and scheduler use the same immutable artifact but separate process identities and supervision. They exist only when an authorized workflow requires them. Migrations run as a deliberate deployment phase with a dedicated database identity and lock; the web process never migrates on startup.

PostgreSQL is privately reachable, secrets are runtime-injected, and writable instance storage is disposable. No provider-specific runtime, persistent file store, cache, broker, or serverless behavior is assumed.

## Alternatives considered

- Shared PHP hosting was not selected as the baseline because worker, scheduler, CLI parity, deployment, private networking, and recovery capabilities are unknown. A host may still qualify by satisfying the profile.
- Provider-specific serverless functions were not selected because PHP request/runtime limits, background work, connection behavior, and portability have not been demonstrated.
- Direct host installation was not selected as the canonical artifact because it weakens runtime parity and dependency provenance. It may be considered only with equivalent pinned, repeatable evidence.

## Consequences

Container/host patching, artifact provenance, supervision, TLS, secrets, monitoring, backup, restore, and incident response need named owners. GitHub may build or validate source, but cannot execute operational business work or hold production data.

## Acceptance and revisit

This ADR cannot be accepted until the hosting inventory, two-environment synthetic deployment/restore exercise, security scan, and owner assignments are reviewed. Revisit if a qualified provider requires a different portable process model or if measured workload requires another component.
