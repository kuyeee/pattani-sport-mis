# Architecture Decision Records

Decision records capture durable choices that affect boundaries, canonical ownership, security, privacy, data semantics, or operations.

Use a numbered Markdown file with:

- title and status;
- decision date and reviewers;
- context and evidence;
- decision;
- alternatives considered;
- security, privacy, data-quality, and operational consequences; and
- conditions for revisiting the decision.

Statuses are `Proposed`, `Accepted`, `Superseded`, or `Rejected`. Accepted records are immutable except for corrections that do not change meaning; a new record supersedes an old decision.

## Index

- [ADR-0001: Greenfield independence and public repository boundary](0001-greenfield-independence.md)
- [ADR-0002: Modular monolith first](0002-modular-monolith-first.md) — Proposed
- [ADR-0003: PostgreSQL as the canonical database](0003-database-candidate.md) — Proposed
- [ADR-0004: Laravel server-first application stack](0004-application-stack-candidate.md) — Proposed
- [ADR-0005: Portable OCI runtime and explicit process roles](0005-runtime-deployment-profile.md) — Proposed
- [ADR-0006: Laravel migrations with PostgreSQL forward-recovery policy](0006-migration-framework-and-safety.md) — Proposed
- [ADR-0007: Provider-neutral session authentication and contextual authorization](0007-authentication-and-authorization.md) — Proposed
- [ADR-0008: Composer-led risk-based test toolchain](0008-test-toolchain.md) — Proposed
- [ADR-0009: Assessment-ready management, not an assessment engine](0009-assessment-ready-management-scope.md) — Proposed; user-confirmed product direction
