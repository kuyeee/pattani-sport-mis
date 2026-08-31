# M0 Testing Strategy

- **Status:** Proposed
- **Scope:** Risk-based test strategy; selected M0.2 tool contracts are in [test-architecture.md](test-architecture.md)

## Principles

- Tests protect domain, authorization, data, history, privacy, and staff outcomes—not only code paths.
- The database is part of the correctness model; constraints and transaction behavior require real-engine tests.
- Every test fixture in the public repository is clearly synthetic and contains no real PII or production-derived data.
- Failures are deterministic and reproducible locally with one documented command.
- A passed happy path never substitutes for negative, boundary, concurrency, and recovery evidence.
- **Every high-risk command requires an audit test.**
- **Every readiness/report definition requires regression fixtures before production use.**
- **Every migration requires a forward test and a rollback or forward-recovery plan.**

High-risk commands include identity resolution, role/scope changes, import promotion, official verification/correction, funding/welfare decisions, credential issue/revoke, criterion/evidence-mapping changes, and evidence-package release/supersession. No scoring or assessment-close workflow is in scope; see [assessment-readiness.md](assessment-readiness.md).

## Test layers

### Unit tests

Test deterministic functions, value objects, validation rules, normalization, temporal logic, calculations, and policy helpers without network or database dependencies. Include boundary values, invalid input, time zones, rounding, and serialization where relevant.

### Domain tests

Test aggregate invariants and allowed state transitions using domain vocabulary. Examples include effective-period overlap, prohibited silent identity merge, completion without participation, official result verification, evidence-package supersession, and retry/idempotency outcomes.

Domain tests must distinguish occurrence time, effective time, and recorded time.

### Database constraint tests

Run against the exact selected database engine/version. Verify primary/foreign keys, nullability, uniqueness, check/exclusion logic, effective-date constraints, revision/concurrency behavior, delete/restrict policy, indexing assumptions, and transaction isolation.

An ORM-only or in-memory substitute cannot be the sole evidence for database integrity.

### Integration tests

Test module contracts with real persistence and representative infrastructure. Cover transaction boundaries, command authorization, event/outbox behavior if adopted, worker retry/idempotency, audit correlation, projection refresh, and failure recovery. External services use controlled fakes unless an isolated contract environment is explicitly approved.

### Permission tests

Maintain a deny-by-default matrix across actor role, organization scope, ownership, object state, field, and command. At minimum use two synthetic clubs plus association roles and verify direct object reads/writes, list/search, nested resources, batch actions, exports, files, stale sessions, and identifier substitution.

Every new route, handler, command, query, export, job, and projection declares permission cases. UI hiding is never counted as a permission test.

### Import tests

Use synthetic valid, invalid, duplicate, reordered, retried, partial, malformed, truncated, oversized, and formula-like inputs. Verify quarantine, type/size limits, item-level outcomes, total reconciliation, idempotency, identity ambiguity, atomic promotion, safe error/log output, and recovery after interruption.

No public test uses a production export, even when redacted.

### Data-quality tests

Version each rule and exercise pass, fail, warning, exception, reclassification, remediation, and reopen states. Verify affected populations and dimensions, effective-date consistency, duplicate detection, historical completeness, official-source verification, source-link gaps, and blocking of the affected reliable output/package when Critical privacy or integrity findings remain. A data-validation result must not be presented as criterion compliance.

### Readiness, report and package regression tests

Before a readiness/report definition is used in production, fixtures must cover:

- authoritative criterion/source edition and versioned local requirement mapping;
- source population, organization scope, period and explicit applicability/exclusion decisions;
- missing, linked, stale, conflicting and inaccessible evidence without cross-club existence leaks;
- one source fact reused through references without duplicate entry or double counting;
- temporal boundaries, source corrections and superseded editions;
- reproducible management aggregates and declared rounding where applicable;
- traceability from each output to synthetic source revisions;
- recipient/purpose/field authorization at export and a stable released manifest;
- superseding package/correction/redaction behavior; and
- the invariant that linked/complete evidence does not create an assessment score, pass/fail verdict or certification.

Expected mappings and report values need an accountable domain decision; fixtures must not invent real SAT criteria or scoring assumptions. These are future feature test requirements, not tests implemented in M0.

### End-to-end tests

Exercise a small set of critical user outcomes through the real application boundary and selected database: authentication, authorization, error recovery, audit evidence, responsive behavior, and accessibility. E2E tests are not a replacement for focused domain/permission tests and must remain few enough to diagnose reliably.

### Staff workload tests

Use task-based synthetic journeys to measure manual touches, duplicate entry, batch behavior, exception visibility, correction/reconciliation effort, mobile operation, and recovery from errors. Verify that bulk actions retain per-item authorization, validation, outcomes, and audit evidence.

Include keyboard navigation, focus/error announcement, labels/instructions, contrast, target size, zoom/reflow, and assistive-technology checks appropriate to the accepted interface.

## Audit-test standard for high-risk commands

Each high-risk command test verifies:

- authenticated actor and effective role/scope;
- command/target identifiers and organization scope;
- authorization decision and outcome;
- before/after revision or safe change summary;
- event time, recorded time, and correlation/idempotency identifier;
- reason/evidence/approval reference where required;
- denial and failed-attempt behavior where policy requires logging; and
- absence of secrets, raw tokens, and unnecessary PII in audit/log output.

The test must also show that application roles cannot silently change or delete the resulting audit evidence.

## Migration tests and recovery evidence

Every migration pull request must provide:

1. clean database → latest schema test;
2. supported prior schema/data → forward migration test;
3. constraints and indexes verified after migration;
4. synthetic representative data preserved/reconciled;
5. concurrent/runtime compatibility plan where relevant;
6. rollback test when safe and genuinely reversible, otherwise a forward-recovery plan;
7. backup/restore prerequisite for destructive or high-risk change; and
8. independent review for critical identity, authorization, official-record, finance/welfare, or released-evidence integrity changes.

“Rollback” must not claim reversibility after information has been discarded. Prefer additive expansion, backfill with reconciliation, cutover, and later contraction.

## Fixtures

Synthetic fixtures use clearly fictional identifiers and labels, minimal fields, deterministic dates, and documented purpose. Fixtures must represent multiple organizations, permissions, historical periods, duplicate candidates, invalid states, and quality severities without resembling real people or datasets.

Repository policy checks scan fixtures for obvious PII patterns. Manual review remains required.

## Test execution contract

M0.2 proposes `composer test` as the eventual canonical entry point, with PHPUnit/Laravel tests, PostgreSQL 18 database evidence, Pint, PHPStan/Larastan, dependency audits, Playwright/axe browser checks, and the existing Python repository-policy checks. [ADR-0008](decisions/0008-test-toolchain.md) records the selection and [test-architecture.md](test-architecture.md) defines suites and gates. No runnable application toolchain is scaffolded yet.

Until that bootstrap is separately authorized, repository policy tests run with:

```text
python -m unittest discover -s tests -v
python scripts/check_public_repo_safety.py
git diff --check
```

After stack selection, one repository-level test entry point must run formatting/static checks, unit/domain tests, database constraint tests, integration tests, and policy checks with deterministic exit codes. Expensive E2E/load suites may be separate but must have documented commands and release gates.

GitHub automation may report source-change checks but may not execute MIS business processing or use production data/credentials.

## Evidence and release gates

Pull requests record commands, environment/engine versions, result summaries, skipped tests, limitations, and linked findings. Critical test or data-quality failures block merge/release of the affected capability. Flaky tests are treated as defects; disabling one requires owner, reason, scope, expiry, and remediation issue.
