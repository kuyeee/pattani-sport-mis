# ADR-0003: PostgreSQL as the canonical database

- **Status:** Proposed
- **Decision date:** 2026-08-28
- **Decision:** Select PostgreSQL 18, held at the latest supported 18.x minor release
- **Required review:** Independent database, operations, security, migration, and data-quality review

## Context

The canonical MIS needs enforceable referential and temporal integrity, attributable corrections, safe concurrency, semantic projections, source traceability, and stable released-evidence manifests. The database is part of the correctness boundary, not interchangeable storage behind the ORM.

The production hosting provider, recovery objectives, and operator ownership have not been supplied. The selected engine is therefore a proposed portable baseline rather than a claim that the current host can run it.

## Decision

Use PostgreSQL 18 on a supported 64-bit Linux platform. Keep production, test, and local database behavior on the same major version and install the latest supported 18.x minor release. A minor update is a maintenance operation, not an application schema migration, and must still be staged and verified.

Required conventions are:

- UTF-8 database encoding and UTC storage for instants; locale, collation, and Thai search behavior require an explicit synthetic acceptance test before schema implementation;
- normalized canonical columns for governed data; `jsonb` is permitted only for bounded, versioned metadata whose owner and validation contract are declared;
- primary keys, foreign keys, uniqueness, checks, and exclusion constraints in PostgreSQL where they express an invariant;
- transaction boundaries and concurrency behavior tested on PostgreSQL 18, never inferred solely from an ORM or SQLite substitute;
- indexes justified by an invariant or representative query plan; views and materialized projections have an owner, refresh policy, and staleness contract;
- separate least-privilege application, migration, read-only reporting, and backup/restore identities; and
- a private database endpoint with verified TLS for remote connections. Public browser clients and GitHub workflows never connect directly.

PostgreSQL 18 is supported by the upstream project until 2030-11-14. Upstream recommends staying on the current minor release. PostgreSQL documents native check, unique, primary-key, foreign-key, and exclusion constraints, plus logical dumps and continuous archiving for point-in-time recovery. These capabilities fit the integrity and recovery requirements without requiring an extension in M0.2.

Views, window functions, `jsonb`, and representative `EXPLAIN` plans are explicit validation targets, not tested results. Use the default Read Committed isolation only where the invariant remains correct; evaluate row locks, uniqueness/exclusion, or Serializable transactions with bounded retries when concurrent commands require stronger protection. All allowed transaction/retry patterns need PostgreSQL-backed tests. Some combined scalar/range exclusion designs may require `btree_gist`; its availability and extension privileges must be validated before choosing that schema. M0.2 does not assert that every future temporal constraint is extension-free.

## Alternatives considered

### MySQL 8.4 LTS or current MariaDB

Both are capable transactional databases with mature tooling. They were not selected because the project would need to standardize engine-specific behavior, version/mode, temporal constraints, materialized-projection patterns, and MySQL/MariaDB compatibility while PostgreSQL offers the required constraint and analytical primitives in one target. Reconsider if verified hosting or operator constraints make PostgreSQL materially unworkable.

### SQLite

SQLite remains useful for isolated tooling but is rejected as the application database and as sole database-test evidence. Its concurrency, type, constraint, and migration behavior would not represent the selected production engine.

### Provider-specific serverless database

No provider-specific database is selected. A compatible managed PostgreSQL service may be used later only after its version, extensions, connection model, TLS, backup, restore, point-in-time recovery, maintenance, export, and exit capabilities pass the hosting gate.

## Recovery and operations consequences

- Production must have encrypted backups with documented retention and access control.
- A successful backup command is not recovery evidence. Restore must be exercised with synthetic data and measured against approved recovery objectives.
- Point-in-time recovery is required for production unless a reviewed risk decision documents why another recovery design meets the objectives.
- Destructive changes require a verified backup/restore gate plus reconciliation and forward-recovery instructions.
- The application must not run production migrations automatically on web-process startup.

## Evidence still required before acceptance

- hosting inventory and PostgreSQL 18 compatibility;
- named patching, monitoring, backup, restore, and incident owners;
- approved recovery-point and recovery-time objectives;
- a clean schema build and supported-prior-state migration on PostgreSQL 18 using synthetic data;
- constraint, concurrency, representative query-plan, Thai collation/search, backup, restore, and point-in-time recovery exercises; and
- independent review recorded in the pull request.

## References

- [PostgreSQL versioning policy](https://www.postgresql.org/support/versioning/)
- [PostgreSQL 18 constraint documentation](https://www.postgresql.org/docs/18/ddl-constraints.html)
- [PostgreSQL 18 backup and restore](https://www.postgresql.org/docs/18/backup.html)
- [PostgreSQL 18 continuous archiving and point-in-time recovery](https://www.postgresql.org/docs/18/continuous-archiving.html)
- [PostgreSQL 18 supported platforms](https://www.postgresql.org/docs/18/supported-platforms.html)
- [PostgreSQL 18 window functions](https://www.postgresql.org/docs/18/functions-window.html)
- [PostgreSQL 18 query-plan inspection](https://www.postgresql.org/docs/18/sql-explain.html)
- [PostgreSQL 18 range and exclusion examples](https://www.postgresql.org/docs/18/rangetypes.html)

## Revisit conditions

Revisit if the approved host cannot provide supported PostgreSQL 18 operation, the team cannot own its recovery duties, another engine demonstrably reduces risk, or a future scale/isolation requirement changes the canonical-storage model. A changed engine requires a superseding ADR and an explicit portability/migration plan.
