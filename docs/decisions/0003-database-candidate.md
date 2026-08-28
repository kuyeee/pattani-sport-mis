# ADR-0003: Canonical database candidate

- **Status:** Proposed
- **Decision date:** 2026-08-28
- **Decision:** Open—compare PostgreSQL with MySQL or MariaDB before selection
- **Required review:** Database, operations, security, migration, and data quality

## Context

The canonical MIS needs referential integrity, effective-dated history, safe migrations, official-record revisions, semantic projections, lineage, and assessment snapshots. The engine must also fit the actual hosting and operator capability. Those hosting constraints are not yet documented, so selecting an engine now would be unsupported.

## Candidate comparison

| Area | PostgreSQL | MySQL or MariaDB | Required evidence |
| --- | --- | --- | --- |
| Constraints | Rich check, unique, exclusion, FK, and deferred-constraint capabilities | Strong FK/unique/check support on current versions; behavior depends on engine/version/mode | Prototype temporal/uniqueness invariants on the exact supported version |
| JSON support | Mature JSONB operators and indexes; useful for bounded metadata, not a replacement for canonical columns | Mature JSON features with version differences; MariaDB representation/compatibility must be checked | Query/index tests for approved metadata use only |
| Indexing | Broad B-tree, partial, expression, GIN/GiST, covering options | Strong B-tree/full-text/spatial and functional/index features depending on version | Representative scoped, temporal, search, and lineage query plans |
| Views | Mature views and materialized views | Mature views; materialized behavior generally requires alternative patterns | Semantic projection refresh/ownership design |
| Window functions | Mature | Supported in modern MySQL/MariaDB with version-specific differences | Indicator/history query tests on exact engine/version |
| Transaction behavior | Strong MVCC and explicit isolation behavior | Strong InnoDB transactions; isolation, gap locks, and autocommit behavior require team familiarity | Concurrent identity, verification, and import-promotion tests |
| Migration ecosystem | Mature across PHP, TypeScript, and Python tools | Mature across PHP, TypeScript, and Python tools | Selected tool spike: create, upgrade, failure, recovery, clean rebuild |
| Full text | Built-in text search with language/configuration capabilities | Built-in full-text support; behavior depends on engine, tokenizer, and version | Only evaluate if an approved workflow needs it; Thai-language requirements need evidence |
| Hosting compatibility | Common on managed/VPS/container platforms; unknown for current host | Often available on shared/managed hosting; exact MySQL vs MariaDB/version unknown | Written inventory of provider, versions, extensions, connection/TLS, storage, and worker limits |
| Developer familiarity | Unknown | Unknown | Maintainer survey and small operational exercise |
| Backup and restore | Mature logical/physical tooling and managed options | Mature dump/physical tooling and managed options | Timed encrypted backup, restore, point-in-time/recovery feasibility using synthetic data |
| Future analytics | Strong SQL, windows, CTEs, views, JSON, extensions, and analytics integrations | Strong SQL/window/CTE capabilities in current versions and broad tool support | Representative lineage, historical comparison, and export workload tests |

## Guardrails independent of engine

- Use a supported transactional engine and strict configuration.
- Preserve constraints in the database rather than relying only on application validation.
- Use normalized canonical records; JSON is limited to justified variable metadata.
- Pin exact engine/version and test production-equivalent behavior.
- Separate application, migration, read-only analytics, and backup privileges.
- Test forward migrations and document rollback or forward recovery.
- Verify backups through restoration; successful backup commands alone are insufficient.
- Do not expose the database directly to public clients or GitHub workflows.

## Open questions

- What database products and exact supported versions are available in the current hosting environment?
- Are managed backups, point-in-time recovery, TLS, replicas, monitoring, and maintenance windows available?
- Who will patch, tune, back up, restore, and respond to incidents?
- What storage, concurrency, latency, recovery-time, and recovery-point targets apply?
- Which migration frameworks integrate safely with the shortlisted application stacks?
- Are Thai-language full-text or collation requirements real, and how must they behave?

## Decision rule

Do not accept this ADR until the hosting inventory and representative synthetic spike results are attached. Select the engine that best satisfies integrity and recovery requirements within an operable deployment—not the engine with the longest feature list.
