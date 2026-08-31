# Architecture Baseline

## Scope

Pattani Sport MIS is a greenfield system for association operations and auditable evaluation. It is not an extension, replica, migration target, or operational dependency of the legacy `pattanisport` system. Any future migration must be a separately approved, one-way, validated import project; no legacy connectivity is assumed here.

This document defines boundaries and invariants, not a feature implementation.

## Logical contexts

| Context | Responsibility | Owns canonical facts | Must not own |
| --- | --- | --- | --- |
| Identity and Registry | Persons, organizations, stable identifiers, identity resolution | Person and organization identity | Membership status, scores |
| Affiliation and Membership | Effective-dated relationships and membership decisions | Affiliation and membership facts | Copied person profiles |
| Sports Operations | Athlete participation, training, competitions, verified results | Operational sports facts | SAT scores |
| Registration | Event registration, credential lifecycle, check-in facts | Registration and scan facts | Person master data |
| Governance | Appointments, approvals, policy evidence | Governance records | Authentication secrets |
| Finance and Welfare | Restricted funding and welfare case records | Financial/welfare facts within approved scope | Public profiles |
| Evaluation | Rule definitions, populations, lineage, derived indicators, snapshots | Versioned derivations and immutable assessment snapshots | Mutation of operational facts |
| Public Projection | Deliberately approved public views | Versioned projections only | Internal canonical records |
| Audit | Append-oriented security and decision evidence | Audit events and verification evidence | Business entity truth |

Context ownership is a design constraint. Cross-context access uses declared contracts and stable identifiers; contexts must not create shadow copies that silently become competing sources of truth.

## Layered data flow

1. **Raw fact:** an attributable observation or submitted record is retained with origin and time.
2. **Validation:** structural, domain, permission, duplication, and temporal rules produce explicit outcomes.
3. **Canonical data:** accepted facts are associated with the authoritative entity without discarding relevant history.
4. **Semantic layer:** versioned definitions create consistent populations and meanings.
5. **Derived indicator:** deterministic logic calculates an explainable value from semantic inputs.
6. **Snapshot:** a close operation freezes inputs, rules, outputs, lineage, exclusions, and rounding for later verification.

Operational contexts cannot write evaluation scores. Evaluation cannot rewrite operational facts to obtain a desired score.

## Trust and deployment boundaries

- Public clients are untrusted. Authentication does not make client input trusted.
- Club users operate within an organization scope; association-wide access is a separate permission.
- Scanner devices and import files are hostile-input boundaries.
- Application services mediate database access and enforce authorization, validation, and audit events.
- The SAT evaluation boundary reads approved semantic inputs and writes derived outputs and snapshots only.
- Public website/API projections use explicit allowlists and cannot query internal tables directly.

M0.2 proposes the provider-neutral topology in [runtime-profile.md](runtime-profile.md); it remains unverified until hosting evidence and independent review are complete. GitHub is never the application runtime or business-process scheduler.

## Source-of-truth rules

- Each canonical entity and attribute has one owning context.
- References use stable opaque identifiers, never names or mutable labels as keys.
- Cached or projected data records its source, version, and refresh semantics.
- Human-readable exports are not canonical stores and cannot be re-imported without validation.
- Corrections preserve who changed what, when, why, and the prior value where policy permits.

## Temporal and historical model

Effective-dated facts use a validity interval distinct from record creation/update timestamps. Overlap rules are explicit per relationship type. Historical editions and official results are never overwritten merely because a later correction exists; corrections form attributable revisions.

Assessment snapshots are immutable. A correction after close creates a new assessment revision linked to the superseded snapshot, subject to governance approval.

## API and contract principles

- Contracts declare caller, organization scope, allowed fields, validation errors, idempotency behavior, and versioning.
- Object identifiers are authorization inputs, not authorization proof.
- Write contracts accept only allowlisted fields to prevent mass assignment.
- Bulk operations return item-level outcomes and reconciliation identifiers.
- Public contracts contain the minimum approved fields and are reviewed separately from internal contracts.

No concrete endpoint is authorized by this baseline.

## Scaling and resilience considerations

Design reviews must assess indexing, query scope, bounded batch sizes, import backpressure, retry safety, idempotency, audit volume, snapshot size, and recovery. Optimization must not remove integrity constraints or lineage.

## Open decisions

M0.2 proposes a technology stack, database, runtime profile, and provider-neutral account/session boundary in [technology-runtime.md](technology-runtime.md) and ADRs 0003–0008. They are not accepted implementation authority until their host/spike gates and independent reviews pass. The concrete hosting provider, operational ownership, credential/identity-provider selection, retention periods, and SAT source authority remain open.
