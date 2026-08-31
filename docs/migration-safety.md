# Migration Framework and Safety Policy

- **Status:** Proposed; no migration is created by this document
- **Tool:** Laravel 13 migrator targeting PostgreSQL 18
- **Applies to:** Schema, database code, data backfills, constraints, indexes, projections, and destructive data-shape changes

## Canonical migration history

- The committed Laravel migration directory is the sole application schema history.
- Files have framework timestamp prefixes, globally unique descriptive names, and deterministic ordering. Renaming or editing a migration already applied outside an ephemeral local/test database is prohibited; add a corrective migration.
- Laravel's migration repository table in PostgreSQL records applied names/batches. It is not a checksum ledger: release provenance and an immutable source manifest must detect changed historical migration content. Deployment compares repository state, source revision, manifest, and expected pending list before execution and records the result.
- Each change names its owning module, affected canonical fields, compatibility window, data classification, risk, reviewer decision, and recovery approach in the pull request.
- Runtime schema synchronization, manual production DDL, and web-start migrations are prohibited. Emergency DDL follows the smallest-safe-change and mandatory post-change review rules in `AGENTS.md`.

## Authoring rules

- Put enforceable invariants in PostgreSQL constraints. Laravel validation and models are additional safeguards, not substitutes.
- Use reviewed parameter-safe PostgreSQL SQL when Laravel's schema builder cannot express an exclusion constraint, partial/expression index, concurrent index, view, or other required primitive.
- Qualify object names and avoid dependence on ambient search paths, locale, clock, or operator defaults.
- Separate schema and long-running data changes. Backfills are restartable, bounded, observable, and idempotent; they record reconciliation counts without exposing row contents.
- New application and old application versions must remain compatible throughout the declared rollout window.
- A migration cannot introduce a duplicate canonical owner or silently reinterpret historical facts.

## Transaction and lock policy

PostgreSQL transactional DDL is the default. Each migration is atomic when all statements support the transaction and Laravel's migration transaction flag remains enabled. Operations that cannot run transactionally, such as a required concurrent index build, are isolated in their own explicitly non-transactional migration with state inspection and forward recovery.

Every production migration declares:

- expected table size and representative synthetic measurement;
- lock types and conflicting traffic;
- a default lock wait budget of at most 5 seconds unless the reviewed plan approves another value;
- a default statement budget of at most 5 minutes unless measured evidence justifies another value;
- compatibility and worker-drain requirements;
- cancellation behavior and the safe state after cancellation; and
- monitoring queries/signals that reveal blocking, failure, and completion without disclosing data.

Long scans, validations, and backfills must not hold an avoidable blocking lock. Use additive nullable structures, staged constraint validation, bounded batches, or concurrent index operations where evidence supports them.

## Deployment lock and identity

- Only a deployment/migration identity may alter the application schema. The web and worker identities cannot.
- Run one migration attempt at a time. Laravel's isolated migration lock may be used only with a deployment-approved shared atomic lock store; otherwise the deployment platform must guarantee a singleton or use a reviewed PostgreSQL advisory-lock wrapper.
- The command contract is an explicitly production-confirmed Laravel migration invocation with non-interactive force and isolation. The eventual bootstrap documents the exact command; this policy does not create it.
- Refuse execution when environment identity, database server/major version, current migration state, backup gate, or source revision differs from the approved release record.
- A successful exit alone does not prove migrations ran: an isolated invocation may skip when another executor holds the lock. Verify the expected applied schema state before releasing traffic; record skip/failure distinctly and never proceed on a pending schema.

| Environment | Execution owner and limits |
| --- | --- |
| Local | Contributor through the guarded setup/reset contract, disposable verified local database only |
| Test | Test runner identity, isolated synthetic database per run, never shared production credentials |
| Staging | Approved release operator/job with dedicated migration identity, deployment lock, synthetic data and production-equivalent settings |
| Production | Authorized release operator/job after maintainer and required independent review; dedicated identity, backup/recovery gate, single executor and audited outcome |

## Expand-to-contract lifecycle

1. **Expand:** add compatible nullable columns/tables/indexes or dual-read capability without removing the old contract.
2. **Migrate/backfill:** populate in bounded idempotent batches, preserving raw facts and lineage.
3. **Reconcile:** compare source population, processed, accepted, rejected, duplicate, excluded, and target totals; investigate every difference.
4. **Cut over:** change reads/writes only after compatibility, authorization, audit, and reconciliation gates pass.
5. **Contract:** remove the old path in a later release after the compatibility window, recovery gate, and independent review.

Each stage is separately deployable and has a forward-recovery route. High-risk identity, authorization, finance, welfare, official-result, QR, criterion/evidence mapping, and released-package changes require the architecture-review decision from `AGENTS.md`.

## Failure and recovery semantics

- Before execution, record pending migrations, schema/application compatibility, approver, artifact identity, backup/restore evidence, and monitoring owner.
- On transactional failure, confirm the transaction rolled back and inspect repository/schema state before retrying.
- On non-transactional or interrupted work, do not blindly retry. Inspect catalog and migration state, reconcile effects, then execute the pre-reviewed idempotent completion or corrective migration.
- Never mark a migration applied manually merely to bypass an error.
- Application artifact rollback is permitted only while it remains compatible with the expanded schema. Otherwise deploy a corrective forward change.
- Destructive or lossy work cannot claim reversal from a `down` method. Retain the old representation until reconciliation and the reviewed recovery/retention period complete.

## Backup and restore gate

For destructive, lossy, high-volume, or integrity-critical changes:

1. identify included data and classification without copying it into the public repository;
2. complete a fresh encrypted backup under a least-privilege backup identity;
3. restore into an isolated compatible environment and verify schema, constraints, counts, representative checksums, and application readability;
4. record measured recovery time and achievable recovery point against approved objectives;
5. verify point-in-time recovery when it is part of the production design; and
6. name the go/no-go authority and abort threshold.

Backup success without restore verification does not pass this gate.

## Required migration tests

- empty PostgreSQL 18 database to latest schema;
- oldest supported prior release plus synthetic representative data to latest;
- repeated setup produces the same migration state;
- constraints, indexes, views, grants, and schema ownership match expectations;
- old/new application compatibility across the rollout window;
- injected statement failure, cancellation, lock timeout, and retry/forward recovery;
- data preservation and explicit reconciliation totals;
- safe local `down` only where lossless, plus production forward-recovery evidence;
- backup restore for applicable changes; and
- concurrent deployment attempts show exactly one migration executor.

The canonical test architecture and evidence format are defined in [test-architecture.md](test-architecture.md).

## Migration pull-request checklist

- [ ] Owner, fields, classification, invariant, compatibility range, and expected schema manifest declared.
- [ ] Ordered migration and clean/prior-state forward tests included.
- [ ] Transaction boundary, lock/statement budgets, executor lock, cancellation, and failure states reviewed.
- [ ] Backfill/reconciliation, old/new runtime compatibility, and cutover/contract stages documented.
- [ ] Lossless rollback evidence or truthful forward-recovery plan attached.
- [ ] Backup/restore evidence and go/no-go owner recorded when required.
- [ ] Environment identities/grants and migration-state verification tested.
- [ ] Independent-review decision, reviewer, findings, and re-review status recorded under `AGENTS.md`.

## Current limitation

No migration exists and no migration command has been run. PHP, Composer, PostgreSQL tooling, and a container runtime were unavailable on the evidence machine, so this policy remains unverified until a separately authorized bootstrap and synthetic spike implement its tests.
