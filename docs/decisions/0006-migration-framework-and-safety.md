# ADR-0006: Laravel migrations with PostgreSQL forward-recovery policy

- **Status:** Proposed
- **Decision date:** 2026-08-28
- **Decision:** Use Laravel's migration repository and migrator, with PostgreSQL-native reviewed SQL where the schema builder cannot express an invariant
- **Required review:** Independent database, data-integrity, operations, and security review

## Context

Schema history must be ordered, reviewable, deterministic, and recoverable. The selected tool must fit the application framework without making ORM convenience the source of truth for database invariants.

## Decision

Laravel migration files are the only application schema-change path. Timestamp-prefixed filenames establish global order; the migration repository records applied names and batches. Module ownership is declared in the migration description/review evidence rather than by running separate uncoordinated migration histories.

Use Laravel schema operations for ordinary portable DDL and reviewed PostgreSQL SQL for exclusion constraints, partial/expression indexes, concurrent index operations, or other required PostgreSQL features. Every invariant remains represented and tested in the database.

Production changes are forward-moving. A `down` method is useful for genuinely lossless local/test reversal but is never the sole production recovery plan. Use expand, migrate/backfill, reconcile, cut over, and contract stages. The detailed policy is [migration-safety.md](../migration-safety.md).

## Alternatives considered

| Stack-compatible tool | Fit | M0.2 disposition |
| --- | --- | --- |
| Laravel migrator | One ordered history integrated with the proposed PHP stack; native SQL where needed | Proposed; executor locking and content-manifest controls still need validation |
| Django migration system | Fits the Python alternative with a dependency graph and model-state operations | Retain if the Django stack wins the reviewed comparison; do not mix histories |
| TypeORM migrations | Fits a NestJS data-layer option with a separate ORM/tool decision | Retain if the TypeScript stack wins; transaction and deployment-lock behavior must be validated on the pinned version |

This is an integration-fit comparison, not a measured migration/recovery result. [The validation plan](../m0-validation-plan.md) requires the same clean-build, prior-state, failure, and recovery evidence for each shortlisted tool.

- A second migration framework was rejected because two schema histories would create ambiguous ordering and ownership.
- Runtime schema synchronization and ORM auto-create were rejected because they are not reviewable deployment records.
- Automatic migration during web startup was rejected because concurrent instances, locks, failure visibility, and database privilege separation would be unsafe.
- Down-first rollback was rejected because lossy changes cannot truthfully be reversed after information is discarded.

## Consequences

Deployments need a singleton migration lock, a dedicated identity, time/lock budgets, state verification, compatibility planning, backup/restore gates, reconciliation, and audit evidence. Application rollback must remain compatible with the expanded schema or use documented forward recovery.

## References

- [Laravel 13 database migrations](https://laravel.com/framework/docs/13.x/migrations)
- [Django 5.2 migrations](https://docs.djangoproject.com/en/5.2/topics/migrations/)
- [TypeORM migrations](https://typeorm.io/docs/advanced-topics/migrations/)
- [PostgreSQL 18 explicit locking](https://www.postgresql.org/docs/18/explicit-locking.html)
- [PostgreSQL 18 backup and restore](https://www.postgresql.org/docs/18/backup.html)

## Acceptance and revisit

Acceptance requires clean and prior-state tests on PostgreSQL 18, concurrent deployment-lock evidence, injected-failure recovery, restore evidence, and independent review. Revisit if framework migration semantics cannot safely express the required schema lifecycle.
