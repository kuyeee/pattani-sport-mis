# ADR-0008: Composer-led risk-based test toolchain

- **Status:** Proposed
- **Decision date:** 2026-08-28
- **Decision:** Use `composer test` as the future canonical entry point, PHPUnit/Laravel testing on PostgreSQL 18, and pinned static, dependency, browser, accessibility, and repository-policy tools
- **Required review:** Independent test, database, security, accessibility, and data-quality review

## Context

The repository needs one contributor and pull-request entry point while retaining focused suites and release gates. Database, authorization, audit, migration, and evidence/report correctness cannot be demonstrated by unit tests alone.

## Decision

The separately authorized application bootstrap will expose a cross-platform Composer script named `test`. It runs fast deterministic quality, policy, unit/domain, database, integration, permission, and audit suites against PostgreSQL 18. Targeted Composer scripts may split those layers, while Playwright/axe browser checks and expensive recovery/load suites may have explicit release commands.

Selected tool families are:

- PHPUnit through Laravel's test facilities for PHP unit, domain, HTTP, database, integration, permission, and audit tests;
- PostgreSQL 18 for every database-integrity, migration, transaction, and representative query test;
- Laravel Pint for PHP formatting and PHPStan with Larastan for static analysis;
- Composer validation, platform checks, and security audit for PHP dependencies, plus npm lockfile audit for the development asset/browser toolchain;
- Playwright on Node.js 24 LTS with axe-core for critical responsive browser and automated accessibility checks; and
- the existing Python repository-policy suite and public-repository safety scanner, delegated by the canonical entry until a reviewed replacement exists.

Exact package versions are committed in future lockfiles. No package or scaffold is added by this ADR. The suite and gate contract is [test-architecture.md](../test-architecture.md).

## Alternatives considered

- Pest was considered but not selected as the baseline because PHPUnit is the underlying conventional runner and avoids requiring an additional test DSL decision. A future superseding decision may add it if the contributor benefit is demonstrated.
- SQLite/in-memory database tests were rejected as sole database evidence. They may support isolated non-integrity tests but cannot pass PostgreSQL gates.
- E2E-only testing was rejected because it is slow and cannot precisely prove constraints, policy dimensions, concurrency, or lineage.
- Coverage percentage alone was rejected as a release gate. Critical behavior and risk matrices are mandatory regardless of aggregate line coverage.

## Consequences

Development requires the PHP/Composer, PostgreSQL, Node/npm, and current repository-policy Python toolchains. CI may validate source with synthetic data only; it cannot run operational business processes or use production credentials/data. Test failures, skipped critical cases, and flaky quarantines remain visible and owned.

## References

- [Laravel 13 testing](https://laravel.com/framework/docs/13.x/testing)
- [Composer command-line validation, audit, and platform checks](https://getcomposer.org/doc/03-cli.md)
- [Composer scripts](https://getcomposer.org/doc/articles/scripts.md)
- [Playwright test documentation](https://playwright.dev/docs/intro)
- [axe-core repository](https://github.com/dequelabs/axe-core)

## Acceptance and revisit

Acceptance requires two clean runs of the implemented canonical entry on each supported setup path, PostgreSQL-backed migration/constraint evidence, permission/audit test review, browser/accessibility evidence, and independent-review decisions for affected high-risk areas. Revisit if the toolchain becomes unsupported or its maintenance cost exceeds verified benefit.
