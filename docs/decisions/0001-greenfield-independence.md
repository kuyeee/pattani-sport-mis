# ADR-0001: Greenfield independence and public repository boundary

- **Status:** Accepted
- **Decision date:** 2026-08-27
- **Reviewers:** Initial repository maintainer; independent re-review invited

## Context

Pattani Sport MIS must be designed without coupling to the legacy `pattanisport` runtime or production database. Public collaboration is desired, but operational sports data contains PII and other restricted information.

## Decision

The project is an independent greenfield repository and system. It will not share a runtime, production database, secrets, or implicit data contract with the legacy system. GitHub is limited to source control, issues, pull requests, review, documentation, and repository checks—not MIS business processing.

Only synthetic fixtures may enter the public repository. Any future transfer from another system is a separately authorized import with source approval, data minimization, validation, reconciliation, and audit evidence.

## Alternatives considered

- Extend the legacy application: rejected because it would create coupling and increase production and privacy risk.
- Mirror the legacy database: rejected because it would duplicate a source of truth and expose sensitive schema/data.
- Use GitHub workflows for operational processing: rejected because repository automation is not the MIS runtime or business-process platform.

## Consequences

The new system must define canonical contracts explicitly and cannot assume legacy identifiers or schemas. Early delivery may take longer, but architecture, security, and evaluation can be independently reviewed. Migration, if later approved, requires its own threat model, privacy review, mapping, and rollback plan.

## Revisit when

Revisit only if governing authorities propose an integration or migration. Any change requires a superseding decision record and independent security, privacy, data-architecture, and operational review.
