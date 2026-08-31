# Data Access and Ownership Rules

- **Status:** Proposed policy baseline
- **Scope:** All modules, APIs, jobs, imports, projections, analytics, and evidence readiness

## Canonical ownership

1. **One source of truth per fact.** Every canonical entity and attribute has one owning context. Convenience copies never gain authority.
2. **No duplicated operational facts.** Other contexts store stable references or explicitly versioned projections/caches with source, refresh semantics, and drift detection.
3. **Criteria guide evidence, not assessment scoring.** Staff may correct owned operational facts or versioned readiness mappings through controlled workflows; they may not fabricate evidence or enter an association-assessment score as canonical truth. Competition results remain a distinct operational concern.
4. **Derived values are read models.** Management aggregates, readiness observations, operational eligibility views, dashboards, and public projections are reproducible products of versioned facts and definitions, not operational truth or compliance verdicts.

## Cross-context access

5. **Cross-context writes use a public command or owned service.** A module must not directly update another module's tables, files, cache entries, or event state, even within one database/process.
6. **Reads use approved contracts.** A context may query an owned read contract or approved semantic projection that declares purpose, fields, organization scope, freshness, source version, and authorization.
7. **Database credentials follow ownership.** A future physical model should restrict migration/application/read identities and use conventions or controls that make arbitrary writes detectable. Shared database access is not shared ownership.
8. **Identifiers are inputs to authorization, not proof.** Every read/write checks actor, action, object, organization, field, record state, and purpose server-side.
9. **Commands are allowlisted.** Caller-supplied ownership, role, verification, official status, score, audit metadata, or organization scope is ignored/rejected unless the contract explicitly authorizes it.

## Official and historical data

10. **Official data requires controlled verification.** Results, governance decisions, finance/welfare decisions, eligibility, and other official facts use explicit lifecycle transitions, authority, evidence, revision, and audit records.
11. **Historical records remain traceable.** Valid time, recorded time, source, correction, rule version, actor, and supersession are preserved as required for later verification.
12. **Preserve referenced evidence history.** A fact used in a released report/package is corrected, withdrawn, redacted, or superseded through a governed revision. A lawful privacy action may minimize/redact content while retaining the minimum non-identifying integrity evidence and reason.
13. **Released package manifests are stable.** Later changes create a superseding package or traceable correction/redaction notice. A package records disclosure, not an assessment result.

## Imports, jobs, analytics, and public projections

14. Imports stage hostile input outside canonical records and require validation, identity resolution, idempotency, item/total reconciliation, authorization, and explicit promotion.
15. Background jobs act through the same owned commands and permissions as synchronous flows; retry never becomes permission to duplicate an effect.
16. Work Queue stores task routing, not the business decision or source lifecycle state.
17. Analytics reads approved projections and cannot repair source data by editing a report/read model.
18. Public APIs/websites use explicit minimum-field projections. They never serialize an internal entity and remove fields by convention at the final step.

## Exceptions and enforcement

An exception requires owner, rationale, affected facts, duration, security/privacy/data-quality impact, recovery plan, and ADR or finding reference. Exceptions cannot authorize secrets/PII in Git, direct writes to another context, silent rewriting of released package history, assessment verdicts, or GitHub as a business runtime.

Enforcement should combine module dependency tests, code review, database constraints/privileges, contract tests, permission regression tests, lineage checks, and audit monitoring. The exact mechanism depends on the accepted stack and database ADRs.
