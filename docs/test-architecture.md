# M0.2 Test Architecture and Release Gates

- **Status:** Proposed; tool contracts are not yet scaffolded
- **Canonical future entry point:** `composer test`
- **Current documentation-policy entry point:** `python -m unittest discover -s tests -v`

## Execution model

The future bootstrap provides these stable Composer-level contracts. Names describe required behavior and do not imply that runnable scripts exist in M0.2.

| Contract | Required scope | Default gate |
| --- | --- | --- |
| `composer test` | Formatting check, static analysis, dependency/platform validation, repository policy/safety, unit/domain, PostgreSQL constraint, integration, permission, and audit suites | Every pull request after scaffold |
| `composer test:unit` | Deterministic unit and domain tests without external services | Every pull request |
| `composer test:db` | PostgreSQL 18 constraints, transactions, concurrency, query assumptions, and migrations | Every schema/data-layer pull request; normally every pull request once reliable |
| `composer test:permissions` | Deny-by-default organization/object/field/state/purpose matrix | Every application-boundary change |
| `composer test:audit` | High-risk command and tamper-resistance expectations | Every high-risk command change |
| `composer test:browser` | Critical responsive flows and automated accessibility checks | Affected UI pull requests and release |
| `composer test:recovery` | Migration failure, backup/restore, worker interruption, and recovery exercises | Release/high-risk gate in isolated infrastructure |

The canonical entry returns non-zero if a required suite fails or is unexpectedly skipped. It emits tool/runtime versions, suite summaries, and safe diagnostics without credentials, tokens, connection strings, or row contents.

Dependency advisory checks may need network access to public advisory services. Record their timestamp and source; unavailable advisory data is a blocked security gate, not a clean result. Unit/domain/database fixture behavior remains deterministic independently of that external feed.

[The non-feature validation plan](m0-validation-plan.md) maps representative probes to module boundaries, risks, and candidates before any feature suite is authorized.

## Test environments

- Unit-only work may avoid services, but database evidence uses PostgreSQL 18.x matching the selected major and production-relevant settings.
- Each run receives an isolated database/schema identity and synthetic fixtures. It cannot accept a production-looking host or credential.
- Tests set clock, time zone, locale, randomness, and external-service fakes explicitly. Instants are stored/compared in UTC; Bangkok display and Thai collation/search cases are separately asserted.
- Browser tests use the real HTTP/session/CSRF boundary and PostgreSQL, with outbound email/messages routed only to local sinks.
- CI uses ephemeral synthetic services. GitHub Actions may execute source checks but cannot schedule or process MIS operations.

SQLite cannot be the only evidence for constraints, migration behavior, transactions, authorization queries, or management-report/readiness queries.

## Suite ownership and minimum cases

### Unit and domain

Module owners test deterministic values, invariants, time/effective periods, state transitions, normalization, rounding, idempotency, and serialization. Boundary and invalid cases are mandatory; test names use domain language.

### Architecture

Static analysis and an enforceable dependency rule check module namespaces/imports against [module-boundaries.md](module-boundaries.md). Cross-module access uses declared contracts. An allowlist exception needs owner, rationale, expiry, and review; convention-only boundaries do not pass.

### Database and integration

Run real constraints, cascades/restrict behavior, effective-period exclusion, optimistic/concurrent updates, isolation, transaction rollback, projections, query plans, grants, and connection failure. Integration tests cover owned commands/queries, event/outbox behavior if later adopted, idempotent retries, correlation, and safe external fakes.

### Permissions

Every route, command, query, list/search/count, relation, batch, export, attachment, projection, and job maps allow and deny cases across role grant, organization, object, field, state, purpose, and time. The [two-club synthetic matrix](authentication-authorization.md#synthetic-two-club-permission-matrix) is the minimum isolation fixture. Identifier substitution and out-of-scope enumeration must not disclose existence.

### Audit

Every high-risk command verifies actor/grant/scope, target/command, decision/outcome, safe before/after revision, effective/recorded time, correlation/idempotency, reason/approval where required, denial/failure policy, and absence of raw tokens, secrets, or unnecessary PII. Tests demonstrate that application administrators cannot silently rewrite or delete evidence.

### Import and data quality

Use only generated synthetic valid, invalid, duplicate, malformed, reordered, retried, interrupted, oversized, and formula-like inputs. Verify quarantine, limits, identity ambiguity, per-item outcome, atomic promotion, idempotency, totals, reconciliation, safe errors, rule versions, severities, remediation, and reopen behavior.

### Readiness, management reports and evidence packages

Use the contract in [assessment-readiness.md](assessment-readiness.md). Tests cover criterion/source edition, local requirement version, population/period, explicit applicability/exclusions, missing/stale/conflicting evidence, duplicate prevention, source correction, repeatable management counts, and safe rounding where used. Validate object/field/purpose/recipient authorization, source-revision manifests and superseding package/correction history.

Assert that a `linked` or complete evidence set never becomes a passed criterion, assessment score or certification. Unresolved Critical integrity/privacy findings block release of the affected package as reliable evidence; incomplete working reports remain clearly labeled. No assessment-close engine, official scoring fixture, or live feature is introduced by this test plan.

### Browser, accessibility, and staff workload

Keep a small set of critical browser journeys. Verify authentication/authorization/error recovery, keyboard/focus, labels/instructions, announcements, contrast, target size, zoom/reflow, responsive layouts, and safe session behavior. Automated axe checks do not replace manual keyboard, screen-reader, and staff task testing.

Measure task completion, manual touches, duplicate entry, batch item outcomes, correction/reconciliation effort, mobile use, and error recovery with synthetic scenarios.

## Fixture policy

- Use clearly fictional labels such as Synthetic Club Amber and Synthetic Club Violet with generated opaque identifiers.
- Do not use real-looking names, contact details, national identifiers, addresses, files, production exports, or values copied/redacted from operational data.
- Builders declare purpose and create only required fields. Dates and clocks are deterministic.
- Fixtures model cross-organization, invalid, historical, duplicate-candidate, and severity cases without pretending to be authoritative SAT rules.
- Repository scanning supplements manual review; a scanner pass never proves that data is safe.

## Migration gates

Every migration change supplies the cases in [migration-safety.md](migration-safety.md): empty-to-latest, supported-prior-to-latest, constraints/indexes/grants, synthetic reconciliation, old/new compatibility, failure/cancellation/lock behavior, exactly-one executor, forward recovery, and restore where applicable.

No destructive or high-risk migration passes based only on a local `down` method.

## Release evidence

The pull request or release record includes:

- source revision, operating system/architecture, PHP/Laravel/Composer/PostgreSQL/Node/npm and test-tool versions;
- exact canonical and special-gate commands with exit outcomes and durations;
- suite counts, failures, skipped/quarantined tests, and why each skip is safe;
- migration/restore/reconciliation measurements where applicable;
- accessibility/manual evidence and known limitations;
- dependency/container audit results and disposition; and
- required architecture/independent-review decision for identity, authorization, database migration, finance, welfare, official results, QR, criterion/evidence mappings, or released packages.

Do not publish secrets, production topology, vulnerable exploit detail, operational PII, database contents, or raw security tokens as evidence.

## Failure, flake, and coverage policy

- A failing required test blocks the affected change. A Critical security/data-quality failure blocks merge or release.
- Retry cannot turn a nondeterministic result into a pass. A quarantined flaky test needs an owner, linked issue, reason, affected risk, expiry, and replacement release gate.
- No aggregate coverage threshold is asserted before executable code exists. Later thresholds supplement—never replace—mandatory critical command, permission, migration, audit, and readiness/report matrices.
- An audit finding closes only after independent verification or a regression test demonstrates remediation.

## Current limitation

Only the existing Python documentation-policy and public-repository safety checks are runnable today. No Laravel, PostgreSQL, static-analysis, browser, accessibility, migration, backup, or recovery test was executed in M0.2 because the scaffold and required local tools do not exist. Those are deliberately visible acceptance gates.
