# Architecture Baseline

## Scope

Pattani Sport MIS is a greenfield internal association management system. Criteria inform operational data/workflow design and evidence readiness; the MIS is not an assessment-scoring, verdict, or certification engine. It is not an extension, replica, migration target, or operational dependency of the legacy `pattanisport` system. Any future migration must be a separately approved, one-way, validated import project; no legacy connectivity is assumed here.

This document defines boundaries and invariants, not a feature implementation.

[Assessment-readiness.md](assessment-readiness.md) and [ADR-0009](decisions/0009-assessment-ready-management-scope.md) define the user-confirmed product boundary. Evidence presence is not a finding that a criterion has been satisfied.

## Logical contexts

| Context | Responsibility | Owns canonical facts | Must not own |
| --- | --- | --- | --- |
| Identity and Registry | Persons, organizations, stable identifiers, identity resolution | Person and organization identity | Membership status, scores |
| Affiliation and Membership | Effective-dated relationships and membership decisions | Affiliation and membership facts | Copied person profiles |
| Sports Operations | Athlete participation, training, competitions, verified results | Operational sports facts | SAT scores |
| Registration | Event registration, credential lifecycle, check-in facts | Registration and scan facts | Person master data |
| Governance | Appointments, approvals, policy and readiness mappings | Governance records; ReadinessRequirement; EvidenceLink | Authentication secrets or copied source documents |
| Finance and Welfare | Restricted funding and welfare case records | Financial/welfare facts within approved scope | Public profiles |
| SAT Interaction | Criterion-source references, correspondence and evidence delivery | CriterionReference; EvidencePackage; submission/acknowledgement metadata | Operational facts, local readiness interpretations or assessment verdicts |
| Data Quality | Operational validation and evidence-completeness checks | Rule versions, findings and derived ReadinessObservation | Source facts or criterion-compliance decisions |
| Analytics | Management and readiness reports | Versioned read models and report definitions | Operational facts or assessment scores |
| Public Projection | Deliberately approved public views | Versioned projections only | Internal canonical records |
| Audit | Append-oriented security and decision evidence | Audit events and verification evidence | Business entity truth |

Context ownership is a design constraint. Cross-context access uses declared contracts and stable identifiers; contexts must not create shadow copies that silently become competing sources of truth.

## Layered data flow

1. **Raw fact:** an attributable observation or submitted record is retained with origin and time.
2. **Validation:** structural, domain, permission, duplication, and temporal rules produce explicit outcomes.
3. **Canonical data:** accepted facts are associated with the authoritative entity without discarding relevant history.
4. **Requirement mapping:** a versioned criterion reference links to the operational work/evidence it informs, without changing source ownership.
5. **Readiness and reporting:** scoped completeness findings and management aggregates identify gaps, source versions, period and exclusions; they do not decide compliance.
6. **Evidence package:** a controlled release records the recipient, purpose, source revisions, manifest and disclosure history of the evidence supplied.

Readiness and reporting cannot rewrite operational facts to make evidence appear complete. No assessment verdict is inferred from completing these steps.

## Trust and deployment boundaries

- Public clients are untrusted. Authentication does not make client input trusted.
- Club users operate within an organization scope; association-wide access is a separate permission.
- Scanner devices and import files are hostile-input boundaries.
- Application services mediate database access and enforce authorization, validation, and audit events.
- Readiness checks and reports read approved source contracts. Evidence export separately enforces organization, object, field, purpose and recipient authorization.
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

Released evidence packages retain a stable source-version manifest. A later correction creates a superseding package or attributable correction/redaction notice; it does not silently rewrite what was shared. Package release is not assessment close or certification.

## API and contract principles

- Contracts declare caller, organization scope, allowed fields, validation errors, idempotency behavior, and versioning.
- Object identifiers are authorization inputs, not authorization proof.
- Write contracts accept only allowlisted fields to prevent mass assignment.
- Bulk operations return item-level outcomes and reconciliation identifiers.
- Public contracts contain the minimum approved fields and are reviewed separately from internal contracts.

No concrete endpoint is authorized by this baseline.

## Scaling and resilience considerations

Design reviews must assess indexing, query scope, bounded batch sizes, import backpressure, retry safety, idempotency, audit volume, evidence-package size, and recovery. Optimization must not remove integrity constraints or source traceability.

## Open decisions

M0.2 proposes a technology stack, database, runtime profile, and provider-neutral account/session boundary in [technology-runtime.md](technology-runtime.md) and ADRs 0003–0008. They are not accepted implementation authority until their host/spike gates and applicable reviews pass. The concrete hosting provider, operational ownership, credential/identity-provider selection, retention periods, authoritative criterion editions and local evidence mappings remain open. No scoring implementation is pending behind these gates.
